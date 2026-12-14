"""Lam sach hinh xoay vu khi moi truoc khi gan: than = Khong_vu_khi, chi lay vu khi.
   Vu khi = diem tach (ghep_nv8.tach) MA (khac hinh cu Idle, tuc PixelLab vua ve moi; hoac nam ngoai bong than Khong_vu_khi).
   Bo duoc mang ao / toc lech mau giua Idle va Khong_vu_khi (truoc day bi dan theo vu khi moi khung).
   python tools/sach_vu_khi_moi.py <ten BO> <rotations moi> <rotations cu> <ra>"""
import os, sys
import numpy as np
from PIL import Image
from scipy import ndimage

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ghep_nv8 as g
import vu_khi_lung as vk
import nhan_vat_pixellab as nv


def sach(new, old, kh, h):
    _, giu, _ = g.tach(new, kh, h)
    than = kh[..., 3] > 0
    moi = (np.abs(new - old).sum(2) > 30) | ((new[..., 3] > 0) != (old[..., 3] > 0))
    ngoai = ~ndimage.binary_erosion(than, np.ones((3, 3)))
    m = giu & (moi | ngoai)
    l, n = ndimage.label(m, np.ones((3, 3)))
    if n:   # manh nho nam gon trong than = ao / toc PixelLab ve lech, khong phai vu khi
        s = ndimage.sum(m, l, range(1, n + 1)); ng = ndimage.sum(m & ngoai, l, range(1, n + 1))
        m = np.isin(l, [i + 1 for i in range(n) if s[i] >= 60 or (s[i] >= 6 and ng[i] >= 0.6 * s[i])])
    if 'giu_can' in g.TUY.get(g.HIEN[0], set()):   # doan can trung mau can cu (vat qua lung): giu neu lien voi vu khi
        l, n = ndimage.label(giu, np.ones((3, 3)))
        m = np.isin(l, np.unique(l[m & (l > 0)]))
    if 'lap_lo' in g.TUY.get(g.HIEN[0], set()):
        m = ndimage.binary_fill_holes(m) & (new[..., 3] > 0)
    o = kh.copy(); o[m] = new[m]
    return o


if __name__ == '__main__':
    ten, rm, rc, ra = sys.argv[1:5]; g.HIEN[0] = ten; kh = f"{nv.BO[ten]['dl']}/Khong_vu_khi/rotations"; os.makedirs(ra, exist_ok=True)
    for f in os.listdir(rm):
        h = f[:-4]
        Image.fromarray(sach(vk.mo(f'{rm}/{f}'), vk.mo(f'{rc}/{f}'), vk.mo(f'{kh}/{f}'), h).astype(np.uint8)).save(f'{ra}/{f}')
