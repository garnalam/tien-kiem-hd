"""Bản đồ Hỏa 02 - Xích Thành: Phố Đá Đỏ (ảnh chốt gen_ai/ban_do/hoa/y_tuong/pho_da_do_chot.png,
   bố cục duyệt 21/12/2026: gen_ai/ban_do/hoa/pho_da_do/ban_phac_bo_cuc.png). Đồ nghề: tools/hoa_chung.py.
   py -X utf8 tools/hoa_pho_da_do.py <thu-muc-project>   ->  canh/hoa/pho_da_do/
   Phố chính ngày thường: giếng chung giữa phố (nước còn trong), lò rèn đao, quán trọ hai tầng, quán mì, vườn nho, bốn cổng.
   Khung giếng nằm ngang đông tây (anh bảo xoay 22/12/2026), tay quay ở đầu tây, người kéo quay mặt ra trước (canh/gau_gieng.gd)."""
from hoa_chung import *
import moc_chung
import moc_mai
from ban_do import _qa, _quad_dinh

OUT = G + '/canh/hoa/pho_da_do/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/hoa/pho_da_do/'
AI9 = G + '/gen_ai/ban_do/hoa/pho_da_do/ai/'; a9_ = lambda k: Image.open(AI9 + k + '.png').convert('RGBA')
rng = np.random.default_rng(802); moc_chung.rng = rng
W0, D0 = 128., 112.; CAO = .6; RB, RB2 = 6.5, 7.2                                             # bệ giếng: cao, bán kính mặt bệ, bán kính bậc dưới
px = lambda x, z: (round((x + W0 / 2) / U), round((z + D0 / 2) / U))
VX0, VX1, VZ0, VZ1, CV0, CV1 = 16.4, 36., 9.6, 21.4, 14.6, 18.2                                # vườn nho, cửa ở cạnh tây
QX0, QX1, QZF, QZB = 19.7, 31.7, -11., -19.                                                    # quán trọ

# ======================== mặt đất ========================
H_, W_ = round(D0 / U), round(W0 / U); yy, xx = np.mgrid[0:H_, 0:W_]; XX, ZZ = ((xx + .5) * U - W0 / 2).astype(np.float32), ((yy + .5) * U - D0 / 2).astype(np.float32); N = lambda s, chia=4: on(s, chia, (H_, W_))
n0, n1, n2 = N(16, 8), N(6), N(2); RR, GG = np.hypot(XX, ZZ), np.arctan2(ZZ, XX); AX, AZ = np.abs(XX), np.abs(ZZ)
k_ = 1 + .030 * np.round(n0 * 1.5) / 1.5 + .024 * np.round(n1 * 1.5) / 1.5 + .016 * np.round(n2); CATV = np.array((224., 183, 118))
san = CATV * k_[..., None]
_s = a9_('san_do').convert('RGB').crop((2, 2, 254, 254)).resize((132, 132), Image.LANCZOS); _q = lum(np.array(_s).astype(float)); L_ = np.block([[_q, _q[:, ::-1]], [_q[::-1].T, _q.T]]); L_ = np.clip(L_ / np.percentile(L_, 60), .56, 1.16); L_ = 1 + (L_ - 1) * .46      # phiến sa thạch, mạch dịu
r_ = np.random.default_rng(5).uniform(-.03, .03, (60, 60))
da_ = np.array((216., 130, 98)) * (L_[yy % 264, xx % 264] + .034 * np.round(n1 * 1.4) / 1.4 + .030 * np.round(n0 * 1.3) / 1.3 + .014 * np.round(n2))[..., None]
kem_ = np.array((236., 206, 164)) * (1 + .03 * np.round(n2 * 1.2) / 1.2)[..., None]
m_do = ((AX < 38.6) & (ZZ > -21.4) & (ZZ < 25.6)) | ((AX < 4.0) & (ZZ < 25.6)) | ((AZ < 4.2))                     # trong tường, phố bắc, hai lối tây đông
d_mep = np.where(ZZ > 25.6, ZZ - 25.6, np.where((AX > 41), AZ - 4.2, 9.)); m_do &= ~((ZZ < -21.4) & (AX > 4.0 + .12 * n2))
san[m_do] = da_[m_do]
v_ = (XX > VX0) & (XX < VX1) & (ZZ > VZ0) & (ZZ < VZ1); san[v_] = (np.array((206., 160, 104)) * (k_ + .03 * n2)[..., None])[v_]                                  # đất vườn
# bốn đường viền đá kem, viên dài khắc mép
for t_, s_ in ((ZZ, (np.abs(AX - 3.4) < .27) & (((ZZ > 11.8) & (ZZ < 40)) | ((ZZ < -11.8)))), (XX, (np.abs(AZ - 3.4) < .27) & (AX > 11.8))):
    san[s_] = kem_[s_]; b_ = np.where(t_ is ZZ, np.abs(AX - 3.4), np.abs(AZ - 3.4)); s2 = s_ & ((np.abs((t_ % 1.7) - .85) > .80) | (b_ > .235)); san[s2] *= .74; s3 = s_ & (b_ < .05) & (np.abs((t_ % 1.7) - .85) < .6); san[s3] = np.array((206., 128, 92))
# vòng hoa văn khảm quanh giếng: dải ảnh uốn theo cung, 4 lần lặp
HV_ = np.array(a9_('hoa_van').convert('RGB')).astype(float); Lh = lum(HV_); R0_, R1_ = 9.15, 11.8
iv = np.clip(((R1_ - RR) / (R1_ - R0_) * 64), 0, 63.9).astype(int); iu = ((GG / (2 * math.pi)) % 1 * 384 * 4).astype(int) % 384; s_ = (RR > R0_) & (RR < R1_); mk = np.clip((Lh[iv, iu] - 104) / 60, 0, 1) * s_
vien = (np.abs(RR - R0_) < .09) | (np.abs(RR - R1_) < .09) | (np.abs(RR - 8.55) < .10); mk = np.maximum(mk, vien * .95); s_ = (RR > R0_) & (RR < R1_); san[s_] *= .92; san = san * (1 - mk[..., None]) + kem_ * mk[..., None]
cat_ = np.clip((N(7, 2) * .6 + N(1.8, 2) * .3 - 1.15) * 1.8, 0, 1) * m_do * (RR > 12.4); cat_ = np.maximum(cat_, np.clip(1 - (25.9 + .5 * n1 - ZZ) / 1.6, 0, 1) * m_do * (ZZ > 20)); san = san * (1 - cat_[..., None] * .55) + CATV * k_[..., None] * cat_[..., None] * .55      # cát gió đưa vào phố
VC = np.zeros((H_, W_), bool)                                                                  # bóng sát chân tường, chân nhà
for a, b, c_, d in ((-41, -4, -21.4, -19), (4, 41, -21.4, -19), (-41, -38.4, -21, -4.4), (-41, -38.4, 4.4, 25), (38.4, 41, -21, -4.4), (38.4, 41, 4.4, 25), (-41, -4, 23.2, 25.6), (4, 41, 23.2, 25.6), (-36, -24, -19, -12), (QX0, QX1, QZB, QZF), (13.2, 17.2, -18.4, -13.4), (-38.2, -30.2, 13.6, 18.6),
                    (VX0, VX1, VZ0, VZ0 + .5), (VX0, VX1, VZ1 - .5, VZ1), (VX1 - .5, VX1, VZ0, VZ1), (VX0, VX0 + .5, VZ0, CV0), (VX0, VX0 + .5, CV1, VZ1)): VC |= (XX > a) & (XX < b) & (ZZ > c_) & (ZZ < d)
VC |= RR < RB2; san *= (1 - .34 * np.exp(-nd.distance_transform_edt(~VC) * U / .7))[..., None]
for x, z, r in ((-34.2, -9.6, 2.2), (-29.0, 15.8, 1.3)): san *= (1 - .30 * np.exp(-(((XX - x) / r) ** 2 + ((ZZ - z) / r / .7) ** 2)))[..., None]                       # muội than trước lò, trước bếp
s_ = ((XX - 2.6) / 2.4) ** 2 + ((ZZ - 8.4) / 1.0) ** 2 + .25 * n1 < 1; san[s_] *= .90                                                                                   # vệt nước rớt dưới bậc
nen = Image.fromarray(np.dstack([san.clip(0, 255), np.full((H_, W_), 255.)]).astype(np.uint8))
HAT = [Image.new('RGBA', (w, h), m_ + (255,)) for m_ in ((196, 150, 92), (248, 220, 164), (170, 122, 78)) for w, h in ((2, 1), (3, 2), (2, 2))]; LAV = [Image.new('RGBA', (w, h), m_ + (255,)) for m_ in ((244, 190, 50), (222, 150, 30), (252, 214, 96)) for w, h in ((3, 2), (2, 3), (2, 2))]
CAY = (32.4, 14.8)


def rai(n, f, H=HAT):
    for _ in range(n):
        X, Y = px(*f())
        if 4 < X < W_ - 8 and 4 < Y < H_ - 8: nen.paste(H[rng.integers(9)], (X, Y))


rai(900, lambda: (rng.uniform(-60, 60), rng.uniform(26, 50))); rai(500, lambda: (rng.uniform(-60, 60), rng.uniform(-50, -24))); rai(240, lambda: (rng.uniform(-37, 37), rng.uniform(-18, 23)))
rai(240, lambda: (CAY[0] - 1 + rng.normal(0, 3), CAY[1] + 2.4 + rng.normal(0, 2.2)), LAV); rai(260, lambda: (rng.uniform(-36, 36), rng.uniform(26.4, 34.6)), LAV); rai(46, lambda: (rng.uniform(-16, 14), rng.uniform(12, 23)), LAV)
nen.save(OUT + 'nen.png')

# ======================== hàm riêng ========================
def cot_son(m, x, z, y0, y1, r=.24):
    hop6(m, x - r, x + r, y0 + .34, y1, z + r, z - r, SON); hop6(m, x - r - .14, x + r + .14, y0, y0 + .34, z + r + .14, z - r - .14, DKB, DKN)
    for y in (y0 + .8, y1 - .8): hop6(m, x - r - .05, x + r + .05, y, y + .16, z + r + .05, z - r - .05, VANG)


LUA_ = CO.crop((round(CO.width * .5) - 15, 76, round(CO.width * .5) + 15, 112)); _a = np.array(LUA_).astype(int); _a[~((_a[..., 0] > 190) & (_a[..., 1] > 110)), 3] = 0; LUA_ = Image.fromarray(_a.astype(np.uint8)); LUA_ = LUA_.crop(LUA_.getbbox())


def bien_lua(m, x, y, z, w=2.0, h=1.15):
    hop6(m, x - w / 2, x + w / 2, y, y + h, z + .12, z - .04, SON_T)
    for a in ((x - w / 2 - .08, x + w / 2 + .08, y - .08, y + .06), (x - w / 2 - .08, x + w / 2 + .08, y + h - .06, y + h + .08), (x - w / 2 - .08, x - w / 2 + .06, y, y + h), (x + w / 2 - .06, x + w / 2 + .08, y, y + h)): hop6(m, *a, z + (.18 if a[1] - a[0] > .5 else .165), z - .04, VANG)
    dun_khoi(m, LUA_, .08, x, y + .1, z + .2, (h - .2) / (LUA_.height * U * DOC))


def dau_noc(m, y, zc, x=0.): tien(m, [(.32, y), (.38, y + .22), (.2, y + .36), (.3, y + .62), (.34, y + .8), (.12, y + 1.1), (0, y + 1.5)], VANG, 10, 46, x, zc)


def dia(m, r, y, tex, n=16, x=0., z=0.):                                                  # mặt tròn phẳng, vân trải thẳng nên không có đường nối
    w = round(2 * r / U) + 2; ax, ay = at.patch(lat2(tex, w, w)); q = [(r * math.sin(2 * math.pi * i / n), r * math.cos(2 * math.pi * i / n)) for i in range(n)]; uv = lambda p: (ax + w / 2 + p[0] / U, ay + w / 2 + p[1] / U)
    for i in range(0, n - 2, 2): t = [q[0], q[i + 1], q[i + 2], q[(i + 3) % n]]; _quad_dinh(m, [(x + p[0], y, z + p[1]) for p in t], [uv(p) for p in t], [(0, 1, 0)] * 4)


def tach(im, cao_min=16):                                                                 # tách từng món trong một ảnh, trái sang phải
    lb, _ = nd.label(nd.binary_dilation(np.array(im)[..., 3] > 0, iterations=1)); o = sorted((o for o in nd.find_objects(lb) if o[0].stop - o[0].start > cao_min and o[1].stop - o[1].start > 14), key=lambda o: o[1].start)
    return [(lambda t: t.crop(t.getbbox()))(im.crop((q[1].start, q[0].start, q[1].stop, q[0].stop))) for q in o]


def mai_vai(m, x0, x1, zb, yb, zf, yf, tex, vong, nhip_, diem=None, hd=.55, g=.10):
    """mái vải chữ nhật: mép sau (yb, zb), mép trước (yf, zf), võng giữa hai cột; diềm trước và hai bên"""
    C_, R_ = max(17, 8 * nhip_ + 1), 7; xs = np.linspace(x0, x1, C_); P_ = np.zeros((R_, C_, 3)); uv = np.zeros((R_, C_, 2)); L = math.hypot(yb - yf, zf - zb) / U; t2 = lat2(tex, (x1 - x0) / U + 2, tex.height); DV = (x1 - x0) / nhip_
    for r in range(R_):
        t = r / (R_ - 1); vo = np.abs(np.sin(math.pi * (xs - x0) / DV)); P_[r, :, 0] = xs; P_[r, :, 1] = yf + (yb - yf) * t - (.06 + vong * math.sin(math.pi * t)) * vo + .10 * (1 - vo); P_[r, :, 2] = zf + (zb - zf) * t; uv[r, :, 0] = (xs - x0) / U; uv[r, :, 1] = (t2.height - 1) * (1 - t)
    i0 = len(m.v); luoi(m, P_, t2, uv)
    if diem is not None:
        hh = diem.height * U * DOC * hd; e_ = P_[0]; u_ = 0
        for j, (a, b) in enumerate(zip(e_, e_[1:])):
            w = max(2, round((b[0] - a[0]) / U)); u_ = u_ if u_ + w < diem.width else 0; _qa(m, diem.crop((u_, 0, u_ + w, diem.height)), a - (0, hh, -.02), b - (0, hh, -.02), b + (0, .04, .02), a + (0, .04, .02), (0, 0, 1)); u_ += w
        for s_, c0 in ((-1, 0), (1, -1)): a, b = P_[0, c0], P_[-1, c0]; q = (a, b) if s_ > 0 else (b, a); _qa(m, lat2(diem, L, diem.height), q[0] - (0, hh, 0), q[1] - (0, hh, 0), q[1] + (0, .04, 0), q[0] + (0, .04, 0), (s_, 0, 0))
    vai_rung(m, i0, lambda p: g * (.5 + max(0, min(1, (p[2] - zb) / (zf - zb))))); return P_


def lan_can_go(m, a, b, y, z, k=.42):
    hop6(m, a, b, y + .86, y + .98, z + .1, z - .1, SON_N); hop6(m, a, b, y + .16, y + .26, z + .08, z - .08, SON_N)
    for x in np.arange(a + .2, b, k): hop6(m, x - .05, x + .05, y, y + .88, z + .05, z - .05, SON)


# ======================== giếng ========================
def san_tron(r, buoc=1.35):                                                                # mặt lát đá theo vòng
    q = round(r / U) + 2; u, v = np.meshgrid(np.arange(2 * q) - q + .5, np.arange(2 * q) - q + .5); R = np.hypot(u, v) * U; g = np.arctan2(v, u) / (2 * math.pi) % 1; r_ = np.random.default_rng(6); vg = np.floor(R / buoc).astype(int); sl = np.array([4, 8, 14, 20, 26, 32, 38])[np.clip(vg, 0, 6)]; o = np.floor(g * sl + .5 * (vg % 2)).astype(int)
    nz = np.kron(r_.standard_normal((q, q)), np.ones((2, 2))); a = np.array((230., 206, 168)) * (1 + r_.uniform(-.045, .045, (8, 60))[np.clip(vg, 0, 7), o % 60] + .014 * nz)[..., None]
    mach = (np.abs((R % buoc) - buoc / 2) > buoc / 2 - .035) | (np.abs(((g * sl + .5 * (vg % 2)) % 1) - .5) > .5 - .035 / np.maximum(.4, 2 * math.pi * R / sl)); a[mach] *= .80; a[(R > r - .30)] *= 1.05; a[(R > r - .36) & (R < r - .30)] *= .76
    return Image.fromarray(np.dstack([a.clip(0, 255), np.full(a.shape[:2], 255.)]).astype(np.uint8))


m = M(at); BC_ = gach(400, 8, (196, 160, 118), 8, 40, 8)
for r, y in ((RB2, 0), (RB, .3)): tien(m, [(r, y), (r, y + .3)], BC_, 40, 398); dia(m, r, y + .3, san_tron(r), 40)
APG, API, YG, HG = 2.5, 1.72, CAO, .95; VG_ = a9_('vach_gieng').crop((3, 3, 93, 61)).resize((50, 24), Image.LANCZOS); VG_ = toi(VG_, (1.36, 1.28, 1.24), .06); T8 = math.tan(math.pi / 8)
for i in range(8):                                                                         # thành giếng tám cạnh, mỗi cạnh một tấm khắc
    i0 = len(m.v); s1, s0 = APG * T8, API * T8; _qa(m, VG_, (-s1, YG + .16, APG), (s1, YG + .16, APG), (s1, YG + HG - .12, APG), (-s1, YG + HG - .12, APG), (0, 0, 1))
    for r, y0, y1 in ((APG + .14, YG, YG + .18), (APG + .10, YG + HG - .14, YG + HG)):
        s = r * T8; _qa(m, lat2(DKN, 2 * s / U, max(2, (y1 - y0) / U)), (-s, y0, r), (s, y0, r), (s, y1, r), (-s, y1, r), (0, 0, 1))
        rr = APG - .02 if y0 == YG else API; tx, ty = at.patch(lat2(DKN if y0 > YG else DKB, 2 * s / U + 1, 24)); w = 2 * s / U; ss = rr * T8
        _quad_dinh(m, [(-s, y1, r), (s, y1, r), (ss, y1, rr), (-ss, y1, rr)], [(tx, ty + 23), (tx + w, ty + 23), (tx + (s + ss) / U, ty + 1), (tx + (s - ss) / U, ty + 1)], [(0, 1, 0)] * 4)
    _qa(m, lat2(DKT, 2 * s0 / U, 20), (s0, YG + .1, API), (-s0, YG + .1, API), (-s0, YG + HG, API), (s0, YG + HG, API), (0, 0, -1)); xoay_m(m, 45 * i, 0, 0, i0)
CUNG = [(14, 72), (108, 166)]                                                               # hai máng nước cong phía nam (độ, đông = 0, nam = 90)
for a, b in CUNG:
    n = round((b - a) / 7.5); B = (b - a) / n
    for i in range(n):
        g = a + B * (i + .5)
        for r0, r1, h in ((5.24, 5.50, .32), (4.42, 4.68, .32)): i0 = len(m.v); w = r1 * math.radians(B) / 2 + .01; hop6(m, -w, w, CAO, CAO + h, r1, r0, DKB, DKN); xoay_m(m, 90 - g, 0, 0, i0)
    for g in (a, b): i0 = len(m.v); hop6(m, -.16, .16, CAO, CAO + .40, 5.56, 4.36, DKB, DKN); xoay_m(m, 90 - g, 0, 0, i0)
YT, IK = 2.42, len(m.v)                                                                     # trục quay; khung dựng dọc rồi xoay ngang
for z in (2.12, -2.12):                                                                     # hai khung cột đỡ trục, trước và sau
    for e in (-1, 1): hop6(m, e * 1.0 - .13, e * 1.0 + .13, YG + HG + .02, YT + 1.5, z + .13, z - .13, SON); hop6(m, e * 1.0 - .2, e * 1.0 + .2, YG + HG, YG + HG + .16, z + .2, z - .2, VANG); thanh(m, (e * .92, YT + .92, z), (e * .5, YT + 1.40, z), .12, .14, SON_N)
    hop6(m, -.92, .92, YT - .09, YT + .09, z + .09, z - .09, SON_N); hop6(m, -.17, .17, YT - .17, YT + .17, z + .13, z - .13, VANG); hop6(m, -1.42, 1.42, YT + 1.38, YT + 1.62, z + .17, z - .17, SON_N)
    for e in (-1, 1): hop6(m, e * 1.42 - .08, e * 1.42 + .08, YT + 1.32, YT + 1.70, z + .21, z - .21, VANG)
for e in (-1, 1): hop6(m, e * 1.0 - .1, e * 1.0 + .1, YT + 1.60, YT + 1.78, 2.5, -2.5, SON_N.rotate(90, expand=True))
xoay_m(m, -90, 0, 0, IK); MH['gieng'] = m
m = M(at); MX_, MZ_, MY_, MR_ = 2.62, 1.62, YT + 1.82, 1.02; dai_ = math.hypot(MZ_, MR_); NG_ = lat2(moc_mai.NGT, 2 * MX_ / U / 1.25, dai_ / U / 1.25 + 1)      # mái che giếng: hai dốc thẳng lợp ngói, không đầu đao (anh bảo lợp bình thường)
for s_ in (1, -1):
    n_ = (0, MZ_ / dai_, s_ * MR_ / dai_); a_, b_ = (-MX_, MX_) if s_ > 0 else (MX_, -MX_); _qa(m, NG_, (a_, MY_, s_ * MZ_), (b_, MY_, s_ * MZ_), (b_, MY_ + MR_, 0), (a_, MY_ + MR_, 0), n_)
    _qa(m, lat2(GO_X, 2 * MX_ / U, dai_ / U), (b_, MY_ - .12, s_ * MZ_), (a_, MY_ - .12, s_ * MZ_), (a_, MY_ + MR_ - .12, 0), (b_, MY_ + MR_ - .12, 0), (0, -n_[1], -n_[2]))
    _qa(m, lat2(GO_X, 2 * MX_ / U, 4), (a_, MY_ - .13, s_ * MZ_), (b_, MY_ - .13, s_ * MZ_), (b_, MY_ + .01, s_ * MZ_), (a_, MY_ + .01, s_ * MZ_), (0, 0, s_))
    for e in (-1, 1): thanh(m, (e * (MX_ + .03), MY_ - .05, s_ * (MZ_ + .02)), (e * (MX_ + .03), MY_ + MR_ - .03, 0), .10, .18, GO_X)
hop6(m, -MX_ - .08, MX_ + .08, MY_ + MR_ - .06, MY_ + MR_ + .12, .13, -.13, moc_mai.NOC)
for x in (-2.12, 2.12): hop6(m, x - .08, x + .08, YT + 1.6, MY_ + MR_ - .1, .08, -.08, GO_S)
MH['mai_gieng'] = m
m = M(at); ong(m, [(0, 0, z) for z in np.linspace(3.10, -2.3, 10)], [.10] * 10, GO_S, 8)      # trục, tang quấn dây, tay quay (gốc ở tâm trục, quay quanh z)
ong(m, [(0, 0, z) for z in np.linspace(.42, -.42, 4)], [.24] * 4, GO_X, 10)
for z in np.arange(-.26, .20, .12): tien_ = [(.27 * math.cos(a), .27 * math.sin(a), z + .12 * a / (2 * math.pi)) for a in np.linspace(0, 2 * math.pi, 11)]; ong(m, tien_, [.055] * 11, DAY, 5)
for z in (.44, -.44): i0 = len(m.v); tien(m, [(.30, -.05), (.32, 0), (.30, .05), (0, .055)], VANG, 12, 46); m.v[i0:] = [np.array((p[0], p[2], z + p[1])) for p in m.v[i0:]]; m.n[i0:] = [(n[0], n[2], n[1]) for n in m.n[i0:]]
hop6(m, -.07, .07, -.06, .33, 3.10, 2.98, GO_X, GO_X); ong(m, [(0, .27, z) for z in (3.0, 3.45, 3.92)], [.055] * 3, VANG, 6); MH['truc_quay'] = m
m = M(at); tien(m, [(.24, 0), (.29, .26), (.33, .52), (.28, .53), (.25, .16)], toi(VAN_D, (1.3, 1.24, 1.16)), 14, 90); dia(m, .25, .16, phang((74, 48, 34)), 14)       # gàu: gốc ở đáy gàu
for y, r in ((.06, .262), (.36, .312)): tien(m, [(r, y), (r + .015, y + .09)], CHI_S, 14, 60)
ong(m, [(.32, .46, 0), (.28, .60, 0), (.14, .68, 0), (0, .70, 0), (-.14, .68, 0), (-.28, .60, 0), (-.32, .46, 0)], [.035] * 7, CHI, 5); m.v = [np.asarray(p) * 1.35 for p in m.v]; MH['gau'] = m
m = M(at); dia(m, .275 * 1.35, .42 * 1.35, phang((84, 168, 190)), 14); MH['nuoc_gau'] = m              # nước trong gàu, script bật khi gàu đã múc đầy
m = M(at); hop6(m, -.035, .035, 0, 1, .035, -.035, DAY); MH['day_gau'] = m                   # dây dài 1, script kéo dãn
m = M(at); hop6(m, -1.35, 1.35, .62, .84, .45, -.45, DKN, DKN)
for e in (-1, 1): hop6(m, e * .95 - .2, e * .95 + .2, 0, .62, .36, -.36, DKB)
MH['ghe_da'] = m


def anh_nuoc(tep, r, f):                                                                    # ảnh mặt nước: alpha = độ nông cho nuoc_gieng.gdshader, 0 = bỏ
    q = round(r / U); u, v = np.meshgrid(np.arange(2 * q) - q + .5, np.arange(2 * q) - q + .5); d = f(np.hypot(u, v) * U, np.degrees(np.arctan2(v, u)) % 360); nong = np.clip(1 - d / .55, 0, 1); a = np.zeros((2 * q, 2 * q, 4)); a[..., :3] = np.array((46., 128, 158)) * (1 - nong[..., None]) + np.array((104., 188, 196)) * nong[..., None]; a[..., 3] = np.where(d > 0, (.42 + .52 * nong) * 255, 0)
    a[..., :3] *= (1 - .12 * np.exp(-np.clip(d, 0, 9) / .10))[..., None]; Image.fromarray(a.clip(0, 255).astype(np.uint8)).save(OUT + tep)


anh_nuoc('nuoc_gieng.png', 1.9, lambda R, g: 1.86 - R); anh_nuoc('nuoc_mang.png', 5.5, lambda R, g: np.where(((g > CUNG[0][0]) & (g < CUNG[0][1])) | ((g > CUNG[1][0]) & (g < CUNG[1][1])), np.minimum(R - 4.6, 5.32 - R) + .001, -1.))

# ======================== tường, cổng ========================
HB, HD_, HN = 4.3, 3.6, 1.15
m = M(at); tuong_do(m, -41., -4.4, -19., -21.4, HB); tuong_do(m, 4.4, 41., -19., -21.4, HB); MH['tuong_bac'] = m
m = M(at)
for x0, x1 in ((-41., -38.4), (38.4, 41.)): tuong_doc(m, x0, x1, -5.0, -21.4, HD_); tuong_doc(m, x0, x1, 25.6, 5.0, HD_)
MH['tuong_ben'] = m
m = M(at); tuong_do(m, -41., -5., 25.4, 23.4, HN, 1.7, .40); tuong_do(m, 5., 41., 25.4, 23.4, HN, 1.7, .40); MH['tuong_nam'] = m


def tru_kem(m, x, z, h, r=.95):
    hop6(m, x - r - .14, x + r + .14, 0, .6, z + r + .14, z - r - .14, DKT, DKB); hop6(m, x - r, x + r, .6, h, z + r, z - r, GKEM, DKB); hop6(m, x - r - .12, x + r + .12, h, h + .26, z + r + .12, z - r - .12, DKN); hop6(m, x - r - .03, x + r + .03, h * .62, h * .62 + .16, z + r + .03, z - r - .03, DKN); hop6(m, x - r * .6, x + r * .6, h + .26, h + .56, z + r * .6, z - r * .6, DKB, DKN)


m = M(at); [tru_kem(m, e * 4.9, -20.2, 5.0, 1.0) for e in (-1, 1)]; [tru_kem(m, -39.7, e * 4.9, 4.4, 1.1) for e in (-1, 1)]; [tru_kem(m, e * 4.95, 24.5, 3.9, .85) for e in (-1, 1)]; MH['tru_cong'] = m
CC_ = a9_('canh_cua'); CC_ = Image.fromarray(np.concatenate([np.array(CC_.crop((0, 30, 96, 114)))], 0)); CC_ = toi(CC_, (1.04, .96, .9))
for k, e in (('canh_cua_t', -1), ('canh_cua_p', 1)):                                        # hai cánh gỗ mở ra ngoài
    m = M(at); t = ImageOps.mirror(CC_) if e < 0 else CC_; dun_khoi(m, t, .22, e * 1.92, .08, .11, .92, sau=True)
    for y in (.7, 3.2): hop6(m, *sorted((e * .02, e * -.16)), y, y + .4, .16, -.16, CHI)
    xoay_m(m, -64 * e, e * 4.05, 25.5); MH[k] = m
# cổng đông: hai trụ gạch, xà sơn, mái ngói chạy dọc bắc nam
m = M(at)
for e in (-1, 1):
    a, b = sorted((e * 3.7, e * 5.7)); hop6(m, 38.0, 41.4, 0, 4.0, b, a, GACH, DKB); hop6(m, 37.86, 41.54, 0, .6, b + .14, a - .14, DKT, DKB); hop6(m, 37.88, 41.52, 3.92, 4.2, b + .12, a - .12, DKB, DKN)
    for x in (37.75, 41.65): cot_son(m, x, e * 3.95, 0, 4.75, .22); cot_son(m, x, e * 5.45, 0, 4.75, .2)
for x in (37.75, 41.65): hop6(m, x - .2, x + .2, 4.66, 5.0, 6.1, -6.1, SON_N.rotate(90, expand=True)); hop6(m, x - .12, x + .12, 4.12, 4.32, 3.5, -3.5, SON_N.rotate(90, expand=True))
for z in (-5.6, -2.8, 0, 2.8, 5.6): hop6(m, 37.3, 42.1, 4.76, 5.02, z + .13, z - .13, SON_T)
MH['cong_dong'] = m; m = M(at); YN = mai_lon(m, -7.3, 7.3, 0, 2.7, 5.1, 1.7, (2.2, 2.2), .75, kt=1.3); dau_noc(m, YN + .4, 0); xoay_m(m, 90, 39.7, 0); MH['mai_cong_dong'] = m

# ======================== lò rèn đao ========================
HR = 104 * U / .839; NHA_['ren'] = toi(a9_('mat_ren'), (1.04, 1.0, 1.02)); nha_dat('nha_ren', 12, 7, HR, 'ren')
m = M(at); LO_ = a9_('lo_ren'); _a = np.array(LO_); _lb, _q = nd.label(_a[..., 3] > 0); _a[_lb != np.bincount(_lb.ravel())[1:].argmax() + 1] = 0; LO_ = Image.fromarray(_a); LO_ = LO_.crop(LO_.getbbox()); LO_ = toi(LO_, (1.08, 1.0, .96)); TLO = .64; dun_khoi(m, LO_, 1.5, 0, 0, 0, TLO); HLO = LO_.height * U * DOC * TLO; hop6(m, -1.9, 1.9, 0, .22, .7, -1.5, DKT, DKB); MH['lo_ren'] = m
DR = tach(a9_('do_ren')); DM = tach(a9_('do_mi')); print('do ren', [t.size for t in DR], 'do mi', [t.size for t in DM])
m = M(at); mai_vai(m, -31.9, -24.4, -11.95, 5.0, -9.7, 4.5, VAI, .16, 2, DIEM, .42); MH['mai_ren'] = m
m = M(at)
for x in (-31.7, -28.15, -24.6): cot_son(m, x, -9.8, 0, 4.5, .14); thanh(m, (x, 4.46, -9.8), (x, 4.96, -11.9), .11, .12, SON)
hop6(m, -31.9, -24.4, 4.38, 4.5, -9.74, -9.9, SON_N); MH['cot_ren'] = m


def khoi_do(k, im, day, tl): m = M(at); dun_khoi(m, im, day, 0, 0, day / 2, tl, sau=True); MH[k] = m


for im, k, day, tl in ((DR[0], 'gia_nho', .14, .72), (DR[1], 'de', .16, .52), (DR[2], 'thung_toi', .2, .62), (DR[3], 'gia_dao2', .14, .74), (DR[4], 'sat_than', .18, .58)): khoi_do(k, im, day, tl)
DAO_ = tach(a8_('dai_dao'), 40); m = M(at)                                                   # giá đại đao trước tường bắc
for e in (-1, 1): hop6(m, e * 1.75 - .11, e * 1.75 + .11, 0, 2.3, .11, -.11, SON); hop6(m, e * 1.75 - .14, e * 1.75 + .14, 0, .14, .66, -.66, SON_T); hop6(m, e * 1.75 - .15, e * 1.75 + .15, 2.3, 2.44, .15, -.15, VANG)
for y in (.62, 1.86): hop6(m, -1.85, 1.85, y, y + .15, .07, -.07, SON_N)
hop6(m, -1.7, 1.7, .10, .22, .5, .1, GO_X, VAN_S)
for i, t in enumerate(DAO_): i0 = len(m.v); dun_khoi(m, t, .07, 0, 0, 0, .56); x = -1.2 + .8 * i; m.v[i0:] = [np.array((p[0] + x, .24 + p[1], .42 - .10 * p[1] + p[2])) for p in m.v[i0:]]
MH['gia_dao'] = m

# ======================== quán trọ hai tầng ========================
TD, TT = a9_('tro_duoi'), toi(a9_('tro_tren'), (1.10, 1.04, .98)); VUA_ = phang((222, 190, 138)); CS_ = .839; H1, H2 = 96 * U / CS_, 80 * U / CS_; Y1, ZU = 5.3, QZF - 1.5; Y2 = Y1 + H2; QXC = (QX0 + QX1) / 2
DENG = a9_('den_dong'); DENG = DENG.crop(DENG.getbbox()); m = M(at)
hop6(m, QX0, QX1, 0, Y1 - .1, QZF - .03, QZB, VUA_, DKB); _qa(m, TD, (QX0, 0, QZF), (QX1, 0, QZF), (QX1, H1, QZF), (QX0, H1, QZF), (0, 0, 1)); hop6(m, QX0 - .1, QX1 + .1, 0, .5, QZF - .1, QZB - .1, DKT, DKB)
for x in (QX0 + .12, QX1 - .12): cot_son(m, x, QZF + .12, 0, H1, .22)
for x in (QX0 + .1, QXC - 2.2, QXC + 3.4, QX1 - .1): cot_son(m, x, QZF + 1.35, 0, 4.4, .18)
hop6(m, QX0 - .3, QX1 + .3, 4.22, 4.44, QZF + 1.5, QZF + 1.2, SON_N)
hop6(m, QX0 - .1, QX1 + .1, Y1 - .12, Y1, QZF + .3, QZB, SON_N, VAN_S)                         # sàn ban công
hop6(m, QX0, QX1, Y1, Y2, ZU - .03, QZB + .4, VUA_, DKB); _qa(m, TT, (QX0, Y1, ZU), (QX1, Y1, ZU), (QX1, Y2, ZU), (QX0, Y2, ZU), (0, 0, 1))
for x in (QX0 + .02, QXC - 2.8, QXC + 2.8, QX1 - .02): cot_son(m, x, QZF + .02, Y1, Y2 + .3, .15)
hop6(m, QX0 - .3, QX1 + .3, Y2 + .12, Y2 + .4, QZF + .16, QZF - .14, SON_N)
for a, b in ((QX0 + .2, QXC - 3), (QXC - 2.6, QXC + 2.6), (QXC + 3, QX1 - .2)): lan_can_go(m, a, b, Y1, QZF + .06)
for x in (QX0, QX1): hop6(m, x - .08, x + .08, Y1 + .86, Y1 + .98, QZF, ZU, SON_N)
bien_lua(m, QXC, Y1 + .02, QZF + .26, 2.3, .92); MH['quan_tro'] = m
m = M(at); mai_lon(m, QX0 - 1.7, QX1 + 1.7, -15, 5.7, 4.62, 3.2, (3.4, 3.4), .55, .30, kt=1.3); YN = mai_lon(m, QX0 - 1.9, QX1 + 1.9, (ZU + QZB) / 2 + .1, 4.9, Y2 + .55, 3.3, (3.2, 3.2), 1.05, kt=1.35); dau_noc(m, YN + .4, (ZU + QZB) / 2 + .1, QXC); MH['mai_tro'] = m
m = M(at); [den_treo(m, x, 4.24, QZF + 1.62, .34, .1, .05, DENG) for x in (QX0 + 2.0, QX1 - 2.0)]; MH['den_tro'] = m
nha_dat('nha_phu', 4, 5, 4.4, 'so', None, (1.04, 1.0, .94), True)

# ======================== quán mì ========================
NHA_['bep'] = toi(a9_('mat_bep').crop((0, 4, 192, 100)), (1.24, 1.08, .92)); nha_dat('nha_bep', 8, 5, 96 * U / CS_, 'bep', None, (.98, .98, .96))
_v = np.array(a9_('vai_kem').crop((0, 0, 256, 66))).astype(float); _L = lum(_v); _L = np.clip(_L / np.median(_L), .5, 1.6); VKEM = Image.fromarray(np.dstack([(np.array((238., 216, 172)) * (.80 + .20 * _L)[..., None]).clip(0, 255), np.full(_L.shape, 255.)]).astype(np.uint8)); VKEM = Image.fromarray(np.concatenate([np.array(VKEM), np.array(VKEM)[::-1]], 0)).crop((0, 0, 256, 118))
_d = np.zeros((14, 240, 4), np.uint8); _x = np.arange(240); _rc = 8 + np.round(4 * np.abs(np.sin(_x * math.pi / 20))).astype(int)                                     # diềm vải kem viền chỉ đỏ
for r in range(14): _d[r] = np.where((r < _rc)[:, None], np.array((226, 200, 154, 255) if r != 3 else (188, 66, 52, 255)), 0); _d[r][(r == _rc - 1)] = (178, 142, 100, 255)
DKEM = Image.fromarray(_d); MX0, MX1, MZ0, MZ1 = -29.9, -18.4, 11.4, 15.7
m = M(at); mai_vai(m, MX0 - .2, MX1 + .2, MZ0 - .1, 4.95, MZ1 + .1, 4.62, VKEM, .28, 3, DKEM, .8, .12); MH['mai_mi'] = m; m = M(at)
for x in np.linspace(MX0, MX1, 4):
    for z, y in ((MZ0, 4.84), (MZ1, 4.5)): hop6(m, x - .11, x + .11, 0, y, z + .11, z - .11, GO_S); hop6(m, x - .2, x + .2, 0, .24, z + .2, z - .2, DKB)
for z, y in ((MZ0, 4.50), (MZ1, 4.16)): hop6(m, MX0 - .2, MX1 + .2, y, y + .13, z + .08, z - .08, GO_X)
MH['cot_mi'] = m
m = M(at); BX0, BX1, BZ = -26.6, -20.2, 15.0; hop6(m, BX0, BX1, 1.08, 1.24, BZ + .62, BZ - .62, GO_X, VAN_S); hop6(m, BX0 + .1, BX1 - .1, .16, 1.08, BZ + .46, BZ - .46, VAN_N)                 # quầy cán mì
for x in np.linspace(BX0 + .1, BX1 - .1, 5): hop6(m, x - .09, x + .09, 0, 1.1, BZ + .54, BZ - .54, GO_S)
KHAY, BAT, CHONG = DM[-3], DM[-2], DM[-1]
for im, x, z, tl, day in ((KHAY, -25.6, BZ + .30, .50, .10), (CHONG, -23.6, BZ + .1, .34, .14), (CHONG, -22.9, BZ + .22, .28, .12), (BAT, -21.4, BZ + .34, .36, .08)): dun_khoi(m, im, day, x, 1.24, z, tl, sau=True)
MH['quay_mi'] = m; khoi_do('noi_mi', DM[0], .22, .60)
m = M(at); hop6(m, -1.5, 1.5, 1.02, 1.18, .62, -.62, GO_X, VAN_S)
for e in (-1, 1):
    for z in (-.46, .46): hop6(m, e * 1.28 - .1, e * 1.28 + .1, 0, 1.02, z + .1, z - .1, GO_S)
for x, z in ((-.7, .1), (.75, -.12)): dun_khoi(m, BAT, .08, x, 1.18, z, .34, sau=True)
MH['ban_an'] = m; m = M(at); hop6(m, -1.2, 1.2, .56, .70, .32, -.32, GO_X, VAN_S)
for s in (-1, 1): hop6(m, s * .92 - .1, s * .92 + .1, 0, .56, .26, -.26, GO_S)
MH['ghe'] = m

# ======================== vườn nho ========================
m = M(at)
for a in ((VX0, VX1, VZ0 + .5, VZ0), (VX0, VX1, VZ1, VZ1 - .5), (VX0, VX0 + .5, CV0, VZ0 + .5), (VX0, VX0 + .5, VZ1 - .5, CV1), (VX1 - .5, VX1, VZ1 - .5, VZ0 + .5)):
    hop6(m, a[0], a[1], 0, .86, a[2], a[3], GACH, DKB); hop6(m, a[0] - .08, a[1] + .08, .84 if a[1] - a[0] > 2 else .83, 1.04 if a[1] - a[0] > 2 else 1.02, a[2] + .08, a[3] - .08, DKB, DKN)
for z in (CV0, CV1): tru_kem(m, VX0 + .25, z, 1.5, .42)
MH['tuong_vuon'] = m
PX0, PX1, PZ0, PZ1, PY = 20.2, 28.6, 12.4, 18.0, 3.7; m = M(at)
for x in np.linspace(PX0, PX1, 3):
    for z in (PZ0, PZ1): hop6(m, x - .13, x + .13, 0, PY, z + .13, z - .13, GO_S); hop6(m, x - .24, x + .24, 0, .26, z + .24, z - .24, DKB)
for z in (PZ0, PZ1): hop6(m, PX0 - .5, PX1 + .5, PY - .02, PY + .18, z + .1, z - .1, GO_X)
for x in np.linspace(PX0, PX1, 7): hop6(m, x - .07, x + .07, PY + .16, PY + .28, PZ1 + .4, PZ0 - .4, GO_S)
r_ = np.random.default_rng(4)
for x, z, q in ((PX0, PZ1, .4), (PX1, PZ1, 2.4), (PX0, PZ0, 5.), (PX1, PZ0, 3.6)): ong(m, [(x + .24 * math.cos(q + y * 2.1), y, z + .24 * math.sin(q + y * 2.1)) for y in np.linspace(0, PY + .2, 16)], np.linspace(.13, .07, 16), VO_N, 6)      # thân nho quấn cột
MH['gian_go'] = m; m = M(at); TAN = toi(a9_('tan_nho').crop((8, 8, 248, 184)), (1.10, .98, .70)); TAN = Image.fromarray(np.concatenate([np.concatenate([np.array(TAN), np.array(ImageOps.mirror(TAN))], 1), np.concatenate([np.array(ImageOps.mirror(TAN)), np.array(TAN)], 1)], 0)); TAN = TAN.resize((TAN.width // 2, TAN.height // 2), Image.LANCZOS); _a = np.array(TAN); _a[..., 3] = np.where(_a[..., 3] > 120, 255, 0); TAN = Image.fromarray(_a); NHO = a9_('nho').crop((2, 0, 254, 80)); NHO = toi(NHO, (1.06, 1.02, .96))
def tan_(im, y, kx=0.):                                                                      # thảm lá nằm trên giàn, hơi gợn
    C_, R_ = 11, 8; P_ = np.zeros((R_, C_, 3)); uv = np.zeros((R_, C_, 2)); W, H = im.size
    for i, v in enumerate(np.linspace(0, 1, R_)):
        for j, u in enumerate(np.linspace(0, 1, C_)): P_[i, j] = (PX0 - .75 + (PX1 - PX0 + 1.5) * u + kx, y + .12 * math.sin(u * 9 + v * 5) + .08 * math.sin(v * 11), PZ1 + .75 - (PZ1 - PZ0 + 1.5) * v); uv[i, j] = (.5 + u * (W - 1), H - .5 - v * (H - 1))
    luoi(m, P_, im, uv)
tan_(TAN, PY + .52); tan_(ImageOps.mirror(ImageOps.flip(toi(TAN, (.72, .78, .74)))), PY + .30, .1); tl = .52; hh = NHO.height * U * DOC * tl
for x0, x1, z, lat_ in ((PX0 - .7, PX1 + .7, PZ1 + .5, 0), (PX0 - .7, PX1 + .7, PZ1 - 1.6, 60), (PX0 - .7, PX1 + .7, PZ0 + 1.4, 130)):                  # rèm chùm nho
    x = x0; k = lat_
    while x < x1 - .3: w = min(x1 - x, 252 * U * tl - (k % 252) * U * tl); t = NHO.crop((round((k % 252)), 0, round((k % 252) + w / U / tl), 80)); _qa(m, t, (x, PY + .5 - hh, z), (x + w, PY + .5 - hh, z), (x + w, PY + .5, z), (x, PY + .5, z), (0, 0, 1)); x += w; k = 0
vai_rung(m, 0, lambda p: .10, 0); MH['tan_nho'] = m

# ======================== đồ đạc ========================
def cot_den(k, s):
    m = M(at); hop6(m, -.42, .42, 0, .3, .42, -.42, DKT, DKB); hop6(m, -.28, .28, .3, .52, .28, -.28, DKB, DKN); hop6(m, -.11, .11, .52, 4.5, .11, -.11, SON); tien(m, [(.14, 4.5), (.2, 4.64), (.08, 4.78), (.14, 4.92), (0, 5.2)], VANG, 8, 40)      # cột đèn đồng
    hop6(m, *sorted((-.10 * s, 1.15 * s)), 4.06, 4.22, .08, -.08, SON_N); thanh(m, (0, 3.5, 0), (.62 * s, 4.08, 0), .10, .12, SON); hop6(m, *sorted((1.08 * s, 1.24 * s)), 4.0, 4.28, .11, -.11, VANG); den_treo(m, .86 * s, 4.04, 0, .40, .08, .06, DENG); MH[k] = m


cot_den('cot_den', 1); cot_den('cot_den_t', -1)
m = M(at); tien(m, [(.40, 0), (.36, .1), (.33, .5), (.42, .58), (.42, .68), (.40, .69)], VAN_D, 14, 90); dia(m, .41, .69, VAN_S, 14); MH['don'] = m
m = M(at)
for a in ((-1.1, 1.1, .85, .6), (-1.1, 1.1, -.6, -.85), (-1.1, -.85, .6, -.6), (.85, 1.1, .6, -.6)): hop6(m, a[0], a[1], 0, .52, a[2], a[3], GKEM, DKN)
hop6(m, -.86, .86, .1, .40, .62, -.62, DAT_T); MH['bon_vuong'] = m
cot_co_lua('cot_co', 5.6, .40); khoi('vo_to', VO_N_[0], 16, 4, .78); khoi('vo_chong', VO_N_[1], 14, 4, .72); khoi('xo', VO_N_[2], 14, 4, .60)
khoi('co_kho', CAYN[1], 10, 4, 1.25, .3); khoi('co_kho_n', CAYN[2], 8, 3, 1.15, .3); khoi('da_do', CAYN[5], 10, 4, 1.35); khoi('da_do_n', CAYN[7], 8, 3, 1.3)
nha_dat('nha_a', 10.6, 6, 4.9, 'du', (2.2, 5.2, 4.4, 3.4), gian=True); nha_dat('nha_b', 6.8, 6, 6.0, 'cua', None, (.94, .9, .92)); nha_dat('nha_c', 8.4, 5.6, 5.0, 'du', (-1.6, 4.4, 4.2, 3.6), (1.08, 1.04, .98)); nha_dat('nha_d', 5.4, 5.4, 7.0, 'so', None, (1.0, .86, .8), True)

exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hoa_pho_da_do_dat.py'), encoding='utf8').read())      # phần đặt vật, người, cổng
