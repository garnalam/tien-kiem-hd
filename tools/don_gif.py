"""Ảnh động duyệt 4 đòn: gen_ai/tong_hop/<nv>_J_JJ_JJJ_K.gif (mỗi hàng 1 đòn, cột ngang/xuống/lên).
   python tools/don_gif.py <nv> "tên J" "tên JJ" "tên JJJ" "tên K" """
import os, sys
from PIL import Image, ImageDraw, ImageFont


def lam(nv, ten):
    G = f'gen_ai/don_moi/{nv}/'; F = ImageFont.truetype('ui/phong_chu/ark_pixel_12.ttf', 12)
    DON = list(zip(('j1', 'j2', 'j3', 'k'), [f'{a}: {t}' for a, t in zip(('J', 'JJ', 'JJJ', 'K'), ten)]))
    ds = {d: {h: [Image.open(f'{G}{d}/sach/{h}/{f}').convert('RGBA') for f in sorted(os.listdir(f'{G}{d}/sach/{h}'))]
              for h in ('east', 'south', 'north')} for d, _ in DON}
    n = max(len(x) for v in ds.values() for x in v.values()); C = 240; L = 150; anh = []
    for i in range(n):
        W = Image.new('RGB', (L + 3 * C, 20 + 4 * C), (40, 36, 48)); dr = ImageDraw.Draw(W)
        for k, t in enumerate(('ngang', 'xuống', 'lên')): dr.text((L + k * C + 100, 4), t, font=F, fill=(255, 225, 150))
        for r, (d, t) in enumerate(DON):
            if r % 2: dr.rectangle([0, 20 + r * C, W.width, 20 + r * C + C - 1], fill=(48, 43, 58))
            dr.text((6, 20 + r * C + 110), t, font=F, fill=(255, 255, 255))
            for k, h in enumerate(('east', 'south', 'north')):
                fr = ds[d][h]; a = fr[i % len(fr)]; a = a.resize((a.width * 2, a.height * 2), Image.NEAREST)
                W.paste(a, (L + k * C + (C - a.width) // 2, 20 + r * C + (C - a.height) // 2), a)
        anh.append(W.quantize(colors=255, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE))
    p = f'gen_ai/tong_hop/{nv}_J_JJ_JJJ_K.gif'
    anh[0].save(p, save_all=True, append_images=anh[1:], duration=80, loop=0, disposal=1); print(p)


def lam_tam(nv, ten):
    """Như lam() nhưng lấy từ tấm đã ghép trong game (chien_dau/<nv>_combo.png) và chồng lớp chớp sáng _vet nếu có."""
    import re
    F = ImageFont.truetype('ui/phong_chu/ark_pixel_12.ttf', 12); CW, VC = 150, 240
    C = Image.open(f'chien_dau/{nv}_combo.png').convert('RGBA')
    pv = f'chien_dau/{nv}_combo_vet.png'; V = Image.open(pv).convert('RGBA') if os.path.exists(pv) else None
    s = open(f'chien_dau/{nv}_combo.gd', encoding='utf8').read()
    dong = re.findall(r'gio = \[([^\]]*)\], vet = \[([^\]]*)\]', s)
    N = [len(g.split(',')) for g, _ in dong]; VET = [[x.strip() == 'true' for x in v.split(',')] for _, v in dong]
    HANG = [[0, 3, 6], [1, 4, 7], [2, 5, 8], [9, 10, 11]]       # (J, JJ, JJJ, K) x (ngang, xuống, lên)
    TEN = [f'{a}: {t}' for a, t in zip(('J', 'JJ', 'JJJ', 'K'), ten)]
    n = max(N[h] for r in HANG for h in r); L = 150; O = 260; anh = []
    for i in range(n + 4):
        W = Image.new('RGB', (L + 3 * O, 20 + 4 * O), (40, 36, 48)); dr = ImageDraw.Draw(W)
        for k, t in enumerate(('ngang', 'xuống', 'lên')): dr.text((L + k * O + 110, 4), t, font=F, fill=(255, 225, 150))
        for r, hs in enumerate(HANG):
            if r % 2: dr.rectangle([0, 20 + r * O, W.width, 20 + r * O + O - 1], fill=(48, 43, 58))
            dr.text((6, 20 + r * O + 120), TEN[r], font=F, fill=(255, 255, 255))
            for k, h in enumerate(hs):
                t = min(i, N[h] - 1)          # chạy hết đòn rồi đứng ở khung cuối một nhịp
                o = Image.new('RGBA', (VC, VC)); o.alpha_composite(C.crop((t * CW, h * CW, t * CW + CW, h * CW + CW)), ((VC - CW) // 2,) * 2)
                if V is not None and VET[h][t]: o.alpha_composite(V.crop((t * VC, h * VC, t * VC + VC, h * VC + VC)))
                o = o.crop((10, 20, 230, 240)).resize((260, 260), Image.NEAREST)
                W.paste(o, (L + k * O, 20 + r * O), o)
        anh.append(W.quantize(colors=255, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE))
    p = f'gen_ai/tong_hop/{nv}_J_JJ_JJJ_K.gif'
    anh[0].save(p, save_all=True, append_images=anh[1:], duration=80, loop=0, disposal=1); print(p)


if __name__ == '__main__':
    (lam_tam if '--tam' in sys.argv else lam)(sys.argv[1], [a for a in sys.argv[2:] if a != '--tam'][:4])
