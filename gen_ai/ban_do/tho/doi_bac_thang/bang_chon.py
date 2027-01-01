"""Bảng "ảnh gốc + 3 phương án" của Đồi Bậc Thang.  python -X utf8 bang_chon.py"""
import os
from PIL import Image, ImageDraw, ImageFont
G = os.path.dirname(os.path.abspath(__file__)) + '/'
f = ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', 30)
T = Image.new('RGB', (1714, 1256), (26, 24, 33)); d = ImageDraw.Draw(T)
for i, (a, t) in enumerate([('anh_goc', 'Ảnh gốc'), ('ban_1', 'Bản 1: đúng như ảnh, nối thêm lối đông'), ('ban_2', 'Bản 2: ruộng ôm quanh sân phơi lúa'), ('ban_3', 'Bản 3: hai quả đồi, mương nước ở giữa')]):
    x, y = 10 + (i % 2) * 852, 56 + (i // 2) * 618
    T.paste(Image.open(G + a + '.png').convert('RGB').resize((842, 564), Image.LANCZOS), (x, y)); d.text((x + 6, y - 42), t, font=f, fill=(245, 230, 200))
T.save(G + 'chon_doi_bac_thang.png')
