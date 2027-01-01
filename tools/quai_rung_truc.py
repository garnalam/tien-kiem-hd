"""Quái Rừng Trúc Xanh (user chọn Mẫu 1 khỉ vàng, 29/12/2026).   py -X utf8 tools/quai_rung_truc.py   (ở thư mục project)
   Hầu Yêu đầu đàn: hình PixelLab gen_ai/ban_do/moc/rung_truc_xanh/quai/hau_yeu/<động tác>_<khung>.png, quay mặt sang phải.
   -> chien_dau/hau_dau_dan.png (+_khoi): ô 144x144, chân ở hàng 138. 29 cột: đứng 0-3, đi 4-11, giơ tay 12-14, đập 15-19, trúng đòn 20, ngã 21-28.
   Rắn trúc: chien_dau/ran_nuoc.png đổi sang màu xanh trúc -> chien_dau/ran_truc.png (+_khoi), xếp cột y như rắn nước."""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
sys.path.insert(0, 'tools')
from nhan_vat_kho import luu, khoi
Q = 'gen_ai/ban_do/moc/rung_truc_xanh/quai/hau_yeu/'
def doc(t): a = np.array(Image.open(Q + t + '.png').convert('RGBA')); a[a[..., 3] < 128] = 0; a[a[..., 3] > 0, 3] = 255; return a
def sach(t):
    """Vệt trắng thừa lúc đập tay: chỗ trắng lấy lại cánh tay ở khung sau."""
    a = doc(t)
    if t in ('danh_5', 'danh_6', 'danh_7'):
        y, x = np.mgrid[:144, :144]; s = (a[..., 3] > 0) & (a[..., :3].min(2) > 200) & (x > 70) & ((y > 82) | (x > 116)); s = nd.binary_dilation(s, np.ones((3, 3)))
        b = doc('danh_8') if t == 'danh_7' else sach('danh_7'); a[s] = b[s]
    lb, n = nd.label(a[..., 3] > 0, np.ones((3, 3))); d = nd.sum(a[..., 3] > 0, lb, range(n + 1)); a[(lb > 0) & (d[lb] < 60)] = 0; return a
DS = ['dung_0', 'dung_2', 'dung_4', 'dung_3'] + [f'di_{i}' for i in range(1, 9)] + ['danh_1', 'danh_2', 'danh_3', 'danh_4', 'danh_5', 'danh_6', 'danh_7', 'danh_8', 'dau_4'] + [f'nga_{i}' for i in (2, 3, 4, 5, 6, 7, 8, 8)]
def khung(t): a = sach(t); y = np.nonzero(a[..., 3].any(1))[0].max(); return Image.fromarray(np.roll(a, 137 - y, 0))
def ran_truc():
    a = np.array(Image.open('chien_dau/ran_nuoc.png').convert('RGBA')).astype(float); r, g, b = a[..., 0], a[..., 1], a[..., 2]; l = a[..., :3] @ np.array([.3, .59, .11]); do = (r > 1.6 * g) & (r > 1.4 * b) & (r > 90)
    M = np.array([(14, 34, 20), (30, 74, 34), (62, 122, 44), (120, 176, 58), (190, 220, 104), (240, 246, 184)], float); c = M[np.digitize(l, (28, 52, 84, 128, 180))]; c[do] = a[..., :3][do]; return Image.fromarray(np.dstack([c, np.where(a[..., 3] > 127, 255, 0)]).astype(np.uint8))
if __name__ == '__main__':
    K = [khung(t) for t in DS]; W = Image.new('RGBA', (144 * len(K), 144)); [W.paste(k, (i * 144, 0)) for i, k in enumerate(K)]
    luu(W, 'chien_dau/hau_dau_dan.png'); khoi(W, 'chien_dau/hau_dau_dan_khoi.png'); R = ran_truc(); luu(R, 'chien_dau/ran_truc.png'); khoi(R, 'chien_dau/ran_truc_khoi.png'); print(len(K), W.size, R.size)
