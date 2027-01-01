"""Bản đồ Thổ 09 - Đồi Bậc Thang, MAP CÓ QUÁI (ảnh gốc gen_ai/ban_do/tho/doi_bac_thang/anh_goc.png, user chọn Bản 1;
   bố cục duyệt 30/12/2026: gen_ai/ban_do/tho/doi_bac_thang/ban_phac_bo_cuc.png, số đo lấy từ ve_ban_phac.py).
   GIU_NEN=1 py -X utf8 tools/chay_dung.py tools/tho_doi_bac_thang.py   ->  canh/tho/doi_bac_thang/   (GIU_NEN=1: khỏi vẽ lại mặt đất)
   Sáu bậc ruộng cao thật, mỗi bậc 1,2, dâng dần lên bắc; đường dốc chữ S đi qua cả sáu bậc, bậc nào cũng rẽ vào ruộng được. Hai bậc dưới ruộng nước, ba bậc trên lúa chín.
   Đông: Đồng Cỏ Chăn Thả. Bắc: Đèo Bắc Sơn, nam: Làng Nông Trại (chưa có, khóa). Ruộng cháy đen mấy bậc trên để dành cho đoạn truyện sau."""
from tho_chung import *
from ban_do import _qa, _quad_dinh, Atlas
from khoi_go import cong_muot
import moc_chung, time, sys, re
T0 = time.time(); moc = lambda t: print(f'{time.time() - T0:5.1f}s', t, flush=True)
OUT = G + '/canh/tho/doi_bac_thang/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/tho/doi_bac_thang/'
AID = G + '/gen_ai/ban_do/tho/dong_co/ai/'; AIC = G + '/gen_ai/ban_do/tho/cao_nguyen_gio/ai/'; aC = lambda k: Image.open(AIC + k + '.png').convert('RGBA'); aC_ = lambda k: (lambda t: t.crop(t.getbbox()))(aC(k))
rng = np.random.default_rng(909); moc_chung.rng = rng; here = os.path.dirname(os.path.abspath(__file__))
class _A1: n = 1.
def lay_ma(tep, dau, cuoi=None):                                                             # mượn nguyên một đoạn mã của map đã duyệt
    t = open(os.path.join(here, tep), encoding='utf8').read(); i = t.index(dau); j = t.index(cuoi, i) if cuoi else len(t); exec(compile(t[i:j], tep, 'exec'), globals())
lay_ma('tho_cao_nguyen_nen.py', 'VIA = .50', '# ======================== mặt tầng dưới')          # co_cn, bong_
# ======================== bố cục (số đo của bản phác) ========================
BX0, BZ0, W0, D0 = -68., -80., 136., 140.
def cong_(p, n=14):                                                                          # đường cong đi qua đúng các điểm, giống bản phác
    p = [p[0]] + list(p) + [p[-1]]; o = []
    for i in range(1, len(p) - 2):
        for k in range(n): t = k / n; o.append(tuple(.5 * (2 * p[i][j] + (p[i + 1][j] - p[i - 1][j]) * t + (2 * p[i - 1][j] - 5 * p[i][j] + 4 * p[i + 1][j] - p[i + 2][j]) * t * t + (3 * p[i][j] - p[i - 1][j] - 3 * p[i + 1][j] + p[i + 2][j]) * t ** 3) for j in (0, 1)))
    return o + [p[-2]]
BUOC_ = 1.2; MEP = [24, 12, 0, -11, -21, -30, -46, -53, -60.5, -69]; CAO_B = [BUOC_] * 6 + [1.9] * 4; DOCR = [2.6] * 6 + [3.0] * 4        # mép trước từng bậc, mỗi bậc cao, nửa dài đoạn dốc; bốn bậc cuối ở ngoài tầm đi
def mep_z(k, x): x = np.asarray(x, float); return MEP[k] + np.sin(x / 9 + k) - (np.maximum(0, np.minimum(x, 40) - 20) / 18) ** 2 * 3.2 * (k < 6)
XD = [38 - k * 1.6 for k in range(6)] + [99.] * 4
DUONG = cong_([(-1, 62), (-1, 43), (-1, 32), (-6, 20), (-14, 10), (-20, 2), (-20, -4), (-13, -12), (-2, -20.6), (7, -24), (7, -30), (2, -36), (1, -43), (3, -52), (7, -62), (6, -82)]); RD = 3.2
DONG = cong_([(70, -13), (58, -11), (49, -9), (43.5, -4), (43.4, 8), (43, 20), (38, 30), (24, 34), (10, 34.4), (0, 34)]); RDO = 2.4
RE = [cong_([(-20, -2), (-26, -3.0), (-31, -2.6)]), cong_([(3, -35), (-8, -34.2), (-18, -33.0), (-26, -33.0)])]; RRE = 1.25
RUONG_N = [(-43, -14, 17.6, 3.6), (4, 32, 17.4, 3.6), (-43, -27, 5.6, 3.2), (-8, 31, 5.4, 3.6)]                                                      # ruộng nước: x0, x1, z, nửa sâu
RUONG_L = [(-12, 14, -5.8, 3.), (-62, -22, -16.4, 2.6), (-1, 31, -16, 2.9), (-62, -1, -25.4, 2.4), (15, 31, -25.6, 2.4)]                             # lúa chín
RUONG_X = [(-60, -8, -49.6, 2.0), (16, 58, -49.6, 2.0), (-60, -2, -57, 2.2), (18, 58, -57, 2.2), (-60, 0, -65, 2.6), (16, 58, -65, 2.6)]              # lúa trên mấy bậc xa, chỉ để nhìn
CHOI, DINH_ = (-34., -6.), (-26., -37.4); DW, DD, DH = 4.0, 3.0, .7                                                                                   # chòi rơm; đình: nửa rộng, nửa sâu, thềm cao
def gan_d(X, Z, ds):
    d = np.full(np.shape(X), 999., np.float32)
    for (a, b), (c_, e) in zip(ds, ds[1:]): vx, vz = c_ - a, e - b; t = np.clip(((X - a) * vx + (Z - b) * vz) / (vx * vx + vz * vz + 1e-9), 0, 1); d = np.minimum(d, np.hypot(X - a - t * vx, Z - b - t * vz))
    return d
sm = lambda t: (lambda q: q * q * (3 - 2 * q))(np.clip(t, 0, 1))
# ======================== lưới độ cao, chỗ đi được (0.125 một ô = 3 điểm ảnh) ========================
BS = .125; bh, bw = round(D0 / BS), round(W0 / BS); by, bx = np.mgrid[0:bh, 0:bw]; bx, bz = ((bx + .5) * BS + BX0).astype(np.float32), ((by + .5) * BS + BZ0).astype(np.float32)
co_dau = lambda m: ((nd.distance_transform_edt(m) - nd.distance_transform_edt(~m)) * BS).astype(np.float32)      # > 0 trong mặt nạ
_x4, _z4 = bx[1::4, 1::4] + BS / 2, bz[1::4, 1::4] + BS / 2; gan4 = lambda ds: nd.zoom(gan_d(_x4, _z4, ds[::2] + ds[-1:]), 4, order=1, mode='nearest', grid_mode=True)      # khoảng cách trơn, đo thưa rồi nội suy cho nhanh
SDR = RD - gan4(DUONG); SDO = RDO - gan4(DONG); SDE = RRE - np.minimum(*[gan4(q) for q in RE]); SDX = np.maximum(SDR, SDO)
BAC_ = [(bz < mep_z(k, bx[0])[None]) & (bx < XD[k] - .22 * np.sin(bz / 2.6 + k)) for k in range(10)]; SDB = [co_dau(nd.gaussian_filter(m.astype(np.float32), 6) > .5) for m in BAC_]      # góc bậc bo tròn
HT = sum(c_ * (s > 0) for c_, s in zip(CAO_B, SDB)).astype(np.float32); HT_R = sum(c_ * (s > -.3) for c_, s in zip(CAO_B, SDB)).astype(np.float32)       # bậc phẳng; bản _R nhô ra .3 cho mặt cỏ trùm đầu vách
HR = sum(c_ * sm((mep_z(k, bx[0])[None] - bz + DOCR[k]) / (2 * DOCR[k])) for k, c_ in enumerate(CAO_B)).astype(np.float32)                                # mặt đường: dốc thoai thoải quanh mỗi mép bậc
duong_m = SDR > 0; HD = np.where(duong_m, HR, HT).astype(np.float32); HV = np.where(duong_m, HR, HT_R).astype(np.float32); LECH = np.abs(HR - HT)
def mat_ruong(ds, mep=.95):                                                                  # ruộng uốn theo bậc, chừa đường, chừa mép vách
    M_ = np.zeros((bh, bw), bool)
    for x0, x1, z, r in ds: M_ |= (bx > x0) & (bx < x1) & (np.abs(bz - z - .7 * np.sin(bx / 9)) < r)
    M_ &= SDX < -mep
    for s in SDB: M_ &= np.abs(s + .1) > mep
    return nd.gaussian_filter(M_.astype(np.float32), 5) > .5
NUOC_M, LUA_M, XA_M = mat_ruong(RUONG_N, 1.15), mat_ruong(RUONG_L, .85), mat_ruong(RUONG_X, .8); SDN, SDL = co_dau(NUOC_M), co_dau(LUA_M | XA_M); YSAU, YMAT = .36, .13        # đáy ruộng, mặt nước thấp hơn bờ
HV = HV - YSAU * np.clip(SDN / .30 + .5, 0, 1); HD = HD - .22 * np.clip(SDN / .5 + .2, 0, 1)
dinh_m = (np.abs(bx - DINH_[0]) < DW) & (np.abs(bz - DINH_[1]) < DD); _t = (np.abs(bx - DINH_[0]) < 1.5) & (bz >= DINH_[1] + DD) & (bz < DINH_[1] + DD + 1.1); HD[dinh_m] += DH; HD[_t] += (DH * (1 - (bz - DINH_[1] - DD) / 1.1))[_t]
HE = 8.; Image.fromarray(np.round(np.clip(HD / HE, 0, 1) * 255).astype(np.uint8)).save(OUT + 'cao_thap.png')                                              # canh/mat_cao_anh.gd đọc
GIOI = (-47.2, -42.2, 47.6, 42.2)
def cao_ngoai(k): return (SDB[k] > -.62) & (SDB[k] < .38)
CHAN = np.zeros((bh, bw), bool)
for k in range(6): CHAN |= cao_ngoai(k) & ~duong_m
CHAN |= (np.abs(SDR) < .24) & (nd.maximum_filter(LECH * (np.abs(SDR) < .4), 5) > .24)                                                                     # hai bên đoạn dốc: lệch với ruộng thì có bờ đá chặn
CHAN |= ((np.abs(np.abs(bx - DINH_[0]) - DW) < .22) & (np.abs(bz - DINH_[1]) < DD + .2)) | ((np.abs(np.abs(bz - DINH_[1]) - DD) < .22) & (np.abs(bx - DINH_[0]) < DW + .2) & ~((np.abs(bx - DINH_[0]) < 1.45) & (bz > DINH_[1])))
DIM = ~CHAN & (bx > GIOI[0]) & (bx < GIOI[2]) & (bz > GIOI[1]) & (bz < GIOI[3]); DI = co_dau(DIM)
def tra(A, x, z): u, v = np.clip((np.asarray(z) - BZ0) / BS - .5, 0, bh - 1), np.clip((np.asarray(x) - BX0) / BS - .5, 0, bw - 1); return nd.map_coordinates(A, [np.atleast_1d(u), np.atleast_1d(v)], order=1)
tr1 = lambda A, x, z: float(tra(A, x, z)[0]); cao_d = lambda x, z: round(tr1(HD, x, z), 3); cao_v = lambda x, z: round(tr1(HV, x, z), 3)
_lb, _ = nd.label(DIM); _goc = _lb[int((40 - BZ0) / BS), int((-1 - BX0) / BS)]; NOI = _lb == _goc; print('cho di duoc noi lien', round(NOI.sum() / DIM.sum(), 3)); moc('luoi')
if os.environ.get('XEM_LUOI'):
    a = (HD / 15 * 200).clip(0, 255).astype(np.uint8); a = np.dstack([a, np.where(NOI, 160, 40).astype(np.uint8), np.where(NUOC_M, 220, np.where(LUA_M, 120, 0)).astype(np.uint8)]); Image.fromarray(a).save(os.environ['XEM_LUOI']); sys.exit()

# ======================== mặt đất ========================
H_, W_ = round(D0 / U), round(W0 / U)
DAT_N, DAT_S = np.array((206., 162, 104)), np.array((232., 192, 134))
def ve_nen():
    yy, xx = np.mgrid[0:H_, 0:W_].astype(np.float32); X, Z = (xx + .5) * U + BX0, (yy + .5) * U + BZ0; del xx, yy; pz = lambda A: nd.zoom(A.astype(np.float32), 3, order=1, mode='nearest', grid_mode=True)
    a = co_cn(X, Z, 9, 2.4).astype(np.float32); moc_chung.rng = np.random.default_rng(14); n0, n1, n2 = on(16, 8, X.shape).astype(np.float32), on(5, 4, X.shape).astype(np.float32), on(2, 4, X.shape).astype(np.float32); hat = np.kron(np.random.default_rng(3).random((H_ // 2 + 1, W_ // 2 + 1)).astype(np.float32), np.ones((2, 2), np.float32))[:H_, :W_]; moc('nen: co')
    a *= np.array((.90, 1.03, .74), np.float32); k = n0 * .6 + n1 * .4 > .5; a[k] *= np.array((.90, .99, .86), np.float32); k = n0 * .5 - n1 * .6 > .9; a[k] = a[k] * .6 + np.array((204., 188, 92), np.float32) * .4
    a *= (1 + .10 * pz(np.clip(HT, 0, 7.2)) / 7.2)[..., None]                                                                                          # lên cao cỏ sáng dần
    for c_, n_, b in (((240, 218, 98), .9984, n1), ((246, 242, 220), .9990, n0), ((232, 134, 54), .99935, n1)): k = (hat > n_) & (b > -.2); a[k] = c_      # hoa dại li ti
    dat = DAT_N.astype(np.float32) * (1 + .05 * np.round(n1 * 1.5) / 1.5 + .035 * np.round(n2 * 1.5) / 1.5)[..., None]; k = hat > .985; dat[k] *= .87; k = hat < .014; dat[k] *= 1.10
    def phu(m_, mau=dat, bac=4): m_ = np.round(np.clip(m_, 0, 1) * bac) / bac; a[:] = a * (1 - m_[..., None]) + mau * m_[..., None]
    # ---- chân vách: bóng đất ẩm; mép bậc: viền cỏ sáng rồi viền sẫm ----
    for k in range(10):
        s = pz(SDB[k]); q = (s < -.3) & (s > -2.4); a *= (1 - .40 * np.exp(-np.clip(-s - .55, 0, 9) / .45) * q)[..., None]; a[(s > -.34) & (s < -.12)] *= 1.13; a[(s > -.12) & (s < .06)] *= .93
    # ---- ruộng lúa: đất luống phủ rơm; ruộng nước: bờ đất đắp, bùn dưới đáy ----
    s = pz(SDL); r = ruong_dat(X, Z, 21).astype(np.float32); phu((s + .30 + .22 * n1 + .14 * n2) / .4, r); a *= (1 - .16 * np.exp(-np.abs(s) / .25))[..., None]
    s = pz(SDN); phu((s + .62 + .10 * n2) / .22, dat * np.array((.80, .74, .66), np.float32)); a[(s > -.52) & (s < -.30)] *= 1.16; a[(s > -.12) & (s < .10)] *= .72; bun = np.array((112., 98, 70), np.float32) * (1 + .10 * np.round(n1) + .07 * np.round(n2))[..., None]; k = s > .06; a[k] = bun[k]; moc('nen: ruong')
    # ---- đường đất: mép loang cỏ, vệt bánh xe, sỏi ----
    d1, d2, d3 = pz(SDR), pz(SDO), pz(SDE); phu(np.maximum.reduce([(d1 + .10) / .55, (d2 + .10) / .55, (d3 - .1) / .5]) + .16 * n1 + .12 * n2, dat, 5)
    for q, r_, o in ((d1, RD, 1.15), (d2, RDO, .95)):
        for e in (o, o + .10): k = (np.abs(r_ - q + .10 * n2 - e) < .09) & (q > 0) & (n2 > -1.0); a[k] *= (.90 if e == o else 1.035)
        k = (q > .3) & (np.abs(r_ - q) < .55 + .3 * n1); a[k] = a[k] * .82 + DAT_S.astype(np.float32) * .18                                             # giữa đường người đi nhiều, đất nhạt
    P = phien(X[0], Z[:, 0], 77, (.18, .32), (.20, .44), (.06, .12), .03); so_ = (P[0] > 0) & (P[5][..., 1] < .035) & (np.maximum(d1, d2) > -.2) & (np.maximum(d1, d2) < 1.3); g_ = np.array([(178., 158, 124), (204., 186, 152), (156., 134, 102)], np.float32)[(P[5][..., 0] * 3).astype(int) % 3]; k = np.roll(so_, (2, 1), (0, 1)) & ~so_; a[k] *= .82; a[so_] = g_[so_]; del P
    phu((1.05 - np.hypot((X - CHOI[0]) / 6.0, (Z - CHOI[1] - .8) / 4.0)) * 3 + .3 * n1 + .15 * n2, dat * .97); a = bong_(a, X, Z, CHOI[0] - 3.8, CHOI[0] + 3.8, CHOI[1] - 2.6, CHOI[1] + 2.6, .34, .7); a = bong_(a, X, Z, DINH_[0] - DW, DINH_[0] + DW, DINH_[1] - DD, DINH_[1] + DD, .32, .6)
    s = pz(np.where(LECH > .10, np.abs(SDR), 9.)); a *= (1 - .22 * np.exp(-s / .30))[..., None]                                                         # bóng dưới bờ đá hai bên dốc
    Image.fromarray(a.clip(0, 255).astype(np.uint8)).save(OUT + 'nen_doi.png', compress_level=3); moc('nen')
Image.new('RGBA', (8, 8), (0, 0, 0, 0)).save(OUT + 'nen.png')
if not (os.environ.get('GIU_NEN') and os.path.exists(OUT + 'nen_doi.png')): ve_nen()
chay = lambda t: exec(compile(open(os.path.join(here, t), encoding='utf8').read(), t, 'exec'), globals())
if not os.environ.get('CHI_NEN'): chay('tho_doi_bac_thang_do.py'); os.environ.get('CHI_DO') or chay('tho_doi_bac_thang_dat.py')
