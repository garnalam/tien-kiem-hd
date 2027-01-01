"""Hổ núi và tinh rễ thông, quái Rừng Thông Núi (user chọn hổ mẫu 2, tinh rễ mẫu 1 ngày 30/12/2026).   py -X utf8 tools/quai_rung_thong.py [ảnh xem thử]
   Hình PixelLab gen_ai/ban_do/tho/rung_thong_nui/quai/<ho|re>_<cử động>_<khung>.png (hổ 168x120 chân hàng 113, tinh rễ 152x136 chân hàng 129), quay mặt sang phải.
   -> chien_dau/ho_nui.png (+_khoi): ô 128x96, chân ở hàng 91. 41 cột: đứng 0-3, đi 4-11, chạy 12-19, thu mình 20-23, bay vồ 24-27, đáp xuống 28-31 (ba dáng vẽ riêng ho_dang_1..3), trúng đòn 32, ngã 33-40.
   -> chien_dau/tinh_re_thong.png (+_khoi): ô 112x96, chân ở hàng 91. 29 cột: đứng 0-3, đi 4-11, giơ tay 12-14, cắm tay xuống đất 15-19, trúng đòn 20, ngã 21-28.
   -> chien_dau/re_troi.png: rễ trồi lên khỏi đất, 6 khung 80x80, gốc ở hàng 71 (vẽ bằng mã, cùng màu tinh rễ); chien_dau/re_nut.png: vết đất nứt báo trước 72x72."""
import sys, math
import numpy as np
from PIL import Image
from scipy import ndimage as nd
sys.path.insert(0, 'tools')
from nhan_vat_kho import luu, khoi
from quai_vach_day_leo import thu, bang
Q = 'gen_ai/ban_do/tho/rung_thong_nui/quai/'
def mo(t):                                                                                   # chỉ giữ thân, bỏ đất văng rời
    a = np.array(Image.open(f'{Q}{t}.png').convert('RGBA')); a[a[..., 3] < 128] = 0; a[a[..., 3] > 0, 3] = 255
    lb, n = nd.label(a[..., 3] > 0, np.ones((3, 3))); d = nd.sum(a[..., 3] > 0, lb, range(n + 1)); d[0] = 0; a[lb != d.argmax()] = 0; return a
day = lambda a: int(np.nonzero(a[..., 3].any(1))[0].max())
def bo(con, cd, ds, k, CW, CH, tam, chan):
    A = {i: mo(f'{con}_{cd}_{i}') for i in set(ds)}; y = max(day(a) for a in A.values()) if cd != 'nga' else None
    return [thu(A[i], k, CW, CH, (tam, y or day(A[i])), (CW // 2, chan)) for i in ds]
def bay(i, nghieng=0, dat=None):                                                             # dáng vồ của hổ (ho_dang_1..3): nghiêng bấy nhiêu độ (dương: ngẩng đầu), hàng `dat` coi là mặt đất lúc do_bay = 0
    a = Image.fromarray(mo(f'ho_dang_{i}')).rotate(nghieng, Image.NEAREST, center=(84, 66)); a = np.array(a); return thu(a, .72, 128, 96, (82, dat or day(a)), (64, 91))
L8 = tuple(range(1, 9))
def ho(): f = lambda cd, *ds: bo('ho', cd, ds, .72, 128, 96, 82, 91); return f('dung', 1, 2, 3, 4) + f('di', *L8) + f('chay', *L8) + f('nga', 2, 3, 4, 4) + [bay(2, 5, 108), bay(2, -3, 106), bay(1, -2, 100), bay(1, -13, 100)] + [bay(3), bay(3)] + f('nga', 3) + f('dung', 1) + f('nga', 3) + f('nga', 2, 3, 4, 5, 6, 7, 8, 8)
def re(): f = lambda cd, *ds: bo('re', cd, ds, .6, 112, 96, 76, 91); return f('dung', 1, 2, 3, 2) + f('di', *L8) + f('dam', 2, 3, 4) + f('dam', 5, 6, 7, 6, 8) + f('nga', 2) + f('nga', 1, 2, 5, 6, 7, 8, 8, 8)
MAU = np.array([(38, 18, 20), (84, 40, 34), (124, 60, 46), (162, 84, 62), (196, 114, 84)])      # màu rễ của tinh rễ thông
# gốc (x), độ cao, độ ngả, độ cong, nửa bề rộng gốc
RE_ = [(40, 60, 3, -7, 6.2), (27, 44, -13, 8, 4.8), (53, 47, 14, -8, 5.0), (18, 26, -12, 7, 3.4), (63, 28, 13, -7, 3.6), (34, 33, -6, -8, 3.6), (47, 31, 6, 9, 3.4)]
def re_troi(len_):                                                                           # len_: rễ nhô lên được bao nhiêu phần
    W, H, G = 80, 80, 71; a = np.zeros((H, W, 4), np.uint8); yy, xx = np.mgrid[0:H, 0:W]
    for j in (3, 4, 1, 2, 5, 6, 0):
        x0, h, nga, cong, r0 = RE_[j]; h_ = h * min(1, len_ * (1.1 - .05 * (j % 4))); u = (G + 2 - (yy + .5)) / max(h_, 1.); v = np.clip(u, 0, 1); full = v * h_ / h
        cx = x0 + nga * full + cong * np.sin(full * math.pi) + .9 * np.sin(full * 9 + j * 2); r = np.maximum(r0 * (1 - v) ** .72 * (1 + .14 * np.sin(yy * .8 + j)), .75); d = (xx + .5 - cx) / r
        m = (np.abs(d) < 1) & (u > 0) & (u < 1); s = 2.6 - d * 1.5 + .9 * np.sin(d * 5 + full * 14 + j) ; q = np.clip(np.round(s), 1, 4).astype(int); vien = nd.binary_dilation(m) & ~m & (yy < G + 3); a[vien] = (*MAU[0], 255); a[m] = np.dstack([MAU[q], np.full(q.shape, 255)])[m]
    g = np.random.default_rng(4)                                                             # ụ đất vỡ quanh gốc
    for _ in range(46):
        x, y, r = 40 + g.normal(0, 15), G + g.uniform(-2, 5), g.uniform(1.2, 3.4) * min(1, .5 + len_); m = ((xx - x) / 1.5) ** 2 + (yy - y) ** 2 < r * r; c = np.array(((96, 58, 38), (128, 82, 52), (158, 108, 70))[int(g.integers(3))]); a[m] = (*c, 255); a[m & (yy > y + r * .3)] = (*(c * .7).astype(int), 255)
    a[G + 7:] = 0; return Image.fromarray(a)
def re_nut():
    a = np.zeros((72, 72, 4), np.uint8); g = np.random.default_rng(9)
    for i in range(9):
        q = i / 9 * 2 * math.pi + g.uniform(-.2, .2); x = y = 36.
        for t in range(int(g.uniform(20, 32))):
            q += g.uniform(-.34, .34); x += math.cos(q); y += math.sin(q); r = 2.2 * (1 - t / 34)
            for du in range(-2, 3):
                for dv in range(-2, 3):
                    u, v = int(x + du), int(y + dv)
                    if 0 <= u < 72 and 0 <= v < 72 and du * du + dv * dv <= r * r + .6: a[v, u] = (46, 24, 18, 255)
    m = a[..., 3] > 0; e = nd.binary_dilation(m, iterations=1) & ~m; a[e] = (150, 96, 58, 255); return Image.fromarray(a)
if __name__ == '__main__':
    B = {}
    for t, F, w, h in (('ho_nui', ho(), 128, 96), ('tinh_re_thong', re(), 112, 96)): W = bang(F, w, h); luu(W, f'chien_dau/{t}.png'); khoi(W, f'chien_dau/{t}_khoi.png'); B[t] = (F, w, h); print(t, W.size, len(F))
    R = [re_troi(k) for k in (.22, .6, 1., .97, 1., .5)]; bang(R, 80, 80).save('chien_dau/re_troi.png'); re_nut().save('chien_dau/re_nut.png')
    if len(sys.argv) > 1:
        nv = Image.open('nhan_vat/di_chuyen.png').convert('RGBA').crop((0, 0, 72, 72)); T = Image.new('RGB', (1408, 96 * 8 + 84), (112, 138, 74)); y = 0
        for t, (F, w, h) in B.items():
            n = 1280 // w
            for i, q in enumerate(F): T.paste(q, (i % n * w, y + i // n * h), q)
            T.paste(nv, (1310, y + 24), nv); y += -(-len(F) // n) * h
        [T.paste(q, (i * 90, y), q) for i, q in enumerate(R + [re_nut()])]; T.save(sys.argv[1])
