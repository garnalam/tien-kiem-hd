"""Bản đồ Hỏa 15 - Phế Tích Cổ Quốc, MAP CÓ QUÁI (ảnh chốt: gen_ai/ban_do/hoa/y_tuong/phe_tich_co_quoc_chot.png, bản 2; bản phác duyệt 31/12/2026: gen_ai/ban_do/hoa/phe_tich_co_quoc/ban_phac_bo_cuc.png).
   GIU_NEN=1 py -X utf8 tools/chay_dung.py tools/hoa_phe_tich_co_quoc.py   ->  canh/hoa/phe_tich_co_quoc/   (GIU_NEN=1: khỏi vẽ lại mặt đất)
   Thành cổ bị cát nuốt: đại lộ đá chạy từ cổng vòm phía tây qua hai hàng cột tới sân tròn có đài nước cạn, rồi tới hầm mộ bốn chậu lửa. Bắc: tường đổ, hai tháp nghiêng, cổng ngói đỏ, bích họa mặt trời. Nam: nhà đổ, giàn nho khô.
   Tây: Cồn Cát Hát (cùng cát, cùng cọc vải đỏ, cùng gió). Hầm mộ xuống Lăng Mộ Sa Vương (chưa có, khóa). Bắc, nam: cát và tường đổ bịt kín."""
from hoa_dien import *
from ban_do import _qa, _quad_dinh, Atlas
from scipy.spatial import cKDTree
from PIL import ImageDraw
import time
T0 = time.time(); moc = lambda t: print(f'{time.time() - T0:5.1f}s', t, flush=True)
here = os.path.dirname(os.path.abspath(__file__)); chay = lambda t: exec(compile(open(os.path.join(here, t), encoding='utf8').read(), t, 'exec'), globals())
def muon(t, a, b, doi=()):                                                                  # mượn nguyên một đoạn của map khác
    s = open(os.path.join(here, t), encoding='utf8').read(); i = s.index(a); s = s[i:s.index(b, i)]
    for x, y in doi: assert x in s, x; s = s.replace(x, y)
    exec(s, globals())
HOA = G + '/gen_ai/ban_do/hoa/'; OUT = G + '/canh/hoa/phe_tich_co_quoc/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/hoa/phe_tich_co_quoc/'; NL = '\n'
rng = np.random.default_rng(1515); moc_chung.rng = rng; CMAX = 16.
# ======================== bố cục (đo từ bản phác đã duyệt) ========================
CHINH = [(-57, 0), (-36, 0), (5, 0), (9, 4.2), (16, 4.2), (20, 0), (37, 0), (39, 7), (46, 7), (46, 1)]; LACH = [(16, 5), (20, 6.9), (38, 6.9)]; LOI = [[(-96, 0), (-57, 0), (-36, 0), (5, 0)], CHINH, LACH]
LAT = [(-47.6, -2.6), (-41, -3.6), (-36, -9), (-30, -18), (-20, -21.4), (56.6, -21.4), (56.6, 21), (10, 21), (-12, 22), (-24, 20), (-32.6, 17.4), (-36, 9), (-43, 4.0), (-48.6, 3.0)]                                      # phần nền lát đá
DL = [(-50, -4), (-36, -6.4), (42, -6.4), (42, 6.4), (-36, 6.4), (-50, 4)]; SAN = (12, 0, 11.5, 9.6); HAM = (41, 51, -6, 2.4)
PHU = [(-28, -8.6, 7, 2.6, .7), (-31, 8.4, 6, 2.6, .6), (-14, 14, 5, 1.8, .55), (-12, -17.6, 6, 1.8, 1.1), (17, 20, 8, 2.2, .8), (39, -17.6, 8, 2.4, 1.1), (28, 8.4, 4.4, 1.4, .0), (-1, -11.4, 3.2, 1.1, .0), (6, 10.8, 3.4, 1.1, .0), (10, -20.6, 4, 1.8, .7), (50, -17, 5, 2.4, .9), (50, 14, 6, 2.2, .4), (-24, -18.6, 6, 2.2, 1.0), (-47.4, 5.2, 3.8, 3.2, 1.2), (-40.2, -5.2, 4.2, 3.2, 1.35), (-36.6, -10.4, 3.8, 3.2, 1.1), (-46.6, 11.0, 2.6, 2.8, .8)]      # cát tràn lên đá: x, z, rộng, sâu, cao
import vung_quai; VUNG, _q, DUONG_AN = vung_quai.MAP['hoa/phe_tich_co_quoc/phe_tich_co_quoc']; lay_q = lambda k: [(p[0], p[-1]) for p in _q[k]]      # chỗ quái đứng: chỉ khai báo ở tools/vung_quai.py
RAP, DO_GIENG = (-51.6, -8.0), (-51.6, 8.0)                                                 # người rập hoa văn, thợ dò giếng cạn
# sống cồn: [(x, z, cao)], như Cồn Cát Hát; sườn dốc bên trái chiều đi
CON = [([(-97, -30, 8), (-78, -34, 9), (-58, -33, 9.4), (-46, -38, 10.6), (-36, -47, 10)], 2.3, .74),
       ([(-34, -66, 10), (-26, -52, 11.6), (-17, -42, 9.4), (-15, -35, 5.6), (-10, -29.6, 2.0)], 2.2, .76), ([(2, -66, 10), (8, -52, 11.4), (15, -42, 8.6), (12.4, -34, 4.4), (11, -26.6, 1.9)], 2.2, .76), ([(34, -64, 10), (42, -51, 11.6), (48, -41, 9), (44, -34, 5.6), (46, -28.6, 2.6)], 2.2, .76), ([(66, -56, 9), (75, -42, 9.4), (71, -30, 7), (73, -16, 4)], 2.3, .74),
       ([(-60, -19, 4.6), (-51, -17.6, 6.2), (-44, -17.8, 6.6), (-38.4, -20.4, 5.2), (-34.4, -23, 2.4)], 2.0, .70),                                   # cồn lớn tây bắc đổ vào trong thành
       ([(-98, 22, 5), (-74, 20, 5.4), (-58, 22.6, 4.4), (-46, 26.6, 4.4), (-34, 30.4, 4.6), (-18, 33.4, 4.4)], 2.2, .72), ([(-14, 33.6, 4), (4, 31.6, 4), (22, 33, 4.4), (40, 32, 4.6), (58, 31, 5), (80, 26, 5)], 2.2, .72), ([(-70, 42, 6), (-34, 45, 6), (6, 43, 6), (46, 44, 6), (84, 40, 6)], 2.4, .72),
       ([(82, 22, 5), (74, 8, 4.6), (71, -4, 4.4), (74, -18, 4)], 2.2, .72), ([(-104, -12, 4), (-86, -14.6, 4.4), (-68, -13.8, 3.6), (-59, -15.6, 2.6)], 2.2, .72), ([(-104, 13, 3.4), (-84, 13.6, 3.6), (-66, 13.4, 2.8), (-58, 15.6, 2.0)], 2.2, .72)]
NGO = len(CON)
VIEN = [(-57, -9.4), (-51, -10.8), (-43, -11.6), (-37.4, -14.2), (-34.4, -20.2), (-20, -21.8), (-13, -20.6), (3, -21.4), (16.6, -21.4), (41, -21.4), (48, -20.6), (55.4, -20.2), (55.4, 22.0), (40, 22.8), (31, 23.4), (12, 23.6), (-5.4, 23), (-12, 21.9), (-18, 21.2), (-24, 20.6), (-34.4, 20), (-35.6, 13), (-47.4, 12.6), (-50, 10.2), (-57, 9.4)]
def gan_d(X, Z, ds):
    d = np.full(np.shape(X), 999., np.float32)
    for (a, b), (c_, e) in zip(ds, ds[1:]): vx, vz = c_ - a, e - b; t = np.clip(((X - a) * vx + (Z - b) * vz) / (vx * vx + vz * vz + 1e-9), 0, 1); d = np.minimum(d, np.hypot(X - a - t * vx, Z - b - t * vz))
    return d
gan = lambda x, z, ds: float(gan_d(np.array([float(x)]), np.array([float(z)]), ds)[0])

# ======================== khe nứt quỷ nhỏ chui lên: cách làm của Đồng Tuyết Trắng (lỗ thật, vách tối dần, đáy sáng tím) ========================
muon('kim_dong_tuyet.py', 'def _gay(', 'KHE = ['); KHE = [_khe((-24.2, -13.6), (-4.8, -1.5), (4.9, 1.1), 2.1, 5, 5), _khe((-23.8, 14.6), (-4.7, 1.3), (4.4, -1.3), 2.0, 8, 5)]
for k in KHE: k['nhanh'] = [k['nhanh'][0]] + [(w * (1.25 if w > .2 else .8), p[:6] if w > .2 else p) for w, p in k['nhanh'][1:]]      # nhánh ngắn, toạc rộng ở gốc cho ra vết nứt chứ không ra cành cây
muon('kim_dong_tuyet.py', 'def khe_f(', '# ======================== mặt đất')
def giua_khe(k_, u): ps = np.array(k_['nhanh'][0][1]); p = ps[int(round(u * (len(ps) - 1)))]; return round(float(k_['c'][0] + p[0]), 2), round(float(k_['c'][1] + p[1]), 2)

# ======================== địa hình (0.25 một ô) ========================
BX0, BZ0, BW, BD, BS = -81., -72., 162., 126., .25; W0, D0 = BW, BD; ZC = BZ0 + BD / 2; bh, bw = round(BD / BS), round(BW / BS); by, bx = np.mgrid[0:bh, 0:bw]; bx, bz = ((bx + .5) * BS + BX0).astype(np.float32), ((by + .5) * BS + BZ0).astype(np.float32)
muon('hoa_hoang_sa.py', 'def song_con', 'CAO_, KHUAT')
CAO_, KHUAT, CACH, DOC_S, SO_C = dia_hinh(bx, bz); moc('dia hinh')
def trong(ps): im = Image.new('L', (bw, bh)); ImageDraw.Draw(im).polygon([((x - BX0) / BS, (z - BZ0) / BS) for x, z in ps], fill=1); t = np.array(im) > 0; return ((nd.distance_transform_edt(t) - nd.distance_transform_edt(~t)) * BS).astype(np.float32)
SD = trong(VIEN); dg_ = np.minimum.reduce([gan_d(bx, bz, d) for d in LOI]); HE_ = np.clip((1.0 - SD) / 6., 0, 1) ** .85 * np.clip((dg_ - 3.4) / 5., 0, 1) ** .8      # cồn ngoài dâng dần từ chân tường; đường luôn bằng
HE_ *= np.clip((np.abs(bz + 3.0) - 0) / 1, 1, 1); CAO_ = CAO_ * HE_
for x, z, a, b, h in PHU:                                                                    # gò cát phủ lên đá: sườn dốc bên tây như các cồn
    if h: u, v = (bx - x) / a, (bz - z) / b; t_ = np.arctan2(v, u); q = (u ** 2 + v ** 2) * (1 + .16 * np.sin(3 * t_ + x) + .10 * np.sin(5 * t_ + z) + .06 * np.sin(11 * t_ + x * 2)) ** 2; CAO_ = np.maximum(CAO_, h * np.clip(1 - q, 0, 1) ** 1.4 * (1 - .35 * np.tanh(-(u + .15) * 4) * (u < -.1)) * (np.clip((np.abs(bz) - 1.3) / 1.3, 0, 1) if -49 < x < -36 else np.clip((dg_ - 2.2) / 1.6, 0, 1)))      # hai gò vùi chân vòm lớn thì được lấn sát đường
CAO_[(bx > HAM[0] - 1.4) & (bx < HAM[1] + 1.4) & (bz > HAM[2] - 1.2) & (bz < HAM[3] + .8)] = 0
CAO_[CAO_ < .02] = 0; CAO_ = CAO_.astype(np.float32); LOM = np.zeros_like(CAO_)
def tra(A, x, z): u, v = np.clip((np.asarray(z) - BZ0) / BS - .5, 0, bh - 1), np.clip((np.asarray(x) - BX0) / BS - .5, 0, bw - 1); return nd.map_coordinates(A, [np.atleast_1d(u), np.atleast_1d(v)], order=1)
cao_d = lambda x, z: round(float(tra(CAO_, x, z)[0]), 3)
Image.fromarray(np.round(np.clip(CAO_ / CMAX, 0, 1) * 255).astype(np.uint8)).save(OUT + 'cao_thap.png'); moc(f'cao nhat {CAO_.max():.1f}, trong bai {CAO_[SD > 0].max():.1f}')
SD_LAT = trong(LAT); SD_DL = trong(DL)

# ======================== mặt đất: cát như Cồn Cát Hát, thêm nền thành lát đá ========================
H_, W_ = round(D0 / U), round(W0 / U)
def ve_nen():
    yy, xx = np.mgrid[0:H_, 0:W_].astype(np.float32); X, Z = (xx + .5) * U + BX0, (yy + .5) * U + BZ0; r = np.random.default_rng(5); del xx, yy
    def nh(sg, c=4): n = nd.gaussian_filter(r.standard_normal((H_ // c + 1, W_ // c + 1)), sg); return np.kron((n / n.std()).astype(np.float32), np.ones((c, c), np.float32))[:H_, :W_]
    n0, n1, n2, n3 = nh((7, 18)), nh((2.2, 7)), nh((.8, 2.4)), nh((.6, 2.2), 2); hat = np.kron(r.random((H_ // 2 + 1, W_ // 2 + 1)).astype(np.float32), np.ones((2, 2), np.float32))[:H_, :W_]; hat3 = np.kron(r.random((H_ // 2 + 1, W_ // 6 + 1)).astype(np.float32), np.ones((2, 6), np.float32))[:H_, :W_]
    pz = lambda A, o=1: nd.zoom(A.astype(np.float32), (H_ / bh, W_ / bw), order=o)[:H_, :W_]
    Hq, Kq, Dq, Sq, _i = dia_hinh(X[::2, ::2], Z[::2, ::2]); no = lambda A: nd.zoom(A.astype(np.float32), 2, order=1, grid_mode=True, mode='nearest')[:H_, :W_]; h, sd_c, s_c = no(Hq), no(np.where(Kq, Dq, -Dq)), no(Sq); h *= pz(HE_); k_ = sd_c > 0; d_ = np.abs(sd_c); del Hq, Kq, Dq, Sq, sd_c; moc('nen: con')
    TONG = np.array([(222, 166, 98), (233, 179, 108), (243, 191, 118), (249, 201, 130), (253, 214, 148)], np.float32); a = TONG[np.digitize(n0 * .40 + n1 * .30 + n2 * .28 + (hat3 - .5) * .45 + (hat - .5) * .16, (-1.35, -.62, .42, 1.2))]
    g = np.sin(Z * 4.1 + n0 * 1.5 + np.sin(X * .42) * 1.1 + n2 * .3); v = (g > .84) & (n1 > -.7); a[v] *= .945; v = (g < -.92) & (n1 > -.2); a[v] *= 1.03
    tho = ~k_ & (h > .10); kh = k_ & (h > .06); p1 = np.sin(s_c * 3.3 + d_ * 1.15 + n1 * .5 + .9 * np.sin(d_ * .7 + s_c * .2)); a1 = a * (1 + .055 * np.clip(h / .35, 0, 1)[..., None] * np.clip(1 - d_ / 7, .25, 1)[..., None]); v = p1 > .62; a1[v] *= np.array((.945, .925, .89), np.float32); v = p1 < -.80; a1[v] = a1[v] * .6 + np.array((255, 228, 170), np.float32) * .4; a[tho] = a1[tho]; del a1
    TOI_C = np.array([(156, 110, 90), (171, 124, 99), (185, 137, 106)], np.float32); a2 = TOI_C[np.digitize(n1 * .45 + n2 * .35 + (hat3 - .5) * .5 + d_ * .10 - .3, (-.55, .55))]; p2 = np.sin(s_c * 2.5 - d_ * 1.0 + n1 * .5); v = p2 > .72; a2[v] = a2[v] * .72 + np.array((214, 154, 112), np.float32) * .28
    t = np.clip((h + .10 * n2 - .10) / .55, 0, 1); t = np.round(t * 4) / 4; a[kh] = (a * (1 - t[..., None]) + a2 * t[..., None])[kh]; del a2
    v = (d_ < .13) & (h > .5); a[v] = (255, 236, 186); v = (d_ >= .13) & (d_ < .30) & (h > .5) & ~k_; a[v] = a[v] * .5 + np.array((255, 226, 168), np.float32) * .5
    # lối tây: cát nén, vệt bánh xe nối từ Cồn Cát Hát sang, tan dần dưới cổng vòm
    dl = pz(np.minimum(gan_d(bx, bz, LOI[0]), 30)); lm = np.clip((2.3 - dl + .30 * n1 + .16 * n2) / .9, 0, 1) * np.clip((-30 - X + 3 * n1) / 14, 0, 1); q_ = np.round(lm * 3) / 3 * .52; a = a * (1 - q_[..., None]) + np.array((224, 168, 106), np.float32) * q_[..., None]
    for o in (.42, 1.02, 1.62): v = (np.abs(dl + .06 * n2 - o) < .10) & (lm > .4) & (n3 > -.75); a[v] *= np.array((.88, .855, .83), np.float32); v = (np.abs(dl + .06 * n2 - o - .16) < .05) & (lm > .4); a[v] *= 1.05
    cat = a.copy(); moc('nen: cat')
    # ---- đá lát: viên to nhỏ so le như ảnh chốt, đại lộ viên lớn sáng hơn, sân tròn lát vòng ----
    def lat(o, tile, mau, seed, lech=.05):                                                  # hàng ngang đều, mạch đứng so le, viên dài ngắn khác nhau
        g = np.random.default_rng(seed); i = np.floor(Z / o).astype(int); off = g.uniform(0, 1, 400)[i % 400]; tl = g.uniform(.86, 1.2, 400)[i % 400] * tile; u = X / tl + off * 7; j = np.floor(u).astype(int); fz, fx = Z / o - i, u - j; e = .058
        k = 1 + g.uniform(-lech, lech, (223, 211))[i % 223, j % 211]; s = np.array(mau, np.float32)[g.integers(0, len(mau), (223, 211))[i % 223, j % 211]] * k[..., None].astype(np.float32); m = (fx * tl < e + .012 * n3) | (fz * o < e + .012 * n3); s2 = ~m & ((fx * tl < e * 2) | (fz * o < e * 2)); to_ = ~m & ((1 - fx) * tl < e) | ~m & ((1 - fz) * o < e); s[s2] *= 1.055; s[to_] *= .93; s[m] = s[m] * .62 + np.array((92, 60, 58), np.float32) * .12
        s *= (1 + .020 * np.round(n2) + .022 * (hat - .5))[..., None]; mat_ = g.random((223, 211))[i % 223, j % 211]; return s, mat_, m
    NEN_D = [(196, 164, 146), (202, 170, 150), (190, 158, 143), (206, 174, 152)]; DLO = [(212, 182, 160), (218, 188, 164), (208, 177, 157)]
    s1, m1, _ = lat(1.30, 1.7, NEN_D, 21); s2, m2, _ = lat(1.60, 2.05, DLO, 22, .035); sd = pz(SD_LAT); sdl = pz(SD_DL); da = np.where((sdl > 0)[..., None], s2, s1); mv = np.where(sdl > 0, m2, m1); del s1, s2
    v = (np.abs(sdl) < .26); da[v] = np.array((178, 144, 128), np.float32) * (1 + .03 * n2[v])[..., None]; v = (sdl > .20) & (sdl < .28) | (sdl < -.20) & (sdl > -.28); da[v] = (120, 86, 80)      # viền đại lộ
    # sân tròn: ba vòng đá quanh đài nước
    cx, cz, ra, rb = SAN; R = np.hypot((X - cx) / ra, (Z - cz) / rb) * ra; G_ = np.arctan2((Z - cz) / rb, (X - cx) / ra) / (2 * math.pi) % 1; vg = np.floor(R / 1.44).astype(int); sl = np.array([6, 12, 20, 28, 34, 42, 50, 58, 66])[np.clip(vg, 0, 8)]; oo = G_ * sl + .5 * (vg % 2); o_ = np.floor(oo).astype(int); gg = np.random.default_rng(31)
    v = R < ra; tr = np.array(DLO, np.float32)[(o_ * 7 + vg * 3) % 3] * (1 + gg.uniform(-.05, .05, (10, 80))[np.clip(vg, 0, 9), o_ % 80] + .020 * np.round(n2) + .02 * (hat - .5))[..., None]; m = ((R % 1.44) < .058) | (np.abs((oo % 1) - .5) > .5 - .032 / np.maximum(.4, 2 * math.pi * R / sl)); tr[m] = tr[m] * .60 + np.array((92, 60, 58), np.float32) * .12; vv = v & (R > ra - .34); tr[vv] *= .86; vv = v & (R > ra - .40) & (R < ra - .34); tr[vv] *= .7; da[v] = tr[v]
    v = (R > ra * .60) & (R < ra * .64); vv = v & (((G_ * 48).astype(int) % 2) == 0); da[vv] = da[vv] * .55 + np.array((176, 92, 66), np.float32) * .45                                 # vòng hoa văn đỏ phai
    # nứt, vỡ, viên mất để lộ cát
    P = np.random.default_rng(9).uniform((-38, -22), (57, 23), (90, 2)); 
    for i, (px_, pz_) in enumerate(P):
        gi = np.random.default_rng(100 + i); x, z = px_, pz_; th = gi.uniform(0, 6.28)
        for _ in range(int(gi.integers(14, 34))):
            c0, r0 = int((x - BX0) / U), int((z - BZ0) / U)
            if 2 < c0 < W_ - 4 and 2 < r0 < H_ - 4: da[r0:r0 + 2, c0:c0 + 2] *= .66; da[r0 + 2, c0:c0 + 2] *= 1.06
            th += gi.normal(0, .5); x += math.cos(th) * .09; z += math.sin(th) * .075
    ph = np.zeros_like(X) - 9
    for x, z, p, s, _ in PHU: t_ = np.arctan2((Z - z) / s, (X - x) / p); ph = np.maximum(ph, 1.10 - np.sqrt(((X - x) / p) ** 2 + ((Z - z) / s) ** 2) * (1 + .16 * np.sin(3 * t_ + x) + .10 * np.sin(5 * t_ + z) + .06 * np.sin(11 * t_ + x * 2)))
    gon = np.sin(X * 1.5 + Z * 5.2 + n0 * 1.2 + np.sin(X * .7) * 1.2); v = (ph > .10) & (gon > .62) & (n1 > -1.1); cat[v] *= np.array((.925, .895, .85), np.float32); v = (ph > .10) & (gon < -.86); cat[v] = cat[v] * .7 + np.array((255, 226, 168), np.float32) * .3
    bien = np.clip(sd / 3.2, -1, 1.6) + .30 * n1 + .15 * n2 - np.clip(ph * 4.6, -.1, 3.2); bien = np.where(pz(CAO_) + .05 * n1 + .05 * n2 > .20, -2, bien); bien = np.where((sdl > .3) & (X > -30), bien + .5, bien); bien += (.22 * (mv - .5))      # > 0: đá lộ ra
    v = bien > .10; a[v] = da[v]; lop = np.clip((.55 - bien) / .5, 0, 1) * v; lop = np.round(lop * 4) / 4 * .66; a = a * (1 - lop[..., None]) + cat * lop[..., None]; vv = (bien > .02) & (bien < .10); a[vv] = cat[vv] * .84      # mép cát mỏng dần, có bóng
    v2 = v & (mv > .972) & (sdl < 0); a[v2] = cat[v2] * .92; bui_ = v & (n1 + .6 * n2 > 1.35); a[bui_] = a[bui_] * .62 + cat[bui_] * .38
    # nắng chiều: đá phía xa ngả hồng; bóng chân tường bắc
    t = np.clip((Z + 21.6) / 3.0, 0, 1); a *= (1 - .20 * (1 - np.round(t * 4) / 4) * (sd > 0))[..., None]
    t = (np.hypot((X - SAN[0]) / 4.5, Z / 3.6) < 1.08 + .05 * n1) & (R < ra); a[t] *= .93
    v = hat > .994; a[v] *= .84; v = hat < .006; a[v] = a[v] * .7 + 255 * .3
    a *= np.array((1.0, .950, .955), np.float32); im = Image.fromarray(a.clip(0, 255).astype(np.uint8)); D = ImageDraw.Draw(im); px = lambda x, z: ((x - BX0) / U, (z - BZ0) / U); gg = np.random.default_rng(8); moc('nen: da'); dem = 0
    while dem < 1700:                                                                        # đá vụn, vụn ngói, cọng cỏ khô
        x, z = gg.uniform(-60, 58), gg.uniform(-24, 30); xa = min(gan(x, z, p) for p in LOI)
        if cao_d(x, z) > .5 or xa < 2.2 and gg.random() < .82: continue
        dem += 1; X_, Y_ = px(x, z); t = gg.random()
        if t < .78: w = int(gg.integers(3, 9)); D.ellipse([X_ - 1, Y_ + 1, X_ + w - 1, Y_ + w * .7 + 1], fill=(150, 108, 92)); c_ = ((186, 142, 116), (212, 176, 144), (166, 116, 92), (160, 72, 54))[int(gg.integers(4))]; D.ellipse([X_, Y_, X_ + w - 1, Y_ + w * .6], fill=c_); D.line([X_ + w * .4, Y_, X_ + w - 2, Y_], fill=tuple(min(255, v + 36) for v in c_))
        else: q = ((166, 148, 62), (206, 172, 84), (132, 98, 66))[int(gg.integers(3))]; [D.line([X_ + i * 2, Y_, X_ + i * 2 + int(gg.integers(-2, 3)), Y_ - int(gg.integers(3, 7))], fill=q) for i in range(3)]
    a = np.array(im).astype(np.float32); al = np.full(a.shape[:2], 255, np.uint8)               # khe nứt xé qua nền đá: miệng vỡ, quầng tím quanh khe
    for i, k in enumerate(KHE):
        cx, cz = k['c']; m_ = np.s_[round((cz - BZ0 - 5.2) / U):round((cz - BZ0 + 5.2) / U), round((cx - BX0 - 7) / U):round((cx - BX0 + 7) / U)]; f = khe_f(X[m_], Z[m_], i); fl = khe_f(X[m_], Z[m_], i, 1); b = a[m_]
        t = np.round(np.clip((fl + 1.1) / 1.6, 0, 1) * 7) / 7 * (f < 0); b *= 1 - t[..., None] * np.array((.20, .27, .12), np.float32)
        s = (f > -.10) & (f <= 0) & (np.roll(f, -3, 0) < f); b[s] = b[s] * .45 + np.array((255, 226, 196), np.float32) * .55; s = (f > -.09) & (f <= 0) & (np.roll(f, -3, 0) >= f); b[s] *= .60; a[m_] = b; al[m_] = np.where(f > 0, 0, 255)      # mép nam hứng nắng, mép bắc tối
    Image.fromarray(np.dstack([a.clip(0, 255).astype(np.uint8), al])).save(OUT + 'nen_cat.png'); moc('nen')
Image.new('RGBA', (8, 8), (0, 0, 0, 0)).save(OUT + 'nen.png')
if not (os.environ.get('GIU_NEN') and os.path.exists(OUT + 'nen_cat.png')): ve_nen()
if not os.environ.get('CHI_NEN'): chay('hoa_phe_tich_co_quoc_do.py'); chay('hoa_phe_tich_co_quoc_dat.py')
