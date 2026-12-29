# Bảng phác chiêu 2 rìu nam lần 3 (23/12): 4 ý toàn thế rìu thật, mỗi ý 3 khung động tác (phac_rn10_gen.py). python gen_ai/ket_qua/tho/phac_rn/phac_rn10.py
from PIL import Image, ImageDraw, ImageFont
R = 'gen_ai/ket_qua/tho/phac_rn/'; Z = 1.1; PW, PH = int(384 * Z), int(256 * Z)
f = lambda z, b=0: ImageFont.truetype('C:/Windows/Fonts/segoeui%s.ttf' % ('b' if b else ''), z)
HANG = [('A. Tam Bản Phủ (ba búa của Trình Giảo Kim)', 'Ba nhát rìu nổi tiếng nhất trong truyện Tùy Đường, mỗi nhát một kiểu, mỗi nhát một con, bước tới con kế ngay: móc tai (quét ngang móc đầu kéo lệch), ma xỉa răng (lật rìu đâm thẳng như giáo), bổ đầu (đứng tấn bổ thẳng từ trên cao, dồn cả sức người).',
         'Đã soát: J là chém chéo, JJ quét ngang, JJJ nhảy nện; nhát 3 cũng bổ từ trên nhưng đứng tấn, không nhảy. Ba búa là hình ảnh riêng, chưa ai dùng. Đấu 1 người: ba đòn liền, đòn hai đẩy lùi, đòn ba nặng nhất.',
         [('p_tam1', '1. móc tai: râu rìu móc đầu kéo lệch'), ('p_tam2', '2. ma xỉa răng: lật rìu đâm thẳng'), ('p_tam3', '3. bổ đầu: đứng tấn bổ thẳng xuống')]),
        ('B. Tứ Diện Phủ (dùng đủ bốn phần cây rìu)', 'Bị vây bốn phía, anh không cần quay lại: thúc chuôi đồng ra sau vào con sau lưng, xoay cán tát bản lưỡi phẳng vào con bên trái cho choáng, móc râu rìu vào chân con bên phải giật ngã, rồi mới dùng lưỡi chặt con trước mặt. Mỗi con một kiểu trúng đòn.',
         'Đã soát: chưa ai dùng chuôi, bản lưỡi, râu móc làm đòn riêng. Quái phản ứng khác nhau (khom, choáng, ngã, văng). Đấu 1 người: bị vây vẫn đánh được cả bốn phía.',
         [('p_tu1', '1. thúc chuôi ra sau, không quay lại'), ('p_tu2', '2. tát bản lưỡi bên trái, móc chân bên phải'), ('p_tu3', '3. chặt lưỡi con trước mặt')]),
        ('C. Hai Mươi Chiêu (đỡ liên tiếp rồi phản)', 'Đúng chuyện ở đại hội: đối thủ đánh hai mươi chiêu, anh đỡ đủ hai mươi. Dựng hai bản lưỡi làm khiên, gạt liên tiếp mấy đòn, mỗi lần đỡ tóe tia vàng. Rồi móc râu rìu vào binh khí đối thủ, vặn tuột khỏi tay, xoay người chặt trả một nhát.',
         'Đã soát: chưa ai có thế đỡ bằng chính binh khí rồi tước vũ khí. Đấu 1 người: đỡ được đòn đánh trước mặt, người đánh vào bị tước binh khí.',
         [('p_do1', '1. dựng bản lưỡi làm khiên, đỡ ba đòn'), ('p_do2', '2. móc râu rìu, giật tuột binh khí'), ('p_do3', '3. xoay người chặt trả')]),
        ('D. Chống Rìu Đu Người (đu quanh cán rìu, đá vòng)', 'Cắm lưỡi rìu xuống đất làm trụ, hai tay nắm đầu cán, cả người đu vòng quanh cán như vận động viên đu xà, hai chân đá trúng hai con. Đáp xuống, giật rìu khỏi đất bằng một nhát hất ngược lên, quái bị hất bổng.',
         'Đã soát: đu quanh cán là vòng quanh cây rìu cắm đất, HƠI GẦN kiểu "lốc quanh người" đã lặp, nhưng là đá bằng chân, không có lốc. Đấu 1 người: né được đòn thấp, đòn cuối hất lên.',
         [('p_du1', '1. cắm rìu, đu người đá con thứ nhất'), ('p_du2', '2. vẫn đu, đá con thứ hai'), ('p_du3', '3. giật rìu hất ngược lên')])]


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
d.text((KC + 4, 8), 'Rìu nam Nghiêm Thạch, phác chiêu 2 lần 3: thế rìu thật', font=f(32, 1), fill=(255, 225, 160))
d.text((KC + 4, 54), 'Không phép, không chưởng: mỗi ý là một chuỗi thế rìu, hiệu ứng chỉ là vệt vàng theo lưỡi và tia va chạm. Mỗi ý 3 khung động tác.', font=f(18), fill=(230, 200, 150))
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
V.save('gen_ai/tong_hop/riu_nam_chieu2_phac3.png'); print(V.size)
