"""Bảng món Doanh Trại cho user duyệt trước khi vẽ: hàng trên là món phải vẽ mới (cắt từ ảnh chốt), dưới là món có sẵn.  python -X utf8 gen_ai/ban_do/kim/doanh_trai/ve_bang_mon.py"""
from PIL import Image, ImageDraw, ImageFont
K = 'gen_ai/ban_do/'; F = lambda s: ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', s)
CHOT = Image.open(K + 'kim/y_tuong/doanh_trai_chot.png').convert('RGBA'); T = Image.new('RGB', (1500, 1190), (96, 112, 150)); d = ImageDraw.Draw(T)
def dat(im, x, y, w, h, t):
    k = min(w / im.width, h / im.height); k = max(1, int(k)) if k >= 1 else k; im = im.resize((round(im.width * k), round(im.height * k)), 0 if k >= 1 else Image.LANCZOS); T.paste(im, (int(x + (w - im.width) / 2), int(y + h - im.height)), im)
    for i, l in enumerate(t.split('\n')): d.text((x + w / 2, y + h + 8 + i * 23), l, font=F(18), fill='white', anchor='ma', stroke_width=2, stroke_fill=(30, 40, 80))
def M(p): im = Image.open(p).convert('RGBA'); return im.crop(im.getbbox())
def N(n, h): im = Image.open(f'canh/nguoi/{n}.png').convert('RGBA').crop((0, h * 160, 160, h * 160 + 160)); return im.crop(im.getbbox())
d.text((20, 14), 'PHẢI VẼ MỚI (hình cắt từ ảnh chốt để tham khảo)', font=F(26), fill=(255, 220, 130))
for i, (b, t) in enumerate((((366, 174, 418, 202), 'Lính tập thương\nđâm thương'), ((510, 144, 536, 194), 'Đội trưởng dạy thương\nđứng, hô lệnh'), ((132, 92, 240, 192), 'Vải lều thêu hoa vàng\nmặt trước có cửa'))): dat(CHOT.crop(b), 40 + i * 490, 60, 440, 220, t)
d.text((20, 350), 'CÓ SẴN, DÙNG LẠI (không tốn lượt; có món sẽ chỉnh màu cho hợp trại)', font=F(26), fill=(255, 220, 130))
DS = [(M(K + 'kim/' + p + '.png'), t) for p, t in (('dong_tuyet/ai/tuong', 'Đá tường thành\n(đổi sang màu đen)'), ('dai_tuyen_nguoi/ai/chau_lua', 'Chậu lửa'), ('cho_tuyet/ai/co_xanh', 'Cờ xanh thêu vàng'), ('pho_ren_kiem/ai/gia_giao2', 'Giá thương'), ('lang_tho_mo/ai/cot_den_go', 'Cột đèn'), ('lang_tho_mo/ai/ban_com', 'Bàn ăn'), ('lang_tho_mo/ai/mat_nha', 'Mặt nhà gỗ'), ('lang_tho_mo/ai/mai_tuyet', 'Mái tuyết'), ('lang_tho_mo/ai/thung_tron', 'Thùng gỗ'), ('pho_ren_kiem/ai/dong_cui', 'Đống củi'), ('vo_duong/ai/nguoi_go', 'Hình nhân thử chiêu\n(thay bù nhìn rơm)'))] + [(M(K + 'moc/rung_truc_xanh/ai/bia_rom.png'), 'Bia tập')] + [(N(n, 1), t) for n, t in (('linh_bep', 'Lính bếp'), ('linh_trong', 'Lính trống'), ('linh_gac_gia', 'Lính gác bậc'), ('linh_tuan', 'Lính gác đường'), ('linh_cu', 'Lính kho'), ('lao_gia_thuoc', 'Thầy thuốc'), ('ban_nam_ngoi', 'Lính ngồi ăn\n(đổi áo xanh)'))]
for i, (im, t) in enumerate(DS): dat(im, 20 + i % 7 * 210, 400 + i // 7 * 260, 190, 180, t)
T.save(K + 'kim/doanh_trai/bang_mon.png')
