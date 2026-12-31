# Phần đồ 3D của tools/hoa_phe_tich_co_quoc.py: mặt cát, tường thành, cổng ngói đỏ, tháp nghiêng, bích họa, cổng vòm, cột đá, đài nước cạn, hầm mộ, nhà đổ, giàn nho khô, bình vỡ.
moc('bat dau do')
from PIL import ImageOps, ImageFilter
class _A: n = 1.
HX0, HX1, HZ0, HZ1, HSAU = 42.5, 49.5, -4.6, 2.4, 1.9                                         # lòng hầm mộ; lún lưới cát xuống dưới bậc thang
LOM[(bx > HX0 - .3) & (bx < HX1 + .3) & (bz > HZ0 - .3) & (bz < HZ1 - .2)] = -6.
muon('hoa_hoang_sa_do.py', '# ======================== mặt cát: kéo đỉnh', '# ======================== núi đá đỏ')
AP = HOA + 'phe_tich_co_quoc/ai/'; AIS = HOA + 'hoang_sa/ai/'; hs = lambda k: anh(k, AIS); ap = lambda k: Image.open(HOA + 'phuong_hoang_son/ai/' + k + '.png').convert('RGBA'); a9_ = lambda k: Image.open(HOA + 'pho_da_do/ai/' + k + '.png').convert('RGBA')
GOC = Image.open(HOA + 'phe_tich_co_quoc/anh_goc.png').convert('RGB'); GKHO = toi(GO_X, (.80, .80, .74)); DAY_ = phang((150, 112, 74)); dk = lambda a: Image.fromarray(np.dstack([a[..., :3].clip(0, 255), a[..., 3]]).astype(np.uint8))
VT = [van_da(ap('vach_2'), (112., 70, 58), (178., 118, 84), (226., 172, 126)), van_da(ap('vach_2').transpose(Image.FLIP_LEFT_RIGHT).crop((40, 0, 256, 160)), (120., 76, 60), (186., 124, 88), (230., 178, 132))]; DINH = (220., 172, 126)

# ======================== khối tường, cổng, tháp: hình PixelLab vẽ theo ảnh gốc, dựng dày thành khối ========================
def nap(t, tl, o=None, chan=12, bac=0, lat=False, giua=(180, 122, 88), ep=.92, bo=None):             # -> (ảnh, chân kéo dài xuống dưới cát); giua: đưa màu đá về cùng một sắc cho mọi khối
    im = Image.open(AP + t + '.png').convert('RGBA'); im = im.crop(o) if o else im
    a = np.array(im).astype(float); a[a[..., 3] < 128] = 0
    if bo is not None: bo(a)
    im = Image.fromarray(a.astype(np.uint8)); im = im.crop(im.getbbox()); im = ImageOps.mirror(im) if lat else im; a = np.array(im).astype(float); al = a[..., 3] > 0; l = lum(a); da = al & (l > 60) & (a[..., 0] < a[..., 1] * 2.0); md = np.median(a[da][:, :3], 0); k = np.array(giua) / md; k = 1 + (k - 1) * ep; do = al & (a[..., 0] >= a[..., 1] * 2.0); a[al & ~do, :3] *= k; a[do, :3] *= k ** .4
    toi_ = al & (lum(a) < 46); a[toi_, :3] = a[toi_, :3] * .6 + np.array((74, 42, 40)) * .5                                                                        # viền đen của máy vẽ nhạt lại cho hợp ảnh chung
    w, h = round(im.width * tl), round(im.height * tl); A = a[..., 3:] / 255; big = np.dstack([a[..., :3] * A, A * 255]); r = lambda c: np.array(Image.fromarray(big[..., c].astype(np.float32)).resize((w, h), Image.BOX if tl < .9 else Image.NEAREST)); al2 = r(3) / 255; c = np.stack([r(i) for i in range(3)], -1) / np.maximum(al2, .05)[..., None]
    c += (c - nd.gaussian_filter(c, (.8, .8, 0))) * .55; m = al2 > .5; a = np.dstack([c, m * 255.]); 
    if bac:                                                                                    # đỉnh tường sứt theo từng viên đá, không thoai thoải từng pixel
        c0, k = 0, 0; g = np.random.default_rng(w)
        while c0 < w:
            c1 = min(w, c0 + int(g.integers(bac - 3, bac + 4))); T = [np.flatnonzero(m[:, i])[0] for i in range(c0, c1) if m[:, i].any()]
            if T:
                t_ = int(np.median(T)); m[:t_, c0:c1] = False
                for i in range(c0, c1):
                    q = np.flatnonzero(m[:, i])
                    if len(q) and q[0] > t_: a[t_:q[0], i, :3] = a[q[0]:2 * q[0] - t_, i, :3][:q[0] - t_][::-1] if 2 * q[0] - t_ <= h else a[q[0], i, :3]; m[t_:q[0], i] = True
            c0 = c1
        a[..., 3] = m * 255.
    v = m & ~nd.binary_erosion(m, border_value=1); a[v, :3] *= .82
    a = np.concatenate([a, a[-1:-chan - 1:-1]]); a[..., :3] = np.round(a[..., :3] / 5) * 5; return dk(a), chan
TREN_ = mat_dinh((222, 174, 128), 17, 96); HONG_ = toi(VT[0], (.86, .82, .82))
muon('hoa_con_cat_hat_do.py', 'def dung(k, im, chan, day):', 'da_a = cat(')
TG = 'tuong'; dung('tuong_1', *nap(TG, .72, bac=13, o=(12, 0, 262, 211)), 1.5); dung('tuong_2', *nap(TG, .72, bac=13, o=(262, 0, 521, 211)), 1.5); dung('tuong_3', *nap(TG, .72, bac=13, o=(62, 0, 330, 211), lat=True), 1.5)
dung('cong_bac', *nap('cong', .88), 2.0); dung('bich_hoa', *nap('bich_hoa', .80, bac=13), 1.6); dung('vom_nho', *nap('vom_nho', .82), 1.3)
dung('thap_t', *nap('thap_t', .76, lat=True), 3.0); dung('thap_d', *nap('thap_d', .80), 3.0); dung('nha_do', *nap('nha_do', .74, bac=13), 1.2)
dung('tuong_thap_a', *nap('nha_do', .74, bac=13, o=(212, 118, 396, 224)), 1.2); dung('tuong_thap_b', *nap('nha_do', .74, bac=13, o=(212, 130, 396, 224), lat=True), 1.2); dung('tuong_thap_c', *nap('bich_hoa', .76, bac=13, o=(330, 60, 420, 200)), 1.2); dung('tuong_thap_d', *nap('vom_nho', .84, bac=13, o=(196, 60, 300, 204)), 1.2)
moc('tuong thap')

# ======================== chất đá lấy từ ảnh gốc ========================
def phang_sang(o, w=None, sg=13, mau=None):                                                   # cắt một mảnh ảnh gốc, bỏ sáng tối vẽ sẵn, lật nối cho liền mạch
    a = np.array(GOC.crop(o)).astype(float); l = nd.gaussian_filter1d(nd.gaussian_filter1d(lum(a), sg, axis=1, mode='nearest'), 30, axis=0, mode='nearest'); a *= (np.median(l) / l)[..., None]
    if mau is not None: a *= np.array(mau) / np.median(a.reshape(-1, 3), 0)
    a = np.concatenate([a, a[:, ::-1]], 1); a = np.concatenate([a, a[::-1]], 0); return Image.fromarray(np.dstack([a.clip(0, 255), np.full(a.shape[:2], 255.)]).astype(np.uint8))
RC = 1.12
def boc(o, R, mau, lech=0., doi=False):                                                       # quấn mảnh ảnh nhìn thẳng của cột thành vân đủ một vòng: nhìn từ trước vào giống hệt ảnh gốc
    a = np.array(GOC.crop(o)).astype(float); l = nd.gaussian_filter1d(nd.gaussian_filter1d(lum(a), 9, axis=1, mode='nearest'), 26, axis=0, mode='nearest'); a *= ((np.median(l) / l) ** .85)[..., None]; k = lum(a); k = (k / np.median(k))[..., None]; mau = np.array(mau, float); a = np.where(k < 1, np.array((92., 56, 46)) + (mau - np.array((92., 56, 46))) * np.clip((k - .35) / .65, 0, 1), mau + (np.array((246., 216, 172)) - mau) * np.clip((k - 1) / .42, 0, 1)); a = np.concatenate([a, a[::-1]], 0) if doi else a
    n = round(2 * math.pi * R / U) + 3; t = np.arange(n) / (n - 3) * 2 * math.pi + lech; w = a.shape[1]; x = ((np.sin(t) * .97 + 1) / 2 * (w - 1)).round().astype(int); a = a[:, x]; return Image.fromarray(np.dstack([a.clip(0, 255), np.full(a.shape[:2], 255.)]).astype(np.uint8))
DAC = (214, 172, 128); THAN = boc((452, 522, 499, 578), RC, DAC, 0, True); THAN_N = boc((447, 554, 501, 654), RC, DAC); THAN_X = boc((1045, 578, 1105, 680), RC * 1.06, DAC); DAU_ = boc((1040, 521, 1111, 553), RC * 1.36, (206, 160, 118)); KEM = mat_dinh((232, 200, 160), 5, 80)
def gach_da(w, h, mau, hg, rg, seed): return gach(w, h, mau, hg, rg, seed)
BE_ = gach_da(200, 80, (188., 150, 116), 14, 25, 6); BE_T = mat_dinh((222, 186, 146), 8, 90); XAM = gach_da(300, 120, (182., 152, 134), 13, 30, 12); XAM_T = mat_dinh((208, 180, 158), 9, 120); TOI_ = phang((30, 20, 28))
def vong(m, x, z, rs, tex, n=26, dinh=None):                                                  # như tien, cho phép mỗi vòng nhấp nhô: rs [(r, y hoặc hàm(góc))]
    th = np.linspace(0, 2 * math.pi, n + 1); P_ = np.zeros((len(rs), n + 1, 3)); uv = np.zeros((len(rs), n + 1, 2)); s = 0.; t2 = None; Y = [np.array([y(t) for t in th]) if callable(y) else np.full(n + 1, float(y)) for _, y in rs]; L = [0.]
    for i in range(1, len(rs)): L.append(L[-1] + math.hypot(rs[i][0] - rs[i - 1][0], Y[i].mean() - Y[i - 1].mean()) * .839 / U)
    ngang = max(12, round(2 * math.pi * max(r for r, _ in rs) / U)); t2 = lat2(tex, ngang + 2, L[-1] + 12) if tex.height < L[-1] + 12 else lat2(tex.crop((0, round(tex.height - L[-1] - 12), tex.width, tex.height)), ngang + 2, round(L[-1] + 12))
    for i, (r, _) in enumerate(rs): P_[i] = np.stack([x + r * np.sin(th), Y[i], z + r * np.cos(th)], -1); uv[i] = np.stack([np.linspace(0, ngang, n + 1), np.clip(t2.height - 1 - L[i] - (Y[i] - Y[i].mean()) * .839 / U, 0, t2.height - 1)], -1)
    luoi(m, P_, t2, uv)
def nap_tron(m, x, z, r, y, tex, n=26, sau=0.):                                               # nắp trên: vòng ngoài theo y(góc), tâm lõm sau
    th = np.linspace(0, 2 * math.pi, n + 1); Y = np.array([y(t) for t in th]) if callable(y) else np.full(n + 1, float(y)); w = round(2 * r / U) + 4; t2 = lat2(tex, w, w); P_ = np.zeros((3, n + 1, 3)); uv = np.zeros((3, n + 1, 2))
    for i, f in enumerate((1., .55, .02)): P_[i] = np.stack([x + r * f * np.sin(th), Y * f + (Y.mean() - sau) * (1 - f), z + r * f * np.cos(th)], -1); uv[i] = np.stack([w / 2 + r * f / U * np.sin(th), w / 2 + r * f / U * np.cos(th)], -1)
    luoi(m, P_, t2, uv)
def vo_(seed, k, lech=0.):                                                                     # mép gãy răng cưa
    g = np.random.default_rng(seed); p = g.uniform(0, 6.28, 3); return lambda t: k * (.55 * math.sin(t + p[0]) + .30 * math.sin(3 * t + p[1]) + .15 * math.sin(7 * t + p[2]))
def be_cot(m, R):
    e = R * 1.62; hop6(m, -e, e, -.1, .62, e, -e, BE_, BE_T); e2 = R * 1.36; hop6(m, -e2, e2, .62, 1.10, e2, -e2, BE_, BE_T); vong(m, 0, 0, [(R * 1.20, 1.10), (R * 1.26, 1.22), (R * 1.20, 1.38), (R * 1.04, 1.44), (R * 1.02, 1.56)], KEM); return 1.5
def cot_da(k, R, h, seed, dau=True, tex=None):
    m = M(at); y0 = be_cot(m, R); tex = tex or THAN
    if dau:
        vong(m, 0, 0, [(R, y0), (R * .97, y0 + (h - y0) * .5), (R * .90, h)], tex); vong(m, 0, 0, [(R * .90, h - .02), (R * 1.0, h + .06), (R * 1.0, h + .20), (R * .92, h + .26), (R * 1.06, h + .55), (R * 1.30, h + .95), (R * 1.36, h + 1.02)], DAU_)
        e = vo_(seed, .20); y1 = lambda t: h + 1.42 + e(t) * .5; vong(m, 0, 0, [(R * 1.34, h + 1.0), (R * 1.44, h + 1.06), (R * 1.42, y1)], KEM); nap_tron(m, 0, 0, R * 1.42, y1, KEM, sau=-.04)
    else: e = vo_(seed, 1.0); y1 = lambda t: h + e(t); vong(m, 0, 0, [(R, y0), (R * .98, y0 + (h - y0) * .5), (R * .95, y1)], tex); nap_tron(m, 0, 0, R * .95, y1, KEM, sau=.22)
    MH[k] = m
cot_da('cot', RC, 6.2, 1); cot_da('cot_b', RC, 6.0, 4, tex=THAN_N); cot_da('cot_xich', RC * 1.06, 6.4, 7, tex=THAN_X); cot_da('cot_gay_a', RC, 3.6, 11, False, tex=THAN_N); cot_da('cot_gay_b', RC, 2.6, 15, False); cot_da('cot_gay_c', RC, 4.6, 19, False)
def nga_(k, R, L, seed):                                                                       # thân cột ngã nằm ngang
    m = M(at); e, e2 = vo_(seed, .30), vo_(seed + 3, .34); vong(m, 0, 0, [(R, lambda t: e2(t)), (R * .98, L * .5), (R * .95, lambda t: L + e(t))], THAN); nap_tron(m, 0, 0, R * .95, lambda t: L + e(t), KEM, sau=.12)
    i1 = len(m.v); nap_tron(m, 0, 0, R, lambda t: -e2(t), KEM, sau=.12); m.v[i1:] = [np.array((p[0], -p[1], -p[2])) for p in m.v[i1:]]; m.n[i1:] = [(n[0], -n[1], -n[2]) for n in m.n[i1:]]
    m.v = [np.array((p[1] - L / 2, R * .90 - p[0], p[2])) for p in m.v]; m.n = [(n[1], -n[0], n[2]) for n in m.n]; MH[k] = m
nga_('cot_nga_a', .92, 4.6, 3); nga_('cot_nga_b', .92, 3.4, 8)
m = M(at); SX, SX2 = phang((66, 58, 68)), phang((112, 104, 112)); g = np.random.default_rng(2); ds = [(1.9 + .40 * i, .56 * math.exp(-i * .9) + .10, .55 + .75 * math.sin(i * .42) + .06 * i) for i in range(11)]                                                    # đoạn xích sắt gỉ kéo từ chân cột ra
for i, (x, y, z) in enumerate(ds):
    d = np.array(ds[min(i + 1, 10)]) - np.array(ds[max(i - 1, 0)]); a = math.atan2(d[2], d[0]); nam = i % 2 == 0; P_ = []
    for t in np.linspace(0, 2 * math.pi, 11): u, v = .30 * math.cos(t), .17 * math.sin(t); P_.append((x + u * math.cos(a) - (v * math.sin(a) if nam else 0), max(.07, y + (0 if nam else v * .7 + .10) + .02 * math.sin(t)), z + u * math.sin(a) + (v * math.cos(a) if nam else 0)))
    ong(m, P_, [.062] * 11, SX if i % 3 else SX2, 5)
MH['xich'] = m

# ======================== đài nước cạn giữa sân tròn ========================
m = M(at); TH_ = gach_da(620, 40, (204., 166, 128), 16, 22, 5); n8 = 40
vong(m, 0, 0, [(3.86, -.1), (3.86, .30), (3.74, .34), (3.74, .96)], TH_, n8); th = np.linspace(0, 2 * math.pi, n8 + 1); mep = lat2(gach_da(420, 16, (228., 194, 156), 16, 20, 7), 580, 16)
def vanh(r0, r1, y0, y1, tex): P_ = np.array([[(r * math.sin(t), y, r * math.cos(t)) for t in th] for r, y in ((r0, y0), (r1, y1))]); uv = np.array([[(i * (tex.width - 1) / n8, v) for i in range(n8 + 1)] for v in (tex.height - 1, 0)]); luoi(m, P_, tex, uv)
vanh(3.84, 3.16, 1.0, 1.0, mep); vanh(3.74, 3.84, .94, 1.0, mep); vanh(3.16, 3.10, 1.0, .20, lat2(BE_, 580, 22)); nap_tron(m, 0, 0, 3.12, .20, phang((212, 164, 108)), n8)
vong(m, 0, 0, [(1.15, .18), (1.15, .62), (.92, .70), (.62, .86), (.54, 1.5), (.60, 1.9), (.80, 2.0), (1.0, 2.1)], KEM); hoa = lambda r, k: (lambda t: r)                                                                       # trụ giữa
P_ = np.zeros((6, 49, 3)); uv = np.zeros((6, 49, 2)); tb = lat2(KEM, 230, 60)
for i, (r, y) in enumerate(((.86, 2.05), (1.35, 2.34), (1.66, 2.80), (1.70, 3.02), (1.46, 2.98), (.30, 2.46))):
    for j, t in enumerate(np.linspace(0, 2 * math.pi, 49)): c = abs(math.sin(4 * t)); k = 1 + (.10 * c - .07) * min(1, i / 2) * (1 if i < 5 else 0); P_[i, j] = (r * k * math.sin(t), y + (.16 * c if i in (2, 3, 4) else 0), r * k * math.cos(t)); uv[i, j] = (j * 229 / 48, 59 - i * 11)
luoi(m, P_, tb, uv); dia(m, .72, 2.62, phang((206, 156, 104)), 14); MH['dai_nuoc'] = m

# ======================== hầm mộ: bậc thang đi xuống, tường quanh, bốn trụ lửa ========================
m = M(at); W0_, S_ = HX1 - HX0, HZ1 - HZ0; n = 9; b_, h_ = (S_ - .9) / n, HSAU / n; HCX = (HX0 + HX1) / 2; a_ = W0_ / 2; Z1 = S_ / 2; Zz = lambda i: Z1 - i * b_      # gốc ở tâm lòng hầm
MB, MT = gach_da(200, 12, (170., 142, 126), 12, 44, 3), gach_da(200, 26, (206., 176, 154), 26, 44, 9); tm = lambda i: max(.30, 1 - .072 * i)
_qa(m, toi(MT, (1.02, 1, 1)), (-a_, .02, Z1 + .35), (a_, .02, Z1 + .35), (a_, .02, Zz(0)), (-a_, .02, Zz(0)), (0, 1, 0))
for i in range(n): y = -h_ * (i + 1); k = (tm(i), tm(i) * .97, tm(i)); _qa(m, toi(lat2(MB, W0_ / U, h_ * .839 / U), k), (a_, y, Zz(i)), (-a_, y, Zz(i)), (-a_, y + h_, Zz(i)), (a_, y + h_, Zz(i)), (0, 0, -1)); _qa(m, toi(lat2(MT, W0_ / U, b_ / U), k), (-a_, y, Zz(i)), (a_, y, Zz(i)), (a_, y, Zz(i + 1)), (-a_, y, Zz(i + 1)), (0, 1, 0)); _qa(m, phang(tuple(np.array((232, 200, 172)) * tm(i))), (-a_, y + .015, Zz(i + 1) + .09), (a_, y + .015, Zz(i + 1) + .09), (a_, y + .015, Zz(i + 1)), (-a_, y + .015, Zz(i + 1)), (0, 1, 0))
_qa(m, TOI_, (-a_, -HSAU, Zz(n)), (a_, -HSAU, Zz(n)), (a_, -HSAU, -Z1), (-a_, -HSAU, -Z1), (0, 1, 0))
for i in range(12):                                                                            # hai vách hầm tối dần về phía trong
    z0, z1 = Z1 - S_ * i / 12, Z1 - S_ * (i + 1) / 12; k = (tm(i * .75) * .9,) * 3; t = toi(lat2(XAM, S_ / 12 / U, HSAU * .839 / U), k)
    for e in (-1, 1): q = [(e * a_, -HSAU, z1), (e * a_, -HSAU, z0), (e * a_, .1, z0), (e * a_, .1, z1)]; q = [q[1], q[0], q[3], q[2]] if e < 0 else q; _qa(m, t, *(q if e < 0 else [q[0], q[1], q[2], q[3]]), (-e, 0, 0))
CT = -.95; _qa(m, toi(lat2(XAM, W0_ / U, 60), (.46, .42, .48)), (-a_, -HSAU, -Z1), (a_, -HSAU, -Z1), (a_, .1, -Z1), (-a_, .1, -Z1), (0, 0, 1))      # khung cửa hầm nhô khỏi mặt đất
hop6(m, -1.45, 1.45, -HSAU, .95, -Z1 + .06, -Z1, TOI_)
for e in (-1, 1): hop6(m, *sorted((e * 1.45, e * 2.35)), -HSAU, 1.0, -Z1 + .42, -Z1 - 1.5, XAM, XAM_T); hop6(m, *sorted((e * 1.45, e * 1.66)), -HSAU, .95, -Z1 + .52, -Z1 + .40, KEM, KEM)
hop6(m, -2.35, 2.35, .95, 1.75, -Z1 + .42, -Z1 - 1.5, XAM, XAM_T); hop6(m, -2.62, 2.62, 1.75, 2.12, -Z1 + .68, -Z1 - 1.7, KEM, BE_T); tien(m, [(.02, 0), (.30, .02), (.34, .08), (.02, .12)], phang((214, 150, 84)), 14, 30)
i0 = len(m.v) - 14 * 3 * 6
for i in range(i0, len(m.v)): p = m.v[i]; m.v[i] = np.array((p[0], 1.36 - p[2], -Z1 + .42 + p[1])); q = m.n[i]; m.n[i] = (q[0], -q[2], q[1])        # đĩa mặt trời trên lanh tô
g = np.random.default_rng(6)
def bo(x0, x1, z0, z1, h=.92):                                                                 # tường thấp quanh miệng hầm, nắp đá kem mẻ
    hop6(m, x0, x1, -.2, h, z1, z0, XAM); L = (x1 - x0) if x1 - x0 > z1 - z0 else z1 - z0; ngang = x1 - x0 > z1 - z0; k = max(1, round(L / 1.3))
    for i in range(k): a, b = L * i / k + .02, L * (i + 1) / k - .02; dy = g.uniform(0, .07); o = (x0 + a, x0 + b, h, h + .22 + dy, z1 + .08, z0 - .08) if ngang else (x0 - .08, x1 + .08, h, h + .22 + dy, z0 + b, z0 + a); hop6(m, *o, BE_T, XAM_T)
w = .95; bo(-a_ - w, -a_, -Z1 - .1, Z1); bo(a_, a_ + w, -Z1 - .1, Z1); bo(-a_ - w, -2.35, -Z1 - w, -Z1); bo(2.35, a_ + w, -Z1 - w, -Z1); MH['ham_mo'] = m
m = M(at); hop6(m, -.78, .78, -.1, .30, .78, -.78, BE_, BE_T); hop6(m, -.60, .60, .30, 1.62, .60, -.60, BE_, BE_T); hop6(m, -.36, .36, .56, 1.30, .63, .55, toi(BE_, (.74, .70, .72))); hop6(m, -.76, .76, 1.62, 1.92, .76, -.76, KEM, BE_T); tien(m, [(.40, 1.92), (.46, 2.0), (.62, 2.16), (.66, 2.26), (.58, 2.28), (.50, 2.16)], phang((122, 74, 48)), 14, 40); dia(m, .54, 2.18, DODEN, 14)
for i in range(7): a, q = i * .9, .1 + .05 * i; hop6(m, q * math.cos(a) - .10, q * math.cos(a) + .10, 2.14, 2.26 + .03 * (i % 3), q * math.sin(a) + .09, q * math.sin(a) - .09, CHI if i % 3 else DODEN)
MH['tru_lua'] = m; LOPK = tuple((-.05 - .075 * i, 0, tuple(np.array((138, 96, 86)) * max(0, 1 - i / 7.) ** 1.3 + np.array((26, 14, 46)) * min(1, i / 7.) + np.array((26, 14, 60)) * max(0, i - 12) / 9.)) for i in range(21)); m = M(at)      # vách trong khe nứt
for i, k in enumerate(KHE):
    cx, cz = k['c']; h_, w_ = 252, 336; v, u = np.mgrid[0:h_, 0:w_]; X_, Z_ = cx - 7 + (u + .5) * U, cz - 5.25 + (v + .5) * U; f = khe_f(X_.astype(np.float32), Z_.astype(np.float32), i); g = np.random.default_rng(i)
    for y, e, c in LOPK: n = np.kron(g.random((h_ // 2, w_ // 2)), np.ones((2, 2))); al = (f < e + .05 * n) & (f > -.5); t = np.array(c, float) * (1 + .22 * (n > .8) - .16 * (n < .2))[..., None]; _qa(m, Image.fromarray(np.dstack([t.clip(0, 255), al * 255.]).astype(np.uint8)), (cx - 7, y, cz + 5.25), (cx + 7, y, cz + 5.25), (cx + 7, y, cz - 5.25), (cx - 7, y, cz - 5.25), (0, 1, 0))
MH['khe_vach'] = m; moc('cot, dai, ham')

# ======================== tường khối xếp (chạy bắc nam), đá tảng vụn ========================
MD = np.array(((92, 56, 50), (146, 94, 70), (180, 122, 88), (212, 158, 114), (238, 194, 144)), float)      # viền, tối, giữa, sáng, mép nắng
def mat_vien(w, h, g, tren=False, ko=1.):                                                      # một mặt đá đẽo: loang sáng tối theo mảng, mép trên hứng nắng, mép dưới tối, góc sứt, vài vết nứt ngắn
    w, h = max(3, round(w)), max(3, round(h)); n = nd.gaussian_filter(g.standard_normal((h + 8, w + 8)), (1.5, 2.6))[4:-4, 4:-4]; n = n / (n.std() + 1e-6); b = 3 if tren else 2; a = np.full((h, w), b); a[n > .95] = b + 1; a[n < -1.05] = b - 1
    for _ in range(max(1, w * h // 420)):
        x, y = int(g.integers(1, max(2, w - 2))), int(g.integers(1, max(2, h - 2))); dx = int(g.choice((-1, 1)))
        for k in range(int(g.integers(3, 7))):
            if 0 <= x < w and 0 <= y < h: a[y, x] = 1
            if g.random() < .6: x += dx
            y += 1
    if not tren:
        q = g.random(w); a[0] = np.where(q < .88, 4, 3); a[1] = np.where(q < .5, 4, a[1]); a[-1] = 0; a[-2] = np.where(q < .7, 1, a[-2]); a[:, 0] = np.where(g.random(h) < .6, 3, a[:, 0]); a[:, -1] = 1
    else: a[-1] = 4; a[0] = 2; a[:, 0] = np.where(g.random(h) < .5, 2, a[:, 0]); a[:, -1] = np.where(g.random(h) < .5, 2, a[:, -1])
    c = MD[a] * ko; return dk(np.dstack([c, np.full((h, w), 255.)]))
def khoi_da(m, x, y, z, w, h, d, g, q=None):                                                  # một tảng đá đẽo vuông, hơi lệch, cạnh trên vát
    i0 = len(m.v); c = .07; ko = g.uniform(.93, 1.06); a, b = w / 2, d / 2; hp = h * .839 / U; F = lambda r_: mat_vien(r_ / U, hp, g, False, ko)
    for q_, n_, t_ in (([(-a, y, b), (a, y, b), (a, y + h - c, b), (-a, y + h - c, b)], (0, 0, 1), F(w)), ([(a, y, -b), (-a, y, -b), (-a, y + h - c, -b), (a, y + h - c, -b)], (0, 0, -1), F(w)), ([(a, y, b), (a, y, -b), (a, y + h - c, -b), (a, y + h - c, b)], (1, 0, 0), F(d)), ([(-a, y, -b), (-a, y, b), (-a, y + h - c, b), (-a, y + h - c, -b)], (-1, 0, 0), F(d))): _qa(m, t_, *q_, n_)
    _qa(m, mat_vien(w / U, d / U, g, True, ko), (-a + c, y + h, b - c), (a - c, y + h, b - c), (a - c, y + h, -b + c), (-a + c, y + h, -b + c), (0, 1, 0)); V = phang(MD[4] * ko)
    for A, B, C, E, n_ in (((-a, b), (a, b), (a - c, b - c), (-a + c, b - c), (0, .7, .7)), ((a, b), (a, -b), (a - c, -b + c), (a - c, b - c), (.7, .7, 0)), ((-a, -b), (-a, b), (-a + c, b - c), (-a + c, -b + c), (-.7, .7, 0)), ((a, -b), (-a, -b), (-a + c, -b + c), (a - c, -b + c), (0, .7, -.7))): _qa(m, V, (A[0], y + h - c, A[1]), (B[0], y + h - c, B[1]), (C[0], y + h, C[1]), (E[0], y + h, E[1]), n_)
    xoay_m(m, g.uniform(-4, 4) if q is None else q, x, z, i0)
def tuong_khoi(k, L, cao, seed, day=1.3):                                                      # cao: hàm(0..1) -> số lớp
    m = M(at); g = np.random.default_rng(seed); n = max(2, round(L / 1.45))
    for i in range(n):
        for j in range(max(1, round(cao((i + .5) / n) + g.uniform(-.4, .4)))): khoi_da(m, g.uniform(-.06, .06), -.1 + .78 * j, -L / 2 + (i + .5) * L / n + (.36 if j % 2 else 0) * (i < n - 1), day * g.uniform(.94, 1.04), .78, L / n * .985, g, g.uniform(-1.5, 1.5))
    MH[k] = m
tuong_khoi('tuong_dong', 13.6, lambda t: 5.6 - 3.2 * t + .8 * math.sin(t * 9), 4, 1.5); tuong_khoi('tuong_tay_nha', 5.6, lambda t: 3.4 + .8 * math.sin(t * 7), 7); tuong_khoi('tuong_ngan', 4.0, lambda t: 2.6 - 1.4 * t, 9)
def vien_anh(al):                                                                              # dò viền ngoài của hình rồi bớt điểm: [(cột, hàng)] theo chiều kim đồng hồ trên ảnh
    p = np.pad(al, 1); H, W = al.shape; canh = {}
    for y, x in np.argwhere(p):
        for a, b, k in (((x, y), (x + 1, y), p[y - 1, x]), ((x + 1, y), (x + 1, y + 1), p[y, x + 1]), ((x + 1, y + 1), (x, y + 1), p[y + 1, x]), ((x, y + 1), (x, y), p[y, x - 1])):
            if not k: canh.setdefault(tuple(int(v) for v in a), []).append(tuple(int(v) for v in b))
    vong_ = []
    while canh:
        a0 = a = next(iter(canh)); L = [a]
        while True:
            b = canh[a].pop();
            if not canh[a]: del canh[a]
            a = b
            if a == a0: break
            L.append(a)
        vong_.append(L)
    L = np.array(max(vong_, key=len), float) - 1
    def bot(P, e):
        if len(P) < 3: return P
        d = P[-1] - P[0]; n = np.hypot(*d); k = np.abs(d[0] * (P[:, 1] - P[0, 1]) - d[1] * (P[:, 0] - P[0, 0])) / n if n > 1e-6 else np.hypot(*(P - P[0]).T); i = int(k.argmax()); return np.array([P[0], P[-1]]) if k[i] < e else np.concatenate([bot(P[:i + 1], e)[:-1], bot(P[i:], e)])
    h = len(L) // 2; return np.concatenate([bot(L[:h + 1], 2.4)[:-1], bot(np.concatenate([L[h:], L[:1]]), 2.4)[:-1]])
def khoi_vien(k, im, chan, day):                                                               # hình phẳng dày lên theo viền đã bớt điểm; bề dày bọc bằng vân đá của chính hình đó
    m = M(at); a = np.array(im); H, W = a.shape[:2]; X = lambda c: (c - W / 2) * U; Y = lambda r_: (H - r_ - chan) * U * DOC; z = day / 2; ax, ay = at.patch(im); uv = (ax + .02, ay + .02, ax + W - .02, ay + H - .02)
    m.quad((X(0), Y(H), z), (X(W), Y(H), z), (X(W), Y(0), z), (X(0), Y(0), z), uv, (0, 0, 1)); m.quad((X(W), Y(H), -z), (X(0), Y(H), -z), (X(0), Y(0), -z), (X(W), Y(0), -z), (uv[2], uv[1], uv[0], uv[3]), (0, 0, -1))
    V = vien_anh(a[..., 3] > 0); D_ = round(day / U); T = a[..., :3][a[..., 3] > 0].reshape(-1, 3); g = np.random.default_rng(5); cho = {}
    for i in range(len(V)):                                                                    # mỗi đoạn viền là một dải đá, đoạn dài chia thành nhiều lớp gạch
        p, q = V[i], V[(i + 1) % len(V)]; d = q - p; L = np.hypot(*d); n_ = np.array((d[1], -d[0])) / L; n3 = (float(n_[0]), float(-n_[1]), 0.); p, q = p - n_ * .8, q - n_ * .8
        if n_[1] > .9 and p[1] > H - 3: continue
        tren = n3[1] > .45; duoi = n3[1] < -.25; lop = max(1, round(L / 19))
        for j in range(lop):
            A, B = p + (q - p) * j / lop, p + (q - p) * (j + 1) / lop; ch = [0, D_] if (i + j) % 3 == 0 else [0, round(D_ * (.38 if (i + j) % 3 == 1 else .62)), D_]
            for c0, c1 in zip(ch, ch[1:]):
                t = mat_vien(c1 - c0, L / lop, g, tren, g.uniform(.94, 1.05) * (.62 if duoi else .92 if not tren else 1.02)); za, zb = z - c0 * U, z - c1 * U; _qa(m, t, (X(B[0]), Y(B[1]), za), (X(B[0]), Y(B[1]), zb), (X(A[0]), Y(A[1]), zb), (X(A[0]), Y(A[1]), za), n3)
    MH[k] = m; print('vien', k, len(V))
khoi_vien('vom_lon', *nap('vom_lon', 1.0, chan=16), 1.8)
tuong_khoi('tuong_cong_bac', 10.4, lambda t: 1.6 + 5.2 * t ** 1.3 + .7 * math.sin(t * 11), 14, 1.5); tuong_khoi('tuong_cong_nam', 9.0, lambda t: 6.0 - 7.4 * t + 4.6 * t * t + .5 * math.sin(t * 12), 17, 1.5)      # tường thành đổ nối hai bên cổng tây: cao ở chân vòm, thấp dần vào cát
def dong_da(k, ds, seed): m = M(at); g = np.random.default_rng(seed); [khoi_da(m, x, y, z, w, h, d, g, q) for x, y, z, w, h, d, q in ds]; MH[k] = m
dong_da('da_do_a', [(-1.0, -.1, 0, 1.3, .9, 1.0, 8), (.35, -.1, .2, 1.1, .75, 1.0, -12), (-.4, .72, -.05, 1.1, .7, .85, 20), (1.35, -.12, .55, .7, .5, .6, 30), (-1.5, -.1, .9, .6, .42, .5, -24)], 1); dong_da('da_do_b', [(0, -.1, 0, 1.2, .8, .95, 14), (1.05, -.12, .35, .7, .5, .6, -20), (-.85, -.1, .5, .55, .4, .5, 32)], 2)
dong_da('da_le_a', [(0, -.1, 0, .95, .72, .8, 16)], 3); dong_da('da_le_b', [(-.3, -.1, 0, .6, .46, .55, -18), (.42, -.1, .22, .42, .32, .4, 25)], 5); dong_da('da_le_c', [(0, -.1, 0, .5, .36, .42, 34), (.55, -.08, -.1, .32, .22, .3, 4)], 6)
m = M(at); g = np.random.default_rng(12)                                                       # bậc đá tây nam: ba bậc lên thềm cụt
for i in range(3):
    for j in range(2): khoi_da(m, -.86 + 1.72 * j, -.1, 1.1 - .8 * i, 1.7, .36 * (i + 1), .86, g, 0)
MH['bac_nam'] = m
CO_DO = {}; muon('hoa_hoang_sa_do.py', 'def coc_vai(', "coc_vai('coc_vai_a'"); GKHO_, GKHO = GKHO, toi(GO_X, (.86, .90, .80)); coc_vai('coc_vai_a', 3.5, 1, 1); coc_vai('coc_vai_b', 3.1, -1, 4); coc_vai('coc_vai_c', 3.8, 1, 7); GKHO = GKHO_      # cọc vải đỏ giống hệt bên Cồn Cát Hát

# ======================== mái vải nhà đổ, giàn nho khô, bình ========================
muon('hoa_con_cat_hat_do.py', 'def vai_tam(', 'def leu(')
m = M(at); C4 = [(-4.0, 3.3, 2.2), (4.2, 2.9, 2.5), (4.4, 4.1, -2.0), (-4.2, 4.5, -2.2)]; vt = vai_tam(8.4 / U, 5.2 / U, [KEM_L, DO_L, DO_L, DO_L, KEM_L], 5); tam(m, *C4, vt, .75, .55, 17, 9); i0 = len(m.v); tam(m, (-4.0, 2.72, 2.24), (4.2, 2.3, 2.54), (4.2, 2.94, 2.52), (-4.0, 3.34, 2.22), diem_vai(8.2 / U, [DO_L, KEM_L, DO_L], 6), 0, .5, 17, 2); vai_rung(m, 0, lambda p: .10); MH['mai_vai_do'] = m
m = M(at)
for (x, y, z), s_ in zip(C4, (1, 2, 3, 4)): ong(m, [(x, -.3, z), (x + .04, y * .5, z), (x, y + .5, z)], [.15, .14, .11], GKHO, 7, s_); tien(m, [(.14, y - .10), (.18, y), (.14, y + .10)], DAY_, 7, 30, x, z)
ong(m, [(4.2, 3.1, 2.5), (5.2, 1.6, 3.0), (6.0, .05, 3.4)], [.03] * 3, DAY_, 5); MH['cot_mai'] = m
VO_N = toi(GO_S, (.82, .80, .72)); PY = 3.5; PX1, PZ1 = 5.2, 2.3; PX0, PZ0 = -PX1, -PZ1; m = M(at)                                      # giàn nho khô: khung gỗ mượn Ốc Đảo trấn, lá ngả vàng úa, thưa
def kho_(t):
    a = np.array(t).astype(float); l = lum(a) / 255; g = np.random.default_rng(3); n = nd.gaussian_filter(g.standard_normal((a.shape[0] // 2 + 1, a.shape[1] // 2 + 1)), 3.4); n = np.kron(n / n.std(), np.ones((2, 2)))[:a.shape[0], :a.shape[1]]; xanh = (a[..., 1] > a[..., 0] * .86) & (a[..., 2] < a[..., 1])
    v = xanh & (a[..., 3] > 0); c = np.stack([l * 330 + 34, l * 262 + 14, l * 60 + 18], -1); a[v, :3] = c[v]; v_, u_ = np.mgrid[0:a.shape[0], 0:a.shape[1]]; ria = np.minimum.reduce([v_, u_, a.shape[0] - v_, a.shape[1] - u_]) / 20.; a[n > np.minimum(.42, ria - .9), 3] = 0; return Image.fromarray(a.clip(0, 255).astype(np.uint8))
muon('hoa_pho_da_do.py', 'for x in np.linspace(PX0, PX1, 3):', 'def tan_(im, y', (('TAN = Image.fromarray(_a); NHO', 'TAN = Image.fromarray(_a); TAN = kho_(TAN.crop((0, 0, min(TAN.width, round((PX1 - PX0 + 1.5) / U)), min(TAN.height, round((PZ1 - PZ0 + 1.5) / U))))); NHO'),))
muon('hoa_pho_da_do.py', 'def tan_(im, y', "MH['tan_nho'] = m", (('toi(TAN, (.72, .78, .74))', 'toi(TAN, (.70, .66, .60))'),)); MH['gian_nho'] = MH.pop('gian_go'); MH['tan_nho'] = m
khoi('vo_to', VO_N_[0], 16, 4, .78); khoi('vo_chong', VO_N_[1], 14, 4, .72); khoi('xo', VO_N_[2], 14, 4, .60)
def binh(k, x0, y0, x1, y1, day, tl, phu=()):                                                  # bình cắt từ ảnh gốc: nền đá lát được tách bằng màu
    c = np.array(GOC.crop((x0, y0, x1, y1))).astype(float); s = (c[..., 0] > c[..., 2] * 1.75) & (c[..., 0] - c[..., 1] > 34) & (lum(c) < 176) | (lum(c) < 62); s = nd.binary_opening(nd.binary_fill_holes(nd.binary_closing(s, iterations=2)), iterations=1); lb, n = nd.label(s); s = lb == max(range(1, n + 1), key=lambda i: (lb == i).sum()); khoi(k, dk(np.dstack([c, s * 255.])), day, 4, tl, .0)
binh('binh', 893, 735, 929, 790, 14, .92); binh('binh_nam', 857, 772, 894, 806, 12, .92); binh('binh_tron', 545, 662, 586, 702, 14, .92)
LAU = hs('lau'); a = np.array(LAU).astype(float); v = (lum(a) > 150) & (a[..., 3] > 0); a[v, :3] = a[v, :3] * .45 + np.array((255., 240, 214)) * .55; LAU = dk(a); khoi('lau', LAU, 14, 4, 1.05, .34); khoi('lau_b', ImageOps.mirror(LAU), 14, 4, .84, .34); khoi('lau_n', LAU, 12, 4, .60, .30); khoi('co_kho', CAYN[1], 10, 4, 1.1, .28); khoi('co_kho_n', CAYN[2], 8, 3, 1.0, .28)
LD = np.array(LIEU).astype(float); v = LD[..., 3] > 0; print('lieu', LIEU.size, np.median(LD[v][:, :3], 0)); moc('do')
