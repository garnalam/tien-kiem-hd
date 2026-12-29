# Bảng phác làm lại 5 chiêu giáo nam. python .../bang.py soi -> xem hết 2 bản mỗi cảnh; python .../bang.py -> bảng gửi
import sys, os
from PIL import Image, ImageDraw, ImageFont
R = 'gen_ai/ket_qua/kim/lam_lai/giao_nam/'; K = 14; PW, PH = 560, 363; CW = 400
f = lambda z, b=0: ImageFont.truetype('C:/Windows/Fonts/segoeui%s.ttf' % ('b' if b else ''), z)
if sys.argv[1:2] == ['soi']:
    S = sys.argv[3].split(',') if len(sys.argv) > 3 else ['1', '2']; H = sys.argv[2]; V = Image.new('RGB', (3 * 640, len(H) * len(S) * 430)); d = ImageDraw.Draw(V)
    for i, h in enumerate(H):
        for m, s in enumerate(S):
            for j in range(3):
                p = f'{R}{h}{j + 1}_{s}_0.png'; y = (i * len(S) + m) * 430
                if os.path.exists(p): V.paste(Image.open(p).convert('RGB').resize((640, 430), 0), (j * 640, y)); d.text((j * 640 + 4, y + 4), f'{h}{j + 1}_{s}', font=f(20, 1), fill=(255, 0, 0))
    V.save(R + f'soi_{H}.png'); sys.exit()
CHON = dict(a1='2', a2='4', a3='8', b1='2', b2='2', b3='1', c1='2', c2='2', c3='1', d1='1', d2='2', d3='2', e1='1', e2='2', e3='1')
Y = [('1. Long Thương Xuyên Vân: một nhát dài hết sân', .5, 'a', ('Ép nhẹ lưỡi đao địch sang một bên', 'Lao người đâm: mũi thương sáng xé gió', 'Đâm thủng vòng mây, mũi sáng hất địch đi'), 'Thế thương: ngăn, ép, đâm. Cả chiêu chỉ một nhát đâm, nhanh và dài.', 'Lấy từ truyện: tám năm anh chỉ được dạy một thế, mỗi ngày đâm một nghìn lần.'),
     ('2. Bách Điểm Thương Ảnh: giữ hàng, cùng tiến', .5, 'b', ('Dộng cán: hai bên mọc lên một hàng thương', 'Cả hàng hạ mũi, bước tới, đâm cùng lúc', 'Hàng thứ ba đâm dồn, trăm mũi như mưa'), 'Thế thương: dộng cán, đâm đều ba nhịp, mỗi nhịp tiến một bước, đẩy lùi địch.', 'Lấy từ truyện: anh lớn lên trong hàng lính. Chỉ có thương, không có người bóng.'),
     ('3. Phi Long Hồi Thương: giả thua, quay lại đâm', .5, 'c', ('Kéo thương bỏ chạy, nhử địch đuổi theo', 'Quay phắt lại, tua đỏ xòe ra che mắt địch', 'Mũi thương chui ra từ tua đỏ, hất địch lên'), 'Thế thương: Hồi Mã Thương, tuyệt kỹ thương có thật. Địch càng đuổi nhanh càng đau.', 'Đổi so với bản cũ: không ném thương đi nữa, vì kiếm nữ đã phóng kiếm rồi kéo về.'),
     ('4. Thiên Thương Trụy: giơ thương hứng sét', .5, 'd', ('Bật qua nhát quét, giơ thương hứng sét', 'Cưỡi tia sét lao đầu xuống', 'Cắm thương, sét rẽ nhánh khắp mặt sân'), 'Thế thương: chống cán bật người, lộn ngược, đâm cắm xuống, quét rút thương lên.', 'Sét chưa nhân vật nào dùng làm hình chính trong 5 chiêu.'),
     ('5. Kim Long Phá Thiên: hàng đuốc hóa rồng vàng', .5, 'e', ('Vung thương thắp một hàng đuốc trên không', 'Hàng đuốc tỉnh dậy thành rồng, quấn quanh anh', 'Anh lao trong đầu rồng, thương là chiếc nanh'), 'Thế thương: múa vòng trên đầu, đâm lao, hất, rồi xông thẳng cùng con rồng.', 'Lấy từ truyện: đuốc trên tường thành nhìn từ xa như con rồng vàng nằm trên núi.')]
W = CW + 3 * PW + 5 * K; RH = 50 + PH + 34 + 62 + 14; V = Image.new('RGB', (W, 96 + 5 * RH), (18, 17, 24)); d = ImageDraw.Draw(V)
d.text((K, 6), 'Giáo nam Hàn Liệt (hệ Kim): làm lại 5 chiêu', font=f(38, 1), fill=(255, 214, 110)); d.text((K, 58), 'Vẽ trên bản đồ thật, đúng hình nhân vật trong game. Đây là phác từng khoảnh khắc, chưa phải hoạt ảnh.', font=f(21), fill=(205, 200, 190))
for i, (t, q, h_, C, L, L2) in enumerate(Y):
    y = 96 + i * RH; d.text((K, y + 4), t, font=f(30, 1), fill=(255, 222, 130)); g = Image.open(f'gen_ai/tong_hop/giao_nam_chieu{i + 1}.gif'); g.seek(int(g.n_frames * q)); w, h = g.size; g = g.convert('RGB').crop((0, 0, int(w * .44), h)); k = min(CW / g.width, PH / g.height); g = g.resize((int(g.width * k), int(g.height * k)), Image.LANCZOS)
    d.rectangle((K, y + 50, K + CW - 1, y + 50 + PH - 1), fill=(64, 78, 60)); V.paste(g, (K + (CW - g.width) // 2, y + 50 + (PH - g.height) // 2)); d.rectangle((K, y + 50, K + 88, y + 82), fill=(18, 17, 24)); d.text((K + 8, y + 51), 'Bản cũ', font=f(21, 1), fill=(230, 150, 140))
    for j in range(3):
        p = f'{h_}{j + 1}'; x = 2 * K + CW + j * (PW + K); V.paste(Image.open(f'{R}{p}_{CHON[p]}_0.png').convert('RGB').crop((0, 0, 256, 166)).resize((PW, PH), Image.NEAREST), (x, y + 50)); assert f(21).getlength(C[j]) <= PW, C[j]; d.text((x, y + 50 + PH + 3), C[j], font=f(21), fill=(240, 236, 226))
    d.text((2 * K + CW, y + 50 + PH + 35), L, font=f(21, 1), fill=(255, 214, 150)); d.text((2 * K + CW, y + 50 + PH + 63), L2, font=f(21, 1), fill=(150, 214, 190))
V.save('gen_ai/tong_hop/giao_nam_lam_lai_phac.png'); print(V.size)
