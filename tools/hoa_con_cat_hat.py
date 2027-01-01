"""Bản đồ Hỏa 14 - Cồn Cát Hát, MAP CÓ QUÁI (ảnh chốt: gen_ai/ban_do/hoa/y_tuong/con_cat_hat_chot.png, bản 1; bản phác duyệt 31/12/2026: gen_ai/ban_do/hoa/con_cat_hat/ban_phac_bo_cuc.png).
   GIU_NEN=1 py -X utf8 tools/chay_dung.py tools/hoa_con_cat_hat.py   ->  canh/hoa/con_cat_hat/   (GIU_NEN=1: khỏi vẽ lại mặt cát)
   Một lòng chảo tròn: trại cướp ở giữa (ba lều vá, bếp lửa, giá đao, cờ đen, kiện hàng cướp được), đá có lỗ gió thổi qua thì hát, cồn cao nhất vùng vây phía bắc. Đường chính xuyên qua trại, mép nam chừa lối lách không có quái.
   Lối nam là đường cụt xuống hốc cát của sâu cát. Tây: Hoàng Sa (cùng cát, cùng cọc vải đỏ, cùng nắng, cùng chiều gió). Đông: Phế Tích Cổ Quốc (chưa có, khóa), nên góc đông bắc đã thấy tháp đổ."""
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
HOA = G + '/gen_ai/ban_do/hoa/'; OUT = G + '/canh/hoa/con_cat_hat/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/hoa/con_cat_hat/'; NL = '\n'
rng = np.random.default_rng(1414); moc_chung.rng = rng; CMAX = 16.
# ======================== bố cục ========================
TAY = [(-92, -6), (-54, -6), (-42, -6.6), (-30, -8), (-18, -8), (-7, -4)]; DONG = [(7, -4), (16, -8), (27, -9), (40, -10.6), (54, -12), (92, -13)]; NAM = [(0, 2), (.6, 13), (-.4, 22), (0, 29)]
LOI = [TAY, DONG, NAM]
LEU_ = dict(to=(-3, -13.4), trai=(-18, -2), phai=(18, -2)); BEP = (0, -2); GIA = (9.8, -13); CO = (4.6, -13.6); KIEN = [(-8.4, 4.4)]
DA_LO = [(-27, -17.6, 'a'), (-21, -17.2, 'b'), (18, 12, 'c')]                                # đá hát, có lỗ
GACH = [(-19, 12.6, 'a', 0), (-15.6, 21.6, 'c', 8), (41.6, -1, 'a', 0), (43.6, 3.6, 'b', 0), (38, 7, 'n', 0), (32.6, 12.4, 'n', 40), (13.4, 12.8, 'n', 0)]; THAP = [(38, -17.4, 'to'), (32, -18, 'nho'), (43, -18.4, 'cut')]
import vung_quai; VUNG, _q, DUONG_AN = vung_quai.MAP['hoa/con_cat_hat/con_cat_hat']; lay_q = lambda k: [(p[0], p[-1]) for p in _q[k]]      # chỗ quái đứng: chỉ khai báo ở tools/vung_quai.py
CUOP, CUNG, TRUM, SAU, CHIM = [lay_q(k) for k in ('cuop', 'cuop_cung', 'dau_linh_cuop', 'sau_cat', 'dai_bang')]
NGHE, LAI = (-43, -11.4), (-46.6, -1.2)                                                     # người chép tiếng cát, lái buôn mất hàng
# sống cồn: [(x, z, cao)] từ bắc xuống nam, sườn dốc luôn nằm bên tây; (bề rộng sườn thoải theo chiều cao, độ dốc sườn khuất)
CON = [([(-47, -66, 10), (-39, -52, 12.4), (-30, -41, 11.6), (-26, -34, 7.6), (-22, -28, 3.6), (-21, -24, 0)], 2.3, .78), ([(-21, -70, 11), (-13, -56, 14), (-5, -45, 13.6), (-9, -37, 9.4), (-4, -30.6, 5), (-2.4, -25.4, 0)], 2.2, .78),
       ([(9, -70, 11), (15, -56, 14.6), (23, -45, 13.4), (17, -36.6, 8.8), (20.6, -30, 4), (19.4, -25.4, 0)], 2.2, .78), ([(36, -70, 11), (42, -57, 13.6), (51, -45, 12.6), (46, -36, 8.4), (50, -29, 4.6), (49, -23.4, 0)], 2.3, .78),
       ([(-80, -60, 9), (-70, -48, 11), (-61, -37, 9.4), (-56, -27, 6), (-58, -18, 1.6)], 2.4, .76), ([(62, -52, 9), (72, -39, 9), (80, -27, 6), (90, -20, 4)], 2.5, .74),
       # nam: hai cồn góc, chừa đường xuống hốc cát ở giữa. Góc đông nam quay sườn khuất vào bãi như ảnh chốt
       ([(-80, 6, 5), (-63, 13, 5.6), (-48, 18.6, 5.4), (-36.6, 23.6, 5), (-29.6, 29.6, 4.6), (-28, 37, 4.2), (-32, 48, 4)], 2.3, .72), ([(78, 5, 5), (62, 13.4, 5.8), (47, 18.8, 5.6), (35.6, 23.4, 5.2), (28.4, 29.4, 4.8), (27, 37, 4.2), (31, 48, 4)], 2.3, .74),
       ([(-22, 45.6, 3), (-8, 44.4, 3.4), (8, 45, 3.4), (24, 46.6, 3)], 2.3, .72), ([(-82, 34, 6), (-62, 40, 6.6), (-44, 50, 6)], 2.4, .72), ([(82, 34, 6), (62, 40, 6.6), (44, 50, 6)], 2.4, .72), ([(-30, 58, 6), (0, 56, 6), (30, 59, 6)], 2.4, .72)]
NGO = len(CON)
VIEN = [(-54, -10.6), (-46, -14.6), (-37, -20), (-27, -22), (-14, -22.6), (0, -23), (14, -22.8), (26, -22.4), (38, -21.8), (46, -20.6), (54, -17.4), (54, -7), (48.6, -4), (48, 6.4), (41, 10.4), (31, 14.4), (22, 20), (19.6, 27), (19.6, 34), (14, 38), (0, 38.8), (-14, 38), (-20, 33.4), (-20.6, 22.6), (-28, 15.4), (-40, 10.6), (-49, 6.4), (-54, -1.4)]
def gan_d(X, Z, ds):
    d = np.full(np.shape(X), 999., np.float32)
    for (a, b), (c_, e) in zip(ds, ds[1:]): vx, vz = c_ - a, e - b; t = np.clip(((X - a) * vx + (Z - b) * vz) / (vx * vx + vz * vz + 1e-9), 0, 1); d = np.minimum(d, np.hypot(X - a - t * vx, Z - b - t * vz))
    return d
gan = lambda x, z, ds: float(gan_d(np.array([float(x)]), np.array([float(z)]), ds)[0])

# ======================== địa hình (0.25 một ô) ========================
BX0, BZ0, BW, BD, BS = -78., -76., 156., 140., .25; W0, D0 = BW, BD; ZC = BZ0 + BD / 2; bh, bw = round(BD / BS), round(BW / BS); by, bx = np.mgrid[0:bh, 0:bw]; bx, bz = ((bx + .5) * BS + BX0).astype(np.float32), ((by + .5) * BS + BZ0).astype(np.float32)
muon('hoa_hoang_sa.py', 'def song_con', 'CAO_, KHUAT')
CAO_, KHUAT, CACH, DOC_S, SO_C = dia_hinh(bx, bz); moc('dia hinh')
_im = Image.new('L', (bw, bh)); ImageDraw.Draw(_im).polygon([((x - BX0) / BS, (z - BZ0) / BS) for x, z in VIEN], fill=1); _t = np.array(_im) > 0; SD = ((nd.distance_transform_edt(_t) - nd.distance_transform_edt(~_t)) * BS).astype(np.float32)      # > 0 trong bãi
dg_ = np.minimum.reduce([gan_d(bx, bz, d) for d in LOI]); HE_ = np.where(SO_C >= NGO, 1, np.clip((1.2 - SD) / 7., 0, 1) ** .85) * np.clip((dg_ - 1.9) / 3., 0, 1) ** .8      # cồn ngoài dâng dần từ mép bãi; đường luôn bằng
for x, z, r in [(*LEU_['to'], 6.4), (*LEU_['trai'], 5.4), (*LEU_['phai'], 5.4), (*BEP, 5)] + [(x, z, 3.4) for x, z, *_ in DA_LO + GACH + THAP]: HE_ = HE_ * np.clip((np.hypot(bx - x, (bz - z) * 1.15) - r * .62) / (r * .5), 0, 1)
CAO_ = CAO_ * HE_
for x, z in SAU: CAO_ = np.maximum(CAO_, .30 * np.exp(-(((bx - x) / 1.2) ** 2 + ((bz - z) / .9) ** 2)))          # ụ cát có sâu nằm dưới
CAO_[CAO_ < .02] = 0; CAO_ = CAO_.astype(np.float32); LOM = np.zeros_like(CAO_)
def tra(A, x, z): u, v = np.clip((np.asarray(z) - BZ0) / BS - .5, 0, bh - 1), np.clip((np.asarray(x) - BX0) / BS - .5, 0, bw - 1); return nd.map_coordinates(A, [np.atleast_1d(u), np.atleast_1d(v)], order=1)
cao_d = lambda x, z: round(float(tra(CAO_, x, z)[0]), 3)
Image.fromarray(np.round(np.clip(CAO_ / CMAX, 0, 1) * 255).astype(np.uint8)).save(OUT + 'cao_thap.png'); moc(f'cao nhat {CAO_.max():.1f}, trong bai {CAO_[SD > 0].max():.1f}')      # canh/mat_cao_anh.gd đọc, he = CMAX

# ======================== mặt cát (cùng cách vẽ với Hoàng Sa cho hai map liền một màu) ========================
H_, W_ = round(D0 / U), round(W0 / U)
def ve_nen():
    yy, xx = np.mgrid[0:H_, 0:W_].astype(np.float32); X, Z = (xx + .5) * U + BX0, (yy + .5) * U + BZ0; r = np.random.default_rng(5); del xx, yy
    def nh(sg, c=4): n = nd.gaussian_filter(r.standard_normal((H_ // c + 1, W_ // c + 1)), sg); return np.kron((n / n.std()).astype(np.float32), np.ones((c, c), np.float32))[:H_, :W_]
    n0, n1, n2, n3 = nh((7, 18)), nh((2.2, 7)), nh((.8, 2.4)), nh((.6, 2.2), 2); hat = np.kron(r.random((H_ // 2 + 1, W_ // 2 + 1)).astype(np.float32), np.ones((2, 2), np.float32))[:H_, :W_]; hat3 = np.kron(r.random((H_ // 2 + 1, W_ // 6 + 1)).astype(np.float32), np.ones((2, 6), np.float32))[:H_, :W_]
    pz = lambda A, o=1: nd.zoom(A.astype(np.float32), (H_ / bh, W_ / bw), order=o)[:H_, :W_]
    Hq, Kq, Dq, Sq, _i = dia_hinh(X[::2, ::2], Z[::2, ::2]); no = lambda A: nd.zoom(A.astype(np.float32), 2, order=1, grid_mode=True, mode='nearest')[:H_, :W_]; h, sd_c, s_c = no(Hq), no(np.where(Kq, Dq, -Dq)), no(Sq); h *= pz(HE_); k_ = sd_c > 0; d_ = np.abs(sd_c); del Hq, Kq, Dq, Sq, sd_c; moc('nen: con')
    TONG = np.array([(222, 166, 98), (233, 179, 108), (243, 191, 118), (249, 201, 130), (253, 214, 148)], np.float32); a = TONG[np.digitize(n0 * .40 + n1 * .30 + n2 * .28 + (hat3 - .5) * .45 + (hat - .5) * .16, (-1.35, -.62, .42, 1.2))]
    g = np.sin(Z * 4.1 + n0 * 1.5 + np.sin(X * .42) * 1.1 + n2 * .3); v = (g > .90) & (n1 > -.35); a[v] *= .955; v = (g < -.94) & (n1 > .1); a[v] *= 1.03
    tho = ~k_ & (h > .10); kh = k_ & (h > .06); p1 = np.sin(s_c * 3.3 + d_ * 1.15 + n1 * .5 + .9 * np.sin(d_ * .7 + s_c * .2)); a1 = a * (1 + .055 * np.clip(h / .35, 0, 1)[..., None] * np.clip(1 - d_ / 7, .25, 1)[..., None]); v = p1 > .62; a1[v] *= np.array((.945, .925, .89), np.float32); v = p1 < -.80; a1[v] = a1[v] * .6 + np.array((255, 228, 170), np.float32) * .4; a[tho] = a1[tho]; del a1
    TOI_C = np.array([(156, 110, 90), (171, 124, 99), (185, 137, 106)], np.float32); a2 = TOI_C[np.digitize(n1 * .45 + n2 * .35 + (hat3 - .5) * .5 + d_ * .10 - .3, (-.55, .55))]; p2 = np.sin(s_c * 2.5 - d_ * 1.0 + n1 * .5); v = p2 > .72; a2[v] = a2[v] * .72 + np.array((214, 154, 112), np.float32) * .28
    t = np.clip((h + .10 * n2 - .10) / .55, 0, 1); t = np.round(t * 4) / 4; a[kh] = (a * (1 - t[..., None]) + a2 * t[..., None])[kh]; del a2
    v = (d_ < .13) & (h > .5); a[v] = (255, 236, 186); v = (d_ >= .13) & (d_ < .30) & (h > .5) & ~k_; a[v] = a[v] * .5 + np.array((255, 226, 168), np.float32) * .5
    # sân trại: cát bị giẫm nén, lối đi, vệt bánh xe
    q = np.hypot((X - 0) / 24, (Z + 3.4) / 12.6) + .05 * n1 + .03 * n2; t = np.round(np.clip((1.04 - q) / .16, 0, 1) * 3) / 3 * .5; a = a * (1 - t[..., None]) + np.array((226, 168, 106), np.float32) * (1 + .025 * n2)[..., None] * t[..., None]
    D3 = [pz(np.minimum(gan_d(bx, bz, p), 30)) for p in LOI]; dl = np.minimum.reduce(D3); lm = np.clip((2.3 - dl + .30 * n1 + .16 * n2) / .9, 0, 1); q_ = np.round(lm * 3) / 3 * .52; a = a * (1 - q_[..., None]) + np.array((224, 168, 106), np.float32) * q_[..., None]
    giua = (np.hypot(X / 11, (Z + 2) / 8) > 1 + .1 * n1) & (Z < 24 + n1)                                # vệt xe tan vào sân trại, vào hốc cát
    for i, dd in enumerate(D3):
        for o in ((.42, 1.02, 1.62) if i < 2 else (.55, 1.25)): v = (np.abs(dd + .06 * n2 - o) < .10) & giua & (lm > .4) & (n3 > (-.75 if i < 2 else -.1)); a[v] *= np.array((.88, .855, .83), np.float32); v = (np.abs(dd + .06 * n2 - o - .16) < .05) & giua & (lm > .4) & (i < 2); a[v] *= 1.05
    # đá lát cũ của đường cổ, còn lộ từng mảng ở lối đông, lối nam
    LA = np.asarray(lat_vuong(X, Z, (218., 178, 134), 1.05, 6, .07, .78), np.float32); q = np.where(X > 12, np.clip((X - 16) / 26, 0, .9), 0) * (D3[1] < 1.9) + np.where((Z > 7) & (Z < 25), .74, 0) * (D3[2] < 1.7); v = (q > 0) & (q + .34 * n1 + .22 * n2 > 1.02); a[v] = a[v] * .25 + LA[v] * .75; del LA, D3
    for x, z in SAU: q = np.hypot((X - x) / 1.2, (Z - z) / .9); t = np.clip((x + .25 - X) / 1.1, -1, 1) * np.exp(-(q / 1.05) ** 4) + .10 * n2 * (q < 1.5); t = np.round(t * 5) / 5; a *= (1 - np.clip(t, 0, 1)[..., None] * np.array((.24, .29, .30), np.float32)) * (1 + .07 * np.clip(-t, 0, 1))[..., None]; v = ((np.abs(q + .08 * n1 - 1.6) < .06) | (np.abs(q + .08 * n1 - 2.1) < .05)) & (n3 > .1); a[v] *= .90      # ụ cát sâu nằm: vòng gợn quanh
    # chân lều, đá, tháp: cát bẩn, bóng
    for x, z, p, s in [(*LEU_['to'], 4.8, 3.6), (*LEU_['trai'], 3.6, 2.8), (*LEU_['phai'], 3.6, 2.8)] + [(x, z, 2.6, 1.5) for x, z, *_ in DA_LO + GACH + THAP]: q = np.hypot((X - x) / p, (Z - z) / s) + .06 * n1; t = np.round(np.clip((1.12 - q) / .34, 0, 1) * 4) / 4 * .26; a = a * (1 - t[..., None]) + np.array((150, 92, 66), np.float32) * t[..., None]
    q = np.hypot(X - BEP[0], (Z - BEP[1]) * 1.1) + .10 * n1 + .1 * n2; t = np.round(np.clip((1.9 - q) / .9, 0, 1) * 4) / 4 * .62; a = a * (1 - t[..., None]) + np.array((92, 62, 56), np.float32) * t[..., None]
    v = hat > .994; a[v] *= .84; v = hat < .006; a[v] = a[v] * .7 + 255 * .3
    a *= np.array((1.0, .950, .955), np.float32); im = Image.fromarray(a.clip(0, 255).astype(np.uint8)); D = ImageDraw.Draw(im); px = lambda x, z: ((x - BX0) / U, (z - BZ0) / U); gg = np.random.default_rng(8); moc('nen: mau'); dem = 0
    while dem < 1500:                                                                         # sỏi đỏ, vụn cỏ khô
        x, z = gg.uniform(-60, 60), gg.uniform(-26, 42); xa = min(gan(x, z, p) for p in LOI)
        if cao_d(x, z) > .5 or xa < 1.8 and gg.random() < .8: continue
        dem += 1; X_, Y_ = px(x, z); t = gg.random()
        if t < .72: w = int(gg.integers(3, 8)); D.ellipse([X_ - 1, Y_ + 1, X_ + w - 1, Y_ + w * .7 + 1], fill=(192, 136, 86)); c_ = ((172, 96, 68), (196, 118, 82), (150, 118, 100), (120, 74, 60))[int(gg.integers(4))]; D.ellipse([X_, Y_, X_ + w - 1, Y_ + w * .6], fill=c_); D.line([X_ + w * .4, Y_, X_ + w - 2, Y_], fill=tuple(min(255, v + 44) for v in c_))
        else: q = ((166, 148, 62), (206, 172, 84), (132, 98, 66))[int(gg.integers(3))]; [D.line([X_ + i * 2, Y_, X_ + i * 2 + int(gg.integers(-2, 3)), Y_ - int(gg.integers(3, 7))], fill=q) for i in range(3)]
    im.save(OUT + 'nen_cat.png'); moc('nen')
Image.new('RGBA', (8, 8), (0, 0, 0, 0)).save(OUT + 'nen.png')
if not (os.environ.get('GIU_NEN') and os.path.exists(OUT + 'nen_cat.png')): ve_nen()
if not os.environ.get('CHI_NEN'): chay('hoa_con_cat_hat_do.py'); chay('hoa_con_cat_hat_dat.py')
