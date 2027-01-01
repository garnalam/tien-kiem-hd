"""Xem phôi tay không của 20 nhân vật. python tools/xem_phoi.py  -> gen_ai/trang_bi/minh_hoa/phoi_20_nguoi.gif + phoi_20_nguoi_5_huong.png"""
import sys; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from gom_phoi import TEN
from doi_mu import NHAN
D = 'gen_ai/trang_bi/'; HG = {'south': (1, 4, 7), 'south-west': (9, 11, 13), 'west': (2, 5, 8), 'north-west': (10, 12, 14), 'north': (0, 3, 6)}; NEN = (64, 78, 60); f = lambda n: ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf', n)
A = {t: Image.open(f'{D}phoi/{t}_di.png').convert('RGBA') for t in TEN}
import re; CO = {k: float(v) for k, v in re.findall(r'"(\w+)":\s*([\d.]+)', re.search(r'const CO_NGUOI.*?\{(.*?)\}', open('nhan_vat/nhan_vat.gd', encoding='utf8').read(), re.S).group(1))}
def o1(t, r, c, w, h): a = A[t]; O = a.width // 16; x, y = c * O + O // 2 - w // 2, r * O + O // 2 + 32 + 6 - h; return a.crop((x, y, x + w, y + h)) if y >= r * O else (lambda W: (W.paste(a.crop((x, r * O, x + w, y + h)), (0, r * O - y)), W)[1])(Image.new('RGBA', (w, h)))



def o(t, r, c, w, h, K=2):      # đúng cỡ hiển thị trong game (CO_NGUOI), chân đứng cùng một hàng
    z = CO.get(t, 1.); W, H = (round(w / z), round(h / z)) if z < 1 else (w, h); a = o1(t, r, c, W, H)
    if z == 1: return a.resize((w * K, h * K), 0)
    a = a.resize((W * 8, H * 8), 0).resize((round(W * K * z), round(H * K * z)), Image.BOX); al = a.getchannel('A').point(lambda v: 255 if v > 127 else 0); a.putalpha(al); R = Image.new('RGBA', (w * K, h * K)); R.paste(a, ((w * K - a.width) // 2, h * K - a.height + round(6 * K * (z - 1)))); return R


def gif():
    w, h = 104, 104; KB = [('Đứng', 'south', 0)] + [('Đi', x, 1) for x in HG] + [('Chạy', x, 2) for x in ('south', 'west', 'north')]; R = []
    for ten, hg, b in KB:
        for c in range(16):
            W = Image.new('RGB', (5 * w * 2, 4 * (h * 2 + 8) + 34), NEN); d = ImageDraw.Draw(W); d.text((10, 4), f'Phôi tay không: {ten.lower()}', font=f(20), fill=(255, 214, 120))
            for i, t in enumerate(TEN): im = o(t, HG[hg][b], c, w, h); x, y = i % 5 * w * 2, 34 + i // 5 * (h * 2 + 8); W.paste(im, (x, y + 8), im); d.text((x + 8, y + 2), NHAN[t], font=f(17), fill='white')
            R.append(W.quantize(160, dither=0))
    R[0].save(D + 'minh_hoa/phoi_20_nguoi.gif', save_all=True, append_images=R[1:], duration=70, loop=0); print(len(R))


def tam():
    w, h, K = 80, 100, 2; W = Image.new('RGB', (10 * w * K, 2 * (5 * h * K + 40)), NEN); d = ImageDraw.Draw(W)
    for i, t in enumerate(TEN):
        x, y = i % 10 * w * K, i // 10 * (5 * h * K + 40); d.text((x + 10, y + 8), NHAN[t], font=f(18), fill='white')
        for j, hg in enumerate(HG): im = o(t, HG[hg][0], 0, w, h, K); W.paste(im, (x, y + 34 + j * h * K), im)
    W.save(D + 'minh_hoa/phoi_20_nguoi_5_huong.png'); print(W.size)



CU = {'thuy_truong': 1.15, 'thuy_quat': 1.17, 'hoa_tieu4': 1.05, 'tho_dan_nam': .95, 'thuy_truong_nu': .96, 'thuy_quat_nam': 1.04, 'hoa_tieu4_nam': .80, 'tho_riu_nu': 1.08, 'moc_cung_nu': .94}      # cỡ trước 28/12/2026
def hang():      # ba hàng: cỡ hình gốc, cỡ cũ trong game, cỡ mới
    w, h, K, B = 80, 100, 2, 60; moi = dict(CO); W = Image.new('RGB', (20 * B * K, 3 * (h * K + 34)), NEN); d = ImageDraw.Draw(W)
    for r, (ten, bo) in enumerate((('Hình gốc (màn chọn nhân vật và túi đồ trước đây bày cỡ này)', {}), ('Trong game trước đây', CU), ('Bây giờ: trong game, màn chọn nhân vật, túi đồ', moi))):
        CO.clear(); CO.update(bo); y = r * (h * K + 34); d.rectangle((0, y, W.width, y + 28), fill=(40, 50, 38)); d.text((10, y + 1), ten, font=f(19), fill=(255, 214, 120))
        for i, t in enumerate(TEN): im = o(t, 1, 0, w, h, K); W.paste(im, (i * B * K - 20, y + 34), im)
        if r == 2: 
            for i, t in enumerate(TEN): d.text((i * B * K + 12, y + 34), NHAN[t], font=f(15), fill='white')
    CO.clear(); CO.update(moi); W.save(D + 'minh_hoa/co_nguoi_truoc_sau.png'); print(W.size)


if __name__ == '__main__': [globals()[x]() for x in sys.argv[1:] or ('tam', 'gif')]
