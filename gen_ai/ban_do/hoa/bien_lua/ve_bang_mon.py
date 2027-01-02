"""Bảng món Biển Lửa cho user chọn mẫu; quái vẽ cạnh người theo đúng cỡ sẽ dùng trong game.  python -X utf8 gen_ai/ban_do/hoa/bien_lua/ve_bang_mon.py"""
from PIL import Image, ImageDraw, ImageFont
G = 'gen_ai/ban_do/hoa/bien_lua/'; F = lambda s: ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', s)
T = Image.new('RGB', (1720, 1500), (150, 84, 66)); d = ImageDraw.Draw(T); M = lambda k: Image.open(G + 'ai/' + k + '.png').convert('RGBA')
def cat(im): return im.crop(im.getbbox())
def dat(im, x, day, k): im = im.resize((round(im.width * k), round(im.height * k)), 0); T.paste(im, (round(x), round(day - im.height)), im)
def chu(x, y, t, s=24): d.text((x, y), t, font=F(s), fill=(255, 240, 206), stroke_width=2, stroke_fill=(50, 20, 18))
ng = cat(Image.open('chien_dau/cuop.png').convert('RGBA').crop((0, 0, 98, 76))); K = 3; NG = ng.height
CO = {'than_lan': 1.1, 'bo_lua': 1.0}                                                       # bề dài thân so với chiều cao người
for h, (k, ten) in enumerate((('than_lan', 'THẰN LẰN LỬA (đánh gần)'), ('bo_lua', 'BỌ LỬA (đánh xa, phun tia nóng từ đuôi)'))):
    chu(20, 14 + h * 370, ten + ': chọn 1 mẫu. Người đứng cạnh để so cỡ')
    for i in range(4):
        x = 16 + i * 426; day = 320 + h * 370; im = cat(M(f'{k}_{i + 1}')); dat(ng, x, day, K); dat(im, x + 118, day, K * NG * CO[k] / im.width); chu(x + 150, day + 8, f'Mẫu {i + 1}')
chu(20, 760, 'NGỌN LỬA KHÍ: chọn 1 mẫu'); chu(20, 1140, 'BỤI LÁ ĐỎ: dùng xen cả 4')
for i in range(4): dat(M(f'lua_{i + 1}'), 16 + i * 330, 1060, 2.4); chu(120 + i * 330, 1072, f'Mẫu {i + 1}'); dat(cat(M(f'bui_{i + 1}')), 16 + i * 330, 1470, 2.2)
chu(1390, 760, 'HỒ DƯƠNG'); dat(M('ho_duong'), 1380, 1400, 2.3)
T.save(G + 'bang_mon.png')
for k in [f'{a}_{i}' for a in ('than_lan', 'bo_lua', 'lua', 'bui') for i in (1, 2, 3, 4)] + ['ho_duong']: print(k, M(k).size, M(k).getbbox())
