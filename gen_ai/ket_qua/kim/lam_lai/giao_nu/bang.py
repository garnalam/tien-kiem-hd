# Bảng phác làm lại 5 chiêu giáo nữ. python .../bang.py soi abc [1,2] -> xem các bản; python .../bang.py -> bảng gửi
import sys, os
from PIL import Image, ImageDraw, ImageFont
R = 'gen_ai/ket_qua/kim/lam_lai/giao_nu/'; K = 14; PW, PH = 560, 363; CW = 400
f = lambda z, b=0: ImageFont.truetype('C:/Windows/Fonts/segoeui%s.ttf' % ('b' if b else ''), z)
if sys.argv[1:2] == ['soi']:
    S = sys.argv[3].split(',') if len(sys.argv) > 3 else ['1', '2']; H = sys.argv[2]; V = Image.new('RGB', (3 * 640, len(H) * len(S) * 430)); d = ImageDraw.Draw(V)
    for i, h in enumerate(H):
        for m, s in enumerate(S):
            for j in range(3):
                p = f'{R}{h}{j + 1}_{s}_0.png'; y = (i * len(S) + m) * 430
                if os.path.exists(p): V.paste(Image.open(p).convert('RGB').resize((640, 430), 0), (j * 640, y)); d.text((j * 640 + 4, y + 4), f'{h}{j + 1}_{s}', font=f(20, 1), fill=(255, 0, 0))
    V.save(R + f'soi_{H}.png'); sys.exit()
CHON = dict(a1='2', a2='1', a3='3', b1='3', b2='4', b3='1', c1='4', c2='3', c3='1', d1='4', d2='4', d3='4', e1='1', e2='1', e3='1')
CHON.update(dict(v.split(':') for v in sys.argv[1:]))
Y = [('1. Long Thương Xuyên Vân: cánh hạc vượt đầu địch', .5, 'a', ('Chống thương bật người, cánh hạc mở ra', 'Bay qua đầu địch, né luôn nhát chém', 'Đáp sau lưng, đâm ngược một nhát'), 'Thế thương: chống cán bật người, lộn qua, hồi thương đâm lưng. Vừa né vừa đánh.', 'Lấy từ truyện: con hạc đánh sói. Đã soát: chiêu duy nhất có chim trong cả bộ.'),
     ('2. Bách Điểm Thương Ảnh: sáu nhát vẽ bông tuyết', .5, 'b', ('Đâm liên tiếp, mỗi nhát vẽ một cánh tuyết', 'Đủ sáu cánh, bông tuyết bạc chặn địch', 'Đâm xuyên tâm, trăm kim bạc bay theo'), 'Thế thương: sáu nhát đâm nhanh theo sáu hướng, nhát bảy lao người xuyên giữa.', 'Lấy từ truyện: ba mùa đông trên Tuyết Lĩnh. Đã soát: chưa ai dùng bông tuyết.'),
     ('3. Kim Chung Hồi Thương: chuông vàng hộ thân', .5, 'c', ('Dộng cán, chuông vàng trùm quanh người', 'Địch chém trúng, chuông ngân đẩy bật ra', 'Chuông bung thành cánh, cô đâm trả'), 'Thế thương: thủ rồi phản đòn. Bị chém càng nhiều, nhát đâm trả càng mạnh.', 'Hình mới: chuông báo động ở trạm gác của cô (truyện sẽ thêm). Đã soát: rìu nam có trống đồng, đây là chuông để đỡ đòn.'),
     ('4. Bạch Hồng Kinh Thiên: cầu vồng trắng', .5, 'd', ('Luồn cán dưới chân, bẩy địch lên', 'Quăng địch qua đầu theo vòng cầu vồng', 'Trượt theo cầu vồng, đâm lúc địch rơi'), 'Thế thương: lấy cán làm đòn bẩy, mượn sức địch mà quăng, rồi đuổi theo đâm.', 'Bỏ ý cũ bổ từ trời xuống vì nhiều người đã có. Đã soát: rìu nữ có đá năm màu, chưa ai có cầu vồng.'),
     ('5. Bạch Hổ Phá Thiên: hổ trắng đỉnh Tuyết Lĩnh', .5, 'e', ('Hạ thấp người rình, hổ trắng hiện sau lưng', 'Mỗi nhát quét là năm vuốt hổ xé gió', 'Người và hổ cùng vồ tới, thương là nanh'), 'Thế thương: rình thấp, quét ba nhát dồn, rồi phóng cả người vồ một cú.', 'Hổ trắng là linh thú của hệ Kim. Thay phượng vàng vì đao nữ đã có phượng lửa.')]
W = CW + 3 * PW + 5 * K; RH = 50 + PH + 34 + 62 + 14; V = Image.new('RGB', (W, 96 + 5 * RH), (18, 17, 24)); d = ImageDraw.Draw(V)
d.text((K, 6), 'Giáo nữ Bạch Nhạn (hệ Kim): làm lại 5 chiêu', font=f(38, 1), fill=(255, 214, 110)); d.text((K, 58), 'Vẽ trên bản đồ thật, đúng hình nhân vật trong game. Đây là phác từng khoảnh khắc, chưa phải hoạt ảnh.', font=f(21), fill=(205, 200, 190))
for i, (t, q, h_, C, L, L2) in enumerate(Y):
    y = 96 + i * RH; d.text((K, y + 4), t, font=f(30, 1), fill=(255, 222, 130)); g = Image.open(f'gen_ai/tong_hop/giao_nu_chieu{i + 1}.gif'); g.seek(int(g.n_frames * q)); w, h = g.size; g = g.convert('RGB').crop((0, 0, int(w * .44), h)); k = min(CW / g.width, PH / g.height); g = g.resize((int(g.width * k), int(g.height * k)), Image.LANCZOS)
    d.rectangle((K, y + 50, K + CW - 1, y + 50 + PH - 1), fill=(64, 78, 60)); V.paste(g, (K + (CW - g.width) // 2, y + 50 + (PH - g.height) // 2)); d.rectangle((K, y + 50, K + 88, y + 82), fill=(18, 17, 24)); d.text((K + 8, y + 51), 'Bản cũ', font=f(21, 1), fill=(230, 150, 140))
    for j in range(3):
        p = f'{h_}{j + 1}'; x = 2 * K + CW + j * (PW + K); V.paste(Image.open(f'{R}{p}_{CHON[p]}_0.png').convert('RGB').crop((0, 0, 256, 166)).resize((PW, PH), Image.NEAREST), (x, y + 50)); assert f(21).getlength(C[j]) <= PW, C[j]; d.text((x, y + 50 + PH + 3), C[j], font=f(21), fill=(240, 236, 226))
    d.text((2 * K + CW, y + 50 + PH + 35), L, font=f(21, 1), fill=(255, 214, 150)); d.text((2 * K + CW, y + 50 + PH + 63), L2, font=f(21, 1), fill=(150, 214, 190))
V.save('gen_ai/tong_hop/giao_nu_lam_lai_phac.png'); print(V.size)
