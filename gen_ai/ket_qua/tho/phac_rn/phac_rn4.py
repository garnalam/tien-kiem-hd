# Bảng phác lần 4 rìu nam: 5 ý ngọc xanh, mỗi ý 2 cảnh gen nguyên khối (phac_rn4_gen.py). python gen_ai/ket_qua/tho/phac_rn/phac_rn4.py
from PIL import Image, ImageDraw, ImageFont
R = 'gen_ai/ket_qua/tho/phac_rn/'; Z = 1.6; PW, PH = int(384 * Z), int(256 * Z)
f = lambda z, b=0: ImageFont.truetype('C:/Windows/Fonts/segoeui%s.ttf' % ('b' if b else ''), z)
HANG = [('A. Ngọc Hóa (hóa tượng ngọc rồi đập vỡ)', 'Anh vung rìu một đường cong rộng, dải sáng ngọc lướt qua tới đâu quái hóa ngọc tới đó, từ chân lên. Rồi một nhát bổ: cả bầy tượng ngọc vỡ thành nghìn mảnh pha lê xanh rơi như tuyết.',
         'Đã soát: chưa ai hóa đá / hóa ngọc địch (trượng nữ 5 biến địch thành nước, đao nữ 1 vệt chém đông thành thủy tinh hổ phách: hơi giống ý "đông lại rồi vỡ"). Đấu 1 người: trúng dải sáng thì đứng im một nhịp.',
         ('h_ngoc_hoa1', '1. dải sáng ngọc lướt qua, quái hóa ngọc từ chân'), ('h_ngoc_hoa2', '2. một nhát bổ, tượng ngọc vỡ như tuyết rơi')),
        ('B. Lòng Núi Ngọc (cả sân hóa hang pha lê, như Lạc Nhật)', 'Cả khung cảnh khép lại thành lòng một hang pha lê ngọc bích khổng lồ, ánh xanh lấp lánh. Anh dộng rìu xuống đất: mọi tinh thể cùng ngân vang, mưa ánh pha lê trút xuống cả bầy.',
         'Đã soát: chưa ai có hang pha lê. Cùng kiểu đổi cả cảnh như Lạc Nhật (biển hoàng hôn), Ngân Hà (trời sao). Đấu 1 người: cảnh phủ kín chỉ ở võ đài, ngoài bản đồ dùng bản nhỏ quanh người.',
         ('h_long_nui1', '1. sân đấu khép lại thành hang pha lê ngọc'), ('h_long_nui2', '2. dộng rìu: tinh thể ngân vang, mưa sáng trút xuống')),
        ('C. Mạch Ngọc (đất hóa ngọc trong, mạch sáng chảy bên dưới)', 'Mặt đất dưới cả bầy hóa thành ngọc trong suốt, bên dưới có mạch sáng xanh chảy chầm chậm như sông. Anh bổ vào giữa: mọi mạch cùng bừng lên, mỗi con bị nhấc bổng trong một cột sáng bạc hà.',
         'Đã soát: mạch sáng chảy xoắn dưới đất HƠI GIỐNG Ngân Hà (quạt nữ 4); cột sáng nhấc quái hơi giống bọt khí trượng nam 3. Đấu 1 người: đứng ngoài vùng ngọc là thoát.',
         ('h_mach_ngoc1', '1. đất dưới bầy hóa ngọc, mạch sáng chảy'), ('h_mach_ngoc2', '2. bổ vào giữa: mỗi con bị nhấc trong cột sáng')),
        ('D. Rìu Pha Lê (chính anh múa rìu, anh ở trung tâm)', 'Lưỡi rìu mọc dài thành một lưỡi pha lê xanh trong suốt, sáng từ bên trong. Anh xoay người múa rìu, mỗi đường rìu để lại một dải mảnh pha lê lơ lửng giữa bầy. Nhát bổ cuối: mọi mảnh cùng vỡ tung thành sáng.',
         'Đã soát: lưỡi vũ khí hóa lớn như rìu đá khổng lồ bảng trước, nhưng là pha lê trong và anh tự múa. Mảnh treo lơ lửng rồi vỡ hơi giống đao nữ 1 (thủy tinh hổ phách). Đấu 1 người: chuỗi đòn áp sát.',
         ('h_riu_pha_le1', '1. lưỡi rìu hóa pha lê, xoay người múa rìu'), ('h_riu_pha_le2', '2. nhát bổ cuối, mảnh pha lê vỡ tung')),
        ('E. Ngọc Bích Nguyệt (trăng ngọc, như Ngân Hà ru ngủ)', 'Trời tối. Một chiếc đĩa ngọc bích chạm hoa văn khổng lồ mọc lên sau lưng anh như vầng trăng xanh. Ánh trăng ngọc làm bóng quái hóa pha lê, ghim chân chúng. Anh thong thả đi qua, chém từng con, mỗi nhát để một vệt sáng mảnh.',
         'Đã soát: chưa ai có đĩa ngọc bích; trăng đã có ở trượng nữ (trăng khuyết nước) nhưng đây là đĩa ngọc chạm. Cùng vai khống chế với Ngân Hà. Đấu 1 người: ghim chân một lúc, rồi các nhát chém.',
         ('h_nguyet1', '1. đĩa ngọc mọc như trăng, bóng quái hóa pha lê'), ('h_nguyet2', '2. anh đi qua chém từng con dưới trăng ngọc'))]


def gay(t, z, rong):
    ds, d0 = [], ''
    for w in t.split(' '):
        if d0 and f(z).getlength(d0 + ' ' + w) > rong: ds.append(d0); d0 = w
        else: d0 = (d0 + ' ' + w).strip()
    return ds + [d0]


KC = 12; RW = 2 * PW + 3 * KC; TOP = 92; RONG = RW - 2 * KC
KH = [(gay(m, 19, RONG), gay(s, 17, RONG)) for t, m, s, a, b in HANG]
RHs = [36 + 26 * len(a) + 23 * len(b) + 8 + PH + 34 for a, b in KH]
V = Image.new('RGB', (RW, TOP + sum(RHs) + 10), (16, 22, 20)); d = ImageDraw.Draw(V)
d.text((KC + 4, 8), 'Thổ rìu nam Nghiêm Thạch, phác lần 4: đá ngọc, pha lê xanh', font=f(32, 1), fill=(200, 255, 225))
d.text((KC + 4, 54), 'Mỗi ý hai cảnh gen liền khối (người, quái, hiệu ứng cùng ánh sáng). Đây là ảnh ý tưởng; làm thật vẫn là nhân vật trong game, rìu đúng hình gốc.', font=f(18), fill=(170, 220, 190))
y = TOP
for (t, m, s, a, b), (la, lb), rh in zip(HANG, KH, RHs):
    d.text((KC + 4, y), t, font=f(26, 1), fill=(140, 255, 190)); yy = y + 36
    for l in la: d.text((KC + 4, yy), l, font=f(19), fill=(235, 240, 235)); yy += 26
    for l in lb: d.text((KC + 4, yy), l, font=f(17), fill=(190, 215, 170)); yy += 23
    yy += 8
    for j, (ten, c) in enumerate((a, b)):
        x = KC + j * (PW + KC); im = Image.open(R + ten + '_0.png').convert('RGB').resize((PW, PH), Image.NEAREST); V.paste(im, (x, yy))
        d.rectangle((x, yy + PH, x + PW - 1, yy + PH + 30), fill=(30, 40, 36)); d.text((x + 8, yy + PH + 3), c, font=f(18), fill='white')
    y += rh
V.save('gen_ai/tong_hop/riu_nam_bo5_phac4.png'); print(V.size)
