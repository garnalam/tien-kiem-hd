"""Gan vu khi moi (trang thai PixelLab ve them) vao dung / di / chay / trung don cua nhan vat da co trong game, roi dung lai bang hinh.
   python tools/doi_vu_khi_game.py <ten BO> <thu muc rotations vu khi moi> [--lat]
   --lat: vu khi moi nhin sau (north) nam cung ben voi nhin truoc -> lat ca hang nhin sau (than + vu khi) cho vu khi doi ben.
   Than lay tu Khong_vu_khi (dong tac da ve san) nen khong ton luot PixelLab. Ban sach vien: tools/ghep_nv8.tach."""
import os, shutil, subprocess, sys, tempfile
from PIL import Image, ImageOps

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ghep_nv8  # noqa: F401  (thay vu_khi_lung.tach_vu_khi bang ban sach vien)
import vu_khi_lung as vk
import nhan_vat_pixellab as nv


def lat_thu_muc(src, dst):
    os.makedirs(dst, exist_ok=True)
    for f in os.listdir(src):
        ImageOps.mirror(Image.open(f'{src}/{f}')).save(f'{dst}/{f}')


def doi(ten, rot_moi, lat=False):
    ghep_nv8.HIEN[0] = ten
    dl = nv.BO[ten]['dl']; kh = f'{dl}/Khong_vu_khi'
    moi = f'{dl}/Vu_khi_moi/rotations'
    if os.path.abspath(rot_moi) != os.path.abspath(moi):
        if os.path.isdir(moi): shutil.rmtree(moi)
        shutil.copytree(rot_moi, moi)
    tam = tempfile.mkdtemp()
    for a in os.listdir(f'{dl}/Ghep/animations'):
        for h in os.listdir(f'{dl}/Ghep/animations/{a}'):
            src = f'{kh}/animations/{a}/{h}'
            if not os.path.isdir(src): continue
            co, khr = moi, f'{kh}/rotations'
            if lat and h == 'north':
                co, khr = f'{tam}/co', f'{tam}/kh'
                for s, d in ((moi, co), (f'{kh}/rotations', khr)):
                    os.makedirs(d, exist_ok=True); ImageOps.mirror(Image.open(f'{s}/north.png')).save(f'{d}/north.png')
                lat_thu_muc(src, f'{tam}/{a}'); src = f'{tam}/{a}'
            ra = f'{dl}/Ghep/animations/{a}/{h}'
            shutil.rmtree(ra); vk.lam_thu_muc(co, khr, src, h, ra); print(' ', a, h)
    shutil.rmtree(tam)
    nv.lam(ten)


if __name__ == '__main__':
    doi(sys.argv[1], sys.argv[2], '--lat' in sys.argv)
