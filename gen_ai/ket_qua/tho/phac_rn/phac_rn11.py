# Bảng phác chiêu 3 rìu nam (23/12): 4 ý thế rìu thật (phac_rn11_gen.py). python gen_ai/ket_qua/tho/phac_rn/phac_rn11.py
from PIL import Image, ImageDraw, ImageFont
R = 'gen_ai/ket_qua/tho/phac_rn/'; Z = 1.1; PW, PH = int(384 * Z), int(256 * Z)
f = lambda z, b=0: ImageFont.truetype('C:/Windows/Fonts/segoeui%s.ttf' % ('b' if b else ''), z)
HANG = [('A. Hai Mươi Chiêu (đỡ hết rồi trả một nhát)', 'Đúng chuyện của Nghiêm Thạch ở đại hội: đối thủ đánh hai mươi chiêu, anh đỡ đủ hai mươi. Rìu quay như bánh xe che thân, anh xoay gót gạt từng nhát từ mọi phía, mỗi lần gạt tóe một chớp vàng còn treo lại trong không khí. Rồi móc râu rìu tước hết binh khí, bước sâu tới chém một nhát thật rộng.',
         'Đã soát: chưa chiêu nào của rìu, đao, kiếm, giáo là chiêu ĐỠ rồi phản; côn nữ có quay côn chặn đạn, hơi gần ở đoạn đầu. Quái: bật tay, mất binh khí, loạng choạng, rồi mới văng. Đấu 1 người: đang bị đánh thì bấm, đỡ được và trả lại.',
         [('q_do1', '1. rìu quay che thân, gạt đòn bốn phía'), ('q_do2', '2. móc râu rìu, tước hết binh khí'), ('q_do3', '3. bước sâu, chém trả một nhát rộng')]),
        ('B. Móc Quật (lấy quái đập quái)', 'Râu rìu móc cổ một con, xoay người quăng nó vòng quanh như quả chùy, đập ngã cả đám. Móc tiếp con khác, dùng cán rìu tì vai làm đòn bẩy, quật nó qua lưng xuống đất trước mặt.',
         'Đã soát: chưa ai dùng chính con quái làm vũ khí. Đoạn vung vòng tròn hơi gần đoạn xoay của chiêu 2. Quái: bị móc cổ, va vào nhau, bị quật nằm sấp. Đấu 1 người: một đòn vật, móc rồi quật qua vai.',
         [('q_moc1', '1. móc cổ, quăng vòng quanh người'), ('q_moc2', '2. đập nó vào hai con khác'), ('q_moc3', '3. tì cán lên vai, quật qua lưng')]),
        ('C. Cước Phủ (rìu và chân đánh cùng nhau)', 'Rìu nặng nên anh dùng chân tiếp sức: đá vào sống rìu cho rìu vút ngược lên, chống cán rìu xuống đất bật người đá hai bên, rồi xoay lưng đá đuôi cán cho cả cây rìu quay tít chém ngang.',
         'Đã soát: chưa ai đá vào binh khí để đánh. Côn nữ có chống côn đá, gần ở cảnh 2. Quái: ngửa cằm, bật hai bên, gập người. Đấu 1 người: ba nhịp nhanh, khó đoán vì lúc chân lúc rìu.',
         [('q_cuoc1', '1. đá sống rìu, rìu vút ngược lên'), ('q_cuoc2', '2. chống cán, bật người đá hai bên'), ('q_cuoc3', '3. đá đuôi cán, rìu quay tít chém ngang')]),
        ('D. Địa Đường Phủ (đánh sát đất)', 'Lấy từ môn Địa Đường có thật, chuyên lăn và đánh từ dưới đất. Anh ôm rìu lăn dưới lưỡi đao của địch, ngồi thấp xoay rìu quét ngang cổ chân cả đám, quái đổ xuống thì bật dậy hất rìu từ đất lên trời.',
         'Đã soát: chưa ai lăn dưới đất đánh; chiêu 2 có một đoạn hạ thấp móc chân, gần ở cảnh 2. Quái: hụt chân, đổ nghiêng, rồi bị hất lên. Đấu 1 người: né được đòn cao, đánh vào chân.',
         [('q_dia1', '1. ôm rìu lăn dưới lưỡi đao'), ('q_dia2', '2. ngồi xoay, quét cổ chân cả đám'), ('q_dia3', '3. bật dậy, hất từ đất lên trời')])]


def gay(t, z, rong):
    ds, d0 = [], ''
    for w in t.split(' '):
        if d0 and f(z).getlength(d0 + ' ' + w) > rong: ds.append(d0); d0 = w
        else: d0 = (d0 + ' ' + w).strip()
    return ds + [d0]


KC = 12; RW = 3 * PW + 4 * KC; TOP = 92; RONG = RW - 2 * KC
KH = [(gay(m, 19, RONG), gay(s, 17, RONG)) for t, m, s, a in HANG]
RHs = [36 + 26 * len(a) + 23 * len(b) + 8 + PH + 34 for a, b in KH]
V = Image.new('RGB', (RW, TOP + sum(RHs) + 10), (24, 19, 14)); d = ImageDraw.Draw(V)
d.text((KC + 4, 8), 'Rìu nam Nghiêm Thạch, phác chiêu 3: bốn hướng để chọn', font=f(32, 1), fill=(255, 225, 160))
d.text((KC + 4, 54), 'Chiêu 1 là bổ nặng, chiêu 2 là múa bốn phía. Chiêu 3 phải khác cách đánh. Hình chỉ là phác để xem ý, người và quái làm thật theo hình trong game.', font=f(18), fill=(230, 200, 150))
y = TOP
for (t, m, s, a), (la, lb), rh in zip(HANG, KH, RHs):
    d.text((KC + 4, y), t, font=f(26, 1), fill=(255, 210, 120)); yy = y + 36
    for l in la: d.text((KC + 4, yy), l, font=f(19), fill=(240, 235, 225)); yy += 26
    for l in lb: d.text((KC + 4, yy), l, font=f(17), fill=(200, 210, 160)); yy += 23
    yy += 8
    for i, (n, cap) in enumerate(a):
        x = KC + i * (PW + KC); im = Image.open(f'{R}{n}_0.png').convert('RGB').resize((PW, PH), Image.NEAREST); V.paste(im, (x, yy))
        d.rectangle((x, yy + PH, x + PW, yy + PH + 30), fill=(46, 36, 26)); d.text((x + 8, yy + PH + 4), cap, font=f(17), fill=(240, 235, 225))
    y += rh
V.save('gen_ai/tong_hop/riu_nam_chieu3_phac.png'); print(V.size)
