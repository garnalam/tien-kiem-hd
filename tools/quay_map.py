"""Quay video chạy quanh map, mỗi map một tệp MP4 1080p khoảng 30 giây -> video/<vùng>/<số>_<map>.mp4
   py -X utf8 tools/quay_map.py do  [map ...]   dò chỗ kẹt, không quay (nhanh)
   py -X utf8 tools/quay_map.py quay [map ...]  quay thật; bỏ trống tên map = quay hết danh sách, map đã có video thì bỏ qua"""
import os, shutil, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor
G = r'D:\Godot_v4.8-stable_win64_console.exe'; P = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); RA = P + '/video/'
VUNG = [('kim', 'Vùng Kim', 'kim_kiem', [('kim_dien', 'Kim Điện'), ('pho_ren_kiem', 'Phố Rèn Kiếm'), ('cho_tuyet', 'Chợ Tuyết'), ('lang_tho_mo', 'Làng Thợ Mỏ Bạc'), ('vo_duong', 'Võ Đường Kiếm Tông')]),
        ('moc', 'Vùng Mộc', 'moc_cung', [('cong_chinh', 'Cổng Chính'), ('dai_tuyen_moc', 'Đài Tuyển Người'), ('hoa_vien_cung', 'Hoa Viên Cung'), ('cho_thao_duoc', 'Chợ Thảo Dược'), ('thu_oc', 'Thụ Ốc')]),
        ('thuy', 'Vùng Thủy', 'thuy_quat', [('ben_cang', 'Bến Cảng'), ('dai_tuyen_thuy', 'Đài Tuyển Người'), ('pho_kenh', 'Phố Kênh'), ('cho_noi', 'Chợ Nổi'), ('van_thuy_cung', 'Vân Thủy Cung')]),
        ('hoa', 'Vùng Hỏa', 'hoa_dai_dao', [('dau_truong', 'Đấu Trường'), ('pho_da_do', 'Phố Đá Đỏ'), ('cho_sa_mac', 'Chợ Sa Mạc'), ('hoa_vuong_cung', 'Hỏa Vương Cung'), ('phuong_hoang_son', 'Phượng Hoàng Sơn')]),
        ('tho', 'Vùng Thổ', 'tho_riu', [('dai_tuyen_tho', 'Đài Tuyển Người'), ('thach_son_phai', 'Thạch Sơn Phái'), ('cao_nguyen_gio', 'Cao Nguyên Gió'), ('pho_bac_thang', 'Phố Bậc Thang'), ('cho_gom', 'Chợ Gốm')]),
        ('hac_vuc', 'Hắc Vực', 'kim_giao', [('cong_do', 'Cổng Đổ')])]
DS = [(v, tv, bo, i + 1, m, tm) for v, tv, bo, ds in VUNG for i, (m, tm) in enumerate(ds)]


def goi(v, tv, bo, i, m, tm, dich, them):
    r = subprocess.run([G, '--path', P, '--fixed-fps', '30', '--disable-vsync', *them, '--script', 'tools/quay_map.gd', '--', f'res://canh/{v}/{m}/{m}.tscn', bo, tv, tm, dich],
                       capture_output=True, text=True, encoding='utf8', errors='replace', timeout=600)
    return [l[:170] for l in (r.stdout + r.stderr).splitlines() if l.startswith(('DUONG', 'KET', 'XONG', 'LOI', 'SCRIPT ERROR'))]


def do(x):
    try: print(x[0], *goi(*x, 'chay', ['--headless']), sep='\n  ', flush=True)
    except subprocess.TimeoutExpired: print(x[0], x[4], 'QUA GIO', flush=True)


def quay(x):
    v, tv, bo, i, m, tm = x; ra = f'{RA}{v}/{i:02d}_{m}.mp4'
    if os.path.exists(ra): return print('co roi', m, flush=True)
    os.makedirs(RA + v, exist_ok=True); t = time.time(); tam = tempfile.mkdtemp(prefix='quay_', dir=os.environ.get('TAM_QUAY'))
    try:
        kq = goi(*x, tam.replace('\\', '/'), ['--rendering-driver', 'vulkan']); t1 = time.time() - t
        subprocess.run([sys.executable, '-I', P + '/tools/ghep_avi.py', tam, tam + '/v.avi'], check=True, capture_output=True)
        n = subprocess.run(['powershell', '-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', P + '/tools/nen_video.ps1', tam + '/v.avi', tam + '/v.mp4', '10000'], capture_output=True, text=True)
        shutil.move(tam + '/v.mp4', ra)
        print(m, *kq, f'{n.stdout.strip()} quay {t1:.0f}s ca {time.time() - t:.0f}s', sep='\n  ', flush=True)
    except Exception as e: print('HONG', m, repr(e)[:300], flush=True)
    finally: shutil.rmtree(tam, ignore_errors=True)


if __name__ == '__main__':
    chon = sys.argv[2:]; ds = [x for x in DS if not chon or x[4] in chon]
    if sys.argv[1] == 'quay':
        os.makedirs(RA, exist_ok=True); open(RA + '.gdignore', 'a').close(); open(RA + '.gitignore', 'w').write('*\n')
    with ThreadPoolExecutor(int(os.environ.get('LUONG', 3 if sys.argv[1] == 'do' else 1))) as ex: list(ex.map(do if sys.argv[1] == 'do' else quay, ds))
