"""Bảng "ảnh gốc + 3 phương án" của Hẻm Xích Nham: Biển Lửa.  python -X utf8 bang_chon.py"""
import os
from PIL import Image, ImageDraw, ImageFont
G = os.path.dirname(os.path.abspath(__file__)) + '/'
f = ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', 30)
T = Image.new('RGB', (1714, 1256), (26, 24, 33))
d = ImageDraw.Draw(T)
O = [('anh_goc', 'Ảnh gốc'), ('ban_1', 'Bản 1: đúng như ảnh gốc'), ('ban_2', 'Bản 2: hai vòng lửa quanh miếu'), ('ban_3', 'Bản 3: khe lửa sâu, hai cầu đá')]
for i, (a, t) in enumerate(O):
    x, y = 10 + (i % 2) * 852, 56 + (i // 2) * 618
    im = Image.open(G + a + '.png').convert('RGB')
    T.paste(im.resize((842, 561), Image.LANCZOS if i == 0 else Image.NEAREST), (x, y))
    d.text((x + 6, y - 42), t, font=f, fill=(245, 230, 200))
T.save(G + 'chon_bien_lua.png')
