"""Phi tiêu 4 cánh (Hỏa tiêu nữ, hoa_tieu4) giữ ĐÚNG MỘT HÌNH ở mọi khung.

AI tự vẽ phi tiêu thì mỗi khung một dáng. Cách làm (15/12):
  1. state "Dia xanh": phi tiêu sau lưng thay bằng đĩa xanh lá thuần (#00FF00) làm dấu.
  2. gen đòn j1d/j2d/j3d/kd từ state đó (tools/don_gen.py): AI chỉ cần cho biết đĩa ở đâu.
  3. tệp này: xoá đĩa xanh, dán phi tiêu cố định (cắt từ hình gốc = gốc trừ state "Tay khong"):
       - khung "lung": phi tiêu trên lưng, đúng chỗ như hình gốc, dịch theo đầu nhân vật;
       - khung "tay" : phi tiêu nguyên hình (nhìn thẳng) đặt vào tâm đĩa xanh rõ nhất;
       - khung khác  : không có phi tiêu (đã ném đi, game vẽ phi tiêu bay).
     Kết quả ghi vào <don>/lan9/<hướng>, chọn lan9 trong viec.json để don_gen.xem làm sạch như mọi đòn.
  python tools/dan_tieu4.py j1d
"""
import json
import os
import shutil
import sys

import numpy as np
from PIL import Image
from scipy import ndimage

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'gen_ai', 'don_moi', 'hoa_tieu4') + '/'
LAN = 9
LE = 22                         # nới khung ảnh mỗi bên (phi tiêu trong tay to, chìa ra ngoài khung 96)
# phi tiêu cắt từ hình gốc (96x96) và chỗ của nó trong hình gốc (góc trên trái)
CAT = {'north': (23, 24), 'south': (23, 23), 'east': (24, 27)}
DAU0 = 16                       # đỉnh đầu ở hình gốc
# đòn -> hướng -> (khung phi tiêu trên lưng, khung phi tiêu trong tay)
VIEC = {
    'j1d': {'east': ([0, 1], range(2, 10)), 'south': ([0], range(1, 8)), 'north': ([0, 1, 2], range(3, 12))},
}
# đòn -> hướng -> (giữ khung 0..n-1 của bản đĩa xanh, đoạn gen lại tay không thay phần sau)
#   j1d xuống: AI cho đĩa rơi xuống bụng, không ném -> gen lại 'tay' lan1 (khung khoá = khung 7 bỏ đĩa) cú vung tay không
NOI = {'j1d': {'south': (8, 'tay/lan1/south')}}


def xanh(x):
    return (x[..., 3] > 0) & (x[..., 1] > x[..., 0] + 50) & (x[..., 1] > x[..., 2] + 50)


def trang(x):
    """Vệt sáng trắng/vàng nhạt AI vẽ lúc ném (hình nhân vật không phi tiêu chỉ có 2-4 điểm như vậy)."""
    mn = x[..., :3].min(2)
    return (x[..., 3] > 0) & ((mn >= 215) | ((x[..., 0] >= 225) & (x[..., 1] >= 225) & (x[..., 2] < 170)))


def noi(ra, i, f):
    """Nối đoạn gen lại (tay không) vào sau: bỏ khung đầu (= khung khoá), lọc vệt trắng, nới khung như các khung khác."""
    x = np.array(Image.open(f).convert('RGBA')).astype(int); x[trang(x)] = 0
    lb, n = ndimage.label(x[..., 3] > 0, np.ones((3, 3)))          # chấm lấp lánh rời -> chỉ giữ khối người lớn nhất
    if n > 1: x[(lb > 0) & (lb != 1 + int(np.argmax(ndimage.sum(x[..., 3] > 0, lb, range(1, n + 1)))))] = 0
    im = Image.new('RGBA', (x.shape[1] + 2 * LE, x.shape[0] + 2 * LE)); im.paste(Image.fromarray(x.astype(np.uint8)), (LE, LE))
    im.save(f'{ra}/{i:02d}.png')


def dau(x, m):
    """Đỉnh đầu và tâm ngang của đầu (bỏ đĩa xanh)."""
    ys, xs = np.nonzero(m)
    y0 = ys.min(); o = ys <= y0 + 6
    return int(y0), float(xs[o].mean())


def lam(don):
    v_p = f'{D}{don}/viec.json'; v = json.load(open(v_p)); chon = {h: v['chon'][h] for h in v['chon'] if h != '_'}
    tieu_tay = Image.open(f'{D}tieu_north.png').convert('RGBA')
    goc = {h: np.array(Image.open(f'{D}goc_{h}.png').convert('RGBA')).astype(int) for h in CAT}
    for h, (lung, tay) in VIEC[don].items():
        nguon = v.setdefault('nguon', {}).setdefault(h, chon[h] if chon[h] != LAN else 1)   # lần AI gen (chạy lại không đọc lan9)
        vao = f'{D}{don}/lan{nguon}/{h}'; ra = f'{D}{don}/lan{LAN}/{h}'
        shutil.rmtree(ra, ignore_errors=True); os.makedirs(ra)
        g = goc[h]; gy, gx = dau(g, g[..., 3] > 0)
        tieu_lung = Image.open(f'{D}tieu_{h}.png').convert('RGBA')
        for f in sorted(x for x in os.listdir(vao) if x.endswith('.png')):
            i = int(f[:2]); x = np.array(Image.open(f'{vao}/{f}').convert('RGBA')).astype(int)
            mx = xanh(x)
            lb, n = ndimage.label(mx, np.ones((3, 3)))
            x[mx | ((x[..., 3] > 0) & (x[..., 1] > x[..., 0] + 12) & (x[..., 1] > x[..., 2] + 12))] = 0   # đĩa + bóng mờ xanh
            x[trang(x)] = 0
            im = Image.new('RGBA', (x.shape[1] + 2 * LE, x.shape[0] + 2 * LE)); im.paste(Image.fromarray(x.astype(np.uint8)), (LE, LE))
            if i in lung:
                y0, x0 = dau(x, x[..., 3] > 0)
                cx, cy = CAT[h]; im.alpha_composite(tieu_lung, (LE + int(round(cx + x0 - gx)), LE + cy + y0 - gy))
            elif i in tay and n:
                x_ = np.array(Image.open(f'{vao}/{f}').convert('RGBA')).astype(int)
                dam = [((lb == k) & (x_[..., 1] > 200) & (x_[..., 0] < 90)).sum() for k in range(1, n + 1)]
                k = int(np.argmax(dam)) + 1; ys, xs = np.nonzero(lb == k)
                cx, cy = xs.mean(), ys.mean()
                im.alpha_composite(tieu_tay, (LE + int(round(cx - tieu_tay.width / 2)), LE + int(round(cy - tieu_tay.height / 2))))
            if don in NOI and h in NOI[don] and i >= NOI[don][h][0]: continue
            im.save(f'{ra}/{f}')
        if don in NOI and h in NOI[don]:
            n0, nguon = NOI[don][h]; fs = sorted(x for x in os.listdir(D + nguon) if x.endswith('.png'))[1:]
            for k, f in enumerate(fs): noi(ra, n0 + k, D + nguon + '/' + f)
        v['chon'][h] = LAN
    json.dump(v, open(v_p, 'w'))
    print(don, 'xong -> lan', LAN)


if __name__ == '__main__':
    lam(sys.argv[1])
