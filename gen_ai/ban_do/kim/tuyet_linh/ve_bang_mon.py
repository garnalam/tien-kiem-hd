"""Bảng mẫu chim ưng, hạc trắng, tù và cho user chọn, vẽ cạnh người và sói theo đúng cỡ sẽ dùng.  python -X utf8 gen_ai/ban_do/kim/tuyet_linh/ve_bang_mon.py"""
from PIL import Image, ImageDraw, ImageFont
G = 'gen_ai/ban_do/kim/tuyet_linh/'; F = lambda s: ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', s)
T = Image.new('RGB', (1720, 1230), (122, 152, 196)); d = ImageDraw.Draw(T); cat = lambda im: im.crop(im.getbbox()); M = lambda k: cat(Image.open(G + 'ai/' + k + '.png').convert('RGBA'))
def dat(im, x, day, k): im = im.resize((round(im.width * k), round(im.height * k)), 0); T.paste(im, (round(x - im.width / 2), round(day - im.height)), im)
def chu(x, y, t, s=24, a='la'): d.text((x, y), t, font=F(s), fill=(255, 255, 255), stroke_width=2, stroke_fill=(30, 40, 80), anchor=a)
ng = Image.open('chien_dau/cuop.png').convert('RGBA'); ng = cat(ng.crop((0, 0, 98, ng.height))); soi = cat(Image.open('chien_dau/quai_tuyet.png').convert('RGBA').crop((0, 0, 112, 80))); K = 3.5; H = ng.height; X = [540 + i * 325 for i in range(4)]
chu(20, 12, 'CHIM ƯNG (quái, bổ nhào xuống quắp): chọn 1 mẫu. Bên trái là người và sói để so cỡ')
for i in range(4): im = M(f'chim_ung_{i + 1}'); dat(im, X[i], 400, K * H * 1.15 / im.height); chu(X[i], 412, f'Mẫu {i + 1}', a='ma')
dat(ng, 80, 420, K); dat(soi, 265, 420, K * .9)
chu(20, 480, 'HẠC TRẮNG (hiền, đứng trên mỏm đá): chọn 1 mẫu')
for i in range(4): im = M(f'hac_{i + 1}'); dat(im, X[i], 800, K * H * .95 / im.height); chu(X[i], 810, f'Mẫu {i + 1}', a='ma')
dat(ng, 80, 800, K)
chu(20, 866, 'TÙ VÀ ĐỒNG (gắn trên nóc trạm gác): chọn 1 mẫu')
for i in range(4): im = M(f'tu_va_{i + 1}'); k = 300 / im.width; dat(im, X[i], 1010 + im.height * k / 2, k); chu(X[i], 1150, f'Mẫu {i + 1}', a='ma')
dat(ng, 80, 1140, K); T.save(G + 'bang_mon.png')
for k in ('chim_ung', 'hac', 'tu_va'): print(k, [M(f'{k}_{i}').size for i in (1, 2, 3, 4)])
