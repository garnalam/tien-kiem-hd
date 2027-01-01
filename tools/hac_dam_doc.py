"""Bản đồ Hắc Vực 10 - Đầm Độc, MAP CÓ QUÁI (ảnh chốt gen_ai/ban_do/hac_vuc/y_tuong/dam_doc_chot.png,
   bố cục duyệt 24/12/2026: gen_ai/ban_do/hac_vuc/dam_doc/ban_phac_bo_cuc.png). Đồ nghề: tools/hac_chung.py.
   py -X utf8 tools/hac_dam_doc.py <thu-muc-project>   ->  canh/hac_vuc/dam_doc/     (GIU_NEN=1: khỏi vẽ lại mặt đất)
   Bốn bãi đất khô nối nhau bằng ba cầu ván trên cọc; nước độc không lội được. Góc tây bắc là vách núi phía Kim, tuyết tan chảy thành thác xuống đầm.
   Bờ đông có nhà sàn mái sậy, giàn phơi sậy: chỗ yên. Bờ tây: rắn nước. Bờ nam: Thiềm Yêu, Thiềm Vương.
   Đông: Trại Lưu Đày. Tây: Cầu Vong Hồn, nam: Làng Bỏ Hoang (chưa có, khóa)."""
from hac_chung import *
from ban_do import _qa, _quad_dinh, Atlas
from khoi_go import cong_muot
import tho_chung, moc_chung, moc_mai, hac_chung, time, sys, re
T0 = time.time(); moc = lambda t: print(f'{time.time() - T0:5.1f}s', t, flush=True)
OUT = G + '/canh/hac_vuc/dam_doc/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/hac_vuc/dam_doc/'
AIN = G + '/gen_ai/ban_do/hac_vuc/trai_luu_day/ai/'; aN = lambda k: Image.open(AIN + k + '.png').convert('RGBA'); AID = G + '/gen_ai/ban_do/hac_vuc/dam_doc/ai/'; aD = lambda k: Image.open(AID + k + '.png').convert('RGBA')
rng = np.random.default_rng(1010); moc_chung.rng = rng; at3 = Atlas(4096); here = os.path.dirname(os.path.abspath(__file__))
class _A1: n = 1.
def lay_ma(tep, dau, cuoi=None, doi=()):                                                     # mượn nguyên một đoạn mã của map đã duyệt
    t = open(os.path.join(here, tep), encoding='utf8').read(); i = t.index(dau); j = t.index(cuoi, i) if cuoi else len(t); t = t[i:j]
    for a, b in doi: assert a in t, a; t = t.replace(a, b)
    exec(compile(t, tep, 'exec'), globals())
chay = lambda t: exec(compile(open(os.path.join(here, t), encoding='utf8').read(), t, 'exec'), globals())
sm = lambda t: (lambda q: q * q * (3 - 2 * q))(np.clip(t, 0, 1)); nac = lambda v, n=5: np.round(np.clip(v, 0, 1) * n) / n
trong, cach = tho_chung.trong, tho_chung.cach

# ======================== bố cục ========================
BX0, BZ0, W0, D0 = -72., -56., 144., 112.; YN = -.42                                         # mặt đất: góc tây bắc, rộng, sâu; mặt nước
kin = lambda ds: [tuple(p) for p in cong_muot(list(ds) + [ds[0]], .8)][:-1]
BO = dict(                                                                                   # bốn bãi đất khô (đi được)
    tay=kin([(-72, -24), (-47, -24), (-42, -19.6), (-35, -17.4), (-27, -15.4), (-22.6, -9), (-23, -2.6), (-28, 3), (-38, 3.8), (-48, 4.6), (-72, 6)]),
    giua=kin([(-14, -5), (-5, -9), (6, -8), (13, -3.6), (13.4, 4), (7, 10.6), (-3, 12), (-11, 8.6), (-15, 1.6)]),
    dong=kin([(8.6, -16), (15, -22), (24, -24), (34, -24.6), (44, -23), (72, -24), (72, 5), (48, 4), (38, 4.8), (28, 3.6), (25.4, -5), (17, -8.4), (10, -10.6)]),
    nam=kin([(-14, 21), (-5, 18.6), (8, 19.4), (18, 22), (27, 27), (27.6, 34), (22, 39), (9, 41), (8, 56), (-8, 56), (-9, 41), (-13.4, 36), (-16.6, 27)]))
DA_ = dict(                                                                                  # nền đá: vách tây bắc, rìa bắc, hai góc nam
    vach=[(-72, -56), (-8, -56), (-10.6, -40), (-16, -33), (-24, -28.4), (-33, -25.4), (-44, -24.2), (-72, -23)],
    bac=[(-9, -56), (72, -56), (72, -43), (44, -44.6), (16, -46), (-9.6, -47)],
    tn=[(-72, 29), (-54, 30.6), (-42, 35), (-35, 44), (-33.6, 56), (-72, 56)], dn=[(72, 28), (55, 30.4), (43, 35.6), (36.6, 45), (35, 56), (72, 56)])
CAU = [(-24.8, -3.2, -12.4, 1.8, 'x'), (11.6, -3.0, 28.6, 2.4, 'x'), (-1.8, 9.4, 4.2, 20.6, 'z')]      # cầu ván: x0, z0, x1, z1, trục
YC_ = .24                                                                                    # mặt ván
LOI = [[(-72, -9), (-48, -8), (-36, -8), (-25, -1), (-12, -.6), (0, 1), (12, -.2), (28, -.2), (37, -6), (44, -8.4), (72, -8.4)], [(0, 1), (1.2, 10), (1.2, 20), (1.2, 36), (0, 56)], [(37, -6), (31, -13), (24.6, -19.6)], [(31, -13), (39, -17.4)]]
NHA = (23.5, -26.8); PHOI = (39.6, -20.6); SAO = [(-15.4, -25.6), (-10.6, -22.4), (-3, -25.2), (3, -20.4)]; THUYEN = (-29.4, 15.6)
LIEU = [('lieu', -41, 21.4), ('lieu_n', 10.6, -27.6), ('lieu_n2', 45.6, -29.6), ('lieu2', 39.4, 23.6), ('lieu_n', -45.6, -28.4), ('lieu2', -6, 44), ('lieu_n2', 52, 12)]
THAC_A, THAC_C = (-33., -29.9), (-22.5, -29.4); YA, YL, YC2 = 7.42, 3.42, 6.22                # thác lớn hai tầng (đỉnh, thềm), thác nhỏ
RAOX, CZ = 44.4, -8.4                                                                        # rào cọc và cổng gỗ của Trại Lưu Đày nhìn từ phía ngoài
RAN = [(-39, -12), (-31, -5), (-41, -2.6), (-32.6, -12.6)] + [(-27.5, -9), (-36, -8), (-35.5, -0.5), (-28, -13)]; THIEM = [(-9, 23.4), (-3, 28.4), (4.4, 24), (7.4, 30), (-7, 32)] + [(12.5, 25.5), (13, 34.5), (-12.5, 28), (22.5, 26.5)]; VUONG = (20.4, 30.)
def gan_d(X, Z, ds):
    d = np.full(np.shape(X), 999., np.float32)
    for (a, b), (c_, e) in zip(ds, ds[1:]): vx, vz = c_ - a, e - b; t = np.clip(((X - a) * vx + (Z - b) * vz) / (vx * vx + vz * vz), 0, 1); d = np.minimum(d, np.hypot(X - a - t * vx, Z - b - t * vz))
    return d

# ======================== đất hay nước (0.25 một ô): SD dương là đất, âm là nước ========================
BS = .25; bh, bw = round(D0 / BS), round(W0 / BS); by, bx = np.mgrid[0:bh, 0:bw]; bx, bz = ((bx + .5) * BS + BX0).astype(np.float32), ((by + .5) * BS + BZ0).astype(np.float32)
def to(ps):
    im = Image.new('L', (bw, bh)); ImageDraw.Draw(im).polygon([((x - BX0) / BS - .5, (z - BZ0) / BS - .5) for x, z in ps], fill=255); return np.array(im) > 0
DAT_M = np.zeros((bh, bw), bool); DA_M = np.zeros((bh, bw), bool)
for p in BO.values(): DAT_M |= to(p)
for p in DA_.values(): DA_M |= to(p)
_m = DAT_M | DA_M; SD = ((nd.distance_transform_edt(_m) - nd.distance_transform_edt(~_m)) * BS).astype(np.float32); SD += .22 * np.sin(bx * .9 + 1.3 * np.sin(bz * .7)) * np.sin(bz * 1.1 + bx * .3) * (np.abs(SD) < 2)
SDA = ((nd.distance_transform_edt(DA_M) - nd.distance_transform_edt(~DA_M)) * BS).astype(np.float32)      # dương: trong nền đá
CAO_ = np.where(SD < 0, -1.3 * sm(-SD / 1.1), 0).astype(np.float32)
def tra(A, x, z): u, v = np.clip((np.asarray(z) - BZ0) / BS - .5, 0, bh - 1), np.clip((np.asarray(x) - BX0) / BS - .5, 0, bw - 1); return nd.map_coordinates(A, [np.atleast_1d(u), np.atleast_1d(v)], order=1)
sd_ = lambda x, z: float(tra(SD, x, z)[0]); sda_ = lambda x, z: float(tra(SDA, x, z)[0])
def bai(x, z): return next((k for k, p in BO.items() if trong(p, x, z)), None)               # đang đứng trên bãi nào
moc('dia hinh')

# ======================== mặt đất ========================
H_, W_ = round(D0 / U), round(W0 / U)
def ve_nen():
    yy, xx = np.mgrid[0:H_, 0:W_].astype(np.float32); X, Z = (xx + .5) * U + BX0, (yy + .5) * U + BZ0; del xx, yy; pz = lambda A, o=1: nd.zoom(A.astype(np.float32), (H_ / bh, W_ / bw), order=o, grid_mode=True, mode='nearest')[:H_, :W_]
    a, n0, n1 = dat_tro(X, Z, 46); a = a.astype(np.float32); n0, n1 = n0.astype(np.float32), n1.astype(np.float32); L = lum(a); L = (L / L.mean())[..., None].astype(np.float32); sd = pz(SD); sda = pz(SDA); moc('nen: dat tro')
    r = np.kron(np.random.default_rng(6).random((H_ // 2 + 1, W_ // 2 + 1)).astype(np.float32), np.ones((2, 2), np.float32))[:H_, :W_]
    dat = L ** .85 * np.array((150., 134, 152), np.float32); dat *= (1 - .07 * (n0 > .6) + .05 * (n1 > .9))[..., None]
    q = (r > .985); dat[q] *= 1.15; q2 = np.roll(q, 2, 0); dat[q2] *= .86                                                   # gốc cỏ khô lấm tấm
    dl = pz(np.minimum.reduce([gan_d(bx, bz, p) for p in LOI])); e = 1.25 - dl + .5 * np.round(n1 * 2) / 2 + .25 * n0; m2 = nac(e / .7, 4)[..., None]; dg = L ** .7 * np.array((172., 156, 170), np.float32); a = dat * (1 - m2) + dg * m2      # lối mòn giẫm nhẵn, sáng hơn
    # cửa đông: đất đổi dần sang màu đất trong Trại Lưu Đày, đường có hai vệt bánh xe kéo như bên trại (hai map liền nhau)
    kt = nac((X - 33 + 2.5 * n1) / 11, 6)[..., None]; dz_ = np.abs(Z + 8.4 + (X < 48) * 0); vet = nac(np.exp(-((np.abs(dz_ - 1.35) + .22 * n1) / .30) ** 2), 4) * (dz_ < 3) * np.clip((X - 37) / 5, 0, 1)
    dt_ = L ** .85 * np.array((148., 127, 140), np.float32) * (1 - .08 * (n0 > .6) + .06 * (n1 > .9))[..., None]; dgt = L ** .7 * np.array((196., 174, 172), np.float32) * (1 - .11 * vet)[..., None]; a = a * (1 - kt) + (dt_ * (1 - m2) + dgt * m2) * kt
    am = nac((1.9 - sd + .5 * n1) / 1.9, 4)[..., None]; a *= 1 - .24 * am                                                    # đất gần nước ẩm sẫm
    # đá kè mép bờ: viên to nhỏ, ngấm nước
    P = tho_chung.phien(X[0], Z[:, 0], 77, (.40, .66), (.5, .95), (.05, .11), .05); so_ = (P[0] > 0) & (P[5][..., 1] < np.clip(1.3 - np.abs(sd - .2) / .62, 0, 1)); DAM = np.array([(120., 108, 132), (104., 94, 118), (136., 124, 146), (92., 84, 108), (126., 110, 128)], np.float32)
    sm_ = DAM[(P[5][..., 0] * 5).astype(int) % 5] * (.90 + .2 * P[5][..., 2])[..., None]; sm_[P[2] > 0] *= .84; sm_[P[2] < 0] *= 1.10; sm_ *= np.clip(.86 + sd * .4, .7, 1.05)[..., None]; k = np.roll(so_, (2, 1), (0, 1)) & ~so_ & (sd > -.3); a[k] *= .74; a[so_] = sm_[so_]; del P
    # đáy đầm: bùn xám tím, càng sâu càng tối; rễ sậy mục lấm tấm
    bun = np.array((84., 82, 104), np.float32) * (1 + .10 * np.round(n1) + .06 * np.round(n0))[..., None]; bun[r < .02] *= .8; k2 = np.clip(-sd / 1.6, 0, 1)[..., None]; bun = bun * (1 - .5 * k2); k = (sd < -.02) & ~so_; a[k] = bun[k]
    # nền đá dưới chân vách: xám tím sẫm
    k3 = nac((sda + .3 * n1) / .8, 3)[..., None]; a = a * (1 - k3) + L * np.array((92., 80, 108), np.float32) * k3
    x0, z0 = NHA; a = bong_(a, X, Z, x0 - 5.4, x0 + 5.4, z0 - 3.2, z0 + 3.6, .34, 1.0); a = bong_(a, X, Z, PHOI[0] - 3.4, PHOI[0] + 3.4, PHOI[1] - .4, PHOI[1] + 1.2, .3, .6)
    for x0, z0, x1, z1, t in CAU: a = bong_(a, X, Z, x0, x1, z0 + .5, z1 + .6, .30, .5)
    a *= (1 - .5 * nac((np.maximum(np.abs(X) - 52, 0) + np.maximum(np.abs(Z) - 40, 0)) / 16, 24))[..., None]
    Image.fromarray(a.clip(0, 255).astype(np.uint8)).save(OUT + 'nen.png', compress_level=3); moc('nen')
if not (os.environ.get('GIU_NEN') and os.path.exists(OUT + 'nen.png')): ve_nen()

# ======================== lưới mặt đất: ô phẳng gộp to, mép nước chia nhỏ 0.5 ========================
mb = M(_A1()); bu = .5; K8 = 4; nx_, nz_ = round(W0 / bu), round(D0 / bu); gx, gz = BX0 + np.arange(nx_ + 1) * bu, BZ0 + np.arange(nz_ + 1) * bu; GX, GZ = np.meshgrid(gx, gz); uv_ = lambda x, z: ((x - BX0) / W0, (z - BZ0) / D0)
YC = nd.map_coordinates(CAO_, [np.clip((GZ - BZ0) / BS - .5, 0, bh - 1), np.clip((GX - BX0) / BS - .5, 0, bw - 1)], order=1); YC[np.abs(YC) < .012] = 0; YC[YC < -1.288] = -1.3
def phap(x, z): e = .35; g_ = lambda a, b: tra(CAO_, a, b); n = np.stack([-(g_(x + e, z) - g_(x - e, z)) / (2 * e), np.ones(x.size), -(g_(x, z + e) - g_(x, z - e)) / (2 * e)], -1); return n / np.linalg.norm(n, axis=1, keepdims=True)
NN_ = phap(GX.ravel(), GZ.ravel()).reshape(*GX.shape, 3)
def dinh(c): i, j = c; mb.v.append(np.array((GX[c], YC[c], GZ[c]))); mb.t.append(uv_(GX[c], GZ[c])); mb.n.append(tuple(NN_[c]))
lay_ma('tho_dong_co_do.py', 'TI, TJ = nz_ // K8', "MH['mat_co'] = mb", doi=[('not YC[i * K8:(i + 1) * K8 + 1, j * K8:(j + 1) * K8 + 1].any() and (i + 1) * K8 * bu + BZ0 <= 28', 'np.ptp(YC[i * K8:(i + 1) * K8 + 1, j * K8:(j + 1) * K8 + 1]) < 1e-4')])
MH['mat_san'] = mb; moc(f'mat dat {len(mb.v) // 3} tam giac')
m = M(_A1()); O_ = 2.; no_, mo_ = round(D0 / O_), round(W0 / O_); k_ = round(O_ / BS); CO_N = (SD < .5).reshape(no_, k_, mo_, k_).any((1, 3))        # mặt nước chỉ trải ở ô có nước: đỡ tô dưới đất
for i in range(no_):
    j = 0
    while j < mo_:
        if not CO_N[i, j]: j += 1; continue
        j1 = j
        while j1 < mo_ and CO_N[i, j1]: j1 += 1
        x0, x1, z0, z1 = BX0 + j * O_, BX0 + j1 * O_, BZ0 + i * O_, BZ0 + (i + 1) * O_; _quad_dinh(m, [(x0, YN, z1), (x1, YN, z1), (x1, YN, z0), (x0, YN, z0)], [(0, 1), (1, 1), (1, 0), (0, 0)], [(0, 1, 0)] * 4); j = j1
MH['mat_nuoc'] = m
chay('hac_dam_doc_do.py')
os.environ.get('CHI_DO') or chay('hac_dam_doc_dat.py')
