# Bảng phác chiêu 2 buff rìu nam: hấp thụ sinh khí trời đất rồi thức tỉnh (23/12). python gen_ai/ket_qua/tho/phac_rn/phac_rn17.py
from PIL import Image, ImageDraw, ImageFont
R = 'gen_ai/ket_qua/tho/phac_rn/'; PW, PH = 768, 512; K = 14
f = lambda z, b=0: ImageFont.truetype('C:/Windows/Fonts/segoeui%s.ttf' % ('b' if b else ''), z)
C = [('r_khi1', '1. Hấp thụ', 'Anh cắm rìu xuống đất, một tay đặt lên chuôi, nhắm mắt đứng yên. Dòng bạc từ trời xoáy xuống, dòng vàng từ mạch đất dâng lên, tất cả cuộn vào ngực anh. Quái lại gần thì chậm hẳn.'),
     ('r_khi2', '2. Thức tỉnh', 'Mọi ánh sáng thu hết vào người, lặng một nhịp. Anh mở mắt: hào quang trắng bạc bốc cao như ngọn lửa, tóc hóa bạc bay ngược lên. Vòng sáng quét ra, quái bật lùi.'),
     ('r_khi3', '3. Né mọi đòn', 'Anh bước thong thả giữa bầy, quái đánh tới tấp mà chỉ trúng bóng bạc anh để lại. Chạy và đánh nhanh hơn hẳn, mỗi lần né xong đòn kế tiếp chắc chắn chí mạng.'),
     ('r_khi4', '4. Một nhát', 'Chí mạng thì không thấy anh vung rìu. Chỉ thấy anh đã đứng phía sau, một vệt chém bạc viền vàng khổng lồ hiện ra cắt qua cả bầy, rồi quái mới đổ.')]


def gay(t, z, rong):
    ds, d0 = [], ''
    for w in t.split(' '):
        if d0 and f(z).getlength(d0 + ' ' + w) > rong: ds.append(d0); d0 = w
        else: d0 = (d0 + ' ' + w).strip()
    return ds + [d0]


RH = PH + 190; W = 2 * PW + 3 * K; V = Image.new('RGB', (W, 96 + 2 * RH), (16, 18, 28)); d = ImageDraw.Draw(V)
d.text((K, 8), 'Rìu nam, chiêu 2: Thiên Địa Quy Nhất (buff)', font=f(36, 1), fill=(230, 238, 255)); d.text((K, 58), 'Hút sinh khí trời đất rồi thức tỉnh: nhanh hơn, tự né đòn, dễ chí mạng trong vài giây. Hình chỉ là phác.', font=f(21), fill=(190, 200, 220))
for i, (n, t, m) in enumerate(C):
    x, y0 = K + i % 2 * (PW + K), 96 + i // 2 * RH; V.paste(Image.open(f'{R}{n}_0.png').convert('RGB').resize((PW, PH), Image.NEAREST), (x, y0)); d.text((x, y0 + PH + 8), t, font=f(27, 1), fill=(225, 235, 255)); y = y0 + PH + 48
    for l in gay(m, 22, PW - 6): d.text((x, y), l, font=f(22), fill=(240, 236, 226)); y += 31
    assert y < y0 + RH
V.save('gen_ai/tong_hop/riu_nam_chieu2_thien_dia_phac.png'); print(V.size)
