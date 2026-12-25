"""Anh mau map 06 (Van Dao). py -X utf8 ghep_mau_06.py
   mau_06.png = bo hai thac nuoc (bai co khong co suoi) -> vach da chep tu canh ben;  bo ky hieu goc tren trai"""
import numpy as np
from PIL import Image
a = np.array(Image.open('y_tuong/goc/06_van_dao.png').convert('RGB')).astype(float); H, W = a.shape[:2]; g = a.copy(); K = W / 1500
def chep(x0, y0, x1, y1, dx, dy, m=10, lat=False):
    """lay manh (x0..x1, y0..y1) dich di (dx, dy), hoa mep m; toa do theo anh thu 1500"""
    x0, y0, x1, y1, dx, dy = (round(v * K) for v in (x0, y0, x1, y1, dx, dy)); t = g[y0:y1, x0:x1]
    if lat: t = t[:, ::-1]
    h, w = t.shape[:2]; x_, y_ = np.arange(w), np.arange(h); f = lambda v, n: np.clip(np.minimum(v + 1, n - v) / m, 0, 1); c = (f(x_, w)[None] * f(y_, h)[:, None])[..., None]
    X, Y = x0 + dx, y0 + dy; a[Y:Y + h, X:X + w] = a[Y:Y + h, X:X + w] * (1 - c) + t * c
chep(262, 770, 372, 902, 122, 52)                       # thac trai
chep(300, 905, 372, 952, 80, 28); chep(1000, 905, 1090, 960, -620, -8)
chep(1012, 770, 1100, 880, 92, -8, lat=True)            # thac phai
chep(1230, 740, 1330, 830, -130, 78); chep(1240, 760, 1330, 830, -60, 70)
chep(60, 20, 120, 36, -56, 0, 4)
Image.fromarray(a.clip(0, 255).astype(np.uint8)).save('y_tuong/mau_06.png')
