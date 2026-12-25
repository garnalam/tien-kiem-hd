"""Chon hinh goc hai huong cheo cho tung nhan vat (25/12/2026), khong ton luot.
   python tools/cheo_nguon.py [ten ...]  -> gen_ai/ve_lai/<ten>/cheo/nguon/{co,kh,ngua_co,ngua_kh}/{south-west,north-west}.png  (mat quay ve ben trai)
   Nguyen tac: vu khi nhin thay o phia sau huong di (ben phai), di bo va cuoi ngua cung ben. Huong co dau '~' = lay hinh phia doi dien roi lat guong."""
import os, sys
import numpy as np
from PIL import Image, ImageOps
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('PIXELLAB_SECRET', 'x')
import nhan_vat_pixellab as n
import ghep_nv8 as g8
G = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
#            di cheo xuong, di cheo len, ngua cheo xuong, ngua cheo len
CHON = {'kim_kiem': ('~SE', 'NW', '~SE', 'NW'), 'kim_kiem_nam': ('SW', 'NW', 'SW', '~NE'), 'kim_giao_nu': ('SW', 'NW', '~SE', 'NW'),
        'moc_cung': ('~SE', 'NW', '~SE', '~NE'), 'moc_cung_nu': ('~SE', '~NE', 'SW', '~NE'), 'moc_gay': ('SW', 'NW', 'SW', '~NE'),
        'moc_gay_nam': ('SW', 'NW', 'SW', '~NE'), 'thuy_truong': ('SW', 'NW', '~SE', 'NW'), 'thuy_truong_nu': ('~SE', 'NW', '~SE', 'NW'),
        'thuy_quat': ('SW', 'NW', '~SE', 'NW'), 'thuy_quat_nam': ('SW', 'NW', '~SE', 'NW'), 'hoa_dai_dao': ('SW', 'NW', 'SW', 'NW'),
        'hoa_dai_dao_nu': ('SW', 'NW', 'SW', 'NW'), 'hoa_tieu4': ('SW', 'NW', '~SE', 'NW'), 'hoa_tieu4_nam': ('SW', 'NW', '~SE', 'NW'),
        'tho_riu': ('SW', 'NW', 'SW', 'NW'), 'tho_riu_nu': ('SW', 'NW', 'SW', 'NW'), 'tho_dan_nu': ('~SE', 'NW', '~SE', 'NW'),
        'tho_dan_nam': ('SW', 'NW', 'SW', '~NE')}
TEN = {'SW': 'south-west', 'NW': 'north-west', 'SE': 'south-east', 'NE': 'north-east'}
LAY_NGUA = {'hoa_dai_dao': (0, 1), 'hoa_dai_dao_nu': (0,), 'tho_riu_nu': (1,)}      # lay lop vu khi tu hinh cuoi ngua (hinh di bo con dao cu / dao nam sai ben)
XANH = [((65, 148, 127), (65, 97, 197)), ((52, 121, 124), (56, 82, 170)), ((52, 99, 127), (50, 68, 139)), ((55, 71, 116), (44, 58, 120))]


def dl(t):
    d = f'{G}/gen_ai/ve_lai/{t}/dl'
    return d if os.path.isdir(d) else f"{G}/{n.BO[t]['dl']}"


def lay(d, c):
    im = Image.open(f"{d}/{TEN[c.strip('~')]}.png").convert('RGBA')
    return ImageOps.mirror(im) if c[0] == '~' else im


def ao_xanh(im):
    """Nam truong Thuy: lung ao huong cheo bi ve xanh la, doi ve dung xanh lam cua hinh nhin sau."""
    A = np.array(im)
    for a, b in XANH:
        A[(np.abs(A[..., :3].astype(int) - a).sum(2) < 12) & (A[..., 3] > 0), :3] = b
    return Image.fromarray(A)


def khop(goc, kh):
    """Dich (dx, dy) dua phan dau cua hinh ngoi trung dau hinh dung."""
    A, B = np.array(goc).astype(int), np.array(kh).astype(int); ys, xs = np.nonzero(B[..., 3]); k = ys < ys.min() + 34; ys, xs = ys[k], xs[k]; tot = None
    for dy in range(-12, 13):
        for dx in range(-12, 13):
            y, x = np.clip(ys + dy, 0, A.shape[0] - 1), np.clip(xs + dx, 0, A.shape[1] - 1)
            s = (np.abs(A[y, x, :3] - B[ys, xs, :3]).sum(1) * (A[y, x, 3] > 0) + 400 * (A[y, x, 3] == 0)).mean()
            if tot is None or s < tot[0]: tot = (s, dx, dy)
    return tot


def lam(t):
    d = dl(t); g8.HIEN[0] = t; ra = f'{G}/gen_ai/ve_lai/{t}/cheo/nguon'
    co = f'{d}/Thiet_phien/rotations' if t == 'thuy_quat_nam' else f'{G}/gen_ai/ve_lai/tho_riu_nu/vk_rot' if t == 'tho_riu_nu' else \
        f'{d}/Vu_khi_moi/rotations' if os.path.isdir(f'{d}/Vu_khi_moi/rotations') and len(os.listdir(f'{d}/Vu_khi_moi/rotations')) == 8 else f'{d}/Idle/rotations'
    kh = f"{d}/{'Mat_moi_C' if t == 'tho_riu_nu' else 'Khong_vu_khi'}/rotations"
    st = open(f'{G}/gen_ai/cuoi_ngua/moi/{t}/kvk_id.txt').read().strip()[:8]; q = f'{G}/gen_ai/cuoi_ngua/moi/{t}/st_{st}/dl/'
    c = CHON[t]; H = {}
    for i, h in enumerate(('south-west', 'north-west')):
        H['co', h], H['kh', h] = lay(co, c[i]), lay(kh, c[i])
        H['ngua_co', h], H['ngua_kh', h] = lay(q + 'Cuoi_ngua/rotations', c[2 + i]), lay(q + 'Cuoi_ngua_khong_vu_khi/rotations', c[2 + i])
        if t == 'thuy_truong' and h == 'north-west': H['co', h], H['kh', h] = ao_xanh(H['co', h]), ao_xanh(H['kh', h])
        if i in LAY_NGUA.get(t, ()):
            vk_, giu, _ = g8.tach(np.array(H['ngua_co', h]).astype(int), np.array(H['ngua_kh', h]).astype(int), h)
            if t == 'tho_riu_nu':      # chi giu luoi riu va dai doc theo can, bo tay ao dang ngoi dinh theo
                yy, xx = np.mgrid[:vk_.shape[0], :vk_.shape[1]]; can = np.abs((xx - 55) + .952 * (yy - 73)) / 1.38 < 5.5
                vk_ = vk_.copy(); vk_[~(((xx >= 72) & (yy <= 60)) | (can & (xx >= 68) & (yy <= 57)) | (can & (yy >= 64)))] = 0
            s, dx, dy = khop(H['kh', h], H['ngua_kh', h]); print(t, h, 'lop vu khi dich', dx, dy, 'sai', round(s, 1))
            # phan dao nam ngoai than nguoi ngoi ve sau than nguoi dung, phan de len than ve truoc
            de = np.array(H['ngua_kh', h])[..., 3] > 0; L = vk_.astype(np.uint8); T, U = L.copy(), L.copy(); T[~de] = 0; U[de] = 0
            o = Image.new('RGBA', H['kh', h].size); o.paste(Image.fromarray(U), (dx, dy)); o.alpha_composite(H['kh', h])
            p = Image.new('RGBA', o.size); p.paste(Image.fromarray(T), (dx, dy)); o.alpha_composite(p); H['co', h] = o
    for (k, h), im in H.items():
        os.makedirs(f'{ra}/{k}', exist_ok=True); im.save(f'{ra}/{k}/{h}.png')


if __name__ == '__main__':
    for t in sys.argv[1:] or CHON: lam(t)
