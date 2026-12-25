"""Giáo nam, hướng xuống / lên: dọn vệt AI vẽ dính ở khung vung nhanh, dán lại cây thương thật; dò mũi thương mọi khung (cách làm: tools/don_giao_nam.py).
python tools/don_giao_nam_huong.py south|north [đoạn,..] [do ảnh] -> gen_ai/don_moi/kim_giao/moi/<đoạn>/sach_<hướng>/NN.png + kiem.json [x, y (56 điểm sau mũi), lệch, góc 0 = lên]"""
import sys, os, json, math; sys.path.insert(0, 'tools')
from don_giao_nam import *
import don_giao_nam as dn, chieu_giao_nam_huong as ch
SEEDD = {'south': {'n1': 3, 'n2': 2, 'n3': 2, 'q2': 2, 'q5': 2}, 'north': {'n1': 3, 'n2': 3, 'q3': 2, 'q5': 3, 'g3': 3}}
VETD = {'south': {'n1': {6: (48, 125, 261), 7: (183, 66, 53), 8: (200, 101, 91)}, 'n2': {1: (201, 141, 115), 2: (110, 174, 209), 3: (59, 148, 262), 4: 0}, 'n3': {2: (201, 124, 76), 3: (139, 174, 175)}, 'q2': {3: (58, 154, 258), 4: (57, 144, 258), 5: 0}, 'q5': {3: (148, 32, 348), 4: (55, 176, 252), 5: 0}, 'g1': {4: 0, 5: 0, 6: 0}, 'q6': {5: 0, 6: 0}, 'h5': {6: (133, 201, 180)}},
        'north': {'n1': {3: (53, 135, 287), 4: (73, 185, 243), 5: (199, 165, 87), 6: 0}, 'n2': {1: (141, 115, 330), 2: (93, 193, 243), 3: (73, 185, 256)}, 'q3': {3: (93, 188, 237)}, 'q5': {2: (69, 185, 245), 3: (52, 120, 290)}, 'g1': {4: 0, 5: 0, 6: 0, 7: 0}, 'h1': {2: 0, 3: (73, 183, 251)}, 'q2': {2: (104, 194, 235), 3: (200, 171, 115), 4: 0, 5: 0}, 'h5': {6: (161, 60, 18)}, 'n3': {5: (203, 97, 50), 6: (128, 66, 2)}}}      # đoạn: {khung: (mũi x, y, góc)}; 0 = máy dò đúng rồi
CHOTD = {'south': {}, 'north': {('q5', 4): (65, 110, 290), ('h5', 7): (123, 84, 0)}}      # (đoạn, khung): (mũi x, y, góc)
XOA = {'south': {}, 'north': {('h5', 7): [(100, 0, 150, 84)]}}      # (đoạn, khung): [ô xóa hẳn x0, y0, x1, y1]
HEN = {'south': {'g3': [(6, 20, 180, 16)], 'g4': [(0, 1, 180, 16)], 'h3': [(4, 20, 180, 16)], 'h4': [(0, 0, 180, 16), (1, 20, 172, 16)], 'n3': [(3, 20, 180, 20)], 'm2': [(4, 20, 0, 12)], 'm3': [(0, 2, 0, 12)]},
       'north': {'h3': [(4, 5, 225, 40), (7, 20, 0, 24)], 'm4': [(1, 20, 180, 16)], 'm5': [(0, 5, 184, 20), (9, 9, 0, 30)], 'q4': [(1, 20, 272, 16)], 'q6': [(4, 4, 340, 30), (9, 9, 30, 24)], 'g1': [(2, 2, 60, 24)], 'g4': [(8, 8, 344, 30)], 'h4': [(1, 2, 0, 24)], 'h5': [(8, 20, 0, 24)], 'n3': [(7, 20, 0, 20)], 'm3': [(2, 6, 0, 8), (7, 20, 180, 12)], 'm2': [(2, 20, 0, 12)]}}      # đoạn: (từ khung, tới khung, góc, sai khác): mắt nhìn thấy góc này
def doc(h, c, k): a = np.array(Image.open(f'{G}{c}/{h}_{SEEDD[h].get(c, 1)}/{k:02d}.png').convert('RGBA')); a[a[..., 3] < 128] = 0; a[a[..., 3] > 0, 3] = 255; return a
def do_nhanh(a, hen=None):      # dò lưỡi thép chỉ quanh tua đỏ: góc thưa 12 độ trước rồi mới dò kỹ; lưỡi phải chìa ra xa tua
    from scipy import fft as sf
    d_ = (a[..., 0] > 150) & (a[..., 1] < 70) & (a[..., 2] < 80) & (a[..., 3] > 0); L, n = nd.label(nd.binary_dilation(d_, O, 3))
    if not n: return 128, 128, 0, 99.
    z = np.bincount(L[d_], minlength=n + 1); z[0] = 0; y, x = np.nonzero((L == z.argmax()) & d_); y0, x0, y1, x1 = y.min() - 62, x.min() - 62, y.max() + 63, x.max() + 63; H, W = y1 - y0, x1 - x0; q = np.zeros((H, W, 3), np.float32); q[:] = (0, 255, 0); ya, xa, yb, xb = max(0, y0), max(0, x0), min(a.shape[0], y1), min(a.shape[1], x1); c = a[ya:yb, xa:xb]; q[ya - y0:yb - y0, xa - x0:xb - x0] = np.where(c[..., 3:] > 0, c[..., :3], (0, 255, 0)); D_ = np.zeros((H, W), bool); D_[y - y0, x - x0] = 1; xa_ = nd.distance_transform_edt(~D_)
    S = (sf.next_fast_len(H, real=True), sf.next_fast_len(W, real=True)); F2, FA = sf.rfft2((q ** 2).sum(-1), S), sf.rfft2(q, S, axes=(0, 1)); best = {}
    def thu(g):
        g %= 360
        if g in best or (hen and abs((g - hen[0] + 180) % 360 - 180) > hen[1]): return
        m = MAU[g]; k = (m[..., 3] > 0).astype(np.float32); T = m[..., :3] * k[..., None]; e = (sf.irfft2(F2 * np.conj(sf.rfft2(k, S)) - 2 * (FA * np.conj(sf.rfft2(T.astype(np.float32), S, axes=(0, 1)))).sum(-1), S)[:H - 69, :W - 69] + (T ** 2).sum()) / k.sum(); u = math.radians(g); yy, xx = np.mgrid[:e.shape[0], :e.shape[1]]; bx, by = np.clip(np.round(xx + 35 - 26 * math.sin(u)).astype(int), 0, W - 1), np.clip(np.round(yy + 35 + 26 * math.cos(u)).astype(int), 0, H - 1); e = np.where(xa_[by, bx] < 7, e, e + 9000); i = np.unravel_index(e.argmin(), e.shape); best[g] = (float(e[i]), i[1] + 35 + x0, i[0] + 35 + y0)
    [thu(g) for g in range(0, 360, 12 if not hen else 4)]
    for g0 in sorted(best, key=lambda g: best[g][0])[:3]: [thu(g0 + v) for v in (-8, -4, 4, 8)]
    g = min(best, key=lambda g: best[g][0]); return best[g][1], best[g][2], g, max(0, best[g][0]) ** .5
def dau_(a):      # ô quanh tóc + chùm lông mũ: chỗ này trắng là lông, không phải vệt chém
    r = a[..., :3].astype(int); m = (a[..., 3] > 0) & (r.max(-1) < 75) & (r.max(-1) - r.min(-1) < 22); L, n = nd.label(nd.binary_dilation(m, O, 2)); z = np.bincount(L[m], minlength=n + 1); z[0] = 0; f = [(v, i) for i, v in enumerate(z) if v > 60]; i = min(f, key=lambda q: np.nonzero((L == q[1]) & m)[0].mean())[1] if f else z.argmax()
    y, x = np.nonzero((L == i) & m); yc, xc = int(np.median(y)), int(np.median(x)); return slice(max(0, yc - 38), yc + 26), slice(max(0, xc - 32), xc + 33)
def motd(v):
    h, c, k = v; a = doc(h, c, k); sai = 0.
    for x0, y0, x1, y1 in XOA[h].get((c, k), []): a[y0:y1, x0:x1] = 0
    if k in VETD[h].get(c, {}):
        x, y, g = VETD[h][c][k] or do_nhanh(a)[:3]; o = don(a, x, y, g, dau_(a)); T = dan_thuong((ch.W, ch.H), x, y, g); T.alpha_composite(Image.fromarray(o)); a = np.array(T)
    else: L, n = nd.label(a[..., 3] > 0, O); z = np.bincount(L.ravel(), minlength=n + 1); z[0] = 0; a[L != z.argmax()] = 0; x, y, g, sai = (*CHOTD[h][(c, k)], 0) if (c, k) in CHOTD[h] else do_nhanh(a, next(((g_, b_) for k0, k1, g_, b_ in HEN[h].get(c, []) if k0 <= k <= k1), None))
    os.makedirs(f'{G}{c}/sach_{h}', exist_ok=True); Image.fromarray(a).save(f'{G}{c}/sach_{h}/{k:02d}.png'); u = math.radians(g); return c, k, [round(float(x) - 56 * math.sin(u), 1), round(float(y) + 56 * math.cos(u), 1), round(float(sai), 1), int(g)]
if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    h = sys.argv[1]; C = sys.argv[2].split(',') if len(sys.argv) > 2 and sys.argv[2] != 'het' else [c for c in ch.NOI if os.path.exists(f'{G}{c}/{h}_1/20.png')]; T = [(h, c, k) for c in C for k in range(21)]
    with ProcessPoolExecutor(int(os.environ.get('NHAN', 6))) as ex: R = list(ex.map(motd, T, chunksize=4))
    K = {}; [K.setdefault(c, []).append(q) for c, k, q in R]
    for c, q in K.items(): json.dump(q, open(f'{G}{c}/sach_{h}/kiem.json', 'w'))
    if 'do' in sys.argv:
        ra = sys.argv[sys.argv.index('do') + 1]; KS = [k for k in range(13)] if 'vet' not in sys.argv else [int(v) for v in os.environ.get('KS', '1,2,3,4,5,6,7,8').split(',')]; V = Image.new('RGB', (len(KS) * 150, len(C) * 160), (64, 78, 60)); d = ImageDraw.Draw(V); cx, cy = 53, (44 if h == "south" else 50)
        for r, c in enumerate(C):
            for i, k in enumerate(KS): a = Image.open(f'{G}{c}/sach_{h}/{k:02d}.png').crop((cx, cy, cx + 150, cy + 160)); X, Y = i * 150, r * 160; V.paste(a, (X, Y), a); q = K[c][k]; u = math.radians(q[3]); f = lambda s: (X + q[0] + s * math.sin(u) - cx, Y + q[1] - s * math.cos(u) - cy); d.line((*f(20), *f(56)), fill='cyan'); d.ellipse((f(56)[0] - 2, f(56)[1] - 2, f(56)[0] + 2, f(56)[1] + 2), outline='magenta'); d.text((X + 2, Y + 1), f'{c}/{k} {q[3]} {q[2]:.0f}', fill='yellow')
        V.save(ra)
