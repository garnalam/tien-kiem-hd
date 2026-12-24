# Bảng phác bộ 5 chiêu rìu nữ, lần 3, mỗi chiêu một hình (23/12). python gen_ai/ket_qua/tho/phac_rnu/phac3.py
from PIL import Image, ImageDraw, ImageFont
R = 'gen_ai/ket_qua/tho/phac_rnu/'; PW, PH = 768, 516; K = 14
f = lambda z, b=0: ImageFont.truetype('C:/Windows/Fonts/segoeui%s.ttf' % ('b' if b else ''), z)
C = [('nui_3101', '1. Dời Núi', 'Tích Ngu Công dời núi. Cô móc rìu, nhổ cả một ngọn núi có thác, có chùa, xoay người quăng như quăng tạ. Mỗi vòng núi quét bay một lớp địch, vòng cuối cô buông tay.', 'Bất ngờ: vũ khí là cả ngọn núi'),
     ('tuong_3101', '2. Tướng Đất Nung (buff)', 'Đất nung bọc lấy cô thành tượng tướng quân khổng lồ. Cô múa sao tượng múa vậy, đòn nào trúng cũng chỉ làm nứt vỏ. Vỏ vỡ hết thì cô phá ngực tượng lao ra, chém một nhát.', 'Bất ngờ: tượng vỡ lại là lúc nguy hiểm nhất'),
     ('chuong_3101', '3. Chuông Gọi Trâu', 'Tích Trâu Vàng nghe tiếng chuông tưởng mẹ gọi. Cô đánh dấu một tên bằng chuông đồng. Hắn chạy đi đâu chuông kêu ở đó, trâu vàng chở cô húc tới đó, xô ngã mọi kẻ đứng giữa.', 'Bất ngờ: kẻ bị đeo chuông làm hại cả bạn mình'),
     ('troi_3101', '4. Vá Trời', 'Tích Nữ Oa. Nhát rìu hất lên làm trời nứt như bát sứ, đá năm màu rơi xuống, mỗi màu một kiểu trúng khác nhau. Rồi vết nứt được vá bằng chỉ vàng, thành vòm che cho đồng đội.', 'Bất ngờ: vừa đánh vừa che, một chiêu hai nửa'),
     ('khai_3101', '5. Khai Thiên', 'Tích Bàn Cổ. Mọi thứ tối đen, im phăng phắc, chỉ còn mắt và lưỡi rìu sáng. Một nhát. Đường sáng tách đôi bóng tối, trời xanh bay lên, núi sông mở ra bên dưới.', 'Bất ngờ: một nhát rìu sinh ra cả thế giới')]


def gay(t, z, rong):
    ds, d0 = [], ''
    for w in t.split(' '):
        if d0 and f(z).getlength(d0 + ' ' + w) > rong: ds.append(d0); d0 = w
        else: d0 = (d0 + ' ' + w).strip()
    return ds + [d0]


RH = PH + 216; W = 2 * PW + 3 * K; V = Image.new('RGB', (W, 100 + 3 * RH), (18, 17, 24)); d = ImageDraw.Draw(V)
d.text((K, 8), 'Rìu nữ Kiều Mãn: bộ 5 chiêu, phác lần 3', font=f(38, 1), fill=(255, 214, 110)); d.text((K, 60), 'Mỗi chiêu một tích truyện, một bộ màu, một cú bất ngờ. Trâu vàng ở chiêu 3. Hình chỉ là phác.', font=f(22), fill=(205, 200, 190))
for i, (n, t, m, k) in enumerate(C):
    x, y0 = (K + i % 2 * (PW + K)) if i < 4 else (W - PW) // 2, 100 + i // 2 * RH; V.paste(Image.open(f'{R}{n}_0.png').convert('RGB').resize((PW, PH), Image.NEAREST), (x, y0)); d.text((x, y0 + PH + 6), t, font=f(29, 1), fill=(255, 222, 130)); y = y0 + PH + 48
    for l in gay(m, 23, PW - 6): d.text((x, y), l, font=f(23), fill=(240, 236, 226)); y += 32
    d.text((x, y + 2), k, font=f(22, 1), fill=(150, 214, 190)); assert y + 34 < y0 + RH
V.save('gen_ai/tong_hop/riu_nu_bo5_phac3.png'); print(V.size)
