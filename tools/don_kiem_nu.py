"""Dọn vệt trắng AI vẽ lẫn trong các đoạn múa của kiếm nữ, dán lại thanh kiếm thật. python tools/don_kiem_nu.py -> moi/<đoạn>/sach/NN.png + kiem.json;  thêm 'soi ảnh' để xem các khung đã dọn"""
import sys, os, json, math; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
import do_kiem_nu as dk
G = 'gen_ai/don_moi/kim_kiem/moi/'; O = np.ones((3, 3))
# khung có vệt trắng: (chắn tay x, y, góc) gõ tay khi máy dò nhầm; None = máy dò
VET = {'l1': {3: None, 4: (117, 183, 200), 5: (99, 175, 258), 6: None, 7: None}, 'l3': {2: None, 3: None, 4: None}, 'l4': {4: None, 5: None}, 'l5': {5: None, 6: None, 7: None}, 'l8': {2: (115, 179, 236), 3: None, 4: None, 5: None}, 'l9': {1: None, 2: None, 3: None, 4: None, 5: None, 6: None}, 'l10': {2: None, 3: None}, 'l11': {3: (162, 165, 88)}, 'l12': {1: None, 2: (105, 163, 184), 3: (95, 151, 252)}, 'l13': {3: None, 4: None, 5: None, 6: None}, 'l15': {6: (167, 166, 88), 7: None}, 'l16': {2: None, 3: (167, 161, 97), 4: (152, 127, 17)}, 'l18': {2: (154, 158, 88), 3: None}, 'l22': {2: None}, 'l23': {1: (137, 161, 117), 2: (135, 158, 117)}, 'l7': {3: (160, 182, 95), 4: (100, 175, 255), 5: (95, 165, 274)}}
T36, T39 = (138, 158, 118), (93, 148, 250); CHOT = {**{('l4', k): T36 for k in range(6, 21)}, **{('l23', k): T36 for k in range(3, 21)}, **{('l24', k): T36 for k in (0, 1, 2)}, ('l5', 0): T36, ('l5', 4): (155, 173, 50), ('l24', 6): (97, 146, 230), **{('l24', k): T39 for k in range(7, 21)}, **{('l25', k): T39 for k in range(4)}, **{('l12', k): T39 for k in range(4, 21)}, **{('l13', k): T39 for k in range(3)}}      # máy dò nhầm: gõ tay
VA = {('l7', 4): 1, ('l1', 3): 1, ('l1', 4): 1, ('l11', 3): 1, ('l12', 2): 1, ('l16', 3): 2, ('l18', 2): 1}      # khung mất chân: thân AI vá (moi/va) nằm dưới, nét gốc nằm trên
SEED = {'l7': 2}; CAT = {('l1', 3): [(158, 0, 256, 172)], ('l1', 4): [(156, 0, 256, 224)], ('l1', 5): [(0, 181, 112, 224), (0, 197, 256, 224)]}      # ô xóa hẳn
def dai_(a, co_vet=1):      # vùng vệt: mảng phẳng sáng >= 40 điểm rồi loang qua các điểm sáng kề, không vượt viền tối
    r = a[..., :3].astype(int); al = a[..., 3] > 0; lanh = r[..., 2] >= r[..., 0] - 8; vang = al & (r[..., 0] > 190) & (r[..., 2] < 120); yv, xv = np.nonzero(vang); xd = np.median(xv[yv < yv.min() + 12]); sang = al & lanh & ((r.min(-1) > 120) | ((r[..., 2] > 180) & (r[..., 0] > 90) & (r[..., 1] < 190))); key = (r[..., 0] // 10) * 4096 + (r[..., 1] // 10) * 64 + r[..., 2] // 10; bad = np.zeros(al.shape, bool)
    for w in np.unique(key[sang]):
        L, n = nd.label((key == w) & sang, O); z = np.bincount(L.ravel(), minlength=n + 1); z[0] = 0
        for h in np.nonzero(z >= 40)[0]:
            yy, xx = np.nonzero(L == h)
            if not (xx.min() > xd - 30 and xx.max() < xd + 30 and yy.max() < 194 and z[h] < 260): bad[yy, xx] = 1
    return bad, sang
def mot(v):
    c, k = v; s = SEED.get(c, 1); f = f'{G}{c}/east_{s}/{k:02d}.png'; a = np.array(Image.open(f).convert('RGBA')); q = dk.do(f); x, y, g, sai = q[0], q[1], q[5], q[4]
    if (c, k) in CHOT: x, y, g = CHOT[(c, k)]
    if k in VET.get(c, {}):
        if VET[c][k]: x, y, g = VET[c][k]
        bad, sang = dai_(a); u = math.radians(g); dx, dy = math.sin(u), -math.cos(u); yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]; s_ = (xx - x) * dx + (yy - y) * dy; t = abs((xx - x) * dy - (yy - y) * dx); kg = (s_ > 2) & (s_ < 46) & (t < 4.5)
        bad = nd.binary_dilation(bad, O, 60, mask=sang | bad) if bad.any() else bad; a[bad | kg] = 0; [a.__setitem__((slice(y0, y1), slice(x0, x1)), 0) for x0, y0, x1, y1 in CAT.get((c, k), [])]; L, n = nd.label(a[..., 3] > 0, O); z = np.bincount(L.ravel(), minlength=n + 1); z[0] = 0; a[L != z.argmax()] = 0
        A = Image.fromarray(a); T = Image.new('RGBA', A.size); T.paste(dk.xoay(g), (round(x) - 65, round(y) - 65)); T.alpha_composite(A); a = np.array(T); B = f'{G}va/{c}_{k:02d}_{VA.get((c, k), 0)}_0.png'
        if (c, k) in VA and os.path.exists(B): B = Image.open(B).convert('RGBA'); B.putalpha(B.split()[3].point(lambda v_: 255 * (v_ > 110))); B.paste((0, 0, 0, 0), (0, 0, 256, 0 if (c, k) == ('l1', 3) else 164)); B.alpha_composite(Image.fromarray(a)); a = np.array(B)
    else: L, n = nd.label(a[..., 3] > 0, O); z = np.bincount(L.ravel(), minlength=n + 1); z[0] = 0; a[z[L] < 40] = 0
    os.makedirs(f'{G}{c}/sach', exist_ok=True); Image.fromarray(a).save(f'{G}{c}/sach/{k:02d}.png'); return c, k, [float(x), float(y), round(float(sai), 1), int(g)]
if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    C = [c for c in os.listdir(G) if c[0] == 'l' and os.path.exists(f'{G}{c}/east_1/20.png')]; soi = 'soi' in sys.argv; CH = [a[5:].split(',') for a in sys.argv if a[:5] == 'doan=']; C = CH[0] if CH else C; T = [(c, k) for c in C for k in range(21) if not soi or k in VET.get(c, {})]
    with ProcessPoolExecutor(10) as ex: R = list(ex.map(mot, T, chunksize=2))
    if not soi:
        D = {}
        for c, k, q in R: D.setdefault(c, []).append(q)
        for c, q in D.items(): json.dump(q, open(f'{G}{c}/sach/kiem.json', 'w')); print(c, ' '.join(f'{i}:{int(v[0])},{int(v[1])},{v[3]}/{v[2]:.0f}' for i, v in enumerate(q)))
    else:
        W = Image.new('RGB', (9 * 210, -(-len(R) // 9) * 2 * 190), (64, 78, 60)); d = ImageDraw.Draw(W)
        for i, (c, k, q) in enumerate(R):
            for m, f in enumerate((f'{G}{c}/east_{SEED.get(c, 1)}/{k:02d}.png', f'{G}{c}/sach/{k:02d}.png')):
                a = Image.open(f).convert('RGBA').crop((40, 60, 210, 224)); X, Y = i % 9 * 210, (i // 9 * 2 + m) * 190; a = a.resize((197, 190), 0); W.paste(a, (X, Y), a)
            d.text((X + 2, Y - 188), f'{c}/{k} {q[0]:.0f},{q[1]:.0f},{q[3]} e{q[2]:.0f}', fill='yellow')
        W.save(sys.argv[2])
