"""Bảng mẫu quái Băng Hồ cho user chọn, vẽ cạnh người và sói theo đúng cỡ sẽ dùng.  python -X utf8 gen_ai/ban_do/kim/bang_ho/ve_bang_mon.py"""
from PIL import Image, ImageDraw, ImageFont
import numpy as np
G = 'gen_ai/ban_do/kim/bang_ho/'; F = lambda s: ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', s)
T = Image.new('RGB', (1720, 1180), (122, 152, 196)); d = ImageDraw.Draw(T); cat = lambda im: im.crop(im.getbbox()); M = lambda k: cat(Image.open(G + 'ai/' + k + '.png').convert('RGBA'))
def dat(im, x, day, k): im = im.resize((round(im.width * k), round(im.height * k)), 0); T.paste(im, (round(x), round(day - im.height)), im)
def chu(x, y, t, s=24): d.text((x, y), t, font=F(s), fill=(255, 255, 255), stroke_width=2, stroke_fill=(30, 40, 80))
ng = Image.open('chien_dau/cuop.png').convert('RGBA'); ng = cat(ng.crop((0, 0, 98, ng.height))); soi = cat(Image.open('chien_dau/quai_tuyet.png').convert('RGBA').crop((0, 0, 112, 80))); K = 2.6; H = ng.height
MAT = [(101, 16), (101, 18), (104, 29), (99, 9)]
def quy(im, mat):                                                                                 # trùm bị quỷ nhập: gấu ngả xám tím, mắt đỏ, viền tím tối
    a = np.array(im).astype(float); l = a[..., :3] @ np.array((.3, .59, .11)); v = a[..., 3] > 100; m = np.stack([np.interp(l, (0, 60, 130, 200, 255), c) for c in ((10, 20, 40, 74, 128), (6, 12, 26, 52, 104), (18, 32, 58, 96, 156))], -1); a[v, :3] = m[v]; yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]; r = np.hypot(xx - mat[0], yy - mat[1]); a[(r < 4.5) & v, :3] = a[(r < 4.5) & v, :3] * .7 + np.array((60, 6, 14)); a[(r < 2.1) & v, :3] = (255, 60, 40); a[(r < 1.1) & v, :3] = (255, 214, 130); return Image.fromarray(a.clip(0, 255).astype(np.uint8))
chu(20, 12, 'GẤU TUYẾT (đánh gần): chọn 1 mẫu. Bên trái là người và sói để so cỡ'); day = 330
for i in range(4): im = M(f'gau_{i + 1}'); x = 250 + i * 368; dat(im, x, day, K * H * 1.05 / im.height); chu(x + 90, day + 8, f'Mẫu {i + 1}')
dat(ng, 20, day, K); dat(soi, 20, day + 160, K * .9)
chu(20, 520, 'TINH LINH BĂNG (đánh xa, bắn mảnh băng): chọn 1 mẫu'); day = 790
for i in range(4): im = M(f'tinh_linh_{i + 1}'); x = 250 + i * 368; dat(im, x + 50, day - 14, K * H * 1.0 / im.height); chu(x + 90, day + 8, f'Mẫu {i + 1}')
dat(ng, 20, day, K)
chu(20, 846, 'TRÙM GẤU BỊ QUỶ NHẬP: tôi tự phóng to và đổi màu từ mẫu gấu bạn chọn, không tốn lượt'); day = 1168
for i in range(4): im = quy(M(f'gau_{i + 1}'), MAT[i]); dat(im, 250 + i * 368, day, min(K * H * 1.45 / im.height, 360 / im.width))
dat(ng, 20, day, K); T.save(G + 'bang_mon.png')
for k in ('gau', 'tinh_linh'): print(k, [M(f'{k}_{i}').size for i in (1, 2, 3, 4)])
