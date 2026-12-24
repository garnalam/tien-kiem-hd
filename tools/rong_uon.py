"""Uốn con rồng vàng (ảnh PixelLab thân thẳng) theo đường bay. Trong game: dải lưới dán cùng tấm ảnh.
Đường bay = điểm 3 chiều (ngang m, sâu m, cao m), dấu lưng (+1 / -1), từ chỗ rồng trồi lên tới ngoài trời."""
import glob
import numpy as np
from scipy.interpolate import PchipInterpolator
from PIL import Image
K = 'gen_ai/ket_qua/kim/kim_long/'; PX, PS, PC = 27.25, 14.85, 22.9; TRUC = 46      # điểm ảnh / mét: ngang, sâu, cao; hàng giữa thân
AI = {'east': 0, 'south': .5, 'north': -.5}      # góc (pi) rời vòng quấn
RA = {'east': [(2.4, -.9, 3.3), (4.4, .2, 2.2), (6.0, .5, 1.2), (7.3, .2, 1.0), (8.5, 0, 2.2), (8.8, 0, 4.6), (8.2, 0, 7.4), (8.0, 0, 10.5), (8.6, 0, 14), (8.4, 0, 19), (8.4, 0, 26), (8.4, 0, 34)],
      'south': [(2.0, 1.6, 2.4), (1.5, 3.4, 1.5), (.95, 5.2, 1.0), (1.1, 6.7, .8), (2.2, 7.5, 1.1), (3.5, 7.4, 2.5), (4.1, 7, 5.0), (3.5, 7, 8), (3.2, 7, 11), (3.9, 7, 15), (3.6, 7, 20), (3.6, 7, 27), (3.6, 7, 35)],
      'north': [(-1.9, -2.0, 2.8), (-1.3, -4.4, 2.4), (.1, -6.6, 1.5), (1.4, -7.2, 1.6), (2.0, -7.2, 3.4), (1.3, -7.2, 5.8), (.3, -7.2, 8.4), (0, -7.2, 11.5), (.3, -7.2, 16), (.2, -7.2, 22), (.2, -7.2, 30)]}


CAO = {'east': ((-4.4, 0), (-3, .2), (-1, 1.0), (0, 3.0)), 'south': ((-3.9, 0), (-3, .2), (-1, 1.0), (0, 2.5), (.5, 2.9)), 'north': ((-4.9, 0), (-3, .2), (-1, 1.0), (-.5, 2.3))}      # (góc pi, cao m): nửa vòng trước người thấp ngang hông, không che mặt


def duong(h, vong=2.2, R=1.9, tho=False):
    """-> điểm (n,2) trên ảnh, cách đều 1 điểm ảnh theo chiều dài; dấu lưng; độ sâu; chỗ rời vòng quấn"""
    c = AI[h] * np.pi; f = np.linspace(c - vong * 2 * np.pi, c, 240); k = np.linspace(0, 1, 240)
    Q = np.stack([R * np.sin(f), -R * np.cos(f), PchipInterpolator(*np.array(CAO[h]).T)(f / np.pi) - 1.7 * np.clip(1 - k / .16, 0, 1)], 1); C = np.concatenate([Q[-30:-1:8], [Q[-1]], np.array(RA[h], float)]); P = []
    for i in range(1, len(C) - 2):      # đường cong mượt qua các điểm
        a, b, d, e = C[i - 1:i + 3]; t = np.linspace(0, 1, 60, endpoint=False)[:, None]; P.append(.5 * (2 * b + (d - a) * t + (2 * a - 5 * b + 4 * d - e) * t ** 2 + (3 * b - a - 3 * d + e) * t ** 3))
    n0 = len(Q[:-30 + 8]); T = np.concatenate([Q[:n0], *P]); V = np.stack([T[:, 0] * PX, T[:, 1] * PS - T[:, 2] * PC], 1)
    L = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(V, axis=0).T))]); g = np.arange(0, L[-1]); o = lambda a: np.interp(g, L, a)
    V = np.stack([o(V[:, 0]), o(V[:, 1])], 1); tx = np.gradient(V[:, 0]); tx = np.convolve(np.pad(tx, 6, 'edge'), np.ones(13) / 13, 'valid'); s = np.clip(tx * 2.2, -1, 1); s = np.where(s < 0, -1, 1) * np.maximum(abs(s), .55); roi = L[239 - 4]
    cuoi = 1. if h != 'north' else -1.; z = np.clip((g - roi + 60) / 60, 0, 1); s = np.where(g > roi, cuoi, np.where(s * cuoi > 0, s * (1 - z) + cuoi * z, s))
    if tho: return T, s[np.minimum(L.astype(int), len(s) - 1)], 235
    return V, s, o(T[:, 1]), roi


def ghi():      # chien_dau/kim_long_duong.gd cho game
    R = ['extends RefCounted', '## Do tools/rong_uon.py tự tạo: đường bay của rồng vàng (giáo nam, chiêu 5). diem = (ngang m, cao m, sâu m) tính từ chỗ người đứng; lung = phía lưng rồng, độ dày;', '## roi = điểm rời vòng quấn, huc = điểm húc vào địch.', '', 'const DUONG := {']
    for h, ten, (nx, ns) in (('east', 'trai', (7.3, 0)), ('south', 'xuong', (1.3, 7.2)), ('north', 'len', (.7, -7.0))):
        T, s, roi = duong(h, tho=True); T, s = T[::3], s[::3]; roi //= 3; e = np.hypot((T[:, 0] - nx) * PX, (T[:, 1] - ns) * PS - T[:, 2] * PC + 22); huc = roi + 1 + int(np.argmin(e[roi + 1:]))
        R.append('\t"%s": {roi = %d, huc = %d,\n\t\tdiem = [%s],\n\t\tlung = [%s]},' % (ten, roi, huc, ', '.join('Vector3(%.2f, %.2f, %.2f)' % (a, c, b) for a, b, c in T), ', '.join('%.2f' % a for a in s)))
    open('chien_dau/kim_long_duong.gd', 'w', encoding='utf8', newline='\n').write('\n'.join(R + ['}', '']))


def khung():      # 8 khung: bờm, râu, hàm, đuôi động; thân giữ nguyên
    G = np.array(Image.open(K + 'dau_rong.png').convert('RGBA')); r = []
    for i in range(8):
        a = G.copy(); a[:, 224:] = np.array(Image.open(K + f'r_dau/{i:02d}.png').convert('RGBA'))[:, 16:]; a[:, :130] = np.array(Image.open(K + f'r_duoi/{i:02d}.png').convert('RGBA'))[:, :130]; r.append(a[:, 4:394])
    return r


def ve(A, V, s, sau, dau, W=900, H=900, goc=(450, 600)):
    """-> (ảnh sau lưng người, ảnh trước người), điểm ảnh gốc; goc = chỗ chân người"""
    n = A.shape[1]; T = np.gradient(V, axis=0); T = np.stack([np.convolve(np.pad(T[:, i], 7, 'edge'), np.ones(15) / 15, 'valid') for i in (0, 1)], 1); T /= np.maximum(np.hypot(*T.T), 1e-3)[:, None]
    R = [np.zeros((H, W, 4), np.uint8) for _ in (0, 1)]; u = np.arange(0, n, .2); g = dau - (n - 1 - u); m = (g >= 0) & (g < len(V) - 1); u, g = u[m], g[m]; gi = g.astype(int); e = (g - gi)[:, None]
    C = V[gi] * (1 - e) + V[np.minimum(gi + 1, len(V) - 1)] * e; t = T[gi]; N = np.stack([t[:, 1], -t[:, 0]], 1) * s[gi][:, None]; d = sau[gi]
    for v in np.arange(0, A.shape[0], .2):
        # phần còn dưới mặt đất lúc trồi lên thì ẩn
        c = A[int(v), u.astype(int)]; p = C + N * (TRUC - v); x, y = np.round(p[:, 0] + goc[0]).astype(int), np.round(p[:, 1] + goc[1]).astype(int); ok = (c[:, 3] > 0) & ((gi > 150) | (p[:, 1] < d * PS + 3)) & (x >= 0) & (x < W) & (y >= 0) & (y < H)
        for i in (0, 1): k = ok & ((d > .15) == bool(i)); R[i][y[k], x[k]] = c[k]
    return [Image.fromarray(a) for a in R]


if __name__ == '__main__': ghi()
