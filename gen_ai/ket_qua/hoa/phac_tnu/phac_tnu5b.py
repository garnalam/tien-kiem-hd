# Phác lại chiêu 5 Nhật Thực theo ý user 22/12: "khi ở trong nhật thực mọi người sẽ lộ hình ảnh gì đấy như cái bóng, khi văng đòn thì chỉ cần đứng trong phạm vi nhật thực thì tất cả sẽ bị tất trúng".
# Chỉ ghép hình đã gen: co giãn, lật, mờ, nhuộm; vùng tối = làm tối nền trong hình elip mềm (ánh sáng), không vẽ hình mới.
import numpy as np
exec(open('gen_ai/ket_qua/hoa/phac_tnu/phac_tnu5.py', encoding='utf8').read().split('QUAI = ')[0])
W5 = W = 520


class O5(O):
    def __init__(s): s.v = Image.new('RGBA', (W5, H), NEN + (255,))


def vung(o, cx, rx, k=.38, ngoai=1.):      # bóng nhật thực trên mặt đất: trong elip tối hẳn, mép mềm; ngoài giữ nắng
    b = np.array(o.v).astype(float); yy, xx = np.mgrid[:H, :W5]
    d = np.sqrt(((xx - cx) / rx) ** 2 + ((yy - DAT + 10) / (rx * .9)) ** 2); m = np.clip((d - .85) / .3, 0, 1)
    b[..., :3] *= (k + (ngoai - k) * m)[..., None]; o.v = Image.fromarray(b.astype(np.uint8))


def bong_lo(o, x, loai, lat=0, mo=.9, z=1.55):      # bóng thật của địch đứng dậy sau lưng: hình quái nhuộm đen, viền vàng mảnh
    a = bien(quai(LO[loai], 0), QZ * z, lat); v = nhuom(a, (255, 214, 110), 1., .95); v = v.resize((int(v.width * 1.06), int(v.height * 1.06)), 0)
    den = nhuom(a, (4, 2, 8), 1., min(1, mo + .1)); b = v.getbbox(); o.d(v, x + 14 - (b[0] + b[2]) / 2, DAT - 6 - b[3]); b = den.getbbox(); o.d(den, x + 14 - (b[0] + b[2]) / 2, DAT - 8 - b[3])


def q5(o, x, l, k=0, h=False, lat=0, sang=False):
    a = bien(quai(LO[l], k, h), QZ, lat); a = nhuom(a, (255, 230, 170), .55) if sang else a; o.bong(x, DAT, 26); b = a.getbbox(); o.d(a, x - (b[0] + b[2]) / 2, DAT - b[3])


Q = ((70, 0, 1), (150, 2, 1), (350, 1, 0), (430, 0, 0), (488, 1, 0))      # 4 con đầu trong vùng, con cuối ngoài vùng
CX, RX = 260, 215


def rA():
    L = []
    o = O5(); fx(o, 'nhat_thuc_0', CX, 70, .42, mo=.55); [q5(o, x, l, lat=a) for x, l, a in Q]; o.ng('m_ngua_0', CX); L.append((o, '1. cô ngửa mặt, mặt trăng trôi vào che mặt trời'))
    o = O5(); vung(o, CX, RX); fx(o, 'nhat_thuc_0', CX, 70, .5); [q5(o, x, l, lat=a) for x, l, a in Q]; hao(o, 'm_hao_0', CX); L.append((o, '2. bóng nhật thực phủ một vùng quanh cô'))
    o = O5(); vung(o, CX, RX); fx(o, 'nhat_thuc_0', CX, 70, .5)
    for x, l, a in Q[:4]: bong_lo(o, x, l, a)
    [q5(o, x, l, 1, lat=a) for x, l, a in Q]; hao(o, 'm_hao_0', CX); L.append((o, '3. trong vùng tối, bóng thật của từng kẻ đứng dậy'))
    o = O5(); vung(o, CX, RX); fx(o, 'nhat_thuc_0', CX, 70, .5)
    for x, l, a in Q[:4]: bong_lo(o, x, l, a, .75)
    [q5(o, x, l, 1, lat=a) for x, l, a in Q]; v = hao(o, 'b_nem_0', CX - 40); o.tieu(400, 120, 4, 1.35, 1)
    for x, l, a in Q[:4]: fx(o, 'trung_cat_0', x + 10, DAT - 95, .6)
    L.append((o, '4. cô ném một tiêu: mọi bóng trong vùng cùng bị cắt'))
    o = O5(); vung(o, CX, RX); fx(o, 'nhat_thuc_0', CX, 70, .5)
    [q5(o, x, l, 3 + i % 2, True, lat=a) for i, (x, l, a) in enumerate(Q[:4])]; q5(o, 488, 1, 1, lat=0)
    for x, l, a in Q[:4]: fx(o, 'trung_cat_0', x, DAT - 45, .55)
    hao(o, 'e_dung_0', CX); L.append((o, '5. người thật trúng theo bóng; ai ngoài vùng thì thoát'))
    return L


T_ = 'Nhật Thực (cường hóa, bản theo ý bạn: vùng nhật thực làm lộ bóng, ra đòn là cả vùng tất trúng)'
M_ = ('Cô ngửa mặt lên trời, mặt trăng che mặt trời, bóng nhật thực phủ một vùng tròn quanh cô (ngoài vùng vẫn nắng). Trong vùng, bóng thật của mỗi kẻ đứng dậy sau lưng họ, đen viền vàng. '
      'Suốt lúc buff, cô ra đòn trúng một bóng thì mọi bóng trong vùng cùng bị cắt, người thật trúng theo. Vùng tối đi theo cô; ai chạy ra ngoài vùng thì bóng chìm lại và không bị tất trúng.')
S2 = 'Đã soát: chưa ai dùng nhật thực hay bóng lộ ra. Vùng tối trên đất là bóng của mặt trăng, không vẽ vòng trận.  Đấu 1 người: đối thủ trong vùng thì đòn nào của cô cũng trúng, nên phải tìm cách chạy ra khỏi vùng tối.'
L = rA(); KC = 10; RW = 5 * W5 + 6 * KC; TOP = 84
V = Image.new('RGB', (RW, TOP + 120 + H + 40), (24, 27, 24)); d = ImageDraw.Draw(V)
d.text((KC + 4, 8), 'Hỏa phi tiêu nữ (Nhật Sa), chiêu 5: Nhật Thực', font=f(32, 1), fill=(255, 236, 190))
d.text((KC + 4, 52), 'Phi tiêu dán đúng hình gốc. Dáng người vẽ thử cho bản phác; làm thật sẽ là động tác liền mạch, đủ 3 hướng + đấu 1 người.', font=f(19), fill=(240, 170, 150))
import textwrap
y = TOP; d.text((KC + 4, y), T_, font=f(25, 1), fill=(255, 200, 110)); d.text((KC + 4, y + 34), '\n'.join(textwrap.wrap(M_, 235)), font=f(18), fill=(235, 235, 225)); d.text((KC + 4, y + 84), S2, font=f(17), fill=(205, 215, 140))
for j, (o, c) in enumerate(L):
    x = KC + j * (W5 + KC); V.paste(o.v.convert('RGB'), (x, y + 114)); d.rectangle((x, y + 114 + H, x + W5 - 1, y + 114 + H + 27), fill=(38, 44, 38)); d.text((x + 8, y + 115 + H), c, font=f(16), fill='white')
V.save('gen_ai/tong_hop/tieu_nu_chieu5_nhat_thuc_phac.png'); print(V.size)
