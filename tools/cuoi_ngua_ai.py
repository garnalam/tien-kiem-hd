"""PixelLab ve hoat anh cuoi ngua (kieu B, user chon 13/12) cho 20 nhan vat.
   python tools/cuoi_ngua_ai.py [ten ...]
   Vao: gen_ai/cuoi_ngua/ghep/<ten>_<huong>.png (tools/cuoi_ngua.py ghep nguoi ngoi len ngua).
   Moi huong (south/east/north):
     phi0 : tu anh tinh -> ngua phi 8 khung (chi de lay 1 khung giua nhip phi)
     phi  : khung 4 cua phi0 lam ca khung dau va khung cuoi -> 1 vong phi khep kin 8 khung
     dung : anh tinh lam khung dau va cuoi -> ngua dung tho, vay duoi 8 khung
   Ra: gen_ai/cuoi_ngua/ai/<ten>/<kieu>_<huong>_<i>.png (i = 0..8, 0 la khung vao). Chay lai: bo qua phan da co.
   Goi PixelLab qua may chu MCP (https://api.pixellab.ai/mcp) bang khoa PIXELLAB_SECRET."""
import json, os, re, subprocess, sys, threading, time
from concurrent.futures import ThreadPoolExecutor

G = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VAO, RA = G + '/gen_ai/cuoi_ngua/ghep/', G + '/gen_ai/cuoi_ngua/ai/'
def khoa_pixellab():
    """Khoa PixelLab: mac dinh PIXELLAB_SECRET. Dat PIXELLAB_KHOA=2 (hoac 3) khi chay lenh thi dung khoa phu PIXELLAB_SECRET_2 (hoac _3).
       Khoa vua dat ma chuong trinh chua mo lai: doc thang bien nguoi dung cua Windows. Khong bao gio in khoa ra."""
    so = os.environ.get('PIXELLAB_KHOA', ''); ten = 'PIXELLAB_SECRET_' + so if so in ('2', '3') else 'PIXELLAB_SECRET'
    k = os.environ.get(ten)
    if not k and os.name == 'nt':
        import winreg
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, 'Environment') as h: k = winreg.QueryValueEx(h, ten)[0]
        except FileNotFoundError: pass
    if not k or not k.strip(): raise SystemExit(f'Chua dat bien moi truong {ten}')
    return k.strip()


TOK = khoa_pixellab()
KHOA = threading.Lock()
NHAT_KY = RA + 'viec.json'

LOI = {   # mo ta chuyen dong theo huong
    'phi0': {'east': 'the horse breaks into a full gallop in place, legs cycling through the gallop stride; the rider bounces in the saddle, hair and clothes flowing back; the horse stays in the same spot',
             'south': 'the horse gallops toward the viewer in place, legs cycling through the gallop stride, head bobbing; the rider bounces in the saddle, hair and clothes flowing; the horse stays in the same spot',
             'north': 'the horse gallops away from the viewer in place, legs cycling through the gallop stride, tail swaying; the rider bounces in the saddle, hair and clothes flowing; the horse stays in the same spot'},
    'phi': {'east': 'one complete gallop stride cycle in place, legs extend and gather once, rider bounces with the stride, hair and clothes flowing back, ending in the same pose it starts',
            'south': 'one complete gallop stride cycle in place toward the viewer, front legs reach forward and fold back once, head bobs, rider bounces with the stride, ending in the same pose it starts',
            'north': 'one complete gallop stride cycle in place away from the viewer, hind legs push and gather once, tail sways, rider bounces with the stride, ending in the same pose it starts'},
    'dung': {h: 'very subtle calm idle breathing: the horse stands completely still with all four hooves planted and its body does not move or sway, only its chest rises slightly and one ear twitches; the tail hangs straight down behind it; the rider sits upright and still in the center of the saddle and only breathes, weapon stays fixed on the back; the whole image stays exactly in place, ending in the same pose it starts'
             for h in ('east', 'south', 'north')},
}
TU_THE = {'phi0': 'horse standing still, rider sitting upright holding the reins', 'phi': 'horse mid-gallop, rider holding the reins',
          'dung': 'horse standing still, rider sitting upright holding the reins'}


VU_KHI = ['']        # mo ta vu khi deo lung (cuoi_ngua_lai.py dat): them vao loi dan cho vu khi dung yen


def mcp(ten, doi):
    for lan in range(6):
        r = subprocess.run(['curl', '-s', '-m', '120', '-X', 'POST', 'https://api.pixellab.ai/mcp', '-H', f'Authorization: Bearer {TOK}',
                            '-H', 'Content-Type: application/json', '-H', 'Accept: application/json, text/event-stream', '--data-binary', '@-'],
                           input=json.dumps({'jsonrpc': '2.0', 'id': 1, 'method': 'tools/call', 'params': {'name': ten, 'arguments': doi}}),
                           capture_output=True, text=True, encoding='utf8').stdout
        m = re.search(r'^data: (.*)$', r, re.M)
        if m:
            d = json.loads(m.group(1))
            if 'result' in d:
                t = '\n'.join(c.get('text', '') for c in d['result']['content'] if c['type'] == 'text')
                if 'no generations or credits remaining' in t: raise SystemExit(f'{ten}: khoa PixelLab nay da het luot')      # dung ngay, khong thu lai vo ich
                return t
        time.sleep(5 + 10 * lan)
    raise RuntimeError(f'{ten}: {r[:300]}')


URL = {'u': None, 't': 0}


def tai_len(p):
    with KHOA:
        if not URL['u'] or time.time() - URL['t'] > 600:
            URL['u'] = re.search(r'https://api\.pixellab\.ai/v2/uploads/\S+', mcp('get_upload_url', {})).group(0); URL['t'] = time.time()
        u = URL['u']
    for lan in range(6):      # máy chủ thỉnh thoảng từ chối khi tải nhiều tệp cùng lúc: chờ rồi thử lại
        r = subprocess.run(['curl', '-sS', '-m', '120', '-F', f'file=@{p}', u], capture_output=True, text=True).stdout
        if '"ref"' in r: return json.loads(r)['ref']
        time.sleep(3 + 4 * lan)
    raise RuntimeError('tai len hong: ' + r[:200])


def cho_xong(job, ra_mau, n=9):
    """Doi job xong roi tai n khung ve ra_mau.format(i)."""
    for _ in range(200):
        t = mcp('get_image', {'job_id': job, 'index': 0})
        st = re.search(r'status: (\w+)', t)
        st = st.group(1).lower() if st else ''
        if st == 'completed':
            break
        if st in ('failed', 'error'):
            raise RuntimeError(f'{job} hong: {t[:300]}')
        time.sleep(15)
    for i in range(n):
        for _ in range(20):
            r = subprocess.run(['curl', '-s', '-m', '120', '-L', '-w', '%{http_code}', '-H', f'Authorization: Bearer {TOK}',
                                f'https://api.pixellab.ai/mcp/images/{job}/download?index={i}', '-o', ra_mau.format(i)], capture_output=True, text=True).stdout
            if r.strip() == '200':
                break
            time.sleep(10)
        else:
            raise RuntimeError(f'{job} khung {i} khong tai duoc')


def ghi(khoa, job):
    with KHOA:
        d = json.load(open(NHAT_KY)) if os.path.exists(NHAT_KY) else {}
        d[khoa] = job; json.dump(d, open(NHAT_KY, 'w'), indent=1)


def ve(ten, kieu, h, dau):
    ra = f'{RA}{ten}/{kieu}_{h}_{{}}.png'
    if os.path.exists(ra.format(8)):
        return ra
    os.makedirs(RA + ten, exist_ok=True)
    u = tai_len(dau)
    vk = VU_KHI[0]
    mo = LOI[kieu][h] + (f'; the {vk} is strapped rigidly to the rider\'s back and moves only with the rider\'s body: it never swings, tilts, rotates or disappears' if vk else '')
    doi = dict(first_frame_url=u, description=mo, frame_count=8, direction=h, view='low top-down',
               subject_description='a chibi xianxia hero riding a brown saddled horse' + (f', a {vk} strapped on the back' if vk else '') + (', seen from behind' if h == 'north' else ''),
               initial_pose=TU_THE[kieu])
    if kieu != 'phi0':
        doi['last_frame_url'] = u
    for lan in range(12):                 # het cho chay dong thoi (tai khoan dung chung) thi doi roi gui lai
        t = mcp('animate_image_pixminimax', doi)
        m = re.search(r'job_id: ([0-9a-f-]{36})', t)
        if m:
            break
        print('  cho', ten, kieu, h, t[:160].replace(chr(10), ' '), flush=True); time.sleep(30 + 15 * lan)
    else:
        raise RuntimeError(t[:300])
    job = m.group(1); ghi(f'{ten}/{kieu}_{h}', job)
    cho_xong(job, ra)
    print(ten, kieu, h, 'xong', flush=True)
    return ra


def mot_huong(ten, h):
    try:
        anh = f'{VAO}{ten}_{h}.png'
        ve(ten, 'dung', h, anh)
        p0 = ve(ten, 'phi0', h, anh)
        ve(ten, 'phi', h, p0.format(4))
    except Exception as e:
        print('LOI', ten, h, e, flush=True)


if __name__ == '__main__':
    ds = sys.argv[1:] or [k for k in json.load(open(G + '/gen_ai/cuoi_ngua/nhan_vat.json', encoding='utf8')) if k[0] != '_']
    with ThreadPoolExecutor(6) as ex:
        for ten in ds:
            for h in ('east', 'south', 'north'):
                ex.submit(mot_huong, ten, h)
    print('XONG HET')
