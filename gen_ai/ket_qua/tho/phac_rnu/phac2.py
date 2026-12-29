# Bảng phác bộ 5 chiêu rìu nữ, lần 2, mỗi chiêu một hình (23/12). python gen_ai/ket_qua/tho/phac_rnu/phac2.py
from PIL import Image, ImageDraw, ImageFont
R = 'gen_ai/ket_qua/tho/phac_rnu/'; PW, PH = 768, 516; K = 14
f = lambda z, b=0: ImageFont.truetype('C:/Windows/Fonts/segoeui%s.ttf' % ('b' if b else ''), z)
C = [('tinh_3101', '1. Thạch Anh Vàng', 'Nhát rìu quét nhanh để lại một vầng pha lê vàng. Ai trúng thì pha lê mọc bám trên người, đi chậm lại. Chém thêm nhát nữa là pha lê vỡ tung, nổ lây sang con bên cạnh.', 'Đánh dấu, làm chậm, nổ dây chuyền'),
     ('kham_3101', '2. Khảm Vàng (buff)', 'Hoa văn vàng chạy từ rìu lên khắp giáp. Trong vài giây không ai xô ngã được cô. Mỗi đòn đỡ được sáng thêm một nét, đủ nét thì nhát rìu sau nặng gấp bội.', 'Tăng sức: không bị đẩy, tích đòn'),
     ('cong_3101', '3. Đóng Cổng', 'Hai cánh cổng Trường Thành sơn đỏ, đinh vàng, sập lại từ hai bên. Địch bị kẹt lại, hết đường lùi, cô lao vào chém dồn trước cổng.', 'Chặn đường, nhốt lại'),
     ('gat_3101', '4. Mùa Gặt', 'Cả nơi đánh hóa ruộng bậc thang lúa chín dưới trời sao. Cô xoay một vòng rìu, sóng vàng chạy lan qua từng bậc, hạt lúa bay lên như đom đóm.', 'Đổi cảnh, quét cả vùng'),
     ('ho_3101', '5. Trâu Vàng Dậm Hồ', 'Chiêu mạnh nhất, và là chiêu duy nhất có trâu. Tích Trâu Vàng Hồ Tây: trâu vàng trồi lên dậm chân, đất sụp thành hồ vàng lỏng, địch lún chân, cô từ lưng trâu bổ xuống.', 'Địch lún chân, một nhát kết')]


def gay(t, z, rong):
    ds, d0 = [], ''
    for w in t.split(' '):
        if d0 and f(z).getlength(d0 + ' ' + w) > rong: ds.append(d0); d0 = w
        else: d0 = (d0 + ' ' + w).strip()
    return ds + [d0]


RH = PH + 216; W = 2 * PW + 3 * K; V = Image.new('RGB', (W, 100 + 3 * RH), (18, 17, 24)); d = ImageDraw.Draw(V)
d.text((K, 8), 'Rìu nữ Kiều Mãn: bộ 5 chiêu, phác lần 2', font=f(38, 1), fill=(255, 214, 110)); d.text((K, 60), 'Mỗi chiêu một hình riêng, trâu vàng chỉ ở chiêu 5. Hình chỉ là phác để chọn ý.', font=f(22), fill=(205, 200, 190))
for i, (n, t, m, k) in enumerate(C):
    x, y0 = (K + i % 2 * (PW + K)) if i < 4 else (W - PW) // 2, 100 + i // 2 * RH; V.paste(Image.open(f'{R}{n}_0.png').convert('RGB').resize((PW, PH), Image.NEAREST), (x, y0)); d.text((x, y0 + PH + 6), t, font=f(29, 1), fill=(255, 222, 130)); y = y0 + PH + 48
    for l in gay(m, 23, PW - 6): d.text((x, y), l, font=f(23), fill=(240, 236, 226)); y += 32
    d.text((x, y + 2), k, font=f(22, 1), fill=(150, 214, 190)); assert y + 34 < y0 + RH
V.save('gen_ai/tong_hop/riu_nu_bo5_phac2.png'); print(V.size)
