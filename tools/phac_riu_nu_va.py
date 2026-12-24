"""Phác chiêu 4 rìu nữ "Vá Trời" trên map thật (24/12, tích Nữ Oa): nhát hất làm nứt một khoảng trời, năm viên đá màu rơi xuống, cô dùng rìu đánh từng viên vào địch,
   rồi chỉ vàng khâu vết nứt lại và dựng thành vòm che. Dáng người: rnu9/gen.py nguoi (kn4), hiệu ứng: rnu9/gen.py hinh + dong.
   python tools/phac_riu_nu_va.py [khung,.. ảnh soi]"""
import sys; sys.path.insert(0, 'tools')
import phac_riu_nu_map3 as m3
from phac_riu_nu_map3 import *
from phac_riu_nu_map3 import _k, _bong, _nhuom, _khung_dt, _ma
R9 = 'gen_ai/ket_qua/tho/rnu9/'; TT = 4.7; CX, CY = 648, 178; MAU4 = {'do': (255, 92, 70), 'lam': (110, 170, 255), 'trang': (255, 255, 255), 'luc': (110, 240, 160), 'vang': (255, 206, 90)}
for _t in ('nut3', 'nut3q', 'vomq', 'vomt', 'chi', 'v_do', 'v_lam', 'v_trang', 'v_luc', 'v_vang'): _k[('h8', _t)] = [Image.open(f'{R9}d_{_t}/{f}').convert('RGBA') for f in sorted(os.listdir(f'{R9}d_{_t}'))]
NG = {c: Image.open(f'{R9}n_{c}{i}_0.png').convert('RGBA') for c, i in (('do', 1), ('lam', 2), ('trang', 2), ('luc', 2), ('vang', 1))}
VD1, VD2, VP, VA, EN, ED, EB = (f'../kn4/{q}' for q in ('v_danh/east_1', 'v_danh/east_2', 'v_dap/east_2', 'v_va2/east_2', 'e_ne/east_1', 'e_dau/east_1', 'e_bat/east_2'))
H = [.80, 1.04, 1.33, 1.77, 2.41]      # lúc rìu chạm từng viên
NU4 = lich([('d_keo/east_1', 4 + i, .04) for i in range(9)] + [(VD1, 1, .04), (VD1, 2, .05), (VD1, 3, .035), (VD1, 4, .05), (VD1, 5, .05), (VD1, 6, .05), (VD1, 12, .045), (VD1, 13, .045), (VD1, 14, .05), (VD1, 15, .03)]
           + [(VD1, 16, .05), (VD1, 17, .045), (VD1, 19, .04), (VD1, 20, .045), (VD1, 21, .05)] + [(VD1, 23, .045), (VD1, 24, .045), (VD1, 25, .045), (VD1, 27, .05), (VD1, 28, .05), (VD2, 22, .05)]
           + [(VD2, 24, .05), (VD2, 25, .05), (VD2, 26, .05), (VD2, 27, .045)] + [(VP, 1, .045), (VP, 2, .045), (VP, 3, .05), (VP, 4, .05), (VP, 5, .055)] + [(VP, 9, .06), (VP, 10, .055), (VP, 11, .05), (VP, 12, .05)] + [(VP, k, .045) for k in range(13, 21)] + [(VP, 22, .045)]
           + [(VP, 24, .05), (VP, 25, .055), (VP, 26, .055), (VP, 27, .055), (VP, 28, .045)] + [(VA, 3, .05)] + [(VA, k, .055) for k in range(4, 22)] + [(VA, k, .055) for k in range(10, 18)] + [(VA, 3, .05), (VA, 2, .06), (VA, 1, .06), (VA, 0, .5)])
VET4 = [(.44, VD1, 3), (.78, VD1, 15), (.80, VD1, 16), (.83, VD1, 17), (1.03, VD1, 22), (1.18, VD1, 26), (1.32, VD2, 23), (1.75, VP, 6), (2.395, VP, 23)]
DI4 = [(0, 'chay', 0)] + _ma([(EN, 0, .08), (EN, 1, .05), (EN, 2, .05), (EN, 3, .05), (EN, 4, .06), (EN, 8, .05), (EN, 9, .06), (EN, 11, .05), (EN, 12, .05)], .62) + _ma([(DA, k, .042) for k in range(11, 18)], 1.12) + _ma([(ED, 5, .05), (ED, 6, .06), (EN, 19, .05), (EN, 21, .05), (EN, 22, .04), (EN, 23, .06), (EN, 24, .06)], 1.45) \
    + _ma([(ED, 5, .06), (ED, 6, .06), (ED, 7, .06), (ED, 8, .06), (ED, 9, .06), (ED, 16, .06), (ED, 17, .06), (ED, 19, .06), (ED, 21, .06), (ED, 22, .08)], 1.86) + _ma([(ED, k, .042) for k in range(24, 36)] + [(ED, 36, .06), (ED, 37, .06), (EB, 1, .08)], 2.52) + _ma([(EB, 4, .05), (EB, 10, .05), (EB, 11, .055), (EB, 12, .06), (EB, 13, .05), (EB, 14, .05), (EB, 16, .05), (EB, 19, .05)], 3.26) + _ma([(EB, 22, .05), (EB, 23, .05), (EB, 27, .04), (EB, 28, .05), (EB, 29, .055), (EB, 30, .06), (EB, 31, .06), (EB, 32, .06), (EB, 33, 1)], 3.68)
XN4 = PC([0, .36, .8, 1.04, 1.33, 1.5, 1.77, 2.2, 2.41, 2.7, 9], [404, 520, 536, 548, 562, 568, 588, 596, 618, 610, 610]); ZN4 = PC([0, 1.52, 1.66, 1.78, 9], [0, 0, 40, 0, 0])
XD4 = PC([0, .55, .85, 1.12, 1.3, 1.45, 1.58, 1.8, 1.86, 2.12, 2.5, 2.54, 2.95, 3.12, 3.26, 3.5, 3.68, 3.95, 9], [872, 782, 778, 764, 750, 750, 790, 764, 766, 814, 802, 808, 962, 962, 936, 966, 940, 972, 972])
DAY = 14; VOM = (610, 3.0, 4.15)      # vòm: giữa, lúc dựng, lúc tan


def vien(P, c, x, y, sang=0., mo=1.):      # viên đá có quầng sáng cùng màu
    a = NG[c]; a = _nhuom(a, (255, 255, 255), sang) if sang > .02 else a; b = Image.new('RGBA', (64, 64)); b.paste(a, (16, 16)); quang(P, _nhuom(b, MAU4[c], .7), x, y, .95 * mo, 6); giua(P, b, round(x), round(y), mo)
def duong(P, c, f, t, a, b, dai=.13):      # đuôi sáng: chính viên đá nhòe dần theo đường vừa bay
    if not a <= t <= b + dai: return
    n = 12; s = np.array([1 - i / n for i in range(n)])
    for i in range(n - 1, 0, -1):
        w = t - i * dai / n
        if a <= w <= b: x, y = f(w); q = _nhuom(NG[c], MAU4[c], .55).resize((round(30 * (1 - .75 * i / n)),) * 2, Image.BILINEAR); giua(P, q, round(x), round(y), .5 * s[i] ** 1.2)
def bez(p, c, q, k): return tuple((1 - k) ** 2 * p[i] + 2 * k * (1 - k) * c[i] + k * k * q[i] for i in (0, 1))
def da(P, t, c, t0, th, td, tu, cham, dich, vong=None):      # một viên: rơi từ vết nứt -> rìu đánh trúng -> bay vào địch
    roi = lambda w: (lambda k: (tu[0] + (cham[0] - tu[0]) * k, tu[1] + (cham[1] - tu[1]) * k ** 1.9))(np.clip((w - t0) / (th - t0), 0, 1)); v = vong or ((cham[0] + dich[0]) / 2, (cham[1] + dich[1]) / 2 - 14); bay = lambda w: bez(cham, v, dich, float(np.clip((w - th) / (td - th), 0, 1)))
    duong(P, c, roi, t, t0, th); duong(P, c, bay, t, th, td, .15)
    if t0 <= t < th: vien(P, c, *roi(t), sang=.8 * (1 - tron(t, t0, t0 + .14)), mo=tron(t, t0, t0 + .1))
    elif th <= t < td: vien(P, c, *bay(t), sang=.7 * np.exp(-(t - th) / .05))
def xe(P, t, x):      # nhát hất phóng một vệt sáng thẳng lên, trời toạc ra ở đầu vệt
    w = t - .44
    if 0 <= w < .34: a = np.array(_nhuom(hu8('cot', 0), (255, 240, 190), .6))[40:200, 84:168].astype(float); h_, y, x_ = 160, *np.mgrid[:160, :84]; k = 1 - y / h_; m = np.clip((15 * (1 - .8 * tron(w, .1, .34)) - np.abs(x_ - 42)) / 7, 0, 1) * np.clip((tron(w, 0, .09) * 1.3 - k) * 5, 0, 1) * np.clip(k * 5, 0, 1) * np.clip((1.25 - tron(w, .12, .34) * 1.4 - (1 - k)) * 3, 0, 1); a[..., 3] *= m; a = Image.fromarray(a.clip(0, 255).astype('uint8')); quang(P, a, x, CY + 156, .8, 6); giua(P, a, round(x), CY + 156)
def troi(P, t):      # vết nứt giữa không trung: toạc ra, cực quang trôi, rồi được khâu lại
    if not .46 <= t < 3.42: return
    mo_ = 1 - tron(t, .46, .74); dong_ = tron(t, 2.88, 3.36); a = noi('nut3', 15 * mo_) if mo_ > 0 else noi('nut3', 15.4 * dong_) if dong_ > 0 else noi('nut3q', ((t - .74) * 7) % 12)
    if mo_ == 0 and dong_ == 0: g = .5; a = Image.blend(noi('nut3', 0), a, .55)
    m = tron(t, .46, .52) * (1 - tron(t, 3.3, 3.42)); y = CY + 3 * np.sin(2.2 * t); quang(P, a, CX, y, .5 * m, 9); giua(P, a, CX, round(y), m)
def vom(P, t, cham=()):      # vòm men sứ nối chỉ vàng: kính trong, gân vàng và năm viên đá sáng rõ
    x, a_, b_ = VOM; w = t - a_
    if w < 0 or t > b_ + .5: return
    a = noi('vomt', 9.5 * (1 - tron(w, 0, .3))) if w < .3 else noi('vomq', ((w - .3) * 9) % 12) if t < b_ else noi('vomt', 12 * (t - b_) / .5); q = np.array(a).astype(float); c = q[..., :3]; kinh = (c.max(-1) - c.min(-1) < 72) & (c[..., 2] >= c[..., 0] - 6); yy = np.mgrid[:q.shape[0], :q.shape[1]][0]
    sang = sum(np.exp(-(t - h) / .1) for h in cham if t >= h); q[..., 3] *= np.where(kinh, .34 + .16 * min(1, sang), .95) * (1 - tron(t, b_ + .3, b_ + .5)); a = Image.fromarray(q.clip(0, 255).astype('uint8')); bb = 'vday'
    if bb not in _k: _k[bb] = _k[('h8', 'vomq')][0].getbbox()[3]
    y = GY + DAY - 2 * _k[bb] + a.height; quang(P, a, x, y, .3 + .35 * min(1, sang), 8); giua(P, a, x, y)
def chi(P, t, x, y):      # chỉ vàng phóng từ đầu rìu lên khâu trời
    w = t - 2.8
    if 0 <= w < .62: a = noi('chi', 11 * (w / .62) ** 1.1); m = tron(w, 0, .05); y_ = y - 2 * 160 + a.height; quang(P, a, x, y_, .5 * m, 6); giua(P, a, round(x), round(y_), m)
def no4(P, c, w, x, y, mo=1.): lua3(P, 'v_' + c, w, x, y, .36, mo, 7)
def vet4(P, t, dx=0):
    for s, b, k in VET4:
        if 0 <= t - s < .22 and tach(b, k)[1] is not None: v = tach(b, k)[1]; m = 1 - tron(t - s, .03, .22); x, y = round(XN4(s) + dx) - 208, round(GY - ZN4(s)) - 416; quang(P, v, x + v.width, y + v.height, .5 * m, 5); dan(P, v, x, y, m)
def cham_(i, dx=0): return (XN4(H[i]) + dx + (122, 96, 112, 104, 112)[i], GY - (78, 52, 98, 176, 76)[i])
def tu_(i): return (CX + (-40, 70, -90, 100, 6)[i], CY + (24, 20, 14, 14, 30)[i])
NEM = [('do', .56, 1.02), ('lam', .74, 1.19), ('trang', 1.0, 1.45), ('luc', 1.38, 1.86), ('vang', 1.86, 2.52)]


def pvp4(P, t):
    xn, zn, xd = XN4(t), ZN4(t), XD4(t); bong_dat(P, xn, zn); bong_dat(P, xd, 0); D = [(930, GY - 14), (XD4(1.19) - 74, GY - 84), (XD4(1.45), GY - 64), (XD4(1.86), GY - 66), (XD4(2.52) - 10, GY - 62)]
    for s, b, k in DI4:      # vệt đao của hắn
        if b == DA and 0 <= t - s < .2 and k not in (13, 18) and tach(b, k)[1] is not None: v = ImageOps.mirror(tach(b, k)[1]); m = .85 * (1 - tron(t - s, .03, .2)); dan(P, v, round(XD4(s)) - 2 * (v.width - 105), GY - 416, m)
    trung = [(td, c) for (c, _, td), i in zip(NEM, range(5)) if i in (2, 3, 4) and 0 <= t - td < .3]; n_, mau = (.6 * np.exp(-(t - trung[-1][0]) / .07), MAU4[trung[-1][1]]) if trung else (0, VANG); b, k = tai(DI4, t)
    if b == 'chay': a, q = _khung_dt('chay', int(t * 24), 'west'); dan(P, a, round(xd) - 2 * q[0], GY - 2 * q[1])
    else: ve_ng(P, b, k, xd, GY, 1, n_, mau)
    vom(P, t, (3.26, 3.68)); xe(P, t, xn + 66); vet4(P, t); b, k = tai(NU4, t); ve_ng(P, b, k, xn, GY - zn)
    for i, (c, t0, td) in enumerate(NEM): da(P, t, c, t0, H[i], td, tu_(i), cham_(i), D[i], (XD4(.95) - 6, GY - 196) if i == 0 else None)
    for i, (c, t0, td) in enumerate(NEM): lua3(P, 'no', t - H[i], *cham_(i), .2, .6, 3.5); no4(P, c, t - td, D[i][0], D[i][1] - (26 if i == 0 else 0))
    lua3(P, 'nol', t - NEM[4][2], D[4][0] + 10, GY - 92, .5, .85); chi(P, t, xn + 32, GY - 134); [lua3(P, 'no', t - h, 806, GY - y, .3, .9, 4.5) for h, y in ((3.26, 80), (3.68, 70))]


QA = [742, 812, 886]
def pve4(P, t):
    dx = -10; xn, zn = XN4(t) + dx, ZN4(t); bong_dat(P, xn, zn); DG = [[(NEM[0][2] - .08, 60, 54, 0), (NEM[3][2], 46, 0, 3), (NEM[4][2], 60, 34, 4)], [(NEM[1][2], 34, 0, 1), (NEM[4][2] + .03, 104, 46, 4)], [(NEM[2][2] + .02, 40, 30, 2), (NEM[4][2] + .06, 110, 38, 4)]]; Q = []
    for j in range(3):
        x = QA[j] + (1 - tron(t, 0, .7)) * (90 + 30 * j) - 26 * tron(t, .9, 1.7); z = 0; pu = None; n_ = 0; mau = VANG
        for s, xa, cao, c in DG[j]:
            w = t - s
            if w >= 0: x += xa * tron(w, 0, .26); z += cao * np.sin(np.pi * np.clip(w / .34, 0, 1)); pu = (6 + min(3, int(w / .09)) if w < .62 else None) if c == 4 else (2 + min(2, int(w / .09)) if w < .3 else None); n_ = .7 * np.exp(-w / .08); mau = MAU4[NEM[c][0]]
        bat = 3.3 + .14 * j; x += (852 + 60 * j - x) * tron(t, 3.0, bat) if t < bat else (852 + 60 * j - x) + 52 * tron(t, bat, bat + .24)
        if 0 <= t - bat < .3: pu = 2 + min(2, int((t - bat) / .09))
        Q.append((x, z, pu, n_, mau, bat)); bong_dat(P, x, z, .9)
    for j, (x, z, pu, n_, mau, _) in enumerate(Q): a = quai(j, int(t * 9 + j) % 4 if pu is None else pu, pu is not None); a = _nhuom(a, mau, n_) if n_ > .03 else a; dan(P, a, round(x) - 96, round(GY - z) - 130)
    vom(P, t, [q[5] for q in Q]); xe(P, t, xn + 66); vet4(P, t, dx); b, k = tai(NU4, t); ve_ng(P, b, k, xn, GY - zn); D = [(QA[0] - 4, GY - 44), (QA[1] - 14, GY - 44), (QA[2] - 20, GY - 44), (QA[0] + 34, GY - 44), (QA[1] + 20, GY - 50)]
    for i, (c, t0, td) in enumerate(NEM): da(P, t, c, t0, H[i], td - (.08 if i == 0 else 0), tu_(i), cham_(i, dx), D[i])
    for i, (c, t0, td) in enumerate(NEM): lua3(P, 'no', t - H[i], *cham_(i, dx), .2, .6, 3.5); no4(P, c, t - td + (.08 if i == 0 else 0), *D[i])
    lua3(P, 'nol', t - NEM[4][2], D[4][0], GY - 92, .5, .85); chi(P, t, xn + 32, GY - 134); [lua3(P, 'no', t - q[5], 806, GY - 40 - 26 * j, .26, .7, 4.5) for j, q in enumerate(Q)]


def rung4(t): w = t - NEM[4][2]; return (0, 0) if w < 0 else (4 * np.sin(w * 46) * np.exp(-w / .12), 4 * np.sin(w * 52 + .6) * np.exp(-w / .12))
def khung4(k):
    t = k * D3; hai = t >= TT; u = t - TT if hai else t; m = nen_map(); P = m.copy(); a, b = (425 + 60 * u, 866 - 60 * u) if not hai else (380 + 50 * u, 900 - 50 * u); khach(P, 'moc_gay_nam', 5, int(t * 12), round(a), 430, 1); khach(P, 'tho_dan_nu', 5, int(t * 12), round(b), 470)
    troi(P, u); (pve4 if hai else pvp4)(P, u); khach(P, 'thuy_truong_nu', 2, int(t * 8), 1118, 600); dx, dy = (round(q) for q in rung4(u))
    if dx or dy: P = Image.fromarray(np.pad(np.array(P), ((12, 12), (12, 12), (0, 0)), mode='edge')[12 - dy:732 - dy, 12 - dx:1292 - dx])
    for q in HUD: P.paste(m.crop(q), q[:2])
    P = P.convert('RGB'); ImageDraw.Draw(P).text((400, 18), 'Đánh quái' if hai else 'Đánh người', font=F1, fill=(255, 224, 130), stroke_width=3, stroke_fill=(20, 12, 10)); return P
m3.BM3 = BM4 = R9 + 'bang_mau.png'
def khung4q(k): return khung4(k).quantize(palette=_k.setdefault('bm4', Image.open(BM4)) if 'bm4' not in _k else _k['bm4'], dither=0)


if __name__ == '__main__':
    n = int(2 * TT / D3); soi = len(sys.argv) > 2; I = [int(x) for x in sys.argv[1].split(',')] if soi else list(range(n))
    with ProcessPoolExecutor(6 if soi else 11) as ex:
        if not soi: M = list(ex.map(khung4, [30, 42, 52, 61, 74, 90, 96, 115, 128, 145, 166, 190, 212, 290, 300, 330, 364, 410])); V = Image.new('RGB', (1280, 720 * len(M))); [V.paste(a if j % 2 else a.crop((420, 60, 1060, 600)).resize((1280, 720), 0), (0, 720 * j)) for j, a in enumerate(M)]; m3.luu_bang(V)
        L = list(ex.map(khung4 if soi else khung4q, I, chunksize=1 if soi else 4))
    if soi:
        V = Image.new('RGB', (4 * 480, -(-len(L) // 4) * 400))
        for j, a in enumerate(L): V.paste(a.crop((380, 40, 1052, 600)).resize((480, 400), Image.LANCZOS), (j % 4 * 480, j // 4 * 400)); ImageDraw.Draw(V).text((j % 4 * 480 + 4, j // 4 * 400 + 374), str(I[j]), font=F2, fill='red')
        V.save(sys.argv[2])
    else:
        with ProcessPoolExecutor(2) as ex: list(ex.map(rn.luu, [(L, f'gen_ai/tong_hop/riu_nu_chieu4_phac{e}.gif', ms) for e, ms in (('', 20), ('_cham', 60))]))
