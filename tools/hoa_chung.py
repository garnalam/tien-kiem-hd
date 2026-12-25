"""Đồ nghề dùng chung cho bản đồ vùng Hỏa (sa mạc đường tơ lụa): tường gạch đỏ, đá kem, ngói đỏ viền vàng, cờ lửa, chậu lửa đồng,
   nhà đất mái bằng, cây hồ dương lá vàng, liễu đỏ, vò nước. Dùng: from hoa_chung import *  (sys.argv[1] = thư mục project)."""
from thuy_chung import *
import moc_mai, moc_chung
from ban_do import _qa, _quad_dinh
from PIL import ImageDraw

AI8 = G + '/gen_ai/ban_do/hoa/dau_truong/ai/'; a8 = lambda k: anh(k, AI8); a8_ = lambda k: Image.open(AI8 + k + '.png').convert('RGBA')
def mau_lai(im, mau, sang=110., cao=1.15, them=60):                                  # giữ sáng tối của ảnh, đổi sang một màu
    a = np.array(im.convert('RGBA')).astype(float); L = lum(a) / sang; a[..., :3] = np.dstack([L * c_ for c_ in mau]) + np.clip(L - cao, 0, 1)[..., None] * them; return Image.fromarray(a.clip(0, 255).astype(np.uint8))

# ======================== chất liệu ========================
moc_mai.NGT = mau_lai(moc_mai.NGT, (196, 62, 50)); moc_mai.NOC = mau_lai(moc_mai.NOC, (150, 46, 44)); moc_mai.NOC_N = moc_mai.NOC.rotate(90, expand=True); NGDO = moc_mai.NGT
SON = mau_lai(GO_S, (186, 58, 46), 100.); SON_N = SON.rotate(90, expand=True); SON_T = mau_lai(GO_T, (150, 44, 38), 74.)
DKB, DKN, DKT = phang((212, 182, 138)), phang((228, 204, 162)), phang((166, 132, 98))      # đá kem: thân, mặt sáng, chân tối
DAT, DAT_S, DAT_T = phang((206, 152, 98)), phang((224, 178, 122)), phang((166, 112, 74))    # đất trát tường, mái đất
CHI = phang((74, 72, 82)); CHI_S = phang((118, 116, 126)); DODEN = phang((52, 40, 44))
VANG = DONG
_a = np.array(a8_('tuong')).astype(float); _L = lum(_a); _L = np.clip(_L / np.percentile(_L, 75), .32, 1.7); _L = .42 + .58 * _L ** .75
GACH = Image.fromarray(np.dstack([(np.array((178., 88, 66)) * _L[..., None] + np.clip(1 - _L, 0, 1)[..., None] * np.array((4, -6, 14))).clip(0, 255), np.full(_L.shape, 255.)]).astype(np.uint8)); GACH = GACH.crop((0, 1, 256, 96))
GKEM = gach(400, 60, (222., 194, 154), 15, 34, 9)                                    # đá kem xếp hàng
_v = a8_('vai_mai'); VAI = _v.crop((0, 4, 256, 46)); _d = np.array(_v.crop((0, 46, 256, 84))); _d[(lum(_d.astype(float)) < 34) & (np.arange(38)[:, None] > 20)] = 0; DIEM = Image.fromarray(_d)
CO = a8('co_lua'); _b = np.array(CO); CO_V = CO.crop((round(CO.width * .13), 8, round(CO.width * .87), CO.height)); CO_V = CO_V.crop(CO_V.getbbox())

# ======================== hàm dựng ========================
def tuong_do(m, x0, x1, z0, z1, h, cham=1.7, rang=.75, truoc=True, sau=True):
    """tường thành gạch đỏ: chân đá kem, mặt trên lát đá, răng thành hai mép"""
    w = x1 - x0; n = max(1, round(w / 10.6)); X = np.linspace(x0, x1, n + 1)
    for a, b in zip(X, X[1:]): hop6(m, a, b, 0, h, z0, z1, GACH, DKB)
    hop6(m, x0 - .02, x1 + .02, 0, .5, z0 + .16, z1 - .16, DKT, DKB); hop6(m, x0 - .02, x1 + .02, h - .04, h + .18, z0 + .14, z1 - .14, DKB, DKN)
    k = max(1, round(w / cham)); b_ = w / k
    for j in range(k):
        c = x0 + b_ * (j + .5)
        for co_, za, zb in ((truoc, z0 + .1, z0 - .42), (sau, z1 + .42, z1 - .1)):
            if co_: hop6(m, c - b_ * .3, c + b_ * .3, h + .16, h + .16 + rang, za, zb, GACH.crop((8, 0, 60, 40)), DKB); hop6(m, c - b_ * .3 - .05, c + b_ * .3 + .05, h + .14 + rang, h + .28 + rang, za + .05, zb - .05, DKB, DKN)
def tuong_doc(m, x0, x1, z0, z1, h, cham=1.7, rang=.75):                             # tường chạy bắc nam: dựng ngang rồi xoay
    i0 = len(m.v); L = z0 - z1; tuong_do(m, -L / 2, L / 2, (x1 - x0) / 2, -(x1 - x0) / 2, h, cham, rang); xoay_m(m, 90, (x0 + x1) / 2, (z0 + z1) / 2, i0)

def co_lua(m, x, yt, z, k=.42, g=.42, hai=True): co_vai(m, x, yt, z, k, g, hai, 7, CO_V)
def cot_co_lua(k, h=5.6, tl=.42):
    """cột cờ đứng: đế đá, cột sơn đỏ, tay ngang treo cờ lửa, chóp vàng"""
    m = M(at); hop6(m, -.52, .52, 0, .3, .52, -.52, DKT, DKB); hop6(m, -.38, .38, .3, .56, .38, -.38, DKB, DKN); hop6(m, -.12, .12, .56, h, .12, -.12, SON); w = CO_V.width * U * tl / 2 + .16
    hop6(m, -w, w, h - .42, h - .26, .26, .08, SON_N); hop6(m, -.17, .17, h, h + .14, .17, -.17, VANG); tien(m, [(.05, h + .14), (.15, h + .3), (.12, h + .46), (0, h + .8)], VANG, 8, 40)
    for e in (-1, 1): hop6(m, e * w - .07, e * w + .07, h - .48, h - .2, .3, .04, VANG)
    co_lua(m, 0, h - .42, .19, tl); MH[k] = m
def chau_lua(k, be=.95, chua=True):
    """chậu lửa đồng trên đế đá kem; miệng chậu ở y = be + 1.02"""
    m = M(at); hop6(m, -.62, .62, 0, .2, .62, -.62, DKT, DKB); hop6(m, -.46, .46, .2, be - .16, .46, -.46, GKEM, DKB); hop6(m, -.58, .58, be - .16, be, .58, -.58, DKB, DKN)
    tien(m, [(.34, be), (.36, be + .08), (.17, be + .16), (.15, be + .30), (.30, be + .36), (.62, be + .54), (.76, be + .80), (.80, be + .94), (.88, be + .98), (.88, be + 1.06), (.74, be + 1.08), (.70, be + .92)], VANG, 16, 46); tien(m, [(.72, be + .92), (.36, be + .98), (0, be + 1.02)], DODEN, 14, 60)
    r_ = np.random.default_rng(3)
    for i in range(9): a, q = i * .7, r_.uniform(.1, .5); hop6(m, q * math.cos(a) - .12, q * math.cos(a) + .12, be + .9, be + 1.0 + r_.uniform(.04, .14), q * math.sin(a) + .1, q * math.sin(a) - .1, CHI if i % 3 else DODEN)
    for e in (-1, 1): ong(m, [(e * .78, be + .74, 0), (e * 1.02, be + .72, 0), (e * 1.06, be + .92, 0), (e * .86, be + .96, 0)], [.05] * 4, VANG, 6)
    MH[k] = m

_n = a8_('nha_dat').crop((0, 9, 256, 112)); NHA_ = {'du': _n, 'cua': _n.crop((128, 0, 256, 103)), 'so': _n.crop((60, 0, 156, 103))}
def nha_dat(k, W, D, h, anh_='du', tang=None, mau=(1., 1., 1.), gian=False, tham=None):
    """nhà đất trát mái bằng: mặt trước ảnh thật, đầu dầm, gờ mái; tang = (lệch x, rộng, sâu, cao) tầng trên; gian = giàn phơi trên mái"""
    m = M(at); F_ = toi(NHA_[anh_], mau); D1, D2, D3 = (toi(t, mau) for t in (DAT, DAT_S, DAT_T))
    def khoi_(x, w, d, y0, y1, zt, im):
        q = im.resize((max(8, round(w / U)), max(8, round((y1 - y0) * CS_ / U))), 0); _qa(m, q, (x - w / 2, y0, zt), (x + w / 2, y0, zt), (x + w / 2, y1, zt), (x - w / 2, y1, zt), (0, 0, 1))
        hop6(m, x - w / 2, x + w / 2, y0, y1, zt - .02, zt - d, D1, D2); e = .26
        for a in ((x - w / 2 - .06, x + w / 2 + .06, zt + .06, zt - e), (x - w / 2 - .06, x + w / 2 + .06, zt - d + e, zt - d - .06), (x - w / 2 - .06, x - w / 2 + e, zt - e, zt - d + e), (x + w / 2 - e, x + w / 2 + .06, zt - e, zt - d + e)): hop6(m, a[0], a[1], y1 - .06, y1 + .34, a[2], a[3], D1, D2)
        for j in range(max(2, round(w / 1.5))): c = x - w / 2 + w * (j + .5) / max(2, round(w / 1.5)); hop6(m, c - .11, c + .11, y1 - .62, y1 - .4, zt + .34, zt, GO_S, GO_X)
    CS_ = .839; khoi_(0, W, D, 0, h, 0, F_)
    if tang: x, w, d, ht = tang; khoi_(x, w, d, h, h + ht, -D + d + .1, toi(NHA_['so'], mau))
    if gian:
        x = -(tang[0] if tang else W * .25); y = h
        for a in (-1.3, 1.3):
            for b in (-.9, -2.7): hop6(m, x + a - .08, x + a + .08, y, y + 2.1, b + .08, b - .08, GO_S)
        for b in np.linspace(-.8, -2.8, 6): hop6(m, x - 1.6, x + 1.6, y + 2.1, y + 2.2, b + .06, b - .06, GO_X)
        i0 = len(m.v)
        for j in range(3): t = toi(VAI, ((1., 1., 1.), (1.0, 1.5, 1.1), (.7, 1.0, 1.7))[j]).crop((j * 40, 0, j * 40 + 26, 34)); c = x - 1.1 + j * 1.1; _qa(m, t, (c - .46, y + .8, -.78), (c + .46, y + .8, -.78), (c + .46, y + 2.12, -.78), (c - .46, y + 2.12, -.78), (0, 0, 1))
        vai_rung(m, i0, lambda p: .2 * max(0, y + 2.1 - p[1]) / 1.3)
    MH[k] = m

HD = a8('ho_duong1'); LIEU, GAI = (lambda im: (im.crop((0, 0, im.width // 2, im.height)), im.crop((im.width // 2, 0, im.width, im.height))))(a8('lieu_do')); LIEU, GAI = LIEU.crop(LIEU.getbbox()), GAI.crop(GAI.getbbox())
GAI = toi(GAI, (1.2, 1.16, .86)); _c = a8('cay_nho'); _lb, _q = nd.label(nd.binary_dilation(np.array(_c)[..., 3] > 0, iterations=3)); CAYN = []
for _o in nd.find_objects(_lb):
    t = _c.crop((_o[1].start, _o[0].start, _o[1].stop, _o[0].stop)); CAYN.append(t.crop(t.getbbox()))
CAYN.sort(key=lambda t: 0)
_v = a8('vo_nuoc'); _lb, _q = nd.label(nd.binary_dilation(np.array(_v)[..., 3] > 0, iterations=1)); VO_N_ = []
for _o in sorted(nd.find_objects(_lb), key=lambda o: o[1].start):
    t = _v.crop((_o[1].start, _o[0].start, _o[1].stop, _o[0].stop)); a_ = np.array(t); g_ = (np.ptp(a_[..., :3].astype(int), axis=2) < 16) & (np.arange(a_.shape[0])[:, None] > a_.shape[0] * .8); a_[g_] = 0; t = Image.fromarray(a_); VO_N_.append(t.crop(t.getbbox()))      # bỏ vệt bóng xám dưới chân
print('do nho', [t.size for t in CAYN], 'vo', [t.size for t in VO_N_])
khoi('ho_duong', HD, 26, 5, 1.0, .3); khoi('ho_duong_g', ImageOps.mirror(HD), 26, 6, .82, .3); khoi('lieu_do', LIEU, 14, 4, .92, .45); khoi('lieu_do_n', ImageOps.mirror(LIEU), 12, 4, .68, .45); khoi('co_gai', GAI, 14, 4, .8, .12)
def la_ho_duong(tep):                                                                  # lá hồ dương rơi: 6 khung x 3 sắc vàng
    im = np.array(Image.open(G + '/canh/trung_chau/thien_co_cac/la_ngan_hanh.png').convert('RGBA')).astype(float); im[..., :3] *= np.array((1.02, .94, .9)); Image.fromarray(im.clip(0, 255).astype(np.uint8)).save(tep)
