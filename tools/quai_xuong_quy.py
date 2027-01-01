"""Bảng hình xương quỷ Chiến Trường Cổ.   py -X utf8 tools/quai_xuong_quy.py   (ở thư mục project)
   Hình PixelLab: gen_ai/ban_do/kim/chien_truong_co/quai/xuong_quy/ (<động tác>_<khung>.png; lan_1/ = lần vẽ đầu, còn tuyết trên vai), quay mặt sang phải.
   -> chien_dau/xuong_quy.png (+_khoi): ô 144x120, chân ở hàng 116.
   32 cột: đứng 0-3, đi 4-11, đánh 12-18, trúng đòn 19, gục 20-27, đống xương phủ tuyết rồi đứng dậy 28-31."""
import os, sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
sys.path.insert(0, 'tools')
from nhan_vat_kho import luu, khoi
Q = 'gen_ai/ban_do/kim/chien_truong_co/quai/xuong_quy/'; XUONG = np.array([(221, 214, 178), (196, 188, 157), (160, 155, 135), (107, 102, 93)]); DEN = (3, 3, 9)
def doc(t): a = np.array(Image.open(Q + t + '.png').convert('RGBA')); a[a[..., 3] < 128] = 0; a[a[..., 3] > 0, 3] = 255; return a
def la_tuyet(a): r, g, b = [a[..., i].astype(int) for i in range(3)]; return (a[..., 3] > 0) & (((b >= r + 12) & (g >= r + 6) & (r + g + b > 330)) | ((r > 224) & (g > 224) & (b > 205)))
def la_tim(a): r, g, b = [a[..., i].astype(int) for i in range(3)]; return (a[..., 3] > 0) & (b > g + 30) & (r > g + 14)
def sach(t, xoa=(), loc=14):
    """Tuyết và vệt trắng: trong ô `xoa` thì bỏ hẳn (cả viền đen dính theo), chỗ khác thì đổi thành màu xương."""
    a = doc(t); s = la_tuyet(a)
    for x0, y0, x1, y1 in xoa:
        o = np.zeros(s.shape, bool); o[y0:y1, x0:x1] = True; v = nd.binary_dilation(s & o, np.ones((3, 3)), 2) & o & (a[..., :3].astype(int).sum(2) < 330) & (a[..., 2].astype(int) >= a[..., 0]); a[(s & o) | v] = 0; s &= ~o
    L = a[..., :3].astype(int).sum(2); a[s, :3] = XUONG[np.digitize(L[s], [690, 600, 500], right=False)]
    lb, n = nd.label(a[..., 3] > 0, np.ones((3, 3))); d = nd.sum(a[..., 3] > 0, lb, range(n + 1)); a[(lb > 0) & (d[lb] < loc)] = 0; return a
def phu_tuyet(a, day=3):
    """Tuyết đọng trên mặt trên của đống xương."""
    a = a.copy(); m = a[..., 3] > 0; r = np.random.default_rng(3); cu = 0
    for x in range(a.shape[1]):
        ys = np.nonzero(m[:, x])[0]
        if len(ys) == 0: continue
        n = day + r.integers(-1, 2)
        for y in ys[:n]: a[y, x] = (229, 245, 253, 255) if y - ys[0] < n - 1 else (173, 194, 216, 255)
    return a
CO = {'lan_1/nga_4': [(44, 52, 58, 74)], 'lan_1/nga_5': [(42, 58, 60, 84)], 'lan_1/nga_6': [(38, 66, 60, 90)], 'lan_1/nga_7': [(30, 78, 57, 102)]}      # mảng tuyết trôi tuột khỏi vai lúc gục
DS = ['dung_0', 'dung_2', 'dung_4', 'dung_3'] + [f'di_{i}' for i in range(1, 9)] + ['lan_1/danh_2', 'lan_1/danh_3', 'lan_1/danh_4', 'lan_1/danh_5', 'danh_6', 'danh_7', 'danh_8', 'lan_1/dau_4'] + [f'lan_1/nga_{i}' for i in (3, 4, 5, 6, 7, 9, 9, 10)] + ['dong', 'lan_1/nga_9', 'lan_1/nga_6', 'lan_1/nga_4']
def khung(t):
    a = sach('lan_1/nga_10' if t == 'dong' else t, CO.get(t, ()))
    if t == 'dong': a[la_tim(a), :3] = (24, 18, 30); a = phu_tuyet(a)      # đang nằm: hốc mắt tắt, tuyết đọng bên trên
    y = np.nonzero(a[..., 3].any(1))[0].max(); o = np.zeros_like(a); k = 115 - y; o[max(k, 0):120 + min(k, 0)] = a[max(-k, 0):120 - max(k, 0)]; return Image.fromarray(o)
if __name__ == '__main__':
    K = [khung(t) for t in DS]; W = Image.new('RGBA', (144 * len(K), 120)); [W.paste(k, (i * 144, 0)) for i, k in enumerate(K)]
    luu(W, 'chien_dau/xuong_quy.png'); khoi(W, 'chien_dau/xuong_quy_khoi.png'); print(len(K), W.size)
