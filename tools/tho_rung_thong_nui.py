"""Bản đồ Thổ 12 - Rừng Thông Núi, MAP CÓ QUÁI (ảnh gốc gen_ai/ban_do/tho/rung_thong_nui/anh_goc.png, user chọn Bản 1;
   bố cục duyệt 30/12/2026: gen_ai/ban_do/tho/rung_thong_nui/ban_phac_bo_cuc.png, số đo lấy từ ve_ban_phac.py).
   GIU_NEN=1 py -X utf8 tools/chay_dung.py tools/tho_rung_thong_nui.py   ->  canh/tho/rung_thong_nui/   (GIU_NEN=1: khỏi vẽ lại mặt đất)
   Bãi trống giữa rừng cao 2, hố đất sét đào sâu 1,6 (đáy 0,4), hai tầng đất phía đông mỗi tầng 1,6, vách núi phía bắc, khe núi lên 4, cửa đá Lăng Đất Nung trên thềm 1,2. Mép nam đất sụt xuống.
   Nam: Thạch Sơn Phái (mở). Bắc: Làng Thợ Gốm, đông: Sơn Tự, cửa đá: Lăng Đất Nung (chưa có, khóa). Thông, cây hồng, gỗ mục, xe kéo cắt từ chính ảnh gốc (cat_do.py)."""
from tho_chung import *
from ban_do import _qa, _quad_dinh, Atlas
from khoi_go import cong_muot
import moc_chung, time, sys, re
T0 = time.time(); moc = lambda t: print(f'{time.time() - T0:5.1f}s', t, flush=True)
OUT = G + '/canh/tho/rung_thong_nui/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/tho/rung_thong_nui/'
AID = G + '/gen_ai/ban_do/tho/dong_co/ai/'; AIC = G + '/gen_ai/ban_do/tho/cao_nguyen_gio/ai/'; aC = lambda k: Image.open(AIC + k + '.png').convert('RGBA'); aC_ = lambda k: (lambda t: t.crop(t.getbbox()))(aC(k))
GOC_ANH = G + '/gen_ai/ban_do/tho/rung_thong_nui/'; cat_ = lambda k: Image.open(GOC_ANH + 'cat/' + k + '.png').convert('RGBA')
rng = np.random.default_rng(1212); moc_chung.rng = rng; here = os.path.dirname(os.path.abspath(__file__))
class _A1: n = 1.
def lay_ma(tep, dau, cuoi=None):                                                             # mượn nguyên một đoạn mã của map đã duyệt
    t = open(os.path.join(here, tep), encoding='utf8').read(); i = t.index(dau); j = t.index(cuoi, i) if cuoi else len(t); exec(compile(t[i:j], tep, 'exec'), globals())
lay_ma('tho_cao_nguyen_nen.py', 'VIA = .50', '# ======================== mặt tầng dưới'); lay_ma('tho_doi_bac_thang.py', 'def cong_(', 'BUOC_ = 1.2'); lay_ma('tho_doi_bac_thang.py', 'def gan_d(', '# ======================== lưới')
# ======================== bố cục (số đo của bản phác) ========================
BX0, BZ0, W0, D0 = -68., -80., 136., 140.; YB = 2.0; YH = .4                                 # YB: mặt bãi; YH: đáy hố đất sét, chân mép nam
BAI = cong_([(-9, -20), (3, -21), (12, -15), (13, -4), (15, 4), (12, 12), (6, 18), (5, 30), (5, 62), (-5, 62), (-5, 30), (-7, 20), (-11, 14), (-11, 5), (-8, -4), (-12, -12), (-9, -20)], 8)      # bãi đất trống, chạy ra lối nam
NAM = cong_([(0, 66), (0, 52), (0, 43), (0, 34)]); RN = 5.0
DONG = cong_([(8, 6.4), (12, 6.4), (21, 5), (27, 1), (33, -4), (37, -9.6), (42, -14.6), (49, -18), (58, -20), (70, -21)]); RDO = 2.4
BAC = cong_([(-6, -11), (-10, -13.6), (-17, -17), (-21, -23), (-21, -32), (-19.6, -43), (-18, -56), (-14, -68), (-12, -82)]); RB = 2.6
HOD = cong_([(-6, 15), (-12, 16), (-17, 16.4), (-21, 16.2), (-25, 15.6)]); RH = 2.0
T1A, T1B, T2A, T2B = (22, 4.6), (27, 1), (33.4, -4.4), (37.4, -10)                            # hai đoạn bậc đá phía đông: chân, đầu
CUA_X, CUA_Z, THEM_Z, BAC_Z = 2.6, -30.6, -26.6, -24.2; THEM_W, BAC_W, YT = 6.6, 4.3, 1.2     # cửa đá, thềm trước cửa, chân bậc
HO = (-31., 13., 12.4, 8.2)                                                                  # hố đất sét: tâm, nửa rộng, nửa sâu
# ======================== lưới độ cao, chỗ đi được (0.125 một ô = 3 điểm ảnh) ========================
BS = .125; bh, bw = round(D0 / BS), round(W0 / BS); by, bx = np.mgrid[0:bh, 0:bw]; bx, bz = ((bx + .5) * BS + BX0).astype(np.float32), ((by + .5) * BS + BZ0).astype(np.float32)
co_dau = lambda m: ((nd.distance_transform_edt(m) - nd.distance_transform_edt(~m)) * BS).astype(np.float32)      # > 0 trong mặt nạ
_x4, _z4 = bx[1::4, 1::4] + BS / 2, bz[1::4, 1::4] + BS / 2; gan4 = lambda ds: nd.zoom(gan_d(_x4, _z4, ds[::2] + ds[-1:]), 4, order=1, mode='nearest', grid_mode=True)
def da_giac(P): im = Image.new('1', (bw, bh)); ImageDraw.Draw(im).polygon([((x - BX0) / BS, (z - BZ0) / BS) for x, z in P], fill=1); return np.array(im)
_g = np.random.default_rng(8); _n = lambda s, k: (lambda a: nd.zoom(a / a.std(), (bh / a.shape[0], bw / a.shape[1]), order=1).astype(np.float32) * k)(nd.gaussian_filter(_g.standard_normal((bh // 8, bw // 8)), s)); RUNG = _n(1.6, .34) + _n(5, .5)      # mép lồi lõm tự nhiên
mem = lambda m, k=6: co_dau(nd.gaussian_filter(m.astype(np.float32), k) > .5)
SDS, SDO, SDN, SDH = RN - gan4(NAM), RDO - gan4(DONG), RB - gan4(BAC), RH - gan4(HOD); SDS = np.where(bz > 41.2, SDS, -9.).astype(np.float32); SDHV = SDH; SDH = np.where((bx > -23.4) & (bx < -13), SDH, -9.).astype(np.float32); SDBAI = mem(da_giac(BAI), 9)
SDR = np.maximum.reduce([SDS, SDO, SDN, SDH]); SDX = np.maximum(SDR, SDBAI)                                                                      # đường có độ cao riêng; đường và bãi
_xc = bx[0]; duong_x = lambda P: np.interp(_xc, *zip(*P))[None]
TANG = [(bz < 43.4 + .6 * np.sin(bx / 5) + .35 * np.sin(bx / 2.1), 1.6),                                                                          # mép nam: ngoài này đất sụt xuống
        (da_giac([(22, -1.4), (24.6, 2.9), (26.6, 6.6), (31, 8.2), (38, 7.6), (46, 8.6), (70, 8), (70, -40), (39, -40), (35.4, -22), (33, -15), (32.4, -10), (28.4, -5.6)]), 1.6), (da_giac([(33.6, -10.4), (35.4, -7.2), (38, -4.8), (44, -3.4), (52, -4), (70, -2), (70, -40), (41, -40), (37.6, -23), (35, -16)]), 1.6),
        ((bz < duong_x([(-70, -20), (-49, -20.4), (-40, -21), (-30, -22), (-24.6, -23.4), (-16.6, -23.6), (-12, -24.8), (-7.6, -26), (-5.6, -28.8), (-5.4, -31), (10.6, -31), (10.8, -28.8), (13, -26.4), (20, -24.8), (30, -23.8), (40, -25), (70, -27)]) + RUNG * .7), 3.6),
        ((bz < duong_x([(-70, -27), (-49, -27.6), (-36, -28.4), (-27, -29.6), (-16, -30), (-9, -30.8), (-5, -32), (10, -32), (15, -31.2), (24, -30), (34, -30.4), (70, -33)]) + RUNG * .7), 4.6), (bz < -43.6 + RUNG * 1.4, 3.4), (bz < -55 + RUNG * 1.6, 3.6)]
SDB = [mem(m, 5) for m, _ in TANG]; CAO_B = [c_ for _, c_ in TANG]
_u, _w = (bx - HO[0]) / HO[2], (bz - HO[1]) / HO[3]; _a = np.arctan2(_w, _u); SDHO = mem(np.hypot(_u, _w) < 1 + .07 * np.sin(_a * 3 + 1) + .05 * np.sin(_a * 5 + 2.4) + .02 * np.sin(_a * 11), 5)                      # hố đất sét
BD = [(-28.6, 7.6), (-30.4, 9.2), (-32.2, 10.8)]; SDBD = [mem((bx > x0 - .16 * (bz - 6)) & (bx < -19.4 + .1 * (bz - 6)) & (bz < z1 + .14 * np.sin(bx * 2)), 3) for x0, z1 in BD[::-1]]                            # ba bậc đất sét góc đông bắc, từ thấp lên cao
def muc(e):                                                                                  # độ cao; e: mặt cỏ nhô ra khỏi mép
    h = YH + sum(c_ * (s > -e) for c_, s in zip(CAO_B, SDB)); t = SDHO > e; return np.where(t, YH + .4 * sum((s > -e) for s in SDBD), h).astype(np.float32)
HT, HT_R = muc(0.), muc(.3)
def len_(a, b): vx, vz = b[0] - a[0], b[1] - a[1]; return np.clip(((bx - a[0]) * vx + (bz - a[1]) * vz) / (vx * vx + vz * vz), 0, 1)
UD1, UD2 = len_(T1A, T1B), len_(T2A, T2B); HR = YB + np.where(SDO > -2, 1.6 * UD1 + 1.6 * UD2, 0) + np.where(SDN > -2, 4.0 * np.clip((-24.6 - bz) / 14.4, 0, 1), 0) - np.where(SDH > -2, 1.6 * np.clip((-16.2 - bx) / 5.6, 0, 1), 0) - np.where(SDS > -2, 1.6 * np.clip((bz - 42.6) / 4.4, 0, 1), 0); HR = HR.astype(np.float32)
duong_m = SDR > 0; HD = np.where(duong_m, HR, HT).astype(np.float32); HV = np.where(duong_m, HR, HT_R).astype(np.float32); LECH = np.abs(HR - HT)
TRONG_BAC = (SDO > -.1) & (((UD1 > .02) & (UD1 < .98)) | ((UD2 > .02) & (UD2 < .98))) | (SDN > -.2) & (bz < -25.2) & (bz > -38.6); HV = HV - .30 * nd.gaussian_filter(TRONG_BAC.astype(np.float32), 2)      # chừa chỗ cho bậc đá thật nằm trên
them_m = (np.abs(bx - CUA_X) < THEM_W) & (bz > CUA_Z) & (bz < THEM_Z); bac_m = (np.abs(bx - CUA_X) < BAC_W) & (bz >= THEM_Z) & (bz < BAC_Z); HD[them_m] = YB + YT; HD[bac_m] = (YB + YT * (BAC_Z - bz) / (BAC_Z - THEM_Z))[bac_m]
HE = 14.; Image.fromarray(np.round(np.clip(HD / HE, 0, 1) * 65535 / 257).astype(np.uint8)).save(OUT + 'cao_thap.png')                                    # canh/mat_cao_anh.gd đọc
GIOI = (-47.2, -41.4, 47.6, 42.2)
_nh = nd.maximum_filter(HD, 5) - nd.minimum_filter(HD, 5); CHAN = nd.binary_dilation(_nh > .5, iterations=1)                                               # chỗ nào cao thấp đột ngột thì chặn
CHAN |= (np.abs(bx - CUA_X) < 10) & (np.abs(bx - CUA_X) > THEM_W - .15) & (bz < THEM_Z - .1) | (np.abs(bx - CUA_X) < 7.4) & (bz < CUA_Z + .5) | (np.abs(np.abs(bx - CUA_X) - BAC_W) < .3) & (bz > THEM_Z) & (bz < BAC_Z + .1) | (np.abs(SDR) < .24) & (nd.maximum_filter(LECH * (np.abs(SDR) < .4), 5) > .30)
DIM = ~CHAN & (bx > GIOI[0]) & (bx < GIOI[2]) & (bz > GIOI[1]) & (bz < GIOI[3])
_lb, _ = nd.label(DIM); NOI = _lb == _lb[int((20 - BZ0) / BS), int((0 - BX0) / BS)]; print('cho di duoc noi lien', round(NOI.sum() / DIM.sum(), 3)); DIM = NOI; DI = co_dau(DIM)                                      # mảnh trên đỉnh vách không tới được thì bỏ hẳn
def tra(A, x, z): u, v = np.clip((np.asarray(z) - BZ0) / BS - .5, 0, bh - 1), np.clip((np.asarray(x) - BX0) / BS - .5, 0, bw - 1); return nd.map_coordinates(A, [np.atleast_1d(u), np.atleast_1d(v)], order=1)
tr1 = lambda A, x, z: float(tra(A, x, z)[0]); cao_d = lambda x, z: round(tr1(HD, x, z), 3); cao_v = lambda x, z: round(tr1(HV, x, z), 3); moc('luoi')
if os.environ.get('XEM_LUOI'):
    a = (HD / 14 * 255).clip(0, 255).astype(np.uint8); a = np.dstack([a, np.where(NOI, 170, 40).astype(np.uint8), np.where(SDX > 0, 200, 0).astype(np.uint8)]); Image.fromarray(a).save(os.environ['XEM_LUOI']); sys.exit()

# ======================== mặt đất ========================
THONG_ = [(-40, -15.6, 'thong_1'), (-32, -5.2, 'thong_2'), (-44.4, -3, 'thong_3'), (-13.2, -21.6, 'thong_2'), (28.8, -19.6, 'thong_3'), (42.6, 25.6, 'thong_4'), (32.4, 23.6, 'thong_2'), (38.4, 38.4, 'thong_1'), (21.6, 38.8, 'thong_3'), (-44.4, 29.6, 'thong_2'), (-38, 39.4, 'thong_1')]
H_, W_ = round(D0 / U), round(W0 / U); DAT_N, DAT_S, SET_N = np.array((206., 164, 110)), np.array((228., 188, 134)), np.array((198., 118, 80))
def ve_nen():
    yy, xx = np.mgrid[0:H_, 0:W_].astype(np.float32); X, Z = (xx + .5) * U + BX0, (yy + .5) * U + BZ0; del xx, yy; pz = lambda A: nd.zoom(A.astype(np.float32), 3, order=1, mode='nearest', grid_mode=True)
    a = co_cn(X, Z, 9, 2.4).astype(np.float32); moc_chung.rng = np.random.default_rng(14); n0, n1, n2 = on(16, 8, X.shape).astype(np.float32), on(5, 4, X.shape).astype(np.float32), on(2, 4, X.shape).astype(np.float32); hat = np.kron(np.random.default_rng(3).random((H_ // 2 + 1, W_ // 2 + 1)).astype(np.float32), np.ones((2, 2), np.float32))[:H_, :W_]; moc('nen: co')
    a *= np.array((1.02, 1.0, .74), np.float32); k = n0 * .6 + n1 * .4 > .5; a[k] *= np.array((.90, .97, .88), np.float32); k = n0 * .5 - n1 * .6 > .8; a[k] = a[k] * .55 + np.array((206., 186, 92), np.float32) * .45      # cỏ thu ngả vàng
    dat = DAT_N.astype(np.float32) * (1 + .05 * np.round(n1 * 1.5) / 1.5 + .035 * np.round(n2 * 1.5) / 1.5)[..., None]; k = hat > .985; dat[k] *= .88; k = hat < .014; dat[k] *= 1.08; k = n0 > .7; dat[k] = dat[k] * .6 + DAT_S.astype(np.float32) * .4
    def phu(m_, mau=dat, bac=4): m_ = np.round(np.clip(m_, 0, 1) * bac) / bac; a[:] = a * (1 - m_[..., None]) + mau * m_[..., None]
    # ---- dưới gốc thông: lá kim rụng nâu đỏ ----
    kim = np.full(X.shape, 9., np.float32)
    for x, z, k_ in THONG_: r = 5.4 if k_ == 'thong_4' else 4.0; kim = np.minimum(kim, np.hypot((X - x) / r, (Z - z) / (r * .72)))
    phu((1.05 - kim) * 1.4 + .30 * n1 + .22 * n2 - .1, dat * np.array((.78, .66, .60), np.float32), 4); k = (hat > .93) & (kim < 1.5); a[k] = (134., 82, 48); k = (hat < .05) & (kim < 1.3); a[k] = (186., 122, 66); moc('nen: la kim')
    for c_, n_, b in (((214, 112, 44), .9988, n1), ((236, 178, 70), .9983, n0), ((248, 240, 214), .9992, n1)): k = (hat > n_) & (b > -.2); a[k] = c_                                # lá rụng, hoa dại li ti
    # ---- chân vách: bóng đất ẩm; mép bậc: viền cỏ sáng rồi viền sẫm ----
    for q_ in SDB: s = pz(q_); q = (s < -.3) & (s > -2.8); a *= (1 - .42 * np.exp(-np.clip(-s - .55, 0, 9) / .5) * q)[..., None]; a[(s > -.34) & (s < -.12)] *= 1.13; a[(s > -.12) & (s < .06)] *= .93
    # ---- hố đất sét: đất đỏ nâu, vết xẻng, viền đất vãi quanh miệng hố ----
    s = pz(SDHO); st = SET_N.astype(np.float32) * (1 + .055 * np.round(n1 * 1.5) / 1.5 + .05 * np.round(n2 * 1.5) / 1.5)[..., None]; k = np.sin((X * .5 + Z) * 5 + n1 * 2.4) > .86; st[k] *= .92; k = hat > .984; st[k] *= .82; k = hat < .012; st[k] *= 1.14
    phu((s + 1.0 + .5 * n1 + .25 * n2) / .7, st * np.array((1.06, 1.12, 1.10), np.float32)); a[s > .02] = st[s > .02]; q = s > .3; a *= (1 - .34 * np.exp(-np.clip(s - .5, 0, 9) / .55) * q)[..., None]
    for q_ in SDBD: t = pz(q_); k = (s > .3) & (t > 0); a[k] *= 1.055; k = (s > .3) & (t > 0) & (t < .16); a[k] *= 1.12; k = (s > .3) & (t < -.25) & (t > -.7); a[k] *= .82
    # ---- bãi trống và đường đất: mép loang cỏ, vệt chân, sỏi ----
    d0, d1, d2, d3 = pz(SDBAI), pz(SDO), pz(SDN), pz(np.where(bx > -24, SDHV, -9.)); phu(np.maximum.reduce([(d0 + .15) / .7, (d1 + .10) / .55, (d2 + .10) / .55, (d3 + .1) / .5]) + .34 * n1 + .22 * n2 + .12 * n0, dat, 5)
    k = (s > .1) & (d3 > -.4); a[k] = st[k]; k = (d3 > 0) & (s <= .1) & (s > -3.4); q = (np.clip((s[k] + 3.4) / 3.4, 0, 1))[:, None]; a[k] = a[k] * (1 - q * .8) + st[k] * q * .8                               # đất sét dính ra đường
    co_ = (d0 > 1.2) & (n1 * .7 + n0 * .5 > 1.45); a[co_] = a[co_] * .45 + np.array((168., 156, 70), np.float32) * (.9 + .1 * np.round(n2[co_]))[:, None] * .55                                                   # vạt cỏ lẻ giữa bãi
    # ---- đá lát: phiến rời dẫn tới cửa đá, đường phiến to lên hướng đông ----
    P = phien(X[0], Z[:, 0], 77, (.46, .72), (.80, 1.6), (.12, .22), .07); g_ = SAC_DA.astype(np.float32) * .93; ga = gan_d(X, Z, [(2.6, -23.4), (2.2, -12), (1.4, 0), (4, 5.6), (13, 6.2)]); m_ = (P[0] > 0) & (P[5][..., 1] < np.clip(1. - ga / 3.2, 0, .8) * np.where(Z < -17, 1.1, np.clip(.5 + .5 * np.sin(P[3] * .5 + P[4] * .62), .06, .8))); b_ = np.roll(m_, (3, 1), (0, 1)) & ~m_; a[b_] *= .80; a[m_] = (g_[(P[5][..., 0] * 6).astype(int) % 6] * (1 + .04 * np.round(n2))[..., None])[m_]; k = m_ & (P[0] < .07) & (P[2] > 0); a[k] *= .84; k = m_ & (P[0] < .05) & (P[2] < 0); a[k] *= 1.07
    P = phien(X[0] * .94 + 3, Z[:, 0], 91, (.62, .92), (.85, 1.6), (.16, .30), .06); m_ = (P[0] + .03 * n2 > 0) & (d1 > .05) & (X > 14.5 + 2 * P[5][..., 2]); k = (d1 > -.05) & (X > 16); a[k] = a[k] * .5 + np.array((150., 142, 78), np.float32) * .5; b_ = np.roll(m_, (3, 1), (0, 1)) & ~m_; a[b_] *= .78; a[m_] = (SAC_DA.astype(np.float32)[(P[5][..., 0] * 6).astype(int) % 6] * (.94 + .03 * np.round(n2) + .03 * np.round(n1))[..., None])[m_]; k = m_ & (P[0] < .08) & (P[2] > 0); a[k] *= .82; k = m_ & (P[0] < .05) & (P[2] < 0); a[k] *= 1.08; del P
    k = (d2 > 0) & (Z < -40); a[k] *= .97; t = pz(np.where(LECH > .10, np.abs(SDR), 9.)); a *= (1 - .24 * np.exp(-t / .35))[..., None]; a = bong_(a, X, Z, CUA_X - THEM_W, CUA_X + THEM_W, CUA_Z, THEM_Z, .36, .7); a = bong_(a, X, Z, CUA_X - BAC_W, CUA_X + BAC_W, CUA_Z, BAC_Z, .30, .5)
    Image.fromarray(a.clip(0, 255).astype(np.uint8)).save(OUT + 'nen_rung.png', compress_level=3); moc('nen')
Image.new('RGBA', (8, 8), (0, 0, 0, 0)).save(OUT + 'nen.png')
if not (os.environ.get('GIU_NEN') and os.path.exists(OUT + 'nen_rung.png')): ve_nen()
chay = lambda t: exec(compile(open(os.path.join(here, t), encoding='utf8').read(), t, 'exec'), globals())
if not os.environ.get('CHI_NEN'): chay('tho_rung_thong_nui_do.py'); os.environ.get('CHI_DO') or chay('tho_rung_thong_nui_dat.py')
