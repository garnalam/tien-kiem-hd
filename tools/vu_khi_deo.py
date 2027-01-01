"""Vũ khí đeo lưng nguyên cây: cắt từ hình gốc nhìn từ sau (vũ khí nằm trên cùng, không bị thân che), bỏ hết điểm dính của áo tóc. Không vẽ thêm: chỗ cán bị tóc áo che thì chép đúng đoạn cán bên cạnh.
   python tools/vu_khi_deo.py cat               -> gen_ai/trang_bi/phoi_chuan/vu_khi/<tên>_<s|c>.png (s: nhìn thẳng sau lưng, c: nhìn chéo)
   python tools/vu_khi_deo.py xem <ra.png> <s|c> [K] [tên,...]   bảng phóng to có thước"""
import os, sys; sys.path.insert(0, 'tools'); os.environ.setdefault('PIXELLAB_SECRET', 'x')
import numpy as np
from PIL import Image
from scipy import ndimage as nd
from gom_phoi import TEN
RA = 'gen_ai/trang_bi/phoi_chuan/vu_khi/'; K3 = np.ones((3, 3))
# đoạn cán hay lưỡi thẳng cần chuốt sạch: (x0, y0, x1, y1, nửa bề rộng), toạ độ trong ô cắt 80x100
THANG = {('kim_kiem', 's'): (46, 60, 16, 91, 5), ('kim_giao', 's'): (47, 55, 13, 91, 5), ('kim_giao_nu', 's'): (56, 44, 11, 91, 3), ('moc_gay', 's'): (28, 51, 54, 78, 6), ('thuy_truong_nu', 's'): (50, 53, 16, 88, 6), ('thuy_quat', 's'): (35, 76, 26, 84, 5),
         ('hoa_dai_dao', 's'): (45, 60, 9, 94, 6), ('hoa_dai_dao_nu', 's'): (50, 56, 15, 91, 6), ('tho_riu', 's'): (46, 58, 11, 91, 7), ('moc_gay_nam', 's'): (45, 70, 62, 89, 6), ('kim_kiem_nam', 's'): (40, 66, 60, 87, 12), ('tho_dan_nam', 's'): (17, 45, 42, 78, 14), ('tho_dan_nu', 's'): (56, 50, 30, 80, 12),
         ('kim_kiem_nam', 'c'): (44, 64, 27, 88, 12), ('kim_kiem', 'c'): (46, 59, 24, 92, 5), ('kim_giao', 'c'): (48, 56, 16, 96, 5), ('kim_giao_nu', 'c'): (54, 45, 14, 92, 3), ('moc_gay', 'c'): (54, 50, 30, 80, 6), ('moc_gay_nam', 'c'): (44, 68, 24, 94, 6), ('thuy_truong_nu', 'c'): (51, 51, 25, 91, 6),
         ('thuy_quat', 'c'): (39, 75, 31, 85, 5), ('hoa_dai_dao_nu', 'c'): (47, 55, 17, 92, 6), ('tho_riu', 'c'): (46, 55, 16, 91, 7), ('tho_dan_nam', 'c'): (50, 42, 32, 80, 14), ('tho_dan_nu', 'c'): (50, 50, 30, 85, 12)}
# bỏ hẳn những vùng này (hộp x0, y0, x1, y1): túi đeo, trâm, búi tóc
BO = {('moc_gay_nam', 's'): [(20, 62, 37, 90), (37, 66, 40, 90)], ('moc_gay_nam', 'c'): [(45, 65, 60, 80)], ('thuy_quat', 's'): [(0, 0, 80, 47)], ('thuy_quat', 'c'): [(0, 0, 35, 54)]}


# màu cần bỏ trong một hộp: phần áo, da, tóc còn dính
MAU = dict(xanh=lambda r, g, b: g > r + 8, toi=lambda r, g, b: r + g + b < 250, sang=lambda r, g, b: (r > 185) & (g > 165) & (b > 120), vang=lambda r, g, b: (r > 150) & (g > 95) & (b < 130), am=lambda r, g, b: r > b + 20, lam=lambda r, g, b: b > r + 25, het=lambda r, g, b: r >= 0)
# sửa tay từng cây: ('bo', màu, x0, y0, x1, y1) bỏ; ('da', màu, điểm...) bỏ trong đa giác; ('lay', điểm...) lấy lại từ hình gốc; ('chep', dx, dy, n, điểm...) chép đoạn kề bên vào chỗ trống; ('goc4', sx, sy) lật góc dưới trái ra bốn góc; ('nhin_truoc', hộp) lấy từ hình nhìn trước; ('day', điểm, điểm, điểm màu) kéo liền dây cung chỗ bị tóc che; ('soc', k0, k1, điểm màu...) kéo dài cán chéo 45 độ theo đúng màu cán; ('goi', hộp) gọt điểm tối bám ngoài viền; ('lap', dx, dy, điểm...) lấp chỗ khuyết bằng điểm kề bên; ('vien', hộp, điểm màu) viền lại mép
SUA = {
    ('kim_kiem_nam', 's'): [('chep', -5, -5, 1, (41, 60), (50, 69), (45, 74), (37, 66))], ('kim_kiem_nam', 'c'): [('chep', 4, -6, 1, (43, 56), (36, 67), (43, 70), (47, 61)), ('bo', 'lam', 37, 55, 42, 61)],
    ('kim_kiem', 's'): [('bo', 'toi', 14, 56, 52, 92), ('bo', 'am', 0, 0, 80, 100)], ('kim_kiem', 'c'): [('bo', 'toi', 20, 56, 56, 94)],
    ('kim_giao', 's'): [('bo', 'het', 46, 45, 49, 48), ('bo', 'vang', 40, 56, 50, 66)],
    ('kim_giao_nu', 's'): [('bo', 'am', 0, 0, 80, 100)], ('kim_giao_nu', 'c'): [('bo', 'am', 0, 0, 80, 100), ('bo', 'toi', 26, 67, 31, 72), ('bo', 'het', 19, 76, 22, 80)],
    ('moc_cung', 's'): [('bo', 'xanh', 38, 54, 64, 84), ('bo', 'xanh', 24, 66, 36, 74), ('da', 'het', (28, 46.5), (44, 62.5), (40.5, 62.5), (37.5, 59.5), (36.2, 57), (34.6, 54.6), (30, 53), (28.5, 50)), ('day', (26, 45), (44, 63), (25, 44))],
    ('moc_cung', 'c'): [('bo', 'xanh', 24, 58, 45, 90), ('bo', 'xanh', 49, 64, 60, 92), ('bo', 'xanh', 44, 54, 47, 61), ('da', 'het', (50, 45), (52, 45), (52, 48), (50, 48)), ('bo', 'toi', 53, 43, 55, 46), ('day', (55, 40), (43, 59), (43, 59))],
    ('moc_cung_nu', 'c'): [('da', 'het', (24.6, 38), (48, 61.5), (48, 66), (43, 61), (38.6, 56.5), (35.5, 52.5), (30.6, 50.5), (30.4, 47), (28.4, 44.6), (24.6, 44)), ('day', (25, 39), (57, 71), (35, 49)), ('da', 'het', (25.8, 38.2), (36, 38), (36, 48.6))],
    ('moc_gay', 'c'): [('bo', 'sang', 28, 80, 36, 90)],
    ('thuy_truong', 's'): [('bo', 'het', 0, 62, 47, 100), ('bo', 'het', 0, 66, 80, 100), ('lay', (13, 90.5), (19, 90.5), (19, 96), (13, 96)), ('soc', 13, 76, (48, 59), (47, 61), (48, 61), (50, 60), (48, 63), (49, 63))],
    ('thuy_quat_nam', 's'): [('bo', 'het', 22, 54, 30, 61), ('bo', 'het', 36, 40, 44, 45), ('bo', 'sang', 20, 84, 34, 96)], ('thuy_quat_nam', 'c'): [('bo', 'het', 42, 40, 50, 45), ('bo', 'het', 28, 50, 33, 58), ('bo', 'sang', 24, 84, 40, 96), ('bo', 'sang', 48, 71, 54, 76)],
    ('thuy_quat', 's'): [('bo', 'het', 26, 86, 34, 96), ('bo', 'lam', 20, 72, 29, 84), ('bo', 'xanh', 25, 82, 30, 88), ('bo', 'het', 47, 57, 48, 60), ('lap', 2, 0, (46, 56), (49, 56), (49, 61), (46, 61))], ('thuy_quat', 'c'): [('bo', 'het', 30, 50, 35, 60), ('bo', 'het', 22, 82, 29, 90), ('bo', 'lam', 28, 70, 38, 84)],
    ('hoa_dai_dao', 's'): [('bo', 'vang', 34, 62, 43, 74)],
    ('tho_riu', 's'): [('nhin_truoc', 30, 20, 60, 56), ('bo', 'toi', 40, 43, 46, 54), ('lap', 6, 0, (41.5, 41), (50, 41), (50, 49), (45, 53.5), (43.5, 53.5)), ('vien', 36, 36, 46, 55, 50, 30)], ('tho_riu', 'c'): [('bo', 'toi', 41, 38, 48, 46), ('lap', 2, -5, (42.5, 35.6), (50, 35.6), (50, 44), (46, 48.5), (45, 48.5)), ('vien', 37, 35, 47, 49, 39, 34)],
    ('tho_riu_nu', 's'): [('bo', 'het', 0, 65, 48, 100), ('da', 'het', (47, 57), (47, 80), (33, 80), (36, 68)), ('lay', (1, 84), (14, 84), (23, 74), (28, 78), (17, 88), (13, 98), (1, 98)), ('chep', -6, 6.6, 2, (42, 53), (46, 57), (38, 66), (33, 63)), ('bo', 'vang', 15, 83, 23, 92), ('bo', 'het', 28, 78, 31, 79)],
    ('tho_dan_nam', 's'): [('bo', 'toi', 49, 36, 54, 42), ('bo', 'sang', 50, 80, 64, 90)], ('tho_dan_nam', 'c'): [('bo', 'sang', 20, 76, 40, 90)]}
SUA.update({
    ('thuy_quat_nam', 'w'): [('bo', 'het', 30, 40, 45, 100), ('bo', 'het', 45, 80, 48, 86)],
    ('tho_dan_nam', 'w'): [('bo', 'het', 40, 54, 50, 90), ('bo', 'het', 48, 74, 56, 90), ('lap', 2, -12, (49.6, 54), (49.6, 62), (47.6, 72), (55, 72), (55, 62)), ('lap', 2, -14, (47.6, 71), (55, 71), (53, 86), (45.6, 86))],
    ('tho_dan_nu', 'w'): [('bo', 'het', 40, 40, 49, 70), ('bo', 'het', 40, 60, 60, 70), ('lap', 3, -14, (40, 54), (58, 54), (56, 72), (40, 72)), ('lap', 3, -14, (40, 70), (56, 70), (54, 84), (40, 84))]})
RIENG_W = ('thuy_quat_nam', 'thuy_quat', 'hoa_tieu4_nam', 'hoa_tieu4', 'tho_dan_nam', 'tho_dan_nu')      # vũ khí mỏng nhìn cạnh: có hình riêng cho hướng ngang
THAY = {('moc_cung_nu', 's'): 'c', ('hoa_dai_dao', 'c'): 's', ('thuy_truong', 'c'): 's', ('tho_riu_nu', 'c'): 's'}      # hướng này vũ khí bị tóc áo che nhiều: dùng hình của hướng kia


def dl(t):
    import nhan_vat_pixellab as n; d = f'gen_ai/ve_lai/{t}/dl'; return d if os.path.isdir(d) else n.BO[t]['dl']


def goc(t, k):      # (hình có vũ khí, hình tay không) cùng hướng, cắt về ô 80x100, chân ở hàng 98
    d = dl(t); kh = f"{d}/{'Mat_moi_C' if t == 'tho_riu_nu' else 'Khong_vu_khi'}/rotations/"
    if k == 'c' and t != 'kim_giao': a, b = (f'gen_ai/ve_lai/{t}/cheo/nguon/{x}/north-west.png' for x in ('co', 'kh'))
    else:
        h = {'s': 'north', 'c': 'north-west', 'n': 'south', 'w': 'west'}[k]; c = f'{d}/Thiet_phien/rotations' if t == 'thuy_quat_nam' else 'gen_ai/ve_lai/tho_riu_nu/vk_rot' if t == 'tho_riu_nu' else f'{d}/Vu_khi_moi/rotations' if os.path.isdir(f'{d}/Vu_khi_moi/rotations') else f'{d}/Idle/rotations'; a, b = f'{c}/{h}.png', f'{kh}{h}.png'
    A, B = Image.open(a).convert('RGBA'), Image.open(b).convert('RGBA'); assert A.size == B.size, (t, k, A.size, B.size); x = A.getbbox(); cx = (x[0] + x[2]) // 2; h = (cx - 40, x[3] - 98, cx + 40, x[3] + 2); return np.array(A.crop(h)), np.array(B.crop(h))


def chuot(m, a, x0, y0, x1, y1, r):      # đoạn thẳng: điểm nào có mặt suốt dọc thân cán mới giữ, chấm lẻ bám ngoài thì bỏ, lỗ thủng thì lấp
    n = np.hypot(x1 - x0, y1 - y0); d = ((x1 - x0) / n, (y1 - y0) / n); yy, xx = np.mgrid[:m.shape[0], :m.shape[1]]; s = (xx - x0) * d[0] + (yy - y0) * d[1]; u = (yy - y0) * d[0] - (xx - x0) * d[1]; V = (s >= 0) & (s <= n) & (np.abs(u) <= r); T = np.zeros(m.shape); N = np.zeros(m.shape)
    for k in range(-8, 9):
        z = (s + k >= -4) & (s + k <= n + 4); T += z * nd.map_coordinates(m.astype(float), (yy + k * d[1], xx + k * d[0]), order=1); N += z
    q = m.copy(); q[V] = (T / np.maximum(N, 1) >= .62)[V]; return q & (a[..., 3] > 0)


def tu_dong(t, k):
    a, b = goc(t, k); d = np.abs(a[..., :3].astype(int) - b[..., :3]).sum(-1); d[(a[..., 3] > 0) & (b[..., 3] == 0)] = 500; m = nd.binary_closing((d > 45) & (a[..., 3] > 0), K3) & (a[..., 3] > 0)
    for x0, y0, x1, y1 in BO.get((t, k), []): m[y0:y1, x0:x1] = False
    l, n = nd.label(m, K3); s = np.bincount(l.ravel()); s[0] = 0; m = l == s.argmax()
    if t[:8] != 'moc_cung': m = nd.binary_fill_holes(m)
    if (t, k) in THANG: m = chuot(m, a, *THANG[t, k])
    l, n = nd.label(m, K3); s = np.bincount(l.ravel()); s[0] = 0; return a, np.isin(l, np.nonzero(s >= 12)[0])


def trong(P):
    from matplotlib.path import Path
    yy, xx = np.mgrid[:100, :80]; return Path(P).contains_points(np.c_[xx.ravel(), yy.ravel()]).reshape(100, 80)


def nghieng(A, r):      # nhìn nghiêng: ép bề ngang còn r lần, mỗi điểm lấy màu chiếm nhiều nhất; viền ngoài một điểm viền lại sau nên không đứt
    m = A[..., 3] > 0; vien = m & ~nd.binary_erosion(m); H, W = m.shape; n = round(W * r); R = np.zeros((H, n, 4), np.uint8); cx = (W - 1) / 2; bac = lambda x: (x - (n - 1) / 2) / r + cx
    for y in range(H):
        for x in range(n):
            a = bac(x); C = {}; tot = 0
            for i in range(int(np.floor(a - .5 / r)), int(np.ceil(a + .5 / r)) + 1):
                v = min(i + .5, a + .5 / r) - max(i - .5, a - .5 / r)
                if 0 <= i < W and v > 0:
                    tot += v; c = tuple(int(q) for q in A[y, i])
                    if m[y, i] and not vien[y, i]: C[c] = C.get(c, 0) + v
            if C and sum(C.values()) >= .45 * tot: R[y, x] = max(C, key=lambda c: C[c] * (1.35 if sum(c[:3]) > 430 else 1))
    l, k = nd.label(R[..., 3] > 0, K3); z = np.bincount(l.ravel()); R[(z[l] < 6) & (l > 0)] = 0; R = np.pad(R, ((1, 1), (1, 1), (0, 0))); q = R[..., 3] > 0; ys, xs = np.nonzero(vien)
    for y, x in np.argwhere(nd.binary_dilation(q) & ~q): i = ((ys - (y - 1)) ** 2 * 4 + (xs - bac(x - 1)) ** 2).argmin(); R[y, x] = A[ys[i], xs[i]]
    return R


# phi tiêu đeo lưng = đúng chiếc tiêu ném ra khi đánh: (hình trong chien_dau, tâm trục trong hình, tâm trục trong ô 80x100)
TIEU = {'hoa_tieu4_nam': ('tieu4_nam_bay', (23, 23), (40, 55)), 'hoa_tieu4': ('tieu4_bay', (27, 27), (40, 67))}; NGHIENG = dict(s=1, c=.78, w=.42)


def tieu(t, k):
    f, (gx, gy), (tx, ty) = TIEU[t]; A = np.array(Image.open(f'chien_dau/{f}.png').convert('RGBA')); r = NGHIENG[k]; W = A.shape[1]; R = A if r == 1 else nghieng(A, r); d = 0 if r == 1 else 1; hx = gx if r == 1 else round((gx - (W - 1) / 2) * r + (round(W * r) - 1) / 2) + 1; v = np.zeros((100, 80, 4), np.uint8); y, x = ty - gy - d, tx - hx; v[y:y + R.shape[0], x:x + R.shape[1]] = R
    if t == 'hoa_tieu4':      # tua đỏ dưới trục, lấy từ hình gốc nhìn sau lưng
        a = goc(t, 's')[0]; o = np.zeros((100, 80), bool); o[73:90, 39:43] = True; z = o & (a[..., 0] > 95) & (a[..., 1] < 75) & (a[..., 3] > 0); l, n = nd.label(z, K3); z = l == np.bincount(l.ravel())[1:].argmax() + 1; g = np.zeros_like(a); g[z] = a[z]; g[nd.binary_dilation(z) & ~z] = (30, 8, 14, 255); g[:73] = 0; q = g[..., 3] > 0; v[q] = g[q]
    return v


def lam(t, k):
    if t in TIEU: return tieu(t, k)
    k = THAY.get((t, k), k); a, m = tu_dong(t, k); v = a.copy(); v[~m] = 0; hop = lambda x0, y0, x1, y1: (lambda z: (z.__setitem__((slice(y0, y1), slice(x0, x1)), True), z)[1])(np.zeros((100, 80), bool)); mau = lambda c: MAU[c](*(v[..., i].astype(int) for i in range(3)))
    for q in SUA.get((t, k), []):
        if q[0] == 'bo': v[hop(*q[2:]) & mau(q[1])] = 0
        if q[0] == 'da': v[trong(q[2:]) & mau(q[1])] = 0
        if q[0] == 'lay': z = trong(q[1:]) & (a[..., 3] > 0); v[z] = a[z]
        if q[0] == 'chep':
            z = trong(q[4:]) & (v[..., 3] > 0); g = v.copy(); ys, xs = np.nonzero(z)
            for i in range(1, q[3] + 1): y, x = ys + round(q[2] * i), xs + round(q[1] * i); o = (y >= 0) & (y < 100) & (x >= 0) & (x < 80); o &= v[np.clip(y, 0, 99), np.clip(x, 0, 79), 3] == 0; v[y[o], x[o]] = g[ys[o], xs[o]]
        if q[0] == 'day':
            (x0, y0), (x1, y1), (cx, cy) = q[1:]; n = max(abs(x1 - x0), abs(y1 - y0)); c = a[cy, cx].copy()
            for i in range(n + 1):
                x, y = round(x0 + (x1 - x0) * i / n), round(y0 + (y1 - y0) * i / n)
                if v[y, x, 3] == 0: v[y, x] = c
        if q[0] == 'soc':
            for x, y in q[3:]:
                for i in range(q[1], q[2] + 1):
                    if (x + y + i) % 2 == 0 and v[(x + y + i) // 2, (x + y - i) // 2, 3] == 0: v[(x + y + i) // 2, (x + y - i) // 2] = a[y, x]
        if q[0] == 'goi':
            for _ in range(5): v[hop(*q[1:]) & mau('toi') & nd.binary_dilation(v[..., 3] == 0)] = 0
        if q[0] == 'lap': z = trong(q[3:]) & (v[..., 3] == 0); g = np.roll(np.roll(v, -q[2], 0), -q[1], 1); v[z] = g[z]
        if q[0] == 'vien': v[hop(*q[1:5]) & (v[..., 3] > 0) & nd.binary_dilation(v[..., 3] == 0)] = v[q[6], q[5]]
        if q[0] == 'goc4':
            sx, sy = q[1:]; w = np.zeros_like(v)
            for y in range(100):
                for x in range(80):
                    X, Y = min(x, sx - x), max(y, sy - y); w[y, x] = v[Y, X] if 0 <= X < 80 and 0 <= Y < 100 else 0
            v = w
        if q[0] == 'nhin_truoc':
            f, m2 = tu_dong(t, 'n'); g = f.copy(); g[~m2] = 0; ys, xs = np.nonzero(m2); tot = (0,)
            for dy in range(-12, 13):
                for dx in range(-12, 13):
                    y, x = ys + dy, xs + dx; o = (y >= 0) & (y < 100) & (x >= 0) & (x < 80); n = ((v[y[o], x[o], 3] > 0) & (np.abs(v[y[o], x[o], :3].astype(int) - g[ys[o], xs[o], :3]).sum(-1) < 40)).sum()
                    if n > tot[0]: tot = (n, dx, dy)
            y, x = ys + tot[2], xs + tot[1]; o = (x >= q[1]) & (y >= q[2]) & (x < q[3]) & (y < q[4]); print(t, 'khớp', tot, len(ys)); z = hop(*q[1:]); v[z & (v[..., 3] == 0)] = 0; o &= v[np.clip(y, 0, 99), np.clip(x, 0, 79), 3] == 0; v[y[o], x[o]] = g[ys[o], xs[o]]
    l, n = nd.label(v[..., 3] > 0, K3); s = np.bincount(l.ravel()); v[(s[l] < 8) & (l > 0)] = 0; return v


def cat():
    os.makedirs(RA, exist_ok=True)
    for t in TEN:
        for k in 'scw' if t in RIENG_W else 'sc': Image.fromarray(lam(t, k)).save(f'{RA}{t}_{k}.png')


def xem(ra, k, K=6, chon=None, cot=5):
    from PIL import ImageDraw, ImageFont
    F = ImageFont.truetype('C:/Windows/Fonts/arial.ttf', 11); K, cot = int(K), int(cot); L = chon.split(',') if chon else TEN; w, h, y0 = 80, 76, 24; W = Image.new('RGB', (cot * w * K, -(-len(L) // cot) * h * K), (200, 60, 200)); d = ImageDraw.Draw(W)
    for i, t in enumerate(L):
        im = Image.fromarray(lam(t, k)).crop((0, y0, w, y0 + h)).resize((w * K, h * K), 0); X, Y = i % cot * w * K, i // cot * h * K; W.paste(im, (X, Y), im); d.rectangle((X, Y, X + w * K, Y + h * K), outline='white')
        for g in range(0, w, 10): d.text((X + g * K, Y), str(g), font=F, fill='white'); d.line((X + g * K, Y, X + g * K, Y + 4), fill='white')
        for g in range(30, 100, 10): d.text((X + 1, Y + (g - y0) * K), str(g), font=F, fill='white')
    W.save(ra)


if __name__ == '__main__': globals()[sys.argv[1]](*sys.argv[2:])
