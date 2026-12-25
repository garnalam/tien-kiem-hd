"""Anh mau map 03 (Pho Kenh). py -X utf8 ghep_mau_03.py
   mau_03.png = thanh chan soc do trang -> xa go;  mau_03_thoang.png = them: bo nha quay lung o hai goc duoi (vuon da, lan can)"""
import numpy as np
from PIL import Image
a = np.array(Image.open('y_tuong/goc/03_pho_kenh.png').convert('RGB')).astype(float); H, W = a.shape[:2]
y0, y1, x0, x1 = 462, 482, 762, 866; k = a[y0:y1, x0:x1]; l = k.mean(2, keepdims=True); do = k[..., 0] - k[..., 2]; m = ((do > 50) | (l[..., 0] > 165))[..., None]      # thanh chan: do hoac trang
hang = np.linspace(1.12, .72, y1 - y0)[:, None, None]; van = 1 + .07 * np.sin(np.arange(x1 - x0) * .55)[None, :, None]; a[y0:y1, x0:x1] = np.where(m, np.array((158., 104, 58)) * hang * van, k)
Image.fromarray(a.clip(0, 255).astype(np.uint8)).save('y_tuong/mau_03.png')
b = a.copy(); g = a[672:1024, 372:592].copy()                                        # manh vuon da + lan can ben trai loi nam
def dan(X, t, mem=16):
    h, w = t.shape[:2]; x_ = np.arange(w); c = np.clip(np.minimum((x_ + 1) / mem if X > 0 else 9, (w - x_) / mem if X + w < W else 9), 0, 1)[None, :, None]; b[672:672 + h, X:X + w] = b[672:672 + h, X:X + w] * (1 - c) + t * c
gl = g[:, ::-1]; dan(0, gl[:, 220 - 190:]); dan(172, g[:, :206])
g2 = a[672:1024, 940:1236]; dan(1236 - 14, g2[:, ::-1][:, :230]); dan(1236 + 196, g2[:, :W - 1236 - 196])
Image.fromarray(b.clip(0, 255).astype(np.uint8)).save('y_tuong/mau_03_thoang.png')
