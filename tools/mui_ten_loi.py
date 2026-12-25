"""Mũi tên chỉ lối sang map khác (canh/cong_canh.gd): dải 4 ô 11x11: vàng chỉ lên, vàng chỉ phải, xám chỉ lên, xám chỉ phải.
   py -X utf8 tools/mui_ten_loi.py   ->  canh/mui_ten_loi.png"""
from PIL import Image
LEN = [".....o.....", "....o1o....", "...o112o...", "..o11222o..", ".o1122223o.", "o112222223o", "oooo123oooo",
       "...o123o...", "...o123o...", "...o333o...", "...ooooo..."]
assert len(LEN) == 11 and all(len(r) == 11 for r in LEN), [len(r) for r in LEN]
VANG = {'o': (74, 22, 20), '1': (255, 244, 190), '2': (250, 200, 84), '3': (206, 134, 42)}; XAM = {'o': (38, 34, 44), '1': (206, 204, 212), '2': (156, 152, 166), '3': (112, 108, 124)}
o = Image.new('RGBA', (44, 11))
for j, m in enumerate((VANG, XAM)):
    t = Image.new('RGBA', (11, 11)); [t.putpixel((x, y), m[c] + (255,)) for y, r in enumerate(LEN) for x, c in enumerate(r) if c != '.']
    o.paste(t, (j * 22, 0)); o.paste(t.transpose(Image.ROTATE_270), (j * 22 + 11, 0))
o.save('canh/mui_ten_loi.png')
