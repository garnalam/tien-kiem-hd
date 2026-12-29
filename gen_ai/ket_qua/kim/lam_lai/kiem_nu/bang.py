# Bảng phác làm lại 5 chiêu kiếm nữ. python .../bang.py soi -> xem hết 2 bản mỗi cảnh; python .../bang.py -> bảng gửi
import sys, os
from PIL import Image, ImageDraw, ImageFont
R = 'gen_ai/ket_qua/kim/lam_lai/kiem_nu/'; K = 14; PW, PH = 560, 363; CW = 400
f = lambda z, b=0: ImageFont.truetype('C:/Windows/Fonts/segoeui%s.ttf' % ('b' if b else ''), z)
if sys.argv[1:2] == ['soi']:
    S = sys.argv[3].split(',') if len(sys.argv) > 3 else ['1', '2']; H = sys.argv[2]; V = Image.new('RGB', (3 * 640, len(H) * len(S) * 430)); d = ImageDraw.Draw(V)
    for i, h in enumerate(H):
        for m, s in enumerate(S):
            for j in range(3):
                p = f'{R}{h}{j + 1}_{s}_0.png'; y = (i * len(S) + m) * 430
                if os.path.exists(p): V.paste(Image.open(p).convert('RGB').resize((640, 430), 0), (j * 640, y)); d.text((j * 640 + 4, y + 4), f'{h}{j + 1}_{s}', font=f(20, 1), fill=(255, 0, 0))
    V.save(R + f'soi_{H}.png'); sys.exit()
CHON = dict(a1='2', a2='2', a3='4', b1='2', b2='2', b3='2', c1='4', c2='4', c3='4', d1='7', d2='6', d3='4', e1='4', e2='1', e3='2')
Y = [('1. Kim Quang Nhất Thiểm: én liệng ba vòng', .5, 'a', ('Lướt sát đất, vệt sáng xẻ đôi như đuôi én', 'Lộn ngược giữa không, quay lại cắt tiếp', 'Các vết cắt chập lại thành én sáng khổng lồ'), 'Đường kiếm: đâm lướt, hất lên, lộn người chém ngược, bổ nhào cắt chéo.', 'Khác nam: anh lướt một đường thẳng, cô bay vòng và đổi hướng ba lần.'),
     ('2. Mai Hoa Kiếm Vũ: bão cánh mai đỏ quanh người', .5, 'b', ('Múa kiếm, dải cánh mai chạy theo mũi kiếm', 'Năm nhát mở ra thành đóa mai, cô là nhụy', 'Nhát cuối thả cả dòng cánh hoa cuốn địch đi'), 'Đường kiếm: quét thấp, gạt đỡ, xoay cổ tay, hất cao, chém thả.', 'Khác nam: anh có cây mai trắng, cô không có cây, cánh đỏ vừa che vừa cắt.'),
     ('3. Kiếm Khí Trảm: trượt trên băng, nhường rồi chém chéo', .5, 'c', ('Mặt băng mỏng hiện ra, cô trượt lùi né đòn', 'Lướt qua đầu địch, băng nứt dưới chân nó', 'Hai nhát chéo chữ X, mặt băng vỡ tung'), 'Đường kiếm: trượt né, bật qua đầu, chém xuống, chém chéo lên.', 'Lấy từ truyện: cô tập kiếm trên Băng Hồ; đây là chiêu cho kẻ to hơn mình.'),
     ('4. Ngự Kiếm Phi Tiên: kiếm buộc dải lụa', .5, 'd', ('Phóng kiếm đi, dải lụa nối từ tay tới chuôi', 'Chạy vòng, lái kiếm quấn quanh địch', 'Bắt lại kiếm, giật lụa bung như nan quạt'), 'Đường kiếm: phóng, lái vòng, chụp lại chuôi, giật, chém mở quạt.', 'Khác nam: anh đứng trên kiếm mà lướt, cô thả kiếm ra rồi kéo về.'),
     ('5. Vạn Kiếm Quy Tông: chạy trên đóa sen bằng kiếm', .55, 'e', ('Kiếm mọc từ đất quanh địch thành nụ sen', 'Sen nở, cô chạy trên mũi kiếm, chạm là chém', 'Đáp xuống, cả đóa sen bung thành vạn kiếm'), 'Đường kiếm: dựng kiếm, nhảy từng mũi kiếm chém xuống, đâm chốt giữa sen.', 'Đúng truyện đã duyệt: đóa sen bằng kiếm mọc từ đất lên.')]
W = CW + 3 * PW + 5 * K; RH = 50 + PH + 34 + 62 + 14; V = Image.new('RGB', (W, 96 + 5 * RH), (18, 17, 24)); d = ImageDraw.Draw(V)
d.text((K, 6), 'Kiếm nữ Yến Sương (hệ Kim): làm lại 5 chiêu', font=f(38, 1), fill=(255, 214, 110)); d.text((K, 58), 'Vẽ trên bản đồ thật, đúng hình nhân vật trong game. Đây là phác từng khoảnh khắc, chưa phải hoạt ảnh.', font=f(21), fill=(205, 200, 190))
for i, (t, q, h_, C, L, L2) in enumerate(Y):
    y = 96 + i * RH; d.text((K, y + 4), t, font=f(30, 1), fill=(255, 222, 130)); g = Image.open(f'gen_ai/tong_hop/kiem_nu_chieu{i + 1}.gif'); g.seek(int(g.n_frames * q)); w, h = g.size; g = g.convert('RGB').crop((0, 0, int(w * .44), h)); k = min(CW / g.width, PH / g.height); g = g.resize((int(g.width * k), int(g.height * k)), Image.LANCZOS)
    d.rectangle((K, y + 50, K + CW - 1, y + 50 + PH - 1), fill=(64, 78, 60)); V.paste(g, (K + (CW - g.width) // 2, y + 50 + (PH - g.height) // 2)); d.rectangle((K, y + 50, K + 88, y + 82), fill=(18, 17, 24)); d.text((K + 8, y + 51), 'Bản cũ', font=f(21, 1), fill=(230, 150, 140))
    for j in range(3):
        p = f'{h_}{j + 1}'; x = 2 * K + CW + j * (PW + K); V.paste(Image.open(f'{R}{p}_{CHON[p]}_0.png').convert('RGB').crop((0, 0, 256, 166)).resize((PW, PH), Image.NEAREST), (x, y + 50)); assert f(21).getlength(C[j]) <= PW, C[j]; d.text((x, y + 50 + PH + 3), C[j], font=f(21), fill=(240, 236, 226))
    d.text((2 * K + CW, y + 50 + PH + 35), L, font=f(21, 1), fill=(255, 214, 150)); d.text((2 * K + CW, y + 50 + PH + 63), L2, font=f(21, 1), fill=(150, 214, 190))
V.save('gen_ai/tong_hop/kiem_nu_lam_lai_phac.png'); print(V.size)
