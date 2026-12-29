"""Bản đồ Thủy 09 - Liên Hoa Trạch, MAP CÓ QUÁI (ảnh gốc gen_ai/ban_do/thuy/lien_hoa_trach/anh_goc.png, user chọn Bản 2;
   bố cục duyệt 29/12/2026: gen_ai/ban_do/thuy/lien_hoa_trach/ban_phac_bo_cuc.png, số đo lấy từ ve_ban_phac.py).
   GIU_NEN=1 py -X utf8 tools/chay_dung.py tools/thuy_lien_hoa.py   ->  canh/thuy/lien_hoa_trach/   (GIU_NEN=1: khỏi vẽ lại mặt đất, đáy hồ)
   Bốn đảo cỏ thành vòng quanh hồ sen, cồn giữa có đình. Mặt đất y = 0, mực nước -0.34, thềm quanh đảo lội được (-0.70), ra khỏi thềm là nước sâu, bị chặn.
   Nước ngọt, còn trong. Yêu ngư nấp trong nước sâu sát thềm. Dựng xong nướng lại bóng soi nước: tools/_nuong_phan_chieu.gd (mực nước -0.34)."""
from thuy_chung import *
import moc_mai, moc_chung, time
from ban_do import _qa
from PIL import ImageDraw
T0 = time.time(); moc = lambda t: print(f'{time.time() - T0:5.1f}s', t, flush=True)
TH_ = G + '/gen_ai/ban_do/thuy/'; AIL = TH_ + 'lien_hoa_trach/ai/'; AI9 = TH_ + 'cho_noi/ai/'; AI8 = TH_ + 'pho_kenh/ai/'; AI7 = TH_ + 'dai_tuyen_nguoi/ai/'; a9, a8, a7 = (lambda k: anh(k, AI9)), (lambda k: anh(k, AI8)), (lambda k: anh(k, AI7))
OUT = G + '/canh/thuy/lien_hoa_trach/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/thuy/lien_hoa_trach/'
rng = np.random.default_rng(909); moc_chung.rng = rng
W0, D0 = 132., 104.; NUOC = -.34; SAU = -.70
# ======================== bố cục (chép nguyên từ bản phác) ========================
def bau(cx, cz, a, b, t=0., le=.05, n=60): return [(cx + math.cos(k) * (a * (1 + le * math.sin(5 * k + cx)) + t), cz + math.sin(k) * (b * (1 + le * math.cos(4 * k + cz)) + t)) for k in [i * 2 * math.pi / n for i in range(n)]]
DAO = [(0, -21, 17, 7.6), (0, 20.6, 18, 8), (-26, -.6, 10.6, 13), (26, -.6, 10.6, 13)]; BAI = [(-34, 24.4, 8, 5.6), (34, 24.4, 8, 5.6)]; TAM = (0, -.6, 5.4, 5.2); NG = 2.4
NOI = [[(-31, 11), (-24, 12), (-28, 20), (-36, 20)], [(31, 11), (24, 12), (28, 20), (36, 20)], [(-28, 21), (-15, 18.8), (-15, 24), (-28, 26)], [(28, 21), (15, 18.8), (15, 24), (28, 26)]]      # chỗ nông nối đảo với bãi bùn
CAU = [((-12.4, -17.6), (-20.6, -10), 4), ((12.4, -17.6), (20.6, -10), 4), ((-20.6, 9), (-12.8, 16.6), 4), ((20.6, 9), (12.8, 16.6), 4), ((0, 14), (0, 3.6), 3.4), ((-66, -.6), (-35, -.6), 5.4), ((66, -.6), (35, -.6), 5.4)]
DINH = (0., -1.4, 3.4, 3.2)                                                                    # tâm x, tâm z, bán kính x, z của nền đình tám cạnh
BUI = [(-9, -25.4, 1.3), (8, -26, 1.4), (13.4, -22.6, 1.1), (-14.6, -22.6, 1), (-33, -8.4, 1.3), (33.4, -7.8, 1.3), (-33.2, 6.6, 1.2), (33, 7, 1.2), (-14, 24, 1.2), (13.6, 24.6, 1.3), (-5, 26.4, 1.1), (6, 26.2, 1), (-19, -5.6, 1), (19, 5, 1)]
DEN_C = [(-17, -19.6), (17, -19.6), (-34.4, -4.4), (34.4, -4.4), (-34.4, 3.4), (34.4, 3.4), (-3, 14.6), (3, 14.6), (-20, 13.4), (20, 13.4)]
QUAI = {'cua_dong': [(-37, 22), (-31.4, 22.6), (-36, 27), (-30.4, 27), (37, 22), (31.4, 22.6), (36, 27), (30.4, 27), (-27, 14), (27, 14)], 'ech_dong': [(-28, -8), (-22, 3.4), (28, -8.6), (22.4, -4.4), (-7.6, 18.4), (8, 23), (4.6, -23.4), (-4.4, -18.4)],
        'ran_nuoc': [(-30, 5.4), (-23, -4.6), (30, 5.4), (-10.6, -21.6), (10.4, -20), (-10, 23.6), (8.6, 17.6)], 'yeu_ngu': [(-9.7, -10.8), (9.5, -11.0), (-9.5, 9.4), (9.4, 10.1), (-22.8, -17.7), (21.0, -18.6), (-21.3, 26.4), (21.3, 26.4)]}
LOI = [[(-20.6, 9), (-22, 0), (-20.6, -10), (-12.4, -17.6), (0, -19), (12.4, -17.6), (20.6, -10), (22, 0), (20.6, 9), (12.8, 16.6), (0, 18), (-12.8, 16.6), (-20.6, 9)], [(0, 18), (0, 14)], [(-22, 0), (-35, -.6)], [(22, 0), (35, -.6)]]
bac_z = lambda x: -32.4 + .7 * np.sin(np.asarray(x) * .35) + .5 * np.sin(np.asarray(x) * .83 + 1)              # mép bờ bắc (cảnh nền)
BAC = [(x, float(bac_z(x))) for x in np.arange(-72, 72.1, .75)] + [(72, -64), (-72, -64)]
BUN_CANH = [[(e * 74, -31), (e * 54, -30.4), (e * 46, -29), (e * 40, -28), (e * 36, -22), (e * 40, -18), (e * 46, -17), (e * 54, -16), (e * 74, -15.4)] for e in (-1, 1)]
def goc_cau(a, b, w):
    L = math.dist(a, b); u = ((b[0] - a[0]) / L, (b[1] - a[1]) / L); n = (-u[1] * w / 2, u[0] * w / 2); return [(a[0] + n[0], a[1] + n[1]), (b[0] + n[0], b[1] + n[1]), (b[0] - n[0], b[1] - n[1]), (a[0] - n[0], a[1] - n[1])]
def gan_d(X, Z, ds):
    d = np.full(np.shape(X), 999., np.float32)
    for (a, b), (c_, e) in zip(ds, ds[1:]): vx, vz = c_ - a, e - b; t = np.clip(((X - a) * vx + (Z - b) * vz) / (vx * vx + vz * vz), 0, 1); d = np.minimum(d, np.hypot(X - a - t * vx, Z - b - t * vz))
    return d
muot = lambda ds: [tuple(p) for p in cong_muot(ds, .6)]
BUN_CANH = [muot(q) for q in BUN_CANH]

# ======================== lưới nước, độ cao (0.125 một ô) ========================
BX0, BZ0, BW, BD, BS = -70., -60., 140., 112., .125; bh, bw = round(BD / BS), round(BW / BS); by, bx = np.mgrid[0:bh, 0:bw]; bx, bz = ((bx + .5) * BS + BX0).astype(np.float32), ((by + .5) * BS + BZ0).astype(np.float32)
def na(ds):
    im = Image.new('L', (bw, bh)); D = ImageDraw.Draw(im); [D.polygon([((x - BX0) / BS, (z - BZ0) / BS) for x, z in V], fill=1) for V in ds]; return np.array(im) > 0
co_dau = lambda m: ((nd.distance_transform_edt(m) - nd.distance_transform_edt(~m)) * BS).astype(np.float32)      # > 0 trong mặt nạ
co_ = na([bau(*v, n=160) for v in DAO] + [bau(*TAM, n=160), BAC]); bun_ = na([bau(*v, le=.08, n=160) for v in BAI] + BUN_CANH); cau_ = na([goc_cau(*q) for q in CAU]); nong_ = na([bau(*v, t=NG, n=160) for v in DAO + BAI] + NOI)
SDC, SDM, SDN, SDQ = co_dau(co_), co_dau(bun_), co_dau(nong_), co_dau(cau_); DI = co_dau(nong_ | cau_ | na([bau(*TAM, n=160)])); SDL = np.maximum(SDC, SDM)      # cỏ, bùn, thềm nông, cầu; DI: chỗ người đi được
CAO_ = np.maximum(np.interp(SDC, [-1.4, -.35, 0], [SAU, -.55, 0]), np.interp(SDM, [-1.6, 0, 1.6], [SAU, NUOC, 0])); CAO_ = nd.gaussian_filter(CAO_, .8); CAO_[SDC > .1] = 0; CAO_[cau_] = 0
def tra(A, x, z): u, v = np.clip((np.asarray(z) - BZ0) / BS - .5, 0, bh - 1), np.clip((np.asarray(x) - BX0) / BS - .5, 0, bw - 1); return nd.map_coordinates(A, [np.atleast_1d(u), np.atleast_1d(v)], order=1)
tr1 = lambda A, x, z: float(tra(A, x, z)[0]); cao_d = lambda x, z: round(tr1(CAO_, x, z), 3)
Image.fromarray(np.round(np.clip(-CAO_, 0, 1) * 255).astype(np.uint8)).save(OUT + 'cao_thap.png')                                                       # canh/mat_cao_anh.gd đọc
# ======================== bản đồ nước: r sát bờ, g nông, b lặng ========================
_g = np.random.default_rng(31); _nh = nd.zoom(_g.standard_normal((bh // 20 + 2, bw // 20 + 2)), 20, order=3)[:bh, :bw]; _nh /= _nh.std()
_sn = np.maximum(SDN, SDL + .7); g_ = np.where(_sn > 0, np.clip(.43 + .11 * np.clip(_sn / .8, 0, 1), 0, .54), .11 + .32 * np.exp(np.minimum(_sn, 0) / 1.1)) + .012 * _nh; r_ = np.clip(1 + SDL / 1.5, 0, 1); r_[SDL > 0] = 1
Image.fromarray((np.dstack([nd.gaussian_filter(r_, 1.6), np.clip(nd.gaussian_filter(g_, 2.4), 0, .55), np.ones_like(r_)]) * 255).astype(np.uint8)).resize((bw // 2, bh // 2), Image.BOX).save(OUT + 'ban_do_nuoc.png')

# ======================== mặt đất ========================
H_, W_ = round(D0 / U), round(W0 / U)
def ve_nen():
    yy, xx = np.mgrid[0:H_, 0:W_].astype(np.float32); X, Z = (xx + .5) * U - W0 / 2, (yy + .5) * U - D0 / 2; r = np.random.default_rng(5)
    def nh(sg, c=4): n = nd.gaussian_filter(r.standard_normal((H_ // c + 1, W_ // c + 1)), sg); return np.kron(n / n.std(), np.ones((c, c)))[:H_, :W_].astype(np.float32)
    pz = lambda A: nd.zoom(A[round((-D0 / 2 - BZ0) / BS):round((D0 / 2 - BZ0) / BS), round((-W0 / 2 - BX0) / BS):round((W0 / 2 - BX0) / BS)], (H_ / round(D0 / BS), W_ / round(W0 / BS)), order=1)[:H_, :W_]
    n0, n1, n2, n3 = nh(9), nh(4), nh(1.6), nh(1.2, 2); sc, sm = pz(SDC), pz(SDM)
    a = co(H_, W_).astype(np.float32) * np.array((1.38, 1.36, 1.06), np.float32); s_ = n0 + .4 * n1 > .75; a[s_] *= np.array((1.10, 1.06, 1.10), np.float32); s_ = n0 + .4 * n1 < -.9; a[s_] *= np.array((.90, .95, .92), np.float32)
    s_ = sc + .16 * n1 + .08 * n2 < .62; a[s_] *= np.array((1.08, 1.05, .95), np.float32); s_ = (sc + .07 * n1 + .06 * n2 < .46); a[s_] *= .72; s_ = (sc + .07 * n1 + .06 * n2 < .38); a[s_] = np.array((226, 164, 98), np.float32) * (1 + .05 * n2[s_])[:, None]      # viền đất ở mép đảo
    # lối mòn: đất cát lộ ra ở đầu cầu, trước đình, thưa dần giữa đảo
    dl = np.min([pz(gan_d(bx, bz, ds)) for ds in LOI], 0); dau = np.min([np.hypot(X - x, Z - z) for q in CAU for x, z in [min((q[0], q[1]), key=lambda p: abs(p[0])) if abs(q[0][0]) > 60 else q[0], q[1]] if abs(x) < 50], 0)
    k = np.clip(1.15 - dl / 1.5, 0, 1) * np.clip(1.25 - dau / 6.5, .22, 1) + np.clip(1 - dau / 3.4, 0, 1) * .55 + .16 * n1 + .12 * n2; DAT_ = np.array((232, 184, 120), np.float32) * (1 + .035 * n1 + .025 * n2)[..., None]
    s_ = (k > .60) & (sc > 0); a[s_] = DAT_[s_]; s_ = (k > .60) & (k < .68) & (sc > 0); a[s_] *= .86; s_ = (k > .52) & (k <= .60) & (sc > 0) & (n3 > 0); a[s_] = a[s_] * .6 + np.array((196, 166, 90), np.float32) * .4
    d_ = np.hypot(X / 1., (Z + 1.4)); s_ = (d_ < 5.) & (d_ + .16 * n1 < 4.3); a[s_] = np.array((206, 178, 132), np.float32) * (1 + .04 * n2[s_])[:, None]                                          # nền đất nện quanh đình
    # bùn: nâu ẩm, càng sát nước càng sẫm và bóng
    B = np.array([(112, 78, 54), (132, 92, 64), (150, 106, 74), (168, 122, 86)], np.float32)[np.digitize(n0 * .5 + n1 * .5 + n2 * .35, (-.7, .15, 1.0))]; u = sm + .22 * n1 + .1 * n2; B[u < 1.7] *= .86; B[u < .8] *= .84; s_ = (np.abs(u - 1.7) < .05) & (n3 > -.4); B[s_] = B[s_] * .5 + np.array((206, 176, 140), np.float32) * .5
    s_ = (n0 - .5 * n1 > 1.55) & (sm > 1.2); B[s_] = np.array((86, 92, 92), np.float32); s_ = (np.abs(n0 - .5 * n1 - 1.55) < .05) & (sm > 1.2); B[s_] = np.array((92, 62, 44), np.float32)          # vũng nước đọng
    s_ = sm > sc; a[s_] = B[s_]; im = Image.fromarray(np.dstack([a.clip(0, 255), np.full((H_, W_), 255.)]).astype(np.uint8)); D = ImageDraw.Draw(im); px = lambda x, z: ((x + W0 / 2) / U, (z + D0 / 2) / U); g = np.random.default_rng(8); moc('nen: mau')
    dem = 0
    while dem < 1700:                                                                             # hoa dại, sỏi, búi cỏ trên đảo
        x, z = g.uniform(-64, 64), g.uniform(-50, 30);
        if tr1(SDC, x, z) < .5 or (z < -34 and g.random() < .5): continue
        dem += 1; X_, Y_ = map(round, px(x, z)); t = g.random()
        if t < .42: q = ((96, 138, 40), (206, 222, 96))[int(g.integers(2))]; [D.line([X_ + i * 2, Y_, X_ + i * 2 + int(g.integers(-1, 2)), Y_ - int(g.integers(3, 6))], fill=q) for i in range(3)]
        elif t < .80: q = ((255, 250, 240), (250, 190, 214), (255, 226, 110), (170, 190, 250))[int(g.integers(4))]; D.rectangle([X_, Y_ + 2, X_ + 2, Y_ + 3], fill=(104, 144, 44)); D.rectangle([X_, Y_, X_ + 2, Y_ + 1], fill=q); D.rectangle([X_ + 1, Y_ - 1, X_ + 1, Y_ + 2], fill=q); D.point([X_ + 1, Y_], fill=(240, 180, 60))
        else: w = int(g.integers(3, 7)); D.ellipse([X_, Y_ + 1, X_ + w, Y_ + w * .7 + 1], fill=(110, 130, 48)); D.ellipse([X_, Y_, X_ + w - 1, Y_ + w * .6], fill=((186, 184, 176), (160, 158, 154))[int(g.integers(2))])
    dem = 0
    while dem < 260:                                                                              # hang cua, vụn vỏ, vết chân cua trên bùn
        x, z = g.uniform(-60, 60), g.uniform(-32, 34)
        if tr1(SDM, x, z) < 1.1: continue
        dem += 1; X_, Y_ = map(round, px(x, z)); t = g.random()
        if t < .16: w = int(g.integers(9, 15)); D.ellipse([X_ - w, Y_ - w * .6, X_ + w, Y_ + w * .6], fill=(176, 130, 92)); D.ellipse([X_ - w * .62, Y_ - w * .36, X_ + w * .62, Y_ + w * .36], fill=(44, 28, 22)); [D.ellipse([X_ + dx, Y_ + dy, X_ + dx + 3, Y_ + dy + 2], fill=(186, 140, 100)) for dx, dy in ((-w - 5, 3), (w + 3, -2), (w, 6), (-w - 2, -6))]
        elif t < .5: go = g.uniform(0, 6.28); [D.rectangle([X_ + i * 5 * math.cos(go) + e * 4 * math.sin(go), Y_ + i * 3 * math.sin(go) - e * 3 * math.cos(go), X_ + i * 5 * math.cos(go) + e * 4 * math.sin(go) + 1, Y_ + i * 3 * math.sin(go) - e * 3 * math.cos(go)], fill=(92, 62, 44)) for i in range(7) for e in (-1, 1)]
        else: q = ((224, 206, 180), (188, 170, 150), (96, 116, 60))[int(g.integers(3))]; D.rectangle([X_, Y_, X_ + int(g.integers(2, 5)), Y_ + 1], fill=q)
    im.convert('RGB').save(OUT + 'nen_phu.png'); moc('nen')
def ve_day():                                                                                     # đáy hồ: cát ở thềm nông, bùn xanh ở chỗ sâu
    q = 12; h, w = round(BD * q), round(BW * q); r = np.random.default_rng(45); n = nd.zoom(r.standard_normal((h // 60 + 2, w // 60 + 2)), 60, order=1)[:h, :w]; n2 = np.kron(r.standard_normal((h // 2 + 1, w // 2 + 1)), np.ones((2, 2)))[:h, :w]
    s = nd.zoom(_sn, (h / bh, w / bw), order=1)[:h, :w]; t = np.clip(.5 + s / 2.2, 0, 1)[..., None]; k = 1 + .06 * np.round(n * 2) / 2 + .035 * n2; im = Image.fromarray(((np.array((222., 208, 156)) * t + np.array((116., 138, 108)) * (1 - t)) * k[..., None]).clip(0, 255).astype(np.uint8)).convert('RGBA')
    D = Image.open(AI8 + 'day_kenh.png').convert('RGBA'); O = [(lambda b: b.crop(b.getbbox()))(D.crop((80 * i, 80 * j, 80 * i + 80, 80 * j + 80))) for j in (0, 1) for i in (0, 1, 2)]; V = []
    for _ in range(5200):
        X, Y = r.uniform(-62, 62), r.uniform(-34, 44)
        if tr1(SDL, X, Y) < -.3: V.append((Y, X, r.choice(6, p=(.30, .20, .05, .24, .17, .04)), r.uniform(.2, .46)))
    for Y, X, l, t in sorted(V):
        o = O[l]; t *= .45 if l == 5 else .8 if l > 2 else 1.; w_, h_ = max(5, round(o.width * t)), max(5, round(o.height * t * (1.2 if l < 3 else .7))); o = (ImageOps.mirror(o) if r.random() < .5 else o).resize((w_, h_), Image.LANCZOS); a = np.array(o); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); o = Image.fromarray(a); im.paste(o, (round((X - BX0) * q) - w_ // 2, round((Y - BZ0) * q) - h_), o)
    im.convert('RGB').save(OUT + 'day_ho.png'); moc('day ho')
Image.new('RGBA', (8, 8), (0, 0, 0, 0)).save(OUT + 'nen.png')
if not (os.environ.get('GIU_NEN') and os.path.exists(OUT + 'nen_phu.png') and os.path.exists(OUT + 'day_ho.png')): ve_nen(); ve_day()
here = os.path.dirname(os.path.abspath(__file__)); chay = lambda t: exec(open(os.path.join(here, t), encoding='utf8').read(), globals())
if not os.environ.get('CHI_NEN'): chay('thuy_lien_hoa_do.py'); chay('thuy_lien_hoa_dat.py')
