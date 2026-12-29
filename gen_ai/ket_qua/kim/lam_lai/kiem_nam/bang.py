# Bảng phác làm lại 5 chiêu kiếm nam: cột đầu là bản cũ đang trong game. python gen_ai/ket_qua/kim/lam_lai/kiem_nam/bang.py
from PIL import Image, ImageDraw, ImageFont
R = 'gen_ai/ket_qua/kim/lam_lai/kiem_nam/'; K = 14; PW, PH = 560, 363; CW = 400
f = lambda z, b=0: ImageFont.truetype('C:/Windows/Fonts/segoeui%s.ttf' % ('b' if b else ''), z)
Y = [('1. Kim Quang Nhất Thiểm: sáng trước, đứt sau', .6, ('a1_1', 'a2_2', 'a3_1'), ('Ánh sáng cả sân bị hút vào lưỡi kiếm', 'Lướt xuyên qua địch, để lại một đường sáng dài', 'Nửa nhịp sau đường sáng mới bùng ra'), 'Địch thoát bằng cách: thấy đường sáng thì nhảy khỏi nó trước khi bùng.'),
     ('2. Mai Hoa Kiếm Vũ: đâm tới đâu, mai nở tới đó', .6, ('b1_3', 'b2_3', 'b3_1'), ('Cành mai vàng mọc theo mũi kiếm, nở hoa', 'Năm nhát đâm liền, cành mai vây quanh địch', 'Nhát cuối: đóa mai khổng lồ nở, bão cánh hoa'), 'Địch thoát bằng cách: lùi ra trước khi cành mai khép vòng.'),
     ('3. Kiếm Khí Trảm: kéo kiếm tóe lửa, hất ngược lên trời', .5, ('c1_3', 'c2_1', 'c3_2'), ('Vừa chạy vừa kéo lê kiếm, lửa kim loại phun', 'Hất ngược lên, sóng kiếm cao gấp ba người', 'Sóng đẩy địch lùi, anh chạy theo sau đánh tiếp'), 'Địch thoát bằng cách: né sang bên, sóng chỉ đi thẳng.'),
     ('4. Ngự Kiếm Phi Tiên: cưỡi kiếm lướt trên dòng ánh sáng', .35, ('d1_1', 'd2_1', 'd3_1'), ('Nhảy lên kiếm, dòng sáng cuộn dưới chân', 'Lượn một vòng quanh địch, gió kiếm phóng vào', 'Lao xuyên qua, dòng sáng vỡ như sóng'), 'Địch thoát bằng cách: đánh trúng anh lúc đang lượn thì anh rơi khỏi kiếm.'),
     ('5. Vạn Kiếm Quy Tông: những người thầy đã khuất cùng ra kiếm', .55, ('e1_3', 'e2_3', 'e3_3'), ('Bóng các kiếm sĩ xưa hiện ra, mỗi người một kiếm', 'Từng người lao vào chém một nhát rồi hóa kiếm', 'Mọi thanh kiếm ghép thành cự kiếm giáng xuống'), 'Đúng truyện đã duyệt: nghìn cái bóng gom lại thành một thanh kiếm từ trời rơi xuống.')]
W = CW + 3 * PW + 5 * K; RH = 50 + PH + 34 + 34 + 12; V = Image.new('RGB', (W, 96 + 5 * RH), (18, 17, 24)); d = ImageDraw.Draw(V)
d.text((K, 6), 'Kiếm nam (hệ Kim): làm lại 5 chiêu', font=f(38, 1), fill=(255, 214, 110)); d.text((K, 58), 'Vẽ trên bản đồ thật, đúng hình nhân vật trong game. Đây là phác từng khoảnh khắc, chưa phải hoạt ảnh.', font=f(21), fill=(205, 200, 190))
for i, (t, q, P, C, L) in enumerate(Y):
    y = 96 + i * RH; d.text((K, y + 4), t, font=f(30, 1), fill=(255, 222, 130)); g = Image.open(f'gen_ai/tong_hop/kiem_nam_chieu{i + 1}.gif'); g.seek(int(g.n_frames * q)); w, h = g.size; g = g.convert('RGB').crop((0, 0, int(w * .44), h)); k = min(CW / g.width, PH / g.height); g = g.resize((int(g.width * k), int(g.height * k)), Image.LANCZOS)
    d.rectangle((K, y + 50, K + CW - 1, y + 50 + PH - 1), fill=(64, 78, 60)); V.paste(g, (K + (CW - g.width) // 2, y + 50 + (PH - g.height) // 2)); d.rectangle((K, y + 50, K + 88, y + 82), fill=(18, 17, 24)); d.text((K + 8, y + 51), 'Bản cũ', font=f(21, 1), fill=(230, 150, 140))
    for j, p in enumerate(P):
        x = 2 * K + CW + j * (PW + K); V.paste(Image.open(f'{R}{p}_0.png').convert('RGB').crop((0, 0, 256, 166)).resize((PW, PH), Image.NEAREST), (x, y + 50)); assert f(21).getlength(C[j]) <= PW, C[j]; d.text((x, y + 50 + PH + 3), C[j], font=f(21), fill=(240, 236, 226))
    d.text((2 * K + CW, y + 50 + PH + 35), L, font=f(21, 1), fill=(150, 214, 190))
V.save('gen_ai/tong_hop/kiem_nam_lam_lai_phac.png'); print(V.size)
