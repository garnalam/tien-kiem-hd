"""GIF xem bo don (J, JJ, JJJ, K) cua nhan vat tu chien_dau/<ten>_combo.png + combo.gd.
   python tools/gif_don_nv9.py [ten ...]  -> gen_ai/ket_qua/tong_hop/don_<ten>.gif
   Ba cot trai / xuong / len, moi cot chay lien J -> JJ -> JJJ -> K theo gio tung khung. Hieu ung K la cua game, khong co trong GIF."""
import re, sys
from PIL import Image, ImageDraw
CW = 150; THE = ['trai', 'xuong', 'len']
NV = ['kim_giao_nu', 'kim_kiem_nam', 'moc_cung_nu', 'moc_gay_nam', 'thuy_truong_nu', 'thuy_quat_nam', 'hoa_dai_dao_nu', 'hoa_tieu4_nam', 'tho_riu_nu']


def lam(ten, S=2, buoc=0.04):
    C = Image.open(f'chien_dau/{ten}_combo.png').convert('RGBA')
    gd = open(f'chien_dau/{ten}_combo.gd', encoding='utf-8').read()
    gio = [[float(x) for x in g.split(',')] for g in re.findall(r'gio = \[([^\]]*)\]', gd)]
    cot = []
    for hh in range(3):
        hang = [hh * 3, hh * 3 + 1, hh * 3 + 2, 9 + hh]   # j1 j2 j3 cua huong nay, roi K
        ds = []
        for nhan, r in zip(('J', 'JJ', 'JJJ', 'K'), hang):
            for i, g in enumerate(gio[r]):
                f = C.crop((i * CW, r * CW, (i + 1) * CW, (r + 1) * CW))
                ds += [(f, nhan)] * max(1, round(g / buoc))
            ds += [(ds[-1][0], nhan)] * 4
        cot.append(ds)
    n = max(len(c) for c in cot); ra = []
    for i in range(n):
        o = Image.new('RGBA', (3 * CW * S, CW * S + 20), (64, 78, 60, 255)); d = ImageDraw.Draw(o)
        for c, ds in enumerate(cot):
            f, nhan = ds[min(i, len(ds) - 1)]
            o.alpha_composite(f.resize((CW * S, CW * S), Image.NEAREST), (c * CW * S, 20))
            d.text((c * CW * S + 6, 4), f'{THE[c]}  {nhan if i < len(ds) else "-"}', fill='white')
        ra.append(o.convert('RGB'))
    p = f'gen_ai/ket_qua/tong_hop/don_{ten}.gif'
    ra[0].save(p, save_all=True, append_images=ra[1:], duration=int(buoc * 1000), loop=0)
    print(p, len(ra))


for t in sys.argv[1:] or NV:
    lam(t)
