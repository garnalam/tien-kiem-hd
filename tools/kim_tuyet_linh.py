"""Bản đồ Kim 8 - Tuyết Lĩnh, MAP CÓ QUÁI (ảnh chốt gen_ai/ban_do/kim/y_tuong/tuyet_linh_chot.png; bản phác user duyệt 29/12/2026:
   gen_ai/ban_do/kim/tuyet_linh/ban_phac_bo_cuc.png, số đo lấy từ bo_cuc.json).
   python -X utf8 tools/chay_dung.py tools/kim_tuyet_linh.py   ->  canh/kim/tuyet_linh/     (GIU_NEN=1: khỏi vẽ lại mặt đất)
   Ba tầng: chân núi 0, lưng núi 2,4, đỉnh 4,8 (trạm gác, chỗ nghỉ). Nam: cổng tây Đồng Tuyết Trắng. Đông: Hẻm Băng Lăng (chưa có, khóa). Đông bắc: vực băng.
   Chim ưng, hạc: tools/quai_tuyet_linh.py; hạc đứng trên đá: canh/hac.gd."""
from tho_chung import *
from ban_do import _qa, _quad_dinh, Atlas
import moc_chung, time, json
T0 = time.time(); moc = lambda t: print(f'{time.time() - T0:5.1f}s', t, flush=True)
KIM = G + '/gen_ai/ban_do/kim/'; AIC = KIM + 'chien_truong_co/ai/'; aC = lambda k: Image.open(AIC + k + '.png').convert('RGBA'); aK = lambda k: Image.open(KIM + k + '.png').convert('RGBA'); cat_ = lambda t: t.crop(t.getbbox())
OUT = G + '/canh/kim/tuyet_linh/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/kim/tuyet_linh/'
rng = np.random.default_rng(808); moc_chung.rng = rng; at = Atlas(4096)
CS = .839; W0, D0 = 132., 116.; ZO = 0.
nac = lambda v, n=5: np.round(np.clip(v, 0, 1) * n) / n
here = os.path.dirname(os.path.abspath(__file__))
def muon(t, a, b): s = open(os.path.join(here, t), encoding='utf8').read(); i = s.index(a); exec(s[i:s.index(b, i)], globals())      # mượn nguyên một đoạn của map khác
muon('kim_kiem_trung_chan.py', 'def cua_so(', 'def f0('); muon('kim_chien_truong_co.py', 'def _gay(', 'def _khe('); muon('kim_bang_ho.py', 'def st(X, Z, ds)', 'def f0(')

# ======================== bố cục ========================
BC = json.load(open(KIM + 'tuyet_linh/bo_cuc.json', encoding='utf8')); YT1, YT2, YT3 = BC['cao']; YV = -8.
THANG = [tuple(t[0]) for t in BC['thang']]; B1, DOC_T, B2 = THANG                             # bậc đá chân-lưng, dốc tuyết chân-lưng, bậc đá lưng-đỉnh: x0 z0 x1 z1
DUONG = BC['duong']; DUONG[0] = [[0, 58]] + DUONG[0]; DUONG[1] = DUONG[1] + [[66, 16.2]]
QUAI_ = {'Sói Tuyết': 'soi', 'Quỷ Nhỏ': 'quy', 'Chim Ưng': 'chim_ung'}; VUNG = [(QUAI_[v[0]], *v[1:6]) for v in BC['vung']]; TH = [(x, z, QUAI_[v[0]]) for v, ds in zip(BC['vung'], BC['quai']) for x, z in ds]
KHE = BC['khe']; DEN_ = [(-2.8, 24, 1), (6.6, 14, -1), (-14.6, -9, 1), (5, -22.6, -1), (31, 13.4, 1), (-29.4, 14.6, -1)]; HAC = BC['hac']; TO = BC['to']; THAP = (11., -31.); LUA_H = (1., -31.); THUNG_ = (16.9, -30.0)
RAO = [([(-4.4, -17.0), (3, -15.9), (10, -14.9), (18, -14.7), (25, -15.9), (28.4, -18.4), (29.2, -23), (28.6, -28), (26.6, -32)], 3), ([(-14.4, -22.6), (-14.4, -28.4), (-13.4, -32.6), (-10, -35.2)], 3), ([(8.6, 4.9), (16, 4.9), (22, 3.9), (26, 2.3)], 2), ([(-1.2, 4.9), (-9, 4.7), (-17, 5.2), (-27.6, 6.0)], 2), ([(33.2, 10.4), (38, 11.0), (44.4, 11.2)], 1), ([(-4.6, 35.2), (-8.4, 34.2)], 1), ([(4.6, 35.2), (8.4, 34.2)], 1)]
hcn = lambda x0, z0, x1, z1: [(x0, z0), (x1, z0), (x1, z1), (x0, z1)]

# ======================== lưới độ cao, chỗ đi được (0.125 một ô = 3 điểm ảnh) ========================
BX0, BZ0, BW, BD, BS = -66., -58., W0, D0, .125; bh, bw = round(BD / BS), round(BW / BS); by, bx = np.mgrid[0:bh, 0:bw]; bx, bz = ((bx + .5) * BS + BX0).astype(np.float32), ((by + .5) * BS + BZ0).astype(np.float32)
def na(ds):
    im = Image.new('L', (bw, bh)); D = ImageDraw.Draw(im); [D.polygon([((x - BX0) / BS, (z - BZ0) / BS) for x, z in V], fill=1) for V in ds]; return np.array(im) > 0
co_dau = lambda m: ((nd.distance_transform_edt(m) - nd.distance_transform_edt(~m)) * BS).astype(np.float32)      # > 0 trong mặt nạ
lan_m = na([hcn(-4.1, 34, 4.1, 58), hcn(44, 12.7, 66, 19.4)]); dinh_m = na([BC['dinh']]); lung_m = na([BC['lung']]) & ~dinh_m; chan_m = (na([BC['chan']]) & (bx < 45.6)) & ~dinh_m & ~lung_m | lan_m & ~lung_m
TANG = np.where(dinh_m, 3, np.where(lung_m, 2, np.where(chan_m, 1, 0))); VUC = (TANG == 0) & (bx > 26) & (bz < 11.6) & (bz > -44); VUC |= (TANG == 0) & (bx > 44) & (bz < 11.6); DVUC = co_dau(VUC)
_i = nd.distance_transform_edt((TANG == 0), return_distances=False, return_indices=True); GAN = TANG[tuple(_i)]; HN = np.array([0, YT1, YT2, YT3], np.float32)[GAN]                    # tầng gần nhất
trong_o = lambda o, d=0., e=0.: na([hcn(o[0] - d, o[1] - e, o[2] + d, o[3] + e)])
doc_ = lambda o, y0, y1: y0 + (y1 - y0) * np.clip((o[3] - bz) / (o[3] - o[1]), 0, 1)           # thấp ở phía nam, cao dần lên phía bắc
MB, MD, MB2 = trong_o(B1), trong_o(DOC_T), trong_o(B2); TREN2, TREN3 = lung_m | dinh_m, dinh_m
RD = 1.25; ke = ((nd.distance_transform_edt(~TREN2) * BS < RD) & ~TREN2) | ((nd.distance_transform_edt(~TREN3) * BS < RD) & ~TREN3); ke &= ~(trong_o(B1, -.2, .6) | trong_o(DOC_T, -.2, .6) | trong_o(B2, -.2, .6))      # dải đá dưới chân vách giữa hai tầng
DIM = (TANG > 0) & ~ke & ~(lan_m & ((bz > 41.4) | (bx > 46.4))); DI = co_dau(DIM); SACH = (TANG > 0) | lan_m; SD_S = co_dau(SACH)
HD = HN.copy()
for o, y0, y1 in ((B1, YT1, YT2), (DOC_T, YT1, YT2), (B2, YT2, YT3)): s_ = trong_o(o, .15); HD[s_] = doc_(o, y0, y1)[s_]
HNHIN = HN.copy(); s_ = trong_o(DOC_T, .7); q = np.clip((trong_o(DOC_T, .7) * 1. - 0), 0, 1); HNHIN[s_] = np.maximum(HN, doc_(DOC_T, YT1, YT2) * np.interp(np.abs(bx - (DOC_T[0] + DOC_T[2]) / 2), [(DOC_T[2] - DOC_T[0]) / 2 - .1, (DOC_T[2] - DOC_T[0]) / 2 + .7], [1, 0]))[s_]; HNHIN[MD] = HD[MD]
for o, y0, y1 in ((B1, YT1, YT2), (B2, YT2, YT3)): s_ = trong_o(o, .3); HNHIN[s_] = np.minimum(HN, doc_(o, y0, y1) - .5)[s_]; s_ = s_ & (HN <= y0 + .01); HNHIN[s_] = y0
_go = nd.gaussian_filter(np.random.default_rng(4).standard_normal((bh // 6 + 1, bw // 6 + 1)), 2.2); _go = nd.zoom(_go / _go.std(), 6, order=1)[:bh, :bw]; HNHIN = HNHIN.astype(np.float32); HNHIN[DVUC > .35] = (YV + .35 * _go)[DVUC > .35]
HE = 6.; Image.fromarray(np.round(np.clip(HD / HE, 0, 1) * 255).astype(np.uint8)).save(OUT + 'cao_thap.png')                                                  # canh/mat_cao_anh.gd đọc
def tra(A, x, z): u, v = np.clip((np.asarray(z) - BZ0) / BS - .5, 0, bh - 1), np.clip((np.asarray(x) - BX0) / BS - .5, 0, bw - 1); return nd.map_coordinates(A, [np.atleast_1d(u), np.atleast_1d(v)], order=1)
tr1 = lambda A, x, z: float(tra(A, x, z)[0]); cao_d = lambda x, z: round(tr1(HD, x, z), 3)
D2, D3 = co_dau(TREN2), co_dau(TREN3); print('quai', len(TH), 'sat vach:', [(q, round(tr1(DI, q[0], q[1]), 1)) for q in TH if tr1(DI, q[0], q[1]) < .9]); print('rao ra ngoai tang', [(p, t) for ds, t in RAO for p in ds if t > 1 and not .3 < tr1(D3 if t == 3 else D2, *p) < 2.4]); moc('luoi')

# ======================== mặt tuyết ========================
H_, W_ = round(D0 / U), round(W0 / U); BONG = [(p[0], p[1] + .3, 2.1, 1.1, .34) for p in BC['thong']] + [(x, z + a * .7, a * 1.5, a * .8, .34) for x, z, a in BC['da']] + [(THAP[0], THAP[1] + 3.0, 4.2, 1.5, .42)]
SANG = [(x + e * .9, z + .8, 4.2, .42) for x, z, e in DEN_] + [(LUA_H[0], LUA_H[1] + .8, 6.4, .56), (THAP[0], THAP[1] + 3.8, 3.6, .3)]
def ve_nen():
    yy, xx = np.mgrid[0:H_, 0:W_].astype(np.float32); X, Z = (xx + .5) * U + BX0, (yy + .5) * U + BZ0; del yy, xx; sh = X.shape; up = lambda A: np.repeat(np.repeat(A, 3, 0), 3, 1); pz = lambda A: nd.zoom(A.astype(np.float32), 3, order=1, mode='nearest', grid_mode=True)
    r = np.random.default_rng(9); on_ = lambda sg, c=4: (lambda n: np.kron(n / n.std(), np.ones((c, c)))[:sh[0], :sh[1]])(nd.gaussian_filter(r.standard_normal((sh[0] // c + 1, sh[1] // c + 1)), sg)).astype(np.float32); hat = np.kron(r.random((sh[0] // 2 + 1, sh[1] // 2 + 1)), np.ones((2, 2)))[:sh[0], :sh[1]].astype(np.float32); n0, n1, n2 = on_((8, 28)), on_((3.0, 10)), on_((1.1, 3.4))
    k = n0 * .66 + n1 * .46 + n2 * .18 + (hat - .5) * .36; TONG = np.array([(178, 184, 220), (194, 198, 229), (209, 209, 234), (221, 218, 237), (231, 227, 240), (241, 236, 244)], np.float32); a = TONG[np.digitize(k, (-1.35, -.75, -.12, .52, 1.36))]; a[hat > .9968] = (252, 250, 253)
    a *= np.array([(1, 1, 1), (.945, .955, .99), (.985, .985, 1.), (1.02, 1.015, 1.005)], np.float32)[up(GAN)]; xam_ = lambda a, k, c=(134, 140, 190): a * (1 - k[..., None]) + np.array(c, np.float32) * k[..., None]; moc('nen: tuyet')
    for j, (ds, w, sd) in enumerate(((DUONG[2], 1.45, 6), (DUONG[1], 1.55, 7), (DUONG[0], 1.75, 5))):
        D, S_, T_ = st(X, Z, cong_muot([tuple(p) for p in ds], .8)); g = np.random.default_rng(sd); mep = D + .30 * n2 + .22 * n1
        if j:                                                                               # đường đá lộ dưới lớp tuyết quét
            hg = np.floor(S_ / .92).astype(int); lech = g.random(400)[hg % 400]; q = (T_ + 20) / 1.18 + lech * .8 + (hg % 2) * .5; o_ = np.floor(q).astype(int); u = q - o_; v = S_ / .92 - hg; sac = g.random(1013)[(hg * 37 + o_ * 101) % 1013]
            da_ = np.array((196, 176, 182), np.float32) * (.91 + .16 * np.round(sac * 4) / 4)[..., None]; khe_ = (u < .045) | (v < .06); da_[khe_] = (142, 128, 158); sg = ~khe_ & ((u < .09) | (v < .12)); da_[sg] *= 1.07; phu = nac(.34 + .20 * n1 + .12 * n2 + .6 * np.clip((mep - w + 1.1) / 1.1, 0, 1), 6)[..., None]; duong = da_ * (1 - phu) + np.array((226, 220, 236), np.float32) * phu
        else: t = nac((w + .4 - mep) / 1.2, 5)[..., None]; duong = a * (1 - .85 * t) + np.where((n2 + 1.6 * (hat - .5) > .7)[..., None], np.array((176, 174, 210), np.float32), np.array((204, 200, 224), np.float32)) * .85 * t
        a = np.where((mep < w)[..., None], duong, a); tb = (mep - w) / .6
        if j: bo = (mep >= w) & (mep < w + .6); a[bo] = np.where((tb < .42)[..., None], np.array((180, 186, 224), np.float32), np.array((244, 240, 246), np.float32))[bo]
    del D, S_, T_, mep, duong, tb; moc('nen: duong')
    for DT, tr in ((D2, TREN2), (D3, TREN3)):                                                 # chân vách khuất nắng; mép tầng tuyết dày trắng
        d = pz(DT); k = .50 * nac(1.15 + d / 2.6 + .10 * n1, 6) * (d < 0); k[pz((MB | MD | MB2).astype(np.float32)) > .4] = 0; a = xam_(a, k); v = (d > 0) & (d < 1.0 + .3 * n1); a[v] = a[v] * .5 + np.array((250, 246, 251), np.float32) * .5
    d = pz(SD_S); a = xam_(a, .40 * np.clip(-d / 5 + .06 * n1, 0, 1) * (d < 0), (146, 150, 202)); d = pz(DVUC); v = (d < 0) & (d > -1.1 - .3 * n1); a[v] = a[v] * .5 + np.array((236, 242, 252), np.float32) * .5
    v = d > .2; b_ = np.array([(52, 92, 156), (70, 122, 186), (96, 156, 212), (134, 190, 232), (188, 222, 244)], np.float32)[np.digitize(n0 * .5 + n1 * .5 + n2 * .2, (-1.0, -.25, .5, 1.3))]; a[v] = b_[v]; moc('nen: vuc')
    for x, z, a_, b_, s in BONG: w_ = cua_so(x, z, a_ * 1.7, b_ * 1.9); q = np.hypot((X[w_] - x) / a_, (Z[w_] - z) / b_) + .10 * n2[w_]; a[w_] = xam_(a[w_], s * nac(1.25 - q, 5), (128, 132, 182))
    for x, z, R, s in SANG: w_ = cua_so(x, z, R, R); q = np.hypot(X[w_] - x, (Z[w_] - z) * 1.2) / R; t = (s * nac(1 - q + .05 * n2[w_], 7))[..., None]; a[w_] = a[w_] * (1 - t) + np.array((255, 214, 158), np.float32) * t      # đèn hắt vàng lên tuyết
    for ds in KHE:                                                                           # quanh khe nứt tuyết sém tím
        x0, x1, z0, z1 = min(p[0] for p in ds), max(p[0] for p in ds), min(p[1] for p in ds), max(p[1] for p in ds); w_ = cua_so((x0 + x1) / 2, (z0 + z1) / 2, (x1 - x0) / 2 + 3, (z1 - z0) / 2 + 3); q = gan_duong(X[w_], Z[w_], [tuple(p) for p in ds]) + .25 * n1[w_] + .16 * n2[w_]; a[w_] = xam_(a[w_], .62 * nac(1.25 - q / 1.5, 6), (112, 84, 168))
    im = Image.fromarray(a.clip(0, 255).astype(np.uint8)); D = ImageDraw.Draw(im); px = lambda x, z: ((x - BX0) / U, (z - BZ0) / U); r = np.random.default_rng(8); NET = []
    def nut(ds, w0, nhanh=True):                                                               # khe nứt gãy khúc, chỗ to chỗ nhỏ, có nhánh con
        P_ = []
        for (x0, z0), (x1, z1) in zip(ds, ds[1:]): L = math.dist((x0, z0), (x1, z1)); k = max(1, round(L / .6)); P_ += [(x0 + (x1 - x0) * i / k, z0 + (z1 - z0) * i / k) for i in range(k)]
        P_ = [(x + r.uniform(-.16, .16), z + r.uniform(-.26, .26)) if 0 < i else (x, z) for i, (x, z) in enumerate(P_)] + [ds[-1]]; n = len(P_); NET.append([(*px(*a), *px(*b), w0 * r.uniform(.6, 1.3) * min(1, .35 + 3 * min(i, n - 2 - i) / n)) for i, (a, b) in enumerate(zip(P_, P_[1:]))])
        if nhanh:
            for i in range(2, n - 2, 3): g_ = r.uniform(-.5, .5) + (math.pi / 2 if r.random() < .5 else -math.pi / 2); L = r.uniform(.7, 1.9); x, z = P_[i]; nut([(x, z), (x + L * .5 * math.cos(g_), z + L * .5 * math.sin(g_)), (x + L * math.cos(g_ + .4), z + L * math.sin(g_ + .4))], w0 * .5, False)
    [nut(ds, 1.2) for ds in KHE]
    for w, dy, m_ in ((19, -1, (250, 246, 252)), (15, 0, (52, 40, 92)), (10, 1, (24, 14, 48)), (5, 2, (120, 52, 200)), (1.8, 2, (226, 170, 255))):
        for N1 in NET:
            for x0, y0, x1, y1, q in N1: D.line([x0, y0 + dy, x1, y1 + dy], fill=m_, width=max(1, round(w * q)), joint='curve'); t = w * q / 2; D.ellipse([x1 - t, y1 + dy - t, x1 + t, y1 + dy + t], fill=m_)
    im.save(OUT + 'nen_phu.png'); moc('nen')
Image.new('RGBA', (8, 8), (0, 0, 0, 0)).save(OUT + 'nen.png')
if not (os.environ.get('GIU_NEN') and os.path.exists(OUT + 'nen_phu.png')): ve_nen()
chay = lambda t: exec(open(os.path.join(here, t), encoding='utf8').read(), globals())
if not os.environ.get('CHI_NEN'): chay('kim_tuyet_linh_do.py'); chay('kim_tuyet_linh_dat.py')
