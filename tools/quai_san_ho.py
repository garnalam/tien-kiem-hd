"""Bảng hình quái Bãi San Hô.   py -X utf8 tools/quai_san_ho.py   (ở thư mục project)
   Hình PixelLab: gen_ai/ban_do/thuy/bai_san_ho/quai/<nhong|cua|sua>/<động tác>_<khung>.png; kỳ nhông quay mặt sang phải, cua nhìn thẳng.
   -> chien_dau/nhong_den.png (+_khoi): 29 cột, ô 140x68, chân ở hàng 63: đứng 0-3, đi 4-11, đánh 12-19, trúng đòn 20, ngã 21-28.
   -> chien_dau/cua_da.png (+_khoi): 33 cột, ô 102x72, chân ở hàng 67: đứng 0-3, đi 4-11, đánh 12-19, trúng đòn 20, ngã 21-28, giả tảng đá 29, thò càng ra 30-32.
   -> canh/thuy/bai_san_ho/sua.png: 8 khung 56x72 sứa co bóp."""
import os, sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
sys.path.insert(0, 'tools')
from nhan_vat_kho import luu, khoi
Q = 'gen_ai/ban_do/thuy/bai_san_ho/quai/'
def khung(t, w, h, loc=10):
    a = np.array(Image.open(Q + t + '.png').convert('RGBA')); a[a[..., 3] < 128] = 0; lb, n = nd.label(a[..., 3] > 0, np.ones((3, 3))); d = nd.sum(a[..., 3] > 0, lb, range(n + 1)); a[(lb > 0) & (d[lb] < loc)] = 0
    im = Image.fromarray(a); o = Image.new('RGBA', (w, h)); o.paste(im, ((w - im.width) // 2, h - im.height)); return o
def nho(im, w, h):
    a = np.array(im).astype(float); al = a[..., 3:] / 255; p = Image.fromarray(np.dstack([a[..., :3] * al, a[..., 3]]).clip(0, 255).astype(np.uint8)); b = np.array(p.resize((w, h), Image.LANCZOS)).astype(float); q = np.maximum(b[..., 3:] / 255, .02); b[..., :3] = np.where(b[..., 3:] > 100, b[..., :3] / q, 0); b[..., 3] = np.where(b[..., 3] > 118, 255, 0); return Image.fromarray(b.clip(0, 255).astype(np.uint8))
def ghep(k, ra, ds, w, h, W2=None):
    K = [khung(f'{k}/{t}', w, h) for t in ds]
    if W2: K = [nho(f, *W2) for f in K]; w, h = W2
    W = Image.new('RGBA', (w * len(K), h)); [W.paste(f, (i * w, 0)) for i, f in enumerate(K)]; print(ra, len(K), W.size); return W
D = lambda t, *n: [f'{t}_{i}' for i in n]
CH = [('nhong', 'nhong_den', D('dung', 1, 2, 3, 4) + D('di', *range(1, 9)) + D('danh', 1, 2, 3, 4, 5, 6, 7, 8) + ['nga_2'] + D('nga', *range(1, 9)), 216, 104, (140, 68)),
      ('cua', 'cua_da', D('dung', 1, 2, 3, 4) + D('di', *range(1, 9)) + D('danh', 1, 1, 2, 4, 5, 6, 7, 8) + ['dau_2'] + D('nga', *range(1, 9)) + D('ngu', 8, 4, 3, 1), 160, 112, (102, 72))]
for k, ra, ds, w, h, W2 in CH: im = ghep(k, ra, ds, w, h, W2); luu(im, f'chien_dau/{ra}.png'); khoi(im, f'chien_dau/{ra}_khoi.png')
os.makedirs('canh/thuy/bai_san_ho', exist_ok=True); ghep('sua', 'sua', D('boi', *range(1, 9)), 56, 72).save('canh/thuy/bai_san_ho/sua.png')
