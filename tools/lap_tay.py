"""Lắp vũ khí đang đeo vào tay lúc ra đòn (29/12/2026). Máy đã dò cây gốc nằm đâu ở từng khung (do_vu_khi.py); ở đây bóc cây gốc ra, vá chỗ thân bị che, rồi game vẽ cây mới vào đúng thế ấy.
   Miếng vá vk_<tấm>.png cùng cỡ tấm đòn: trong suốt = giữ nguyên, thân che vũ khí; mờ 85 = giữ nguyên, vũ khí nằm trước; 170 = xóa thành trống; 240 = màu vá là áo, 255 = màu vá khác.
   python tools/lap_tay.py thu <ra.png> <người> <tấm> <bậc,…> [hàng,…] [K]"""
import json, os, pickle, sys; sys.path.insert(0, 'tools')
import numpy as np, numba as nb
from PIL import Image
from scipy import ndimage as nd
import do_vu_khi as dv, vu_khi_bac as vb, mau_danh as md
K3, K4 = dv.K3, dv.K4; disk = lambda r: (lambda y, x: x * x + y * y <= r * r + r)(*np.mgrid[-r:r + 1, -r:r + 1])


# dải tua dài ở chuôi: lúc đeo thì buông xuống đẹp, lúc múa mà xoay cứng theo cây thì bay ngang mặt, nên khi ra đòn bỏ tua (dọc trục u, ngang trục v)
TUA = {'kim_giao_nu': {6: lambda u, v: (u < -5) & (v > 2.2)}, 'kim_kiem_nam': {b: lambda u, v: (u > 21) & (v > 3) for b in range(1, 7)},
       'kim_kiem': {1: lambda u, v: (v < -5.5) & (u > 9) | (v < -10) & (u > 2), 2: lambda u, v: (v < -12) | (u > 11) & (v < -5.5), 3: lambda u, v: (u > 14) & (v < -6), 4: lambda u, v: (v < -9) & (u > -9) | (u > 14) & (v < -5.5), 6: lambda u, v: (v < -11) | (v > 5) | (u > 20) & ((v < -6.5) | (v > -.5))},
       'thuy_quat': {1: lambda u, v: (u < -15) & (v > 3), 2: lambda u, v: (u < -14) & (v > 3), 3: lambda u, v: (u < -14) & (v > 3), 5: lambda u, v: (u < -17) & (v > 2), 6: lambda u, v: (u < -16) & (v > 3)},
       'hoa_dai_dao': {1: lambda u, v: (u < -34) & (v > 2)}, 'hoa_dai_dao_nu': {1: lambda u, v: (u < -20) & (v > 3), 4: lambda u, v: (u < -8) & (v > 3), 6: lambda u, v: (u < -12) & (v > 3.5)}, 'moc_gay': {2: lambda u, v: (v < -5) & (np.abs(u) < 21)}, 'tho_riu_nu': {6: lambda u, v: (u < -30) & (v > 4)}}


def mau(ng):      # số liệu cây gốc + bảy cây vẽ trong cùng một hệ toạ độ với nó
    G = dv.mau_goc(ng); g0 = vb.cay(ng, 0); b0, b1 = Image.fromarray(g0).getbbox(), Image.fromarray(G['T']).getbbox(); G['lech'] = np.array([b0[0] - b1[0], b0[1] - b1[1]], float)
    G['cay'] = [vb.lon4(vb.cay(ng, b)) for b in range(7)]; 
    for b, f in TUA.get(ng, {}).items(): A = G['cay'][b]; yy, xx = np.mgrid[:A.shape[0], :A.shape[1]]; q = (np.stack([xx, yy], -1) + .5) / 4 - .5 - G['lech'] - G['q0']; uv = q @ G['R'].T; A[f(uv[..., 0], uv[..., 1])] = 0; l, n = nd.label(A[..., 3] > 0, K3); z = np.bincount(l.ravel()); A[(z < 16 * 9)[l]] = 0
    if '_dan_' in ng:      # đàn: thân sáu bậc nằm lệch nhau quanh trục, dời cho trục thân trùng trục cây đàn gốc
        for b in range(1, 7): A = G['cay'][b]; yy, xx = np.nonzero(A[..., 3]); uv = ((np.stack([xx, yy], -1) + .5) / 4 - .5 - G['lech'] - G['q0']) @ G['R'].T; d = np.round(-4 * np.median(uv[np.abs(uv[:, 0]) < 15, 1]) * G['R'][1]).astype(int); G['cay'][b] = np.roll(np.pad(A, ((64, 64), (64, 64), (0, 0))), (d[1], d[0]), (0, 1)); G['cay'][b] = G['cay'][b][64:-64, 64:-64]
    ys, xs = np.nonzero(g0[..., 3]); T = Image.Transpose; dau = {None: (-1, 1), T.FLIP_TOP_BOTTOM: (-1, -1), T.FLIP_LEFT_RIGHT: (1, 1), T.ROTATE_180: (1, -1)}[vb.QUAY.get(ng)]; i = (xs * dau[0] + ys * dau[1]).argmax(); u = float(G['R'][0] @ (np.array([xs[i], ys[i]]) - G['lech'] - G['q0']))      # đuôi cán
    t = G['tay']; co = ng in dv.BO and len(t) > 5; G['tua'] = t.mean(0) if co else None
    if co: q = np.floor(t @ G['R'] + G['q0'] + .5).astype(int); G['tua_mau'] = np.median(G['T'][q[:, 1], q[:, 0], :3], 0).astype(int)
    if ng == 'thuy_quat_nam': G['nghieng'] = np.radians(57)      # quạt xếp vẽ chéo trong ô: trục thật của nó lệch chừng này so với trục ô
    G['ng'] = ng; G['duoi'] = 0. if 'tieu' in ng else u; G['tay_u'] = u - np.sign(u) * 8 if ng.split('_')[1] in ('kiem', 'quat') else 0.; G['dau_u'] = 0. if G['tay_u'] or 'tieu' in ng else float(G['st'][:, 0].max() if u < 0 else G['st'][:, 0].min()); return G


GOC_, OX = 48, 116      # 48 góc xoay, mỗi ô 116
def xoay(A4, G, g, a=1., det=1.):      # cây vẽ xoay tới góc g, tâm cây gốc nằm giữa ô: lấy trung bình 6 x 6 điểm con rồi bầu màu, viền ngoài luôn liền và đậm
    n = 6; o = OX; t = (np.arange(o * n) + .5) / n - o / 2; X, Y = np.meshgrid(t, t); c, s = np.cos(g), np.sin(g); u, v = X * c + Y * s, -X * s + Y * c; ng_ = G.get('nghieng', 0.) if det < 1 else 0.; c, s = np.cos(ng_), np.sin(ng_); u, v = (u * c + v * s) / a, (-u * s + v * c) / det; u, v = u * c - v * s, u * s + v * c; q = np.floor((np.stack([u, v], -1) @ G['R'] + G['q0'] + G['lech'] + .5) * 4).astype(int); L = lay(A4, q)
    k = L[..., 0].astype(np.int64) << 16 | L[..., 1].astype(np.int64) << 8 | L[..., 2]; k[L[..., 3] == 0] = -1; B = k.reshape(o, n, o, n).transpose(0, 2, 1, 3).reshape(o, o, n * n); kin = (B >= 0).mean(-1) >= .45; vien = kin & ~nd.binary_erosion(kin, K4); m = _bau(B, kin, vien); return np.stack([m >> 16, m >> 8 & 255, m & 255, kin * 255], -1).astype(np.uint8) * kin[..., None]
@nb.njit(cache=True)
def _bau(B, kin, vien):
    h, w, n = B.shape; M = np.zeros((h, w), np.int64)
    for y in range(h):
        for x in range(w):
            if not kin[y, x]: continue
            tot = 0
            for i in range(n):
                if B[y, x, i] < 0: continue
                d = 0
                for j in range(n): d += B[y, x, j] == B[y, x, i]
                if d > tot: tot = d; M[y, x] = B[y, x, i]
            if vien[y, x]:      # viền: màu đậm nhất quanh đó
                t = 10 ** 9
                for q in range(5):
                    a, b = y + (0, 0, 0, 1, -1)[q], x + (0, 1, -1, 0, 0)[q]
                    if a < 0 or b < 0 or a >= h or b >= w: continue
                    for i in range(n):
                        c = B[a, b, i]
                        if c < 0: continue
                        d = 0
                        for j in range(n): d += B[a, b, j] == c
                        l = (c >> 16) * 3 + (c >> 8 & 255) * 6 + (c & 255)
                        if d >= 3 and l < t: t = l; M[y, x] = c
    return M


def dia_phuong(G, p, hw):      # mỗi điểm ảnh của khung ứng với chỗ nào trên hình cây: (u, v) và toạ độ hình x4
    _, x, y, g, a, b = p[:6]; yy, xx = np.mgrid[:hw[0], :hw[1]].astype(float); X, Y = xx - x, yy - y; c, s = np.cos(g), np.sin(g); u, v = (X * c + Y * s) / a, (-X * s + Y * c) / b
    q = np.stack([u, v], -1) @ G['R'] + G['q0'] + G['lech'] + .5; return u, v, np.floor(q * 4).astype(int)
def lay(A, q):
    z = ((q >= 0) & (q < (A.shape[1], A.shape[0]))).all(-1); r = np.zeros(q.shape[:2] + (4,), np.uint8); r[z] = A[q[z][:, 1], q[z][:, 0]]; r[r[..., 3] < 128] = 0; return r


def hoa_van(F, S, m0, k, nn, u, v, G):      # từng lát dọc cây: hoa văn sáng tối của cây có hiện đúng chỗ đó không (tương quan, cho lệch 2 điểm), không phụ thuộc hai bên có cùng màu hay không
    mt = m0 & ~dv.BO[G['ng']](u, v) if G['ng'] in dv.BO else m0; ys, xs = np.nonzero(mt); kk = k[ys, xs]; w = 9; dem = lambda t=None: nd.uniform_filter1d(np.bincount(kk, t, minlength=nn).astype(float), w, mode='constant') * w
    P = np.pad(F[..., :3], ((2, 2), (2, 2), (0, 0))).astype(float); A = S[ys, xs, :3].astype(float); c = np.full(nn, -1.); n0 = dem(); n1 = np.maximum(n0, 1); ms = [dem(A[:, q]) for q in range(3)]; vs = sum(dem(A[:, q] ** 2) - ms[q] ** 2 / n1 for q in range(3))
    for dy, dx in ((0, 0), (0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1), (2, 0), (-2, 0), (0, 2), (0, -2)):
        t = P[ys + 2 + dy, xs + 2 + dx]; mf = [dem(t[:, q]) for q in range(3)]; vf = sum(dem(t[:, q] ** 2) - mf[q] ** 2 / n1 for q in range(3)); cv = sum(dem(t[:, q] * A[:, q]) - mf[q] * ms[q] / n1 for q in range(3)); c = np.maximum(c, cv / np.sqrt((vs + 300 * n0) * (vf + 300 * n0) + 1))
    return c, n0


def cham(F, p, G, tu_do=False):      # chấm lại một thế: bao nhiêu phần cây hiện rõ, trừ phần chìa ra chỗ trống không
    a = F[..., 3] > 127; u, v, q = dia_phuong(G, p, a.shape); S = lay(G['cay'][0], q); m0 = S[..., 3] > 0; lo, hi = int(np.floor(G['st'][:, 0].min())), int(np.ceil(G['st'][:, 0].max())); k = np.clip(np.round(u).astype(int), lo, hi) - lo
    if m0.sum() < 30: return -1.
    c, n0 = hoa_van(F, S, m0, k, hi - lo + 1, u, v, G); n = np.bincount(k[m0], minlength=len(c)); t = max(len(G['st']), 1); L = G['L'][dv.ngan(F[..., :3])]; thua = a & (np.abs(v) < 2.6) & ((u > hi + 2) & (u < hi + 26) | (u < lo - 2) & (u > lo - 26)) & (L > .12)      # cây còn thò dài hơn thế này
    d = (n * np.clip(c - .25, 0, .6)).sum() / t / .6 - .9 * (m0 & ~a).sum() / t - min(.5, .012 * thua.sum())
    if tu_do: return float(d)
    return float(d - .3 * abs(np.log(p[4] / .92)) - .15 * max(0, np.log(.75 / abs(p[5]))))
def noi(L):      # nối thế các khung cho liền: xoay quá nửa vòng trong một khung hay lật đầu lật đuôi đều bị phạt nặng
    s = L[0][:, 0].copy(); V = []
    for A, B in zip(L, L[1:]):
        d = np.hypot(A[:, None, 1] - B[None, :, 1], A[:, None, 2] - B[None, :, 2]) / 40; g = np.abs(np.angle(np.exp(1j * (A[:, None, 3] - B[None, :, 3])))); w = np.minimum(.1 * (d + g / 1.6) + .05 * (A[:, None, 5] * B[None, :, 5] < 0) + .15 * np.abs(np.log(A[:, None, 4] / B[None, :, 4])), .14) + .3 * np.clip((g - 2.2) / .5, 0, 1)
        t = s[:, None] - w; V.append(t.argmax(0)); s = t.max(0) + B[:, 0]
    j = [int(s.argmax())]
    for v in V[::-1]: j.append(int(v[j[-1]]))
    return j[::-1]
def _chon(x):      # một hàng: chấm lại các ứng viên rồi nối lại cho liền mạch
    ng, ten, r = x; K = pickle.load(open(f'{dv.D}{ng}/do_{ten}.pkl', 'rb'))[r]; A, cw, ch, cot = dv.tam(ng, ten); G = mau(ng); L = []; nho = {}
    for q in range(cot):
        if K[0][q] is None: L.append(None); continue
        F = A[r * ch:r * ch + ch, q * cw:q * cw + cw]; h = F.tobytes()
        if h not in nho: ys, xs = np.nonzero(F[..., 3] > 127); y0, x0 = max(ys.min() - 24, 0), max(xs.min() - 24, 0); C = F[y0:ys.max() + 25, x0:xs.max() + 25]; B = K[0][q].copy(); B[:, 0] = [cham(C, (p[0], p[1] - x0, p[2] - y0, *p[3:]), G) + .8 * p[0] for p in B]; nho[h] = B
        L.append(nho[h])
    co = [q for q in range(cot) if L[q] is not None]; j = noi([L[q] for q in co]); C = [None] * cot
    for q, t in zip(co, j): C[q] = L[q][t]
    return x, C
def chon(s, ten='combo', n=8):
    from multiprocessing import Pool; V = []; R = {}
    for ng in vb.ds(s):
        for t in (md.tam(ng) if ten == 'het' else [ten]): V += [(ng, t, r) for r in sorted(pickle.load(open(f'{dv.D}{ng}/do_{t}.pkl', 'rb')))]
    with Pool(int(n)) as p:
        for (ng, t, r), C in p.imap_unordered(_chon, V, 1): R.setdefault((ng, t), {})[r] = C
    for (ng, t), K in R.items():
        pickle.dump(K, open(f'{dv.D}{ng}/the_{t}.pkl', 'wb')); L = [p[0] for C in K.values() for p in C if p is not None]; print(ng, t, len(L), 'điểm', np.percentile(L, [2, 5, 10, 25, 50]).round(2), 'hàng yếu', [(r, round(float(np.mean([p[0] < .45 for p in K[r] if p is not None])), 2)) for r in sorted(K) if np.mean([p[0] < .45 for p in K[r] if p is not None] or [0]) > .15], flush=True)


def thay(ng, ten):      # thế của mọi khung: bản máy chọn, đã đè các khung chỉ tay
    f = f'{dv.D}{ng}/the_{ten}'; return pickle.load(open(f + '_sua.pkl' if os.path.exists(f + '_sua.pkl') else f + '.pkl', 'rb'))
def sua(ng, ten='combo'):      # đè các khung chỉ tay (tools/lap_tay_sua.json: đầu chuôi, đầu mũi) lên bản máy chọn, dò tinh quanh chỗ đã chỉ; khung giống hệt ở hàng khác theo cùng
    R = pickle.load(open(f'{dv.D}{ng}/the_{ten}.pkl', 'rb')); V = json.load(open('tools/lap_tay_sua.json', encoding='utf8')).get(ng, {}).get(ten, {}); A, cw, ch, cot = dv.tam(ng, ten); G = mau(ng); P = [p for C in R.values() for p in C if p is not None and p[0] > .45]; a0, b0 = np.median([p[4] for p in P]), np.median([abs(p[5]) for p in P]); lo, hi = G['st'][:, 0].min(), G['st'][:, 0].max(); K = {}; fn = f'{dv.D}{ng}/the_{ten}_nho.pkl'; NHO = pickle.load(open(fn, 'rb')) if os.path.exists(fn) else {}
    khung = lambda r, q: A[r * ch:r * ch + ch, q * cw:q * cw + cw]
    for o, v in V.items():
        r, q = map(int, o.split(':')); F = khung(r, q); h = F.tobytes()
        if v == 0: K[h] = None; continue
        if 'dan' in v:      # đàn: chỉ tay cả vùng cây cũ (tools/dan_chi_tay.py)
            x1, y1, x2, y2 = v['dan']; d = np.hypot(x2 - x1, y2 - y1) / (57 if ng == 'tho_dan_nu' else 65); d = 1. if d > .85 else d; K[h] = [.5, (x1 + x2) / 2, (y1 + y2) / 2, float(np.arctan2(y2 - y1, x2 - x1)), 1., 1., {'a': float(np.clip(d, .7, 1)), 'dan': v['vung'], 'che': v['co'][0], 'giu': v.get('giu', []), 'co': v['co'], 'goc': float(np.arctan2(y2 - y1, x2 - x1))}]; continue
        if set(v) == {'nang'}: K[h] = [*R[r][q][:6], {'nang': v['nang']}]; continue      # thế máy dò đã đúng, chỉ nâng cây lên
        ys, xs = np.nonzero(F[..., 3] > 127); y0, x0 = max(ys.min() - 30, 0), max(xs.min() - 30, 0); C = F[y0:ys.max() + 31, x0:xs.max() + 31]; ex = dict(ngan='n' in v.get('co', ''), giu='g' in v.get('co', ''), mat='m' in v.get('co', ''), trong='k' in v.get('co', ''), xam='x' in v.get('co', ''), con=v.get('con', []), chi='h' in v.get('co', ''), vang='v' in v.get('co', ''), nang=v.get('nang', 0), che='s' if 's' in v.get('co', '') else 't' if 't' in v.get('co', '') else '', xoa=v.get('xoa', []), an=v.get('an', []), quat='quat' in ng and bool(v.get('b')))
        if 'the' in v: p = R[r][q] if v['the'] == 'do' else [.5, v['the'][0], v['the'][1], np.radians(v['the'][2]), 1., 1.]; K[h] = [*map(float, p[:6]), {**ex, 'a': 1.}]; continue      # phi tiêu tròn: chỉ thẳng tâm, hay giữ thế máy dò mà đổi trước/sau
        if 'nhu' in v: r1, q1 = map(int, v['nhu'].split(':')); p = K[khung(r1, q1).tobytes()]; ex = {**p[6], 'xoa': v.get('xoa', p[6]['xoa'])}; UV = [list(p[1:6])]
        else:
            B, T = np.array(v['chuoi']), np.array(v['mui']); d = T - B if G['duoi'] < 0 else B - T; g = np.arctan2(d[1], d[0]); a = np.hypot(*d) / (hi - lo); u = lo if G['duoi'] < 0 else hi; x, y = B - u * a * np.array([np.cos(g), np.sin(g)]); b = v.get('b') or b0; k = [R[r][z][5] for z in range(max(q - 2, 0), min(q + 3, cot)) if R[r][z] is not None and R[r][z][0] > .4]; s = np.sign(sum(np.sign(k))) if k else 0; UV = [[x, y, g, a, b], [x, y, g, a, -b]]
        tot = None
        kn = (h, repr(UV)); UV = [] if kn in NHO else UV; tot = NHO.get(kn)      # đã dò tinh rồi thì thôi
        for i, z in enumerate(UV):
            z = np.array(z, float); g0 = z.copy(); f = lambda w: cham(C, (0, w[0] - x0, w[1] - y0, *w[2:]), G, True) - .012 * np.hypot(w[0] - g0[0], w[1] - g0[1]); d = f(z); buoc = np.array([1.5, 1.5, .06, .03 * z[3], 0]); gh = np.array([3.5, 3.5, .12, .07 * z[3], 1])
            for _ in range(3):
                doi = True
                while doi:
                    doi = False
                    for j in range(4):
                        for e in (1, -1):
                            w = z.copy(); w[j] += e * buoc[j]
                            if abs(w[j] - g0[j]) > gh[j]: continue
                            c = f(w)
                            if c > d + 1e-4: d, z, doi = c, w, True
                buoc = buoc / 2
            d += .05 * (len(UV) > 1 and np.sign(z[4]) == s)
            if tot is None or d > tot[0]: tot = (d, z)
        NHO[kn] = tot; K[h] = [float(tot[0]), *map(float, tot[1]), {**ex, 'a': float(np.clip(tot[1][3] / a0, .38, 1)) if ex['ngan'] else 1.}]
    n = 0
    for r in R:
        for q in range(cot):
            if R[r][q] is None: continue
            h = khung(r, q).tobytes()
            if h in K: R[r][q] = K[h]; n += 1
    pickle.dump(NHO, open(fn, 'wb')); pickle.dump(R, open(f'{dv.D}{ng}/the_{ten}_sua.pkl', 'wb')); print(ng, 'chỉ tay', len(V), 'khung, đè', n, flush=True)


def _vung(V, hw):      # các đa giác -> mặt nạ
    from PIL import ImageDraw; m = Image.new('L', hw[::-1]); d = ImageDraw.Draw(m)
    for p in V: d.polygon([(p[i], p[i + 1]) for i in range(0, len(p), 2)], fill=1, outline=1)
    return np.array(m) > 0
def _tach_dan(F, ex, ao, G_f=110):      # đàn: bóc đúng vùng đã chỉ tay, bàn tay và cổ tay áo sáng đè lên đàn thì giữ
    a = F[..., 3] > 127; val = F[..., :3].astype(int); r, g, b = val[..., 0], val[..., 1], val[..., 2]; V = _vung(ex['dan'], a.shape) if 'mat_na' not in ex else ex['mat_na']; s = ex['che'] == 's'; R = np.zeros((*a.shape, 4), np.uint8)
    da = a & (r > 190) & (g > 135) & (b > 100) & (r - b < 105); l, n = nd.label(da, K3); z = np.bincount(l.ravel()); da &= z[l] >= 5; da &= np.hypot(np.arange(a.shape[1])[None] - ex['tay'][0], np.arange(a.shape[0])[:, None] - ex['tay'][1]) < ex['tay'][2] if 'tay' in ex else True; giu = nd.binary_dilation(da, K4 if s else K3) & a | _vung([[p[0], p[1], p[2], p[1], p[2], p[3], p[0], p[3]] if len(p) == 4 else p for p in ex['giu']], a.shape)
    if 'l' in ex['co']: giu &= ~V
    bo = a & V & ~giu
    if 'f' in ex['co']: bo |= nd.binary_propagation(bo, K4, (a & nd.binary_dilation(V, disk(7)) & (r >= G_f) & (r - b >= 52) & ~giu) | bo)      # loang theo màu gỗ tới viền đen của tóc, tay áo
    con = a & ~bo; l, n = nd.label(con, K3); z = np.bincount(l.ravel()); bo |= con & nd.binary_dilation(V, disk(3)) & (z[l] < 16) & ~da; con &= ~bo      # vụn rời quanh đàn cũ
    manh = con & nd.binary_dilation(V, disk(3)) & ~nd.binary_opening(con, np.ones((2, 2))) & ~da & ~nd.binary_dilation(da, K3); bo |= manh; con &= ~manh      # vệt viền mảnh 1 điểm còn sót
    l, n = nd.label(con, K3); z = np.bincount(l.ravel()); dl = np.bincount(l.ravel(), da.ravel()); gan = np.bincount(l.ravel(), nd.binary_dilation(V, disk(5)).ravel()) > 0      # mảnh nhỏ rời hẳn khỏi thân, không phải bàn tay
    if s and 'p' not in ex['co'] or 'k' in ex['co']: vun = (con & ((z < 31) & (dl < 3) & gan)[l]); bo |= vun; con &= ~vun
    R[bo] = (0, 0, 0, 170)
    if s and 'v' not in ex['co']:
        if 'p' in ex['co']: xx = np.arange(a.shape[1])[None]; xt = np.where(V.any(1), V.argmax(1), 999)[:, None]; R[con & (xx > xt + 2)] = (0, 0, 0, 85)      # đàn đeo lưng nhìn nghiêng: tóc và áo bay phía sau nằm dưới đàn
        return R
    if not s: R[con & nd.binary_dilation(V, disk(30)) & ~giu] = (0, 0, 0, 85)
    if 'nua' in ex: hx, hy, nx, ny = ex['nua']; R[(R[..., 3] == 85) & ((np.arange(a.shape[1])[None] - hx) * nx + (np.arange(a.shape[0])[:, None] - hy) * ny < -3)] = 0      # cán, tua quạt ở phía sau bàn tay thì nằm dưới thân, khỏi vắt ngang mặt
    c = nd.binary_closing(np.pad(con, 9), disk(9))[9:-9, 9:-9]; g_ = ex['goc'] + np.pi / 2; H = [np.zeros_like(a), np.zeros_like(a)]
    for i, d in enumerate((1, -1)):      # chỉ vá chỗ có thân ở cả hai bên cây đàn
        for k in range(1, 26): dy, dx = int(round(d * k * np.sin(g_))), int(round(d * k * np.cos(g_))); q = np.zeros_like(a); q[max(0, dy):a.shape[0] + min(0, dy), max(0, dx):a.shape[1] + min(0, dx)] = con[max(0, -dy):a.shape[0] + min(0, -dy), max(0, -dx):a.shape[1] + min(0, -dx)]; H[i] |= q
    va = bo & c & H[0] & H[1]; va = nd.binary_opening(va, np.ones((2, 2))); l, n = nd.label(con | va, K3); z = np.bincount(l.ravel()); va &= z[l] > 60; roi = con & (z[l] < 30) & ~da & nd.binary_dilation(V, disk(4)); R[roi] = (0, 0, 0, 170); con &= ~roi
    if va.any():
        ng = con & ~giu; nguon = ng & nd.binary_erosion(con, K3); iy, ix = nd.distance_transform_edt(~nguon, return_distances=False, return_indices=True); ria = ng & ~nguon; jy, jx = nd.distance_transform_edt(~ria, return_distances=False, return_indices=True); mep = va & ~nd.binary_erosion(con | va, K4); iy, ix = np.where(mep, jy, iy), np.where(mep, jx, ix)
        R[va, :3] = F[iy[va], ix[va], :3]; R[va, 3] = 255 if ao is None else np.where(ao[iy[va], ix[va]], 240, 255)
    return R
def tach(F, p, G, ao=None):      # -> miếng vá của một khung
    ex = p[6] if len(p) > 6 else {}; ex = {} if set(ex) == {'nang'} else ex
    if 'dan' in ex: return _tach_dan(F, ex, ao)
    hop = np.zeros(F.shape[:2], bool)      # hop: ô phải xóa sạch, chỉ tay
    for x0, y0, x1, y1 in ex.get('xoa', []): hop[max(int(y0 + .5), 0):int(y1 + 1), max(int(x0 + .5), 0):int(x1 + 1)] = True
    an = np.zeros(F.shape[:2], bool)      # an: ô không vẽ cây mới
    for x0, y0, x1, y1 in ex.get('an', []): an[max(int(y0 + .5), 0):max(int(y1 + 1), 0), max(int(x0 + .5), 0):int(x1 + 1)] = True
    a = F[..., 3] > 127; h, w = a.shape; u, v, q = dia_phuong(G, p, a.shape); S = lay(G['cay'][0], q); m0 = S[..., 3] > 0; val = F[..., :3].astype(int); L = G['L'][dv.ngan(F[..., :3])]; D = nd.distance_transform_edt(~m0); hop0 = hop.copy(); hop &= (nd.binary_dilation(a & (np.ptp(val, axis=-1) < 32) & (val.max(-1) > 70), K3) & (val[..., 0] - val[..., 2] < 20) if G['ng'] != 'hoa_tieu4' else nd.binary_dilation(a & (val[..., 0] - val[..., 2] > 60) & (val[..., 1] > 95), K4)) if ex.get('xam') else a | ~a
    d1 = np.full(a.shape, 999); d2 = d1.copy()      # màu ở điểm này có gần màu cây gốc quanh chỗ đó (lệch 2 điểm) không
    for dy in range(-2, 3):
        for dx in range(-2, 3): t = np.roll(S, (dy, dx), (0, 1)); e = np.where(t[..., 3] > 0, np.abs(val - t[..., :3]).sum(-1), 999); d2 = np.minimum(d2, e); d1 = np.minimum(d1, e) if abs(dy) + abs(dx) < 2 else d1
    r = 7; than = nd.binary_opening(a & (D > 1.5), disk(2)); l, n = nd.label(than, K3)
    if n: z = np.bincount(l.ravel()); z[0] = 0; to = l == z.argmax(); than = np.isin(l, [i for i in range(1, n + 1) if z[i] > 60 and nd.distance_transform_edt(~to)[l == i].min() < 14])      # thân và khúc thân bị cây cắt rời
    kin = nd.binary_closing(np.pad(than, r), disk(r))[r:-r, r:-r] | than; trong = kin & a
    # từng lát dọc cây: chỗ nằm trên thân thì cây ở trước hay sau? So hai cách giải thích: màu giống hình cây, hay giống màu thân ngay cạnh đó
    x = trong & m0; U = np.round(u).astype(int); lo, hi = int(np.floor(G['st'][:, 0].min())), int(np.ceil(G['st'][:, 0].max())); k = np.clip(U, lo, hi) - lo; nn = hi - lo + 1
    c, n0 = hoa_van(F, S, m0, k, nn, u, v, G)
    khop = np.bincount(k[m0 & a], (d1[m0 & a] < 55).astype(float), minlength=nn); dem0 = np.bincount(k[m0], minlength=nn); khop = nd.uniform_filter1d(khop, 3) / np.maximum(nd.uniform_filter1d(dem0.astype(float), 3), .4)
    e = np.where(dem0 > 0, 2.2 * (c - .45) + 1.1 * (khop - .5), 0.) * np.minimum(dem0 / 2., 1); tr = np.where(np.bincount(k[x], minlength=nn) > 0, 1., .5); e = e * tr      # điểm "cây ở trước" của từng lát
    G['_e'] = e; e = e + G['muot'].get(F.tobytes(), 0.) if 'muot' in G else e      # 5 chiêu (lap_tay_chieu.py): góp điểm của mấy khung liền kề gần như đứng yên, cho chỗ trước sau khỏi chớp
    s1, s0 = e[0], 0.; B = np.zeros((nn, 2), int); gia = 1.3
    for i in range(1, nn): t1, t0 = max(s1, s0 - gia), max(s0, s1 - gia); B[i] = (int(s1 - gia > s0), int(s1 >= s0 - gia)); s1, s0 = t1 + e[i], t0
    f = np.zeros(nn, bool); z = s1 > s0
    for i in range(nn - 1, -1, -1): f[i] = z; z = bool(B[i, int(z)])
    if ex.get('che'): f[:] = ex['che'] == 't'
    G['_c'] = np.where(f, .9, .1); f = f[k]
    bo = trong & f & ((D <= 1) & (d2 < 130) | (D <= 2.5) & (d2 < 45) & (L > 0))      # trên thân
    ngoai = a & ~kin; lien = nd.binary_dilation(than, K3) & a; tay = ngoai & (d2 > 95) & (L < .05); l, n = nd.label(tay | lien, K3); giu = tay & np.isin(l, np.unique(l[lien])) & (l > 0); giu = nd.binary_opening(giu | lien, np.ones((2, 2))) & tay      # bàn tay, cánh tay đè lên cây
    l, n = nd.label(trong & (L > .5) & (D <= (3 if ex else 12)) | bo, K3); cham = np.unique(l[bo]); bo |= np.isin(l, cham[cham > 0]) & (l > 0) & f      # tua rua bay ngang thân
    bo |= ngoai & ~giu & (D <= 3) & f | ngoai & (D <= 1.5) & (d2 < 60)      # ngoài thân mà đúng chỗ đúng màu cây gốc: luôn bóc
    l, n = nd.label(ngoai & ~giu, K3)      # tua rua, mẩu dính liền cây mà nằm ngoài thân
    if n: cham = np.unique(l[bo & ngoai]); bo |= np.isin(l, cham[cham > 0]) & (D <= (4 if ex else 14)) & ((L > .1) | (D <= 5) & f)
    for bien, dau in ((lo, -1), (hi, 1)):
        z = (u - bien) * dau; g = np.abs(np.where(np.abs(u - bien) < 5, 1, 0)) * m0 > 0; o = f & a & (np.abs(v) < 3.4) & (z > 0) & (z < 22)
        if g.any() and o.any(): mc = S[g][:, :3].astype(int); o[o] = np.abs(val[o][:, None] - mc[None]).sum(-1).min(1) < 60; l, n = nd.label(o | (bo & (z > -4)), K3); ch_ = np.unique(l[bo & (z > -4)]); bo |= o & np.isin(l, ch_[ch_ > 0])
    if G['tua'] is not None and not (ex and 'kiem' in G['ng']):      # dải tua của cây gốc bay rời: mẩu nằm ngoài thân, gần chỗ buộc tua, đúng màu tua
        g = p[3]; tx, ty = p[1] + G['tua'][0] * p[4] * np.cos(g) - G['tua'][1] * p[5] * np.sin(g), p[2] + G['tua'][0] * p[4] * np.sin(g) + G['tua'][1] * p[5] * np.cos(g); yy, xx = np.mgrid[:h, :w]; gan = np.hypot(xx - tx, yy - ty) < 42; mt = np.abs(val - G['tua_mau']).sum(-1) < 120; bo |= (ngoai & ~giu) & (np.hypot(xx - tx, yy - ty) < 17) & (np.abs(val - G['tua_mau']).sum(-1) < 150); l, n = nd.label(ngoai & ~giu & ~bo, K3)
        if n: z, y1, y2 = np.bincount(l.ravel(), minlength=n + 1), np.bincount(l[gan], minlength=n + 1), np.bincount(l[mt], minlength=n + 1); ok = (z < 170) & (y1 > .7 * z) & (y2 > .45 * z); ok[0] = False; bo |= ok[l]
    if ex:
        r_, g_, b_ = val[..., 0], val[..., 1], val[..., 2]; da = nd.binary_dilation((r_ > 195) & (g_ > 135) & (g_ < 222) & (r_ - b_ > 28) & (r_ - g_ > 14) & (r_ - g_ < 75), disk(1)) & (np.abs(u - G['tay_u']) < 12)      # tay cầm
        if ex.get('che') == 't': bo |= trong & (D <= 1.5) & ~da
        if ex.get('che') == 's': tl = trong | nd.binary_closing(np.pad(nd.binary_opening(a & (L < .1) & (d2 > 45) | than, np.ones((2, 2))), 4), disk(4))[4:-4, 4:-4] & a & (L < .4); bo &= ~tl; hop &= ~trong if ex.get('giu') else hop
        if ex.get('quat'): bo |= ngoai & (D <= 2) & (nd.distance_transform_edt(~than) > 5)
        bo &= ~an | hop
        if ex.get('mat') or ex.get('chi'): bo = hop & a if ex.get('che') == 's' or ex.get('chi') else a & ~da & (m0 | (D <= 1.5) & (d2 < 90))      # cây cũ che mặt: chỉ xóa đúng hình cây, tóc và mặt hai bên để nguyên
    bo |= a & hop
    if G['ng'] == 'kim_giao': do = a & (val[..., 0] > 140) & (val[..., 1] < 75) & (val[..., 2] < 90); bo |= do | nd.binary_dilation(do, K3) & a & (val[..., 0] - np.maximum(val[..., 1], val[..., 2]) > 45) & (val[..., 1] < 90)      # người này chỉ tua giáo mới có màu đỏ
    ho = (bo & m0).sum() + (x & ~f).sum(); trat = (m0 & ~a).sum()      # số điểm giải thích được, số điểm cây chìa ra chỗ trống không
    if not ex and not G.get('chac') and ((bo & m0).sum() < .1 * m0.sum() or trat > .38 * m0.sum()): return None
    for x0, y0, x1, y1 in ex.get('con', []): bo[max(int(y0), 0):int(y1) + 1, max(int(x0), 0):int(x1) + 1] = False; f = f.copy(); f[max(int(y0), 0):int(y1) + 1, max(int(x0), 0):int(x1) + 1] = False      # con: ô giữ nguyên, cây mới nằm sau
    con = a & ~bo; l, n = nd.label(con, K3); z = np.bincount(l.ravel()); bo |= con & hop0 & (z[l] < 14); con &= ~bo; l, n = nd.label(con, K3)      # vụn rời
    if n and not ex.get('mat'): z = np.bincount(l.ravel()); zt = np.bincount(l[trong], minlength=n + 1) / np.maximum(z, 1); z[0] = 0; to = z.argmax(); g = nd.minimum(D, l, np.arange(n + 1)); lk = nd.mean(L, l, np.arange(n + 1)); xoa = np.array([i > 0 and i != to and (z[i] < 14 and g[i] < 26 or g[i] < 12 and z[i] < 90 and lk[i] > -.1 and (not ex or (zt[i] < .3 and G['ng'] != 'kim_kiem_nam') or G['ng'] == 'tho_riu') or g[i] < 4 and z[i] < 40 or bool(ex) and g[i] < 12 and (z[i] < 30 and zt[i] < .3 or G['ng'] == 'tho_riu' and z[i] < 260 and (zt[i] < .3 or lk[i] > .25))) for i in range(n + 1)]); bo |= xoa[l] & con; con &= ~bo
    if ex.get('vang'): va_ = a & (L > .25) & (D <= 12) & (val[..., 0] - val[..., 2] > 85); va_ = nd.binary_opening(va_ | bo, np.ones((2, 2))) & va_; bo |= va_ | nd.binary_dilation(va_, K4) & a & (D <= 12) & (L > 0); con &= ~bo      # phi tiêu vàng to hơn cây mới: lưỡi thừa cũng bóc
    if ex.get('mat'): l, n = nd.label(con, K3); z = np.bincount(l.ravel()); z[0] = 0; con &= z[l] > 25; bo |= a & ~con; r = 11
    kin = nd.binary_closing(np.pad(con, r), disk(r))[r:-r, r:-r]; va = bo & kin & ~(hop if ex.get('trong') else np.zeros_like(bo)); R = np.zeros((h, w, 4), np.uint8); truoc = f & (~(m0 & con & (d2 >= 70)) | bool(ex.get('chi'))) & ((D <= 2) | (u * np.sign(G['duoi']) < 4 if G['duoi'] else True)); R[con & truoc] = (0, 0, 0, 85); R[bo] = (0, 0, 0, 170)
    if G['dau_u'] and p[4] < .85 and not ex: R[(u * np.sign(G['dau_u']) < -abs(G['dau_u']) - 2) & (R[..., 3] == 0) & ~a] = (0, 0, 0, 30)      # cây chĩa về phía người xem: phần cán dư không vẽ
    if ex.get('che') == 's': va &= trong; R[an & ~a & (R[..., 3] == 0)] = (0, 0, 0, 30)
    elif ex: R[an & (R[..., 3] != 85) & (R[..., 3] < 170)] = (0, 0, 0, 30); R[an & a & ~bo, 3] = 0
    if va.any() and con.any():
        nguon = con & nd.binary_erosion(con, K3); nguon = nguon if nguon.any() else con; iy, ix = nd.distance_transform_edt(~nguon, return_distances=False, return_indices=True); mep = va & ~nd.binary_erosion(con | va, K4); ria = con & ~nguon; jy, jx = nd.distance_transform_edt(~ria, return_distances=False, return_indices=True) if ria.any() else (iy, ix); iy, ix = np.where(mep, jy, iy), np.where(mep, jx, ix)      # mép thân vá xong vẫn có viền đậm
        R[va, :3] = F[iy[va], ix[va], :3]; R[va, 3] = 255 if ao is None else np.where(ao[iy[va], ix[va]], 240, 255)
    return R


def nang(x, y, g, u, d):      # nâng cây lên d độ quanh chỗ tay cầm (cây xoay về phía trên), cho khỏi chìm xuống mép dưới khung
    if not d: return x, y, g
    hx, hy = x + u * np.cos(g), y + u * np.sin(g); s = 1 if (x - hx) < 0 else -1; g = g + s * np.radians(d); return hx - u * np.cos(g), hy - u * np.sin(g), g
def the(p, G):      # thế của cây -> (ô góc, lật, tâm x, tâm y): kiếm, quạt giữ chỗ tay cầm, cây dài giữ chính giữa
    _, x, y, g, a, b = p[:6]; ex = p[6] if len(p) > 6 else {}; e = ex.get('a', 1.); e = 1. if e > .84 else round(e * 10) / 10; u0 = G['tay_u'] * e; u = G['tay_u'] * (a - e) + (G['dau_u'] * (a - 1) if a < .85 and not ex else 0); x, y = x + u * np.cos(g), y + u * np.sin(g); x, y, g = nang(x, y, g, u0, ex.get('nang', 0)); lat = b < 0; g = np.pi - g if lat else g; k = int(round(g / (2 * np.pi) * GOC_)) % GOC_; return (k, float(e), ex['det']) if ex.get('det', 1) < 1 else k if e == 1 else (k, e), int(lat), int(np.floor(x + .5)), int(np.floor(y + .5))
_kho = {}
def o_xoay(ng, G, bac, k):
    if (ng, bac, k) not in _kho: _kho[ng, bac, k] = xoay(G['cay'][bac], G, k * 2 * np.pi / GOC_) if np.isscalar(k) else xoay(G['cay'][bac], G, k[0] * 2 * np.pi / GOC_, *k[1:])
    return _kho[ng, bac, k]
def ve(F, R, t, ng, G, bac):      # đúng phép tính của game (chien_dau/hinh.gdshader)
    W = F.copy(); A = R[..., 3]; W[A == 170] = 0; z = A >= 240; W[z, :3] = R[z, :3]; W[z, 3] = 255; T = W.copy(); k, lat, x, y = t; o = o_xoay(ng, G, bac, k); o = o[:, ::-1] if lat else o; h, w = A.shape; N = np.zeros((h + 2 * OX, w + 2 * OX, 4), np.uint8); Y, X = y - OX // 2 + OX, x - OX // 2 + OX
    if 0 <= Y <= h + OX and 0 <= X <= w + OX: N[Y:Y + OX, X:X + OX] = o
    N = N[OX:OX + h, OX:OX + w]; z = (N[..., 3] > 0) & ((F[..., 3] < 128) & (A != 30) | (A > 30)); W[z] = N[z]; return T, W


def _bang(x):
    ng, ten, bac, r = x; G = mau(ng); R = thay(ng, ten); A, cw, ch, cot = dv.tam(ng, ten); O = []; nho = {}
    for q in range(cot):
        if R[r][q] is None: O.append((None, 0)); continue
        F = A[r * ch:r * ch + ch, q * cw:q * cw + cw]; p = R[r][q]; h = F.tobytes() + repr(([round(float(z), 3) for z in p[:6]], p[6:])).encode()
        if h not in nho: m = tach(F, p, G); nho[h] = (F, 1) if m is None else (ve(F, m, the(p, G), ng, G, bac)[1], 0)
        O.append(nho[h])
    return r, O
def da_tay(X): r, g, b = (X[..., i].astype(int) for i in range(3)); return (X[..., 3] > 127) & (r > 185) & (g > 125) & (g < 230) & (b > 90) & (r - b > 26) & (r - b < 115) & (r - g > 12)


def tach_tay(F, p, G, *a):      # tach + giữ bàn tay: mảng da nhỏ sát cán mà hình gốc đang thấy thì nằm trước cây, không được bóc theo cây cũ
    m = tach(F, p, G, *a)
    if m is None or G['ng'].startswith(('tho_dan', 'hoa_tieu', 'kim_kiem')): return m
    u, v, q = dia_phuong(G, p, F.shape[:2]); S = lay(G['cay'][0], q); gan = S[..., 3] > 0; luoi = nd.binary_dilation(nd.binary_opening(np.pad(gan, 9), disk(4))[9:-9, 9:-9], disk(1)); l, n = nd.label(da_tay(F) & ~luoi, np.ones((3, 3))); z = np.bincount(l.ravel()); r, g, b = (F[..., i].astype(int) for i in range(3)); vien = (F[..., 3] > 127) & (r - b > 25) & (r > g) & (r > 70)
    if len(p) > 6 and p[6].get('cut'):      # cán cũ dài hơn cây mới: bỏ khúc đuôi thò ra ngoài người, sau chỗ cây mới hết
        D = (G['st'][:, 0].min() - u if G['duoi'] < 0 else u - G['st'][:, 0].max()) * p[4]; o = F[..., 3] > 127; c = o & (np.abs(v) < p[6]['cut']) & (D > -3) & (D < 32) & ~da_tay(F) & ~nd.binary_opening(np.pad(o, 9), disk(4))[9:-9, 9:-9]; m[c] = (0, 0, 0, 170)
    dau = np.zeros(u.shape, bool)
    if G['ng'].startswith('hoa_dai_dao'):      # mũi lưỡi đao màu hồng nhạt giống da: từ chỗ cây bắt đầu phình ra tới hết mũi thì không có bàn tay
        U = np.round(G['st'][:, 0]).astype(int); ro = {k: np.ptp(G['st'][U == k, 1]) for k in set(U)}; K = sorted(k for k in ro if ro[k] > 6); dau = u > K[0] if G['duoi'] < 0 else u < K[-1]
    o = F[..., 3] > 127; lo, hi = (u[gan].min(), u[gan].max()) if gan.any() else (0, 0); than = np.zeros(o.shape, bool); ln, nn = nd.label(o & (m[..., 3] == 0) & ~(gan & da_tay(F)), np.ones((3, 3)))
    if nn: zn = np.bincount(ln.ravel()); zn[0] = 0; than = np.isin(ln, np.nonzero(zn >= max(60, zn.max() * .3))[0])
    xa = nd.distance_transform_edt(~than) if nn else np.zeros(o.shape)
    for i in range(1, n + 1):
        t = l == i
        if dau[t].mean() > .5 or xa[t].min() > (3 if G['ng'] in ('hoa_dai_dao', 'tho_riu') else 7): continue      # xa thân người: mẩu lưỡi, mẩu tua của cây cũ
        if 'quat' not in G['ng'] and (u[t].mean() - lo if G['duoi'] < 0 else hi - u[t].mean()) * p[4] < 4.5: continue      # chót cán bịt vàng, không phải tay
        if not 5 <= z[i] <= 50 or np.abs(v[t]).min() > 2.5 or (m[t][:, 3] > 0).mean() < .25: continue      # không phải bàn tay, hoặc còn nguyên rồi
        if (gan & t).any() and da_tay(S)[gan & t].mean() > .5: continue      # nằm giữa lưỡi, mặt quạt: là màu của cây cũ
        c = t | nd.binary_dilation(t, K4) & vien
        if G['ng'] == 'thuy_quat': c |= nd.binary_closing(np.pad(c | (m[..., 3] == 0) & (F[..., 3] > 127), 9), disk(5))[9:-9, 9:-9] & nd.binary_dilation(t, disk(8)) & (F[..., 3] > 127) & ~luoi      # cổ tay nối liền ống áo
        m[c] = 0
    return m


def bang(ra, ng, ten='combo', bac=5, n=8):      # soi cả tấm đòn của một người với một bậc vũ khí; vạch đỏ = khung không thay được
    from multiprocessing import Pool; H = sorted(thay(ng, ten))
    with Pool(int(n)) as p: K = dict(p.imap_unordered(_bang, [(ng, ten, int(bac), r) for r in H], 1))
    al = np.any([x[..., 3] > 127 for O in K.values() for x, _ in O if x is not None], 0); y0, y1 = np.nonzero(al.any(1))[0][[0, -1]]; x0, x1 = np.nonzero(al.any(0))[0][[0, -1]]; w, h = min(x1 - x0 + 1, 130), min(y1 - y0 + 1, 120); cx, cy = (x0 + x1) // 2, (y0 + y1) // 2; x0, y0 = max(cx - w // 2, 0), max(cy - h // 2, 0); c = max(len(O) for O in K.values()); W = Image.new('RGB', (c * w, len(H) * h), (109, 130, 106))
    for i, r in enumerate(H):
        for j, (x, loi) in enumerate(K[r]):
            if x is not None: f = Image.fromarray(x[y0:y0 + h, x0:x0 + w]); W.paste(f, (j * w, i * h), f)
            if loi: W.paste((255, 0, 0), (j * w, i * h, j * w + w, i * h + 3))
    from PIL import ImageDraw; d = ImageDraw.Draw(W); R = thay(ng, ten)
    for i, r in enumerate(H):
        d.text((2, i * h + 14), str(r), fill=(255, 255, 0))
        for j in range(len(K[r])):
            if R[r][j] is not None: d.text((j * w + 2, i * h + 3), '%d' % round(R[r][j][0] * 100), fill=(255, 255, 255) if R[r][j][0] > .3 else (255, 160, 0))
    W.save(ra); print(ng, W.size, 'không thay được', sum(l for O in K.values() for _, l in O), 'trên', sum(x is not None for O in K.values() for x, _ in O))
def lat_cat(ra, ng, ten, hang='0', K=2):      # soi: lát nào máy cho là cây ở trước thân (xanh), ở sau (đỏ)
    G = mau(ng); R = thay(ng, ten); A, cw, ch, cot = dv.tam(ng, ten); O = []
    for r in map(int, hang.split(',')):
        for q in range(cot):
            p = R[r][q]
            if p is None: continue
            F = A[r * ch:r * ch + ch, q * cw:q * cw + cw]; tach_tay(F, p, G); c = G['_c']; u, v, z = dia_phuong(G, p, F.shape[:2]); m = lay(G['cay'][0], z)[..., 3] > 0; k = np.clip(np.round(u).astype(int) - int(np.floor(G['st'][:, 0].min())), 0, len(c) - 1); W = F.copy(); y = c[k]; W[m] = np.stack([np.where(y > .5, 0, 255), np.clip(y * 255, 0, 255), 0 * y, 255 + 0 * y], -1)[m].astype(np.uint8); O.append(np.concatenate([F, W], 0))
    T = np.concatenate(O, 1); W = Image.new('RGB', (T.shape[1], T.shape[0]), (109, 130, 106)); f = Image.fromarray(T); W.paste(f, (0, 0), f); K = int(K); W.resize((W.width * K, W.height * K), 0).save(ra)
def thu(ra, ng, ten, bac='3,6', hang='0', K=1):
    G = mau(ng); R = thay(ng, ten); A, cw, ch, cot = dv.tam(ng, ten); B = [int(x) for x in bac.split(',')]; O = []
    for r in map(int, hang.split(',')):
        for q in range(cot):
            p = R[r][q]
            if p is None: continue
            F = A[r * ch:r * ch + ch, q * cw:q * cw + cw]; m = tach_tay(F, p, G)
            if m is None: O.append([F] * (2 + len(B))); print('bỏ', r, q, end='; '); continue
            t = the(p, G); T, _ = ve(F, m, t, ng, G, 0); O.append([F, T] + [ve(F, m, t, ng, G, b)[1] for b in B])
    al = np.array([[x[..., 3] > 127 for x in o] for o in O]).any((0, 1)); y0, y1 = np.nonzero(al.any(1))[0][[0, -1]]; x0, x1 = np.nonzero(al.any(0))[0][[0, -1]]; w, h = x1 - x0 + 1, y1 - y0 + 1; W = Image.new('RGB', (len(O) * w, (2 + len(B)) * h), (109, 130, 106))
    for i, o in enumerate(O):
        for j, x in enumerate(o): f = Image.fromarray(x[y0:y1 + 1, x0:x1 + 1]); W.paste(f, (i * w, j * h), f)
    K = int(K); W.resize((W.width * K, W.height * K), 0).save(ra); print(W.size)

def soi(ra, ng, ten='combo', bac=5, o=None, K=3):      # soi các khung chỉ tay (hoặc danh sách hàng:cột): bên trái hình gốc, bên phải cầm cây mới
    G = mau(ng); R = thay(ng, ten); A, cw, ch, cot = dv.tam(ng, ten); O = []; K = int(K); from PIL import ImageDraw
    for z in (o.split(',') if o else [a for a, v in json.load(open('tools/lap_tay_sua.json', encoding='utf8'))[ng][ten].items() if v]):
        r, q = map(int, z.split(':')); F = A[r * ch:r * ch + ch, q * cw:q * cw + cw]; p = R[r][q]; m = None if p is None else tach_tay(F, p, G); W = F if m is None else ve(F, m, the(p, G), ng, G, int(bac))[1]; ys, xs = np.nonzero(F[..., 3] > 127); cx, cy = int(np.median(xs)), int(np.median(ys)); y0, x0 = max(cy - 48, 0), max(cx - 55, 0); C = Image.new('RGB', (222 * K, 96 * K), (109, 130, 106))
        for i, X in enumerate((F, W)): f = Image.fromarray(X[y0:y0 + 96, x0:x0 + 110]); f = f.resize((f.width * K, f.height * K), 0); C.paste(f, (i * 111 * K, 0), f)
        d = ImageDraw.Draw(C); d.text((4, 4), f"{z} {'-' if p is None else round(p[0], 2)}{' KHÔNG THAY' if p is not None and m is None else ''}", fill=(255, 255, 0)); d.rectangle((0, 0, C.width - 1, C.height - 1), outline=(0, 0, 0)); O.append(C)
    n = 4 if K < 3 else 3; W = Image.new('RGB', (n * O[0].width, -(-len(O) // n) * O[0].height))
    for i, c in enumerate(O): W.paste(c, (i % n * c.width, i // n * c.height))
    W.save(ra); print(ng, len(O), W.size)


def xuat(ng, ten='combo'):      # ghi ra trang_bi/<người>/: tay_<tấm>.png (chỗ bóc, chỗ vá), tay_<tấm>_so.png (bảng màu vá, thế từng khung), cay_<bậc>.png (cây xoay sẵn); rồi đọc lại, tính đúng như shader và so với bản soi
    import do_vao_game as dg
    G = mau(ng); R = thay(ng, ten); A, cw, ch, cot = dv.tam(ng, ten); hg = A.shape[0] // ch; ao = np.array(Image.open(f'trang_bi/{ng}/ao_{ten}.png').convert('L')) > 127; V = np.zeros(A.shape[:2], np.uint8); mau_va = np.zeros((*V.shape, 4), np.uint8); T = {}; nho = {}; thieu = 0
    for r in sorted(R):
        for q in range(cot):
            p = R[r][q]; s = np.s_[r * ch:r * ch + ch, q * cw:q * cw + cw]; F = A[s]
            if p is None or not (F[..., 3] > 127).any(): continue
            h = F.tobytes() + ao[s].tobytes() + repr(p).encode()
            if h not in nho: nho[h] = tach_tay(F, p, G, ao[s])
            m = nho[h]
            if m is None: thieu += 1; continue
            T[r, q] = the(p, G); k = m[..., 3]; V[s] = np.select([k == 85, k == 170, k == 30, k >= 240], [1, 2, 3, 4], 0); mau_va[s] = np.where((k >= 240)[..., None], m, 0)
    z = V == 4; M = mau_va[z]; M[:, 3] = np.where(M[:, 3] == 240, 255, 128)      # bảng màu vá: tối đa 252 màu
    if len(M):
        U, inv, n = np.unique(M, axis=0, return_inverse=True, return_counts=True); inv = inv.ravel()
        if len(U) > 252:
            C = U[np.argsort(-n)[:1]].astype(int); d = np.abs(U.astype(int) - C[0]).sum(1) * np.sqrt(n)      # chọn dần màu còn cách xa nhất, màu dùng nhiều được ưu tiên
            while len(C) < 252: j = d.argmax(); C = np.vstack([C, U[j]]); d = np.minimum(d, np.abs(U.astype(int) - U[j]).sum(1) * np.sqrt(n))
            j = np.array([(np.abs(C - u).sum(1)).argmin() for u in U.astype(int)]); inv = j[inv]; U = C.astype(np.uint8)
        V[z] = 4 + inv
    else: U = np.zeros((0, 4), np.uint8)
    o = {k: i for i, k in enumerate([*range(GOC_), *sorted({t[0] for t in T.values() if not np.isscalar(t[0])})])}; S = np.zeros((hg + 1, max(256, 2 * cot), 4), np.uint8); S[1:, :, 3] = 255; S[0, 4:4 + len(U)] = U; assert len(o) < 256
    for (r, q), (k, lat, x, y) in T.items(): x += 40; y += 40; assert 0 <= x < 512 and 0 <= y < 512, (ng, r, q, x, y); S[r + 1, 2 * q] = (o[k], 1 + lat, (x >> 8) + 2 * (y >> 8), 255); S[r + 1, 2 * q + 1] = (x & 255, y & 255, 0, 255)
    p = f'trang_bi/{ng}/'; Image.fromarray(V).save(f'{p}tay_{ten}.png', optimize=True); Image.fromarray(S).save(f'{p}tay_{ten}_so.png', optimize=True); L = []
    for b in range(1, 7):
        C = np.zeros((-(-len(o) // 8) * OX, 8 * OX, 4), np.uint8)
        for k, i in o.items(): C[i // 8 * OX:i // 8 * OX + OX, i % 8 * OX:i % 8 * OX + OX] = o_xoay(ng, G, b, k)
        Image.fromarray(C).save(f'{p}cay_{b}.png', optimize=True); L.append(C)
    for f in (f'tay_{ten}', f'tay_{ten}_so', *(f'cay_{b}' for b in range(1, 7))): dg.nhap(f'{p}{f}.png', 'texture')
    V, S, C = (np.array(Image.open(f'{p}{f}.png')) for f in (f'tay_{ten}', f'tay_{ten}_so', 'cay_5')); sai = 0
    for (r, q), t in T.items():
        s = np.s_[r * ch:r * ch + ch, q * cw:q * cw + cw]; F = A[s]; v = V[s]; g = F.copy(); g[v == 2] = 0; g[v > 3] = S[0][v[v > 3]]; g[v > 3, 3] = 255; a, b = S[r + 1, 2 * q].astype(int), S[r + 1, 2 * q + 1].astype(int); yy, xx = np.mgrid[:ch, :cw]; X, Y = xx - (b[0] + a[2] % 2 * 256 - 40) + 58, yy - (b[1] + a[2] // 2 * 256 - 40) + 58; k = (X >= 0) & (Y >= 0) & (X < OX) & (Y < OX) & ((v == 1) | (v == 2) | (v > 3) | (v == 0) & (F[..., 3] < 128)); X = np.where(a[1] > 1, OX - 1 - X, X)
        w = np.zeros_like(g); w[k] = C[a[0] // 8 * OX + Y[k], a[0] % 8 * OX + X[k]]; g = np.where(w[..., 3:] > 127, w, g); m = nho[F.tobytes() + ao[s].tobytes() + repr(R[r][q]).encode()]; W = ve(F, m, t, ng, G, 5)[1]; sai += int((np.abs(np.where(g[..., 3:] > 127, g, 0).astype(int) - np.where(W[..., 3:] > 127, W, 0)).sum(-1) > 60).sum())
    print(ng, ten, 'khung', len(T), 'giữ nguyên', thieu, 'màu vá', len(U), 'ô xoay', len(o), 'điểm lệch', sai, flush=True)


if __name__ == '__main__': globals()[sys.argv[1]](*sys.argv[2:])
