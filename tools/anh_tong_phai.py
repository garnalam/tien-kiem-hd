"""Ảnh tổng: 5 hệ x 2 phái x nam/nữ (hướng trước). Chạy: python tools/anh_tong_phai.py <co_moi.json tuỳ chọn>"""
from PIL import Image, ImageDraw, ImageFont
CO_GAME = {"kim_giao":1.2,"kim_kiem":1.15,"moc_cung":1.22,"moc_gay":1.18,"thuy_truong":1.15,"thuy_quat":1.17,"hoa_tieu4":1.05,"tho_dan_nam":0.95}
NV9 = 'gen_ai/ket_qua/nv9/'
# (hệ, màu, [(phái, K, nam, nữ)]) ; nhân vật = ('game', tên) hoặc ('moi', tệp, tỉ lệ)
HE = [
 ('KIM',(235,200,90),[('Giáo','Bách Điểm',('game','kim_giao'),('moi','Kim_nu_giao',1.12)),
                      ('Kiếm','Kim Quang',('moi','Kim_nam_kiem',1.03),('game','kim_kiem'))]),
 ('MỘC',(120,210,110),[('Cung','Phá Lâm',('game','moc_cung'),('moi','Moc_nu_cung',1.05)),
                      ('Gậy','Mộc Linh',('moi','Moc_nam_gay',1.0),('game','moc_gay'))]),
 ('THỦY',(110,180,240),[('Trượng','Thủy Lao',('game','thuy_truong'),('moi','Thuy_nu_truong',1.03)),
                      ('Quạt','Băng Phong Toàn',('moi','Thuy_nam_quat',1.1),('game','thuy_quat'))]),
 ('HỎA',(240,120,70),[('Đại Đao','Hỏa Long',('game','hoa_dai_dao'),('moi','Hoa_nu_dai_dao_v2',1.0)),
                      ('Phi Tiêu','Bánh Lửa',('moi','Hoa_nam_tieu4',0.86),('game','hoa_tieu4'))]),
 ('THỔ',(220,170,90),[('Rìu','Khai Sơn Phủ',('game','tho_riu'),('moi','Tho_nu_riu',1.0)),
                      ('Đàn','Thiên Âm Phá',('game','tho_dan_nam'),('game','tho_dan_nu'))]),
]
S = 3; CW = 300; CH = 330; NEN = (34, 38, 44, 255)
def hinh(nv):
    if nv[0] == 'game':
        im = Image.open('nhan_vat/%s_di_chuyen.png' % nv[1]).convert('RGBA')
        o = im.height // 9; c = im.crop((0, o, o, 2 * o)); co = CO_GAME.get(nv[1], 1.0)
        chan = (o / 2, 89)
    else:
        c = Image.open(NV9 + nv[1] + '_south.png').convert('RGBA'); co = nv[2]
        b = c.getbbox(); chan = (c.width / 2, b[3] - 1)
    k = S * co
    r = c.resize((round(c.width * k), round(c.height * k)), Image.NEAREST)
    return r, (chan[0] * k, chan[1] * k)
F = lambda n: ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', n)
f1, f2, f3 = F(30), F(20), F(16)
W = 140 + 4 * CW + 30; H = 70 + 5 * (CH + 50)
o = Image.new('RGBA', (W, H), NEN); d = ImageDraw.Draw(o)
d.text((W // 2, 30), 'TIÊN KIẾM HD — 10 PHÁI, MỖI PHÁI NAM & NỮ', font=F(32), fill='white', anchor='mm')
for r, (he, mau, phai) in enumerate(HE):
    y0 = 70 + r * (CH + 50)
    d.rounded_rectangle((10, y0, W - 10, y0 + CH + 40), 14, fill=(46, 52, 60, 255), outline=mau, width=3)
    d.text((75, y0 + (CH + 40) // 2), he, font=f1, fill=mau, anchor='mm')
    for p, (ten, k, nam, nu) in enumerate(phai):
        x0 = 140 + p * 2 * CW
        d.text((x0 + CW, y0 + 20), 'Phái %s  ·  K: %s' % (ten, k), font=f2, fill=mau, anchor='mm')
        if p == 1: d.line((x0 - 4, y0 + 10, x0 - 4, y0 + CH + 30), fill=(90, 98, 110, 255), width=2)
        for g, nv in enumerate((nam, nu)):
            im, (cx, cy) = hinh(nv)
            bx = x0 + g * CW + CW // 2; by = y0 + CH - 10
            d.ellipse((bx - 40, by - 8, bx + 40, by + 8), fill=(30, 34, 40, 255))
            o.alpha_composite(im, (int(bx - cx), int(by - cy)))
            nhan = ('Nam' if g == 0 else 'Nữ') + ('  (mới)' if nv[0] == 'moi' else '')
            d.text((bx, by + 22), nhan, font=f3, fill=(235, 235, 235) if nv[0] == 'game' else (255, 225, 120), anchor='mm')
o.convert('RGB').save('gen_ai/ket_qua/tong_hop/10_phai_nam_nu.png'); print(o.size)
