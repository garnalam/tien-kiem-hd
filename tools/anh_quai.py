"""Ảnh giới thiệu quái của 6 map có quái: mỗi vùng một tấm, cắt đúng khung hình đang dùng trong game.  py -X utf8 tools/anh_quai.py -> gen_ai/quai/"""
import re, os
from PIL import Image, ImageDraw, ImageFont
R = 'gen_ai/quai/'; os.makedirs(R, exist_ok=True); s = open('chien_dau/quai.gd', encoding='utf8').read()
F = lambda c, b=False: ImageFont.truetype('C:/Windows/Fonts/segoeui' + ('b' if b else '') + '.ttf', c)
MAP = [('1_kim', 'Vùng Kim', 'Đồng Tuyết Trắng', 'kim/dong_tuyet/dong_tuyet', (196, 150, 58)), ('2_moc', 'Vùng Mộc', 'Rừng Tro', 'moc/rung_tro/rung_tro', (86, 160, 96)), ('3_thuy', 'Vùng Thủy', 'Bãi San Hô', 'thuy/bai_san_ho/bai_san_ho', (70, 150, 205)),
       ('4_hoa', 'Vùng Hỏa', 'Hoàng Sa', 'hoa/hoang_sa/hoang_sa', (214, 90, 56)), ('5_tho', 'Vùng Thổ', 'Đồng Cỏ Chăn Thả', 'tho/dong_co/dong_co', (166, 130, 78)), ('6_hac_vuc', 'Hắc Vực', 'Đầm Độc', 'hac_vuc/dam_doc/dam_doc', (140, 104, 190))]
TEN = dict(soi='Sói tuyết', quy='Quỷ nhỏ', yeu_moc='Yêu Mộc', yeu_moc_nho='Yêu Mộc nhỏ', nhong_den='Kỳ nhông đen', cua_da='Cua đá', bo_cap='Bọ cạp', cuop='Cướp sa mạc', soi_co='Sói đồng cỏ', bo_hoang='Bò hoang', thiem_yeu='Thiềm Yêu', thiem_vuong='Thiềm Vương', ran_nuoc='Rắn nước')
def loai(k):
    t = re.search(r'\t"' + k + r'": \{(.*?)\},\n(?=\t["#]|\})', s, re.S).group(1); ds = lambda n: [int(v) for v in m.group(1).split(',')] if (m := re.search(r'\b' + n + r' = \[([^\]]*)\]', t)) else None; so = lambda n: float(re.search(r'\b' + n + r' = ([\d.]+)', t).group(1))
    im = Image.open('chien_dau/' + re.search(r'anh = "(\w+)"', t).group(1) + '.png').convert('RGBA'); w, h = im.width // int(so('cot')), im.height // int(so('so_hang')); y = int(so('hang')) * h; o = lambda i: im.crop((i * w, y, i * w + w, y + h))
    da = ds('danh'); tr = int(so('trung')); di = ds('phi') or ds('chay'); ng = ds('nga') or ds('luc'); return [o(ds('dung')[0]), o(di[2]), o(14 if k == 'thiem_vuong' else da[tr]), o(ng[-1]) if ng and k != 'cuop' else o(int(so('dau')))], [so('mau'), so('sat'), so('toc')], bool(ng and k != 'cuop')
for tep, vung, ten, canh, mau in MAP:
    t = re.search(r'^tha_loai = .*$', open(f'canh/{canh}.tscn', encoding='utf8').read(), re.M).group(0); L = re.findall(r'"(\w+)"', t); ks = list(dict.fromkeys(L)); W = 1600; hs = []
    data = {k: loai(k) for k in ks}
    for k in ks: hs.append(max(max((i.getbbox()[3] - i.getbbox()[1]) for i in data[k][0]) * 3 + 120, 300))
    o = Image.new('RGB', (W, 110 + sum(hs) + 20), (44, 46, 56)); d = ImageDraw.Draw(o); d.rectangle((0, 0, W, 90), fill=(30, 31, 39)); d.rectangle((0, 86, W, 90), fill=mau); d.text((36, 18), f'{vung}: {ten}', font=F(38, True), fill=(245, 238, 224)); y = 110
    for k, h in zip(ks, hs):
        ims, (m_, sa, to), co_nga = data[k]; d.rounded_rectangle((20, y, W - 20, y + h - 14), 14, fill=(66, 69, 82)); d.text((44, y + 22), TEN[k], font=F(30, True), fill=(255, 226, 150))
        for j, c in enumerate((f'Số con trên map: {L.count(k)}', f'Máu {m_:.0f}', f'Sát thương {sa:.0f}', f'Tốc độ {to:g}')): d.text((44, y + 72 + j * 32), c, font=F(21), fill=(226, 224, 230))
        cat = [i.crop(i.getbbox()) for i in ims]; tl = min(3, (W - 330 - 20 - 5 * 14) // max(1, sum(i.width for i in cat))); tl = max(tl, 1); tl_ = tl; w = (W - 350) / 4; tong = sum(i.width * tl for i in cat); khe = (W - 350 - tong) / 4; x = 320 + khe / 2
        for i, nh in zip(cat, ('Đứng', 'Di chuyển', 'Ra đòn', 'Ngã' if co_nga else 'Trúng đòn')):
            b = i.resize((i.width * tl, i.height * tl), Image.NEAREST); o.paste(b, (round(x), y + h - 60 - b.height), b); d.text((x + b.width / 2, y + h - 38), nh, font=F(19), fill=(205, 203, 214), anchor='mm'); x += b.width + khe
        y += h
    o.save(R + tep + '.png'); print(tep, o.size, {k: L.count(k) for k in ks})
