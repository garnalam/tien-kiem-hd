"""Bảng hình yêu mộc Rừng Tro.   py -X utf8 tools/quai_rung_tro.py   (ở thư mục project)
   Hình PixelLab: gen_ai/ban_do/moc/rung_tro/quai/ (yeu/<động tác>_<khung>.png, cay_gia_0.png = dáng giả cây khô), quay mặt sang phải.
   -> chien_dau/yeu_moc.png (+_khoi): ô 184x136, chân ở hàng 131; yeu_moc_nho.png (+_khoi): ô 115x85, chân ở hàng 82.
   33 cột: đứng 0-3, đi 4-11, đánh 12-19, trúng đòn 20, ngã 21-28, giả cây 29, tỉnh dậy 30-32."""
import os, sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
sys.path.insert(0, 'tools')
from nhan_vat_kho import luu, khoi
Q = 'gen_ai/ban_do/moc/rung_tro/quai/'
def khung(t, loc=10):
    a = np.array(Image.open(Q + t + '.png').convert('RGBA')); a[a[..., 3] < 128] = 0; lb, n = nd.label(a[..., 3] > 0, np.ones((3, 3))); d = nd.sum(a[..., 3] > 0, lb, range(n + 1)); a[(lb > 0) & (d[lb] < loc)] = 0
    im = Image.fromarray(a); o = Image.new('RGBA', (184, 136)); o.paste(im, ((184 - im.width) // 2, 136 - im.height)); return o
DS = [f'yeu/dung_{i}' for i in range(1, 5)] + [f'yeu/di_{i}' for i in range(1, 9)] + [f'yeu/danh2_{i}' for i in range(1, 9)] + ['yeu/dau_3'] + [f'yeu/nga_{i}' for i in range(1, 9)] + ['cay_gia_0', 'yeu/ngu2_3', 'yeu/ngu2_2', 'yeu/ngu2_1']
K = [khung(t, 30 if 'dau' in t else 10) for t in DS]; W = Image.new('RGBA', (184 * len(K), 136)); [W.paste(k, (i * 184, 0)) for i, k in enumerate(K)]
def nho(im):
    a = np.array(im).astype(float); al = a[..., 3:] / 255; p = Image.fromarray(np.dstack([a[..., :3] * al, a[..., 3]]).clip(0, 255).astype(np.uint8)); b = np.array(p.resize((115, 85), Image.BOX if False else Image.LANCZOS)).astype(float); q = np.maximum(b[..., 3:] / 255, .02); b[..., :3] = np.where(b[..., 3:] > 100, b[..., :3] / q, 0); b[..., 3] = np.where(b[..., 3] > 118, 255, 0); return Image.fromarray(b.clip(0, 255).astype(np.uint8))
N = Image.new('RGBA', (115 * len(K), 85)); [N.paste(nho(k), (i * 115, 0)) for i, k in enumerate(K)]
for t, im in (('yeu_moc', W), ('yeu_moc_nho', N)): luu(im, f'chien_dau/{t}.png'); khoi(im, f'chien_dau/{t}_khoi.png')
print(len(K), W.size, N.size, W.crop((0, 0, 184, 136)).getbbox(), N.crop((0, 0, 115, 85)).getbbox())
