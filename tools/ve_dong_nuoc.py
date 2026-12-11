# Ve vân dòng nước cho thân rồng Thủy Long: chien_dau/thuy_dong.png, 128x24, lặp liền theo chiều ngang.
# Thân mảnh nên vân mịn: mép trên một vệt bọt trắng đứt quãng, các sợi nước sáng mảnh 1 pixel chạy dọc,
# bụng tối dần. Bảng màu lấy đúng từ đầu rồng. Trong game thuy_dong.gdshader kéo vân trôi về phía đầu rồng.
import math, os
from PIL import Image

GOC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = [(1, 9, 30), (12, 55, 93), (14, 88, 127), (16, 122, 151), (40, 152, 167), (64, 177, 189),
     (105, 205, 211), (180, 234, 240), (228, 253, 254)]
W, H = 128, 24
TAU = 2 * math.pi


def s(f, u, ph=0.0):
    return math.sin(TAU * f * u / W + ph)


im = Image.new('RGBA', (W, H))
px = im.load()
for u in range(W):
    for v in range(H):
        t = v / (H - 1)
        # nền: sáng ở lưng, tối dần xuống bụng
        i = 6.6 - 4.4 * t
        # sợi nước mảnh chạy dọc thân, đứt quãng
        for k, (yc, a, f, ph, dut) in enumerate([(5, 1.6, 2, 0.0, 3), (10, 2.0, 1, 1.3, 2), (15, 1.5, 3, 2.6, 4)]):
            y = yc + a * s(f, u, ph)
            if abs(v - y) < 0.6 and s(dut, u, ph * 2) > -0.3:
                i += 1.6 if k == 0 else 1.2
        # vệt bọt ở lưng
        if v <= 1 and s(4, u, 0.7) + 0.6 * s(9, u) > -0.4:
            i = 8
        px[u, v] = R[max(2, min(8, round(i)))] + (255,)
im.save(f'{GOC}/chien_dau/thuy_dong.png')
im.resize((W * 6, H * 6), Image.NEAREST).save(f'{GOC}/gen_ai/ket_qua/k_moi/dau_rong/dong_xem.png')
print('ok')
