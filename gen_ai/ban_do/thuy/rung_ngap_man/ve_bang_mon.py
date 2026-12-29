"""Bảng món Rừng Ngập Mặn cho user chọn mẫu.  python -X utf8 gen_ai/ban_do/thuy/rung_ngap_man/ve_bang_mon.py"""
from PIL import Image, ImageDraw, ImageFont
G = 'gen_ai/ban_do/thuy/rung_ngap_man/'; F = lambda s: ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', s)
T = Image.new('RGB', (1660, 1500), (118, 98, 80)); d = ImageDraw.Draw(T); M = lambda k: Image.open(G + 'ai/' + k + '.png').convert('RGBA')
def dat(im, x, y, k): im = im.resize((im.width * k, im.height * k), 0); T.paste(im, (x, y), im)
def chu(x, y, t, s=24): d.text((x, y), t, font=F(s), fill=(250, 236, 200), stroke_width=2, stroke_fill=(40, 28, 24))
chu(20, 12, 'CÂY ĐƯỚC LỚN, dáng 1'); dat(M('duoc_1'), 10, 40, 2); chu(560, 12, 'CÂY ĐƯỚC LỚN, dáng 2'); dat(M('duoc_2'), 550, 40, 2)
chu(1100, 12, 'CÂY ĐƯỚC NHỎ, dùng xen cả 4')
for i in range(4): dat(M(f'duoc_nho_{i + 1}').resize((160, 160), 0), 1090 + i % 2 * 270, 40 + i // 2 * 250, 1) if False else T.paste(*(lambda im: (im, (1090 + i % 2 * 275, 44 + i // 2 * 258), im))(M(f'duoc_nho_{i + 1}').resize((256, 256), 0)))
ng = Image.open('chien_dau/cuop.png').convert('RGBA').crop((0, 0, 98, 76)); ng = ng.crop(ng.getbbox())
chu(20, 580, 'CÁ SẤU: chọn 1 mẫu'); chu(20, 1040, 'KẺ BUÔN LẬU BẮN NỎ: chọn 1 mẫu')
for i in range(4): x = 10 + i * 400; dat(M(f'ca_sau_{i + 1}'), x, 610, 3); chu(x + 10, 990, f'Cá sấu mẫu {i + 1}'); dat(M(f'no_{i + 1}'), x, 1070, 3); chu(x + 10, 1455, f'Nỏ mẫu {i + 1}')
T.save(G + 'bang_mon.png')
for k in ['duoc_1', 'duoc_2'] + [f'{a}_{i}' for a in ('duoc_nho', 'ca_sau', 'no') for i in (1, 2, 3, 4)]: print(k, M(k).size, M(k).getbbox())
