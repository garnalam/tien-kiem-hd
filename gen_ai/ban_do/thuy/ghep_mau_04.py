"""Anh mau map 04 (Cho Noi). py -X utf8 ghep_mau_04.py
   mau_04.png = chum ot -> que kho mau nau;  hai goc duoi: mai nha, cay -> mat nuoc co sen"""
import numpy as np
from PIL import Image
a = np.array(Image.open('y_tuong/goc/04_cho_noi.png').convert('RGB')).astype(float); H, W = a.shape[:2]
for x0, y0, x1, y1 in ((256, 718, 312, 800), (458, 700, 482, 770)):      # chum ot
    k = a[y0:y1, x0:x1]; m = (k[..., 0] > 110) & (k[..., 0] - k[..., 1] > 60) & (k[..., 0] - k[..., 2] > 50); l = k.max(2); k[m] = np.stack([l * .66, l * .44, l * .26], -1)[m]
goc = a.copy()
def dan(X, Y, t, mep):
    """mep = (trai, phai, tren) so diem hoa mep"""
    h, w = t.shape[:2]; x_, y_ = np.arange(w), np.arange(h); c = np.ones((h, w))
    if mep[0]: c *= np.clip((x_ + 1) / mep[0], 0, 1)[None]
    if mep[1]: c *= np.clip((w - x_) / mep[1], 0, 1)[None]
    if mep[2]: c *= np.clip((y_ + 1) / mep[2], 0, 1)[:, None]
    a[Y:Y + h, X:X + w] = a[Y:Y + h, X:X + w] * (1 - c[..., None]) + t * c[..., None]
nuoc = goc[884:1024, 1060:1230]                                          # manh nuoc trong, khong vat
dan(0, 800, nuoc[:80, :140], (0, 14, 12)); dan(0, 872, nuoc[:, ::-1], (0, 20, 12)); dan(150, 900, nuoc[:124, :], (20, 30, 12)); dan(1232, 960, nuoc[:64], (14, 20, 12)); dan(W - 170, 868, nuoc, (20, 0, 14)); dan(W - 170, 884, nuoc, (20, 0, 14)); dan(1290, 884, nuoc[:, ::-1], (20, 20, 14))
dan(0, 990, nuoc[40:74], (0, 20, 8))
sen = goc[900:1004, 268:448]; dan(6, 896, sen[:, ::-1], (12, 12, 12)); dan(250, 896, sen[:, ::-1] * 0 + goc[896:1000, 250:430], (14, 14, 10)); dan(W - 190, 900, sen, (12, 12, 12))
Image.fromarray(a.clip(0, 255).astype(np.uint8)).save('y_tuong/mau_04.png')
