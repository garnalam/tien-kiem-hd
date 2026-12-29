"""Uốn rồng nước (trượng nam, chiêu 5 Đại Hải Triều Âm) theo đường bay, cùng cách làm rồng vàng giáo nam (tools/rong_uon.py).
Ảnh rồng thân thẳng 400x96 từ PixelLab (gen_ai/ket_qua/thuy/hai_trieu/rong_dai.png), đầu và đuôi động (r_dau, r_duoi). Ở đây chỉ dời điểm ảnh theo đường cong.
Đường bay cho theo hướng nhìn của người: (tới m, ngang m, cao m) tính từ chân người."""
import glob
import numpy as np
from PIL import Image
K = 'gen_ai/ket_qua/thuy/hai_trieu/'; PX, PS, PC = 27.25, 14.85, 22.9; TRUC = 50      # điểm ảnh / mét (ảnh gốc, trước khi nhân đôi); hàng giữa thân


def khung():      # 8 khung: đầu (bờm, râu, hàm) và đuôi động, thân giữ nguyên
    G = np.array(Image.open(K + 'rong_dai.png').convert('RGBA')); r = []
    dau = sorted(glob.glob(K + 'r_dau/*.png'))[1:9]; duoi = sorted(glob.glob(K + 'r_duoi/*.png'))[1:9]
    for i in range(8):
        a = G.copy(); a[:, 232:] = np.array(Image.open(dau[i]).convert('RGBA'))[:, 24:]; a[:, :150] = np.array(Image.open(duoi[i]).convert('RGBA'))[:, :150]; r.append(a)
    return r


def the_gioi(h, p, doc=1.3):
    """(tới, ngang, cao) theo hướng người nhìn -> (ngang màn hình m, sâu m, cao m); hướng dọc kéo dài tới * doc như ảnh động"""
    f, l, c = p
    if h == 'east': return (f, l, c)
    if h == 'south': return (l, f * doc, c)
    return (-l, -f * doc, c)


def duong(h, C):
    """C: điểm (tới, ngang, cao) -> V điểm ảnh cách đều 1 px, s dấu lưng (+ lưng hướng lên), sau = độ sâu (m, dương là gần máy quay)"""
    C = np.array([the_gioi(h, p) for p in C], float); C = np.concatenate([[2 * C[0] - C[1]], C, [2 * C[-1] - C[-2]]]); P = []
    for i in range(1, len(C) - 2):
        a, b, d, e = C[i - 1:i + 3]; t = np.linspace(0, 1, 60, endpoint=False)[:, None]; P.append(.5 * (2 * b + (d - a) * t + (2 * a - 5 * b + 4 * d - e) * t ** 2 + (3 * b - a - 3 * d + e) * t ** 3))
    T = np.concatenate(P + [C[-2:-1]]); V = np.stack([T[:, 0] * PX, T[:, 1] * PS - T[:, 2] * PC], 1)
    L = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(V, axis=0).T))]); g = np.arange(0, L[-1]); o = lambda a: np.interp(g, L, a)
    V = np.stack([o(V[:, 0]), o(V[:, 1])], 1); tx = np.gradient(V[:, 0]); tx = np.convolve(np.pad(tx, 8, 'edge'), np.ones(17) / 17, 'valid')
    s = np.clip(tx * 2.2, -1, 1); s = np.where(s < 0, -1, 1) * np.maximum(abs(s), .6)
    return V, s, o(T[:, 1]), o(T[:, 2])


def gan(V, p):      # chỉ số điểm trên đường gần chỗ p (điểm ảnh gốc so với chân người) nhất
    return int(np.argmin(np.hypot(V[:, 0] - p[0], V[:, 1] - p[1])))


def ve(A, V, s, sau, dau, W=1100, H=1100, goc=(550, 800), co=1., cao=None):
    """-> (ảnh sau lưng người, ảnh trước người); dau = chỉ số điểm của đầu rồng trên đường; co = thu nhỏ rồng"""
    n = A.shape[1]; T = np.gradient(V, axis=0); T = np.stack([np.convolve(np.pad(T[:, i], 7, 'edge'), np.ones(15) / 15, 'valid') for i in (0, 1)], 1); T /= np.maximum(np.hypot(*T.T), 1e-3)[:, None]
    R = [np.zeros((H, W, 4), np.uint8) for _ in (0, 1)]; u = np.arange(0, n, .25); g = dau - (n - 1 - u) * co; m = (g >= 0) & (g < len(V) - 1); u, g = u[m], g[m]
    if not len(u): return [Image.fromarray(a) for a in R]
    gi = g.astype(int); e = (g - gi)[:, None]; C = V[gi] * (1 - e) + V[np.minimum(gi + 1, len(V) - 1)] * e; t = T[gi]; N = np.stack([t[:, 1], -t[:, 0]], 1) * s[gi][:, None]; d = sau[gi]
    for v in np.arange(0, A.shape[0], .25):
        c = A[int(v), u.astype(int)]; p = C + N * (TRUC - v) * co; x, y = np.round(p[:, 0] + goc[0]).astype(int), np.round(p[:, 1] + goc[1]).astype(int); ok = (c[:, 3] > 0) & ((cao is None) | (cao[gi] > -.05 if cao is not None else True)) & (x >= 0) & (x < W) & (y >= 0) & (y < H)
        for i in (0, 1): k = ok & ((d > .3) == bool(i)); R[i][y[k], x[k]] = c[k]
    return [Image.fromarray(a) for a in R]
