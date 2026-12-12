"""Soat canh truoc khi chup Vulkan (13/12, user: 'moi lan lam map lau'): vai giay, khong can mo cua so.
   python tools/soat_canh.py <canh.tscn> [anh_chup_toan_canh.png] [--giay 180] [--bo ngua:cot_buoc,...]   (--bo: cap de nhau co y)
   Bao 4 loai loi (cac loi da gap o map 6-7):
     1. DO CHONG HINH  - 2 do gan nhau tren man hinh de len nhau (den da lo sau tung, rom nam tren mai leu)
     2. NGUOI BI CHE / NGUOI CHAN DO - nguoi o diem dung bi do che, hoac dung chan ngay truoc do (ba gia truoc den da)
     5. TRONG NHU DAT LEN - do sau cham dinh do truoc (rom nam tren mai leu)
     3. NGUOI XUYEN DO - diem dung nam trong va cham, hoac luc di bang qua do (mo phong --giay giay)
     4. NGUOI CHEN NHAU - 2 nguoi dung lau o 2 diem qua gan
   Anh bao: <thu muc anh>/soat_<ten canh>.png - khung do = loi, de len anh chup (cung goc may toan canh) neu co.
   Goc may toan canh = luc chup duyet: may quay dat (0, 45.6, 68.2), giu goc nghieng + fov cua canh."""
import json, os, re, subprocess, sys, tempfile
import numpy as np
from PIL import Image, ImageDraw

G = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GODOT = os.environ.get('GODOT', 'C:/Users/itadori-tran/Downloads/Godot_v4.7.2-stable_win64.exe/Godot_v4.7.2-stable_win64_console.exe')
W, H = 1280, 720
CAM = np.array((0.0, 45.6, 68.2))
# cong trinh lon / day dai: khong xet chong hinh voi nhau (van xet nguoi bi chung che)
LON = re.compile(r'^(tuong_thanh|cong|cong_mo|cong_bac|rao|nha_|tram|tuu_lau|chuong|day_den|co_\d|co$|quay_ve|dinh_qc|tuong)')
# do nho trang tri sat dat (co, bui, la): bo qua han
BO = re.compile(r'^(kom_|bui_|la_|soi_|nen)')
# nhin xuyen duoc (rao go thua, day den): khong tinh la che
XUYEN = re.compile(r'^(rao$|day_den)')
NGUONG_DO, NGUONG_NGUOI, GAN = .22, .30, 1.0


def khoa(ten): return re.sub(r'_\d{3}$', '', ten)


def chieu(cam, p):
    """diem the gioi -> (x, y) man hinh 1280x720 (fov doc, giu chieu cao nhu Godot mac dinh)."""
    a = np.radians(cam['goc']); R = np.array([[1, 0, 0], [0, np.cos(a), -np.sin(a)], [0, np.sin(a), np.cos(a)]])
    q = R.T @ (np.asarray(p, float) - CAM); f = 1 / np.tan(np.radians(cam['fov']) / 2)
    return ((q[0] / -q[2]) * f * H / 2 + W / 2, H / 2 - (q[1] / -q[2]) * f * H / 2)


def khung(cam, lo, hi):
    ds = [chieu(cam, (x, y, z)) for x in (lo[0], hi[0]) for y in (lo[1], hi[1]) for z in (lo[2], hi[2])]
    xs, ys = [d[0] for d in ds], [d[1] for d in ds]
    return (min(xs), min(ys), max(xs), max(ys))


def dt(r): return max(0., r[2] - r[0]) * max(0., r[3] - r[1])
def giao(a, b): return dt((max(a[0], b[0]), max(a[1], b[1]), min(a[2], b[2]), min(a[3], b[3])))


_than = {}
def than_nguoi(anh, co):
    """hop than nguoi (bo phan trong suot) trong khung 160px, doi ra don vi the gioi tuong doi chan."""
    if anh not in _than:
        im = np.array(Image.open(G + '/' + anh.replace('res://', '')).convert('RGBA'))[..., 3]
        O = 160; a = np.zeros((O, O), bool)
        for c in range(im.shape[1] // O): a |= im[O:2 * O, c * O:(c + 1) * O] > 60     # hang 1: dung nhin xuong
        ys, xs = np.nonzero(a); _than[anh] = (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)
    x0, y0, x1, y1 = _than[anh]; ps, TI = 0.0416667, 0.68; sx, sy = ps * .88 * co * TI, ps * 1.05 * co * TI
    yc = 60 * ps * 1.05 * co * TI
    return ((x0 - 80) * sx, yc + (80 - y1) * sy, (x1 - 80) * sx, yc + (80 - y0) * sy)   # x trai, y duoi, x phai, y tren


def main():
    a = [x for x in sys.argv[1:] if not x.startswith('--')]
    giay = float(sys.argv[sys.argv.index('--giay') + 1]) if '--giay' in sys.argv else 180.
    for o in ('--giay', '--bo'):
        if o in sys.argv: a = [x for x in a if x != sys.argv[sys.argv.index(o) + 1]]
    canh = os.path.abspath(a[0]); res = 'res://' + os.path.relpath(canh, G).replace('\\', '/')
    out = os.path.join(tempfile.gettempdir(), 'soat_canh.json')
    if os.path.exists(out): os.remove(out)
    subprocess.run([GODOT, '--headless', '--path', G, '--fixed-fps', '30', '-s', 'tools/soat_canh.gd', '--', res, out, str(giay)],
                   capture_output=True, timeout=900)
    d = json.load(open(out, encoding='utf8')); cam = d['cam']
    vat = [v for v in d['vat'] if not BO.match(khoa(v['ten'])) and not XUYEN.match(khoa(v['ten']))
           and max(v['hi'][0] - v['lo'][0], v['hi'][2] - v['lo'][2]) < 15]                 # tuong bao, vong rao: khung phu ca ban do, bo
    for v in vat: v['r'] = khung(cam, v['lo'], v['hi']); v['k'] = khoa(v['ten'])
    bo_cap = [tuple(c.split(':')) for c in (sys.argv[sys.argv.index('--bo') + 1].split(',') if '--bo' in sys.argv else [])]
    def co_y(p, q): return any((p.startswith(x) and q.startswith(y)) or (p.startswith(y) and q.startswith(x)) for x, y in bo_cap)
    loi = []                                                                        # (loai, chu, [khung ve])
    # 1. do chong hinh
    for i, p in enumerate(vat):
        for q in vat[i + 1:]:
            if (LON.match(p['k']) and LON.match(q['k'])) or co_y(p['k'], q['k']): continue
            if LON.match(p['k']) or LON.match(q['k']):
                nho, lon = (q, p) if LON.match(p['k']) else (p, q)
                if lon['z'] > nho['z'] + .3 and giao(p['r'], q['r']) / max(dt(nho['r']), 1) > .5:   # do nho bi cong trinh che quá nua
                    loi.append(('DO BI CHE', f"{nho['ten']} bi {lon['ten']} che {giao(p['r'], q['r']) / dt(nho['r']):.0%}", [nho['r']]))
                continue
            g = giao(p['r'], q['r']) / max(min(dt(p['r']), dt(q['r'])), 1)
            tr, sa = (p, q) if p['z'] >= q['z'] else (q, p)
            an = giao(p['r'], q['r']) / max(dt(sa['r']), 1)                       # phan do sau bi che
            if g > NGUONG_DO and (tr['z'] - sa['z'] <= 3.5 or an > .5):          # gan nhau (den sau tung) hoac do sau mat quá nua; xa hon = lop lang binh thuong
                loi.append(('DO CHONG HINH', f"{tr['ten']} ({tr['x']:.1f},{tr['z']:.1f}) de len {sa['ten']} ({sa['x']:.1f},{sa['z']:.1f}) {g:.0%}", [p['r'], q['r']]))
                continue
            # do sau cham dinh do truoc -> trong nhu dat len tren (rom nam tren mai leu)
            a_, b_ = sa['r'], tr['r']; hx = (min(a_[2], b_[2]) - max(a_[0], b_[0])) / max(min(a_[2] - a_[0], b_[2] - b_[0]), 1)
            if hx > .5 and dt(a_) < .7 * dt(b_) and b_[1] - 8 <= a_[3] <= b_[1] + .25 * (b_[3] - b_[1]):   # do sau nho hon (xe sau xe: binh thuong)
                loi.append(('TRONG NHU DAT LEN', f"{sa['ten']} ({sa['x']:.1f},{sa['z']:.1f}) cham dinh {tr['ten']} ({tr['x']:.1f},{tr['z']:.1f}), trong nhu nam tren", [a_, b_]))
    # 2-4. nguoi
    dung = []
    for n in d['nguoi']:
        t = than_nguoi(n['anh'], n['co'])
        for j, p in enumerate(n['diem']):
            if p['giay'] <= 0: continue
            r = khung(cam, (p['x'] + t[0], t[1], p['z']), (p['x'] + t[2], t[3], p['z']))
            dung.append((n['ten'], p, r))
            if p['cham']: loi.append(('NGUOI XUYEN DO', f"{n['ten']} diem {j} ({p['x']:g},{p['z']:g}) dung trong {', '.join(p['cham'])}", [r]))
            for v in vat:
                g = giao(r, v['r']) / max(dt(r), 1)
                if g < NGUONG_NGUOI: continue
                if v['z'] > p['z'] + .2: loi.append(('NGUOI BI CHE', f"{n['ten']} diem {j} ({p['x']:g},{p['z']:g}) bi {v['ten']} che {g:.0%}", [r, v['r']]))
                elif not LON.match(v['k']) and p['z'] - v['z'] < 3.5 and p['nhin'] != 'len' and dt(v['r']) < 2.5 * dt(r):   # do nho (den, cot) - sap lon sau nguoi ban la binh thuong   # quay mat vao do (doc bang, boc hang): co y                   # nguoi dung chan ngay truoc do (ba gia truoc den da)
                    loi.append(('NGUOI CHAN DO', f"{n['ten']} diem {j} ({p['x']:g},{p['z']:g}) dung chan truoc {v['ten']} {g:.0%}", [r, v['r']]))
    for i, (a_, p, r) in enumerate(dung):
        for b_, q, s in dung[i + 1:]:
            if a_ != b_ and np.hypot(p['x'] - q['x'], p['z'] - q['z']) < GAN and min(p['giay'], q['giay']) >= 3:
                loi.append(('NGUOI CHEN NHAU', f"{a_} ({p['x']:g},{p['z']:g}) sat {b_} ({q['x']:g},{q['z']:g})", [r, s]))
    for v in d['va_cham']:
        if v['khung'] >= 3: loi.append(('NGUOI XUYEN DO', f"{v['cap']} luc di, quanh ({v['x']:.1f},{v['z']:.1f}), {v['khung']} khung", []))
    # bao + anh
    print(f"Soat {os.path.basename(canh)}: {len(vat)} do, {len(d['nguoi'])} nguoi, mo phong {giay:g} giay")
    if not loi: print('  KHONG CO LOI')
    for l in loi: print(f"  [{l[0]}] {l[1]}")
    nen = Image.open(a[1]).convert('RGB').resize((W, H)) if len(a) > 1 else Image.new('RGB', (W, H), (40, 40, 46))
    dr = ImageDraw.Draw(nen)
    if len(a) == 1:
        for v in vat: dr.rectangle(v['r'], outline=(110, 110, 120)); dr.text((v['r'][0] + 2, v['r'][1] + 1), v['k'], fill=(150, 150, 160))
    for i, l in enumerate(loi):
        for r in l[2]: dr.rectangle(r, outline=(255, 40, 40), width=2)
        if l[2]: dr.text((l[2][0][0] + 2, l[2][0][1] + 2), str(i + 1), fill=(255, 255, 0), stroke_width=2, stroke_fill=(0, 0, 0))
    anh = os.path.join(G, 'gen_ai', f"soat_{os.path.splitext(os.path.basename(canh))[0]}.png")
    nen.save(anh); print('  anh:', anh)
    return loi


if __name__ == '__main__':
    main()
