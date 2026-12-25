"""Cuoi ngua hai huong cheo (25/12/2026): cheo xuong ve o south-east roi lat guong (cung ben voi hang "trai"), cheo len ve o north-west.
   python tools/cuoi_cheo.py <ten> ghep | ai | gan | game
   ghep : nguoi ngoi (co / khong vu khi) + ngua -> gen_ai/cuoi_ngua/{ghep,ghep_kvk,ghep_nguoi}/<ten>_<huong>.png (0 luot)
   ai   : dung, phi0, phi x 2 huong tren ban khong vu khi (6 luot, tai khoan phu)
   gan  : gan vu khi co dinh theo nhip nhun ; game : nhan_vat/<ten>_cuoi_ngua_8h.png = 6 hang cu + 4 hang (dung, phi x cheo_xuong, cheo_len)"""
import glob, os, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from PIL import Image, ImageOps
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import di_cheo as dc                      # dat khoa phu cho cuoi_ngua_ai
import cuoi_ngua_ai as a
import cuoi_ngua as c
import cuoi_ngua_lai as cl
import cuoi_ngua_game as g
import vu_khi_lung as v

CN, HUONG = cl.CN, ['south-east', 'north-west']
CHO = {'south-east': (2, -32), 'north-west': (6, -28)}       # cho nguoi ngoi dung yen
PHU = {'south-east': (67, 47, 128, 128), 'north-west': None}  # phan co / nguc ngua che chan ben kia
K = {'south-east': 'diagonally toward the lower right, three-quarter front view', 'north-west': 'diagonally away toward the upper left, three-quarter back view'}
for h in HUONG:
    a.LOI['phi0'][h] = f'the horse breaks into a full gallop in place, heading {K[h]}, legs cycling through the gallop stride; the rider bounces in the saddle, hair and cape flowing back; the horse stays in the same spot and keeps facing the same way'
    a.LOI['phi'][h] = f'one complete gallop stride cycle in place, heading {K[h]}, legs extend and gather once, rider bounces with the stride, hair and cape flowing back, ending in the same pose it starts'
    a.LOI['dung'][h] = a.LOI['dung']['east']


def mo(p): return Image.open(p).convert('RGBA')


def nguoi_ngoi(ten, h):
    """(co, kh) nguoi ngoi quay dung huong h cua ngua, dung co trong game."""
    p = f'{dc.goc(ten)}/cheo/nguon/ngua_'
    if os.path.isdir(p + 'co'):
        f = (lambda x: ImageOps.mirror(mo(x))) if h == 'south-east' else mo; x = 'south-west' if h == 'south-east' else h
        co, kh = f(f'{p}co/{x}.png'), f(f'{p}kh/{x}.png')
    else:
        st = open(f'{CN}moi/{ten}/kvk_id.txt').read().strip()[:8]; goc = f'{CN}moi/{ten}/st_{st}/dl/'
        co, kh = mo(f'{goc}Cuoi_ngua/rotations/{h}.png'), mo(f'{goc}Cuoi_ngua_khong_vu_khi/rotations/{h}.png')
    kh = cl.khop(co, kh); k = 1.0 if ten in cl.VE_LAI else c.CO_NGUOI.get(ten, 1.0) / c.CO_NGUOI.get(c.MAU, 1.0)
    if abs(k - 1) > .01: w = round(co.width * k); co, kh = co.resize((w, w), Image.NEAREST), kh.resize((w, w), Image.NEAREST)
    return co, kh


def moc(ten, h):
    """Moc dat nguoi: tam ngang than va day ban chan cua ban khong vu khi."""
    kh = nguoi_ngoi(ten, h)[1]; return c.giua(kh, .3, .7), kh.getbbox()[3]


LECH = {}          # chinh rieng: (ten, huong) -> (dx, dy)


def ghep(ten):
    dc.g8.HIEN[0] = ten
    for h in HUONG:
        ng = mo(f'{cl.NGUA}/{h}.png'); co, kh = nguoi_ngoi(ten, h); x0, y0 = moc('kim_giao', h); x1, y1 = moc(ten, h); e = LECH.get((ten, h), (0, 0))
        dx, dy = CHO[h][0] + round(x0 - x1) + e[0], CHO[h][1] + y0 - y1 + e[1]
        for nguoi, d in ((co, 'ghep'), (kh, 'ghep_kvk'), (kh, 'ghep_nguoi')):
            o = Image.new('RGBA', (160, 176)); m = Image.new('RGBA', (160, 176))
            if d != 'ghep_nguoi': o.alpha_composite(ng, (16, 48))
            t = Image.new('RGBA', o.size); t.paste(nguoi, (16 + dx, 48 + dy)); o.alpha_composite(t)
            if PHU[h]:
                m.alpha_composite(ng.crop(PHU[h]), (16 + PHU[h][0], 48 + PHU[h][1]))
                if d == 'ghep_nguoi':
                    A = np.array(o); A[np.array(m)[..., 3] > 0] = 0; o = Image.fromarray(A)
                else: o.alpha_composite(m)
            o.save(f'{CN}{d}/{ten}_{h}.png')


def ai(ten):
    a.VU_KHI[0] = ''; a.VAO = CN + 'ghep_kvk/'; a.RA = CN + 'ai_kvk/'
    with ThreadPoolExecutor(2) as ex: list(ex.map(lambda h: a.mot_huong(ten, h), HUONG))


def gan(ten):
    dc.g8.HIEN[0] = ten; cu = cl.HUONG; cl.HUONG = HUONG
    try: cl.gan(ten)
    finally: cl.HUONG = cu


def mong(c, tu=130):
    """Chinh tong mong ngua bi nga xanh theo mau ao choang ve nau sam nhu cac chan khac (chi vung duoi ban dap)."""
    A = np.array(c).astype(float); v = A[tu:]; m = (v[..., 3] > 0) & (v[..., 2] > v[..., 0] + 14)
    sang = v[..., :3] @ np.array([.3, .59, .11]); v[m, :3] = (sang[m][:, None] * np.array([1.12, .92, 1.0])).clip(0, 255); A[tu:] = v
    return Image.fromarray(A.astype(np.uint8)), int(m.sum())


def bang(ten):
    """4 hang: dung_cheo_xuong, dung_cheo_len, phi_cheo_xuong, phi_cheo_len (o 160x176, 8 cot), mat quay ve ben trai."""
    S = Image.new('RGBA', (8 * g.OW, 4 * g.OH))
    for k, kieu in enumerate(['dung', 'phi']):
        for hi, h in enumerate(HUONG):
            tinh = g.sach(mo(f'{g.GH}{ten}_{h}.png')); dy = g.DAT - tinh.getbbox()[3]; x0 = g.tam_than(tinh)
            for i in range(8):
                f = g.sach(mo(f'{g.AI}{ten}/{kieu}_{h}_{i}.png')); dx = max(-6, min(6, round(x0 - g.tam_than(f))))
                c = Image.new('RGBA', (g.OW, g.OH)); c.paste(f, (dx, dy), f)
                c, n = mong(c); print(kieu, h, i, 'mong xanh', n) if n else None
                S.paste(ImageOps.mirror(c) if h == 'south-east' else c, (i * g.OW, (k * 2 + hi) * g.OH))
    return S


def game(ten):
    cu = mo(f'{dc.G}/nhan_vat/{ten}_cuoi_ngua.png'); moi = bang(ten)
    S = Image.new('RGBA', (cu.width, cu.height + moi.height)); S.paste(cu, (0, 0)); S.paste(moi, (0, cu.height))
    k = mo(f'{dc.G}/nhan_vat/{ten}_cuoi_ngua_khoi.png').convert('RGB')
    N = Image.new('RGB', S.size); N.paste(k, (0, 0)); N.paste(dc.khoi_hinh(moi), (0, cu.height))
    p = f'{dc.G}/nhan_vat/{ten}_cuoi_ngua_8h'
    S.save(p + '.png'); N.save(p + '_khoi.png'); g.imp(p + '.png'); g.imp(p + '_khoi.png', True)


if __name__ == '__main__':
    viec = {'ghep': ghep, 'ai': ai, 'gan': gan, 'game': game}[sys.argv[2]]
    def chay(t):
        try: viec(t)
        except Exception as e: print('LOI', t, repr(e)[:300], flush=True)
    with ThreadPoolExecutor(4 if sys.argv[2] == 'ai' else 1) as ex: list(ex.map(chay, sys.argv[1].split(',')))      # nhieu ten cach nhau dau phay
