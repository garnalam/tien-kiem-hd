# Bảng phác bộ 5 chiêu rìu nữ, chủ đề trâu vàng (23/12). python gen_ai/ket_qua/tho/phac_rnu/phac1.py
from PIL import Image, ImageDraw, ImageFont
R = 'gen_ai/ket_qua/tho/phac_rnu/'; PW, PH = 768, 516; K = 14
f = lambda z, b=0: ImageFont.truetype('C:/Windows/Fonts/segoeui%s.ttf' % ('b' if b else ''), z)
C = [('huc_3101', '1. Trâu Húc', 'Cô ghì rìu cúi thấp lao tới, đầu trâu vàng húc cùng cô. Cả bầy bị đẩy lùi, dồn cục vào nhau, rồi cô hất rìu một cú.', 'Khống chế: đẩy lùi, dồn cục'),
     ('khoac_3101', '2. Khoác Hồn Trâu (buff)', 'Hồn trâu vàng phủ lên người như áo giáp. Trong vài giây không ai xô ngã được cô, đòn trúng người chỉ tóe lửa. Đỡ càng nhiều, nhát rìu sau càng nặng.', 'Tăng sức: không bị đẩy, tích đòn'),
     ('choi_3101', '3. Chọi Trâu', 'Như hội chọi trâu: hai con trâu vàng lao từ hai bên, sừng khóa vào nhau thành lồng nhốt địch ở giữa. Cô nhảy vào quét rìu chém cả bầy.', 'Khống chế: kẹp và nhốt'),
     ('che_3102', '4. Trâu Chắn', 'Trâu vàng đứng chắn ngang như bức tường, che cô và đồng đội khỏi tên và phép. Hết đòn, trâu hất sừng, cô xông ra bổ trả.', 'Che chắn, trả đòn'),
     ('ho_3101', '5. Trâu Vàng Dậm Hồ', 'Tích Trâu Vàng Hồ Tây: cô gõ rìu vào chuông đồng, trâu vàng to như núi trồi lên, dậm chân, đất sụp thành hồ vàng lỏng nuốt chân địch. Cô từ trên lưng trâu bổ xuống.', 'Đổi cả nơi đánh, lún chân')]


def gay(t, z, rong):
    ds, d0 = [], ''
    for w in t.split(' '):
        if d0 and f(z).getlength(d0 + ' ' + w) > rong: ds.append(d0); d0 = w
        else: d0 = (d0 + ' ' + w).strip()
    return ds + [d0]


RH = PH + 216; W = 2 * PW + 3 * K; V = Image.new('RGB', (W, 100 + 3 * RH), (18, 17, 24)); d = ImageDraw.Draw(V)
d.text((K, 8), 'Rìu nữ Kiều Mãn: bộ 5 chiêu Trâu Vàng', font=f(38, 1), fill=(255, 214, 110)); d.text((K, 60), 'Hình chỉ là phác, để chọn ý. Lúc làm thật, cô luôn tự múa rìu, trâu là sức của cô hiện ra.', font=f(22), fill=(205, 200, 190))
for i, (n, t, m, k) in enumerate(C):
    x, y0 = (K + i % 2 * (PW + K)) if i < 4 else (W - PW) // 2, 100 + i // 2 * RH; V.paste(Image.open(f'{R}{n}_0.png').convert('RGB').resize((PW, PH), Image.NEAREST), (x, y0)); d.text((x, y0 + PH + 6), t, font=f(29, 1), fill=(255, 222, 130)); y = y0 + PH + 48
    for l in gay(m, 23, PW - 6): d.text((x, y), l, font=f(23), fill=(240, 236, 226)); y += 32
    d.text((x, y + 2), k, font=f(22, 1), fill=(150, 214, 190)); assert y + 34 < y0 + RH
V.save('gen_ai/tong_hop/riu_nu_bo5_trau_vang_phac.png'); print(V.size)
