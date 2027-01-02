"""Bảng món bước 1 + 4 mẫu hươu của Thiên Niên Lâm.  python -X utf8 ve_bang_mon.py"""
import os
from PIL import Image, ImageDraw, ImageFont
G = os.path.dirname(os.path.abspath(__file__)) + '/'; R = G + '../../../../'
f = lambda s: ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', s)
T = Image.new('RGB', (1500, 1010), (26, 24, 33)); d = ImageDraw.Draw(T)
def o(x, y, w, h, p, t, z, nen=(98, 132, 78)):
    d.rectangle([x, y, x + w, y + h], fill=nen); im = p if isinstance(p, Image.Image) else Image.open(G + p).convert('RGBA'); b = im.getbbox(); im = im.crop(b); im = im.resize((round(im.width * z), round(im.height * z)), 0)
    T.paste(im, (x + (w - im.width) // 2, y + h - 14 - im.height), im); d.text((x + 6, y - 30), t, font=f(21), fill=(245, 230, 200))
d.text((20, 12), 'CHỌN MẪU HƯƠU TRẮNG', font=f(28), fill=(255, 210, 110))
for i, t in enumerate(('Mẫu 1: hươu non, sừng ngắn', 'Mẫu 2: hươu đực lớn, sừng to', 'Mẫu 3: hươu già, sừng rêu', 'Mẫu 4: hươu lưng vàng nhạt')): o(20 + i * 368, 92, 356, 400, f'quai/huou_mau_{i + 1}.png', t, 3)
d.text((20, 512), 'CẢNH VẬT ĐÃ VẼ', font=f(28), fill=(255, 210, 110))
for i, (p, t) in enumerate((('ai/nam_do.png', 'Nấm đỏ khổng lồ'), ('ai/nam_cam.png', 'Cụm nấm cam'), ('ai/khuc_go.png', 'Khúc gỗ rỗng'), ('ai/co_trai.png', 'Cờ trại săn'), ('ai/vo_cay_co.png', 'Vỏ cây ngàn năm'))): o(20 + i * 294, 592, 284, 392, p, t, 1.05 if 'vo_' in p else 2.1)
T.save(G + 'bang_mon.png')
