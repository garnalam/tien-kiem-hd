"""Them hai huong cheo (cheo xuong = south-west, cheo len = north-west) cho dung / di / chay cua mot nhan vat (25/12/2026).
   python tools/di_cheo.py <ten> nhap | dong | ghep | game
   nhap : dua 8 hinh xoay KHONG vu khi (gen_ai/ve_lai/<ten>/dl/Khong_vu_khi) len tai khoan phu (khoang 2 luot), ghi cheo/id.txt
   dong : dung8, di16, chay16 x 2 huong, kieu pixminimax nhu tools/di_chuyen_nv8.py (khoang 10 luot)
   ghep : gan vu khi co dinh tung khung (tools/ghep_nv8.py) -> gen_ai/ve_lai/<ten>/cheo/di_cheo.png + cheo.gif
   game : nhan_vat/<ten>_di_chuyen_8h.png = 9 hang cu giu nguyen + 6 hang moi (dung, di, chay x cheo_xuong, cheo_len) + ban do khoi
   Khoa: PIXELLAB_SECRET_2 (khong in ra)."""
import io, json, os, re, subprocess, sys, time, zipfile
import winreg
import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('PIXELLAB_SECRET', 'x')
import cuoi_ngua_ai as a
a.TOK = winreg.QueryValueEx(winreg.OpenKey(winreg.HKEY_CURRENT_USER, 'Environment'), 'PIXELLAB_SECRET_2')[0].strip()
import di_chuyen_nv8 as d8
import ghep_nv8 as g8
import vu_khi_lung as vk

G = a.G; HUONG = ['south-west', 'north-west']; O, OX, OY, SO = g8.O, g8.OX, g8.OY, g8.SO
UUID = d8.UUID; TAM = ['south', 'south-west', 'west', 'north-west', 'north', 'north-east', 'east', 'south-east']    # API doi du 8 huong


def goc(ten): return f'{G}/gen_ai/ve_lai/{ten}'


def nguon(ten, k):
    """Thu muc hinh goc (co / kh) hai huong cheo: tools/cheo_nguon.py; kim_giao lay thang trong dl."""
    p = f'{goc(ten)}/cheo/nguon/{k}'
    if os.path.isdir(p): return p
    dl = goc(ten) + '/dl'; return f'{dl}/{g8.co_st(dl)}/rotations' if k == 'co' else f'{dl}/Khong_vu_khi/rotations'


def nhap(ten):
    ra = goc(ten) + '/cheo'; os.makedirs(ra, exist_ok=True)
    if os.path.exists(ra + '/id.txt'): return open(ra + '/id.txt').read().strip()
    import cheo_nguon as cn
    r = f"{cn.dl(ten)}/{'Mat_moi_C' if ten == 'tho_riu_nu' else 'Khong_vu_khi'}/rotations"
    u = {f[:-4]: a.tai_len(f'{nguon(ten, "kh")}/{f}' if f[:-4] in HUONG else f'{r}/{f}') for f in sorted(os.listdir(r))}
    s = u.pop('south')
    for _ in range(20):
        t = a.mcp('create_character', dict(mode='v3', name=f'{ten} di cheo', description='chibi xianxia hero, empty hands',
                                           view='low top-down', reference_image_url=s, direction_images=u))
        m = re.search(UUID, t)
        if m: break
        print('  cho nhap', ten, t[:160], flush=True); time.sleep(20)
    i = m.group(1); d8.doi_xong(i); open(ra + '/id.txt', 'w').write(i); print(ten, 'da nhap', i, flush=True); return i


BAY = {'kim_kiem': 'long violet hair and gold crown tassels', 'kim_kiem_nam': 'long silver ponytail and tabard', 'kim_giao': 'white plume and navy cape',
       'kim_giao_nu': 'white plume and long dark hair', 'moc_cung': 'short green cloak and ponytail', 'moc_cung_nu': 'long ponytail and leaf skirt',
       'moc_gay': 'long dark hair and green robe', 'moc_gay_nam': 'green robe and hair leaves', 'thuy_truong': 'blue robe and hair ribbon',
       'thuy_truong_nu': 'long wavy hair and blue dress ribbons', 'thuy_quat': 'long dark hair and blue dress', 'thuy_quat_nam': 'long silver ponytail and blue robe',
       'hoa_dai_dao': 'dark red cape and headband', 'hoa_dai_dao_nu': 'long red hair and red ribbon', 'hoa_tieu4': 'long dark red hair and ribbon',
       'hoa_tieu4_nam': 'spiky ponytail, red headband tails and coat hem', 'tho_riu': 'ponytail and olive cape', 'tho_riu_nu': 'long braid and yellow skirt',
       'tho_dan_nu': 'long dark red hair and skirt', 'tho_dan_nam': 'long dark hair and cream cloak'}
NHIN = {'south-west': 'three-quarter front view, body and face turned diagonally toward the lower left',
        'north-west': 'three-quarter back view, seen from behind, body turned diagonally toward the upper left, face hidden'}
TOI = {'south-west': 'toward the lower left of the screen', 'north-west': 'away toward the upper left of the screen'}
TAY = 'hands empty, nothing in the hands'
CHAN = 'legs and boots clearly step in turn below the clothes'
MO = {'dung8': (8, 'standing still in place, calm idle breathing, shoulders rise and fall gently, eyes stay open and unchanged, face stays exactly the same, {bay} sway softly'),
      'di16': (16, 'smooth looping walk cycle in place {toi}, relaxed confident steps, ' + CHAN + ', arms swinging lightly, {bay} sway softly'),
      'chay16': (16, 'fast looping run cycle in place {toi}: big strides, knees lift high, each foot kicks back behind the body in turn so both boots are clearly seen below the clothes, '
                     'arms pump back and forth with bent elbows, body bounces up and down, {bay} stream back')}


def ve(ten, ten_a, huong=HUONG, them=''):
    """Gui mot dong tac; ten hoat canh = ten_a (ve lai thi dat ten khac roi thay o buoc ghep bang THAY)."""
    i = nhap(ten); n, mo = MO[ten_a.split('_')[0]]; cau = {h: f'{NHIN[h]}, {mo.format(bay="the " + BAY[ten], toi=TOI[h])}; {them}{TAY}' for h in huong}
    dau = f'{goc(ten)}/cheo/gui_{ten_a}.txt'
    if os.path.exists(dau): return
    for _ in range(60):
        t = a.mcp('animate_character', dict(character_id=i, mode='pixminimax', animation_name=ten_a, directions=list(huong), frame_count=n, keep_first_frame=False,
                                            action_description=cau[huong[0]], direction_prompts={h: cau.get(h, f'facing {h}; {TAY}') for h in TAM}))
        if re.search(UUID, t) and 'error' not in t.lower()[:60]:
            open(dau, 'w').write(t); print(ten, ten_a, re.findall(r'(?im)^.*cost.*$', t)[:1], flush=True); return
        if 'concurrent' not in t.lower() and 'slot' not in t.lower(): print('  cho', ten, ten_a, t[:200], flush=True)
        time.sleep(15)
    print('LOI khong gui duoc', ten, ten_a, flush=True)


def dong(ten):
    for x in MO: ve(ten, x)
    d8.doi_xong(nhap(ten)); tai(ten)


def tai(ten):
    i = open(goc(ten) + '/cheo/id.txt').read().strip(); ra = goc(ten) + '/cheo'
    b = subprocess.run(['curl', '-s', '-L', '-m', '300', '-H', f'Authorization: Bearer {a.TOK}',
                        f'https://api.pixellab.ai/mcp/characters/{i}/download'], capture_output=True).stdout
    zipfile.ZipFile(io.BytesIO(b)).extractall(ra + '/dl')
    print(ten, 'da tai', flush=True)


def tach_sach(co, khong, huong):
    """g8.tach roi bo cac manh viem vien ao: manh nho nam gon trong dai vien than thi khong phai vu khi."""
    from scipy import ndimage as nd
    L, giu, truoc = g8.tach(co, khong, huong); than = khong[..., 3] > 0; o = np.ones((3, 3))
    vien = nd.binary_dilation(than, o) & ~nd.binary_erosion(than, o, iterations=2)
    l, n = nd.label(giu, o); bo = np.zeros_like(giu)
    for k in range(1, n + 1):
        c = l == k; to = c.sum()
        if to < 14 or (to < 90 and (c & vien).sum() > .72 * to): bo |= c
    giu = giu & ~bo; truoc = truoc & ~bo; L = L.copy(); L[bo] = 0
    return L, giu, truoc


vk.tach_vu_khi = tach_sach


def chu_ky(fs):
    """(khung dau, so khung) cua mot vong buoc chan khep kin nhat: PixelLab tra 7-12 khung mot vong tuy lan, vai khung dau con lay da."""
    F = [np.array(f).astype(int) for f in fs]; d = lambda i, j: float(np.abs(F[i] - F[j]).mean()); ke = np.mean([d(i, i + 1) for i in range(len(F) - 1)])
    s, dau, n = min((d(i, i + k) / ke + .004 * i + (.06 if k < 7 or k > 10 else 0), i, k) for k in range(6, 13) for i in range(len(F) - k))
    if n == 12 and d(dau, dau + 6) / ke < .5: n = 6      # hai vong giong nhau
    return dau, n, round(d(dau, dau + n) / ke, 2)


def thay_bang(ten):
    """cheo/thay.json: {"chay16/north-west": "chay16_b"} = huong do lay ban ve lai."""
    p = goc(ten) + '/cheo/thay.json'; return json.load(open(p)) if os.path.exists(p) else {}


O_MOI = {t: 128 for t in ('moc_cung_nu', 'kim_kiem_nam', 'hoa_dai_dao', 'tho_dan_nam')}      # nguoi cao / vu khi dai: o cu 112 cham mep tren


def bang(ten):
    """6 hang x 16 khung, o 112, chan o (56, 88): dung, di, chay x cheo_xuong, cheo_len; mat quay ve ben trai."""
    g8.HIEN[0] = ten; ch = goc(ten) + '/cheo'; co, kh = nguon(ten, 'co'), nguon(ten, 'kh')
    O = O_MOI.get(ten) or Image.open(f'{G}/nhan_vat/{ten}_di_chuyen.png').height // 9; OX, OY = O // 2, O // 2 + 32
    ds = [d for d in os.listdir(ch + '/dl') if os.path.isdir(f'{ch}/dl/{d}/animations')]; an = f'{ch}/dl/{ds[0]}/animations'
    D = Image.new('RGBA', (O * SO, O * 6))
    for hi, h in enumerate(HUONG):
        m = np.array(g8.mo(f'{co}/{h}.png'))[..., 3] > 127; ys, xs = np.nonzero(m); cx = int(round(xs[ys >= ys.max() - 2].mean()))
        for k, ten_a in enumerate(g8.DI):
            thu = thay_bang(ten).get(f'{ten_a}/{h}', ten_a); src = f'{an}/{thu}/{h}'; g8.sach(src)
            ra = f'{ch}/ghep/{ten_a}/{h}'; lech = vk.lam_thu_muc(co, kh, src, h, ra); print(ten, ten_a, h, 'lech toi da', max(abs(x) for d in lech for x in d), flush=True)
            fs = [g8.mo(f'{ra}/{f}') for f in sorted(os.listdir(ra))]; cy = max(int(np.nonzero(np.array(f)[..., 3] > 127)[0].max()) for f in fs)
            if ten_a != 'dung8': d0, n, ho = chu_ky(fs); print(f'  vong {d0}+{n} ho {ho}', '  <-- XEM LAI' if ho > .45 else '', flush=True)      # 16 o = dung hai vong buoc chan
            for i in range(SO):
                t = Image.new('RGBA', (O, O)); t.paste(fs[i * len(fs) // SO if ten_a == 'dung8' else d0 + (i * n // 8) % n], (OX - cx, OY - cy)); D.alpha_composite(t, (i * O, (k * 2 + hi) * O))
    D.save(ch + '/di_cheo.png'); return D


def khoi_hinh(S):
    """Ban do khoi cung cong thuc tools/cuoi_ngua_game.py."""
    from scipy import ndimage as nd
    x = np.array(S); m = x[..., 3] > 127
    hh = nd.gaussian_filter(np.sqrt(np.clip(nd.distance_transform_edt(m), 0, 7) / 7) * 7, .9) + nd.gaussian_filter(np.where(m, x[..., :3] / 255. @ np.array([.3, .59, .11]), 0), .7) * 2
    gy, gx = np.gradient(hh); n = np.dstack([-gx * .8, gy * .8, np.ones_like(hh)]); n /= np.linalg.norm(n, axis=2, keepdims=True)
    return Image.fromarray(((n * .5 + .5) * 255).astype(np.uint8))


def game(ten):
    from cuoi_ngua_game import imp
    from nhan_vat_kho import khoi
    cu = g8.mo(f'{G}/nhan_vat/{ten}_di_chuyen.png'); moi = bang(ten); O, o = moi.height // 6, cu.height // 9
    if O != o:      # noi o cu cho bang o moi, chan van cach tam o 32 diem anh
        r = Image.new('RGBA', (O * SO, O * 9)); d = (O - o) // 2
        for y in range(9):
            for x in range(SO): r.paste(cu.crop((x * o, y * o, x * o + o, y * o + o)), (x * O + d, y * O + d))
        cu = r
    assert cu.width == moi.width, cu.size
    S = Image.new('RGBA', (cu.width, cu.height + moi.height)); S.paste(cu, (0, 0)); S.paste(moi, (0, cu.height))
    p = f'{G}/nhan_vat/{ten}_di_chuyen_8h'; S.save(p + '.png'); khoi(S, p + '_khoi.png'); imp(p + '.png'); imp(p + '_khoi.png', True)


if __name__ == '__main__':
    from concurrent.futures import ThreadPoolExecutor
    viec = {'ghep': bang, 'game': game, 'nhap': nhap, 'dong': dong, 'tai': tai}[sys.argv[2]]
    def chay(t):
        try: viec(t)
        except Exception as e: print('LOI', t, repr(e)[:300], flush=True)
    with ThreadPoolExecutor(4 if sys.argv[2] in ('dong', 'nhap', 'tai') else 1) as ex: list(ex.map(chay, sys.argv[1].split(',')))      # nhieu ten cach nhau dau phay
