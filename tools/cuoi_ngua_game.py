"""Dua hoat anh cuoi ngua (PixelLab ve, tools/cuoi_ngua_ai.py) vao game.
   python tools/cuoi_ngua_game.py [ten ...]
   -> nhan_vat/<ten>_cuoi_ngua.png (o 160x176, 8 cot, 6 hang: dung_len, dung_xuong, dung_trai, phi_len, phi_xuong, phi_trai)
      nhan_vat/<ten>_cuoi_ngua_khoi.png (ban do khoi, cung cong thuc tools/dua_vao_game.py)
   Hang "trai" = huong east lat nguoc (ngua quay trai nhu hinh nguoi goc). Moi huong dich doc cho chan ngua (anh tinh)
   cham hang DAT; ngua troi ngang trong vong lap thi keo ve theo tam than ngua."""
import json, os, sys
import numpy as np
from PIL import Image, ImageOps
from scipy import ndimage as nd

G = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AI, GH = G + '/gen_ai/cuoi_ngua/ai/', G + '/gen_ai/cuoi_ngua/ghep/'
OW, OH, DAT = 160, 176, 166          # = nhan_vat.gd NGUA_O, NGUA_DAT
HUONG = [('len', 'north'), ('xuong', 'south'), ('trai', 'east')]


def imp(p, normal=False):
    if not os.path.exists(p + '.import'):
        open(p + '.import', 'w', newline='\n').write('[remap]\n\nimporter="texture"\ntype="CompressedTexture2D"\n\n[params]\n\ncompress/mode=0\nmipmaps/generate=false\nprocess/fix_alpha_border=true\ncompress/normal_map=%d\ndetect_3d/compress_to=0\n' % (1 if normal else 2))


def sach(a):
    """Alpha 0/255 (nhu sprite nhan vat), bo cham xanh la lot vao."""
    A = np.array(a.convert('RGBA')); A[A[..., 3] < 128] = 0; A[..., 3] = np.where(A[..., 3] > 0, 255, 0)
    r, g, b = A[..., 0].astype(int), A[..., 1].astype(int), A[..., 2].astype(int)
    A[(g > 150) & (g > r + 60) & (g > b + 60)] = 0
    nhan, so = nd.label(A[..., 3] > 0, np.ones((3, 3)))      # cham le tach roi (< 12 diem anh) thi bo
    if so > 1:
        co = nd.sum(np.ones(nhan.shape), nhan, range(1, so + 1))
        A[np.isin(nhan, 1 + np.nonzero(co < 12)[0])] = 0
    return Image.fromarray(A)


def tam_than(a):
    """Tam ngang cua than ngua: cac hang giua (bo dau nguoi cuoi phia tren, chan ngua phia duoi)."""
    m = np.array(a)[..., 3] > 0; ys = np.nonzero(m.any(1))[0]
    y0, y1 = ys[0], ys[-1]; band = m[int(y0 + (y1 - y0) * .55):int(y0 + (y1 - y0) * .8)]
    xs = np.nonzero(band)[1]
    return float(xs.mean()) if len(xs) else OW / 2


def lam(ten):
    S = Image.new('RGBA', (8 * OW, 6 * OH))
    for k, kieu in enumerate(['dung', 'phi']):
        for hi, (_, h) in enumerate(HUONG):
            tinh = sach(Image.open(f'{GH}{ten}_{h}.png'))
            dy = DAT - tinh.getbbox()[3]; x0 = tam_than(tinh)
            for i in range(8):
                a = sach(Image.open(f'{AI}{ten}/{kieu}_{h}_{i}.png'))
                dx = round(x0 - tam_than(a)) if h == 'east' else 0
                dx = max(-6, min(6, dx))
                c = Image.new('RGBA', (OW, OH)); c.paste(a, (dx, dy), a)
                if h == 'east':
                    c = ImageOps.mirror(c)
                S.paste(c, (i * OW, (k * 3 + hi) * OH))
    p = f'{G}/nhan_vat/{ten}_cuoi_ngua.png'; S.save(p); imp(p)
    a = np.array(S); m = a[..., 3] > 127
    hh = nd.gaussian_filter(np.sqrt(np.clip(nd.distance_transform_edt(m), 0, 7) / 7) * 7, .9) + nd.gaussian_filter(np.where(m, a[..., :3] / 255. @ np.array([.3, .59, .11]), 0), .7) * 2
    gy, gx = np.gradient(hh); n = np.dstack([-gx * .8, gy * .8, np.ones_like(hh)]); n /= np.linalg.norm(n, axis=2, keepdims=True)
    p = f'{G}/nhan_vat/{ten}_cuoi_ngua_khoi.png'; Image.fromarray(((n * .5 + .5) * 255).astype(np.uint8)).save(p); imp(p, True)
    return S


if __name__ == '__main__':
    ds = sys.argv[1:] or [k for k in json.load(open(G + '/gen_ai/cuoi_ngua/nhan_vat.json', encoding='utf8')) if k[0] != '_']
    for t in ds:
        if all(os.path.exists(f'{AI}{t}/{k}_{h}_7.png') for k in ('dung', 'phi') for _, h in HUONG):
            lam(t); print(t, 'xong')
        else:
            print(t, 'chua du khung')
