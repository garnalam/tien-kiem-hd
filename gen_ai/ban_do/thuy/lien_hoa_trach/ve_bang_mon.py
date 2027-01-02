"""Bảng món vẽ bước 1 của Liên Hoa Trạch.  python -X utf8 ve_bang_mon.py"""
import os
from PIL import Image, ImageDraw, ImageFont
G = os.path.dirname(os.path.abspath(__file__)) + '/'; F = lambda s: ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', s)
T = Image.new('RGB', (1640, 1010), (26, 24, 33)); d = ImageDraw.Draw(T); V = (245, 230, 200)
d.text((20, 14), 'YÊU NGƯ (chọn 1 mẫu)', font=F(26), fill=(240, 220, 150))
for i in range(4):
    x = 20 + i * 402; T.paste((58, 120, 146), (x, 56, x + 392, 56 + 392)); im = Image.open(G + f'quai/yeu_ngu_{i + 1}.png').convert('RGBA').resize((384, 384), Image.NEAREST); T.paste(im, (x + 4, 60), im); d.text((x + 6, 452), f'Mẫu {i + 1}', font=F(24), fill=V)
d.text((20, 508), 'MÁI ĐÌNH (1 trong 8 mặt mái)', font=F(24), fill=(240, 220, 150)); d.text((520, 508), 'LÁ SEN KHỔNG LỒ (dùng cả 4 cho đa dạng)', font=F(24), fill=(240, 220, 150))
im = Image.open(G + 'ai/mai_dinh.png').convert('RGBA').resize((440, 440), Image.LANCZOS); T.paste((90, 100, 96), (20, 548, 480, 1000)); T.paste(im, (30, 554), im)
for i in range(4): x = 520 + i * 278; T.paste((58, 120, 146), (x, 548, x + 268, 816)); im = Image.open(G + f'ai/la_sen_{i + 1}.png').convert('RGBA').resize((256, 256), Image.NEAREST); T.paste(im, (x + 6, 554), im)
T.save(G + 'bang_mon.png')
