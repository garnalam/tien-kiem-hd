"""Bảng mẫu lính tập, đội trưởng cho user chọn, vẽ cạnh nhân vật đúng tỉ lệ; kèm vải lều.  python -X utf8 gen_ai/ban_do/kim/doanh_trai/ve_bang_mau.py"""
from PIL import Image, ImageDraw, ImageFont
A = 'gen_ai/ban_do/kim/doanh_trai/ai/'; F = lambda s: ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', s)
T = Image.new('RGB', (1800, 1560), (122, 140, 180)); d = ImageDraw.Draw(T); M = lambda p: (lambda im: im.crop(im.getbbox()))(Image.open(p).convert('RGBA'))
def dat(im, x, day, k): im = im.resize((round(im.width * k), round(im.height * k)), 0); T.paste(im, (round(x - im.width / 2), round(day - im.height)), im)
def chu(x, y, t, s=26, a='ma', c='white'): d.text((x, y), t, font=F(s), fill=c, stroke_width=2, stroke_fill=(30, 40, 80), anchor=a)
ng = Image.open('chien_dau/cuop.png').convert('RGBA'); ng = M('canh/nguoi/linh_tuan.png') and Image.open('canh/nguoi/linh_tuan.png').convert('RGBA').crop((0, 160, 160, 320)); ng = ng.crop(ng.getbbox()); K = 3
for y, k, t in ((14, 'linh_tap', 'LÍNH TẬP THƯƠNG (20 người trong sân tập): chọn 1 mẫu'), (534, 'doi_truong', 'ĐỘI TRƯỞNG DẠY THƯƠNG: chọn 1 mẫu')):
    chu(20, y, t, 28, 'la', (255, 224, 140)); dat(ng, 130, y + 430, K); chu(130, y + 440, 'lính cũ\nđể so cỡ', 20)
    for i in range(4): im = M(f'{A}{k}_{i + 1}.png'); dat(im, 440 + i * 390, y + 430, K); chu(440 + i * 390, y + 440, f'Mẫu {i + 1}'); print(k, i + 1, im.size, ng.size)
chu(20, 1054, 'VẢI LỀU: mái thêu hoa vàng và mặt trước có cửa, sẽ bọc lên khung lều 3D', 28, 'la', (255, 224, 140)); v = Image.open(A + 'vai_leu.png').convert('RGB'); T.paste(v.resize((448, 448), 0), (676, 1100)); T.save('gen_ai/ban_do/kim/doanh_trai/bang_mau.png')
