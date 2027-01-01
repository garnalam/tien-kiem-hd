"""Bản đồ Hỏa 10 - Hẻm Xích Nham: Biển Lửa, MAP CÓ QUÁI (ảnh gốc gen_ai/ban_do/hoa/bien_lua/anh_goc.png, user chọn Bản 3;
   bố cục duyệt 29/12/2026: gen_ai/ban_do/hoa/bien_lua/ban_phac_bo_cuc.png, số đo lấy từ ve_ban_phac.py, chỗ quái từ cho_quai.json).
   GIU_NEN=1 py -X utf8 tools/chay_dung.py tools/hoa_bien_lua.py   ->  canh/hoa/bien_lua/   (GIU_NEN=1: khỏi vẽ lại mặt đất)
   Ba tầng thấp dần từ tây sang đông: 2,4 (chỗ nghỉ) / 1,2 / 0; khe lửa sâu chạy bắc nam, ba chỗ qua khe. Lửa là khí cháy từ lòng đất, không phải dung nham.
   Hình quái, lửa: tools/quai_bien_lua.py. Lửa thở: canh/lua_tho.gd."""
from hoa_dien import *
from ban_do import _qa, _quad_dinh, Atlas
from scipy.spatial import cKDTree
import moc_mai, moc_chung, json, time
T0 = time.time(); moc = lambda t: print(f'{time.time() - T0:5.1f}s', t, flush=True)
AIB = G + '/gen_ai/ban_do/hoa/bien_lua/'; AIP = G + '/gen_ai/ban_do/hoa/phuong_hoang_son/ai/'; ap = lambda k: Image.open(AIP + k + '.png').convert('RGBA')
OUT = G + '/canh/hoa/bien_lua/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/hoa/bien_lua/'
rng = np.random.default_rng(1010); moc_chung.rng = rng
W0, D0 = 132., 116.; YC_, YG_, YT_ = 2.4, 1.2, 0.; YMIEU, YKHE = .9, -4.4                    # ba tầng, thềm miếu, đáy khe
here = os.path.dirname(os.path.abspath(__file__)); chay = lambda t: exec(open(os.path.join(here, t), encoding='utf8').read(), globals())
def muon(t, a, b): s = open(os.path.join(here, t), encoding='utf8').read(); i = s.index(a); exec(s[i:s.index(b, i)], globals())      # mượn nguyên một đoạn của map khác
muon('hoa_phuong_hoang_son.py', 'SAN, THEM_, KEM_', 'H_, W_ = round'); muon('hoa_phuong_hoang_son.py', 'def tron_', 'lt = np.zeros')
# ======================== bố cục (chép nguyên từ bản phác) ========================
def muot(ps, n=2):
    for _ in range(n): ps = [q for a, b in zip(ps, ps[1:] + ps[:1]) for q in ((a[0] * .75 + b[0] * .25, a[1] * .75 + b[1] * .25), (a[0] * .25 + b[0] * .75, a[1] * .25 + b[1] * .75))]
    return ps
def cong(ps, n=3):
    for _ in range(n): ps = [ps[0]] + [q for a, b in zip(ps, ps[1:]) for q in ((a[0] * .75 + b[0] * .25, a[1] * .75 + b[1] * .25), (a[0] * .25 + b[0] * .75, a[1] * .25 + b[1] * .75))] + [ps[-1]]
    return ps
T_GIUA = muot([(-24, -31), (-6, -33), (24, -33), (24, 33), (4, 33), (-14, 32), (-30, 31), (-43, 27), (-43, 8), (-24, 8)])
T_THAP = muot([(8, -33), (20, -33), (30, -32), (44, -31), (44, 3), (33.4, 4), (33, 14), (34, 17), (44, 17), (44, 32), (28, 34), (4, 34), (2, 20), (10, 0)])
T_CAO = [(-46, -17), (-44, -26), (-36, -30), (-24, -31), (-20, -30), (-20, 2), (-24, 5), (-43, 5), (-44, -7), (-46, -7)]
KHE = cong([(-1, -38), (3, -30), (10, -22), (15.6, -12), (17, -2), (15, 7), (8.6, 14), (1, 21), (-6, 29), (-10, 40)]); KHE_D = [(-7, -58), (-3, -45)] + KHE + [(-12, 48), (-15, 58)]; RK = 3.2
BAC = (-20.4, -16, -16, -8); DOC = (-36, 4.6, -29, 9.4)                                      # bậc thang xuống đông, dốc xuống nam: x0, z0, x1, z1
DOC_ = DOC; DOC = 1 / .839                                                                  # DOC là hệ số chung của các hàm dựng, trả lại
CAU = [((4.2, -20.2), (19.4, -16.6), 5.4, .5), ((-3, 17.4), (6.4, 26), 5.4, .9), ((11.6, -1.6), (22.4, .4), 4., .12)]      # đầu, cuối, rộng, vồng
LUA = [[[(-15, -3), (-8, -5), (-1, -4.4)], [(4.4, -5.6), (10.6, -8)]], [[(-41, 18), (-34, 16), (-28, 16.4)], [(-23, 15), (-14, 12.6), (-9, 13)]], [[(-15, -24.6), (-8, -26), (-3, -25)]],
       [[(11.6, -24), (15, -23.4), (23, -21.2), (31, -21.6), (38, -22.4), (44, -24.6)]], [[(24.4, -6), (31, -8), (34, -8)], [(38.4, -9), (43.6, -10)]], [[(4, 31), (12, 29), (17, 28.4)], [(22, 27.6), (30, 26.4), (34, 27)]]]
LUA = [[cong(q, 2) for q in v] for v in LUA]
MIEU = (23, -33, 36, -26.4); BAC_M = (27, -26.5, 32, -24.8); QUAY = (-37, -21.6, -30, -18.6); GHE = (-37.8, -2.8); VO_ = [(-28.4, -20.6, 0), (-27, -19.6, 1), (-38.6, -20, 2)]
CHAU = [(-18.6, -28.6), (-7, -30.4), (38.6, -28), (34.6, 19.6), (-24.4, 3), (5.6, -13)]; TRU = [(-42.7, -16.4), (-42.7, -7.6)]
TANG_DA = [(-12, 4, 1.5), (-4, 8, 1.2), (-20, 25.4, 1.7), (-36, 23, 1.6), (-12, -16.6, 1.3), (-5, -8.4, 1.), (29, -10.8, 1.3), (39, -3, 1.6), (24, 9.6, 1.4), (14, 22, 1.5), (24, 31, 1.3), (40, 28, 1.4), (-8, 24, 1.1), (-30, -27, 1.4), (21.6, 15.6, 1.1)]
DUONG_ = [(-41, -25), (-25.6, -29), (-13, -31), (41, -14), (42, 1.4), (-41, 10), (-41, 25), (-32, 30), (41, 30), (6.6, 5.4), (21, -29)]; BUI_ = [(-43, -4), (-22, -28), (-38, 28.6), (-18, 30), (42.4, -20), (20, 32), (43, 20), (-17, 10)]
CO_ = [(-33.6, -29.2), (-3.4, -31.4), (14.8, -31.2), (22.0, -32.2), (37.4, -31.4), (35.4, 17.9)]                                        # cờ phượng dưới chân vách bắc, cạnh cửa động
LOI = [[(-66, -12), (-33, -12), (-18, -12), (-8, -14), (2, -20.7), (10, -18.8), (19.4, -16.6), (26, -14)], [(-33, -12), (-32.4, 0), (-32.4, 10), (-26, 12), (-25.5, 20), (-14, 20), (-4, 17), (1.7, 21.7), (8, 26), (12, 25)], [(-8, -14), (1.6, -9), (2, -3.4), (17, -.6), (24, 1), (29.4, 3), (29, 14)],
       [(26, -14), (30.6, -20.6), (29.6, -25)], [(26, -14), (33, -13.6), (36.2, -10), (36, -4), (29.4, 3)], [(12, 25), (19.6, 24), (29, 14)], [(29, 18), (32, 22), (39.5, 22), (39.5, 17.6)]]
_q = json.load(open(AIB + 'cho_quai.json')); QUAI = {'than_lan_lua': [tuple(q) for q in _q['T']], 'bo_cap_do': [tuple(q) for q in _q['C']], 'bo_lua': [tuple(q) for q in _q['B']]}
def goc_cau(a, b, w):
    L = math.dist(a, b); u = ((b[0] - a[0]) / L, (b[1] - a[1]) / L); n = (-u[1] * w / 2, u[0] * w / 2); return [(a[0] + n[0], a[1] + n[1]), (b[0] + n[0], b[1] + n[1]), (b[0] - n[0], b[1] - n[1]), (a[0] - n[0], a[1] - n[1])]
def gan_d(X, Z, ds):
    d = np.full(np.shape(X), 999., np.float32)
    for (a, b), (c_, e) in zip(ds, ds[1:]): vx, vz = c_ - a, e - b; t = np.clip(((X - a) * vx + (Z - b) * vz) / (vx * vx + vz * vz + 1e-9), 0, 1); d = np.minimum(d, np.hypot(X - a - t * vx, Z - b - t * vz))
    return d
hcn = lambda x0, z0, x1, z1: [(x0, z0), (x1, z0), (x1, z1), (x0, z1)]

# ======================== lưới độ cao, chỗ đi được (0.125 một ô = 3 điểm ảnh) ========================
BX0, BZ0, BW, BD, BS = -66., -58., 132., 116., .125; bh, bw = round(BD / BS), round(BW / BS); by, bx = np.mgrid[0:bh, 0:bw]; bx, bz = ((bx + .5) * BS + BX0).astype(np.float32), ((by + .5) * BS + BZ0).astype(np.float32)
def na(ds):
    im = Image.new('L', (bw, bh)); D = ImageDraw.Draw(im); [D.polygon([((x - BX0) / BS, (z - BZ0) / BS) for x, z in V], fill=1) for V in ds]; return np.array(im) > 0
co_dau = lambda m: ((nd.distance_transform_edt(m) - nd.distance_transform_edt(~m)) * BS).astype(np.float32)      # > 0 trong mặt nạ
SK = gan_d(bx, bz, KHE_D) - RK; kx = np.interp(bz, [p[1] for p in KHE_D], [p[0] for p in KHE_D]); khe_ = SK < 0                                       # SK < 0: trong khe
cao_m = na([T_CAO]); thap_m = na([T_THAP]) & (bx > kx) & ~khe_; giua_m = na([T_GIUA]) & (bx <= kx) & ~khe_ & ~cao_m & ~(nd.distance_transform_edt(~cao_m) * BS < 1)
bac_m, doc_m, mieu_m, bacm_m = na([hcn(*BAC)]), na([hcn(*DOC_)]), na([hcn(*MIEU)]), na([hcn(*BAC_M)]); cau_m = na([goc_cau(*q[:3]) for q in CAU]); cua_m = na([hcn(37, 12.8, 42, 17.6)]); hanh_m = na([hcn(-66, -16, -42, -8)])
TANG = np.where(cao_m | (hanh_m & (bx < -42)), 3, np.where(giua_m, 2, np.where(thap_m, 1, 0))); _i = nd.distance_transform_edt((TANG == 0), return_distances=False, return_indices=True); TANG = TANG[tuple(_i)]; TANG = np.where(bx > kx, 1, np.maximum(TANG, 2)); HN = np.array([0, YT_, YG_, YC_], np.float32)[TANG]      # tầng gần nhất
HN[khe_ & (bx > kx)] = YT_; HN[khe_ & (bx <= kx)] = YG_
_d = np.clip((bz - DOC_[1]) / (DOC_[3] - DOC_[1]), 0, 1); _s = na([hcn(DOC_[0] - .5, DOC_[1], DOC_[2] + .5, DOC_[3])]); HN[_s] = (YC_ + (YG_ - YC_) * _d)[_s]
HV = np.where(SK < .1, np.interp(SK, [-.9, -.05], [YKHE - .3, 0]) + np.where(SK < -.05, 0, 0), 0) + np.where(SK < -.9, 0, HN * np.interp(SK, [-.9, -.05], [0, 1])); HV = HV.astype(np.float32)       # mặt đất nhìn thấy (khe sụp xuống)
def mat_cau(q, x, z):                                                                       # độ cao mặt cầu
    a, b, w, v = q; L = math.dist(a, b); u = np.clip(((x - a[0]) * (b[0] - a[0]) + (z - a[1]) * (b[1] - a[1])) / L ** 2, 0, 1); return YG_ + (YT_ - YG_) * u + v * 4 * u * (1 - u)
HD = HN.copy(); s_ = na([hcn(BAC[0] + .2, BAC[1] - .5, BAC[2], BAC[3] + .5)]); HD[s_] = (YC_ + (YG_ - YC_) * np.clip((bx - BAC[0] - .2) / (BAC[2] - BAC[0] - .2), 0, 1))[s_]
for q in CAU: s_ = na([goc_cau(q[0], q[1], q[2] + 1)]); HD[s_] = mat_cau(q, bx, bz)[s_]
s_ = na([hcn(BAC_M[0] - .5, MIEU[3], BAC_M[2] + .5, BAC_M[3])]); HD[s_] = (YMIEU * np.clip((BAC_M[3] - bz) / (BAC_M[3] - MIEU[3]), 0, 1))[s_]; HD[mieu_m] = YMIEU
HE = 3.; Image.fromarray(np.round(np.clip(HD / HE, 0, 1) * 255).astype(np.uint8)).save(OUT + 'cao_thap.png')                                              # canh/mat_cao_anh.gd đọc
DIM = cao_m | giua_m | thap_m | bac_m | doc_m | cau_m | mieu_m | bacm_m; DI = co_dau(DIM); SACH = DIM | cua_m | hanh_m; SD_S = co_dau(SACH | khe_)              # SACH: chỗ không được mọc vách đá
def tra(A, x, z): u, v = np.clip((np.asarray(z) - BZ0) / BS - .5, 0, bh - 1), np.clip((np.asarray(x) - BX0) / BS - .5, 0, bw - 1); return nd.map_coordinates(A, [np.atleast_1d(u), np.atleast_1d(v)], order=1)
tr1 = lambda A, x, z: float(tra(A, x, z)[0]); cao_d = lambda x, z: round(tr1(HD, x, z), 3)
_ds = [(q, k) for k, v in QUAI.items() for q in v]; print('quai', len(_ds), 'sat vach:', [(q, k, round(tr1(DI, *q), 1)) for q, k in _ds if tr1(DI, *q) < 1.]); moc('luoi')

# ======================== mặt đất ========================
H_, W_ = round(D0 / U), round(W0 / U)
def ve_nen():
    yy, xx = np.mgrid[0:H_, 0:W_].astype(np.float32); X, Z = (xx + .5) * U + BX0, (yy + .5) * U + BZ0; up = lambda A: np.repeat(np.repeat(A, 3, 0), 3, 1)
    pz = lambda A: nd.zoom(A.astype(np.float32), 3, order=1, mode='nearest', grid_mode=True); a, n0, n1 = dat_do(X, Z, (1., 1., 1.), 10, 3.4); a = a.astype(np.float32); moc('nen: da nut')
    a *= np.array([(0, 0, 0), (172, 80, 66), (192, 98, 76), (228, 158, 108)], np.float32)[up(TANG)]
    dl = pz(np.min([gan_d(bx, bz, ds) for ds in LOI], 0)); k = np.clip(1.25 - dl / 2.1 + .24 * np.round(n1 * 2) / 2 + .12 * n0, 0, 1); k = np.round(k * 4) / 4; k = k * np.where(up(TANG) == 3, .62, .34); a = a * (1 - k[..., None]) + np.array((236, 170, 116), np.float32) * k[..., None]      # lối mòn phủ cát
    d = pz(SD_S); a *= (1 - .34 * np.exp(-np.clip(d, 0, 9) / .7) * (pz(SK) > .9))[..., None]; k = np.clip(1 - d / 2.2 + .3 * np.round(n1 * 1.5) / 1.5, 0, 1) * (d > .4) * .30 * (pz(SK) > 2.4); a = a * (1 - k[..., None]) + np.array((236, 164, 116), np.float32) * k[..., None]      # chân vách: bóng và cát dồn
    d = pz(SK); k = np.round(np.clip(1.05 - d / 2.4 + .34 * n1 + .16 * n0, 0, 1) * 5) / 5 * .40 * (d > -.2); a = a * (1 - k[..., None]) + np.array((255, 142, 62), np.float32) * k[..., None]; s_ = d < .42 + .12 * n1; a[s_] *= .72      # mép khe: ánh lửa hắt lên, bờ cháy sém
    for v in LUA:                                                                              # vệt lửa: đất cháy sém, khe nứt có viền lửa xanh
        for ds in v:
            x0, x1, z0, z1 = min(p[0] for p in ds) - 3, max(p[0] for p in ds) + 3, min(p[1] for p in ds) - 3, max(p[1] for p in ds) + 3; i0, i1, j0, j1 = [int(t) for t in ((z0 - BZ0) / U, (z1 - BZ0) / U, (x0 - BX0) / U, (x1 - BX0) / U)]; i0, j0 = max(0, i0), max(0, j0)
            Q = (slice(i0, i1), slice(j0, j1)); d = gan_d(X[Q] + .22 * np.round(n1[Q] * 2) / 2, Z[Q] + .20 * np.round(n0[Q] * 3) / 3, ds); b = a[Q]; k = np.round(np.clip(1.2 - d / 1.35 + .2 * n1[Q], 0, 1) * 4) / 4 * .62; b = b * (1 - k[..., None]) + np.array((104, 44, 46), np.float32) * k[..., None]
            a[Q] = b
    r = np.random.default_rng(8); im = Image.fromarray(np.dstack([a.clip(0, 255), np.full((H_, W_), 255.)]).astype(np.uint8)); D = ImageDraw.Draw(im); px = lambda x, z: ((x - BX0) / U, (z - BZ0) / U); dem = 0; NET = []
    def nut(ds, w0, nhanh=True):                                                               # khe nứt gãy khúc, chỗ to chỗ nhỏ, có nhánh con
        P_ = []
        for (x0, z0), (x1, z1) in zip(ds, ds[1:]):
            L = math.dist((x0, z0), (x1, z1)); k = max(1, round(L / .6)); P_ += [(x0 + (x1 - x0) * i / k, z0 + (z1 - z0) * i / k) for i in range(k)]
        P_ = [(x + r.uniform(-.16, .16), z + r.uniform(-.26, .26)) if 0 < i else (x, z) for i, (x, z) in enumerate(P_)] + [ds[-1]]; n = len(P_)
        NET.append([(*px(*a), *px(*b), w0 * r.uniform(.6, 1.3) * min(1, .35 + 3 * min(i, n - 2 - i) / n)) for i, (a, b) in enumerate(zip(P_, P_[1:]))])
        if nhanh:
            for i in range(2, n - 2, 3): g_ = r.uniform(-.5, .5) + (math.pi / 2 if r.random() < .5 else -math.pi / 2); L = r.uniform(.7, 1.9); x, z = P_[i]; nut([(x, z), (x + L * .5 * math.cos(g_), z + L * .5 * math.sin(g_)), (x + L * math.cos(g_ + .4), z + L * math.sin(g_ + .4))], w0 * .5, False)
    [nut(ds, 1.) for v in LUA for ds in v]
    for w, m_ in ((15, (58, 22, 30)), (9, (232, 100, 34)), (5, (116, 112, 238)), (1.6, (220, 226, 255))):
        for N1 in NET:
            for x0, y0, x1, y1, q in N1: D.line([x0, y0, x1, y1], fill=m_, width=max(1, round(w * q)), joint='curve'); t = w * q / 2; D.ellipse([x1 - t, y1 - t, x1 + t, y1 + t], fill=m_)
    while dem < 1500:                                                                          # đá vụn, tàn than, lá hồ dương
        x, z = r.uniform(-48, 48), r.uniform(-34, 36)
        if tr1(DI, x, z) < .3 or tr1(SK, x, z) < .5: continue
        dem += 1; X_, Y_ = map(round, px(x, z)); t = r.random(); s = min(math.dist((x, z), c_) for c_ in DUONG_)
        if s < 4.5 or t < .06: D.rectangle([X_, Y_, X_ + int(r.integers(2, 4)), Y_ + int(r.integers(1, 3))], fill=((244, 190, 50), (222, 150, 30), (252, 214, 96))[int(r.integers(3))])
        elif t < .62: w = int(r.integers(3, 9)); D.ellipse([X_, Y_ + 1, X_ + w, Y_ + w * .7 + 1], fill=(104, 46, 44)); D.ellipse([X_, Y_, X_ + w - 1, Y_ + w * .6], fill=((186, 96, 74), (214, 124, 92), (156, 74, 62))[int(r.integers(3))]); D.point([X_ + 1, Y_ + 1], fill=(246, 176, 132))
        else: q = ((74, 34, 38), (238, 176, 130), (120, 54, 48))[int(r.integers(3))]; D.rectangle([X_, Y_, X_ + int(r.integers(1, 4)), Y_ + 1], fill=q)
    im.convert('RGB').save(OUT + 'nen_phu.png'); moc('nen')
Image.new('RGBA', (8, 8), (0, 0, 0, 0)).save(OUT + 'nen.png')
if not (os.environ.get('GIU_NEN') and os.path.exists(OUT + 'nen_phu.png')): ve_nen()
if not os.environ.get('CHI_NEN'): chay('hoa_bien_lua_do.py'); chay('hoa_bien_lua_dat.py')
