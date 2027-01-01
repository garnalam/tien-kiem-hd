"""Dò vũ khí trong từng khung ra đòn: cây vũ khí gốc đang nằm ở đâu, xoay góc nào, ngắn lại bao nhiêu. Nhờ vậy lắp được cây khác vào đúng chỗ, không tốn lượt vẽ.
   python tools/do_vu_khi.py do <người,…|het> [tấm|het] [số luồng] [số hàng]   -> gen_ai/trang_bi/vu_khi/<người>/do_<tấm>.pkl
   python tools/do_vu_khi.py soi <ra.png> <người> <tấm> [hàng,…] [K]"""
import os, pickle, sys; sys.path.insert(0, 'tools')
import numpy as np, numba as nb
from PIL import Image
from scipy import ndimage as nd
from scipy.cluster.vq import kmeans2
import mau_danh as md, vu_khi_bac as vb
Image.MAX_IMAGE_PIXELS = None; K3 = np.ones((3, 3)); K4 = nd.generate_binary_structure(2, 1); DIA = nd.iterate_structure(K4, 4); D = vb.D; NHOM = 10
BO = {'kim_kiem_nam': lambda u, v: (u > 19) & (v < -3), 'kim_kiem': lambda u, v: (u > 10) & (v > 2), 'kim_giao_nu': lambda u, v: (u > 8) & (v > 3), 'thuy_truong_nu': lambda u, v: (u < 8) & (v > 4), 'hoa_dai_dao': lambda u, v: (u < 0) & (v > 6),
      'hoa_dai_dao_nu': lambda u, v: (u < 6) & (v > 5), 'hoa_tieu4': lambda u, v: (u < -8) & (np.abs(v + 8) < 5) & (v < -3), 'thuy_quat_nam': lambda u, v: (u < -11) & (v < -19), 'thuy_quat': lambda u, v: u < -29}      # tua rua, dây buộc bay tự do: không dùng để dò
CO = {}      # cỡ thật trên tay so với hình đeo lưng, đo ở lượt đầu


def ngan(v): v = v.astype(int) >> 3; return v[..., 0] << 10 | v[..., 1] << 5 | v[..., 2]
def dem(v, r=1.3):      # bảng màu 32 x 32 x 32 làm mềm
    h = np.bincount(ngan(v), minlength=32768).reshape(32, 32, 32).astype(np.float32); return nd.gaussian_filter(h / max(1, len(v)), r).ravel()


def mau_goc(ng):      # hình cây vũ khí gốc: điểm (dọc trục, ngang trục), màu, nhóm màu, độ riêng của từng nhóm
    T = np.array(Image.open(f'{vb.VK}{ng}_s.png').convert('RGBA')); ys, xs = np.nonzero(T[..., 3] > 127); P = np.c_[xs, ys].astype(float); v = T[ys, xs, :3].astype(float); q0 = P.mean(0); w, U = np.linalg.eigh(np.cov((P - q0).T)); d = U[:, 1]; d = d if d[1] < 0 else -d      # trục dài, mũi về phía trên
    R = np.array([[d[0], d[1]], [-d[1], d[0]]]); st = (P - q0) @ R.T; tay = BO[ng](st[:, 0], st[:, 1]) if ng in BO else np.zeros(len(st), bool)
    np.random.seed(1); C, k = kmeans2(v, NHOM, seed=1, minit='++'); r = np.array([max(30., np.percentile(np.linalg.norm(v[k == i] - C[i], axis=1), 85) + 16) if (k == i).any() else 1 for i in range(NHOM)])
    B = np.array(Image.open(f'gen_ai/trang_bi/phoi_chuan/{ng}.png').convert('RGBA')); B = B[B[..., 3] > 127][:, :3]; pw, pb = dem(v[~tay]), dem(B); L = np.clip(np.log((pw + 2e-5) / (pb + 2e-5)) / 3, -1, 1)
    return dict(T=T, st=st[~tay], v=v[~tay], k=k[~tay].astype(np.int64), C=C, r=r, q0=q0, R=R, L=L, pb=pb, pw=pw, tay=st[tay])


@nb.njit(cache=True, fastmath=True)
def diem(M, st, k, x, y, c, s, a, b):
    H, W = M.shape[1], M.shape[2]; m = 0.; n = st.shape[0]
    for i in range(n):
        u, w = st[i, 0] * a, st[i, 1] * b; px = int(np.floor(x + u * c - w * s + .5)); py = int(np.floor(y + u * s + w * c + .5))
        if px < 0 or py < 0 or px >= W or py >= H: m -= .7
        else: m += M[k[i], py, px]
    return m / n


@nb.njit(cache=True, fastmath=True)
def quet(M, st, k, X, Y, G, A, giu):      # quét thô: giữ các thế tốt nhất, mỗi góc x cỡ một thế
    R = np.full((len(G) * len(A) * 2, 6), -9.); j = 0
    for g in G:
        c, s = np.cos(g), np.sin(g)
        for a in A:
            for b in (1., -1.):
                t = -9.
                for y in Y:
                    for x in X:
                        z = diem(M, st, k, x, y, c, s, a, b)
                        if z > t: t = z; R[j, 0] = z; R[j, 1] = x; R[j, 2] = y; R[j, 3] = g; R[j, 4] = a; R[j, 5] = b
                R[j, 0] -= .35 * abs(np.log(a)); j += 1
    return R[np.argsort(-R[:, 0])[:giu]]


@nb.njit(cache=True, fastmath=True)
def phat(a, b, b0): return .35 * abs(np.log(a)) + .25 * max(0., np.log(b0 / abs(b))) + (.8 * max(0., abs(b) - 1.12))
@nb.njit(cache=True, fastmath=True)
def tinh(M, st, k, p, a0, a1, b0):
    x, y, g, a, b = p[1], p[2], p[3], p[4], p[5]; t = diem(M, st, k, x, y, np.cos(g), np.sin(g), a, b) - phat(a, b, .8); B = np.array([2., 2., .06, .08, .12])
    for v in range(5):
        for _ in range(12):
            doi = False
            for i in range(5):
                for d in (-1., 1.):
                    q = np.array([x, y, g, a, b]); q[i] += d * B[i]
                    if q[3] < a0 or q[3] > a1 or abs(q[4]) < b0 or abs(q[4]) > 1.25: continue
                    z = diem(M, st, k, q[0], q[1], np.cos(q[2]), np.sin(q[2]), q[3], q[4]) - phat(q[3], q[4], .8)
                    if z > t + 1e-6: t = z; x, y, g, a, b = q; doi = True
            if not doi: break
        B *= .5
    return np.array([t, x, y, g, a, b])


def loi(a):      # thân người: mảng dày nhất, nở ra một chút
    l, n = nd.label(nd.binary_opening(a, DIA), K3)
    if not n: return np.zeros_like(a)
    z = np.bincount(l.ravel()); z[0] = 0; return nd.binary_dilation(l == z.argmax(), K4, 2)


def ban(F, G):      # điểm cho từng nhóm màu ở từng điểm ảnh
    a = F[..., 3] > 127; v = F[..., :3].astype(np.float32); U = G['L'][ngan(F[..., :3])]; U = nd.uniform_filter(np.where(a, U, 0), 3) / np.maximum(nd.uniform_filter(a.astype(np.float32), 3), .1); U = np.clip(U + .45 * ~loi(a), -1, 1); M = np.zeros((NHOM,) + a.shape, np.float32)
    for i in range(NHOM):
        m = nd.binary_dilation((((v - G['C'][i]) ** 2).sum(-1) < G['r'][i] ** 2) & a, K3) & a; M[i] = np.where(m, .55, -.22) + .5 * U
    M[:, ~a] = -.9; return M


def khung(F, G, i, n=14):
    a = F[..., 3] > 127
    if a.sum() < 60: return None
    M = ban(F, G); ys, xs = np.nonzero(a); st1, k1 = G['st'][i], G['k'][i]; X = np.arange(xs.min() - 4, xs.max() + 5, 3.); Y = np.arange(ys.min() - 4, ys.max() + 5, 3.); R = quet(M, st1, k1, X, Y, np.arange(0, 2 * np.pi, np.pi / 30), np.array([.6, .8, 1.]), 70); T = []
    for p in R:
        q = tinh(M, G['st'], G['k'], p, .5, 1.2, .4); d = lambda z: abs(np.angle(np.exp(1j * (z[3] - q[3]))))
        if all(np.hypot(z[1] - q[1], z[2] - q[2]) > 3 or d(z) > .12 or z[5] * q[5] < 0 for z in T): T.append(q)
    T.sort(key=lambda z: -z[0]); return np.array(T[:n])


def noi(L, he=1.):      # chọn thế từng khung sao cho cả đoạn liền mạch: L = danh sách mảng ứng viên theo thứ tự khung
    if not L: return []
    s = L[0][:, 0].copy(); V = []
    for A, B in zip(L, L[1:]):
        d = np.hypot(A[:, None, 1] - B[None, :, 1], A[:, None, 2] - B[None, :, 2]) / 40; g = np.abs(np.angle(np.exp(1j * (A[:, None, 3] - B[None, :, 3])))) / 1.6; w = np.minimum(.12 * (d + g) + .06 * (A[:, None, 5] * B[None, :, 5] < 0) + .15 * np.abs(np.log(A[:, None, 4] / B[None, :, 4])), .16) * he
        t = s[:, None] - w; V.append(t.argmax(0)); s = t.max(0) + B[:, 0]
    j = [int(s.argmax())]
    for v in V[::-1]: j.append(int(v[j[-1]]))
    return j[::-1]


def tam(ng, ten):
    co = md.tam(ng)[ten]; A = np.array(Image.open(f'chien_dau/{ng}_{ten}.png').convert('RGBA')); return A, A.shape[1] // co[0], -co[1] if co[1] < 0 else A.shape[0] // co[1], co[0]
_g = {}
def viec(x):
    ng, ten, r = x
    if _g.get('k') != (ng, ten): _g.update(k=(ng, ten), t=tam(ng, ten), g=mau_goc(ng))
    A, cw, ch, n = _g['t']; G = _g['g']; i = np.random.default_rng(2).permutation(len(G['st']))[:130]; R = []; nho = {}
    for q in range(n):
        F = A[r * ch:r * ch + ch, q * cw:q * cw + cw]; h = F.tobytes(); nho[h] = nho[h] if h in nho else khung(F, G, i); R.append(nho[h])
    co = [q for q in range(n) if R[q] is not None]; j = noi([R[q] for q in co]); C = [None] * n
    for q, t in zip(co, j): C[q] = R[q][t]
    return x, (R, C)
def do(s, ten='combo', n=8, hang=None):
    from multiprocessing import Pool; import time; t0 = time.time(); V = []
    for ng in vb.ds(s):
        for t in (md.tam(ng) if ten == 'het' else [ten]):
            A, cw, ch, _ = tam(ng, t); V += [(ng, t, r) for r in range(A.shape[0] // ch) if hang is None or r < int(hang)]
    R = {}; con = {}
    for x in V: con[x[:2]] = con.get(x[:2], 0) + 1
    with Pool(int(n)) as p:
        for (ng, t, r), k in p.imap_unordered(viec, V, 1):
            R.setdefault((ng, t), {})[r] = k; con[ng, t] -= 1
            if not con[ng, t]: K = R.pop((ng, t)); pickle.dump(K, open(f'{D}{ng}/do_{t}.pkl', 'wb')); L = [f[0] for h in K.values() for f in h[1] if f is not None]; print(ng, t, len(L), 'khung, khớp', np.percentile(L, [5, 25, 50, 75]).round(2), round(time.time() - t0), 'giây', flush=True)


def ve_the(F, G, p):      # tô hồng chỗ dò ra
    W = F.copy(); _, x, y, g, a, b = p; u, v = G['st'][:, 0] * a, G['st'][:, 1] * b; px = np.floor(x + u * np.cos(g) - v * np.sin(g) + .5).astype(int); py = np.floor(y + u * np.sin(g) + v * np.cos(g) + .5).astype(int); z = (px >= 0) & (py >= 0) & (px < F.shape[1]) & (py < F.shape[0]); W[py[z], px[z]] = (255, 0, 255, 255); return W
def soi(ra, ng, ten, hang='0', K=1, buoc=1):
    R = pickle.load(open(f'{D}{ng}/do_{ten}.pkl', 'rb')); A, cw, ch, cot = tam(ng, ten); G = mau_goc(ng); K = int(K); H = [r for r in (sorted(R) if hang == 'het' else map(int, hang.split(','))) if r in R]; al = A[..., 3] > 127; al = np.array([[al[r * ch:r * ch + ch, q * cw:q * cw + cw] for q in range(cot)] for r in H]).any((0, 1)); y0, y1 = np.nonzero(al.any(1))[0][[0, -1]]; x0, x1 = np.nonzero(al.any(0))[0][[0, -1]]; T = Image.new('RGB', (cot // int(buoc) * (x1 - x0 + 1), len(H) * 2 * (y1 - y0 + 1)), (109, 130, 106))
    T = Image.new('RGB', (len(range(0, cot, int(buoc))) * (x1 - x0 + 1), 2 * len(H) * (y1 - y0 + 1)), (109, 130, 106))
    for i, r in enumerate(H):
        for j, q in enumerate(range(0, cot, int(buoc))):
            if R[r][1][q] is None: continue
            F = A[r * ch:r * ch + ch, q * cw:q * cw + cw]
            for k, m in enumerate((F, ve_the(F, G, R[r][1][q]))): m = Image.fromarray(m[y0:y1 + 1, x0:x1 + 1]); T.paste(m, (j * (x1 - x0 + 1), (2 * i + k) * (y1 - y0 + 1)), m)
    T.resize((T.width * K, T.height * K), 0).save(ra)


if __name__ == '__main__': globals()[sys.argv[1]](*sys.argv[2:])
