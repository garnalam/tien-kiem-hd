"""Bảng 2 con quái mới của Kiếm Trủng: Chân Núi, cùng tỉ lệ với nhân vật. py -X utf8 gen_ai/ban_do/kim/kiem_trung_chan_nui/quai/ve_bang_quai.py"""
from PIL import Image, ImageDraw, ImageFont
D = 'gen_ai/ban_do/kim/kiem_trung_chan_nui/'; F = lambda s: ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', s); K = 4
c = Image.open('gen_ai/ban_do/kim/y_tuong/kiem_trung_chan_chot.png').convert('RGB')
nv = Image.open('chien_dau/kim_kiem_nam_combo.png').convert('RGBA').crop((0, 0, 150, 150)); nv = nv.crop(nv.getbbox())
o = Image.new('RGB', (1560, 830), (26, 24, 34)); d = ImageDraw.Draw(o); d.text((20, 14), 'KIẾM TRỦNG: CHÂN NÚI – 2 CON QUÁI MỚI ĐỂ LỰA', fill=(240, 220, 150), font=F(26))
for j, (n, ten, ds) in enumerate(((0, 'Con 1: Yêu Đá Kiếm Trủng', ('Máu quỷ ngấm vào đá, đá mang oán khí', 'của những thanh kiếm cắm trên lưng mà sống dậy')), (3, 'Con 2: Kiếm Khách Hóa Điên', ('Bóng người chết bị máu quỷ ám, mất màu vàng,', 'hiện nguyên giáp cũ, mặt tối, mắt đỏ')))):
    x = 20 + j * 770; b = c.crop((190, 205, 340, 317)).resize((750, 560), 0).convert('RGBA'); q = Image.open(D + f'quai/chon/{n}.png').convert('RGBA'); q = q.crop(q.getbbox())
    for i, cx in ((q, 540), (nv, 165)): t = i.resize((i.width * K, i.height * K), 0); b.alpha_composite(t, (max(0, cx - t.width // 2), 540 - t.height))
    o.paste(b.convert('RGB'), (x, 100)); d.text((x, 62), ten, fill=(255, 255, 255), font=F(24)); d.text((x + 60, 664), 'nhân vật (so cỡ)', fill=(200, 200, 215), font=F(18)); [d.text((x, 700 + k * 32), s, fill=(225, 225, 235), font=F(22)) for k, s in enumerate(ds)]
o.save(D + 'quai/chon_quai_moi.png')
