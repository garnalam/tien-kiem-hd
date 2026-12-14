"""Ghep bang dung / di / chay cho 8 nhan vat Kim, Moc moi (sau tools/di_chuyen_nv8.py).
   python tools/ghep_nv8.py [ten ...] [--game]
   - lat hinh sau (north) cua ca 2 trang thai + dong tac cho 3 nguoi ma vu khi sau lung PixelLab ve sai ben (1 lan)
   - gan vu khi co dinh tung khung (tools/vu_khi_lung.py): Vu_khi_moi - Khong_vu_khi
   - bang 16 khung x 9 hang (dung/di/chay x len/xuong/trai), o 112, chan o (56,88) giong tools/nhan_vat_pixellab.py
   ra gen_ai/ve_lai/<ten>/di_chuyen.png + duyet.gif ; --game: ghi nhan_vat/<ten>_di_chuyen.png (+_khoi)"""
import os, sys
import numpy as np
from PIL import Image, ImageOps, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vu_khi_lung as vk

G = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LAT = {'kim_kiem_nam', 'moc_gay', 'moc_cung', 'moc_gay_nam'}
HUONG = ['north', 'south', 'west']        # len, xuong, trai
DI = ['dung8', 'di16', 'chay16']
O, OX, OY, SO = 112, 56, 88, 16


def mo(p): return Image.open(p).convert('RGBA')


def co_st(dl):   # moc_gay_nam giu vu khi cu: trang thai co vu khi la Idle
    return 'Vu_khi_moi' if os.path.isdir(f'{dl}/Vu_khi_moi') else 'Idle'


def lat_sau(dl):
    if os.path.exists(f'{dl}/.da_lat'): return
    for st in (co_st(dl), 'Khong_vu_khi'):
        p = f'{dl}/{st}/rotations/north.png'; ImageOps.mirror(mo(p)).save(p)
    for a in DI:
        d = f'{dl}/Khong_vu_khi/animations/{a}/north'
        for f in os.listdir(d): ImageOps.mirror(mo(f'{d}/{f}')).save(f'{d}/{f}')
    open(f'{dl}/.da_lat', 'w').write('north da lat')


# Chinh rieng tung nhan vat (14/12, user soat anh): HIEN = ten dang dung (doi_vu_khi_game / lam dat)
#  bo_duoi: nhin truoc, bo manh vu khi tach roi nam duoi nguc (mui kiem / dau dan lo canh chan -> trong nhu dut khuc)
#  lap_lo : vu khi dac (dan) bi thung lo cho mau giong ao phia sau -> lap kin
TUY = {'kim_kiem_nam': {'bo_duoi'}, 'tho_dan_nu': {'bo_duoi'}, 'tho_dan_nam': {'lap_lo'}, 'hoa_dai_dao': {'giu_can'}}
HIEN = [None]


def tach(co, khong, huong, nho=8):
    """Nhu vu_khi_lung.tach_vu_khi nhung bo nhieu o vien than (mau vien 2 trang thai lech nhau chut it -> cham lam tam quanh chan):
    sat vien than chi lay diem khac han (>80), xa vien lay diem khac >30."""
    from scipy import ndimage
    d = np.abs(co - khong).sum(2); than = khong[..., 3] > 0
    vien = ndimage.binary_dilation(than, np.ones((3, 3))) & ~ndimage.binary_erosion(than, np.ones((3, 3)))
    m = (d > 80) | ((d > 30) & ~vien)
    l, n = ndimage.label(m, np.ones((3, 3)))
    if n:
        s = ndimage.sum(m, l, range(1, n + 1)); m = np.isin(l, [i + 1 for i, v in enumerate(s) if v >= nho])
    giu = m | (ndimage.binary_dilation(m, np.ones((3, 3))) & (d > 8))
    tuy = TUY.get(HIEN[0], set())
    if 'lap_lo' in tuy:
        giu = ndimage.binary_fill_holes(giu)
    giu &= co[..., 3] > 0
    if 'bo_duoi' in tuy and huong.startswith('south'):
        ys = np.nonzero(than)[0]; nguc = ys.min() + int((ys.max() - ys.min()) * 0.45)
        l, n = ndimage.label(giu, np.ones((3, 3)))
        for i in range(1, n + 1):
            c = l == i
            if np.nonzero(c)[0].min() >= nguc: giu &= ~c
    hong = None
    if huong == 'south':
        ys = np.nonzero(than)[0]; hong = ys.min() + int((ys.max() - ys.min()) * 0.62)
        # mau nho roi ra duoi hong (dau can giao canh chan): chay thi chan doi cho, mau nay lo lung -> bo
        l, n = ndimage.label(giu, np.ones((3, 3)))
        for i in range(1, n + 1):
            c = l == i
            if c.sum() < 40 and np.nonzero(c)[0].min() >= hong: giu &= ~c
    vk = np.zeros_like(co); vk[giu] = co[giu]
    truoc = giu.copy()
    if hong is not None:
        truoc[hong:] = False
    return vk, giu, truoc


vk.tach_vu_khi = tach


def sach(d, nho=15):
    """Bo bui / dom AI ve roi rac duoi chan khi chay (khoi nho khong dinh than)."""
    from scipy import ndimage
    for f in os.listdir(d):
        x = np.array(mo(f'{d}/{f}')); l, n = ndimage.label(x[..., 3] > 0, np.ones((3, 3)))
        if n > 1:
            s = ndimage.sum(x[..., 3] > 0, l, range(1, n + 1)); bo = np.isin(l, [i + 1 for i, v in enumerate(s) if v < nho])
            if bo.any(): x[bo] = 0; Image.fromarray(x).save(f'{d}/{f}')
        # bui dinh chan qua chuoi diem cheo: vung 16 hang duoi cung, bo net manh 1 diem anh (mo hinh thai hoc)
        x = np.array(mo(f'{d}/{f}')); m = x[..., 3] > 0; ys = np.nonzero(m)[0]
        if not len(ys): continue
        y0 = ys.max() - 15; cong = ndimage.generate_binary_structure(2, 1)
        giu = ndimage.binary_dilation(ndimage.binary_erosion(m, cong), np.ones((3, 3))) & m
        l, n = ndimage.label(giu, np.ones((3, 3)))
        if n: s = ndimage.sum(giu, l, range(1, n + 1)); giu = l == 1 + int(np.argmax(s))
        giu = ndimage.binary_dilation(giu, np.ones((3, 3))) & m
        bo = m & ~giu; bo[:y0] = False
        if bo.any(): x[bo] = 0; Image.fromarray(x).save(f'{d}/{f}')


def lam(ten, game=False):
    HIEN[0] = ten
    dl = f'{G}/gen_ai/ve_lai/{ten}/dl'
    if ten in LAT: lat_sau(dl)
    co, kh = f'{dl}/{co_st(dl)}/rotations', f'{dl}/Khong_vu_khi'
    K = {}
    for a in DI:
        for h in HUONG:
            sach(f'{kh}/animations/{a}/{h}')
            ra = f'{dl}/Ghep/animations/{a}/{h}'
            vk.lam_thu_muc(co, f'{kh}/rotations', f'{kh}/animations/{a}/{h}', h, ra)
            K[a, h] = [mo(f'{ra}/{f}') for f in sorted(os.listdir(ra))]
    D = Image.new('RGBA', (O * SO, O * 9))
    for h in HUONG:
        m = np.array(mo(f'{co}/{h}.png'))[..., 3] > 127; ys, xs = np.nonzero(m); y = ys.max()
        cx = int(round(xs[ys >= y - 2].mean()))
        for k, a in enumerate(DI):
            fs = K[a, h]; cy = max(int(np.nonzero(np.array(f)[..., 3] > 127)[0].max()) for f in fs)
            for i in range(SO):
                t = Image.new('RGBA', (O, O)); t.paste(fs[i * len(fs) // SO], (OX - cx, OY - cy))
                D.alpha_composite(t, (i * O, (k * 3 + HUONG.index(h)) * O))
    ra = f'{G}/gen_ai/ve_lai/{ten}'
    D.save(f'{ra}/di_chuyen.png')
    # GIF xem: 3 cot (truoc / ngang / sau) x 3 hang (dung / di / chay), phong 2
    Z, NEN, anh = 2, (64, 78, 60), []
    for i in range(SO * 2):
        g = Image.new('RGB', (3 * O * Z, 3 * O * Z), NEN)
        for r in range(3):
            for c, h in enumerate(['south', 'west', 'north']):
                f = D.crop((i % SO * O, (r * 3 + HUONG.index(h)) * O, (i % SO + 1) * O, (r * 3 + HUONG.index(h) + 1) * O))
                g.paste(f.resize((O * Z, O * Z), Image.NEAREST), (c * O * Z, r * O * Z), f.resize((O * Z, O * Z), Image.NEAREST))
        anh.append(g)
    anh[0].save(f'{ra}/duyet.gif', save_all=True, append_images=anh[1:], duration=70, loop=0)
    if game:
        from nhan_vat_kho import luu, khoi
        luu(D, f'{G}/nhan_vat/{ten}_di_chuyen.png'); khoi(D, f'{G}/nhan_vat/{ten}_di_chuyen_khoi.png')
    print(ten, 'xong', D.size, flush=True)


if __name__ == '__main__':
    ds = [x for x in sys.argv[1:] if not x.startswith('--')]
    for t in ds: lam(t, '--game' in sys.argv)
