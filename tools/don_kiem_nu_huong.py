"""Dọn vệt trắng, dán lại kiếm thật cho các đoạn hướng xuống / lên của kiếm nữ (cách làm như tools/don_kiem_nu.py).
python tools/don_kiem_nu_huong.py south|north [đoạn,..] -> moi/<đoạn>/sach_<hướng>/NN.png + kiem.json;  soi: python ... south soi ảnh [đoạn,..]"""
import sys, os, json, math; sys.path.insert(0, 'tools')
from don_kiem_nu import *
import don_kiem_nu as dn
R = range
VETD = {'south': {'l1': (1, 2, 3, 4), 'l3': (5, 6), 'l5': (5, 6), 'l7': (3, 4, 5, 6), 'l8': (2, 3, 4, 5), 'l9': (1, 2, 3), 'l10': (3, 4), 'l12': (1, 2, 3, 4), 'l13': (4,), 'l15': (5, 6, 7), 'l16': (2, 3, 4, 5), 'l18': (3, 4), 'l23': (3, 4), 'l24': (5, 6), 'l25': (6,), 'k1': tuple(R(3, 19)), 'k3': (6, 7, 8, 9, 10)},
        'north': {'l1': (3, 4, 5), 'l3': (7, 8), 'l5': (2, 3, 4), 'l7': (1, 2, 3, 4, 5), 'l8': (2, 3, 4, 5), 'l9': (3, 4, 5), 'l10': (3, 4, 5), 'l11': (1, 2), 'l13': (5,), 'l15': (9, 10), 'l16': (1, 2), 'l18': (1, 2, 3), 'l23': (5, 6), 'k1': tuple(R(7, 16))}}
CHOTD = {'south': {('l1', 2): (96, 152, 243), ('l3', 6): (121, 106, 0), ('l5', 5): (97, 151, 237), ('l7', 5): (93, 148, 249), ('l7', 6): (92, 149, 258), ('l8', 3): (154, 147, 102), ('l9', 3): (126, 175, 180), ('l12', 1): (138, 148, 76), ('l12', 2): (114, 154, 177), ('l12', 3): (96, 142, 225), ('l12', 4): (95, 141, 225), ('l15', 6): (113, 139, 220), ('l16', 3): (152, 141, 109), ('l24', 5): (101, 155, 178), ('l24', 6): (96, 145, 223), ('l8', 1): (92, 148, 266), ('l11', 1): (145, 127, 27), ('l11', 4): (111, 152, 190), **{('l2', k): (127, 157, 180) for k in range(4, 21)}, **{('l3', k): (127, 157, 180) for k in range(4)}},
         'north': {('l1', 4): (153, 185, 207), ('l1', 5): (172, 171, 107), ('l5', 3): (132, 184, 260), ('l5', 4): (172, 173, 125), ('l7', 1): (93, 150, 277), ('l7', 2): (97, 161, 242), ('l7', 3): (110, 143, 312), ('l8', 2): (109, 171, 240), ('l10', 3): (166, 169, 79), ('l10', 4): (122, 140, 2), ('l10', 5): (103, 152, 227), ('l11', 1): (105, 146, 279), ('l11', 2): (158, 153, 72), ('l13', 5): (159, 181, 105), ('l15', 9): (159, 153, 78), ('l15', 10): (159, 151, 74), ('l16', 1): (113, 121, 322), ('l18', 1): (163, 159, 85), ('l18', 2): (117, 139, 304), ('l18', 3): (102, 150, 227), ('l23', 5): (138, 161, 141), ('l23', 6): (145, 159, 135), **{('l3', k): (128, 150, 178) for k in range(1, 7)}, **{('l2', k): (134, 121, 348) for k in range(3, 21)}, **{('l23', k): (111, 131, 272) for k in range(4)}, ('l11', 0): (100, 155, 228), ('l12', 4): (158, 146, 75)}}      # (đoạn, khung): (chắn tay x, y, góc) gõ tay khi máy dò nhầm
TIMD = {('north', 'l5', 3): [(0, 0, 106, 224), (0, 173, 128, 224), (0, 190, 256, 224)], ('north', 'l5', 4): [(0, 184, 256, 224)]}      # ô xóa các điểm màu tím (tà vệt trùng màu tóc)
VAD = {('north', 'l7', 2): 1, ('north', 'l8', 2): 1, ('north', 'l15', 9): 1, ('north', 'l23', 5): 1, ('north', 'l1', 4): 2, ('north', 'l5', 4): 1, ('south', 'l1', 2): 1, ('south', 'l5', 5): 1, ('south', 'l7', 5): 1, ('south', 'l8', 3): 1, ('south', 'l16', 3): 1, ('south', 'l15', 6): 1, ('south', 'l24', 5): 1}      # khung mất chân: bản AI vá (moi/va/<hướng>_...) nằm dưới, nét gốc nằm trên
VAY = {}; KEP = {('north', 'l1', 4), ('south', 'l16', 3), ('south', 'l8', 3)}      # KEP: bản vá vẽ thêm một lưỡi kiếm, bỏ đi
THO = os.environ.get('THO')      # VAY: chỉ lấy phần vá dưới hàng này; THO=1: chưa ghép phần vá
SEEDD = {'south': {}, 'north': {}}
_bm = {}
def la(h, c, a):      # điểm có màu không thấy ở các khung sạch cùng đoạn (vệt tím, vệt xám), gom mảng >= 25 điểm
    if (h, c) not in _bm:
        from scipy.spatial import cKDTree; q = np.concatenate([(lambda b: b[b[..., 3] > 128][:, :3])(np.array(Image.open(f'{G}{c}/{h}_{SEEDD[h].get(c, 1)}/{k:02d}.png').convert('RGBA'))) for k in (0, 12, 14, 16, 18, 20)]); _bm[(h, c)] = cKDTree(np.unique(q, axis=0))
    d = _bm[(h, c)].query(a[..., :3].reshape(-1, 3))[0].reshape(a.shape[:2]); m = (d > 9) & (a[..., 3] > 0) & (a[..., 0].astype(int) - a[..., 1] > 18) & (a[..., 2].astype(int) - a[..., 1] > 18); L, n = nd.label(m, O); z = np.bincount(L.ravel(), minlength=n + 1); z[0] = 0; return z[L] >= 25
def nho(h, c, k):      # kết quả dò lần trước (dò mất lâu); xóa kiem.json để dò lại
    p = f'{G}{c}/sach_{h}/kiem.json'
    if (h, c, 'n') not in _bm: _bm[(h, c, 'n')] = json.load(open(p)) if os.path.exists(p) else None
    q = _bm[(h, c, 'n')]; return q and [q[k][0], q[k][1], 0, 0, q[k][2], q[k][3]]
def motd(v):
    h, c, k = v; f = f'{G}{c}/{h}_{SEEDD[h].get(c, 1)}/{k:02d}.png'; a = np.array(Image.open(f).convert('RGBA')); a[a[..., 3] < 128] = 0; a[a[..., 3] > 0, 3] = 255; tay = c[0] == 'k'; x = y = g = sai = 0.
    if not tay: q = [*CHOTD[h][(c, k)][:2], 0, 0, 0, CHOTD[h][(c, k)][2]] if (c, k) in CHOTD[h] else nho(h, c, k) or dk.do(f); x, y, g, sai = q[0], q[1], q[5], q[4]; x, y, g = CHOTD[h].get((c, k), (x, y, g))
    if k in VETD[h].get(c, ()):
        dy_ = 194 - (172 if h == 'south' else 200) + 6 if 0 else 0; b = a if h == 'north' else np.roll(a, 28, 0); bad, sang = dai_(b)
        if h == 'south': bad, sang = np.roll(bad, -28, 0), np.roll(sang, -28, 0)
        kg = np.zeros(a.shape[:2], bool); bad |= la(h, c, a)
        if tay: r_ = a[..., :3].astype(int); al = a[..., 3] > 0; th = al & (r_.max(-1) - r_.min(-1) > 26) & (r_.min(-1) < 190); L, n = nd.label(nd.binary_dilation(th, O, 2) & al, O); lon = L == np.bincount(L[th]).argmax(); d_ = nd.distance_transform_edt(~(lon & th)); yy, xx = np.nonzero(lon & th); by, bx = yy.max(), xx[yy > yy.max() - 8]; Y_, X_ = np.mgrid[:a.shape[0], :a.shape[1]]; bad = al & (d_ > 4) & ~((Y_ > by - 10) & (Y_ <= by + (12 if h == 'south' else 6)) & (X_ >= bx.min() - 2) & (X_ <= bx.max() + 2)); sang = bad
        if not tay: u = math.radians(g); dx, dy = math.sin(u), -math.cos(u); yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]; s_ = (xx - x) * dx + (yy - y) * dy; t = abs((xx - x) * dy - (yy - y) * dx); kg = (s_ > 2) & (s_ < 46) & (t < 4.5)
        goc = a.copy(); bad = nd.binary_dilation(bad, O, 60, mask=sang | bad) if bad.any() else bad; a[bad | kg] = 0; tim = (a[..., 0].astype(int) - a[..., 1] > 6) & (a[..., 2].astype(int) - a[..., 1] > 6); [a[y0:y1, x0:x1].__setitem__(tim[y0:y1, x0:x1], 0) for x0, y0, x1, y1 in TIMD.get((h, c, k), [])]; L, n = nd.label(a[..., 3] > 0, O); z = np.bincount(L.ravel(), minlength=n + 1); z[0] = 0; m_ = a[..., :3].min(-1) < 130; z = np.bincount(L.ravel(), weights=m_.ravel(), minlength=n + 1); z[0] = 0; a[L != z.argmax()] = 0; than = a[..., 3] > 0; lap = nd.binary_fill_holes(nd.binary_closing(np.pad(than, 4), O, 2))[4:-4, 4:-4] & ~than & (goc[..., 3] > 0) & (goc[..., :3].min(-1) > 90); a[lap] = goc[lap]
        if not tay: A = Image.fromarray(a); T = Image.new('RGBA', A.size); T.paste(dk.xoay(int(g)), (round(x) - 65, round(y) - 65)); T.alpha_composite(A); a = np.array(T)
        B = f'{G}va/{h}_{c}_{k:02d}_{VAD.get((h, c, k), 0)}_0.png'
        if os.path.exists(B) and not THO: B = Image.open(B).convert('RGBA'); B.putalpha(B.split()[3].point(lambda v_: 255 * (v_ > 110))); B.paste((0, 0, 0, 0), (0, 0, 256, VAY.get((h, c, k), 138 if h == 'south' else 166))); B = np.array(B); B[(s_ > 6) & (s_ < 60) & (t < 10) & (B[..., :3].min(-1) > 110) & ((h, c, k) in KEP)] = 0; B = Image.fromarray(B); B.alpha_composite(Image.fromarray(a)); a = np.array(B)
    else: L, n = nd.label(a[..., 3] > 0, O); z = np.bincount(L.ravel(), minlength=n + 1); z[0] = 0; a[z[L] < 40] = 0
    os.makedirs(f'{G}{c}/sach_{h}', exist_ok=True); Image.fromarray(a).save(f'{G}{c}/sach_{h}/{k:02d}.png'); return c, k, [float(x), float(y), round(float(sai), 1), int(g)]
if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    h = sys.argv[1]; soi = len(sys.argv) > 2 and sys.argv[2] == 'soi'; j = 4 if soi else 2; C = sys.argv[j].split(',') if len(sys.argv) > j else sorted((c for c in os.listdir(G) if c[0] in 'lk' and os.path.exists(f'{G}{c}/{h}_1/20.png')), key=lambda c: (c[0], int(c[1:]))); T = [(h, c, k) for c in C for k in range(21) if not soi or k in VETD[h].get(c, ())]
    with ProcessPoolExecutor(10) as ex: R_ = list(ex.map(motd, T, chunksize=2))
    if not soi:
        D = {}
        for c, k, q in R_: D.setdefault(c, []).append(q)
        for c, q in D.items(): json.dump(q, open(f'{G}{c}/sach_{h}/kiem.json', 'w')); print(c, ' '.join(f'{i}:{int(v[0])},{int(v[1])},{v[3]}/{v[2]:.0f}' for i, v in enumerate(q)))
    else:
        o = (30, 30, 226, 210) if h == 'south' else (30, 44, 226, 224); W = Image.new('RGB', (9 * 196, -(-len(R_) // 9) * 2 * 182), (64, 78, 60)); d = ImageDraw.Draw(W)
        for i, (c, k, q) in enumerate(R_):
            for m, f in enumerate((f'{G}{c}/{h}_{SEEDD[h].get(c, 1)}/{k:02d}.png', f'{G}{c}/sach_{h}/{k:02d}.png')): a = Image.open(f).convert('RGBA').crop(o); X, Y = i % 9 * 196, (i // 9 * 2 + m) * 182; W.paste(a, (X, Y), a)
            d.text((X + 2, Y - 180), f'{c}/{k} {q[0]:.0f},{q[1]:.0f},{q[3]} e{q[2]:.0f}', fill='yellow')
        W.save(sys.argv[3])
