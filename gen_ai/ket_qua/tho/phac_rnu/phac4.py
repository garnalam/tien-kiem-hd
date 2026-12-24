# Bảng phác bộ 5 chiêu rìu nữ, lần 4, mỗi chiêu một hình (23/12). python gen_ai/ket_qua/tho/phac_rnu/phac4.py
from PIL import Image, ImageDraw, ImageFont
R = 'gen_ai/ket_qua/tho/phac_rnu/'; PW, PH = 768, 516; K = 14
f = lambda z, b=0: ImageFont.truetype('C:/Windows/Fonts/segoeui%s.ttf' % ('b' if b else ''), z)
C = [('sung_3102', '1. Cặp Sừng Trâu', 'Cô hất rìu hai nhát từ dưới lên, trái rồi phải, hai vệt rìu cong thành cặp sừng. Bước ba cô hạ vai húc sát vào người, hất đối thủ qua đầu. Trâu vàng chỉ lóe lên đúng lúc húc.', 'Áp sát, hất tung. Đối thủ né được sau nhát đầu'),
     ('tan_3101', '2. Xuống Tấn (buff)', 'Cô hạ thấp chân, không ai xô nổi. Trong vài giây, đòn đánh từ phía trước bị cán rìu gạt văng, tay đối thủ bật lên, hở ngực, và nhát trả của cô vào ngay. Vẫn đi và đánh bình thường.', 'Đỡ đòn, trả đòn. Đối thủ phải vòng ra sau lưng'),
     ('soi_3101', '3. Sới Vật', 'Cờ đỏ, đèn lồng dựng quanh hai người thành sới vật ngày hội. Trong vài giây chỉ còn một đối một, người ngoài không chen vào được. Cô móc rìu vào cổ, gạt chân, quật ngã.', 'Khóa đấu tay đôi, quật ngã, rơi vũ khí'),
     ('troi_3101', '4. Vá Trời', 'Tích Nữ Oa. Nhát rìu hất lên làm trời nứt như bát sứ, đá năm màu rơi xuống, mỗi màu một kiểu trúng khác nhau. Rồi vết nứt được vá bằng chỉ vàng, thành vòm che cho đồng đội.', 'Bất ngờ: vừa đánh vừa che, một chiêu hai nửa'),
     ('khai_3101', '5. Khai Thiên', 'Tích Bàn Cổ. Mọi thứ tối đen, im phăng phắc, chỉ còn mắt và lưỡi rìu sáng. Một nhát. Đường sáng tách đôi bóng tối, trời xanh bay lên, núi sông mở ra bên dưới.', 'Bất ngờ: một nhát rìu sinh ra cả thế giới')]


def gay(t, z, rong):
    ds, d0 = [], ''
    for w in t.split(' '):
        if d0 and f(z).getlength(d0 + ' ' + w) > rong: ds.append(d0); d0 = w
        else: d0 = (d0 + ' ' + w).strip()
    return ds + [d0]


RH = PH + 216; W = 2 * PW + 3 * K; V = Image.new('RGB', (W, 100 + 3 * RH), (18, 17, 24)); d = ImageDraw.Draw(V)
d.text((K, 8), 'Rìu nữ Kiều Mãn: bộ 5 chiêu, phác lần 4', font=f(38, 1), fill=(255, 214, 110)); d.text((K, 60), 'Chiêu 1, 2, 3 là đấu võ sát người: vật kết hợp với rìu. Chiêu 4, 5 giữ như bạn chọn. Hình chỉ là phác.', font=f(22), fill=(205, 200, 190))
for i, (n, t, m, k) in enumerate(C):
    x, y0 = (K + i % 2 * (PW + K)) if i < 4 else (W - PW) // 2, 100 + i // 2 * RH; V.paste(Image.open(f'{R}{n}_0.png').convert('RGB').resize((PW, PH), Image.NEAREST), (x, y0)); d.text((x, y0 + PH + 6), t, font=f(29, 1), fill=(255, 222, 130)); y = y0 + PH + 48
    for l in gay(m, 23, PW - 6): d.text((x, y), l, font=f(23), fill=(240, 236, 226)); y += 32
    d.text((x, y + 2), k, font=f(22, 1), fill=(150, 214, 190)); assert y + 34 < y0 + RH
V.save('gen_ai/tong_hop/riu_nu_bo5_phac4.png'); print(V.size)
