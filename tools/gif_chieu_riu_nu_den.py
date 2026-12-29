"""Rìu nữ chiêu 5 "Đèn Kéo Quân" đủ ba hướng (user duyệt bản phác hướng ngang 24/12, tướng mặt uy nghi). Hướng ngang = nguyên tools/phac_riu_nu_den.py; xuống / lên: dáng + lính + tướng của tools/chieu_riu_nu_den.py, cùng mốc thời gian.
   python tools/gif_chieu_riu_nu_den.py [khung,.. ảnh soi east|south|north]  -> gen_ai/tong_hop/riu_nu_chieu5_nguoi.gif, _quai.gif, _nguoi_cham.gif"""
import sys; sys.path.insert(0, 'tools')
import phac_riu_nu_den as pd, gif_chieu_riu_nu_bung as g6
from phac_riu_nu_den import *
from phac_riu_nu_den import _k, _nhuom, _khung_dt, _ma, _sach
from gif_chieu_riu_nu_bung import bong6, nguoi6
R14 = 'gen_ai/ket_qua/tho/rnu14/'
for _t in ('lks', 'lkn', 'lcs', 'lcn', 'tgs', 'tgn'): _k[('h8', _t)] = [bong_nguoi(Image.open(f'{R14}d_{_t}/{f}')) for f in sorted(os.listdir(f'{R14}d_{_t}'))]
_k[('h8', 'chs')] = [Image.open(f'{R14}d_chs/{f}').convert('RGBA') for f in sorted(os.listdir(f'{R14}d_chs'))]
_d0 = pd.den_
def den_(t):      # vòng đèn giống nhau cho cả ba hướng: tính một lần mỗi thời điểm
    if _k.get('dt') != round(t, 4): _k['dt'] = round(t, 4); _k['dv'] = _d0(t)
    return _k['dv'].copy()
pd.den_ = den_
A_ = lambda ten: '../kn5/' + ten
XS, XN_, GS, LN = A_('k_xung/south_1'), A_('k_xung/north_1'), A_('g_khai/south_2'), A_('k_lenhn/north_1'); LS, GN = A_('k_lenh/south_2'), A_('g_khai/north_2')
def khuc(b, ks, t0, t1): d = (t1 - t0) / len(ks); return [(t0 + i * d, b, k) for i, k in enumerate(ks)]      # các khung chia đều trong khoảng t0..t1
NUD = {'south': khuc(XS, (5, 6, 7, 8, 5, 6), 0, S1 - .17) + khuc(LS, (1, 2, 3), S1 - .17, S1) + khuc(LS, (5, 5, 6, 7, 8), S1, S1 + .27) + khuc(XS, (7, 8, 5, 6, 7, 8), S1 + .27, S2 - .06) + khuc(XS, (9,), S2 - .06, S2) + khuc(XS, (11, 12, 13, 14, 18, 19, 20), S2, S3) + khuc(XS, (16, 16, 18, 19, 20, 21, 22), S3, S4) + khuc(XS, (24, 25, 26, 25), S4, DA5)
                + khuc(GS, (3, 4, 5, 6, 7, 8, 9, 10), DA5, CAT5 - .03) + khuc(GS, (11,), CAT5 - .03, CAT5) + khuc(GS, range(13, 26), CAT5, CAT5 + .96) + khuc(GS, (26, 27, 28, 29, 30, 34), CAT5 + .96, CAT5 + 1.32) + [(CAT5 + 1.32, GS, 40)],
       'north': khuc(XN_, (4, 5, 6, 7, 8, 5), 0, S1 - .15) + khuc(LN, (1, 2, 3), S1 - .15, S1) + khuc(LN, (15, 14, 14, 14, 15), S1, S1 + .27) + khuc(XN_, (9, 5, 6, 7, 8, 5), S1 + .27, S2 - .05) + khuc(XN_, (9,), S2 - .05, S2) + khuc(XN_, (10, 11, 14, 15, 16, 17, 18), S2, S3 - .04) + khuc(XN_, (20,), S3 - .04, S3) + khuc(XN_, (21, 22, 23, 23), S3, S4 - .09) + khuc(XN_, (24, 25), S4 - .09, S4) + khuc(XN_, (28, 29, 30, 31), S4, DA5)
                + khuc(GN, (3, 4, 5, 6, 7, 8, 9, 9), DA5, CAT5 - .03) + khuc(GN, (9,), CAT5 - .03, CAT5) + khuc(GN, range(15, 27), CAT5, CAT5 + .96) + khuc(GN, (27, 28, 29, 30, 33, 34), CAT5 + .96, CAT5 + 1.32) + [(CAT5 + 1.32, GN, 40)]}
FS, FN, BS, BN = A_('f_danh/south_1'), A_('f_danh/north_1'), A_('f_bay/south_1'), A_('f_bay/north_1')
# đối thủ quay mặt về phía cô: cô nhìn xuống thì địch quay lưng (bộ north), cô nhìn lên thì địch quay mặt (bộ south)
DID = {'south': [(0, 'chay', 0)] + khuc(FN, (5, 6), S1 - .125, S1) + khuc(FN, (3, 3, 3, 10, 10), S1, S2 - .2) + khuc(FN, (10, 10, 10), S2 - .2, S2) + khuc(FN, (14, 14, 14, 15), S2, S3 - .06) + khuc(FN, (17,), S3 - .06, S3) + khuc(FN, (18, 18, 28), S3, S4 - .1) + khuc(FN, (30, 30), S4 - .1, S4) + khuc(FN, (3, 3, 28), S4, CD5) + khuc(BN, (1, 2, 3, 3, 4, 4), CD5, CAT5 + .04) + khuc(BN, (8, 8, 8, 10, 11), CAT5 + .04, CAT5 + .42) + khuc(BN, range(12, 32), CAT5 + .42, CAT5 + 1.7) + [(CAT5 + 1.7, BN, 32)],
       'north': [(0, 'chay', 0)] + khuc(FS, (1, 2), S1 - .125, S1) + khuc(FS, (6, 7, 8, 9), S1, S2 - .06) + khuc(FS, (9,), S2 - .06, S2) + khuc(FS, (13, 14, 13, 14), S2, S3 - .02) + khuc(FS, (16, 17, 16, 20), S3, S4 - .1) + khuc(FS, (29, 30), S4 - .1, S4) + khuc(FS, (34, 34, 34), S4, CD5) + khuc(BS, (2, 3, 4, 3, 4), CD5, CAT5 + .04) + khuc(BS, (8, 8, 9, 10, 11), CAT5 + .04, CAT5 + .42) + khuc(BS, range(12, 32), CAT5 + .42, CAT5 + 1.7) + [(CAT5 + 1.7, BS, 32)]}
VETD = {'south': [(S1, LS, 4), (S3, XS, 15), (S4, XS, 23)], 'north': [(S1, LN, 4), (S4, XN_, 26)]}; DVOD = {'south': [(S2 - .02, FN, 11), (S3 - .02, FN, 16)], 'north': [(S2 - .02, FS, 10), (S3 - .02, FS, 15)]}
NEO = {'south': (128, 184), 'north': (128, 216)}; DAU = {'south': 1, 'north': -1}; XCO, XDICH, XG = 630, 712, 676; DYV = {'south': -28, 'north': -60}      # DYV: dời vòng đèn cho ôm cả hai người
CHAN = {LS: -4, XS: -10, GS: -10, XN_: 36, LN: 0, GN: -8, BN: 14, BS: 4}      # AI vẽ người trôi khỏi mặt đất: mỗi bộ dáng dời một khoảng cố định cho bàn chân chạm bóng
def yco(H, t): s = .3 * (XN5(t) - 392); return 374 + s if H == 'south' else 592 - s
def ydi(H, t): return yco(H, t) + DAU[H] * (.5 * (XD5(t) - XN5(t)) + (22 if H == 'south' else 46) * tron(t, CAT5 + .04, CAT5 + .5))
def dich(P, dy, f): Q = Image.fromarray(np.roll(np.array(P), -dy, 0)); f(Q); P.paste(Image.fromarray(np.roll(np.array(Q), dy, 0)))
def mep_doc(a, r, h): return chay_mep(a.transpose(Image.TRANSPOSE), r, h).transpose(Image.TRANSPOSE) if r < .995 else a


# kỵ binh: (hiện, tan, sprite, x, y chân, pha, chiều tan). Lính đi cùng chiều cô, riêng người thứ ba đánh vòng lại từ phía sau địch
def _r(c, a, b, ten, xs, ys, ph, h): return c - a, c + b, ten, PC([c - a, c, c + .4], xs), PC([c - a, c - .06, c + .4], ys), ph, h
RD = {'south': [_r(E2, .5, .36, 'lks', [812, 806, 822], [404, 548, 640], 3, 1), _r(E3, .46, .34, 'lcs', [540, 560, 566], [404, 556, 640], 9, 1), _r(E4, .42, .36, 'lkn', [836, 812, 800], [640, 566, 414], 6, -1)],
      'north': [_r(E2, .5, .36, 'lkn', [812, 806, 800], [622, 470, 370], 3, -1), _r(E3, .46, .34, 'lcn', [536, 556, 566], [622, 466, 370], 9, -1), _r(E4, .42, .36, 'lks', [828, 812, 818], [370, 440, 600], 6, 1)]}
for _H, _h in (('south', 's'), ('north', 'n')):
    for _i in (0, 1): _a, _b = pd._m0 + .03 * _i, pd._m1 + .03 * _i; RD[_H].append((_a, _b, ('lk', 'lc')[_i] + _h, PC([_a, _b], [(520, 838)[_i], (620, 720)[_i]]), PC([_a, _b], [420, 456] if _H == 'south' else [616, 540]), 4 * _i, DAU[_H]))
def kyd(P, t, R_):
    t0, t1, ten, fx, fy, ph, h = R_
    if not t0 <= t < t1: return
    r = min(tron(t, t0 - .02, t0 + .16) * 1.05, 1.05 * (1 - tron(t, t1 - .3, t1))); a = mep_doc(noi2(ten, (t * 25 + ph) % 16), r, h); x, y = fx(t), fy(t) - 224; quang(P, _nhuom(a, (255, 190, 80), .85), x, y, .5 * min(1, r), 5); giua(P, a, round(x), round(y))
def tuongd(P, t, H):
    w = t - CAT5; t0 = DA5 + .12
    if t < t0 or w > .98: return
    k = np.interp(t, [t0, CAT5 - .1, CAT5 - .03], [0, 3.4, 4]) if w < -.02 else 4 if w < 0 else 6 if w < .055 else np.interp(w, [.055, .12, .9], [7, 8, 20]); a = ImageOps.mirror(_k[('h8', 'tg' + H[0])][int(round(k))]); r = 1.05 * (tron(t, t0, t0 + .3) if w < 0 else 1 - tron(w, .42, .96)); a = mep_doc(a, r, 1)
    x, y = 672, yco(H, min(t, CAT5 + .3)) + (-6 if H == 'south' else 0) - 224; quang(P, _nhuom(a, (255, 190, 80), .9), x, y, .55 * min(1, r), 7); giua(P, a, x, round(y))
def chemd(P, t, H):
    w = t - CAT5 + .02
    if not 0 <= w < .5: return
    q = np.array(noi2('chs', 6.6 * tron(w, .13, .5))).astype(float); u = 1 - np.mgrid[:256, :256][1] / 256; q[..., 3] *= np.clip((tron(w, -.03, .06) * 1.3 - u) * 6, 0, 1) * (1 - tron(w, .34, .5)); im = Image.fromarray(q.clip(0, 255).astype('uint8')); im = im if H == 'south' else ImageOps.flip(im)
    x, y = XG, yco(H, CAT5 + .1) + (34 if H == 'south' else -78); quang(P, _nhuom(im, (255, 196, 84), .5), x, y, .7 * (1 - tron(w, .2, .5)), 9); giua(P, im, x, round(y))
def vetd(P, t, H):
    for s, b, k in VETD[H]:
        v = tach(b, k)[1]
        if 0 <= t - s < .28 and v is not None: m = 1 - tron(t - s, .06, .28); x, y = XCO - 2 * NEO[H][0], round(yco(H, s)) + CHAN[b] - 2 * NEO[H][1]; quang(P, v, x + v.width, y + v.height, m, 6); dan(P, v, x, y, m)
CHD = [(S1, 0, .5, -66, 1.), (S2, 0, .55, -56, .9), (E2, 1, 1, -84, .8), (S3, 0, .55, -60, .9), (E3, 1, 1, -90, .8), (S4, 0, .55, -56, .9), (E4, 2, 1, -84, .8)]


def coi(P, H, t, yn): b, k = tai(NUD[H], t); dan(P, cam(b, k), XCO - 2 * NEO[H][0], round(yn + CHAN[b]) - 2 * NEO[H][1])
def nend(P, t, H):
    dich(P, DYV[H], lambda Q: (anh_den(Q, t), den(Q, t)))
    for q in sorted(RD[H], key=lambda q: q[4](min(max(t, q[0]), q[1]))): kyd(P, t, q)
    tuongd(P, t, H); chemd(P, t, H)
def pvpd(P, t, H):
    yn, yd = yco(H, t), ydi(H, t); nend(P, t, H); bong6(P, XCO, yn); bong6(P, XDICH, yd); n_ = max([.4 * np.exp(-(t - c) / .06) for c in (E2, E3, E4) if t >= c] + [.18 * np.exp(-(t - CAT5 - .03) / .07) if t > CAT5 + .03 else 0])
    hh = {'south': 'north', 'north': 'south'}[H]; yy_ = yd - ZD5(t); dichthu = lambda: dich_thu(P, t, hh, XDICH, yy_, n_, 'n'); dich_thu(P, t, hh, XDICH, yy_, 0, 'v')
    co = lambda: coi(P, H, t, yn); vetd(P, t, H); [f() for f in ((co, dichthu) if H == 'south' else (dichthu, co))]      # vệt chém nằm dưới người, không che mặt ai
    for c, loai, f, dy, m in CHD: x = XCO + (XDICH - XCO) * f + (0, 24, 24)[loai]; y = yco(H, c) + (ydi(H, c) - yco(H, c)) * f; lua3(P, 'no', t - c, x, y + dy, .26, m, 4)
    d = 1 - .07 * sum(t > c + .04 for c in (E2, E3, E4)) - .45 * tron(t, CAT5 + .03, CAT5 + .08); mau_(P, XDICH, yd - ZD5(t) - 140 - cao_dt(t), d, max(d, 1 - .07 * sum(t > c + .4 for c in (E2, E3, E4)) - .45 * tron(t, CAT5 + .6, CAT5 + 1.1)))
QD = [(0, 566, 0), (1, 640, 26), (2, 716, 4), (1, 792, 24)]
def pved(P, t, H):
    s = DAU[H]; yn = yco(H, t); nend(P, t, H); L = []; NO, D = [], []; bong6(P, XCO, yn)
    for j, (loai, x0, d0) in enumerate(QD):
        y = yco(H, CAT5 - .1) + s * (76 + d0) + s * ((1 - tron(t, 0, S1 - .04)) * (70 + 16 * j) - 26 * (1 - tron(t, S1, S4))); x = x0 + 8 * np.sin(4.2 * t + 1.7 * j); z = 5 * abs(np.sin(6 * t + j)) if S1 < t < CAT5 else 0.; pu = None; n_ = 0
        for c, i in HQ5:
            if i == j:
                w = t - c; NO.append((c, x, y)) if 0 <= w < .26 else 0; n_ = max(n_, .36 * np.exp(-w / .07) if w >= 0 else 0); y += s * 14 * tron(w, 0, .08) * (1 - tron(w, .12, .32)); z += 26 * np.sin(np.pi * np.clip(w / .24, 0, 1)) if c not in CS5 else 0; pu = 2 + min(2, int(w / .08)) if 0 <= w < .24 else pu
        w = t - CAT5 - .03 - .025 * (3 - j)
        if w > 0: n_ = .16 * np.exp(-w / .07); y += s * (44, 34, 48, 36)[j] * (1.1 if H == 'south' else 1.8) * tron(w, 0, .5) ** .8; x += (-46, -16, 20, 52)[j] * tron(w, 0, .5) ** .8; z = (74, 40, 92, 54)[j] * np.sin(np.pi * np.clip(w / (.42 + .04 * j), 0, 1)); pu = 2 + min(2, int(w / .12)) if w < .36 else 6 + min(3, int((w - .36) / .08))
        z = max(0, z); bong6(P, x, y, .9); a = quai(loai, int(t * 9 + j) % 4 if pu is None else pu, pu is not None); a = _nhuom(a, (255, 246, 214), n_) if n_ > .03 else a; L.append((y, lambda a=a, x=x, y=y, z=z: dan(P, a, round(x) - 96, round(y - z) - 130))); D.append((x, y - z - 104, max(.04, 1 - .16 * sum(t > c + .04 for c, i in HQ5 if i == j) - .62 * tron(t, CAT5 + .03, CAT5 + .08))))
    L.append((yn, lambda: coi(P, H, t, yn)))
    vetd(P, t, H)
    for _, f in sorted(L, key=lambda q: q[0]): f()
    for c, x, y in NO: lua3(P, 'no', t - c, x, y - 58, .26, .85, 4)
    for x, y, d in D: mau_(P, x, y, d, d, 48)


def khungd(k, H):
    ut = k * D3; hai = ut >= TK5; u = ut - TK5 if hai else ut; t = bai5(u); m = nen_map(); P = m.copy()
    if H == 'east': khach(P, 'moc_gay_nam', 5, int(ut * 12), round(332 - 26 * u), 430); khach(P, 'tho_dan_nu', 5, int(ut * 12), round(1016 + 34 * u), 470, 1); (pve5 if hai else pvp5)(P, t)
    else: khach(P, 'moc_gay_nam', 5, int(ut * 12), round(300 + 14 * u), 420, 1); khach(P, 'tho_dan_nu', 5, int(ut * 12), round(1050 - 14 * u), 480); (pved if hai else pvpd)(P, t, H)
    dx, dy = (round(q) for q in rung5(t))
    if dx or dy: P = Image.fromarray(np.pad(np.array(P), ((12, 12), (12, 12), (0, 0)), mode='edge')[12 - dy:732 - dy, 12 - dx:1292 - dx])
    for q in HUD: P.paste(m.crop(q), q[:2])
    return P.convert('RGB')
OD = {'east': (392, 1024), 'south': (360, 992), 'north': (360, 992)}; TEN = {'east': 'ngang', 'south': 'xuống', 'north': 'lên'}; Y0, Y1 = 30, 650; WD = sum(b - a for a, b in OD.values())
def khung_ba(k):
    W = Image.new('RGB', (WD, Y1 - Y0)); x = 0
    for H, (a, b) in OD.items(): W.paste(khungd(k, H).crop((a, Y0, b, Y1)), (x, 0)); ImageDraw.Draw(W).text((x + 12, 8), ('Đánh quái, ' if k * D3 >= TK5 else 'Đánh người, ') + TEN[H], font=F2, fill=(255, 224, 130), stroke_width=3, stroke_fill=(20, 12, 10)); x += b - a
    return W
pd.BM5 = R14 + 'bang_mau.png'
def khung_q(k): b = _k['bmd'] if 'bmd' in _k else _k.setdefault('bmd', Image.open(pd.BM5)); N = int(round(TK5 / D3)); return [khung_ba(q).quantize(palette=b, dither=0) for q in (k, N + k)]      # người + quái cùng lúc: vòng đèn chỉ tính một lần
def _soi(v): return khungd(*v)


if __name__ == '__main__':
    N = int(round(TK5 / D3))
    if len(sys.argv) > 2:
        I = [int(x) for x in sys.argv[1].split(',')]; H = sys.argv[3]; a_, b_ = OD[H]; w_ = (b_ - a_) * 3 // 4; h_ = (Y1 - Y0) * 3 // 4; c = 4
        with ProcessPoolExecutor(4) as ex: L = list(ex.map(_soi, [(k, H) for k in I]))
        V = Image.new('RGB', (c * (w_ + 4), -(-len(L) // c) * (h_ + 4)))
        for j, a in enumerate(L): V.paste(a.crop((a_, Y0, b_, Y1)).resize((w_, h_), Image.LANCZOS), (j % c * (w_ + 4), j // c * (h_ + 4))); ImageDraw.Draw(V).text((j % c * (w_ + 4) + 4, j // c * (h_ + 4) + 2), str(I[j]), font=F2, fill='yellow')
        V.save(sys.argv[2])
    else:
        C = [12, 30, 48, 63, 86, 104, 118, 126, 132, 150, 170, 210]
        with ProcessPoolExecutor(12) as ex: M = list(ex.map(khung_ba, C + [N + c for c in C[2:10]])); V = Image.new('RGB', (WD, (Y1 - Y0) * len(M))); [V.paste(a, (0, (Y1 - Y0) * j)) for j, a in enumerate(M)]; bang5(V); L = list(ex.map(khung_q, range(N), chunksize=2))
        b = 'gen_ai/tong_hop/riu_nu_chieu5'
        with ProcessPoolExecutor(3) as ex: list(ex.map(rn.luu, [([q[0] for q in L], b + '_nguoi.gif', 20), ([q[1] for q in L], b + '_quai.gif', 20), ([q[0] for q in L], b + '_nguoi_cham.gif', 60)]))
