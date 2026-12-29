"""Bản đồ Hỏa 09 - Hoàng Sa, MAP CÓ QUÁI (ảnh chốt gen_ai/ban_do/hoa/y_tuong/hoang_sa_chot.png,
   bố cục duyệt 24/12/2026: gen_ai/ban_do/hoa/hoang_sa/ban_phac_bo_cuc.png).   py -X utf8 tools/hoa_hoang_sa.py <thu-muc-project>   ->  canh/hoa/hoang_sa/   (GIU_NEN=1: khỏi vẽ lại mặt cát)
   Hai lòng chảo: tây có vòng cát cháy, xe gãy; đông có hồ dương khô, xương lạc đà. Đụn giữa cao 4-5, có khe thông; sườn đông thoải leo được, sườn tây dốc thì tuột cát (canh/truot_cat.gd).
   Nam: Chợ Sa Mạc. Tây: Ốc đảo Lục Châu, đông: Cồn Cát Hát (chưa có, khóa). Mặt trời map này chiếu từ đông nam (ngược các map khác) để sườn dốc phía tây nằm trong bóng như ảnh chốt."""
from hoa_dien import *
import time
from scipy.spatial import cKDTree
T0 = time.time(); moc = lambda t: print(f'{time.time() - T0:5.1f}s', t, flush=True)
HOA = G + '/gen_ai/ban_do/hoa/'; AIS = HOA + 'hoang_sa/ai/'; hs = lambda k: anh(k, AIS)
OUT = G + '/canh/hoa/hoang_sa/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/hoa/hoang_sa/'
rng = np.random.default_rng(909); moc_chung.rng = rng
# ======================== bố cục ========================
VONG = (-23., 1., 14., 10.4)                                                               # vòng cát cháy: tâm, hai bán kính
TAY = [(-92, -1), (-54, -1), (-44, -1), (-37, .72), (-30, 1)]; DONG = [(-16, 1.4), (-9, 1.4), (0, 1.6), (10, .4), (22, -3), (36, -9), (54, -12), (92, -13)]; NAM = [(-20.6, 9), (-19, 13), (-17, 22), (-11, 32), (-8, 43), (-8, 70)]
AO = (-55.4, -13.2, 7.2, 4.4)
CUOP = [(-44, 11.4), (-36.6, 18.6), (-33.4, 12.0), (-29, 18)] + [(-47, 16), (-39.5, 9.5), (-15, -20), (-22, -18)]; CAP = [(22, 3), (31, 7), (43, 1.4), (35, 13), (27.4, -3.4)] + [(17, -18), (28.5, -15.5), (37.5, -17), (18, 22), (38, 20)]   # thêm 28/12/2026 (user: quái các map hơi ít)
DAN, BUOC, LINH = (-23.8, -2.6), (9.2, 4.4), (-3.6, 29.0); LD = (-19.2, -3.6); XE = (-39.6, 15.0); XUONG = (26.6, 11.2); CAY = (37.4, 3.4)
# sống cồn: [(x, z, cao)] từ bắc xuống nam, sườn dốc luôn nằm bên tây; (bề rộng sườn thoải theo chiều cao, độ dốc sườn khuất)
CON = [([(6, -44, 7), (9.6, -34, 6.4), (10.4, -27, 5.6), (6.4, -20.6, 4.9), (9.4, -14.4, 4.4), (7.4, -9.2, 2.8), (8.8, -5.2, 0)], 2.7, .74),
       ([(6.6, 7.0, 0), (5.4, 11.6, 2.8), (9.4, 18.4, 4.6), (5.6, 26.6, 5.0), (8.8, 34.6, 5.2), (6.4, 44, 5.4), (9, 70, 5.4)], 2.5, .74),
       # phía bắc: mấy lớp cồn chồng nhau
       ([(-37, -66, 7), (-30, -53, 9.5), (-21, -43, 9.4), (-14.6, -36, 6.4), (-7.4, -31, 2.8), (-2.6, -28.6, 0)], 2.4, .74), ([(-11, -68, 7), (-5, -56, 9.8), (2, -47, 9.6), (-1.6, -40, 7), (2.6, -34, 3.6), (4, -30.6, 0)], 2.3, .74),
       ([(17, -68, 7), (22, -55, 10.4), (30, -45, 9.8), (24.6, -38, 6.6), (27.4, -32, 2.6), (26, -29, 0)], 2.3, .74), ([(43, -70, 8), (48, -58, 10.6), (56, -46, 10), (62, -36, 7), (68, -28, 5)], 2.4, .74), ([(-70, -66, 8), (-62, -54, 9.5), (-54, -46, 9), (-46, -40, 6)], 2.4, .74),
       ([(-92, -34, 6), (-80, -28, 5.6), (-70, -22, 3), (-65, -18, 0)], 2.6, .74), ([(66, -44, 5), (76, -32, 6), (84, -22, 5), (90, -18, 3)], 2.6, .74),
       # phía nam, thấp để không che đường
       ([(-84, 13, 4.6), (-70, 19, 4.2), (-58, 24.6, 3.6), (-48, 25.4, 4.2), (-38, 30.6, 4.4), (-29, 34.4, 3.6), (-22.6, 40, 2.4), (-20, 47, 1.2)], 2.6, .72), ([(-76, 34, 6), (-58, 38, 6), (-44, 45, 5.6), (-32, 54, 5), (-24, 66, 4)], 2.6, .72),
       ([(15, 39.4, 1.0), (19, 37.2, 2.8), (25, 36, 3.2), (32, 34.8, 4.0), (42, 31, 4.6), (54, 25.4, 4.4), (66, 21, 4.4), (86, 13, 4)], 2.4, .72), ([(44, 66, 6), (50, 52, 6), (62, 42, 6), (84, 32, 6)], 2.4, .72),
       ([(-60, 4.4, 0), (-57.4, 8.4, 1.6), (-55.4, 12.8, 1.9), (-56.6, 17, 0)], 2.6, .5), ([(57, -2.6, 0), (58, 3, 2.2), (62, 9, 2.8), (60, 16, 2)], 2.6, .5),
       # đụn con trong bãi, bước qua được
       ([(-35.6, -17.6, 0), (-33.4, -15, .75), (-32.6, -12, 0)], 4.4, .40), ([(-10.4, -20.6, 0), (-7.8, -17, .85), (-8.2, -12.6, 0)], 4.2, .40), ([(20.6, -20.4, 0), (22.6, -17, .8), (22.2, -13.4, 0)], 4.4, .40), ([(43.6, 11, 0), (46, 14.4, .9), (45.4, 18.6, 0)], 4.0, .40), ([(-12.6, 13.6, 0), (-10.6, 17, .7), (-10.8, 20.6, 0)], 4.2, .40)]
VIEN = [(-54, -5.6), (-47.6, -7.2), (-46.4, -13), (-47.6, -19), (-41, -22.8), (-31, -24.4), (-25.4, -27.4), (-14, -27.6), (0, -27.4), (12, -27.8), (24, -27.0), (30, -25.8), (40, -24.6), (46.6, -20.8), (54, -19.6), (54, -4), (54.6, 3), (54, 23.6), (41.6, 29.2), (32, 33), (24, 34.2), (16.6, 35.4), (9, 38.6), (6, 43), (-17, 43), (-20, 38.4), (-28, 33), (-37.4, 29.2), (-47.8, 24), (-54, 22.4), (-53.4, 9), (-54, 4.4)]
muot = lambda ds: [tuple(p) for p in cong_muot(ds, .8)]
def gan_d(X, Z, ds):
    d = np.full(np.shape(X), 999., np.float32)
    for (a, b), (c_, e) in zip(ds, ds[1:]): vx, vz = c_ - a, e - b; t = np.clip(((X - a) * vx + (Z - b) * vz) / (vx * vx + vz * vz), 0, 1); d = np.minimum(d, np.hypot(X - a - t * vx, Z - b - t * vz))
    return d
gan = lambda x, z, ds: float(gan_d(np.array([float(x)]), np.array([float(z)]), ds)[0])

# ======================== địa hình (0.25 một ô) ========================
BX0, BZ0, BW, BD, BS = -78., -72., 156., 132., .25; W0, D0 = BW, BD; ZC = BZ0 + BD / 2; bh, bw = round(BD / BS), round(BW / BS); by, bx = np.mgrid[0:bh, 0:bw]; bx, bz = ((bx + .5) * BS + BX0).astype(np.float32), ((by + .5) * BS + BZ0).astype(np.float32)
def song_con(ds):                                                                            # chia đều sống cồn, cao đi theo
    q = np.array(ds, float); s = np.concatenate(([0], np.cumsum(np.hypot(*np.diff(q[:, :2], axis=0).T)))); u = np.arange(0, s[-1], .25)
    from scipy.interpolate import PchipInterpolator, CubicSpline
    f = CubicSpline(s, q[:, :2]); return np.column_stack([f(u), PchipInterpolator(s, q[:, 2])(u)]), f(u, 1), u
SC = [(*song_con(ds), w, k) for ds, w, k in CON]; CAYSC = [cKDTree(q[:, :2]) for q, *_ in SC]
def dia_hinh(X, Z):
    """-> cao, khuất (sườn dốc), cách sống, dọc sống, số cồn. Cao = lớn nhất trong các nón cát đổ xuống từ từng điểm của sống, nên chân cồn liền mạch, không gãy bậc"""
    p = np.column_stack([np.ravel(X), np.ravel(Z)]).astype(np.float32); n = len(p); H = np.zeros(n, np.float32); K = np.zeros(n, bool); D_ = np.full(n, 99., np.float32); S_ = np.zeros(n, np.float32); I = np.full(n, -1)
    for i, ((q, t, u, w, k), cay) in enumerate(zip(SC, CAYSC)):
        hm = q[:, 2].max(); R = hm * max(1 / k, w) + .5; s = np.flatnonzero((p[:, 0] > q[:, 0].min() - R) & (p[:, 0] < q[:, 0].max() + R) & (p[:, 1] > q[:, 1].min() - R) & (p[:, 1] < q[:, 1].max() + R))
        if not len(s): continue
        d, jj = cay.query(p[s], distance_upper_bound=R); ok = np.isfinite(d); s, d, jj = s[ok], d[ok].astype(np.float32), jj[ok]; hc = q[jj, 2]; v = p[s] - q[jj, :2]; tay = t[jj, 0] * v[:, 1] - t[jj, 1] * v[:, 0] > 0
        f = lambda h_, d_, ty: np.where(ty, h_ - d_ * k, h_ * np.clip(1 - d_ / np.maximum(h_ * w, .01), 0, 1) ** 1.15); h = f(hc, d, tay); q2 = q[::2].astype(np.float32); hq = q2[:, 2][None]
        for a in range(0, len(s), 24000): e = slice(a, a + 24000); dd = np.hypot(p[s[e], 0][:, None] - q2[:, 0][None], p[s[e], 1][:, None] - q2[:, 1][None]); h[e] = np.maximum(h[e], f(hq, dd, tay[e][:, None]).max(1))
        m_ = h > np.maximum(H[s], 1e-4); s = s[m_]; H[s] = h[m_]; K[s] = tay[m_]; D_[s] = d[m_]; S_[s] = u[jj][m_]; I[s] = i
    r = np.shape(X); return [a.reshape(r) for a in (H, K, D_, S_, I)]
CAO_, KHUAT, CACH, DOC_S, SO_C = dia_hinh(bx, bz); moc('dia hinh')
dg_ = np.minimum.reduce([gan_d(bx, bz, d) for d in (TAY, DONG, NAM)]); CAO_ *= np.clip((dg_ - 2.2) / 3.4, 0, 1) ** .8                                  # đường đoàn buôn luôn bằng
for x, z in CAP: CAO_ = np.maximum(CAO_, .34 * np.exp(-(((bx - x) / 1.15) ** 2 + ((bz - z) / .85) ** 2)))                                                    # ụ cát có bọ cạp vùi
ao_ = ((bx - AO[0]) / AO[2]) ** 2 + ((bz - AO[1]) / AO[3]) ** 2; CAO_ *= np.clip((np.sqrt(ao_) - 1.0) * 1.6, 0, 1); LOM = np.where(ao_ < 1.25, -.62 * np.clip((1.12 - np.sqrt(ao_)) * 3.4, 0, 1), 0)
CAO_[CAO_ < .02] = 0; CAO_ = CAO_.astype(np.float32); CMAX = 12.
def tra(A, x, z): u, v = np.clip((np.asarray(z) - BZ0) / BS - .5, 0, bh - 1), np.clip((np.asarray(x) - BX0) / BS - .5, 0, bw - 1); return nd.map_coordinates(A, [np.atleast_1d(u), np.atleast_1d(v)], order=1)
cao_d = lambda x, z: round(float(tra(CAO_, x, z)[0]), 3)
Image.fromarray(np.round(np.clip(CAO_ / CMAX, 0, 1) * 255).astype(np.uint8)).save(OUT + 'cao_thap.png')                                                       # canh/mat_cao_anh.gd đọc, he = 12

# ======================== mặt cát ========================
H_, W_ = round(D0 / U), round(W0 / U)
def ve_nen():
    yy, xx = np.mgrid[0:H_, 0:W_].astype(np.float32); X, Z = (xx + .5) * U + BX0, (yy + .5) * U + BZ0; r = np.random.default_rng(5); del xx, yy
    def nh(sg, c=4): n = nd.gaussian_filter(r.standard_normal((H_ // c + 1, W_ // c + 1)), sg); return np.kron((n / n.std()).astype(np.float32), np.ones((c, c), np.float32))[:H_, :W_]
    n0, n1, n2, n3 = nh((7, 18)), nh((2.2, 7)), nh((.8, 2.4)), nh((.6, 2.2), 2); hat = np.kron(r.random((H_ // 2 + 1, W_ // 2 + 1)).astype(np.float32), np.ones((2, 2), np.float32))[:H_, :W_]; hat3 = np.kron(r.random((H_ // 2 + 1, W_ // 6 + 1)).astype(np.float32), np.ones((2, 6), np.float32))[:H_, :W_]
    pz = lambda A, o=1: nd.zoom(A.astype(np.float32), (H_ / bh, W_ / bw), order=o)[:H_, :W_]
    # sống cồn phải sắc: tính lại ở lưới mịn gấp đôi điểm ảnh
    Hq, Kq, Dq, Sq, _i = dia_hinh(X[::2, ::2], Z[::2, ::2]); no = lambda A: nd.zoom(A.astype(np.float32), 2, order=1, grid_mode=True, mode='nearest')[:H_, :W_]; h, sd_c, s_c = no(Hq), no(np.where(Kq, Dq, -Dq)), no(Sq); k_ = sd_c > 0; d_ = np.abs(sd_c); del Hq, Kq, Dq, Sq, sd_c; moc('nen: con')
    hp = pz(CAO_); co_con = np.clip(hp / .35, 0, 1)
    TONG = np.array([(222, 166, 98), (233, 179, 108), (243, 191, 118), (249, 201, 130), (253, 214, 148)], np.float32)
    kk = n0 * .40 + n1 * .30 + n2 * .28 + (hat3 - .5) * .45 + (hat - .5) * .16; a = TONG[np.digitize(kk, (-1.35, -.62, .42, 1.2))]
    # gợn gió trên bãi bằng: vệt ngắn chạy ngang, uốn nhẹ
    g = np.sin(Z * 4.1 + n0 * 1.5 + np.sin(X * .42) * 1.1 + n2 * .3); v = (g > .90) & (n1 > -.35); a[v] *= .955; v = (g < -.94) & (n1 > .1); a[v] *= 1.03
    # sườn cồn
    tho = ~k_ & (h > .10); kh = k_ & (h > .06)
    p1 = np.sin(s_c * 3.3 + d_ * 1.15 + n1 * .5 + .9 * np.sin(d_ * .7 + s_c * .2)); a1 = a * (1 + .055 * co_con[..., None] * np.clip(1 - d_ / 7, .25, 1)[..., None]); v = p1 > .62; a1[v] *= np.array((.945, .925, .89), np.float32); v = p1 < -.80; a1[v] = a1[v] * .6 + np.array((255, 228, 170), np.float32) * .4
    a[tho] = a1[tho]; del a1
    TOI_C = np.array([(156, 110, 90), (171, 124, 99), (185, 137, 106)], np.float32); a2 = TOI_C[np.digitize(n1 * .45 + n2 * .35 + (hat3 - .5) * .5 + d_ * .10 - .3, (-.55, .55))]; p2 = np.sin(s_c * 2.5 - d_ * 1.0 + n1 * .5); v = p2 > .72; a2[v] = a2[v] * .72 + np.array((214, 154, 112), np.float32) * .28
    t = np.clip((h + .10 * n2 - .10) / .55, 0, 1); t = np.round(t * 4) / 4 * np.where(h.max() > 0, 1, 0); a[kh] = (a * (1 - t[..., None]) + a2 * t[..., None])[kh]; del a2
    v = (d_ < .13) & (h > .5); a[v] = (255, 236, 186); v = (d_ >= .13) & (d_ < .30) & (h > .5) & ~k_; a[v] = a[v] * .5 + np.array((255, 226, 168), np.float32) * .5
    # đường đoàn buôn: cát nén, vệt bánh xe, dấu chân lạc đà
    dl = pz(dg_); D3 = [pz(gan_d(bx, bz, q)) for q in (TAY, DONG, NAM)]; vq = np.sqrt(((X - VONG[0]) / VONG[2]) ** 2 + ((Z - VONG[1]) / VONG[3]) ** 2)
    lm = np.clip((2.5 - dl + .30 * n1 + .16 * n2) / .9, 0, 1) * np.clip((vq - .80) * 5, 0, 1); q_ = np.round(lm * 3) / 3 * .55; a = a * (1 - q_[..., None]) + np.array((224, 168, 106), np.float32) * q_[..., None]
    for dd in D3:
        for o in (.42, 1.02, 1.62): v = (np.abs(dd + .06 * n2 - o) < .10) & (lm > .4) & (n3 > -.75); a[v] *= np.array((.88, .855, .83), np.float32); v = (np.abs(dd + .06 * n2 - o - .16) < .05) & (lm > .4); a[v] *= 1.05
    # vòng cát cháy: loang lổ, chỗ đậm chỗ nhạt
    e = np.abs(vq - 1) * 12.2; m_ = np.clip(1.10 - e / 1.05 + .42 * n2 + .30 * n1 + (hat3 - .5) * .7, 0, 1) * (e < 3.2); q_ = np.round(m_ * 4) / 4 * .80; CH = np.array([(70, 46, 50), (96, 66, 62), (126, 90, 76)], np.float32)[np.digitize(n3 * .6 + (hat - .5) * 1.4, (-.35, .5))]; a = a * (1 - q_[..., None]) + CH * q_[..., None]
    v = (vq < 1) & (hat > .985) | ((e < 3.4) & (hat > .94)); a[v] = a[v] * .45 + np.array((84, 58, 58), np.float32) * .55; a *= (1 - .05 * np.clip((1 - vq) * 6, 0, 1))[..., None]
    # ụ cát bọ cạp: bóng mép tây, sáng mép đông
    for x, z in CAP: q = np.hypot((X - x) / 1.15, (Z - z) / .85); t = np.clip((x + .25 - X) / 1.1, -1, 1) * np.exp(-(q / 1.05) ** 4) + .10 * n2 * (q < 1.5); t = np.round(t * 5) / 5; a *= (1 - np.clip(t, 0, 1)[..., None] * np.array((.24, .29, .30), np.float32)) * (1 + .07 * np.clip(-t, 0, 1))[..., None]; v = (np.abs(q + .08 * n1 - 1.5) < .05) & (n3 > .1); a[v] *= .92
    # ao: cát ẩm
    q = np.sqrt(pz(np.minimum(ao_, 9).astype(np.float32))) + .05 * n1; a *= (1 - .30 * np.round(np.clip((1.42 - q) / .42, 0, 1) * 4) / 4)[..., None]; v = (q < 1.30 + .06 * n2) & (q > .98) & (n3 > -.1); a[v] = a[v] * .5 + np.array((120, 128, 60), np.float32) * .5
    # chân núi đá: bụi đỏ, bóng
    im = Image.new('L', (bw, bh)); D = ImageDraw.Draw(im); [D.polygon([((x - BX0) / BS, (z - BZ0) / BS) for x, z in q], fill=1) for q in NUI]; dn = pz(np.minimum(nd.distance_transform_edt(np.array(im) == 0) * BS, 30).astype(np.float32)); q_ = np.round(np.clip(1.02 - dn / 3.6 + .16 * n1 + .1 * n2, 0, 1) * 5) / 5; a = a * (1 - .5 * q_[..., None]) + np.array((186, 112, 78), np.float32) * .5 * q_[..., None]; a *= (1 - .20 * np.round(np.clip(np.exp(-dn / 1.2), 0, 1) * 4) / 4)[..., None]
    v = hat > .994; a[v] *= .84; v = hat < .006; a[v] = a[v] * .7 + 255 * .3
    a *= np.array((1.0, .955, .97), np.float32); im = Image.fromarray(a.clip(0, 255).astype(np.uint8)); D = ImageDraw.Draw(im); px = lambda x, z: ((x - BX0) / U, (z - BZ0) / U); gg = np.random.default_rng(8); moc('nen: mau'); dem = 0
    while dem < 1500:                                                                         # sỏi đỏ, vụn gỗ khô; dày quanh chân núi, thưa giữa bãi
        x, z = gg.uniform(-74, 74), gg.uniform(-31, 56); hh = cao_d(x, z); vv = math.hypot((x - VONG[0]) / VONG[2], (z - VONG[1]) / VONG[3])
        if hh > .4 or (gan(x, z, TAY) < 2.2 or gan(x, z, DONG) < 2.2 or gan(x, z, NAM) < 2.2) and gg.random() < .85 or math.hypot((x - AO[0]) / AO[2], (z - AO[1]) / AO[3]) < 1.3: continue
        dem += 1; X_, Y_ = px(x, z); t = gg.random()
        if t < .74: w = int(gg.integers(3, 8)); D.ellipse([X_ - 1, Y_ + 1, X_ + w - 1, Y_ + w * .7 + 1], fill=(192, 136, 86)); c_ = ((172, 96, 68), (196, 118, 82), (150, 118, 100), (120, 74, 60))[int(gg.integers(4))]; D.ellipse([X_, Y_, X_ + w - 1, Y_ + w * .6], fill=c_); D.line([X_ + w * .4, Y_, X_ + w - 2, Y_], fill=tuple(min(255, v + 44) for v in c_))
        else: go = gg.uniform(0, 6.28); L = gg.uniform(4, 12); D.line([X_, Y_ + 1, X_ + L * math.cos(go), Y_ + 1 + L * .6 * math.sin(go)], fill=(196, 142, 90)); D.line([X_, Y_, X_ + L * math.cos(go), Y_ + L * .6 * math.sin(go)], fill=((132, 98, 66), (166, 128, 88))[int(gg.integers(2))])
    im.save(OUT + 'nen_cat.png'); moc('nen')
NUI = [[(-84, -52), (-36, -52), (-32, -36), (-26.6, -29.6), (-31, -26.4), (-41, -24.6), (-49, -21.6), (-56, -21), (-66, -26), (-84, -30)], [(35, -52), (84, -52), (84, -30), (66, -24), (54, -21.6), (47, -22.8), (40.6, -26.4), (31.4, -27.6), (30.6, -31), (34, -38)]]
Image.new('RGBA', (8, 8), (0, 0, 0, 0)).save(OUT + 'nen.png')
if not (os.environ.get('GIU_NEN') and os.path.exists(OUT + 'nen_cat.png')): ve_nen()
here = os.path.dirname(os.path.abspath(__file__)); chay = lambda t: exec(open(os.path.join(here, t), encoding='utf8').read(), globals())
if not os.environ.get('CHI_NEN'): chay('hoa_hoang_sa_do.py'); os.environ.get('CHI_DO') or chay('hoa_hoang_sa_dat.py')
