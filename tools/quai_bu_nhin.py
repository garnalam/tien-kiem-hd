"""Bù nhìn rơm bị quỷ nhập, quái Đồi Bậc Thang (duyệt 30/12/2026): cắt từ ảnh gốc gen_ai/ban_do/tho/doi_bac_thang/anh_goc.png, cử động bằng cách xoay từng mảnh, không tốn lượt PixelLab.
   py -X utf8 tools/quai_bu_nhin.py [ảnh xem thử]
   -> chien_dau/bu_nhin.png (+_khoi): ô 96x80, chân ở hàng 75. 33 cột: đứng 0-3, nhảy lò cò 4-11, vung tay lấy đà 12-14, quăng 15-19, trúng đòn 20, đổ 21-28, giả làm bù nhìn thường 29-32 (người tới gần mắt mới sáng).
   -> chien_dau/bo_rom.png: bó rơm nó quăng, 48x16, quay mặt sang phải."""
import sys, math
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
sys.path.insert(0, 'tools')
from nhan_vat_kho import luu, khoi
S = 4; CW, CH = 96, 80; K = .70 * S                                                          # vẽ to gấp 4 rồi thu; ảnh gốc thu còn .70
G0 = Image.open('gen_ai/ban_do/tho/doi_bac_thang/anh_goc.png').convert('RGB').crop((776, 416, 892, 534)); g = np.random.default_rng(5)
def manh(ds, lam=lambda a: a):
    m = Image.new('L', (G0.width * 8, G0.height * 8)); ImageDraw.Draw(m).polygon([(x * 8, y * 8) for x, y in ds], fill=255); a = np.dstack([lam(np.array(G0).astype(float)), np.array(m.resize(G0.size, Image.BOX))]).clip(0, 255).astype(np.uint8); return Image.fromarray(a)
NON = manh([(27, 34), (30, 32), (46, 14), (52, 11), (56, 11), (61, 16), (76, 23), (82, 25), (83, 27), (77, 30), (66, 32), (58, 33.4), (48, 35), (36, 36.6), (28, 36)])
AO = manh([(44, 42), (52, 44), (60, 43), (68, 38), (70, 50), (73, 68), (70, 72), (66, 73), (63, 69), (61, 63), (55, 62), (55, 70), (50, 75), (47, 74), (43, 71), (46, 58)])
TT = manh([(12, 51), (25, 49), (25, 45), (30, 45), (32, 48), (45, 44), (47, 52), (37, 57), (28, 62), (26, 57), (15, 57.5), (12, 55)])
TP = manh([(68, 40), (77, 39), (80, 36.5), (87, 36.5), (88, 38.5), (95, 38), (96, 36), (102, 36.4), (103, 40), (88, 43.6), (90, 52), (82, 52), (74, 50), (69, 48)])
COC = manh([(55, 58), (62, 58), (63, 80), (64, 104), (62, 106.5), (57, 106.5), (56, 90), (55, 80)])
def dau(sang):                                                                               # đầu bao tải: miệng khâu, mắt sáng lên khi quỷ nhập
    im = Image.new('RGBA', (30 * 8, 26 * 8)); D = ImageDraw.Draw(im); D.ellipse([4 * 8, 1 * 8, 26 * 8, 22 * 8], fill=(150, 104, 62)); D.ellipse([6 * 8, 2 * 8, 25 * 8, 20 * 8], fill=(186, 138, 88)); D.ellipse([10 * 8, 4 * 8, 24 * 8, 14 * 8], fill=(204, 158, 106)); D.rectangle([9 * 8, 20 * 8, 21 * 8, 23 * 8], fill=(110, 72, 44))
    m = (72, 40, 30)
    for i, x in enumerate((10, 13, 16, 19)): D.line([x * 8, (15.6 - .5 * (i in (0, 3))) * 8, x * 8, (18.4 - .5 * (i in (0, 3))) * 8], fill=m, width=8)
    D.line([9 * 8, 16.6 * 8, 14 * 8, 17.4 * 8, 20.6 * 8, 16.4 * 8], fill=m, width=9)
    for x, s in ((11, 1), (18.4, -1)):
        if sang > 0: D.polygon([((x - 2.6) * 8, (10.2 - 1.6 * s) * 8), ((x + 2.6) * 8, (10.2 + 1.6 * s) * 8), ((x + 2) * 8, 13.4 * 8), ((x - 2) * 8, 13.4 * 8)], fill=(58, 14, 62)); D.polygon([((x - 1.9) * 8, (10.8 - 1.1 * s) * 8), ((x + 1.9) * 8, (10.8 + 1.1 * s) * 8), ((x + 1.3) * 8, 12.9 * 8), ((x - 1.3) * 8, 12.9 * 8)], fill=(255, 84, 60) if sang > .6 else (190, 50, 74)); sang > .6 and D.ellipse([(x - .7) * 8, 11.2 * 8, (x + .7) * 8, 12.6 * 8], fill=(255, 226, 150))
        else: D.ellipse([(x - 1.3) * 8, 10.4 * 8, (x + 1.3) * 8, 13 * 8], fill=m)
    return im.resize((30, 26), Image.BOX)
def rom(w=26, h=13, seed=1):                                                                  # bó rơm nhỏ buộc dây
    r = np.random.default_rng(seed); im = Image.new('RGBA', (w * 8, h * 8)); D = ImageDraw.Draw(im)
    for i in range(34): y = r.uniform(.22, .78) * h; y2 = h / 2 + (y - h / 2) * r.uniform(.9, 1.7); c = ((156, 110, 40), (206, 158, 62), (240, 202, 104), (255, 230, 150))[int(r.integers(4))]; D.line([r.uniform(0, 3) * 8, y2 * 8, w * .5 * 8, (h / 2 + (y - h / 2) * .62) * 8, (w - r.uniform(0, 3)) * 8, (h / 2 + (y - h / 2) * r.uniform(.9, 1.7)) * 8], fill=c, width=9)
    D.rectangle([w * .46 * 8, h * .24 * 8, w * .54 * 8, h * .76 * 8], fill=(128, 66, 36)); return im.resize((w, h), Image.BOX)
ROM = rom()
def khung(nhay=0., nga=0., ao=0., tay_t=0., tay_p=0., non=(0, 0, 0), dau_=0., sang=1., cam=False, khoi_=1., ph=0., roi=0., ngang=0.):
    """nhay: nhấc khỏi đất; nga: nghiêng cả thân quanh chân (độ); tay_t, tay_p: xoay tay trái, phải; roi 0..1: rã thành từng mảnh rơi xuống"""
    W = Image.new('RGBA', (CW * S, CH * S)); goc = np.array((46. + ngang, 75.)) * S; c, s = math.cos(math.radians(nga)), math.sin(math.radians(nga))
    def dan(im, tam, xoay=0., dich=(0, 0), day=0., neo=None, cheo=0.):                        # tam: điểm xoay trong mảnh; neo: điểm ấy nằm ở đâu trong ảnh gốc; cuối cùng nghiêng cả thân
        neo = tam if neo is None else neo; a = math.radians(xoay + nga); ca, sa = math.cos(a), math.sin(a); p = (np.array(neo, float) - (59.5, 106.5)) * K + np.array(dich) * S; q = goc + (p[0] * c - p[1] * s, p[0] * s + p[1] * c) + np.array((0, -nhay * S + day * S))
        # đích -> nguồn: u = R^-1 (x - q) / K + tam, kèm nghiêng ngang (cheo) cho vải bay
        A = np.array(((ca, sa), (-sa, ca))) / K; A[0] += -cheo * A[1]; b = np.array(tam) - A @ q; W.alpha_composite(im.transform(W.size, Image.AFFINE, (*A[0], b[0], *A[1], b[1]), Image.BILINEAR))
    r = roi; dan(COC, (59.5, 106.5), 0, (0, 0)); dan(TT, (46, 48), tay_t - 30 * r, (-6 * r, 0), 20 * r); (cam and dan(ROM, (13, 6.5), tay_p + 60, neo=(69 + 32 * math.cos(math.radians(tay_p)), 43 + 32 * math.sin(math.radians(tay_p))))); dan(TP, (69, 43), tay_p + 40 * r, (7 * r, 0), 22 * r); dan(dau(sang), (15, 22), dau_ + 50 * r, (2 * r, 0), 26 * r, neo=(58, 44)); dan(AO, (57, 43), ao * .4, (0, 0), 16 * r, cheo=ao / 60); dan(NON, (55, 34), non[2], (non[0], non[1]), 0)
    a = np.array(W).astype(float).reshape(CH, S, CW, S, 4); al = a[..., 3].mean((1, 3)) / 255; o = (a[..., :3] * a[..., 3:]).sum((1, 3)) / np.maximum(a[..., 3:].sum((1, 3)), 1); m = al > .46
    o = o + (o - nd.gaussian_filter(o, (.8, .8, 0))) * .55; o = np.where(o > 128, 128 + (o - 128) * 1.06, 128 + (o - 128) * 1.12); v = m & ~nd.binary_erosion(m, np.ones((3, 3))); hong = o[..., 0] > 236; o[v & ~hong] = o[v & ~hong] * .34 + np.array((30, 16, 14))
    A_ = np.dstack([o, m * 255.]).clip(0, 255).astype(np.uint8); im = Image.fromarray(A_)
    if khoi_ > 0:                                                                             # khói quỷ tím bốc quanh gấu áo và vai, từng cục điểm ảnh
        L = Image.new('RGBA', im.size); D = ImageDraw.Draw(L)
        for i in range(9):
            t = (ph + i / 9) % 1; h_ = (75 - 34 - 26 * t) - nhay; x = 46 + ngang + (h_ - 75 + nhay) * -math.tan(math.radians(nga)) + (13 - 9 * t) * math.sin(i * 2.4 + t * 3) ; R = (2.6 + (i % 3)) * (1 - t) * khoi_
            if R > .7: q = (74, 34, 104) if i % 2 else (112, 54, 140); D.ellipse([round(x - R), round(h_ - R), round(x + R), round(h_ + R)], fill=(*q, 255)); R > 2 and D.ellipse([round(x - R + 1), round(h_ - R), round(x), round(h_ - 1)], fill=(160, 92, 184, 255))
        L.alpha_composite(im); im = L
    return im
def ds_khung():
    o = []
    for i in range(4): t = i / 4 * 2 * math.pi; o.append(khung(nga=1.6 * math.sin(t), ao=9 * math.sin(t + .8), tay_t=3 * math.sin(t), tay_p=-3 * math.sin(t), non=(0, 0, 1.5 * math.sin(t)), ph=i / 4))
    for i in range(8):                                                                       # nhảy lò cò trên một chân cọc
        t = i / 8; h = max(0, math.sin(t * math.pi * 2 - .7)) * 7.4; o.append(khung(nhay=h, nga=7 + 5 * math.sin(t * 2 * math.pi - 1.2), ao=-22 * math.cos(t * 2 * math.pi - .5), tay_t=-16 * math.sin(t * 2 * math.pi - .4), tay_p=16 * math.sin(t * 2 * math.pi - .4), non=(0, -h * .16, 3 * math.sin(t * 6.28)), dau_=4 * math.sin(t * 6.28), ph=t))
    for n, tp in ((-5, -46), (-10, -96), (-13, -128)): o.append(khung(nga=n, tay_p=tp, tay_t=-n * 1.4, ao=-n, dau_=-3, cam=True, ph=.1 + abs(n) / 20, khoi_=1.25))
    for n, tp, cam, ao_ in ((4, -70, True, -14), (15, 4, False, -26), (18, 40, False, -20), (11, 30, False, 4), (3, 8, False, 12)): o.append(khung(nga=n, tay_p=tp, tay_t=-n, ao=ao_, dau_=4, cam=cam, ph=.3 + n / 40))
    o.append(khung(nga=-15, ngang=3, nhay=1.4, tay_t=26, tay_p=-30, ao=24, non=(-1, -4, -14), dau_=-10, ph=.6, sang=1))
    for i in range(8):                                                                       # đổ ngửa ra sau, tay và nón rời ra, khói quỷ bốc lên rồi tan
        t = i / 7; n = -18 - 68 * min(1, t * 1.5) ** 1.6; r = max(0, t - .45) / .55; o.append(khung(nga=n, ngang=30 * math.sin(math.radians(min(90, -n))) - 9.3 * (1 - t), nhay=2.2 * math.sin(min(1, t * 1.6) * math.pi), tay_t=20 + 26 * t, tay_p=-20 - 40 * t, ao=18 * (1 - t), non=(-3 * t, -7 * math.sin(min(1, t * 1.2) * math.pi) + 2 * t, -20 - 46 * t), dau_=-10, sang=1 if t < .25 else .4 if t < .5 else 0, khoi_=1.5 * (1 - t) if t < .9 else 0, ph=t * .9))
    for i in range(4): t = i / 4 * 2 * math.pi; o.append(khung(nga=.8 * math.sin(t), ao=8 * math.sin(t + .8), sang=0, khoi_=0))
    return o
if __name__ == '__main__':
    F = ds_khung(); W = Image.new('RGBA', (CW * len(F), CH)); [W.paste(k, (i * CW, 0)) for i, k in enumerate(F)]; luu(W, 'chien_dau/bu_nhin.png'); khoi(W, 'chien_dau/bu_nhin_khoi.png')
    b = Image.new('RGBA', (48, 16)); q = rom(40, 13, 3); a = np.array(q); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); q = Image.fromarray(a); b.paste(q, (4, 2), q); a = np.array(b); m = a[..., 3] > 0; v = m & ~nd.binary_erosion(m); a[v, :3] = (a[v, :3] * .5).astype(np.uint8); Image.fromarray(a).save('chien_dau/bo_rom.png'); print(W.size)
    if len(sys.argv) > 1:
        nv = Image.open('nhan_vat/di_chuyen.png').convert('RGBA').crop((0, 0, 72, 72)); T = Image.new('RGB', (CW * 9, CH * 4 + 20), (188, 160, 84)); [T.paste(k, (i % 9 * CW, i // 9 * CH), k) for i, k in enumerate(F)]; T.paste(nv, (CW * 6 + 20, CH * 3 + 8), nv); T.paste(b, (CW * 7 + 30, CH * 3 + 30), b); T.resize((T.width * 2, T.height * 2), 0).save(sys.argv[1])
