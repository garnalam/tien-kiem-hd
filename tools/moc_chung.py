"""Do nghe dung chung cho cac ban do vung Moc, tach tu tools/moc_cong_chinh.py (mau chuan user duyet 19/12/2026):
   chat lieu (go, van, da, vo cay, mai ngoc, long den), co thu re bac + tan la, cot den, sap, cay bui, la roi.
   Dung: tu script ban do goi  from moc_chung import *  (sys.argv[1] = thu muc project). Cong Chinh van dung ban rieng cua no."""
import os, sys, math
import numpy as np
from PIL import Image, ImageOps
from scipy import ndimage as nd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ban_do import U, DOC, bo_o, Atlas, M, rung, viet_canh, lat2, _qa, phong_m, xoay_m, cau_thang
from khoi_nha import dun_khoi, hop6, mai_khoi, cot_go
from khoi_go import luoi, thanh, cong_muot

G = sys.argv[1]; AI = G + '/gen_ai/ban_do/moc/cong_chinh/ai/'; TC = G + '/gen_ai/ban_do/trung_chau/'; NL = '\n'
rng = np.random.default_rng(101)

def toi(im, k=(1., 1., 1.), xam=0.):
    a = np.array(im.convert('RGBA')).astype(float); a[..., :3] *= k
    if xam: L = a[..., :3] @ np.array([.3, .59, .11]); a[..., :3] = a[..., :3] * (1 - xam) + L[..., None] * xam
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))
def anh(k, d=AI): im = Image.open(d + k + '.png').convert('RGBA'); return im.crop(im.getbbox())
tho = lambda k, d=AI: Image.open(d + k + '.png').convert('RGBA')
lum = lambda a: a[..., :3] @ np.array([.3, .59, .11])

# ======================== mat dat ========================
def on(sig, chia=4, hw=None):
    h, w = hw; n_ = nd.gaussian_filter(rng.standard_normal((h // chia + 1, w // chia + 1)), sig); n_ /= n_.std(); return np.kron(n_, np.ones((chia, chia)))[:h, :w]
def lat_so(a, h, w): return np.tile(a, (h // a.shape[0] + 1, w // a.shape[1] + 1) + (1,) * (a.ndim - 2))[:h, :w]
CO_T = np.array(bo_o(TC + 'o_nen/co')[(1, 1, 1, 1)][0].convert('RGB')).astype(float)
c0 = lum(CO_T); c0 = c0 / np.median(c0)
def co(h, w):                                                                    # co rung: xanh am, loang lo ba sac
    g = lat_so(1 + (c0 - 1) * .95, h, w); q = on(10, hw=(h, w)) * .6 + on(3, hw=(h, w)) * .3 + on(1, hw=(h, w)) * .12
    a, b, c_ = np.array([112., 138, 52]), np.array([134., 156, 60]), np.array([92., 120, 48])
    m = np.where((q > .55)[..., None], b, np.where((q < -.6)[..., None], c_, a)); return m * g[..., None]
VS = np.array(tho('van_san')).astype(float)[..., :3]; vl = lum(VS); hg = vl[:, 20:110].mean(1)
KHE = [y for y in range(2, 254) if hg[y] == hg[max(0, y - 5):y + 6].min() and hg[y] < np.median(hg) * .8]
HANG = [(a, b) for a, b in zip(KHE, KHE[1:]) if 11 <= b - a <= 24] or [(i * 16, i * 16 + 16) for i in range(16)]
vl = np.clip(1 + (vl / np.median(vl) - 1) * .5, .66, 1.3)
def van(h, w, mau=(166., 114., 82.)):
    o = np.zeros((h, w)); y = 0
    while y < h:
        a, b = HANG[rng.integers(len(HANG))]; d = np.tile(vl[a:b], (1, w // 256 + 2)); k = rng.integers(0, 256); d = d[:, k:k + w] * (1 + rng.uniform(-.055, .055))
        x = rng.integers(40, 190)
        while x < w: d[1:, x:x + 1] *= .55; d[1:, x + 1:x + 2] *= 1.1; x += rng.integers(120, 240)        # dau noi van
        d[0] *= .62; d[1] *= 1.1; e = min(h - y, b - a); o[y:y + e] = d[:e]; y += b - a
    r_ = np.clip(o, .35, 1.4)[..., None] * np.array(mau); r_[..., 2] += (1 - np.clip(o, 0, 1)) * 22; return r_
DL = np.array(tho('da_lat2')).astype(float)[..., :3]; DL = np.concatenate([DL, DL[:, ::-1]], 1); DL = DL * np.array([.70, .68, .70])
def da(h, w, tl=.6):                                                             # da lat nho lai cho hop co nguoi
    s = Image.fromarray(DL.astype(np.uint8)).resize((round(512 * tl), round(256 * tl)), Image.LANCZOS); return lat_so(np.array(s).astype(float), h, w)
LA_N = [anh(f'la_{i}', TC + 'cho_dong/ai/la/') for i in (0, 2, 8, 9, 15, 18)]
def la_nho(im, goc, co_=9): t = im.rotate(goc, expand=True, resample=Image.BICUBIC); t.thumbnail((co_, co_), Image.LANCZOS); a = np.array(t); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); return Image.fromarray(a)
KL = [la_nho(l, g, c_) for l in LA_N for g in (0, 70, 150, 230, 300) for c_ in (8, 10)]
def la_rung(tep):
    """la roi: 6 khung x 3 mau, o 8 px, tu anh la PixelLab"""
    lr = Image.new('RGBA', (48, 24))
    for r, i in enumerate((2, 1, 3)):
        for c_ in range(6): t = la_nho(LA_N[i], c_ * 60, 8 if c_ % 3 else 7); t = t.resize((max(3, round(t.width * (1, .8, .5, .8, 1, .6)[c_])), t.height), 0); lr.paste(t, (c_ * 8 + (8 - t.width) // 2, r * 8 + (8 - t.height) // 2), t)
    lr.save(tep)

# ======================== chat lieu ========================
at = Atlas(4096); MH = {}
DG = tho('dam_go').crop((20, 10, 236, 30)); GO_X = toi(DG, (1.12, 1.06, 1.)); GO_S = toi(DG.rotate(90, expand=True), (1.05, 1.0, .96)); GO_T = toi(DG, (.62, .58, .62)); GO_ST = GO_T.rotate(90, expand=True)
DAU = GO_X.crop((30, 2, 42, 14))
def so_ra(a, h=None, w=None): a = a[:h, :w]; return Image.fromarray(np.dstack([a.clip(0, 255), np.full(a.shape[:2], 255.)]).astype(np.uint8))
VAN_N = so_ra(van(192, 256, (142., 92., 64.))); VAN_D = VAN_N.rotate(90, expand=True); VAN_S = so_ra(van(192, 256, (160., 106., 72.)))
DA_K = so_ra(da(153, 307, .6) * .98); DA_T = so_ra(da(107, 215, .42) * 1.12); DA_D = so_ra(da(107, 215, .42) * .74)
_mn = anh('mai_nha'); VUA = _mn.crop((21, 66, 53, 79)); VUA2 = Image.new('RGBA', (64, 24)); [VUA2.paste(VUA.crop((0, 1, 32, 13)), (i * 32, j * 12)) for i in range(2) for j in range(2)]; VUA2 = toi(VUA2, (.96, .9, .84))
_v = np.random.default_rng(1).integers(-8, 8, (8, 48)); DONG = Image.fromarray(np.dstack([np.clip(v + _v - np.arange(8)[:, None] * 6, 0, 255) for v in (214, 164, 84)] + [np.full((8, 48), 255)]).astype(np.uint8))
vc = tho('vo_cay2'); vc = toi(vc, (.74, .86, .90), .12); VO_ = Image.new('RGBA', (512, 512)); VO_.paste(vc, (0, 0)); VO_.paste(ImageOps.mirror(vc), (256, 0)); VO_.paste(ImageOps.flip(VO_.crop((0, 0, 512, 256))), (0, 256))
VO = np.array(VO_).astype(float)
rm = np.kron(nd.gaussian_filter(rng.standard_normal((128, 128)), 5, mode='wrap'), np.ones((4, 4))); rm = rm / rm.std(); rm2 = np.kron(nd.gaussian_filter(rng.standard_normal((128, 128)), 1, mode='wrap'), np.ones((4, 4))); rm = rm + rm2 / rm2.std() * .5
s_ = rm > 1.15; L_ = (lum(VO) / 110)[..., None]; VO[s_, :3] = (np.array([122., 138, 48]) * np.clip(L_, .45, 1.35))[s_]; VO_ = Image.fromarray(VO.clip(0, 255).astype(np.uint8)); VO_N = VO_.rotate(90, expand=True)
VO_L = nd.gaussian_filter(lum(VO), 4, mode='wrap'); VO_L = (VO_L - VO_L.mean()) / VO_L.std()
CX = anh('co_xanh'); _lu = CX.crop((14, 62, 40, 96)); LUA = toi(_lu, (3.6, 1.75, 1.35)); CX = toi(CX, (1.9, 1.36, 1.12)); DEN = anh('long_den')
CUA = anh('cua'); CS_T = anh('tuong_cs'); CHAM = anh('cham_go').crop((0, 0, 229, 43)); LEO = toi(anh('day_leo').crop((0, 4, 122, 80)), (.84, .98, .9))
MC = toi(anh('mai_cong').crop((0, 0, 312, 72)), (1.45, 1.0, .98), .1); MN = toi(_mn.crop((0, 0, 206, 52)), (.96, 1.0, .98))
NG_C = MC.crop((90, 26, 222, 62)); NG_C = NG_C.resize((NG_C.width * 2, NG_C.height), 0); NG_N = MN.crop((42, 21, 164, 45))

# ======================== ham dung ========================
def vai_rung(m, i0, f, kenh=1):
    """gan mau dinh cho cac dinh tu i0: f(p) -> do lay; kenh 0 = la, 1 = vai"""
    c_ = list(getattr(m, 'c', None) or []); c_ += [(0, 0)] * (i0 - len(c_)); m.c = c_ + [((f(p), 0) if kenh == 0 else (0, f(p))) for p in m.v[i0:]]
def co_vai(m, x, yt, z, k, g=.42, hai=True, n_=6, im=None):
    im = im or CX; i0 = len(m.v); W, H = im.size; w_ = W * U * k / 2; hh = H * U * DOC * k
    for i in range(n_):
        r0, r1 = H * i // n_, H * (i + 1) // n_; b = im.crop((0, r0, W, r1)); ax, ay = m.at.patch(b); ya, yb = yt - r1 * U * DOC * k, yt - r0 * U * DOC * k
        for sd in (1, -1) if hai else (1,):
            zz = z + .05 * sd; q = [(x - w_, ya, zz), (x + w_, ya, zz), (x + w_, yb, zz), (x - w_, yb, zz)]; uv = (ax + .02, ay + .02, ax + W - .02, ay + b.height - .02)
            if sd < 0: q = [q[1], q[0], q[3], q[2]]; uv = (uv[2], uv[1], uv[0], uv[3])
            m.quad(*q, uv, (0, 0, sd))
    vai_rung(m, i0, lambda p: g * max(0, min(1, (yt - p[1]) / hh)))
def den_treo(m, x, y, z, tl=.5, day=.0, g=.12, im=None):
    """long den treo o (x, y, z): day = doan day tren; dung dua ca den"""
    im = im or DEN; i0 = len(m.v); h = im.height * U * DOC * tl
    if day: hop6(m, x - .03, x + .03, y - day, y, z + .03, z - .03, GO_ST)
    dun_khoi(m, im, .4 * tl * 1.6, x, y - day - h, z + .32 * tl, tl, sau=True); vai_rung(m, i0, lambda p: g * min(1, max(0, (y - p[1]) / (h + day))))
def ong(m, ds, rs, tex, n=10, u0=0, dep=1.):
    """ong cong qua cac diem ds (3D) ban kinh rs: re, canh cay. Tho go chay doc ong"""
    P0 = np.array(ds, float); t = np.gradient(P0, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True); s = np.cross(t, (0, 1, 0)); s /= np.linalg.norm(s, axis=1, keepdims=True) + 1e-9; w = np.cross(s, t)
    L = np.concatenate(([0], np.cumsum(np.linalg.norm(np.diff(P0, axis=0), axis=1)))) / U; ph = np.linspace(0, 2 * math.pi, n + 1); P = np.zeros((n + 1, len(P0), 3)); uv = np.zeros((n + 1, len(P0), 2))
    for i, a in enumerate(ph):
        for j in range(len(P0)):
            uu = u0 + L[j] % 400; vv = (a / (2 * math.pi)) * min(250, 2 * math.pi * rs[j] / U * .9); k = 1 + .16 * VO_L[int(uu) % 512, int(vv + u0) % 512]
            P[i, j] = P0[j] + (math.cos(a) * s[j] + math.sin(a) * w[j] * dep) * rs[j] * k; uv[i, j] = (uu, vv + u0 % 200)
    luoi(m, P, tex, uv)
def la_cum(m, im, x, y, z, R=20, st=6, tl=1., la=.5):
    i0 = len(m.v); phong_m(m, im, R, st); n = [np.asarray(p) for p in m.v[i0:]]; h = im.height * U * DOC * tl
    m.v[i0:] = [p * tl + np.array((x, y, z)) for p in n]; vai_rung(m, i0, lambda p: la * (.35 + .65 * min(1, max(0, (p[1] - y) / h))), 0)
def mai_c(m, tl, ye, zc, hz, x=0.): return mai_khoi(m, MC, 21, 66, [(21, 77), (30, 72), (40, 62), (46, 50), (52, 36), (57, 22), (66, 15)], ye, zc, hz, NG_C, GO_X, x=x, tl=tl)
VN_ = [(19, 38), (28, 34), (34, 26), (38, 16), (42, 7), (51, 5)]; MN_N = Image.new('RGBA', (116, 52)); MN_N.paste(MN.crop((0, 0, 58, 52)), (0, 0)); MN_N.paste(MN.crop((148, 0, 206, 52)), (58, 0))     # mai hep cho tru
def mai_n(m, tl, ye, zc, hz, x=0.): return mai_khoi(m, MN, 19, 51, VN_, ye, zc, hz, NG_N, GO_X, x=x, tl=tl)

# ======================== hai co thu ========================
RT = 3.15
def than(k, seed, guong, tl=1., them=()):
    """co thu re bac; guong: re lon ve phia -x; tl: phong to; them: re phu [((x,z),(x,z),(x,z),r)]"""
    r_ = np.random.default_rng(seed); m = M(at); A, HT = 72, 13.5; ys = np.concatenate([np.linspace(0, 2.4, 9), np.linspace(2.9, HT, 18)]); th = np.linspace(0, 2 * math.pi, A + 1)
    kh = 1 + .05 * np.sin(3 * th + seed) + .035 * np.sin(7 * th + 2 * seed); P = np.zeros((len(ys), A + 1, 3)); uv = np.zeros((len(ys), A + 1, 2))
    goc = [0.15, .95, 1.75, 2.6, 3.4, 4.2, 5.0, 5.75]; mui = sum(np.exp(-((np.angle(np.exp(1j * (th - g)))) / .2) ** 2) for g in goc)          # go re quanh goc
    for i, y in enumerate(ys):
        bop = 1 + .85 * math.exp(-y / 1.15) * (.35 + .65 * mui) - .10 * math.sin(math.pi * min(1, y / 9)) + .16 * max(0, (y - 8.5) / 5) ** 1.5
        xo = th + .05 * y * (1 if not guong else -1)                             # than van nhe
        for j in range(A + 1):
            uu = (xo[j] / (2 * math.pi) * 512) % 512 if j < A else (xo[0] / (2 * math.pi) * 512) % 512; vv = 500 - y / DOC / U
            R_ = RT * bop[j] * kh[j] + .16 * VO_L[int(vv) % 512, int(uu) % 512]; P[i, j] = (R_ * math.sin(th[j]), y - .05, R_ * .84 * math.cos(th[j])); uv[i, j] = (j / A * 511, vv)
    luoi(m, P, VO_, uv)
    s = -1 if guong else 1                                                       # s: phia xa cong
    RE = [((1.2, 2.4), (2.4, 4.0), (2.6, 5.9), .72), ((2.8, 1.5), (4.8, 2.6), (6.9, 3.3), .8), ((-1.0, 2.4), (-1.6, 3.9), (-3.0, 5.0), .62), ((3.0, -.6), (5.2, -.9), (7.2, -.2), .66), ((2.2, -2.0), (3.9, -3.4), (5.6, -3.8), .6), ((-.6, -2.4), (-.8, -4.0), (-2.2, -5.0), .56), ((.2, 2.5), (.4, 4.6), (-.6, 6.6), .5)] + list(them)
    for (a, b, c_, r0) in RE:
        D = cong_muot([(0, 0), (a[0] * s, a[1]), (b[0] * s, b[1]), (c_[0] * s, c_[1])], .42); t = np.linspace(0, 1, len(D)); y_ = .95 * (1 - t) ** 1.6 + .1 + .1 * np.sin(t * 9 + r0 * 9); R_ = r0 * (1 - .8 * t ** 1.3)
        ong(m, np.stack([D[:, 0], y_, D[:, 1]], -1), R_, VO_N, 9, int(r_.integers(0, 60)), .85)
    for (x1, y1, z1), (x2, y2, z2), r0 in (((3.6, 9.2, 2.2), (8.6, 9.6, 3.6), .95), ((-2.6, 10.4, 2.4), (-5.6, 11.4, 3.2), .72), ((4.4, 11.0, -1.0), (8.2, 13.0, -1.6), .8), ((-2.6, 11.6, -1.4), (-5.4, 13.0, -2.0), .62)):      # canh lon
        t = np.linspace(0, 1, 12); D = cong_muot([(0, 0), (x1 * s, z1), (x2 * s, z2)], .5); yy_ = np.interp(np.linspace(0, 1, len(D)), [0, .45, 1], [y1 - 1.6, y1, y2]); ong(m, np.stack([D[:, 0], yy_, D[:, 1]], -1), np.linspace(r0, r0 * .3, len(D)), VO_N, 9, int(r_.integers(0, 60)))
    i0 = len(m.v)                                                                # day leo bam than
    for a, y, tl in ((.1, 8.6, 1.1), (-.75, 7.4, .9), (.85, 7.0, 1.0)):
        j0 = len(m.v); w, h = LEO.width * U * tl, LEO.height * U * DOC * tl; _qa(m, LEO, (-w / 2, y - h, RT * .84 + .34), (w / 2, y - h, RT * .84 + .34), (w / 2, y, RT * .84 + .3), (-w / 2, y, RT * .84 + .3), (0, 0, 1)); xoay_m(m, math.degrees(a), 0, 0, j0)
    vai_rung(m, i0, lambda p: .12); m.v = [np.asarray(p) * tl for p in m.v]; MH[k] = m

TL = toi(anh('tan_la'), (.70, .84, .92)); CL = anh('cum_la'); CL = toi(CL.crop((0, 0, CL.width, round(CL.height * .9))), (.78, .9, .78))
def tan(k, s, tlm=1.):
    """tan la lon; s: phia xa (tan vuon nhieu hon ve phia do); tlm: phong to ca cum"""
    m = M(at); a_, b_ = (TL, CL) if s > 0 else (ImageOps.mirror(TL), ImageOps.mirror(CL))
    for im, x, y, z, tl in ((a_, 8.4, 6.9, 4.4, 1.0), (b_, 3.6, 8.3, 4.6, 1.05), (a_, -3.6, 9.5, 3.8, .92), (b_, 12.6, 7.2, 3.0, 1.1), (a_, 5.4, 10.2, 1.6, 1.25), (a_, -2.6, 12.0, .6, 1.2), (b_, 10.8, 10.0, -.4, 1.3), (a_, 3.0, 13.4, -2.0, 1.45), (b_, -6.4, 11.2, -1.0, 1.1), (a_, 9.6, 12.6, -3.2, 1.3)):
        la_cum(m, im, x * s, y, z, 22, 7, tl)
    for x, y, z, tl in ((7.0, 7.5, 5.6, 1.0), (3.2, 8.7, 5.8, .9)):
        i0 = len(m.v); w, h = LEO.width * U * tl, LEO.height * U * DOC * tl; _qa(m, LEO, (x * s - w / 2, y - h, z), (x * s + w / 2, y - h, z), (x * s + w / 2, y, z), (x * s - w / 2, y, z), (0, 0, 1)); vai_rung(m, i0, lambda p: .3 * max(0, (y - p[1]) / h))
    m.v = [np.asarray(p) * tlm for p in m.v]; MH[k] = m

CSN = CS_T; DVU = CUA.crop((4, 10, 55, 38)); SG = anh('sap_gao'); HU_ = SG.crop((2, 18, 13, 36))
def cot_den(k, s, im=None, tl=.58):
    m = M(at); hop6(m, -.42, .42, 0, .32, .42, -.42, DA_K, DA_T); hop6(m, -.15, .15, .32, 4.1, .15, -.15, GO_S); hop6(m, min(-.25, s * 1.25), max(.25, s * 1.25), 3.66, 3.86, .1, -.1, GO_X); thanh(m, (0, 3.0, 0), (s * .75, 3.68, 0), .13, .14, GO_X); hop6(m, -.24, .24, 4.1, 4.24, .24, -.24, GO_X)
    den_treo(m, s * 1.0, 3.68, 0, tl, .08, .1, im); MH[k] = m

BAT = toi(SG.crop((24, 14, 104, 48)), (1., .97, .9)); VX = toi(LUA, (.8, .85, .8)); VX = lat2(VX, 60, 8)
def sap(k, hang, W=4.4, D=2.2, BAT=BAT, VX=VX):
    m = M(at); y1, y2 = 3.3, 4.0
    for x_ in (-W / 2, W / 2): hop6(m, x_ - .12, x_ + .12, 0, y1, D / 2 + .12, D / 2 - .12, GO_S); hop6(m, x_ - .12, x_ + .12, 0, y2, -D / 2 + .12, -D / 2 - .12, GO_S)
    hop6(m, -W / 2 - .25, W / 2 + .25, y1 - .1, y1 + .06, D / 2 + .1, D / 2 - .1, GO_X); hop6(m, -W / 2 - .25, W / 2 + .25, y2 - .1, y2 + .06, -D / 2 + .1, -D / 2 - .1, GO_X)
    C, R_ = 15, 7; xs = np.linspace(-W / 2 - .45, W / 2 + .45, C); t = np.linspace(0, 1, R_); P = np.zeros((R_, C, 3)); uv = np.zeros((R_, C, 2)); tex = lat2(BAT, (W + .9) / U, 68)
    for r in range(R_):                                                          # bat vai vong xuong giua hai cot
        z_ = D / 2 + .55 - t[r] * (D + .8); P[r, :, 0] = xs; P[r, :, 2] = z_; P[r, :, 1] = y1 - .16 + (y2 - y1 + .3) * t[r] + .34 - .2 * np.sin(math.pi * t[r]) * (.4 + .6 * np.sin(np.linspace(0, math.pi, C))) + .05 * np.sin(xs * 2.6); uv[r, :, 0] = (xs - xs[0]) / U; uv[r, :, 1] = 66 - t[r] * 64
    i0 = len(m.v); luoi(m, P, tex, uv); e = P[0]
    for a, b in zip(e, e[1:]): _qa(m, VX.crop((0, 0, 9, 8)), a - (0, .34, -.02), b - (0, .34, -.02), b + (0, 0, .02), a + (0, 0, .02), (0, 0, 1))
    vai_rung(m, i0, lambda p: .08 + .1 * max(0, (p[2] + D / 2) / D))
    hop6(m, -W / 2 + .2, W / 2 - .2, 0, 1.05, D / 2 - .05, -.25, VAN_N); hop6(m, -W / 2 + .05, W / 2 - .05, 1.05, 1.22, D / 2 + .08, -.4, GO_X, VAN_S)
    for im, x_, z_, tl in hang: dun_khoi(m, im, .5, x_, 1.22, z_, tl)
    MH[k] = m
def cat(im, o):
    b = im.crop(o); a = np.array(b); lb, n = nd.label(a[..., 3] > 0); a[..., 3] = np.where(lb == (np.bincount(lb.ravel())[1:].argmax() + 1), 255, 0) if n else a[..., 3]; b = Image.fromarray(a); return b.crop(b.getbbox())
def rao_thap(k, L):
    m = M(at); n = max(1, round(L / 1.7))
    for i in range(n + 1): x_ = -L / 2 + L * i / n; hop6(m, x_ - .13, x_ + .13, 0, 1.15, .13, -.13, GO_S); hop6(m, x_ - .17, x_ + .17, 1.15, 1.25, .17, -.17, GO_X)
    for y_ in (.38, .84): hop6(m, -L / 2, L / 2, y_, y_ + .14, .07, -.07, GO_X)
    MH[k] = m
rao_thap('rao_3', 3.4); rao_thap('rao_5', 5.1)
def khoi(k, im, R, st, tl=1., la=0.):
    m = M(at); phong_m(m, im, R, st); m.v = [np.asarray(p_) * tl for p_ in m.v]
    if la: rung(m, la=la, y0=.6 * tl, y1=im.height * U * DOC * tl)
    MH[k] = m
def bo_co(im, n):
    im = im.copy(); return im.crop((0, 0, im.width, im.height - n)).crop(im.crop((0, 0, im.width, im.height - n)).getbbox())
CR = np.array(bo_co(anh('cay_rung'), 6)).astype(float); _v = np.clip((CR[..., 1] - CR[..., 2] - 30) / 70, 0, 1)[..., None] * (CR[..., 1:2] > 90); CR[..., :3] *= (1 - _v) * np.array([.84, .86, .8]) + _v * np.array([.66, .82, .9]); CR = Image.fromarray(CR.clip(0, 255).astype(np.uint8)); CTO = toi(Image.open(G + '/canh/cay_to.png').convert('RGBA'), (1.5, .98, .66), .06); CCO = toi(Image.open(G + '/canh/cay_co.png').convert('RGBA'), (1.5, .92, .62), .12)
CTO, CCO = CTO.crop(CTO.getbbox()), CCO.crop(CCO.getbbox())
_a = np.array(anh('da_reu')).astype(float); _v = np.clip((_a[..., 0] - _a[..., 2] - 40) / 60, 0, 1)[..., None]; _a[..., :3] = _a[..., :3] * (1 - _v) * np.array([1.12, 1.08, .98]) + _a[..., :3] * _v * np.array([.66, .84, 1.3]); REU = Image.fromarray(_a.clip(0, 255).astype(np.uint8))
khoi('cay_rung', CR, 22, 6, 1.05, .3); khoi('cay_rung_to', ImageOps.mirror(CR), 24, 6, 1.35, .3); khoi('cay_xoe', CTO, 20, 5, 1.35, .35); khoi('cay_xoe2', ImageOps.mirror(CTO), 20, 5, 1.15, .35); khoi('cay_tang', CCO, 18, 4, 1.35, .3); khoi('cay_tang_to', ImageOps.mirror(CCO), 18, 4, 1.65, .3); khoi('cay_xanh', toi(ImageOps.mirror(CR), (.72, .92, 1.0)), 22, 6, 1.15, .3); khoi('cay_xanh_to', toi(CR, (.7, .9, 1.0)), 24, 6, 1.45, .3)
BL = toi(bo_co(anh('bui_la'), 8), (.92, .94, .8)); khoi('bui_la', BL, 18, 5, 1., .4); khoi('bui_la_nho', ImageOps.mirror(BL), 16, 5, .66, .4); khoi('duong_xi', toi(bo_co(anh('duong_xi'), 6), (.95, .92, .85)), 10, 4, .95, .5); khoi('duong_xi_nho', toi(bo_co(anh('duong_xi'), 6), (.95, .92, .85)), 10, 4, .65, .5)
khoi('bui_hoa', toi(anh('bui_hoa'), (1.05, .86, 1.)), 12, 4, 1., .3); khoi('hoa_hong', bo_co(anh('hoa_hong'), 7), 13, 4, .95, .3); khoi('da_reu', REU, 14, 4, 1.1); khoi('da_reu_nho', ImageOps.mirror(REU), 12, 4, .66)
khoi('chau_hoa', anh('chau_hoa'), 12, 3, .92, .12); khoi('den_da', toi(Image.open(G + '/canh/den_da.png').convert('RGBA').crop(Image.open(G + '/canh/den_da.png').getbbox()), (1.3, 1.1, .95)), 8, 2, 1.5); khoi('truc', toi(anh('truc_A', TC + 'hau_uyen/ai/'), (1.1, .95, .85)), 12, 4, 1.05, .6)
