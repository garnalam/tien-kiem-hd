"""Bảng món đã vẽ + mẫu bóng kiếm vàng (nhuộm từ hình nhân vật có sẵn). py -X utf8 gen_ai/ban_do/kim/kiem_trung_chan_nui/ve_bang.py"""
from PIL import Image, ImageDraw, ImageFont
import numpy as np
from scipy import ndimage as nd
D = 'gen_ai/ban_do/kim/kiem_trung_chan_nui/'; F = lambda s: ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', s); VANG, NEN = (240, 220, 150), (26, 24, 34)
mo = lambda n: (lambda i: i.crop(i.getchannel('A').getbbox()))(Image.open(D + 'ai/' + n + '.png').convert('RGBA'))
to = lambda i, k: i.resize((i.width * k, i.height * k), 0)
# ---- bảng món
W, H = 1500, 830; o = Image.new('RGB', (W, H), NEN); d = ImageDraw.Draw(o); d.text((20, 14), 'KIẾM TRỦNG: CHÂN NÚI – 6 MÓN VỪA VẼ (30 lượt)', fill=VANG, font=F(24))
d.rectangle((20, 60, 850, 810), fill=(96, 98, 136)); d.rectangle((870, 60, 1480, 810), fill=(96, 98, 136))
t, m = to(mo('mat_nha'), 2), to(mo('mai_nha'), 2); o.paste(t, (91, 478)); o.paste(m, (47, 206), m); d.text((36, 72), 'Nhà đá: mặt tường + mái ngói (ghép thử)', fill=(255, 255, 255), font=F(20))
for n, ten, x, y in (('co_trang', 'Cờ trắng rách', 980, 400), ('den_lon', 'Đèn đá lớn', 1280, 400), ('bia_da', 'Bia đá khắc', 1010, 760), ('bui_tuyet', 'Bụi cây phủ tuyết', 1320, 760)):
    i = to(mo(n), 2); o.paste(i, (x - i.width // 2, y - i.height), i); f = F(20); d.text((x - d.textlength(ten, font=f) / 2, y + 8), ten, fill=(255, 255, 255), font=f)
o.save(D + 'bang_mon.png')
# ---- mẫu bóng kiếm
def o_(ten, r, c): return np.array(Image.open(f'chien_dau/{ten}.png').convert('RGBA').crop((c * 150, r * 150, c * 150 + 150, r * 150 + 150))).astype(float)
def bong(a, dien=False):
    al = a[..., 3] > 127; l = a[..., :3] @ np.array([.3, .59, .11]) / 255; dam, sang = np.array([168, 84, 0.]), np.array([255, 226, 104.])
    k = np.clip(l * 1.25, 0, 1)[..., None]; c = dam * (1 - k) + sang * k; vien = al & ~nd.binary_erosion(al); c[vien] = (255, 206, 60)
    alpha = np.where(vien, 235, 130 + 110 * k[..., 0])
    if dien:
        y, x = np.mgrid[:150, :150]; q = (np.clip((y - 88) / 24, 0, 1) * .8)[..., None]; c = np.where(al[..., None], c * (1 - q) + np.array([110, 6, 44]) * q, c)      # máu quỷ ngấm từ chân lên
        for x0, y0, dx, ds in ((70, 104, .5, (1, 0, 1, 1, 0, -1)), (82, 98, -.4, (-1, 0, -1, 1, 0, 1)), (62, 92, .3, (1, 1, 0, -1, 1, 0))):      # vài vết nứt mảnh, chạy ngược lên
            for b in range(22):
                x0 += ds[b // 2 % 6]; X, Y = int(x0), y0 - b
                if al[Y, X] and not vien[Y, X]: c[Y, X] = (238, 34, 48); alpha[Y, X] = 255
    out = np.dstack([c, np.where(al, alpha, 0)]).clip(0, 255).astype('uint8')
    hao = nd.gaussian_filter(al.astype(float), 4) * 130; h = np.zeros((150, 150, 4), 'uint8'); h[..., :3] = (255, 120, 50) if dien else (255, 196, 80); h[..., 3] = np.where(al, 0, hao)
    b = Image.fromarray(h); b.alpha_composite(Image.fromarray(out)); return b
nen = Image.open('gen_ai/ban_do/kim/y_tuong/kiem_trung_chan_chot.png').convert('RGB').crop((180, 220, 470, 288))
K = 'kim_kiem_nam_combo'; DANG = ((0, 0, 'đứng thủ'), (9, 5, 'vung kiếm'), (0, 7, 'chém ngang'), (9, 9, 'bổ xuống'), (18, 2, 'ngã'))
MAU = [('Mẫu 1: Vàng trong, như trong ảnh', [(K, r, c, False, n) for r, c, n in DANG]), ('Mẫu 2: Vàng hóa điên, chân ám máu quỷ, vài vết nứt đỏ', [(K, r, c, True, n) for r, c, n in DANG]),
       ('Mẫu 3: Ba kiểu người, ám máu quỷ như mẫu 2', [(K, 0, 0, True, 'kiếm nam'), ('kim_kiem_combo', 0, 0, True, 'kiếm nữ'), ('kim_giao_combo', 0, 0, True, 'giáo'), ('kim_kiem_combo', 0, 7, True, 'kiếm nữ chém'), ('kim_giao_combo', 0, 7, True, 'giáo đánh')])]
W, h = 1540, 370; o = Image.new('RGB', (W, 60 + 3 * (h + 40)), NEN); d = ImageDraw.Draw(o); d.text((20, 14), 'BÓNG KIẾM VÀNG – 3 MẪU (0 lượt, nhuộm từ hình có sẵn)', fill=VANG, font=F(24))
for j, (ten, ds) in enumerate(MAU):
    y = 60 + j * (h + 40); d.text((20, y + 2), ten, fill=(255, 255, 255), font=F(20)); b = nen.resize((1500, 340), 0); b = Image.blend(b, Image.new('RGB', b.size, (44, 48, 92)), .35).convert('RGBA')
    for i, (t, r, c, e, n) in enumerate(ds): g = to(bong(o_(t, r, c), e), 3); b.alpha_composite(g.crop((0, 60, 450, 400)), (i * 300 - 75 if i * 300 >= 75 else 0, 0)) if i else b.alpha_composite(g.crop((75, 60, 450, 400)), (0, 0))
    o.paste(b.convert('RGB'), (20, y + 30)); [d.text((20 + i * 300 + 110, y + 345), q[4], fill=(255, 240, 190), font=F(17)) for i, q in enumerate(ds)]
o.save(D + 'chon_bong_kiem.png')
