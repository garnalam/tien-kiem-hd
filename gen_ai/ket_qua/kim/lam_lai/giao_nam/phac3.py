# Phác 3 ý mới cho chiêu 3 giáo nam (25/12 user: "không thích mô típ chiêu 3"). Ghép dáng thật + hình nét trên map thật. python .../phac3.py [soi]
import sys; sys.path[:0] = ['tools', 'gen_ai/ket_qua/kim/lam_lai/giao_nam', 'gen_ai/ket_qua/kim/lam_lai/kiem_nam', 'gen_ai/ket_qua/tho/rnu2']
import importlib.util as iu
from PIL import Image, ImageDraw, ImageFont, ImageOps
_s = iu.spec_from_file_location('phac_nam', 'gen_ai/ket_qua/kim/lam_lai/kiem_nam/phac.py'); pn = iu.module_from_spec(_s); _s.loader.exec_module(pn)
from gif_giao_nam_b3 import don_hat, bien; import numpy as np
R = 'gen_ai/ket_qua/kim/lam_lai/giao_nam/'; G = 'gen_ai/don_moi/kim_giao/moi/'; X0, Y0, GY = pn.X0, pn.Y0, pn.GY; NEN = pn.nen_map(); C = 770
f = lambda z, b=0: ImageFont.truetype('C:/Windows/Fonts/segoeui%s.ttf' % ('b' if b else ''), z)
def H(t, g=0, s=1., lat=0):
    a = Image.fromarray(don_hat(np.array(Image.open(f'{R}net/{t}_0.png' if '_p' in t else f'{R}net/{t}.png').convert('RGBA')))); a = ImageOps.mirror(a) if lat else a; return bien(a, g, s) if g or s != 1 else a
def ta(P, a, x, y): b = a.resize((a.width * 2, a.height * 2), 0); P.alpha_composite(b, (max(0, int(x - a.width)), max(0, int(y - a.height)))) if x >= a.width and y >= a.height else P.paste(b, (int(x - a.width), int(y - a.height)), b)
def nguoi(P, c, k, x, z=0): a = Image.open(f'{G}{c}/sach/{k:02d}.png').convert('RGBA'); P.alpha_composite(a.resize((a.width * 2, a.height * 2), 0), (int(x - 244), int(GY - z - 392)))
def dich(P, r, k, x, z=0, dy=0): a, ch = pn.dich(r, k); pn.dan(P, a, x - a.width, GY + dy - z - 2 * ch)
def canh(sau, dd, ng, truoc):
    P = NEN.copy()
    for d in dd: pn.bong_dat(P, d[2], d[3] if len(d) > 3 else 0)
    pn.bong_dat(P, ng[2], ng[3] if len(ng) > 3 else 0)
    for h in sau: ta(P, H(*h[0]), h[1], GY + h[2])
    for d in dd: dich(P, *d)
    nguoi(P, *ng)
    for h in truoc: ta(P, H(*h[0]), h[1], GY + h[2])
    return P.convert('RGB').crop((C - 356, Y0 - 6, C + 284, Y0 + 400))
C = 770; T = ('thuan_p3',)
KH = ('thuan_p3', 0, .72)
S = {'A': [canh([], [(0, 3, C + 70)], ('m1', 7, C - 116), [(KH, C - 8, -62), (('k_chamn',), C + 26, -100)]),
           canh([(KH, C + 26, -112)], [(0, 4, C + 124)], ('m1', 11, C - 116), [(KH, C + 10, -66), (KH, C - 10, -14), (('k_chamn',), C + 52, -70)]),
           canh([(('k_nov',), C + 100, -80), (('thuan_p3', 14, .72), C + 86, -140)], [(18, 1, C + 210, 60)], ('g2', 9, C - 90), [(('thuan_p3', 8, .72), C + 90, -40), (('k_chamn',), C + 160, -96)])],
     'B': [canh([(('cung_p2', 0, .75), C - 56, -120)], [(0, 1, C + 96)], ('g1', 4, C - 80), [(('k_chamn',), C + 30, -30)]),
           canh([(('bat_p2', 0, .85), C + 10, -140)], [(18, 1, C + 100, 170)], ('i5', 7, C - 90), []),
           canh([(('nodo_x',), 0, 0)] if 0 else [(('k_mui', 0, .8), C + 60, -186)], [(18, 1, C + 180, 130)], ('g2', 7, C - 110, 150), [(('k_chamn',), C + 124, -190)])],
     'C': [canh([(('quet_p2', 0, .8), C - 50, -34)], [(0, 3, C + 110), (0, 1, C + 190, 0, -60)], ('i3', 4, C - 80), []),
           canh([(('quet_p1', 0, 1., 1), C - 6, -34)], [(0, 2, C + 100), (0, 3, C + 180, 0, -60)], ('n2', 4, C - 50), []),
           canh([(('quet_no_p2',), C - 20, -70)], [(18, 1, C + 170, 40), (18, 1, C + 230, 110, -60)], ('i5', 11, C - 90), [])]}
if __name__ == '__main__':
    Y = {'A': ('A. Thiết Bích Hồi Thương: đỡ rồi trả đòn', ('Địch bổ xuống, anh gạt cán đỡ, một tấm khiên đồng hiện ra', 'Vừa bước vừa đỡ tiếp, ba tấm khiên ghép thành tường thành', 'Đâm tới: cả bức tường khiên xô thẳng vào địch'), 'Cách đánh: phòng thủ và phản đòn. Địch đánh càng nhiều, cú trả càng mạnh.', 'Hợp truyện: anh là lính giữ tường thành tám năm. Trong 5 chiêu chưa có chiêu đỡ nào.'),
         'B': ('B. Phi Long Bạt Thương: cán thương cong như cây cung', ('Đè mũi thương xuống, cán thương oằn cong lại, dồn lực', 'Thả tay: cán bật thẳng, quất địch bay lên trời', 'Anh nhảy theo, đâm dồn trên không rồi đạp địch xuống'), 'Cách đánh: hất lên rồi đánh liên hoàn trên không, tốc độ cao.', 'Lấy từ thật: cán thương gỗ bạch lạp rất dẻo, cao thủ dùng lực bật của cán.'),
         'C': ('C. Hoành Tảo Thiên Quân: quét ngang cả bầy', ('Hạ thấp người, quét ngang sát đất', 'Sấn tới quét ngược lại, vòng rộng hơn', 'Nhát ba: vệt quét kéo theo lá cờ trận xanh thẫm, hất cả bầy'), 'Cách đánh: vừa tiến vừa quét trái phải, đánh nhiều địch một lúc.', 'Còn hơi giống: vệt quét hình trăng khuyết gần với chiêu 3 kiếm nữ; khác ở lá cờ xanh.')}
    PW, PH = 640, 406; k = 14; RH = 48 + PH + 34 + 62 + 16; V = Image.new('RGB', (3 * PW + 4 * k, 64 + 3 * RH), (18, 17, 24)); d = ImageDraw.Draw(V); d.text((k, 8), 'Giáo nam, chiêu 3: ba ý mới (ảnh phác từng khoảnh khắc)', font=f(34, 1), fill=(255, 214, 110))
    for i, h in enumerate('ABC'):
        t, c, l1, l2 = Y[h]; y = 64 + i * RH; d.text((k, y + 2), t, font=f(29, 1), fill=(255, 222, 130))
        for j in range(3): x = k + j * (PW + k); V.paste(S[h][j], (x, y + 46)); assert f(21).getlength(f'{j + 1}. {c[j]}') <= PW, c[j]; d.text((x, y + 46 + PH + 3), f'{j + 1}. {c[j]}', font=f(21), fill=(236, 236, 240))
        d.text((k, y + 46 + PH + 34), l1, font=f(21, 1), fill=(255, 214, 150)); d.text((k, y + 46 + PH + 62), l2, font=f(21, 1), fill=(150, 214, 190))
    V.save('gen_ai/tong_hop/giao_nam_chieu3_y_moi.png'); print(V.size)
