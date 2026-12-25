"""Bản đồ Thổ 01 - Trường Thành Nam: Đài Tuyển Người (ảnh chốt gen_ai/ban_do/tho/y_tuong/dai_tuyen_nguoi_chot.png,
   bố cục duyệt 22/12/2026: gen_ai/ban_do/tho/dai_tuyen_nguoi/ban_phac_bo_cuc.png). Đồ nghề: tools/tho_chung.py.
   py -X utf8 tools/tho_dai_tuyen.py <thu-muc-project>   ->  canh/tho/dai_tuyen_tho/
   Trường Thành cao 5 chạy bên trái, đi lại được trên mặt; ba bậc đất ôm nửa vòng quanh sàn đấu, đồi cao 2,2 có lầu hai ghế ngang nhau, ruộng kê bậc thang.
   Sáng ngày tuyển người, trước khi có chuyện. Bên Rìu ngồi phía tây, bên Đàn ngồi phía đông, chiếu ở giữa bỏ trống. Bốn cổng tạm khóa."""
from tho_chung import *
from ban_do import _qa, _quad_dinh, Atlas
import moc_chung, time, sys
T0 = time.time(); moc = lambda t: print(f'{time.time() - T0:5.1f}s', t, flush=True)

OUT = G + '/canh/tho/dai_tuyen_tho/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/tho/dai_tuyen_tho/'
rng = np.random.default_rng(1201); moc_chung.rng = rng; at2 = Atlas(4096)
W0, D0 = 136., 104.; HT, HWT = 5., 4.14; xc = lambda z: -27 - 12 * (z + 36) / 70; GOCT = -math.degrees(math.atan2(12 / 70, 1)); PVT = (xc(0), 0.)      # Trường Thành: cao, nửa rộng, tâm theo z, góc nghiêng
CX, CZ, TZ = 3., 4., .9; G0, G1 = -6, -147; pol = lambda R, g: (CX + R * math.cos(math.radians(g)), CZ + R * TZ * math.sin(math.radians(g))); RB, HB = (19.2, 21.8, 24.4, 27.0), .55; HD = 2.2      # ba bậc đất, mỗi bậc 0,55; đồi 2,2
AX0, AX1, AZ0, AZ1, HS = -4.8, 10.8, -2.6, 10.6, 1.3; SX0, SX1, SZ = -.2, 6.2, 13.6                                                       # sàn đấu, một lối lên phía nam
ds_ = math.radians(GOCT); ra_tuong = lambda s, t: (PVT[0] + s * math.cos(ds_) + t * math.sin(ds_), PVT[1] - s * math.sin(ds_) + t * math.cos(ds_))      # (ngang, dọc) của tường -> thế giới

# ======================== mặt đất ========================
H_, W_ = round(D0 / U), round(W0 / U); yy, xx = np.mgrid[0:H_, 0:W_]; XX, ZZ = ((xx + .5) * U - W0 / 2).astype(np.float32), ((yy + .5) * U - D0 / 2).astype(np.float32); san, n0, n1 = dat_vang(XX, ZZ, DATV, 5); lon = lambda s: np.kron(rng.random((H_ // s + 1, W_ // s + 1)), np.ones((s, s)))[:H_, :W_]
tron_ = lambda dst, mau, t: dst * (1 - t[..., None]) + np.asarray(mau) * t[..., None]
def gan_duong(X, Z, ds):
    d = np.full(X.shape, 99.)
    for (a, b), (c, e) in zip(ds, ds[1:]): vx, vz = c - a, e - b; t = np.clip(((X - a) * vx + (Z - b) * vz) / (vx * vx + vz * vz), 0, 1); d = np.minimum(d, np.hypot(X - a - t * vx, Z - b - t * vz))
    return d
lt = np.zeros((H_, W_))                                                                    # lối mòn do người đi nhiều
for ds, r in (([(3, 33), (3, 17), (-8, 14.8), (-16, 9), (-16.4, -3.2)], 2.6), ([(3, 17), (14.6, 13.6), (22, 5.5), (46, 5.5)], 2.4), ([(14.6, 13.6), (14.6, 3), (12.4, -8)], 2.2)): lt = np.maximum(lt, np.clip(1.25 - gan_duong(XX, ZZ, ds) / r + .22 * np.round(n1 * 2) / 2, 0, 1))
san = tron_(san, SOIV, np.round(lt * 4) / 4 * .45)
# Quy tắc lát (anh dặn 22/12/2026): đường đi lát gạch liền một mạch, sân toàn đất; không rải ô gạch lẻ.
# Đường nam từ cổng tới chân bậc, đường đông từ cổng tới sàn, viền lát quanh chân sàn nối hai đường lại; bó vỉa chạy khắp mép ngoài.
def o_dat(x0, x1, z0, z1): return np.s_[round((z0 + D0 / 2) / U):round((z1 + D0 / 2) / U), round((x0 + W0 / 2) / U):round((x1 + W0 / 2) / U)]
moc_chung.rng = np.random.default_rng(77); o = o_dat(-10, 68, -8, 52); X, Z = XX[o], ZZ[o]; a0, b0 = on(10, 4, X.shape), on(3, 4, X.shape); LAT = np.zeros(X.shape, bool); VIA = .50
for x0, x1, z0, z1 in ((-.95, 6.95, 9, 99), (AX0 - 2.3, AX1 + 2.3, AZ0 - 2.3, AZ1 + 2.3), (12, 99, 2.4, 8.6)): LAT |= (X > x0) & (X < x1) & (Z > z0) & (Z < z1)
dt_, (iy, ix) = nd.distance_transform_edt(LAT, return_indices=True); dt_ = dt_ * U; doc = np.abs(ix - np.arange(X.shape[1])) > np.abs(iy - np.arange(X.shape[0])[:, None]); S_ = san[o]
ria = np.zeros_like(LAT)
for a, b in ((3, 2), (2, 1), (1, 1)): ria |= np.roll(LAT, (a, b), (0, 1))
ria[:5] = ria[:, :5] = False; S_[ria & ~LAT] *= .80; P = phien(X[0], Z[:, 0], 31, (.62, .84), (.78, 1.30), (.05, .12), .026); S_[LAT] = np.array((190., 160, 118)); to_da(S_, dt_ > VIA + .05, P, a0, b0, 31, 9., .98, nut_=0.)
t = np.where(doc, Z, X); k_ = np.floor(t / 1.9 + .3); m_ = t / 1.9 + .3 - k_; via = LAT & (dt_ <= VIA); goc = doc != np.roll(doc, 1, 1)
kk = np.random.default_rng(8).random(997)[(k_.astype(int) * 7 + doc * 131 + (np.where(doc, X, Z) // 6).astype(int) * 29) % 997]; a = np.array((212., 196, 166)) * (.95 + .09 * kk + .022 * np.round(b0 * 1.6) / 1.6)[..., None]; a[dt_ > VIA - 1.8 * U] *= .82; a[dt_ < 1.6 * U] *= 1.06; a[(m_ < .022) | goc] *= .70; S_[via] = a[via]      # bó vỉa: phiến dài nối đầu nhau
bui = a0 * .6 + b0 * .4 + .55 * np.exp(-dt_ / .7); bui = (.13 * (bui > .5) + .13 * (bui > .8))[..., None] * LAT[..., None]; S_ = S_ * (1 - bui) + np.array((216., 172, 112)) * bui; ngoai = ~LAT & np.roll(LAT, (5, 0), (0, 1)) | ~LAT & np.roll(LAT, (0, 5), (0, 1)) | ~LAT & np.roll(LAT, (0, -5), (0, 1)); ngoai[:8] = ngoai[:, :8] = False; bui_co(S_, ngoai & (b0 > .1), 25, 90); san[o] = S_      # cát bay phủ mỏng, cỏ khô mọc sát bó vỉa
from scipy.spatial import cKDTree
w_ = round((42 - 0) / U); tay = XX < xc(ZZ) - 2; _c, _a, _b = dat_vang(XX[:, :w_], ZZ[:, :w_], (118., 100, 112), 21); hx, hz = XX[::2, :w_:2] + .5 * _b[::2, ::2], ZZ[::2, :w_:2] + .5 * _a[::2, ::2]                      # ngoài tường: đất chết tím xám, nứt nẻ từng mảng
for co_o, day, sau, nguong in ((3.4, .085, .60, -9), (1.25, .06, .72, .25)):
    g_ = np.random.default_rng(int(co_o * 10)); gi, gj = np.mgrid[0:int(D0 / co_o) + 3, 0:int(44 / co_o) + 3]; pt = np.stack([(gj + g_.uniform(.12, .88, gj.shape)).ravel() * co_o - W0 / 2 - co_o, (gi + g_.uniform(.12, .88, gi.shape)).ravel() * co_o - D0 / 2 - co_o], 1)
    d_, _ = cKDTree(pt).query(np.stack([hx.ravel(), hz.ravel()], 1), 2, workers=4); q = ((d_[:, 1] - d_[:, 0]).reshape(hx.shape) < day * 2.4) & (_a[::2, ::2] > nguong); q = np.kron(q, np.ones((2, 2), bool))[:H_, :w_]; _c[q] *= sau; q = np.roll(q, (2, 2), (0, 1)) & ~q; _c[q] *= 1.07
q = tay[:, :w_]; san[:, :w_][q] = _c[q]
def bong(x0, x1, z0, z1, k=.28, r=.5):                                                      # bóng dồn quanh chân một khối chữ nhật
    a, b, c_, d = [max(0, round(v)) for v in ((z0 - 4 + D0 / 2) / U, (z1 + 4 + D0 / 2) / U, (x0 - 4 + W0 / 2) / U, (x1 + 4 + W0 / 2) / U)]; o = np.s_[a:b, c_:d]; X, Z = XX[o], ZZ[o]; q = np.hypot(np.maximum(np.maximum(x0 - X, X - x1), 0), np.maximum(np.maximum(z0 - Z, Z - z1), 0)); san[o] *= (1 - k * np.exp(-q / r) * (q < 4))[..., None]
o = np.s_[:, round((-46 + W0 / 2) / U):round((-16 + W0 / 2) / U)]; q = np.where(tay[o], 9, (XX[o] - xc(ZZ[o])) * math.cos(ds_) - HWT - .4); san[o] *= (1 - .34 * np.exp(-np.clip(q, 0, 9) / .8))[..., None]
bong(AX0, AX1, AZ0, AZ1); bong(SX0, SX1, AZ1, SZ); bong(-28.8, -18.2, -6.1, -.3); bong(-34.4, -23.4, -25, -14.6, .34, .8)
o = np.s_[round((-20 + D0 / 2) / U):round((8 + D0 / 2) / U), round((-22 + W0 / 2) / U):round((30 + W0 / 2) / U)]; RR = np.hypot(XX[o] - CX, (ZZ[o] - CZ) / TZ); GG = np.degrees(np.arctan2((ZZ[o] - CZ) / TZ, XX[o] - CX)); san[o] *= (1 - .26 * np.exp(-np.abs(RB[0] - RR) / .5) * ((GG > G1 - 1) & (GG < G0 + 1)))[..., None]
YS(san).save(OUT + 'nen.png'); moc('nen')
if os.environ.get('CHI_NEN'): sys.exit()                                                    # chỉ xem thử mặt đất

# ======================== đồi, ruộng bậc, ba bậc đất ========================
mt, mb, ms, mk = M(at2), M(at), M(at), M(at); BO = []; TRU = [(38.4, -20.2, 1.5)]                 # mặt trên, bờ đất, bờ đá, kê
co_ = lambda s, nh=0.: (lambda X, Z: co_dat(X, Z, s, nh)); ru_ = lambda s: (lambda X, Z: ruong_dat(X, Z, s))
def dat_doi(P, y0, y1, f, seed, chan=True, **k): V, b = doi(mt, mb, P, y0, y1, f, seed, **k); BO.extend(b if chan else []); return V
TE = [xc(z) + 4.2 for z in (-54, -26)]; vong_ = [(*pol(RB[3], a), 0) for a in range(G1, G0 + 1, 3)]
def ve_doi(X, Z):                                                                          # mặt đồi: cỏ thu, lối đất dẫn tới lầu và bậc đá, bóng chân lầu
    a = co_dat(X, Z, 31, -.12); n = np.round(on(5, 4, X.shape) * 1.5) / 1.5; m = np.zeros(X.shape)
    for ds, r in (([(12.4, -14), (13.2, -18), (18.4, -22.5)], 2.5), ([(3, -18), (3, -24)], 2.6), ([(3, -21.4), (12.8, -20.4)], 1.8)): m = np.maximum(m, np.clip(1.2 - gan_duong(X, Z, ds) / r + .2 * n, 0, 1))
    d, _, _ = dat_vang(X, Z, SOIV, 33); a = tron_(a, d, np.round(m * 3) / 3 * .85); q = np.hypot(np.maximum(np.maximum(-4.4 - X, X - 10.4), 0), np.maximum(np.maximum(-30.6 - Z, Z + 24.8), 0)); a *= (1 - .28 * np.exp(-q / .5) * (q < 4))[..., None]
    q = np.abs(np.hypot(X - CX, (Z - CZ) / TZ) - RB[3]); a *= (1 - .10 * np.exp(-q / .6))[..., None]; return a
dat_doi([(TE[0], -54, 0), (TE[1], -26, 0), (-23.5, -26, 0), (-23.5, -14.6, 1), (-22.4, -10.8, 1)] + vong_ + [(29.9, 1.46, 1), (44, 1.2, 1), (69, 1.4, 0), (69, -54, 0)], 0, HD, ve_doi, 41)
TANG = [(4.4, 0), (6.7, 1), (9.0, 2)]
TAY_ = ([(-20.6, -34.6, 1), (-13, -33.4, 1), (-5, -34.0, 1), (5, -33.2, 1), (13.6, -34.2, 1), (13.9, -54, 0), (-19.6, -54, 0)], [(-20.4, -39.6, 1), (-9, -38.4, 1), (3, -39.2, 1), (14.0, -38.6, 1), (14.4, -54, 0), (-19.6, -54, 0)], [(-20.0, -45.0, 1), (-6, -43.6, 1), (6, -44.8, 1), (14.8, -44.0, 1), (15.0, -54, 0), (-19.6, -54, 0)])
DONG_ = ([(26.6, -32.4, 1), (33.4, -28.8, 1), (44, -26.8, 1), (69, -25.4, 0), (69, -54, 0), (28.2, -54, 0)], [(27.4, -38.2, 1), (40, -35.4, 1), (54, -34.4, 1), (69, -34, 0), (69, -54, 0), (28.8, -54, 0)], [(28.2, -44, 1), (42, -41.4, 1), (69, -40.4, 0), (69, -54, 0), (29.4, -54, 0)])
RUONG = []
for (y, i) in TANG:
    y0 = HD if i == 0 else TANG[i - 1][0]
    for j, P in enumerate((TAY_[i], DONG_[i])): V = dat_doi(P, y0, y, ru_(50 + i * 2 + j), 60 + i * 2 + j, i == 0); RUONG.append((V, y, i))
for y0, y1, lui in ((HD, HD + 5.1, 0), (HD + 5.1, HD + 10.2, .3)): dat_doi([(12.8, -49.7 - lui, 1), (20, -50.0 - lui, 1), (31, -49.6 - lui, 1), (31, -54, 0), (12.8, -54, 0)], y0, y1, co_(77), 77, False)      # thềm trên cùng, chỗ bậc đá dẫn lên
for P, y1, s in (([(34, -26.0, 1), (44, -23.4, 1), (69, -22.0, 0), (69, -11.6, 0), (44, -14, 1), (36.8, -16.6, 1)], 3.1, 71), ([(35.4, -12.0, 1), (44, -10, 1), (69, -8.6, 0), (69, -1.6, 0), (44, -1.4, 1), (35.6, -1.6, 1)], 2.75, 72)): RUONG.append((dat_doi(P, HD, y1, ru_(s), s), y1, 0))
P_DN = [(28, 11, 1), (44, 10, 1), (69, 9.6, 0), (69, 52, 0), (8.2, 52, 1), (9.6, 34, 1), (13, 29, 1), (22, 26, 1), (26.6, 20, 1)]; dat_doi(P_DN, 0, .9, co_(81, -.05), 81); RUONG.append((dat_doi([(29.4, 24.4, 1), (44, 21.6, 1), (69, 20.6, 0), (69, 47, 0), (16.4, 47, 1), (19.4, 33.6, 1)], .9, 1.45, ru_(82), 82), 1.45, 0))
P_TN = [(xc(52) + 4.6, 52, 0), (xc(28.4) + 4.6, 28.4, 1), (-26, 25.8, 1), (-14, 28, 1), (-4.4, 31, 1), (-3.2, 52, 0)]; dat_doi(P_TN, 0, .9, co_(83, .05), 83)
nk = sum(ruong(mk, V, y, 90 + i, .42, *((1.0, .86) if t == 0 else (1.15, 1.1)), (68.4, 42), .5, TRU) for i, (V, y, t) in enumerate(RUONG)); print('khom ke', nk)
def ve_bac(X, Z):                                                                          # mặt ba bậc đất: đất nện, rơm rải, sáng dần ra mép
    a, p, q = dat_vang(X, Z, (228., 184, 120), 35); R = np.hypot(X - CX, (Z - CZ) / TZ)
    for r in RB[1:]: a *= (1 - .30 * np.exp(-np.clip(r - R, 0, 9) / .45) * (R < r))[..., None]
    s = np.kron(np.random.default_rng(36).random((X.shape[0] // 2 + 1, X.shape[1] // 2 + 1)), np.ones((2, 2)))[:X.shape[0], :X.shape[1]] < .010; a[s] = (236., 204, 118); return a
X0, Z0 = CX - 27.6, CZ - 27.6 * TZ; w, h = round(55.2 / U), round((27.6 * TZ + 1.2) / U); v, u = np.mgrid[0:h, 0:w]; ax, ay = at2.patch(YS(ve_bac((X0 + (u + .5) * U).astype(np.float32), (Z0 + (v + .5) * U).astype(np.float32)))); uv = lambda p: (ax + (p[0] - X0) / U, ay + min(h - .5, (p[1] - Z0) / U)); GS_ = np.linspace(G0, G1, 48)
for i in range(3):
    y = HB * (i + 1)
    for a, b in zip(GS_, GS_[1:]): Q = [pol(RB[i], b), pol(RB[i], a), pol(RB[i + 1], a), pol(RB[i + 1], b)]; _quad_dinh(mt, [(x, y, z) for x, z in Q], [uv(p) for p in Q], [(0, 1, 0)] * 4)
    for g_, sg in ((G0, 1), (G1, -1)): t = math.radians(g_); n = (-math.sin(t) * sg, math.cos(t) * sg); A, B = pol(RB[i], g_), pol(RB[i + 1], g_); A, B = (A, B) if sg > 0 else (B, A); dau_bac(ms, A, B, y, n)
for i in range(4): cung(ms, pol, RB[i], G0, G1, HB * i, HB * (i + 1))
CHI_ = aT('chieu2').resize((64, 48), Image.LANCZOS).crop((8, 6, 56, 38)); _a = np.array(CHI_); _a[:2] = _a[-2:] = (112, 72, 44, 255); _a[:, :2] = _a[:, -2:] = (112, 72, 44, 255); CHI_ = [toi(Image.fromarray(_a), c) for c in ((1.12, 1.08, .92), (1.0, .96, .84), (1.18, 1.1, .82))]      # chiếu cói
NGOI = [(23.1, -138), (25.7, -126), (20.5, -124), (20.5, -141), (23.1, -18), (23.1, -47), (25.7, -33), (20.5, -34)]; TRONG_ = [(25.7, -76), (23.1, -92), (20.5, -82), (20.5, -106), (25.7, -106), (23.1, -62)]; YB = lambda R: HB * (1 + sum(R > r for r in RB[1:3]))
for i, (R, g_) in enumerate(NGOI + TRONG_): i0 = len(ms.v); hop6(ms, -1.0, 1.0, 0, .05, .66, -.66, phang((128, 84, 50)), CHI_[i % 3]); xoay_m(ms, -(g_ + 90) * .8, *pol(R, g_), i0); ms.v[i0:] = [p + np.array((0, YB(R), 0)) for p in ms.v[i0:]]
moc('doi'); MH.update(mat_doi=mt, bo_dat=mb, bac_dat=ms, ruong_ke=mk)

# ======================== Trường Thành, bậc đá lên tường ========================
def mat_ngang(m, x0, x1, z0, z1, y, f, buoc=22.):
    hh, ww = round((z0 - z1) / U), round((x1 - x0) / U); v, u = np.mgrid[0:hh, 0:ww]; t = f((x0 + (u + .5) * U).astype(np.float32), (z1 + (v + .5) * U).astype(np.float32)); n = max(1, math.ceil((z0 - z1) / buoc)); e = np.linspace(0, hh, n + 1).round().astype(int)
    for a, b in zip(e, e[1:]): _qa(m, YS(t[a:b]), (x0, y, z1 + b * U), (x1, y, z1 + b * U), (x1, y, z1 + a * U), (x0, y, z1 + a * U), (0, 1, 0))
def ve_tuong(X, Z):                                                                        # mặt tường: đá phiến xếp so le, giữa mòn sáng, chân răng tối
    i = np.floor(Z / 1.15).astype(int); a = lat_vuong(X + (i % 2) * .8, Z, (192., 177, 148), 1.6, 13, .06, .80); g = np.random.default_rng(14).uniform(-.05, .05, (300, 9)); j = np.floor((X + (i % 2) * .8) / 1.6).astype(int); fz = Z / 1.15 - i; k = 1 + g[i % 300, j % 9]; a = np.array((192., 177, 148)) * k[..., None]; fx = (X + (i % 2) * .8) / 1.6 - j; m = (fx < .035) | (fz < .05); a[m] *= .80; m = ((fx > .035) & (fx < .07)) | ((fz > .05) & (fz < .10)); a[m] *= 1.05
    n = on(5, 4, X.shape); a *= (1 + .025 * np.round(n * 1.5) / 1.5)[..., None]; a *= (1 + .05 * np.clip(1 - np.abs(X) / 2.2, 0, 1))[..., None]; return a * (1 - .30 * np.exp(-np.clip(HWT - .5 - np.abs(X), 0, 9) / .45))[..., None]
TA, TB_ = -6.45, -1.40; m = M(at2); mat_ngang(m, -HWT, HWT, 56, -54, HT, ve_tuong, 14.); xoay_m(m, GOCT, *PVT); MH['mat_tuong'] = m
m = M(at); thanh_dai(m, -54, 56, HT, HWT, [(1, TA, TB_)]); xoay_m(m, GOCT, *PVT); MH['tuong_thanh'] = m
CTX, CTN, CZB = -18.2, -27.9, -3.2; m = M(at); SAU = CTX - CTN; thang(m, 4.9, HT, SAU, 0, 0)           # bậc đá: chân ở phía đông, lên dần về phía tây
for e in (-1, 1): a, b = sorted((e * 2.4, e * 2.95)); xien(m, a, b, .1, 0, -SAU, HT, .78, GT1, DTB); xien(m, a - .06, b + .06, .16, .78, -SAU, HT + .78, .14, DTN, DTN, .7) if False else None
for e in (-1, 1):
    c_ = e * 2.67; hop6(m, c_ - .44, c_ + .44, 0, 1.45, .62, -.26, GT1, DTB); hop6(m, c_ - .54, c_ + .54, 1.45, 1.66, .72, -.36, DTN)
    for t in (.33, .66): z_, y_ = -SAU * t, HT * t; hop6(m, c_ - .36, c_ + .36, y_ + .3, y_ + 1.28, z_ + .32, z_ - .32, GT1.crop((0, 0, 60, 40)), DTB); hop6(m, c_ - .44, c_ + .44, y_ + 1.28, y_ + 1.42, z_ + .4, z_ - .4, DTN)
hop6(m, -2.9, 2.9, 0, HT - .01, -SAU + .02, -SAU - 1.5, GT1, phang((206, 188, 152))); xoay_m(m, 90, CTX, CZB); MH['bac_tuong'] = m
for e in (-1, 1): pass

# ======================== tháp canh ========================
HX0, HX1, HZ0, HZ1, HTH = -34.4, -23.4, -14.6, -25., 10.4; m = M(at); r_ = np.random.default_rng(8)
def mat_gach(m, a, b, y0, y1, n):                                                          # mặt gạch lớn từ a tới b (trái sang phải khi nhìn vào), chia ô đúng cỡ ảnh gạch
    L = math.hypot(b[0] - a[0], b[1] - a[1]); k = max(1, round(L / (160 * U))); y = y0
    while y < y1 - .01:
        h = min(100 * U / .839, y1 - y); hp = max(1, round(h * .839 / U))
        for j in range(k): t = GT[r_.integers(3)]; w = round(L / k / U); s = r_.integers(0, 2) * (160 - min(160, w)); t = lat2(t, max(w, 160), 100).crop((s, 100 - hp, s + w, 100)); p, q = [(a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f) for f in (j / k, (j + 1) / k)]; _qa(m, t, (p[0], y, p[1]), (q[0], y, q[1]), (q[0], y + h, q[1]), (p[0], y + h, p[1]), n)
        y += h
mat_gach(m, (HX0, HZ0), (HX1, HZ0), 0, HTH, (0, 0, 1)); mat_gach(m, (HX1, HZ0), (HX1, HZ1), 0, HTH, (1, 0, 0)); mat_gach(m, (HX0, HZ1), (HX0, HZ0), 0, HTH, (-1, 0, 0)); hop6(m, HX0 + .05, HX1 - .05, HTH - .3, HTH, HZ0 - .05, HZ1, GT1, DTB)
for y0, y1, e in ((0, .6, .22), (HT - .16, HT + .1, .12), (HTH - .9, HTH - .66, .10), (HTH - .3, HTH, .2)): hop6(m, HX0 - e, HX1 + e, y0, y1, HZ0 + e, HZ1 - e, DTT if y0 == 0 else DTB, DTN)
for x in (HX0 + .34, HX1 - .34):
    for j in range(11): a = .42 if j % 2 else .3; hop6(m, x - a, x + a, .62 + j * .86, .62 + j * .86 + .78, HZ0 + .10, HZ0 - .2, DTB, DTN) if .62 + j * .86 + .78 < HTH - .3 else None
moc('tuong'); CUAT = aT_('cua_thap'); XD = -31.1; kd = .62; wd, hd = CUAT.width * U * kd / 2, CUAT.height * U * DOC * kd; dun_khoi(m, CUAT, .3, XD, HT, HZ0 + .22, kd); hop6(m, XD - wd - .2, XD + wd + .2, HT, HT + .16, HZ0 + .9, HZ0, DTB, DTN)
for x in (-27.6, -25.3): hop6(m, x - .62, x + .62, 6.7, 8.1, HZ0 + .12, HZ0 - .1, DTN); _qa(m, phang((46, 36, 40)), (x - .42, 6.9, HZ0 + .13), (x + .42, 6.9, HZ0 + .13), (x + .42, 7.9, HZ0 + .13), (x - .42, 7.9, HZ0 + .13), (0, 0, 1)); hop6(m, x - .05, x + .05, 6.9, 7.9, HZ0 + .18, HZ0 + .1, GN)
for x in np.linspace(HX0 + .5, HX1 - .5, 9): hop6(m, x - .13, x + .13, HTH + .02, HTH + .4, HZ0 + .9, HZ0 - .3, GN)      # đầu dầm đỡ mái
hop6(m, HX0 - .1, HX1 + .1, HTH + .36, HTH + .62, HZ0 + .16, HZ1 - .1, GNN)
# khe tường chỉ lính cũ mới biết: vết nứt tối ở chân tháp, gạch vỡ rơi quanh
KH = Image.new('RGBA', (34, 66)); d_ = ImageDraw.Draw(KH); d_.polygon([(15, 0), (20, 8), (17, 15), (25, 25), (21, 33), (30, 46), (27, 65), (5, 65), (8, 50), (3, 38), (11, 27), (8, 16), (14, 9)], fill=(74, 56, 48, 255)); d_.polygon([(16, 5), (18, 10), (15, 16), (21, 27), (18, 34), (25, 48), (23, 65), (9, 65), (11, 50), (7, 39), (14, 28), (11, 17)], fill=(26, 18, 24, 255)); XK = -25.4
_qa(m, KH, (XK - .75, 0, HZ0 + .36), (XK + .75, 0, HZ0 + .36), (XK + .75, 3.2, HZ0 + .14), (XK - .75, 3.2, HZ0 + .14), (0, 0, 1))
for x, z, a, s in ((-26.2, -13.7, 24, .30), (-24.4, -13.5, -38, .26), (-25.0, -12.9, 62, .22), (-26.5, -13.0, 10, .2)): i0 = len(m.v); hop6(m, -s, s, 0, s * .9, s * .7, -s * .7, GT1.crop((4, 4, 40, 22)), DTB); xoay_m(m, a, x, z, i0)
MH['thap_canh'] = m; m = M(at); Y2 = mai_lon(m, HX0 - 1.2, HX1 + 1.2, (HZ0 + HZ1) / 2, 6.7, HTH + .86, 4.0, (3.7, 3.7), 1.25, kt=1.35); print('noc thap', Y2); MH['mai_thap'] = m

# ======================== sàn đấu ========================
def ve_san(X, Z):                                                                          # đá phiến lớn, viền sáng, có vết mẻ, giữa mòn
    q = np.minimum(np.minimum(X - AX0, AX1 - X), np.minimum(Z - AZ0, AZ1 - Z)); a = lat_vuong(X - AX0, Z - AZ0, (188., 174, 146), 1.95, 41, .06, .78); n = on(6, 4, X.shape); n2 = on(2, 4, X.shape); a *= (1 + .03 * np.round(n * 1.5) / 1.5 + .012 * np.round(n2))[..., None]
    s = np.abs(n * .8 + n2 * .35) < .022; a[s] *= .84; s = (q > .95) & (q < 1.06); a[s] *= .74; s = (q > 1.06) & (q < 1.14); a[s] *= 1.08; s = q < .95; a[s] = (lat_vuong(X, Z, (206., 192, 162), 1.3, 43, .04, .82))[s]; return a
m = M(at2); mat_ngang(m, AX0, AX1, AZ1, AZ0, HS, ve_san); MH['san_dau'] = m; m = M(at); GS2 = gach(400, 26, (170, 156, 130), 13, 34, 11)
def mat_dai(m, L):                                                                         # một cạnh sàn đấu nhìn về +z, dài L
    hop6(m, -L / 2, L / 2, 0, HS - .02, 0, -.3, GS2, DTB); hop6(m, -L / 2 - .1, L / 2 + .1, 0, .26, .22, -.1, DTT, DTB); hop6(m, -L / 2 - .06, L / 2 + .06, .26, .40, .12, -.1, DTB, DTN); hop6(m, -L / 2 - .1, L / 2 + .1, HS - .22, HS + .03, .16, -.34, DTB, DTN); hop6(m, -L / 2, L / 2, HS + .02, HS + .34, .06, -.34, DTB, DTN)
for L, x, z, g_ in ((SX0 - AX0, (AX0 + SX0) / 2, AZ1, 0), (AX1 - SX1, (AX1 + SX1) / 2, AZ1, 0), (AZ1 - AZ0, AX0, (AZ0 + AZ1) / 2, -90), (AZ1 - AZ0, AX1, (AZ0 + AZ1) / 2, 90), (AX1 - AX0, (AX0 + AX1) / 2, AZ0, 180)): i0 = len(m.v); mat_dai(m, L); xoay_m(m, g_, x, z, i0)
thang(m, SX1 - SX0, HS, SZ - AZ1, 0, SZ, (SX0 + SX1) / 2)
for a, b in ((SX0 - .62, SX0), (SX1, SX1 + .62)): xien(m, a, b, SZ - .1, 0, AZ1, HS, .3, GS2, DTN); hop6(m, a - .04, b + .04, 0, .74, SZ + .3, SZ - .36, DTB, DTN)
for x in (AX0, AX1):
    for z in (AZ0, AZ1): hop6(m, x - .82, x + .82, 0, .46, z + .82, z - .82, DTT, DTB); hop6(m, x - .66, x + .66, .46, HS + 1.0, z + .66, z - .66, GS2, DTB); hop6(m, x - .78, x + .78, HS + 1.0, HS + 1.24, z + .78, z - .78, DTN); hop6(m, x - .5, x + .5, HS + 1.24, HS + 1.44, z + .5, z - .5, DTB, DTN); hop6(m, x - .72, x + .72, HS + .1, HS + .26, z + .72, z - .72, DTN)
MH['dai_da'] = m

# ======================== lầu hai ghế ========================
LX0, LX1, LZ0, LZ1, LN, LC = -4.4, 10.4, -24.8, -30.6, HD + .45, 5.0; LM = (LX0 + LX1) / 2; YL = LN + LC; ZC_ = LZ0 - .7; ZSL = LZ1 + .5
m = M(at2); mat_ngang(m, LX0, LX1, LZ0, LZ1, LN, lambda X, Z: np.where((Z > LZ0 - .5)[..., None] | (np.abs(X - LM) > 6.9)[..., None], lat_vuong(X, Z, (200., 186, 156), 1.3, 21), lat_vuong(X, Z, (176., 122, 76), 1.0, 31, .05, .78)) * (1 - .30 * np.exp(-np.clip(Z - ZSL, 0, 9) / .8))[..., None]); MH['san_lau'] = m
m = M(at); hop6(m, LX0, LX1, HD - .3, LN - .02, LZ0, LZ1, GS2, DTB); hop6(m, LX0 - .1, LX1 + .1, LN - .16, LN + .02, LZ0 + .1, LZ0 - .3, DTN)
for e in (-1, 1): hop6(m, *sorted((LM + e * 7.1, LM + e * 7.52)), LN - .16, LN + .02, LZ0 + .1, LZ1, DTN)
for i in range(2): hop6(m, LM - 2.4, LM + 2.4, HD - .1, HD + .3 - .15 * i, LZ0 + .4 + .4 * i, LZ0, DTB, DTN)
VG_ = GNS; COTL = [LX0 + .7, LX0 + 4.7, LX1 - 4.7, LX1 - .7]; hop6(m, LX0 + .5, LX1 - .5, LN, YL, ZSL, ZSL - .3, VG_, GNT)
for a, b in zip(COTL, COTL[1:]): hop6(m, a + .3, b - .3, LN + .5, LN + .66, ZSL + .1, ZSL, GNN); hop6(m, a + .3, b - .3, LN + 3.7, LN + 3.86, ZSL + .1, ZSL, GNN); [hop6(m, x - .06, x + .06, LN + .66, LN + 3.7, ZSL + .08, ZSL, GN) for x in np.linspace(a + .5, b - .5, 5)]
for e in (-1, 1): x = LM + e * 6.7; hop6(m, *sorted((x, x + e * .22)), LN, LN + 1.3, ZC_ - .3, ZSL, VG_, GNN); hop6(m, *sorted((x - e * .05, x + e * .27)), LN + 1.3, LN + 1.46, ZC_ - .3, ZSL, GNN)
for x in COTL: cot_dien(m, x, ZC_, LN, YL, .3); hop6(m, x - .16, x + .16, LN, YL, ZSL + .2, ZSL, GN)
hop6(m, LX0 + .2, LX1 - .2, YL - .56, YL - .08, ZC_ + .2, ZC_ - .2, GNN); hop6(m, LX0, LX1, YL - .08, YL + .36, ZC_ + .3, ZC_ - .3, GNT); hop6(m, LX0 + .1, LX1 - .1, YL - .64, YL - .55, ZC_ + .24, ZC_ - .24, VANG)
for x in np.linspace(LX0 + .3, LX1 - .3, 12): hop6(m, x - .13, x + .13, YL, YL + .32, ZC_ + 1.0, ZC_ + .26, GN)
for e in (-1, 1): x = LM + e * 6.7; hop6(m, x - .2, x + .2, YL - .1, YL + .34, ZC_ - .3, ZSL, GNT)
for x, im in ((LM - 5.0, CO_RIU), (LM + 5.0, CO_DAN)): co_vai(m, x, YL - .62, ZC_ + .1, .36, .10, True, 6, im); hop6(m, x - .78, x + .78, YL - .7, YL - .6, ZC_ + .16, ZC_ + .02, GNT)      # cờ phái treo trước ghế phái mình
for x in (LM - 2.0, LM + 2.0): den_treo(m, x, YL - .58, ZC_ + .05, .42, .08, .05, DEN)
MH['lau_ghe'] = m; m = M(at); Y3 = mai_lon(m, LX0 - 1.3, LX1 + 1.3, (LZ0 + LZ1) / 2 - .1, 4.6, YL + .62, 3.3, (2.8, 2.8), 1.1, kt=1.3); MH['mai_lau'] = m
moc('lau'); GHE = aT_('ghe'); m = M(at); dun_khoi(m, GHE, 1.1, 0, 0, .5, .50, sau=True); MH['ghe_phai'] = m
m = M(at); hop6(m, -1.35, 1.35, .72, .86, .42, -.42, GNN, GNS); hop6(m, -1.2, 1.2, .56, .72, .34, -.34, GNT)
for x in (-1.12, 1.12): [hop6(m, x - .09, x + .09, 0, .6, z + .09, z - .09, GN) for z in (.26, -.26)]
tien(m, [(.10, .86), (.16, .9), (.17, 1.06), (.13, 1.12)], DTN, 8, 40, -.5, .05); tien(m, [(.10, .86), (.16, .9), (.17, 1.06), (.13, 1.12)], DTN, 8, 40, .6, .1); tien(m, [(.16, .86), (.26, .94), (.27, 1.14), (.14, 1.3), (.05, 1.38)], phang((150, 96, 62)), 10, 60, .05, -.1); MH['ban_tra'] = m

# ======================== đường lên Sơn thành ========================
NX, NZ, NN, NC = 18.7, -21.8, 28.6, 10.2; GOCN = -8.9; m = M(at); thang(m, 6.4, NC, NN, 0, 0)
for e in (-1, 1):
    a, b = sorted((e * 3.2, e * 3.9)); xien(m, a, b, .1, 0, -NN, NC, .62, GT1, DTN, -.3); hop6(m, e * 3.55 - .5, e * 3.55 + .5, -.1, 1.36, .66, -.34, GT1, DTB); hop6(m, e * 3.55 - .6, e * 3.55 + .6, 1.36, 1.56, .76, -.44, DTN)
xoay_m(m, GOCN, NX, NZ); m.v = [np.asarray(p) + np.array((0, HD, 0)) for p in m.v]; MH['bac_nui'] = m
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tho_dai_tuyen_do.py'), encoding='utf8').read())       # đồ đạc, cây
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tho_dai_tuyen_dat.py'), encoding='utf8').read())      # đặt vật, người, cổng
