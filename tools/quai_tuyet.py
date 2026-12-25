"""Bảng hình quái Đồng Tuyết Trắng: sói tuyết, quỷ nhỏ (dùng được cho mọi vùng), thỏ tuyết.   py -X utf8 tools/quai_tuyet.py   (ở thư mục project)
   Hình PixelLab: gen_ai/ban_do/kim/dong_tuyet/quai/<con>/<động tác>_<khung>.png, quay mặt sang phải.
   -> chien_dau/quai_tuyet.png (+_khoi): ô 112x80, chân ở hàng 76; 37 cột; hàng 0 sói, hàng 1 quỷ nhỏ.   canh/kim/dong_tuyet/tho.png: ô 48x40, chân hàng 36, 4 khung ngồi + 8 khung nhảy."""
import os, sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
sys.path.insert(0, 'tools')
from nhan_vat_kho import luu, khoi
Q = 'gen_ai/ban_do/kim/dong_tuyet/quai/'
def khung(k, t, i, loc=8):
    a = np.array(Image.open(f'{Q}{k}/{t}_{i}.png').convert('RGBA')); a[a[..., 3] < 128] = 0; lb, n = nd.label(a[..., 3] > 0, np.ones((3, 3))); d = nd.sum(a[..., 3] > 0, lb, range(n + 1)); a[(lb > 0) & (d[lb] < loc)] = 0; return Image.fromarray(a)      # bỏ chấm lẻ rơi ngoài con vật
SOI = [('dung', range(1, 5)), ('di', range(1, 9)), ('chay', range(1, 9)), ('can', range(1, 9)), ('dau', [3]), ('nga', range(1, 9))]      # 0-3, 4-11, 12-19, 20-27, 28, 29-36
QUY = [('dung', range(1, 5)), ('chay', range(1, 9)), ('cao', range(1, 9)), ('dau', [3])]                                                     # 0-3, 4-11, 12-19, 20
W = Image.new('RGBA', (112 * 37, 160))
for r, (k, bo) in enumerate((('soi', SOI), ('quy', QUY))):
    for c, (t, i) in enumerate([(t, i) for t, ds in bo for i in ds]): im = khung(k, t, i, 40 if t == 'dau' else 8); W.alpha_composite(im, (c * 112 + (112 - im.width) // 2, r * 80 + 80 - im.height))
luu(W, 'chien_dau/quai_tuyet.png'); khoi(W, 'chien_dau/quai_tuyet_khoi.png')
os.makedirs('canh/kim/dong_tuyet', exist_ok=True); T = Image.new('RGBA', (48 * 12, 40))
for c, (t, i) in enumerate([('ngoi', i) for i in range(1, 5)] + [('nhay', i) for i in range(1, 9)]): T.alpha_composite(khung('tho', t, i), (c * 48, 0))
luu(T, 'canh/kim/dong_tuyet/tho.png'); print(W.size, T.size, [W.crop((c * 112, r * 80, c * 112 + 112, r * 80 + 80)).getbbox() for r, c in ((0, 0), (0, 14), (0, 36), (1, 0), (1, 15))])
