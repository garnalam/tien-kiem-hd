"""Bản đồ Hỏa 12 - Ốc đảo Lục Châu, MAP CÓ QUÁI (ảnh gốc gen_ai/ban_do/hoa/luc_chau/anh_goc.png, user chọn Bản 1;
   bố cục duyệt 29/12/2026: gen_ai/ban_do/hoa/luc_chau/ban_phac_bo_cuc.png, số đo lấy từ ve_ban_phac.py, chỗ quái từ cho_quai.json).
   GIU_NEN=1 py -X utf8 tools/chay_dung.py tools/hoa_luc_chau.py   ->  canh/hoa/luc_chau/   (GIU_NEN=1: khỏi vẽ lại mặt cát, đáy hồ)
   Hồ lưỡi liềm giữa lòng chảo cát, mực nước -0.34, mép nông lội được, lòng sâu bị chặn. Bờ bắc có đình, giếng đậy nắp: chỗ nghỉ. Ba gò cát leo được. Rãnh đá dẫn nước xuống trấn.
   Nước còn trong; váng đen chỉ hiện về sau theo nhiệm vụ. Hình quái: tools/quai_luc_chau.py. Nắng chiếu từ đông nam như Hoàng Sa, sườn cồn phía tây nằm trong bóng."""
from hoa_dien import *
from ban_do import _qa, _quad_dinh, Atlas
from scipy.spatial import cKDTree
import moc_mai, moc_chung, json, time
T0 = time.time(); moc = lambda t: print(f'{time.time() - T0:5.1f}s', t, flush=True)
HOA = G + '/gen_ai/ban_do/hoa/'; AIC = HOA + 'luc_chau/'; AIS = HOA + 'hoang_sa/ai/'; AIP = HOA + 'phuong_hoang_son/ai/'; AIB = HOA + 'bien_lua/'; ap = lambda k: Image.open(AIP + k + '.png').convert('RGBA'); hs = lambda k: anh(k, AIS)
OUT = G + '/canh/hoa/luc_chau/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/hoa/luc_chau/'
rng = np.random.default_rng(1212); moc_chung.rng = rng; NUOC, CMAX = -.34, 12.
here = os.path.dirname(os.path.abspath(__file__)); chay = lambda t: exec(open(os.path.join(here, t), encoding='utf8').read(), globals())
def muon(t, a, b, doi=()):                                                                    # mượn nguyên một đoạn của map khác
    s = open(os.path.join(here, t), encoding='utf8').read(); i = s.index(a); s = s[i:s.index(b, i)]
    for x, y in doi: assert x in s, x; s = s.replace(x, y)
    exec(s, globals())
# ======================== bố cục (chép nguyên từ bản phác) ========================
def muot(ps, n=2):
    for _ in range(n): ps = [q for a, b in zip(ps, ps[1:] + ps[:1]) for q in ((a[0] * .75 + b[0] * .25, a[1] * .75 + b[1] * .25), (a[0] * .25 + b[0] * .75, a[1] * .25 + b[1] * .75))]
    return ps
def cong(ps, n=3):
    for _ in range(n): ps = [ps[0]] + [q for a, b in zip(ps, ps[1:]) for q in ((a[0] * .75 + b[0] * .25, a[1] * .75 + b[1] * .25), (a[0] * .25 + b[0] * .75, a[1] * .25 + b[1] * .75))] + [ps[-1]]
    return ps
DAT_M = muot([(-11, -33), (2, -33.6), (18, -33), (31, -31), (39, -25), (41, -14), (40, 4), (41, 16), (36, 26), (24, 31), (8, 33), (-10, 33), (-26, 31), (-37, 26), (-41, 14), (-40, 0), (-41, -13), (-36, -26), (-25, -31)], 3)
HANH = [[(-6, -31), (-7, -36), (-5, -42), (-3, -50), (3, -60), (7, -80)], [(37, -4), (42, -5), (48, -5), (58, -6), (76, -8)], [(0, 31), (0, 40), (0, 62)]]      # lối bắc, đông, nam kéo dài ra ngoài tầm đi
GO = [(-31, -20, 6), (31, 17, 6.4), (-14, 21, 5.4)]; DINH_ = (10., -19.); GIENG = (-8., -19.); LEU = (-34., -2.); GIAN = (-33.6, 13.); MANG = (18., 9.); LD = (22.7, 8.8)
UG = [(-7.4, -25), (-7.6, -30.6), (-9.4, -34.4), (-8.8, -38)]; RANH_D = cong([(6, 1), (6, 14), (4.6, 24), (4.6, 38)]) + [(4.6, 62)]; CHAU = [(-5.6, 32), (7.6, 32)]; CO_ = [(-7.4, 33), (9.4, 33), (39, -9.4), (39, .4), (-33, -9), (28, -14)]
DA = [(-22, 9, 1.1), (-36, 22, 1.5), (13, 26, 1.4), (24, 26, 1.2), (36, 7, 1.3), (-24, 27.6, 1.2), (28, 2, 1.1), (-35.6, -11.4, 1.1), (14, -30, 1.3), (35, -19, 1.4), (-21, -30.6, 1.1), (-3, 13, .8)]
DUONG_ = [(-13.6, -20, 1), (-11, -23.6, 1), (3.4, -21.6, 0), (6, -23.4, 1), (16, -22.6, 0), (17, -18, 1), (-37, -7.4, 1), (37, -21, 1), (-38, 19, 0)]; BUI_ = [(-1, -20.6), (24, -29), (-28, -28), (39, -14), (-39, 6), (38, 13), (-32, 28), (30, 28), (-16, 31), (17, 31.4), (-37, -16), (25, -31)]
NUI = [[(-80, -90), (-15, -90), (-14, -40), (-13, -34), (-25, -32), (-36, -27), (-42, -14), (-46, -12), (-80, -10)], [(80, -90), (2, -90), (3, -40), (1, -36), (18, -34), (32, -32), (40, -25), (42, -13), (46, -11), (80, -10)], [(80, 0), (46, 1), (42, 1.4), (42, 14), (46, 18), (80, 20)], [(-80, 2), (-46, 3), (-41.4, 2), (-42.4, 12), (-46, 14), (-80, 16)]]
LOI = [[(76, -8), (45, -5), (36, -4), (29.4, -2), (22, 4), (10, 7), (-8, 7), (-20, 4.6), (-28, 4), (-27, -4), (-28, -11), (-31, -14)], [(-31, -14), (-31, -24), (-24, -27), (-14, -27), (-3.4, -27.4), (-3, -36), (-3, -50), (3, -60), (7, -80)], [(-3.4, -27.4), (2, -26.4), (9, -27), (21, -27.6), (29, -23), (30.6, -14), (31, -6)], [(-1, 7), (-1, 20), (0, 28), (0, 62)], [(29.4, -2), (33, 6), (23, 14), (22, 21), (10, 21), (-1, 20)], [(-28, 4), (-28, 16), (-24, 22), (-14, 21), (-1, 20)]]
_q = json.load(open(AIC + 'cho_quai.json', encoding='utf8')); QUAI = {t: [tuple(q) for q in _q[k]] for t, k in (('linh_cau', 'L'), ('ran_ho', 'R'), ('cuop_nuoc', 'Đ'), ('cuop_cung', 'C'))}; QUAI['cuop_cung'] = [(9.4, 5.6) if q == (6.6, 5.1) else q for q in QUAI['cuop_cung']]      # một tay cung đứng đè lên rãnh nước: dời ra bờ
# sống cồn: [(x, z, cao)] từ bắc xuống nam, sườn dốc nằm bên tây (dãy phía nam chạy tây sang đông, sườn dốc quay ra ngoài)
CON = [([(-60, -78, 9), (-50, -64, 10), (-40, -54, 9), (-32, -46, 6.4), (-29, -41, 4)], 2.4, .74), ([(-34, -80, 9), (-27, -66, 10.4), (-19, -56, 8.6), (-13.4, -49, 5), (-13, -44.6, 2.6)], 2.3, .74), ([(-14, -82, 8), (-6, -70, 9.8), (-9, -61, 5), (-10, -56, 0)], 2.3, .74),
       ([(12, -82, 9), (19, -68, 10.6), (27, -57, 9.6), (21, -49, 6.6), (22, -43, 4)], 2.3, .74), ([(38, -82, 9), (43, -68, 10.6), (52, -56, 10), (45, -46, 7.4), (49, -38, 5.6), (55, -29, 4)], 2.4, .74), ([(66, -70, 9), (72, -52, 8), (66, -40, 7), (74, -26, 6)], 2.4, .74), ([(-74, -62, 8), (-66, -48, 8), (-58, -38, 7), (-50, -30, 5.6), (-47, -24, 4)], 2.4, .74),
       ([(-70, -24, 6), (-60, -15, 5), (-51, -9, 3.4), (-48.6, -3, 0)], 2.6, .74), ([(-68, 6, 5), (-57, 14, 4.8), (-50, 20, 4.2), (-47.6, 27, 3.2)], 2.6, .74), ([(58, -26, 4), (52, -18, 3.6), (54, -12, 0)], 2.4, .74), ([(51, 0, 0), (56, 6, 3.4), (51.6, 14, 4.2), (55, 23, 4)], 2.6, .74),
       ([(-72, 20, 4.4), (-60, 26, 4.4), (-50, 32.6, 4.4), (-41, 36.6, 4.6), (-31, 40, 4.2), (-20, 42.4, 3.4), (-10, 47, 1.4)], 2.5, .72), ([(12, 47, 1.4), (20, 42.6, 3.2), (30, 40.6, 4.2), (40, 36.4, 4.6), (49, 29.6, 4.6), (60, 21, 4.4), (74, 14, 4)], 2.5, .72), ([(-74, 44, 6), (-52, 51, 6), (-30, 55, 5), (-14, 62, 3)], 2.6, .72), ([(14, 62, 3), (30, 55, 5), (50, 50, 6), (74, 40, 6)], 2.6, .72)]
NGO = len(CON); CON += [([(x + .5, z - r * .62, 0), (x - .3, z - r * .28, 1.25), (x, z, 1.6), (x - .3, z + r * .3, 1.2), (x + .6, z + r * .62, 0)], 2.7, .48) for x, z, r in GO]      # ba gò cát trong bãi, leo được
def gan_d(X, Z, ds):
    d = np.full(np.shape(X), 999., np.float32)
    for (a, b), (c_, e) in zip(ds, ds[1:]): vx, vz = c_ - a, e - b; t = np.clip(((X - a) * vx + (Z - b) * vz) / (vx * vx + vz * vz + 1e-9), 0, 1); d = np.minimum(d, np.hypot(X - a - t * vx, Z - b - t * vz))
    return d
gan = lambda x, z, ds: float(gan_d(np.array([float(x)]), np.array([float(z)]), ds)[0])

# ======================== lưới: chỗ đi được, hồ, độ cao (0.125 một ô) ========================
BX0, BZ0, BW, BD, BS = -72., -78., 144., 135., .125; W0, D0 = BW, BD; bh, bw = round(BD / BS), round(BW / BS); by, bx = np.mgrid[0:bh, 0:bw]; bx, bz = ((bx + .5) * BS + BX0).astype(np.float32), ((by + .5) * BS + BZ0).astype(np.float32); del by
def na(ds):
    im = Image.new('L', (bw, bh)); D = ImageDraw.Draw(im); [D.polygon([((x - BX0) / BS, (z - BZ0) / BS) for x, z in V], fill=1) for V in ds]; return np.array(im) > 0
co_dau = lambda m: ((nd.distance_transform_edt(m) - nd.distance_transform_edt(~m)) * BS).astype(np.float32)      # > 0 trong mặt nạ
def tra(A, x, z): u, v = np.clip((np.asarray(z) - BZ0) / BS - .5, 0, bh - 1), np.clip((np.asarray(x) - BX0) / BS - .5, 0, bw - 1); return nd.map_coordinates(A, [np.atleast_1d(u), np.atleast_1d(v)], order=1)
def tr1(A, x, z):                                                                             # như tra() nhưng cho một điểm, nhanh hơn nhiều
    v, u = min(max((z - BZ0) / BS - .5, 0), bh - 1.001), min(max((x - BX0) / BS - .5, 0), bw - 1.001); i, j = int(v), int(u); v -= i; u -= j; return float((A[i, j] * (1 - u) + A[i, j + 1] * u) * (1 - v) + (A[i + 1, j] * (1 - u) + A[i + 1, j + 1] * u) * v)
dat_ = na([DAT_M]) | (np.minimum.reduce([gan_d(bx, bz, q) for q in HANH]) < 4.5); SDD = co_dau(dat_)
el = lambda cx, cz, a, b: ((bx - cx) / a) ** 2 + ((bz - cz) / b) ** 2
ho_ = (el(0, -12, 25, 13.4) < 1) & (el(1, -19, 19.4, 11.6) > 1); _l, _n = nd.label(ho_); ho_ = _l == 1 + np.argmax(np.bincount(_l.ravel())[1:]); ho_ = co_dau(co_dau(ho_) > 1.3) > -1.3; SDH = nd.gaussian_filter(co_dau(ho_), 3)      # > 0 trong hồ; bo tròn hai mũi lưỡi liềm
dr_ = gan_d(bx, bz, RANH_D); sau_ = SDH > 1.6; DI = co_dau(dat_ & ~sau_); BAC_N = (el(1, -19, 19.4, 11.6) < 1) & (bz > -29) & dat_ & ~ho_      # bờ bắc: chỗ nghỉ
muon('hoa_hoang_sa.py', 'def song_con', 'CAO_, KHUAT')
CAO_, KHUAT, *_ = dia_hinh(bx, bz); go_ = np.logical_or.reduce([el(x, z, r + 1.2, r + 1.2) < 1 for x, z, r in GO]) | (dat_ & (CAO_ < .62)); HE_ = np.where(go_, 1, np.clip((-SDD - .2) / 5., 0, 1) ** .8).astype(np.float32); HE_ *= np.clip((-SDH - 1.2) / 1.6, 0, 1); CAO_ = CAO_ * HE_; CAO_[CAO_ < .02] = 0; CAO_ = CAO_.astype(np.float32)
LOM = np.where(SDH > -1.15, np.interp(SDH, [-1.15, -.5, 0, 1.6, 3.6], [0, -.12, NUOC, -.74, -1.4]), 0).astype(np.float32); LOM = nd.gaussian_filter(LOM, 1.6); LOM[SDH < -1.5] = 0
THAP = np.minimum(LOM, np.interp(dr_, [.30, .62], [-.40, 0]) * (bz > .6)); CAO_L = CAO_ + LOM; cao_d = lambda x, z: round(tr1(CAO_L, x, z), 3)
Image.fromarray(np.round(np.clip(CAO_ / CMAX, 0, 1) * 255).astype(np.uint8)).save(OUT + 'cao_thap.png'); Image.fromarray(np.round(np.clip(-THAP, 0, 1) * 255).astype(np.uint8)).save(OUT + 'lom.png')      # canh/mat_cao_anh.gd đọc: he = 12 và he = -1
moc(f'dia hinh, cao nhat {CAO_.max():.1f}, trong bai {CAO_[dat_].max():.2f}')
# ---- bản đồ nước: r sát bờ, g nông, b lặng ----
g_ = np.where(SDH < 1.9, np.clip(.54 - .10 * np.clip(SDH / 1.6, 0, 1), 0, .54), .10 + .34 * np.exp(-(SDH - 1.9) / 1.2)); g_ = np.where((dr_ < 1) & (bz > 1.2), .40, g_); r_ = np.clip(1 - SDH / 1.5, 0, 1)
Image.fromarray((np.dstack([nd.gaussian_filter(r_, 1.6), np.clip(nd.gaussian_filter(g_, 2.4), 0, .55), np.ones_like(r_)]) * 255).astype(np.uint8)).resize((bw // 2, bh // 2), Image.BOX).save(OUT + 'ban_do_nuoc.png')

# ======================== mặt cát ========================
H_, W_ = round(D0 / U), round(W0 / U)
def ve_nen():
    yy, xx = np.mgrid[0:H_, 0:W_].astype(np.float32); X, Z = (xx + .5) * U + BX0, (yy + .5) * U + BZ0; r = np.random.default_rng(5); del xx, yy
    def nh(sg, c=4): n = nd.gaussian_filter(r.standard_normal((H_ // c + 1, W_ // c + 1)), sg); return np.kron((n / n.std()).astype(np.float32), np.ones((c, c), np.float32))[:H_, :W_]
    n0, n1, n2, n3 = nh((7, 18)), nh((2.2, 7)), nh((.8, 2.4)), nh((.6, 2.2), 2); hat = np.kron(r.random((H_ // 2 + 1, W_ // 2 + 1)).astype(np.float32), np.ones((2, 2), np.float32))[:H_, :W_]; hat3 = np.kron(r.random((H_ // 2 + 1, W_ // 6 + 1)).astype(np.float32), np.ones((2, 6), np.float32))[:H_, :W_]
    pz = lambda A, o=1: nd.zoom(A.astype(np.float32), (H_ / bh, W_ / bw), order=o)[:H_, :W_]
    Hq, Kq, Dq, Sq, _i = dia_hinh(X[::2, ::2], Z[::2, ::2]); no = lambda A: np.pad(nd.zoom(A.astype(np.float32), 2, order=1, grid_mode=True, mode='nearest'), ((0, 2), (0, 2)), mode='edge')[:H_, :W_]; h, sd_c, s_c = no(Hq), no(np.where(Kq, Dq, -Dq)), no(Sq); h *= pz(HE_); k_ = sd_c > 0; d_ = np.abs(sd_c); del Hq, Kq, Dq, Sq, sd_c; moc('nen: con')
    TONG = np.array([(222, 166, 98), (233, 179, 108), (243, 191, 118), (249, 201, 130), (253, 214, 148)], np.float32); a = TONG[np.digitize(n0 * .40 + n1 * .30 + n2 * .28 + (hat3 - .5) * .45 + (hat - .5) * .16, (-1.35, -.62, .42, 1.2))]
    g = np.sin(Z * 4.1 + n0 * 1.5 + np.sin(X * .42) * 1.1 + n2 * .3); v = (g > .90) & (n1 > -.35); a[v] *= .955; v = (g < -.94) & (n1 > .1); a[v] *= 1.03
    # sườn cồn, như Hoàng Sa
    tho = ~k_ & (h > .08); kh = k_ & (h > .05); p1 = np.sin(s_c * 3.3 + d_ * 1.15 + n1 * .5 + .9 * np.sin(d_ * .7 + s_c * .2)); a1 = a * (1 + .055 * np.clip(h / .35, 0, 1)[..., None] * np.clip(1 - d_ / 7, .25, 1)[..., None]); v = p1 > .62; a1[v] *= np.array((.945, .925, .89), np.float32); v = p1 < -.80; a1[v] = a1[v] * .6 + np.array((255, 228, 170), np.float32) * .4; a[tho] = a1[tho]; del a1
    TOI_C = np.array([(156, 110, 90), (171, 124, 99), (185, 137, 106)], np.float32); a2 = TOI_C[np.digitize(n1 * .45 + n2 * .35 + (hat3 - .5) * .5 + d_ * .10 - .3, (-.55, .55))]; p2 = np.sin(s_c * 2.5 - d_ * 1.0 + n1 * .5); v = p2 > .72; a2[v] = a2[v] * .72 + np.array((214, 154, 112), np.float32) * .28
    t = np.clip((h + .10 * n2 - .10) / .55, 0, 1); t = np.round(t * 4) / 4; a[kh] = (a * (1 - t[..., None]) + a2 * t[..., None])[kh]; del a2
    v = (d_ < .13) & (h > .4); a[v] = (255, 236, 186); v = (d_ >= .13) & (d_ < .30) & (h > .4) & ~k_; a[v] = a[v] * .5 + np.array((255, 226, 168), np.float32) * .5
    # lối đi: cát nén, dấu chân lạc đà rải từng cặp
    D3 = [pz(gan_d(bx, bz, q)) for q in LOI]; dl = np.minimum.reduce(D3); sh = pz(SDH); lm = np.clip((2.1 - dl + .30 * n1 + .16 * n2) / .9, 0, 1) * np.clip((-sh - 2.2) * .8, 0, 1); q_ = np.round(lm * 3) / 3 * .42; a = a * (1 - q_[..., None]) + np.array((226, 172, 110), np.float32) * q_[..., None]
    for dd in D3:
        for o in (.55, 1.25): v = (np.abs(dd + .08 * n2 - o) < .10) & (lm > .4) & (n3 > -.2) & (np.sin((X + Z) * 5.2 + o * 7) > .1); a[v] *= np.array((.86, .83, .80), np.float32)
    del D3
    # ven hồ: cát ẩm, cỏ non mọc lởm chởm
    b_ = -sh + .22 * n1 + .16 * n2; q_ = np.round(np.clip((1.7 - b_) / 1.1, 0, 1) * 4) / 4; a *= (1 - .26 * q_)[..., None]; CO_N = co(H_, W_).astype(np.float32) * np.array((1.72, 1.40, .84), np.float32); v = (b_ > .28) & (b_ < 1.9 + .5 * n0) & (n3 + .5 * n2 > -.55 + .5 * np.clip(b_ - 1.2, 0, 1)); a[v] = CO_N[v]; v2 = v & (b_ > 1.5); a[v2] = a[v2] * .75 + np.array((214, 176, 92), np.float32) * .25; v = (b_ > .10) & (b_ <= .28); a[v] = np.array((150, 108, 66), np.float32) * (1 + .06 * n2[v])[:, None]
    q_ = np.exp(-((X - 1) / 15.) ** 4 - ((Z + 20.6) / 4.6) ** 4); v = (q_ > .2) & (q_ + .22 * n0 + .16 * n1 > .72) & (n3 + n2 > -.1) & (sh < -1.7); a[v] = CO_N[v] * .86 + np.array((236, 190, 110), np.float32) * .14; del CO_N      # bãi cỏ thưa quanh đình, giếng
    # nền nhà: đất nện quanh đình, giếng, máng nước, lều, giàn nho
    for (x, z), rx, rz, k in ((DINH_, 5.6, 5.0, .7), (GIENG, 3.4, 3.0, .7), (MANG, 4.6, 2.8, .45), (LEU, 4.8, 3.6, .5), (GIAN, 4.8, 4.0, .5)): q = np.hypot((X - x) / rx, (Z - z) / rz) + .07 * n1 + .04 * n2; t = np.round(np.clip((1.05 - q) / .22, 0, 1) * 3) / 3 * k; a = a * (1 - t[..., None]) + np.array((214, 164, 112), np.float32) * (1 + .03 * n2)[..., None] * t[..., None]
    # rãnh nước: cát ẩm hai bên; đường nam lát đá, cát phủ lên từng mảng
    dn = pz(np.minimum(dr_, 9)); v = (dn < 1.75 + .2 * n1) & (Z > 1.6); a[v] *= .90; v = (dn < 1.35 + .16 * n2) & (Z > 1.6); a[v] *= .90
    LA = np.asarray(lat_vuong(X, Z, (226., 192, 150), 1.05, 6, .06, .76), np.float32); q = np.clip((Z - 25.5) / 5.5, 0, 1); v = (np.abs(X + .02) < 2.75 + .10 * n2) & (q + .30 * n0 + .22 * n1 > .42) & (Z > 25); a[v] = LA[v]; v3 = v & (n1 + .6 * n2 > .95); a[v3] = a[v3] * .35 + np.array((243, 196, 124), np.float32) * .65; v = (np.abs(np.abs(X + .02) - 2.86) < .11) & (q > .55); a[v] = np.array((176, 134, 98), np.float32); del LA
    # chân vách đá: bụi đỏ, bóng
    dn = pz(np.minimum(nd.distance_transform_edt(~(na(NUI) & (SDD > -7))) * BS, 30).astype(np.float32)); q_ = np.round(np.clip(1.02 - dn / 3.4 + .16 * n1 + .1 * n2, 0, 1) * 5) / 5; a = a * (1 - .5 * q_[..., None]) + np.array((186, 112, 78), np.float32) * .5 * q_[..., None]; a *= (1 - .20 * np.round(np.clip(np.exp(-dn / 1.2), 0, 1) * 4) / 4)[..., None]
    v = hat > .994; a[v] *= .84; v = hat < .006; a[v] = a[v] * .7 + 255 * .3; a *= np.array((1.0, .955, .97), np.float32); im = Image.fromarray(a.clip(0, 255).astype(np.uint8)); D = ImageDraw.Draw(im); px = lambda x, z: ((x - BX0) / U, (z - BZ0) / U); gg = np.random.default_rng(8); moc('nen: mau'); dem = 0
    while dem < 1500:                                                                         # sỏi đỏ, vụn cỏ khô, dày quanh mép bãi, thưa giữa lối
        x, z = gg.uniform(-60, 60), gg.uniform(-44, 48); s = tr1(SDD, x, z)
        if tr1(CAO_, x, z) > .5 or tr1(SDH, x, z) > -.5 or tr1(dr_, x, z) < 1.4 or (s > 4 and gg.random() < .6) or min(gan(x, z, q) for q in LOI) < 1.8 and gg.random() < .8: continue
        dem += 1; X_, Y_ = px(x, z); t = gg.random()
        if t < .72: w = int(gg.integers(3, 8)); D.ellipse([X_ - 1, Y_ + 1, X_ + w - 1, Y_ + w * .7 + 1], fill=(192, 136, 86)); c_ = ((172, 96, 68), (196, 118, 82), (150, 118, 100), (120, 74, 60))[int(gg.integers(4))]; D.ellipse([X_, Y_, X_ + w - 1, Y_ + w * .6], fill=c_); D.line([X_ + w * .4, Y_, X_ + w - 2, Y_], fill=tuple(min(255, v + 44) for v in c_))
        else: q = ((166, 148, 62), (206, 172, 84), (132, 98, 66))[int(gg.integers(3))]; [D.line([X_ + i * 2, Y_, X_ + i * 2 + int(gg.integers(-2, 3)), Y_ - int(gg.integers(3, 7))], fill=q) for i in range(3)]
    im.save(OUT + 'nen_cat.png'); moc('nen')
def ve_day():                                                                                     # đáy hồ: cát ở mép nông, bùn xanh ở chỗ sâu, sỏi, rong
    q = 12; h, w = round(BD * q), round(BW * q); r = np.random.default_rng(45); n = nd.zoom(r.standard_normal((h // 60 + 2, w // 60 + 2)), 60, order=1)[:h, :w]; n2 = np.kron(r.standard_normal((h // 2 + 1, w // 2 + 1)), np.ones((2, 2)))[:h, :w]
    s = nd.zoom(SDH, (h / bh, w / bw), order=1)[:h, :w]; t = np.clip(1.15 - s / 3.4, 0, 1)[..., None]; k = 1 + .06 * np.round(n * 2) / 2 + .035 * n2; im = Image.fromarray(((np.array((234., 200, 140)) * t + np.array((92., 132, 112)) * (1 - t)) * k[..., None]).clip(0, 255).astype(np.uint8)).convert('RGBA')
    D = Image.open(G + '/gen_ai/ban_do/thuy/pho_kenh/ai/day_kenh.png').convert('RGBA'); O = [(lambda b: b.crop(b.getbbox()))(D.crop((80 * i, 80 * j, 80 * i + 80, 80 * j + 80))) for j in (0, 1) for i in (0, 1, 2)]; V = []
    for _ in range(3400):
        X, Y = r.uniform(-26, 26), r.uniform(-27, 3)
        if tr1(SDH, X, Y) > .5: V.append((Y, X, r.choice(6, p=(.30, .20, .05, .24, .17, .04)), r.uniform(.2, .42)))
    for Y, X, l, t in sorted(V):
        o = O[l]; t *= .45 if l == 5 else .8 if l > 2 else 1.; w_, h_ = max(5, round(o.width * t)), max(5, round(o.height * t * (1.2 if l < 3 else .7))); o = (ImageOps.mirror(o) if r.random() < .5 else o).resize((w_, h_), Image.LANCZOS); a = np.array(o); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); o = Image.fromarray(a); im.paste(o, (round((X - BX0) * q) - w_ // 2, round((Y - BZ0) * q) - h_), o)
    im.convert('RGB').save(OUT + 'day_ho.png'); moc('day ho')
Image.new('RGBA', (8, 8), (0, 0, 0, 0)).save(OUT + 'nen.png')
if not (os.environ.get('GIU_NEN') and os.path.exists(OUT + 'nen_cat.png') and os.path.exists(OUT + 'day_ho.png')): ve_nen(); ve_day()
if not os.environ.get('CHI_NEN'): chay('hoa_luc_chau_do.py'); os.environ.get('CHI_DO') or chay('hoa_luc_chau_dat.py')
