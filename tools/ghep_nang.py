"""Ghép bài chém nặng của chiêu 2 kiếm nam thành một clip liền: nk/east_1/00..NN.png + kiem.json. Xóa vệt trắng AI vẽ sẵn (ngoài khung thân chỉ giữ thanh kiếm). python tools/ghep_nang.py"""
import sys, os, json, math; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image
from scipy import ndimage as nd
from scipy import fft as sf
G = 'gen_ai/don_moi/kim_kiem_nam/moi/';
# mẫu kiếm đủ dài (74 điểm) cắt từ chính bộ khung này
M = Image.open(G + 'c3/east_1/19.png').convert('RGBA').crop((114, 32, 142, 113)); _a = np.array(M); _a[78:, :] = np.where(_a[78:, :, 0:1] < 60, 0, _a[78:, :]); M = Image.fromarray(_a); B_, C_ = 190, 95
def xoay(g): b = Image.new('RGBA', (B_, B_)); b.paste(M, (C_ - 14, C_ - 78)); return b.resize((B_ * 8, B_ * 8), 0).rotate(-g, Image.NEAREST).resize((B_, B_), 0)
SZ = (432, 480); _F = {}
def do(f):
    if not _F:
        for g in range(0, 360, 3): t = np.array(xoay(g)); k = (t[..., 3] > 0).astype(np.float32); T = t[..., :3].astype(np.float32) * k[..., None]; _F[g] = (np.conj(sf.rfft2(k, SZ)), np.conj(sf.rfft2(T, SZ, axes=(0, 1))), float((T ** 2).sum()), float(k.sum()))
    a = np.array(Image.open(f).convert('RGBA')).astype(np.float32); h, w = a.shape[:2]; A = np.zeros((h + B_, w + B_, 3), np.float32); A[:] = (0, 255, 0); al = a[..., 3:] / 255; A[C_:C_ + h, C_:C_ + w] = a[..., :3] * al + np.array((0, 255, 0)) * (1 - al); F2, FA = sf.rfft2((A ** 2).sum(-1), SZ), sf.rfft2(A, SZ, axes=(0, 1)); best = (1e9,)
    for g, (K, T, tt, n) in _F.items():
        r = (sf.irfft2(F2 * K - 2 * (FA * T).sum(-1), SZ)[:h, :w] + tt) / n; i = np.unravel_index(np.argmin(r), r.shape)
        if r[i] < best[0]: best = (float(r[i]), g, i[1], i[0])
    return int(best[2]), int(best[3]), int(best[1]), best[0] ** .5
RA = G + 'nk/east_1/'
DAY = [('c3/east_1', (5, 7, 9, 11, 13)), ('n1/east_1', range(1, 12)), ('n2/east_1', range(1, 14)), ('n3/east_3', range(1, 9)), ('n4/east_1', (1, 2, 4, 5, 6)), ('n5/east_1', (1, 2, 3, 4, 5, 7, 9)), ('n6/east_1', range(1, 9)), ('n6/east_2', (4,)), ('n6/east_1', (9, 10, 11, 12)), ('n7/east_1', range(2, 11)), ('n8/east_1', (1, 2, 4, 6, 8, 10, 13, 16)), ('c2/east_2', (29, 30, 31, 35, 40))]
THAN = {('n1/east_1', 3): (83, 143), ('n1/east_1', 4): (87, 161), ('n1/east_1', 5): (86, 157), ('n1/east_1', 6): (90, 149), ('n1/east_1', 7): (88, 141), ('n2/east_1', 8): (76, 158), ('n2/east_1', 9): (79, 147), ('n2/east_1', 10): (82, 148), ('n4/east_1', 2): (86, 146), ('n4/east_1', 3): (86, 163), ('n4/east_1', 4): (86, 160), ('n6/east_1', 9): (98, 164), ('n6/east_1', 10): (95, 161), ('n6/east_2', 4): (86, 169), ('n8/east_1', 3): (80, 160)}
DEM = [(c, k) for c, ks in DAY for k in ks]; BU = {('n2/east_1', 8): (147, 133, 16)}      # khung mất kiếm: dán lại kiếm thật
GOC = {('n3/east_3', 3): 237, ('n3/east_3', 4): 267, ('n3/east_3', 5): 288, ('n3/east_3', 6): 306, ('n3/east_3', 7): 312, ('n3/east_3', 8): 315, ('n4/east_1', 1): 279, ('n4/east_1', 2): 255}
SAU = {('n1/east_1', 3), ('n4/east_1', 2)}      # kiếm nằm trước thân: giữ nguyên nét gốc
CHAN = {('n8/east_1', 3): 165}
def mot(v):
    i, (c, k) = v; x, y, g, sai = do(f'{G}{c}/{k:02d}.png'); a = np.array(Image.open(f'{G}{c}/{k:02d}.png').convert('RGBA')); a0 = a.copy()
    if (c, k) in GOC and abs((GOC[(c, k)] - g + 180) % 360 - 180) > 90:      # dò ngược đầu: chắn tay nằm ở phía mũi
        u = math.radians(g); x, y, g = x + math.sin(u) * 74, y - math.cos(u) * 74, (g + 180) % 360
    if (c, k) in BU: x, y, g = BU[(c, k)]
    if (c, k) in THAN:
        r = a[..., :3].astype(int); al = a[..., 3] > 0; yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]; u = math.radians(g); dx, dy = math.sin(u), -math.cos(u); s = (xx - x) * dx + (yy - y) * dy; t = abs((xx - x) * dy - (yy - y) * dx); kg = (s > 1) & (s < 82) & (t < 12) | (abs(s) < 6) & (t < 15); x0, x1 = THAN[(c, k)]; than = (xx >= x0) & (xx <= x1)
        key = (r[..., 0] // 6) * 4096 + (r[..., 1] // 6) * 64 + r[..., 2] // 6; bad = np.zeros(al.shape, bool)
        for w in np.unique(key[al]):
            m = (key == w) & al
            if r[m].mean() < 105: continue
            L, n = nd.label(m, np.ones((3, 3)))
            for h in range(1, n + 1):
                q_ = L == h; ng = (q_ & ~than).sum()
                if q_.sum() >= 24 and ng >= 4 and not (q_ & kg).sum() > .6 * q_.sum(): bad |= q_
        bad = bad | nd.binary_dilation(bad, iterations=1) & (r.min(-1) > 120); giu = al & than & ~bad & ~(kg if (c, k) not in BU else np.zeros_like(kg)); L, n = nd.label(giu); z = np.bincount(L.ravel(), minlength=n + 1); z[0] = 0; giu = z[L] >= 40 if (c, k) in SAU else L == z.argmax(); a[~giu] = 0; a[CHAN.get((c, k), 999):] = 0
        if (c, k) in SAU: giu = al & (than & ~bad | (s > -8) & (s < 78) & (t < np.where(abs(s) < 6, 15, 8.5))); L, n = nd.label(giu); z = np.bincount(L.ravel(), minlength=n + 1); z[0] = 0; a = a0; a[z[L] < 40] = 0
        else: A = Image.fromarray(a); T = Image.new('RGBA', A.size); T.paste(xoay(g), (round(x) - C_, round(y) - C_)); T.alpha_composite(A); a = np.array(T)
    Image.fromarray(a).save(f'{RA}{i:02d}.png'); u = math.radians(g); return [round(x, 1), round(y, 1), round(x + 74 * math.sin(u), 1), round(y - 74 * math.cos(u), 1), round(float(sai), 1), g]
if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    os.makedirs(RA, exist_ok=True)
    with ProcessPoolExecutor(10) as ex: o = list(ex.map(mot, enumerate(DEM)))
    json.dump(o, open(RA + 'kiem.json', 'w')); print(' '.join(f'{i}:{c[:2]}/{k}={q[5]}/{q[4]:.0f}' for i, ((c, k), q) in enumerate(zip(DEM, o))))
