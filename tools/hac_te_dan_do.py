# Phần đồ của tools/hac_te_dan.py (chạy từ tệp đó): năm cột, cổng Ma Cung, tường thành đổ, trụ chậu lửa, cờ, xương, cây, cỏ, cảnh xa.
aT3 = lambda k: Image.open(AIT + k + '.png').convert('RGBA'); g = np.random.default_rng(77)
DO, DON = mau_lai(VAN_S, (98, 60, 66), 112.), mau_lai(VAN_S, (120, 78, 80), 112.); DOD = DO.rotate(90, expand=True); TOI_ = phang((22, 17, 28))
SON_, SOND = mau_lai(VAN_S, (112, 46, 54), 112.), mau_lai(VAN_S, (112, 46, 54), 112.).rotate(90, expand=True)      # gỗ sơn đỏ sẫm của Ma Cung

# ======================== năm cột ========================
def nen_tp(im, mau, ep, sang): a = np.array(im).astype(float); L = lum(a); L = (L - L.mean()) / (L.std() + 1e-6); a[..., :3] = np.array(mau, float) * (1 + ep * L.clip(-2.2, 2.0))[..., None] * sang; return Image.fromarray(a.clip(0, 255).astype(np.uint8))
DCOT = nen_tp(aT3('da_cot'), (164., 150, 158), .19, 1.); DCOT = DCOT.crop((1, 0, 189, 96)); d_ = np.array(DCOT); d_ = np.concatenate([d_[24:], d_]); DCOT = Image.fromarray(d_)      # quấn đúng một vòng cột
def nut(im, seed, so):                                                                      # vết nứt gãy khúc chạy từ miệng cột xuống: rộng ở trên, nhỏ dần, có nhánh
    a = np.array(im).astype(float); h, w = a.shape[:2]; r = np.random.default_rng(seed)
    def di(x, y, dai, day, doc, nhanh=True):
        t = 0; hg = doc
        while t < dai and y < h:
            if t % 7 == 0: hg = doc + r.uniform(-1.3, 1.3)
            b = max(1, round(day * (1 - t / dai) + .4)); x0 = int(round(x))
            for dx in range(b): a[int(y), (x0 + dx) % w, :3] = (36, 27, 45) if 0 < dx < b - 1 or b < 3 else (58, 45, 66)
            a[int(y), (x0 + b) % w, :3] = np.minimum(a[int(y), (x0 + b) % w, :3] * 1.18, 238); a[int(y), (x0 - 1) % w, :3] *= .84; x += hg; y += 1; t += 1
            if nhanh and t % 19 == 12: di(x + (b if hg > 0 else 0), y, int(r.integers(12, 26)), max(1, day * .45), r.choice((-1, 1)) * r.uniform(.7, 1.3), False)
    for x, y, dai, day, doc in so: di(x, y * h, dai * h, day, doc)
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))
HCOT = [4.7, 5.5, 4.5, 4.4, 5.6]; D5 = [DCOT.crop((0, DCOT.height - round((k - .98) * .839 / U) - 2, DCOT.width, DCOT.height)) for k in HCOT]
# vân quấn từ mặt nam (0) sang đông: 0..40 và 150..187 là phần máy quay thấy; ba cột nứt nặng có một đường chạy suốt thân
VO_COT = [nut(D5[0], 1, ((8, 0, 1.0, 5, .05), (164, 0, .62, 3, .12), (60, 0, .7, 3, 0))), nut(D5[1], 2, ((28, .55, .3, 1.4, .2),)), nut(D5[2], 3, ((176, 0, 1.0, 5, .10), (26, 0, .7, 3.4, -.1), (110, 0, .6, 3, 0))), nut(D5[3], 4, ((14, 0, 1.0, 5.4, -.12), (160, 0, .55, 3, .1), (34, .3, .6, 2, .05), (90, 0, .6, 3, 0))), nut(D5[4], 5, ((168, .6, .3, 1.4, .1),))]
RV, YV = 1.25, []
def dau_vo(m, r, y, seed):                                                                 # đầu cột vỡ: các mảng đá cao thấp quanh miệng, vài viên nằm nghiêng
    q = np.random.default_rng(seed); dia(m, r, y, DTT, 20)
    for i in range(7): a = 2 * math.pi * i / 7 + .2; i0 = len(m.v); h = (q.uniform(.28, .95), q.uniform(.1, .35))[i % 3 == 1]; hop6(m, -.42, .42, -.05, h, .27, -.27, DTB, DTN); xoay3(m, i0, math.sin(a) * (r - .30), y, math.cos(a) * (r - .30), math.degrees(a), 0, q.uniform(-7, 7))
    for _ in range(3): vien_gach(m, q.uniform(-.4, .4), y + .05, q.uniform(-.4, .4), .62, .34, .46, q.uniform(-60, 60), q.uniform(-14, 14), q.uniform(-14, 14), q)
for i in range(5):
    m = M(at); h = HCOT[i]; nang = i in (0, 2, 3); tien(m, [(2.25, 0), (2.25, .30), (2.10, .36), (1.78, .38), (1.78, .66), (1.62, .72), (1.40, .74)], DTB, 28, 60)
    for r, y in ((2.12, .365), (1.66, .725)): tien(m, [(r, y), (r - .42, y + .004)], DTN, 28, 60)
    tien(m, [(1.40, .70), (1.40, .92), (RV + .02, 1.0)], DTN, 24, 60); tien(m, [(RV, .98), (RV - .02, 2.4), (RV - .05, h)], VO_COT[i], 28, 187)
    if nang: dau_vo(m, RV - .05, h, 30 + i); [vien_gach(m, math.sin(a) * r, .0, math.cos(a) * r, .6, .32, .44, 40 * j, 0, 6, g) for j, (a, r) in enumerate(((.7, 2.75), (1.1, 3.0), (-1.2, 2.8), (2.6, 2.7)))]      # mảnh rơi quanh chân
    else: tien(m, [(RV - .05, h - .02), (RV + .14, h + .04), (RV + .14, h + .30), (RV - .02, h + .36)], DTN, 28, 60); dia(m, RV + .02, h + .36, DTB, 24); [vien_gach(m, math.sin(a) * .55, h + .34, math.cos(a) * .55, .55, .22, .4, 50 * j, 4, 5, g) for j, a in enumerate((.4, 2.8))]
    MH[f'cot_{i}'] = m; YV.append(h - 1.15)
VCH = aT3('vong_cham').crop((4, 1, 188, 31)); VONG = Image.new('RGBA', (256, 32)); VONG.paste(VCH.resize((256, 32), 0), (0, 0)); VONG.save(OUT + 'vong_cham.png')      # vòng chạm: vẽ sáng riêng bằng canh/khong_khi/vong_cot.gdshader
class _AV: n = 1.
m = M(_AV); n = 32; hv, rv = .72, RV + .14; qv = lambda a, r, y: (r * math.sin(a), y, r * math.cos(a))
for i in range(n):
    a, b = 2 * math.pi * i / n, 2 * math.pi * (i + 1) / n; c = (a + b) / 2; u0, u1 = i / n, (i + 1) / n; k_ = [(u0, .98), (u1, .98), (u1, .02), (u0, .02)]; _quad_dinh(m, [qv(a, rv, 0), qv(b, rv, 0), qv(b, rv, hv), qv(a, rv, hv)], k_, [(math.sin(c), 0, math.cos(c))] * 4); e_ = [(u0, .06), (u1, .06), (u1, .03), (u0, .03)]; _quad_dinh(m, [qv(a, rv, hv), qv(b, rv, hv), qv(b, RV - .1, hv), qv(a, RV - .1, hv)], e_, [(0, 1, 0)] * 4)
MH['vong_cot'] = m; moc('nam cot')

# ======================== cổng Ma Cung ========================
ZC = -36.6; CUA = nen_tp(aT3('cua_cung'), (1, 1, 1), 0, 1.); CUA = toi(aT3('cua_cung'), (.92, .86, .98)); XAC = toi(aT3('xa_cung').crop((0, 11, 224, 30)), (.92, .80, .92)); vc = aT3('vach_cung').crop((58, 5, 138, 93)); a = np.array(vc).astype(float); L = lum(a); s = np.abs(a[..., :3].max(-1) - a[..., :3].min(-1)) < 26; s &= L > 74; a[s, :3] = np.array((66., 56, 74)); VCU = toi(Image.fromarray(a.clip(0, 255).astype(np.uint8)), (1.06, .96, 1.08))      # ô song cửa bị nhiễu trắng thì hạ về tím tối
m = M(at); y = HC
hop6(m, -5.0, 5.0, y, y + .16, ZC + .9, ZC - 5, DTT, DTB)
hop6(m, -3.0, 3.0, y + .06, y + .20, ZC + .30, ZC, GNT, DON); xh, zh = 2.95 * math.cos(math.radians(68)), 2.95 * math.sin(math.radians(68))      # cửa mở vào trong (sang Tiền Điện), ngưỡng cửa thấp
for s_, im in ((-1, CUA.crop((0, 0, CUA.width // 2, CUA.height))), (1, CUA.crop((CUA.width // 2, 0, CUA.width, CUA.height)))):
    q = [(s_ * 2.95, ZC), (s_ * (2.95 - xh), ZC - zh)][::-s_]; _qa(m, im, (q[0][0], y + .16, q[0][1]), (q[1][0], y + .16, q[1][1]), (q[1][0], y + 5.5, q[1][1]), (q[0][0], y + 5.5, q[0][1]), (-s_ * .93, 0, .37)); hop6(m, *sorted((s_ * 3.0, s_ * 2.9)), y, y + 5.6, ZC, ZC - 4.3, toi(SOND, (.5, .5, .56)))
_qa(m, phang((48, 38, 60)), (-3, y + 1.5, ZC - 4.2), (3, y + 1.5, ZC - 4.2), (3, y + 5.6, ZC - 4.2), (-3, y + 5.6, ZC - 4.2), (0, 0, 1)); [hop6(m, -2.9, 2.9, y + .3 * i, y + .3 * (i + 1), ZC - 2.7 - .3 * i, ZC - 4.2, phang(c1), phang(c2)) for i, (c1, c2) in enumerate((((62, 52, 72), (104, 90, 114)), ((56, 46, 66), (92, 79, 102)), ((50, 40, 60), (80, 68, 90)), ((46, 37, 56), (68, 57, 78)), ((44, 35, 54), (58, 48, 68))))]      # bên trong: chân bậc nam của Tiền Điện, tối dần
for s_ in (-1, 1): x0, x1 = sorted((s_ * 2.9, s_ * 5.0)); hop6(m, x0, x1, y, y + 7.0, ZC + .06, ZC - .3, SOND); hop6(m, *sorted((s_ * 2.86, s_ * 3.2)), y, y + 5.7, ZC + .22, ZC, SOND)
hop6(m, -5.0, 5.0, y + 5.5, y + 6.0, ZC + .26, ZC - .2, SON_, DON); hop6(m, -5.0, 5.0, y + 6.0, y + 7.1, ZC + .06, ZC - .2, SON_)
for x in (-4.6, -3.0, 3.0, 4.6)[::3]: cot_go(m, x, ZC + 2.1, y, y + 6.9, SOND, DTB, .34); hop6(m, x - .52, x + .52, y, y + .5, ZC + 2.62, ZC + 1.58, DTB, DTN)
_qa(m, lat2(XAC, 10.4 / U, 19), (-5.2, y + 6.0, ZC + 2.42), (5.2, y + 6.0, ZC + 2.42), (5.2, y + 6.92, ZC + 2.42), (-5.2, y + 6.92, ZC + 2.42), (0, 0, 1)); hop6(m, -5.2, 5.2, y + 5.94, y + 6.94, ZC + 2.40, ZC + 1.9, SON_, DON)
for x in np.linspace(-4.9, 4.9, 8): hop6(m, x - .16, x + .16, y + 6.6, y + 7.05, ZC + 2.8, ZC + 1.9, SON_)
for s_ in (-1, 1):                                                                         # hai cánh thấp
    for j in range(2): a_, b_ = sorted((s_ * (5.0 + j * 3.8), s_ * (8.8 + j * 3.8))); _qa(m, VCU.resize((round(3.8 / U), 88), 0), (a_, y + .3, ZC - .3), (b_, y + .3, ZC - .3), (b_, y + 4.5, ZC - .3), (a_, y + 4.5, ZC - .3), (0, 0, 1))
    x0, x1 = sorted((s_ * 5.0, s_ * 12.6)); hop6(m, x0, x1, y, y + .34, ZC + .1, ZC - .4, DTT, DTB); hop6(m, x0, x1, y + 4.3, y + 4.9, ZC - .1, ZC - .5, SON_, DON); hop6(m, x0, x1, y + 4.1, y + 4.8, ZC + 1.66, ZC + 1.3, SON_, DON); _qa(m, lat2(XAC, (x1 - x0) / U, 15), (x0, y + 4.12, ZC + 1.68), (x1, y + 4.12, ZC + 1.68), (x1, y + 4.8, ZC + 1.68), (x0, y + 4.8, ZC + 1.68), (0, 0, 1))
    for x in (5.0, 8.8, 12.6): hop6(m, s_ * x - .2, s_ * x + .2, y, y + 4.6, ZC - .1, ZC - .5, SOND); x > 5.5 and (cot_go(m, s_ * x, ZC + 1.48, y, y + 4.3, SOND, DTB, .24), hop6(m, s_ * x - .40, s_ * x + .40, y, y + .36, ZC + 1.88, ZC + 1.08, DTB, DTN))
    x = s_ * 12.8; hop6(m, *sorted((x, x - s_ * .3)), y, y + 4.8, ZC - .2, ZC - 4.4, SOND)
hop6(m, -12.6, 12.6, y, y + 4.8, ZC - 4.4, ZC - 4.7, SOND); hop6(m, -5.0, 5.0, y + 4.8, y + 7.2, ZC - 4.4, ZC - 4.7, SOND); [hop6(m, *sorted((s_ * 5.0, s_ * 4.7)), y + 4.6, y + 7.2, ZC, ZC - 4.6, SOND) for s_ in (-1, 1)]; hop6(m, -5.2, 5.2, y + 7.04, y + 7.2, ZC + 2.7, ZC - 5, GNT); [hop6(m, *sorted((s_ * 5.0, s_ * 13)), y + 4.76, y + 4.9, ZC + 1.9, ZC - 4.8, GNT) for s_ in (-1, 1)]; MH['cong_cung'] = m
m = M(at); i0 = 0
for s_ in (-1, 1): a_, b_ = sorted((s_ * 5.0, s_ * 14.0)); mai_lon(m, a_, b_, ZC - 1.3, 3.7, y + 4.98, 2.2, (0, 2.4) if s_ > 0 else (2.4, 0), .8, kt=1.2)
yn = mai_lon(m, -6.6, 6.6, ZC - 1.1, 4.3, y + 7.3, 2.9, (2.9, 2.9), 1.0, kt=1.2); MH['mai_cung'] = m; moc('cong Ma Cung')

# ======================== tường thành đổ, gạch đổ (bảng màu thứ ba) ========================
def h_dong(cx, cz, rx, rz, h): return lambda x, z: max(0., h * (1 - math.hypot((x - cx) / rx, (z - cz) / rz) ** 1.5) + .22 * math.sin(x * 1.9 + z * 1.3) * (math.hypot((x - cx) / rx, (z - cz) / rz) < .8))
HDG = [h_dong(*q[:5]) for q in DONG]; m = M(at3)
for i, (q, H) in enumerate(zip(DONG, HDG)): dong_gach(m, q[0], q[1], 0, H, q[2] * 1.04, q[3] * 1.04, q[5], 700 + i, (.5, 1.5), 1.1)
MH['gach_do'] = m
def tuong_gay(m, x, z, L, h, yaw, seed, dt=.8, y0=0., e=None):                              # mảng tường cũ gãy: từng cột gạch đứt ở độ cao khác nhau; e: tỉ lệ cao ở hai đầu
    g = np.random.default_rng(seed); n = max(2, round(L / .74)); w = L / n; nh = nd.gaussian_filter1d(g.standard_normal(n), .9); e = np.linspace(e[0], e[1], n) if e else np.sin(np.linspace(.35, math.pi - .5, n)); hs = [max(.6, round(h * (e[i] + .13 * nh[i]) / .3) * .3) for i in range(n)]; im = tuong(round(L / U), round(max(hs) * .839 / U) + 1, seed, 1); i0 = len(m.v)
    for i, k in enumerate(hs): x0 = -L / 2 + i * w; hp = max(4, round(k * .839 / U)); hop6(m, x0, x0 + w, 0, k, dt / 2, -dt / 2, im.crop((round(i * w / U), im.height - hp, round((i + 1) * w / U), im.height)), BVUN[(1, 3, 0)[i % 3]], GTOI); g.random() < .6 and vien_gach(m, x0 + w / 2, k - .02, 0, .62, .24, .5, g.uniform(-40, 40), 0, g.uniform(-8, 8), g)
    xoay3(m, i0, x, y0, z, yaw)
m = M(at3)                                                                                 # tường bắc: cao sát thềm cổng, thấp dần rồi lại nhô lên ở hai góc
for i, (x, L, h, e) in enumerate(((22.6, 7.2, 7.4, (1., .8)), (29.8, 7.2, 6.0, (.95, .55)), (36.6, 6.4, 4.4, (.7, .9)), (43.4, 7.2, 6.8, (.7, 1.)), (50.8, 7.6, 6.6, (1., .6)), (58.6, 8.0, 5.2, (.8, .9)))):
    for s_ in (-1, 1): tuong_gay(m, s_ * x + (.8 if s_ > 0 else 0), -35.4, L, h * (1 if s_ > 0 else (.92, 1.1, 1.0, 1.05, .9, 1.)[i]), 0, 800 + i * 2 + (s_ > 0), 1.3, 0, e if s_ > 0 else e[::-1])
for s_ in (-1, 1): tuong_gay(m, s_ * 16.2, -38.0, 5.6, 4.0, 0, 830 + s_, 1.0, HC, (.95, .6) if s_ > 0 else (.5, .95))      # tường trên thềm, nối hai đầu cổng
for i, (x, z, L, h, q) in enumerate(((-45.4, -20., 7.0, 3.4, 80), (-46., -8.6, 6.0, 2.6, 4), (45.6, -10.6, 6.4, 2.8, -5), (46., 4., 6.0, 2.6, 6), (-45.6, 24.4, 6.6, 3.0, -4), (-46., 34., 7.6, 3.4, 5), (45.8, 25.4, 6.6, 3.0, 4), (46., 35., 7.6, 3.4, -5), (-33., 40.2, 7.6, 2.0, 3), (33., 40.4, 7.6, 2.0, -3))): tuong_gay(m, x, z, L, h, q, 850 + i)
MH['tuong_gay'] = m; moc('gach do')
# ---- cảnh xa: tường vòm và mái Ma Cung chìm trong sương ----
def nhat(im, k): a = np.array(im.convert('RGBA')).astype(float); a[..., :3] = a[..., :3] * (1 - k) + XA_S * .86 * k; return Image.fromarray(a.clip(0, 255).astype(np.uint8))
m = M(at3); TV = aT3('tuong_vom'); a = np.array(TV).astype(float); L = np.clip((lum(a) - 20) / 150, 0, 1)[..., None]; xanh = (a[..., 1] > a[..., 0]); a[..., :3] = XA_S * (.62 + .36 * L); TV = Image.fromarray(a.clip(0, 255).astype(np.uint8))
for x, z, tl, lat, k in ((-30, -45, 1.5, 0, 0), (31, -45.5, 1.5, 1, 0), (-52, -50, 1.9, 1, .3), (54, -50, 1.9, 0, .3)):
    im = nhat(ImageOps.mirror(TV) if lat else TV, k); w_, h_ = im.width * U * tl, im.height * U * DOC * tl; _qa(m, im, (x - w_ / 2, -.3, z), (x + w_ / 2, -.3, z), (x + w_ / 2, h_ - .3, z), (x - w_ / 2, h_ - .3, z), (0, .5, .86))
_ng, _nn = NGT, NOC
for x, w_, dz, y_, k in ((0, 17, 5, 15.5, .74), (-20, 8, 4, 12.5, .78), (20, 8, 4, 12.5, .78)):
    moc_mai.NGT, moc_mai.NOC = nhat(_ng, k), nhat(_nn, k); moc_mai.NOC_N = moc_mai.NOC.rotate(90, expand=True); mai_lon(m, x - w_, x + w_, -60, dz, y_, 4.0, (3, 3), 1.2, kt=1.4); hop6(m, x - w_ + 2, x + w_ - 2, 0, y_, -60 + dz - 1.4, -60 - dz + 1.4, nhat(GT1, k), nhat(TOI_, k))
moc_mai.NGT, moc_mai.NOC = _ng, _nn; moc_mai.NOC_N = _nn.rotate(90, expand=True); MH['canh_xa'] = m

# ======================== trụ chậu lửa, cờ, xương, cây, cỏ ========================
DG, DGN, DGT = phang((126, 96, 86)), phang((164, 128, 104)), phang((84, 62, 66)); m = M(at); hop6(m, -.86, .86, 0, .32, .86, -.86, DTT, DTB); hop6(m, -.66, .66, .32, 1.62, .66, -.66, tuong(32, 28, 95, 0, 1.12), DTB); hop6(m, -.48, .48, .62, 1.34, .69, .66, DTB, DTN); hop6(m, -.82, .82, 1.62, 1.88, .82, -.82, DTB, DTN)
tien(m, [(.34, 1.88), (.40, 1.94), (.20, 2.06), (.22, 2.16), (.62, 2.34), (.94, 2.62), (1.0, 2.70), (.94, 2.76), (.84, 2.70)], DG, 20, 80); tien(m, [(.98, 2.66), (1.03, 2.70), (1.0, 2.76), (.92, 2.77)], DGN, 20, 80); tien(m, [(.88, 2.72), (.70, 2.60), (0, 2.54)], DGT, 16, 60)
q = np.random.default_rng(8)
for _ in range(12): a, r = q.uniform(0, 6.28), q.uniform(0, .6); i0 = len(m.v); s = q.uniform(.2, .34); hop6(m, -s / 2, s / 2, 0, s * .7, s / 2, -s / 2, phang(((116, 70, 150), (70, 48, 92), (168, 112, 206))[int(q.integers(3))])); xoay3(m, i0, math.sin(a) * r, 2.56, math.cos(a) * r, q.uniform(0, 90), q.uniform(-20, 20), q.uniform(-20, 20))
MH['chau_lua'] = m; YLUA = 2.72
COMC = co_ma_cung(); m = M(at); h = 5.4; hop6(m, -.62, .62, 0, .34, .62, -.62, DTT, DTB); hop6(m, -.44, .44, .34, .92, .44, -.44, DTB, DTN); hop6(m, -.10, .10, .92, h, .10, -.10, GNT); hop6(m, -1.15, 1.15, h - .42, h - .25, .26, .10, GNN); tien(m, [(.05, h), (.14, h + .14), (.05, h + .3), (0, h + .72)], SATN, 8, 40)
for e in (-1, 1): hop6(m, e * 1.15 - .06, e * 1.15 + .06, h - .48, h - .19, .31, .05, SATN)
co_vai(m, 0, h - .42, .19, .78, .34, True, 7, COMC); MH['co_ma_cung'] = m
XV0, XUONG_V = XUONG_V, toi(XUONG_V, (.84, .81, .84)); hac_chung.XUONG_V = XUONG_V; m = M(at)
for i, (x, z, h, ra) in enumerate(((-37.0, -12.0, 4.4, 2.6), (-34.4, -11.4, 3.8, 2.3), (-31.8, -10.8, 2.9, 1.8), (30.0, 19.4, 3.0, 1.9), (32.6, 20.4, 4.2, 2.5), (35.4, 21.6, 4.8, 2.8), (31.6, 24.0, 2.2, 1.4))): suon_quy(m, x, z, h, ra, 0, -.25, .36 - .03 * (i % 3))
A, B = np.array((-29.6, .24, -8.6)), np.array((-27.4, .24, -9.2)); t = (B - A) / np.linalg.norm(B - A); ong(m, [A, A + t * .22, A + t * .5, (A + B) / 2, B - t * .5, B - t * .22, B], [.15, .27, .18, .16, .18, .27, .15], XUONG_V, 8); MH['xuong_quy'] = m; XUONG_V = hac_chung.XUONG_V = XV0
cay_chet('cay_so', 1.0); cay_chet('cay_so_n', .84, True); CR = cat_(aT3('cay_ru')); b = np.array(mau_lai(CR, (96, 77, 96), 92.)).astype(float); b[..., :3] = b[..., :3] * .74 + np.array((42., 33, 46)); CR = Image.fromarray(b.clip(0, 255).astype(np.uint8)); m = M(at); dun_khoi(m, CR, .18, 0, -.2, .3, 1.45); s_ = toi(ImageOps.mirror(CR).crop((0, 0, CR.width, round(CR.height * .62))), (.80, .78, .86)); dun_khoi(m, s_, .08, .1, CR.height * .38 * U * DOC * 1.45, -.8, 1.12)
vai_rung(m, 0, lambda p: .22 * max(0, min(1, (p[1] - 2.0) / 4)), 0); MH['cay_ru'] = m
khoi('co_kho', COK[0], 10, 4, 1.15, .35); khoi('co_kho_n', COK[1], 8, 3, 1.05, .35); khoi('co_lau_n', ImageOps.mirror(LAU), 10, 4, .48, .55); moc('do dat')
