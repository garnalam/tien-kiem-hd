"""5 anh dong tong hop theo he (di bo: truoc / ngang / sau), moi he 2 phai x nam / nu, vu khi moi nhat.
   Kim / Moc lay ban ve lai (gen_ai/ve_lai/<ten>/di_chuyen.png), he khac lay nhan_vat/<ten>_di_chuyen.png.
   Ra gen_ai/tong_hop/<he>_di.gif + <he>.png (khung dau).  python tools/anh_tong_he.py"""
import os
from PIL import Image, ImageDraw, ImageFont

HE = [('kim', 'Kim', [('kim_kiem', 'Kim kiếm nữ'), ('kim_kiem_nam', 'Kim kiếm nam'), ('kim_giao', 'Kim giáo nam'), ('kim_giao_nu', 'Kim giáo nữ')]),
      ('moc', 'Mộc', [('moc_cung', 'Mộc cung nam'), ('moc_cung_nu', 'Mộc cung nữ'), ('moc_gay', 'Mộc côn nữ'), ('moc_gay_nam', 'Mộc côn nam')]),
      ('thuy', 'Thủy', [('thuy_truong', 'Thủy trượng nam'), ('thuy_truong_nu', 'Thủy trượng nữ'), ('thuy_quat', 'Thủy quạt nữ'), ('thuy_quat_nam', 'Thủy quạt nam')]),
      ('hoa', 'Hỏa', [('hoa_dai_dao', 'Hỏa đại đao nam'), ('hoa_dai_dao_nu', 'Hỏa đại đao nữ'), ('hoa_tieu4', 'Hỏa phi tiêu nữ'), ('hoa_tieu4_nam', 'Hỏa phi tiêu nam')]),
      ('tho', 'Thổ', [('tho_riu', 'Thổ rìu nam'), ('tho_riu_nu', 'Thổ rìu nữ'), ('tho_dan_nam', 'Thổ đàn nam'), ('tho_dan_nu', 'Thổ đàn nữ')])]
HU = ['north', 'south', 'west']; XEM = ['south', 'west', 'north']
Z = 2; CW = 240; CH = 300; Y0 = 50; DAY = 270      # day = duong chan trong o
F = lambda n, b=True: ImageFont.truetype('C:/Windows/Fonts/arial%s.ttf' % ('bd' if b else ''), n)


# co nguoi trong game (nhan_vat/nhan_vat.gd CO_NGUOI); ban ve lai Kim / Moc do o co 1.0
CO = {"thuy_truong": 1.15, "thuy_quat": 1.17, "hoa_tieu4": 1.05, "tho_dan_nam": 0.95, "thuy_truong_nu": 0.96,
      "thuy_quat_nam": 1.04, "hoa_tieu4_nam": 0.85, "tho_riu_nu": 1.08}


def tai(ten):
    p = f'gen_ai/ve_lai/{ten}/di_chuyen.png'
    D = Image.open(p if os.path.exists(p) else f'nhan_vat/{ten}_di_chuyen.png').convert('RGBA'); O = D.width // 16
    kh = {h: [D.crop((i * O, (3 + HU.index(h)) * O, (i + 1) * O, (4 + HU.index(h)) * O)) for i in range(16)] for h in XEM}
    k = Z * CO.get(ten, 1.0); O2 = round(O * k)
    kh = {h: [f.resize((O2, O2), Image.NEAREST) for f in v] for h, v in kh.items()}
    chan = max(f.getbbox()[3] for f in kh['south'] if f.getbbox())  # day chan theo hinh truoc
    return kh, O2, chan


for ma, ten_he, ds in HE:
    nv = [(tai(t), nhan) for t, nhan in ds]
    W = 6 * CW + 70; H = Y0 + 2 * CH + 8; anh = []
    for i in range(16):
        o = Image.new('RGBA', (W, H), (214, 208, 192, 255)); d = ImageDraw.Draw(o)
        d.text((12, 8), f'Hệ {ten_he}  –  đi bộ: trước · ngang · sau', font=F(28), fill=(90, 20, 10))
        d.line((3 * CW, Y0, 3 * CW, H - 4), fill=(170, 160, 145), width=2)
        for k, ((kh, O, chan), nhan) in enumerate(nv):
            x0 = (k % 2) * 3 * CW; y0 = Y0 + (k // 2) * CH
            d.text((x0 + 10, y0 + 4), nhan, font=F(18, False), fill=(150, 0, 0))
            for c, h in enumerate(XEM):
                o.alpha_composite(kh[h][i], (x0 + c * CW + (CW - O) // 2, y0 + DAY - chan))
        anh.append(o.convert('RGB'))
    anh[0].save(f'gen_ai/tong_hop/{ma}.png')
    anh[0].save(f'gen_ai/tong_hop/{ma}_di.gif', save_all=True, append_images=anh[1:], duration=80, loop=0)
    print(ma, anh[0].size)
