"""Đàn trong 5 chiêu: mỗi khung mượn vùng đàn đã chỉ tay ở đòn thường (tools/lap_tay_sua.json, mục combo) hoặc ở khung chiêu đã chỉ (mục chieu), chọn khung nguồn có hình cây đàn khớp nhất.
  python tools/dan_chieu.py <người>      -> gen_ai/trang_bi/vu_khi/<người>/the_kn*.pkl"""
import json, pickle, sys; sys.path.insert(0, 'tools')
import numpy as np, numba as nb
import do_vu_khi as dv, lap_tay as lt, lap_tay_chieu as c
@nb.njit(fastmath=True)
def bam(N, P, M, x0, x1, y0, y1, b=1, t=1e9):
    X = Y = 0; n = len(P); H, W = N.shape[:2]
    for dy in range(y0, y1, b):
        for dx in range(x0, x1, b):
            e = 0.
            for i in range(n):
                x, y = P[i, 0] + dx, P[i, 1] + dy
                if x < 0 or y < 0 or x >= W or y >= H or N[y, x, 3] < 128: e += 300; continue
                e += min(300., abs(N[y, x, 0] - M[i, 0]) + abs(N[y, x, 1] - M[i, 1]) + abs(N[y, x, 2] - M[i, 2]))
                if e > t * n: break
            e /= n
            if e < t: t = e; X = dx; Y = dy
    return t, X, Y
def nguon(ng):
    J = json.load(open('tools/lap_tay_sua.json', encoding='utf8'))[ng]; L = []
    da = set()
    for muc in ('chieu', 'combo'):
        for o, v in J.get(muc, {}).items():
            if not v: continue
            z = (o.split()[0], *map(int, o.split()[1].split(':'))) if muc == 'chieu' else ('combo', *map(int, o.split(':'))); F = c._khung(ng, z)
            if F.tobytes() in da: continue
            da.add(F.tobytes()); m = lt._vung(v['vung'], F.shape[:2]) & (F[..., 3] > 127); ys, xs = np.nonzero(m)
            if len(ys) < 60: continue
            i = np.random.default_rng(1).permutation(len(ys))[:260]; A = np.nonzero(F[..., 3] > 127); L.append((z, v, np.c_[xs, ys][i], F[ys, xs, :3][i].astype(np.int64), ((A[1].min() + A[1].max()) / 2, A[0].max())))
    return L
def _mot(x):
    ng, O, L = x; R = {}; ra = []
    for o in O:
        F = c._khung(ng, o).astype(np.int64); A = np.nonzero(F[..., 3] > 127); cx, cy = (A[1].min() + A[1].max()) / 2, A[0].max(); tot = []
        for z, v, P, M, (sx, sy) in L: dx, dy = int(cx - sx), int(cy - sy); tot.append((*bam(F, P[:50], M[:50], dx - 26, dx + 27, dy - 26, dy + 27, 2), z, v, P, M) if z != o else (-99., 0, 0, z, v, P, M))      # thô rồi mới tinh
        tot.sort(key=lambda t: t[0]); tot = [(*bam(F, P, M, dx - 2, dx + 3, dy - 2, dy + 3), z, v) if z != o else (0., 0, 0, z, v) for _, dx, dy, z, v, P, M in tot[:12]]
        e, dx, dy, z, v = min(tot, key=lambda t: t[0] - 8 * (t[3][0] != 'combo')); ra.append((round(float(e)), o, z)); q = lambda p: (np.array(p).reshape(-1, 2) + (dx, dy)).ravel().tolist(); x1, y1, x2, y2 = q(v['dan']); g = float(np.arctan2(y2 - y1, x2 - x1)); d = np.hypot(x2 - x1, y2 - y1) / (57 if ng == 'tho_dan_nu' else 65); d = 1. if d > .85 else d
        R[o] = [1 - e / 100, (x1 + x2) / 2, (y1 + y2) / 2, g, 1., 1., {'a': float(np.clip(d, .7, 1)), 'dan': [q(p) for p in v['vung']], 'che': v['co'][0], 'giu': [q(p) for p in v.get('giu', [])], 'co': v['co'], 'goc': g}]
    return R, ra
def lam(ng):
    from multiprocessing import Pool; L = nguon(ng); D = c.doan(ng); O = sorted({o for v in D.values() for o in v}); R = {}; ra = []
    with Pool(5) as p:
        for a, b in p.imap_unordered(_mot, [(ng, O[i::5], L) for i in range(5)]): R.update(a); ra += b
    for t in sorted({o[0] for o in O}): cot = dv.tam(ng, t)[3]; pickle.dump({r: [R.get((t, r, q)) for q in range(cot)] for r in sorted({o[1] for o in O if o[0] == t})}, open(f'{dv.D}{ng}/the_{t}.pkl', 'wb'))
    ra.sort(reverse=True); print(ng, len(R), 'khung, khớp kém nhất', ra[:40])
if __name__ == '__main__': lam(sys.argv[1])
