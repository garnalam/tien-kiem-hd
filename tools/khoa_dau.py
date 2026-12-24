"""Khóa đầu nhân vật (user 24/12: "mặt bị biến đổi liên tục"): AI vẽ mỗi khung một nét mặt khác, nên dò vị trí đầu rồi đặt đúng MỘT cái đầu gốc vào mọi khung.
   khoa(ảnh 256, 'east'|'south'|'north') -> (ảnh đã khóa, dx, dy, độ lệch)."""
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
G = 'gen_ai/don_moi/tho_riu_nu/'
# ảnh mẫu, viền đầu (tọa độ ảnh mẫu), dòng bắt đầu nhường cho lông vai / tay, điểm giữa bím tóc
MAU = {'east': (G + 'kn5/k_xung/east_1/17.png', [(98, 121), (109, 121), (118, 124), (123, 131), (128, 137), (128, 150), (123, 156), (116, 157), (113, 153), (107, 152), (104, 149), (104, 146), (99, 149), (95, 146), (95, 134), (98, 132)], 152),
       'south': (G + 'goc_south.png', [(52, 28), (62, 28), (66, 34), (68, 38), (68, 44), (71, 50), (71, 60), (66, 62), (62, 67), (51, 67), (48, 62), (43, 58), (44, 51), (39, 52), (39, 46), (42, 44), (42, 37), (47, 37), (48, 33)], 60),
       'north': (G + 'kn5/k_xung/north_1/05.png', [(116, 123), (133, 123), (138, 134), (144, 143), (143, 148), (136, 152), (132, 153), (118, 153), (114, 152), (109, 147), (109, 142), (113, 134), (117, 131)], 150)}
_d = lambda x0, y0, L: [(x0 + x, y0 + y) for x, y in L]      # nhìn lên mà đầu nghiêng phải / trái
MAU['north_phai'] = (G + 'kn5/g_khai/north_2/09.png', _d(115, 153, [(14, 6), (27, 6), (30, 10), (36, 8), (40, 10), (40, 17), (44, 21), (44, 30), (41, 33), (38, 38), (34, 38), (32, 33), (28, 31), (20, 31), (16, 27), (10, 25), (10, 19), (13, 17), (12, 10)]), 183)
MAU['north_trai'] = (G + 'kn5/g_khai/north_2/19.png', _d(91, 149, [(22, 6), (36, 6), (39, 10), (39, 25), (35, 25), (33, 27), (28, 32), (22, 31), (18, 31), (16, 38), (12, 38), (11, 33), (6, 32), (6, 20), (11, 16), (10, 9), (15, 8), (19, 11)]), 179)
_m = {}


def mau(h):
    if h not in _m:
        f, pl, yl = MAU[h]; a = Image.open(f).convert('RGBA'); k = Image.new('L', a.size); ImageDraw.Draw(k).polygon(pl, fill=1, outline=1); q = np.array(a).astype(int); m = (np.array(k) > 0) & (q[..., 3] > 128); do = m & (q[..., 0] > 165) & (q[..., 1] < 66) & (q[..., 2] < 66); q[do, :3] = (170, 74, 56); ys, xs = np.nonzero(m); y0, x0 = ys.min(), xs.min(); _m[h] = (q[y0:ys.max() + 1, x0:xs.max() + 1], m[y0:ys.max() + 1, x0:xs.max() + 1], yl - y0)
    return _m[h]
def toc(q): r, g, b = q[..., 0], q[..., 1], q[..., 2]; return (q[..., 3] > 128) & (r > 70) & (r < 215) & (r - g > 45) & (g - b < 31) & (b - g < 40) & (g < 125)      # tóc đỏ nâu
def lay(im, h, quanh=None):      # dò chỗ đặt đầu: so tóc, búi, vương miện (bỏ khuôn mặt vì mặt là thứ đang sai)
    T, M, _ = mau(h); q = np.array(im.convert('RGBA')).astype(int); hh, ww = M.shape; tt = toc(T) & M; va = M & (T[..., 0] > 190) & (T[..., 1] > 130) & (T[..., 2] < 110); W = np.where(tt, 1., np.where(va, 2., 0.)); den = M & (T[..., :3].max(-1) < 40); W[den] = .5; tq = toc(q); ys, xs = np.nonzero(tq); tot = None
    ya, xa = int(np.percentile(ys, 1)), int(np.median(xs)); R = range(max(0, ya - 14), min(256 - hh, ya + 18)), range(max(0, xa - ww - 6), min(256 - ww, xa + 14))
    if quanh: R = range(quanh[1] - 5, quanh[1] + 6), range(quanh[0] - 5, quanh[0] + 6)
    for y in R[0]:
        for x in R[1]:
            o = q[y:y + hh, x:x + ww]; e = np.where(o[..., 3] > 128, np.minimum(np.abs(o[..., :3] - T[..., :3]).sum(-1), 220), 220); s = (e * W).sum() / W.sum()
            if tot is None or s < tot[0]: tot = (s, x, y)
    return tot
def khoa(im, h, quanh=None, dy=(0, 0), xoa=60, mai=False, riu=False):
    T, M, yl = mau(h); s, x, y = lay(im, h, quanh); x += dy[0]; y += dy[1]; q = np.array(im.convert('RGBA')).astype(int); hh, ww = M.shape; K = np.ones((3, 3)); B = np.zeros(q.shape[:2], bool); B[y:y + hh, x:x + ww] = M; rong = nd.binary_dilation(B, K, 8)
    r, g, b = q[..., 0], q[..., 1], q[..., 2]; L = q[..., :3].mean(-1); co = q[..., 3] > 128; tc = toc(q); da = co & (r > 215) & (g > 140) & (b > 122) & (r - b > 34) & (r - g > 27); toi = co & (L < 34)
    go = co & (r > 95) & (r < 165) & (g > 58) & (r - g <= 45) & (r - b > 38) & (r - b < 95); thep = co & (abs(r - g) < 45) & (abs(g - b) < 26) & (L > 95) & (L < 215) & ~da      # cán gỗ, lưỡi thép
    rl = nd.binary_opening(go | thep, K); vk = nd.binary_dilation(rl, K, 5) if h != 'north' else nd.binary_dilation(rl, K, 3); vm = co & (r > 150) & (g > 95) & (b < 120) & ~da & ~vk
    yy, xx = np.mgrid[:256, :256]; tren = yy < y + yl; vung = rong & tren
    lb, n = nd.label((tc | da | vm) & ~B & (yy < y + yl + 6), K); z = nd.sum(rong & tren, lb, range(1, n + 1)) / np.maximum(1, nd.sum(lb > 0, lb, range(1, n + 1))) if n else []; dt = nd.sum(lb > 0, lb, range(1, n + 1)) if n else []
    bo = np.zeros_like(co)
    for i in range(n):
        if (z[i] > .6 and dt[i] <= xoa): bo |= lb == i + 1
    if h == 'east': bo |= tc & ~B & rong & tren & (xx > x + ww // 2)      # tóc mái của đầu cũ thò ra trước mặt
    if mai: bo |= co & ~B & rong & (yy < y + yl - 5) & (xx > x + ww // 2)      # đầu cũ nhìn chếch, to hơn: dọn hết phần thò ra trước
    giu_vk = nd.binary_dilation(rl, K, 3) & ~tc; con = co & ~toi & ~B & ~bo; bo |= toi & ~B & rong & tren & ~nd.binary_dilation(con, K) & ~giu_vk      # viền đen mồ côi quanh đầu cũ
    R_ = co & ~bo & ~B; bo |= R_ & ~nd.binary_opening(R_, np.ones((2, 2))) & rong & tren & ~giu_vk      # sợi mảnh 1 điểm ảnh còn sót
    if riu: bo &= ((tc | da) & ~nd.binary_dilation(rl, K, 4)) | ((xx > x + ww // 2) if h == 'east' and riu == 1 else False)      # rìu nằm sát đầu: chỉ dọn tóc và da, giữ nguyên lưỡi, đai vàng và viền của rìu
    o = q.copy(); o[bo] = 0; long_ = co & (np.min(q[..., :3], -1) > 170) & (r - b < 40); mat = (xx > x + ww * .3) & (xx < x + ww * .74) if h == 'south' else (xx > x + ww * .6) & (yy < y + yl + 2) if h == 'east' else np.zeros_like(co)
    giu = B & ~tren & co & ~tc & ~da & ~mat & (long_ | (toi & nd.binary_dilation(long_, K)))      # lông vai che cằm: giữ
    S_ = np.zeros_like(q); S_[y:y + hh, x:x + ww] = T; d = B & ~giu; o[d] = S_[d]
    lt = nd.binary_fill_holes(o[..., 3] > 0) & (o[..., 3] == 0) & co; I, n = nd.label(lt, K); z = np.bincount(I.ravel(), minlength=n + 1); z[0] = 0; lo = (z[I] > 0) & (z[I] <= 14); o[lo] = q[lo]      # lỗ kín li ti: trả lại điểm ảnh gốc
    lb, n = nd.label(o[..., 3] > 0, K); dt = np.bincount(lb.ravel()); dt[0] = 9999; o[(dt[lb] <= 14) & rong] = 0; return Image.fromarray(o.clip(0, 255).astype('uint8')), x, y, s


def khoa5(im, b, k):      # chọn đầu gốc đúng thế cho từng bộ dáng chiêu 5; b = '../kn5/<bộ>/<hướng>_<số>'
    bo, hg = b.split('/')[-2:]; h = hg.split('_')[0]; k = int(k)
    sat = {('east', 'k_lenh'): (1, 2, 3), ('east', 'k_xung'): (14, 15, 22), ('east', 'g_khai'): (27, 37, 38, 39, 40), ('south', 'k_lenh'): (1, 2, 3), ('south', 'k_xung'): (18, 19, 20, 21, 22), ('south', 'g_khai'): (30, 34, 40), ('north', 'k_lenhn'): (14, 15), ('north', 'k_xung'): (10, 11, 14, 15, 16, 17, 18, 20), ('north', 'g_khai'): (29, 30, 33, 34, 40)}.get((h, bo), ()); rk = (2 if bo == 'g_khai' else 1) if k in sat else 0
    if h == 'east': return khoa(im, h, riu=rk, mai=bo == 'k_lenh' and 4 <= k <= 11)[0]
    if h == 'south': return khoa(im, h, riu=rk)[0]
    if bo == 'g_khai' and k <= 10: return khoa(im, 'north_phai')[0]
    if bo == 'g_khai' and 15 <= k <= 27: return khoa(im, 'north_trai')[0]
    if (bo == 'k_xung' and 21 <= k <= 25) or (bo == 'k_lenhn' and k <= 3) or (bo == 'g_khai' and k == 28): return im      # quay lưng, đầu chỉ ngoảnh, không thấy mặt
    return khoa(im, h, riu=rk)[0]
