"""Bảng mẫu hình nhân rơm, giáp trống cho map Tháp Thiết Vệ: đúng cỡ trong game, đứng cạnh nhân vật.  py -X utf8 gen_ai/ban_do/kim/thap_thiet_ve/bang_mau_quai.py"""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, 'tools'); from quai_vach_day_leo import thu
Q = 'gen_ai/ban_do/kim/thap_thiet_ve/'; K = 4; F = lambda n: ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', n)
W = Image.new('RGB', (4 * 380 + 330, 980), (168, 162, 172)); D = ImageDraw.Draw(W)
nv = Image.open('nhan_vat/di_chuyen.png').convert('RGBA'); h = nv.height; print(nv.size)
N = nv.crop((0, 0, 72, 72)); b = N.getbbox(); N = N.crop(b); print('nguoi', N.size)
for r, (t, ten, k) in enumerate((('hinh_nhan', 'HÌNH NHÂN RƠM, tầng 1 (nhích tới, xoay người quất tay gỗ)', .52), ('giap_trong', 'GIÁP TRỐNG, tầng 2 (cả hàng cùng đâm thương); trùm tầng 3 là bộ này to gấp đôi', .52))):
    y0 = 90 + r * 480; D.text((26, y0 - 70), ten, font=F(38), fill=(38, 22, 52)); day = y0 + 300; D.rectangle((0, day - 14, W.width, day + 40), fill=(132, 126, 138))
    n = N.resize((N.width * K, N.height * K), 0); W.paste(n, (165 - n.width // 2, day - n.height + 8), n); D.text((90, day + 46), 'nhân vật', font=F(26), fill=(38, 22, 52))
    for i in range(4):
        a = np.array(Image.open(f'{Q}quai/{t}_{i + 1}.png').convert('RGBA')); a[a[..., 3] < 128] = 0; y = np.nonzero(a[..., 3].any(1))[0].max(); q = thu(a, k, 96, 72, (64, y), (48, 67)).resize((96 * K, 72 * K), 0); cx = 330 + 380 * i + 190; print(t, i + 1, q.getbbox()); W.paste(q, (cx - 48 * K, day - 67 * K + 8), q); D.text((cx - 40, day + 42), f'Mẫu {i + 1}', font=F(32), fill=(120, 24, 16))
W.save(Q + 'chon_quai.png')
