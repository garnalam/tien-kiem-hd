"""Bảng món Lục Châu cho user chọn mẫu; quái vẽ cạnh người theo đúng cỡ sẽ dùng trong game.  python -X utf8 gen_ai/ban_do/hoa/luc_chau/ve_bang_mon.py"""
from PIL import Image, ImageDraw, ImageFont
import numpy as np, colorsys
G = 'gen_ai/ban_do/hoa/luc_chau/'; F = lambda s: ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', s)
T = Image.new('RGB', (1720, 1010), (226, 176, 112)); d = ImageDraw.Draw(T); M = lambda k: Image.open(G + 'ai/' + k + '.png').convert('RGBA')
def cat(im): return im.crop(im.getbbox())
def dat(im, x, day, k): im = im.resize((round(im.width * k), round(im.height * k)), 0); T.paste(im, (round(x), round(day - im.height)), im)
def chu(x, y, t, s=24): d.text((x, y), t, font=F(s), fill=(255, 246, 224), stroke_width=2, stroke_fill=(80, 40, 20))
def o1(ten, w): im = Image.open(f'chien_dau/{ten}.png').convert('RGBA'); return cat(im.crop((0, 0, w, im.height)))
ng = o1('cuop', 98); K = 3; NG = ng.height
# linh cẩu: bề dài thân 1,02 lần người; cung: cao 1,04 lần người (tính cả đầu cung)
for h, (k, ten) in enumerate((('linh_cau', 'LINH CẨU (đánh gần)'), ('cung', 'CƯỚP NƯỚC CẦM CUNG (đánh xa)'))):
    chu(20, 14 + h * 330, ten + ': chọn 1 mẫu. Người đứng bên trái để so cỡ')
    for i in range(4):
        x = 16 + i * 426; day = 270 + h * 330; im = cat(M(f'{k}_{i + 1}')); dat(ng, x, day, K); dat(im, x + 125, day, K * NG * (1.02 / im.width if k == 'linh_cau' else 1.04 / im.height)); chu(x + 170, day + 8, f'Mẫu {i + 1}')
chu(20, 674, 'TÔI TỰ ĐỔI MÀU, không tốn lượt: hình cũ bên trái, màu mới bên phải')
def doi(im, dk, mau):                                                                      # thay sắc những điểm thỏa dk bằng dải màu, giữ sáng tối
    a = np.array(im).astype(float); h = np.array([colorsys.rgb_to_hsv(*p) for p in a[..., :3].reshape(-1, 3) / 255]).reshape(a.shape[:2] + (3,)); v = dk(h[..., 0], h[..., 1], h[..., 2]) & (a[..., 3] > 100); l = h[..., 2][..., None]; a[v, :3] = (np.array(mau) * (.35 + 1.05 * l))[v].clip(0, 255); return Image.fromarray(a.astype(np.uint8))
yy = np.arange(NG)[:, None]; c2 = doi(ng, lambda h, s, v: (yy > 19) & (yy < 45) & (h > .06) & (h < .2) & (s > .2) & (v > .16) & (v < .62), (196, 82, 58)); r = o1('ran_nuoc', 129); r2 = doi(r, lambda h, s, v: (h > .5) & (h < .95) & (v > .1), (176, 118, 62))
for i, (a, b, t) in enumerate(((ng, c2, 'Cướp nước cầm đao'), (r, r2, 'Rắn nước'))): x = 60 + i * 700; dat(a, x, 930, K); dat(b, x + a.width * K + 40, 930, K); chu(x, 944, t)
T.save(G + 'bang_mon.png')
for k in ('linh_cau', 'cung'):
    for i in (1, 2, 3, 4): print(k, i, M(f'{k}_{i}').getbbox())
