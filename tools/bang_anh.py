"""bang_anh.py <ra.png> <anh...>: ghep bang xem nhanh nhieu anh, ghi ten va co"""
import sys, os
from PIL import Image, ImageDraw
o = Image.new('RGB', (1500, 2400), (96, 100, 120)); d = ImageDraw.Draw(o); x = y = h = 0
for f in sys.argv[2:]:
    im = Image.open(f).convert('RGBA'); w = max(im.width, 100)
    if x + w > 1500: x = 0; y += h + 18; h = 0
    d.text((x, y), f'{os.path.basename(f)[:-4]} {im.width}x{im.height}', fill='white'); o.paste(im, (x, y + 13), im); x += w + 8; h = max(h, im.height)
o.crop((0, 0, 1500, y + h + 16)).save(sys.argv[1])
