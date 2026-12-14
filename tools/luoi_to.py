"""Ghep luoi vu khi to (anh edit_image) vao vu khi da tach sach (trang thai PixelLab) - 14/12 dao Hoa nam.
   Tren duong nguc: lay diem edit nam ngoai bong than (luoi to); duoi duong nguc: giu vu khi trang thai (can).
   python tools/luoi_to.py <rotations trang thai da sach> <thu muc edit> <Khong_vu_khi/rotations> <ra>"""
import os, sys
import numpy as np
from PIL import Image
from scipy import ndimage

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tach_riu_edit import can, mo


def ghep(st, e, k):
    e, lech = can(e, k)
    than = ndimage.binary_dilation(k[..., 3] > 0, np.ones((3, 3)))
    ys = np.nonzero(k[..., 3] > 0)[0]; nguc = ys.min() + int((ys.max() - ys.min()) * 0.45)
    vk = np.abs(st - k).sum(2) > 0                       # vu khi trang thai (st = Khong + vu khi)
    tren = np.zeros_like(than); tren[:nguc] = True
    luoi = (e[..., 3] > 0) & ~than & tren
    l, n = ndimage.label(luoi, np.ones((3, 3)))
    if n:
        s = ndimage.sum(luoi, l, range(1, n + 1)); luoi = np.isin(l, [i + 1 for i in range(n) if s[i] >= 15])
    # chan luoi de len vai / dau (trong bong than): noi tiep tu luoi ngoai than, diem cung mau luoi va khac han than
    if luoi.any():
        mau = e[luoi][:, :3]
        gan = ndimage.binary_dilation(luoi, np.ones((3, 3)), iterations=6) & than & tren & (e[..., 3] > 0)
        gan &= np.abs(e - k).sum(2) > 40
        if gan.any():
            c = e[gan][:, :3]; giong = np.sqrt(((c[:, None, :] - mau[None, ::3, :]) ** 2).sum(2)).min(1) < 22
            m = np.zeros_like(gan); m[gan] = giong
            l, n = ndimage.label(luoi | m, np.ones((3, 3)))
            luoi = np.isin(l, np.unique(l[luoi])) & (luoi | m)
    o = st.copy()
    bo = vk & ~than & tren                               # luoi nho cu
    o[bo] = k[bo]
    o[luoi] = e[luoi]
    return o, lech


if __name__ == '__main__':
    sd, ed, kd, ra = sys.argv[1:5]; os.makedirs(ra, exist_ok=True)
    for f in os.listdir(ed):
        if not f.endswith('.png'): continue
        o, lech = ghep(mo(f'{sd}/{f}'), mo(f'{ed}/{f}'), mo(f'{kd}/{f}'))
        Image.fromarray(o.astype(np.uint8)).save(f'{ra}/{f}'); print(f, 'dich', lech)
