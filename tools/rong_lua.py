"""Uốn rồng lửa (đao nam chiêu 4) theo vệt đao. Ảnh PixelLab: gen_ai/ket_qua/hoa/rong_dep/p_r4_4_0 (vẽ từ chính dáng rồng vàng giáo nam, đổi sang lửa; user chê con trước 'mặt hơi ghê'), đầu r_dau và đuôi r_duoi động; ở đây chỉ dời điểm ảnh theo đường cong.
Cỡ rồng cố định. Thân đi theo vệt đao và có sóng chạy từ đầu về đuôi; đầu là khối cứng nên không méo."""
import numpy as np
from PIL import Image
K = 'gen_ai/ket_qua/hoa/rong_dep/'; DAI = 392; CAO = 112; TRUC = 64; DAU = 322; SS = 3; _a = []      # dài, cao, hàng giữa thân, cột bắt đầu đầu rồng
M1, M2 = 150, 250      # mối nối đuôi | thân | đầu
_nhieu = np.random.default_rng(4).random((DAI // 3 + 2, CAO // 3 + 2))


def _lech(a, b):      # độ lệch dọc giữa hai dải cột ở mối nối
    r = []
    for d in range(-14, 15): c = np.roll(b, d, 0); m = (a[..., 3:] > 0) | (c[..., 3:] > 0); r.append((np.abs(a[..., :3] * (a[..., 3:] > 0) - c[..., :3] * (c[..., 3:] > 0)) * m).sum() / max(m.sum(), 1))
    return int(np.argmin(r)) - 14


def anh():      # 16 khung: đầu, chân trước và đuôi đi tới rồi về, nên không giật ở chỗ lặp
    if not _a:
        from cung_nhin import khoi_lon
        d = lambda f: np.array(Image.open(K + f).convert('RGBA')).astype(int); g = d('p_r4_4_0.png')
        for i in range(16):
            n = g.copy(); j = i if i <= 8 else 16 - i; q = d(f'r_dau/{j:02d}.png'); q = np.roll(q, _lech(g[:, M2:M2 + 6], q[:, M2 - 224:M2 - 218]), 0); n[:, M2:] = q[:, M2 - 224:]
            j = (i + 4) % 16; j = j if j <= 8 else 16 - j; q = d(f'r_duoi/{j:02d}.png'); k = _lech(g[:, M1 - 6:M1], q[:, M1 - 6:M1])
            for x in range(M1): n[:, x] = np.roll(q[:, x], round(k * min(1, x / 100)), 0)
            _a.append(np.array(khoi_lon(Image.fromarray(n.astype(np.uint8))))[:, 4:4 + DAI])
    return _a


def cong(C):      # đường cong mượt qua các điểm (x, y màn, chân y), cách đều 1 điểm ảnh
    C = np.array(C, float); C = np.concatenate([[2 * C[0] - C[1]], C, [2 * C[-1] - C[-2]]]); P = []
    for i in range(1, len(C) - 2):
        a, b, d, e = C[i - 1:i + 3]; ta, tb, tc = [max(.5, np.hypot(*(q - p)[:2]) ** .5) for p, q in ((a, b), (b, d), (d, e))]      # Catmull-Rom hướng tâm: không tạo thắt nút
        m1 = (b - a) / ta - (d - a) / (ta + tb) + (d - b) / tb; m2 = (d - b) / tb - (e - b) / (tb + tc) + (e - d) / tc; m1, m2 = m1 * tb, m2 * tb; t = np.linspace(0, 1, 60, endpoint=False)[:, None]
        P.append((2 * t ** 3 - 3 * t ** 2 + 1) * b + (t ** 3 - 2 * t ** 2 + t) * m1 + (3 * t ** 2 - 2 * t ** 3) * d + (t ** 3 - t ** 2) * m2)
    T = np.concatenate(P + [C[-2:-1]]); L = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(T[:, :2], axis=0).T))]); g = np.arange(0, L[-1]); V = np.stack([np.interp(g, L, T[:, i]) for i in range(3)], 1)
    k = np.hanning(41); k /= k.sum(); return np.stack([np.convolve(np.pad(V[:, i], 20, mode='reflect', reflect_type='odd'), k, 'valid') for i in range(3)], 1)


def ve(size, V, dau, t, moc, co=.9, chay=0., bien=6., pha=0., moi=40, lung=1, nguoi=0):
    """V: đường bay (nửa điểm màn); dau: đầu rồng đang ở điểm nào; moc: các mốc chân y tăng dần để chia lớp; lung: +1 lưng ở bên trái hướng bay (bay sang phải thì lưng ở trên), -1 ngược lại, giữ một dấu cho cả con để thân không bị lật đứt; chay 0..1: cháy tan từ đuôi lên đầu; bien: biên độ sóng thân; nguoi: số lớp tính tới người (khúc rồng ở trước người thì khúc gần đầu luôn đè lên khúc sau, không chui dưới thân mình).
    Trả [(lớp thứ i, ảnh nửa cỡ, x, y)]"""
    A = anh()[int(t * 18) % 16]; st = .25; u = np.arange(0, DAI, st); g = dau - (DAI - 4 - u) * co; G = np.clip(g, 0, len(V) - 1.001); gi = G.astype(int); e = (G - gi)[:, None]; C = V[gi] * (1 - e) + V[gi + 1] * e
    d1 = V[-1, :2] - V[-6, :2]; d1 = d1 / (np.hypot(*d1) + 1e-6); C[:, :2] += np.maximum(g - G, 0)[:, None] * d1
    def phap(C, w): T = np.gradient(C[:, :2], axis=0); k = np.ones(w) / w; T = np.stack([np.convolve(np.pad(T[:, i], w // 2, 'edge'), k, 'valid') for i in (0, 1)], 1); return T / np.maximum(np.hypot(*T.T), 1e-6)[:, None]
    T = phap(C, 41); C[:, :2] += np.stack([T[:, 1], -T[:, 0]], 1) * (bien * (.3 + .7 * np.clip((DAU - u) / 110, 0, 1)) * np.sin(u * 2 * np.pi / 135 + t * 8 + pha))[:, None]
    n = int(DAU / st); hd = C[-1, :2] - C[n - 60, :2]; hd = hd / max(np.hypot(*hd), 1e-6); C[n:, :2] = C[n, :2] + hd * ((u[n:] - u[n]) * co)[:, None]      # đầu rồng: khối cứng
    T = phap(C, 121); w_ = np.clip((u - DAU + 60) / 60, 0, 1)[:, None]; w_ = w_ * w_ * (3 - 2 * w_); T = T * (1 - w_) + hd * w_; T /= np.maximum(np.hypot(*T.T), 1e-6)[:, None]
    U, W = np.meshgrid(np.arange(len(u)), np.arange(0, CAO, st), indexing='ij'); ui = u.astype(int)[U]; vi = W.astype(int); c = A[vi, ui]
    p = C[:, None, :2] + np.stack([T[:, 1], -T[:, 0]], 1)[:, None] * ((TRUC - W) * lung * co)[..., None]
    nh = _nhieu[ui // 3, vi // 3]; ok = (c[..., 3] > 120) & (g[U] > 0) & (nh < g[U] / moi)      # mới hiện ra: đuôi kết lại từ lửa
    if chay > 0: ok &= nh < (ui - (chay * (DAI + 100) - 100)) / 100
    lop = np.searchsorted(moc, C[:, 2]); lop[n - 60:] = lop[n - 60:].max(); tr = lop > nguoi; lop = np.where(tr, np.maximum.accumulate(np.where(tr & (g > 0), lop, 0)), lop); r = []; w, h = size[0] // 2, size[1] // 2
    for l in np.unique(lop[g > 0]):
        m = ok & (lop[U] == l)
        if not m.any(): continue
        q = np.floor(p[m] * SS).astype(int); cc = c[m]; x0, y0 = np.maximum(q.min(0) // SS, 0); x1, y1 = np.minimum(q.max(0) // SS + 1, (w, h))
        if x1 <= x0 or y1 <= y0: continue
        q -= (x0 * SS, y0 * SS); k = (q[:, 0] >= 0) & (q[:, 1] >= 0) & (q[:, 0] < (x1 - x0) * SS) & (q[:, 1] < (y1 - y0) * SS); B = np.zeros(((y1 - y0) * SS, (x1 - x0) * SS, 4)); B[q[k, 1], q[k, 0]] = cc[k]
        al = B[..., 3:] > 0; B = np.concatenate([B[..., :3] * al, al], -1).reshape(y1 - y0, SS, x1 - x0, SS, 4).sum((1, 3)); o = np.zeros((y1 - y0, x1 - x0, 4), np.uint8); o[..., :3] = B[..., :3] / np.maximum(B[..., 3:], 1); o[..., 3] = np.where(B[..., 3] > SS * SS * .42, 255, 0); r.append((int(l), Image.fromarray(o), int(x0), int(y0)))
    return r
