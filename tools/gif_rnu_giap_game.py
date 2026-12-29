"""Ảnh động bộ hình mặc Kim Ngưu Giáp đúng như trong game (đọc thẳng tấm hình game): đứng, đi, chạy, J JJ JJJ, ba hướng. python tools/gif_rnu_giap_game.py"""
import re, json, numpy as np
from PIL import Image, ImageDraw, ImageFont
D = Image.open('nhan_vat/tho_riu_nu_giap_di_chuyen.png').convert('RGBA'); C = Image.open('chien_dau/tho_riu_nu_giap_combo.png').convert('RGBA')
Z = open('chien_dau/tho_riu_nu_giap_combo.gd', encoding='utf8').read(); GIO = [json.loads('[' + m + ']') for m in re.findall(r'gio = \[([^\]]*)\]', Z)]
F = ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf', 20); R, H, K = 520, 520, 3; NEN = (52, 62, 56, 255)
def khung(hu, t):      # hu: 0 ngang 1 xuống 2 lên
    hd = {0: 2, 1: 1, 2: 0}[hu]; O = 160
    for ten, k, dai, nh in (('Đứng', 0, 1.35, 6.), ('Đi', 1, 1.35, 12.), ('Chạy', 2, 1.2, 17.)):
        if t < dai: i = int(t * nh * 2) % 16; return D.crop((i * O, (k * 3 + hd) * O, i * O + O, (k * 3 + hd + 1) * O)), (80, 112), ten
        t -= dai
    for d, ten in enumerate(('J', 'JJ', 'JJJ')):
        g = GIO[hu * 3 + d]
        if t < sum(g) or d == 2: i = min(int(np.searchsorted(np.cumsum(g), t, 'right')), len(g) - 1); r = hu * 3 + d; return C.crop((i * 264, r * 264, i * 264 + 264, r * 264 + 264)), (132, 202), ten
        t -= sum(g)
fs = []
for n in range(int(6.8 / .03)):
    W = Image.new('RGBA', (R * 3, H), NEN)
    for hu in range(3):
        a, (cx, cy), ten = khung(hu, n * .03); a = a.resize((a.width * K, a.height * K), 0); o = Image.new('RGBA', (R, H), NEN); x, y = 260 - cx * K, 400 - cy * K; o.alpha_composite(a.crop((max(0, -x), max(0, -y), min(a.width, R - x), min(a.height, H - y))), (max(0, x), max(0, y)))
        ImageDraw.Draw(o).text((12, 8), ten, font=F, fill='white'); W.paste(o, (hu * R, 0))
    fs.append(W.convert('RGB').quantize(200, dither=0))
fs[0].save('gen_ai/tong_hop/riu_nu_giap_trong_game.gif', save_all=True, append_images=fs[1:], duration=30, loop=0); print(len(fs))
