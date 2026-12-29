"""Bảng món đã vẽ và 4 mẫu Hầu Yêu đầu đàn, Rừng Trúc Xanh.   py -X utf8 gen_ai/ban_do/moc/rung_truc_xanh/ve_bang_mon.py"""
from PIL import Image, ImageDraw, ImageFont
import numpy as np, colorsys
D = 'gen_ai/ban_do/moc/rung_truc_xanh/'; F = lambda s: ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', s); NEN = (26, 24, 34); K = 3
cat = lambda im: im.crop(im.getbbox()); to = lambda im, k: im.resize((im.width * k, im.height * k), 0); mo = lambda t: Image.open(t).convert('RGBA')
goc = mo(D + 'anh_goc.png').resize((768, 512), 3).resize((768 * 3, 512 * 3), 0)                 # cảnh nền lấy từ ảnh gốc
def ran_truc():                                                                               # rắn nước Đầm Độc đổi sang xanh trúc
    a = np.array(mo('chien_dau/ran_nuoc.png').crop((0, 0, 129, 70))).astype(float); r, g, b = a[..., 0], a[..., 1], a[..., 2]; l = a[..., :3] @ np.array([.3, .59, .11]); do = (r > 1.6 * g) & (r > 1.4 * b) & (r > 90)
    M = np.array([(14, 34, 20), (30, 74, 34), (62, 122, 44), (120, 176, 58), (190, 220, 104), (240, 246, 184)], float); c = M[np.digitize(l, (28, 52, 84, 128, 180))]; c[do] = a[..., :3][do]; return cat(Image.fromarray(np.dstack([c, np.where(a[..., 3] > 127, 255, 0)]).astype(np.uint8)))
def quai():
    nv = cat(mo('chien_dau/kim_kiem_nam_combo.png').crop((0, 0, 150, 150))); nho = cat(mo('chien_dau/quai.png').crop((0, 72, 96, 144)))
    o = Image.new('RGB', (1840, 1230), NEN); d = ImageDraw.Draw(o); d.text((20, 14), 'HẦU YÊU ĐẦU ĐÀN – 4 MẪU ĐỂ CHỌN', fill=(240, 220, 150), font=F(28))
    T = (('Mẫu 1: Khỉ vàng', 'Bờm dựng, nanh nhọn, buộc khăn xanh ngang hông'), ('Mẫu 2: Vượn trắng già', 'Mặt đỏ, mắt vàng, cầm gậy trúc'), ('Mẫu 3: Khỉ đầu chó', 'To nặng nhất, bờm đen, đeo mũi tên gãy'), ('Mẫu 4: Khỉ đỏ', 'Đeo ống tên, giáp vai cướp của người tập bắn'))
    for i, (t, m) in enumerate(T):
        x, y = 20 + i % 2 * 910, 100 + i // 2 * 440; b = goc.crop((1050, 560, 1940, 910)).copy(); q = to(cat(mo(D + f'quai/chon/ban_{i + 1}.png')), K); v = to(nv, K)
        b.alpha_composite(v, (150 - v.width // 2, 338 - v.height)); b.alpha_composite(q, (560 - q.width // 2, 338 - q.height)); o.paste(b.convert('RGB'), (x, y)); d.text((x, y - 36), t, fill=(255, 255, 255), font=F(25)); d.text((x, y + 356), m, fill=(225, 225, 235), font=F(20))
    d.text((20, 975), 'HAI LOÀI KIA (không tốn lượt)', fill=(240, 220, 150), font=F(24)); b = goc.crop((1050, 700, 2850 - 0, 890)) if goc.width >= 2850 else goc.crop((1050, 700, 2304, 890)); b = b.copy(); x = 90
    for im in (nv, ran_truc(), nho): q = to(im, 2); b.alpha_composite(q, (x, 184 - q.height)); x += 440
    o.paste(b.convert('RGB'), (20, 1010)); [d.text((20 + x_, 1203), s, fill=(225, 225, 235), font=F(18)) for x_, s in ((60, 'nhân vật (so cỡ)'), (500, 'Rắn trúc: rắn nước đổi màu xanh'), (940, 'Hầu Yêu nhỏ, có sẵn'))]
    o.save(D + 'quai/chon_hau_yeu.png')
def mon():
    o = Image.new('RGB', (1500, 1130), NEN); d = ImageDraw.Draw(o); d.text((20, 14), 'CẢNH VẬT ĐÃ VẼ – RỪNG TRÚC XANH', fill=(240, 220, 150), font=F(28))
    L = (('bia_rom', 'Bia rơm'), ('gia_cung', 'Giá cung trúc'), ('khan_truc', 'Khăn bịt mắt buộc trên trúc'), ('ong_truc', 'Ống trúc dẫn nước'), ('la_ru', 'Lá trúc rủ'), ('tan_la', 'Tán lá trúc dày'), ('canh_la', 'Cành lá trúc'), ('bui_truc', 'Bụi trúc non'))
    for i, (t, m) in enumerate(L): x, y = 20 + i % 4 * 270, 100 + i // 4 * 330; b = Image.new('RGBA', (256, 256), (92, 104, 84, 255)); b.alpha_composite(to(mo(D + f'ai/{t}.png'), 2)); o.paste(b.convert('RGB'), (x, y)); d.text((x, y - 28), m, fill=(255, 255, 255), font=F(18))
    q = mo(D + 'ai/duong_da.png').convert('RGB'); d.text((1110, 72), 'Đường đá phiến có rêu', fill=(255, 255, 255), font=F(18)); o.paste(q.resize((370, 370), 0), (1110, 100)); d.text((20, 730), 'Lát thử đường đá, ghép 5 × 1,4 tấm:', fill=(255, 255, 255), font=F(18))
    [o.paste(q, (20 + i * 256, 760 + j * 256)) for i in range(5) for j in range(1)]; [o.paste(q.crop((0, 0, 256, 100)), (20 + i * 256, 1016)) for i in range(5)]
    o.save(D + 'bang_mon.png')
quai(); mon()
