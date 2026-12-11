# Hinh rong nuoc than thang cho chieu K Thuy Long Ngam: chien_dau/thuy_rong.png.
# Nguon: gen_ai/ket_qua/k_moi/dau_rong/nho_0.png (PixelLab create_image_pro 264x80, ve lai con rong than_0.png
# dung co pixel nhan vat, than duoi thang). Trong game chien_dau/thuy_long_bay.gd dan hinh nay len mot dai luoi
# va uon theo song, nen than phai that thang: moi cot doc duoc day len/xuong cho duong giua than nam tren mot
# hang; phan dau (tu mom toi cot DAU) giu nguyen. In ra hang duong giua than va cot het dau de dien vao game.
import os
from PIL import Image

GOC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
im = Image.open(f'{GOC}/gen_ai/ket_qua/k_moi/dau_rong/nho_0.png').convert('RGBA')
im = im.crop(im.getbbox())
W, H = im.size
A = im.getchannel('A').load()
DAU = 74         # cot het dau rong (bom, ham) - giu nguyen khong nan


def giua(x):
    """Giua doan dac dai nhat cua cot x (than rong), bo qua giot nuoc le."""
    tot, cur, bd = (0, 0), 0, 0
    for y in range(H + 1):
        if y < H and A[x, y] > 128:
            if cur == 0:
                bd = y
            cur += 1
        else:
            if cur > tot[1]:
                tot = (bd, cur)
            cur = 0
    return tot[0] + tot[1] / 2 if tot[1] else None


g = [giua(x) for x in range(W)]
for x in range(W):
    if g[x] is None:
        g[x] = g[x - 1] if x else H / 2
R = 10
m = [sum(g[max(0, x - R):x + R + 1]) / len(g[max(0, x - R):x + R + 1]) for x in range(W)]
dich = m[DAU]
ra = Image.new('RGBA', (W + 4, H + 30))
for x in range(W):
    d = 0 if x <= DAU else round(dich - m[x])
    if DAU < x < DAU + 16:
        d = round(d * (x - DAU) / 16)
    cot = im.crop((x, 0, x + 1, H))
    ra.paste(cot, (x + 2, 15 + d), cot)
bb = ra.getbbox()
ra = ra.crop((0, bb[1] - 1, W + 4, bb[3] + 1))
ra.save(f'{GOC}/chien_dau/thuy_rong.png')
ra.resize((ra.width * 4, ra.height * 4), Image.NEAREST).save(f'{GOC}/gen_ai/ket_qua/k_moi/dau_rong/rong_thang_xem.png')
print('thuy_rong.png', ra.size, 'duong giua than o hang', round(dich + 15 - (bb[1] - 1)), 'het dau o cot', DAU + 2)
