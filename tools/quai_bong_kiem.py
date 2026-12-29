"""Bảng hình bóng kiếm vàng hóa điên, quái Kiếm Trủng: Chân Núi (user chọn Bản 1, 28/12/2026).   py -X utf8 tools/quai_bong_kiem.py   (ở thư mục project)
   Hình PixelLab: gen_ai/ban_do/kim/kiem_trung_chan_nui/quai/bong_kiem/<động tác>_<khung>.png, quay mặt sang phải, màu gốc; vàng, máu quỷ đỏ nhuộm ở đây.
   -> chien_dau/bong_kiem.png (+_khoi): ô 144x120, chân ở hàng 116, xếp cột như xuong_quy.
   32 cột: đứng 0-3, đi 4-11, đánh 12-18, trúng đòn 19, quỳ rồi tan thành bụi vàng 20-27, quỳ chống kiếm rồi đứng dậy 28-31."""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
sys.path.insert(0, 'tools')
from nhan_vat_kho import luu, khoi
Q = 'gen_ai/ban_do/kim/kiem_trung_chan_nui/quai/bong_kiem/'; M = np.array([(120, 58, 8), (176, 98, 14), (222, 146, 34), (250, 196, 72), (255, 236, 150)], float)
XOA = {'danh_6': [(56, 0, 80, 34), (56, 30, 72, 54)]}                                         # vệt trắng thừa sau đầu
def doc(t):
    a = np.array(Image.open(Q + t + '.png').convert('RGBA')).astype(float); a[a[..., 3] < 128] = 0; L = a[..., :3].sum(2)
    for x0, y0, x1, y1 in XOA.get(t, ()): o = np.zeros(L.shape, bool); o[y0:y1, x0:x1] = True; a[o & (L > 150)] = 0
    lb, n = nd.label(a[..., 3] > 0, np.ones((3, 3))); d = nd.sum(a[..., 3] > 0, lb, range(n + 1)); a[(lb != int(np.argmax(d[1:])) + 1)] = 0; return a      # chỉ giữ thân người, bỏ mọi mảng bay rời
def vang(a):
    al = a[..., 3] > 0; r, g, b = a[..., 0], a[..., 1], a[..., 2]; l = a[..., :3] @ np.array([.3, .59, .11]); do = al & (r > 90) & (r > 1.9 * g) & (r > 1.9 * b)
    c = M[np.digitize(np.clip((l - 6) / 170, 0, 1) ** .8, (.16, .38, .6, .82))]; y = np.mgrid[:120, :144][0]; q = np.round(np.clip((y - 92) / 24, 0, 1) * 5) / 5 * .82; c = c * (1 - q[..., None]) + np.array((112, 8, 40.)) * q[..., None]
    v = al & ~nd.binary_erosion(np.pad(al, 1))[1:-1, 1:-1]; c[v] = np.where((q[v] > .3)[:, None], (150, 26, 44), (232, 158, 40)); c[do] = (255, 44, 40); return np.dstack([c, al * 255.]).clip(0, 255).astype(np.uint8)
def tan(a, k):                                                                               # k 0..1: rã từ trên xuống thành bụi vàng bay lên
    g = np.random.default_rng(5); n = np.kron(g.random((60, 72)), np.ones((2, 2))); al = a[..., 3] > 0; ys = np.nonzero(al.any(1))[0]; y = (np.mgrid[:120, :144][0] - ys[0]) / (ys[-1] - ys[0]); mat = al & (n * .55 + y * .45 < k); o = a.copy(); o[mat] = 0
    for yy, xx in zip(*np.nonzero(mat)):
        if g.random() < .16 * (1.15 - k): p, x = int(yy - 5 - 30 * k * g.random()), int(xx + g.integers(-5, 6)); (0 <= p < 119 and 0 <= x < 143) and o.__setitem__((slice(p, p + 2), x), (255, int(g.integers(170, 235)), 90, 255))
    return o
DS = ['dung_0', 'dung_3', 'dung_4', 'dung_3'] + [f'di_{i}' for i in range(1, 9)] + ['danh_1', 'danh_2', 'danh_5', 'danh_6', 'danh_7', 'danh_7', 'danh_8', 'dau_4', 'nga_1', 'nga_3', 'nga_5', ('nga_5', .22), ('nga_5', .42), ('nga_5', .60), ('nga_5', .78), ('nga_5', .92), 'nga_7', 'nga_4', 'nga_3', 'nga_2']
def khung(t):
    k = 0
    if isinstance(t, tuple): t, k = t
    a = doc(t); y = np.nonzero(a[..., 3].any(1))[0].max(); a = np.roll(a, 115 - y, 0); a = vang(a); return Image.fromarray(tan(a, k) if k else a)
if __name__ == '__main__':
    K = [khung(t) for t in DS]; W = Image.new('RGBA', (144 * len(K), 120)); [W.paste(k, (i * 144, 0)) for i, k in enumerate(K)]
    luu(W, 'chien_dau/bong_kiem.png'); khoi(W, 'chien_dau/bong_kiem_khoi.png'); print(len(K), W.size)
