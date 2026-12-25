"""Ghép các bản phác thành một bảng để chọn: py -X utf8 tools/bang_chon.py <ra.png> "<nhãn>" <ảnh> ["<nhãn>" <ảnh> ...]"""
from PIL import Image, ImageDraw, ImageFont
import sys
ra, *c = sys.argv[1:]; L = list(zip(c[::2], c[1::2])); F = ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf', 26)
A = [Image.open(f).convert('RGB') for _, f in L]; w = 768; h = max(round(m.height * w / m.width) for m in A)
o = Image.new('RGB', (len(L) * (w + 16) + 16, h + 80), '#15141f'); d = ImageDraw.Draw(o)
for i, ((t, _), m) in enumerate(zip(L, A)):
    x = 16 + i * (w + 16); o.paste(m.resize((w, round(m.height * w / m.width)), Image.LANCZOS), (x, 64)); d.text((x + 4, 16), t, font=F, fill='#f3c45c')
o.save(ra); print(ra, o.size)
