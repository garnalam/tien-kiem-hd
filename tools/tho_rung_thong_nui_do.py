# Phần đồ 3D của tools/tho_rung_thong_nui.py: mặt đất, vách núi đá cột, hố đất sét, bậc đá, cửa đá quấn rễ, cây, đá, đồ của thợ gốm.
moc('bat dau do')
lay_ma('tho_cao_nguyen_do.py', 'doi_cho = lambda', '_mb, _cb = gach(300'); lay_ma('tho_cao_nguyen_do.py', '_mb, _cb = gach(300', 'def bac_da('); lay_ma('thuy_ngap_man_dat.py', 'def bao_quanh(A, b=2)', 'for q in bao_quanh(DI):')
GRAO, GRAOT = toi(GN, (1.25, 1.18, 1.10)), toi(GN, (1.5, 1.42, 1.3)); AG = Image.open(GOC_ANH + 'anh_goc.png').convert('RGB')
# ======================== mặt đất, vách ========================
lay_ma('tho_doi_bac_thang_do.py', 'mb = M(_A1())', "mb.save(OUT + 'mat_doi.obj')"); mb.save(OUT + 'mat_rung.obj'); moc(f'mat dat {len(mb.v) // 3} tam giac')
lay_ma('tho_doi_bac_thang_do.py', "_vd = aT('vach_dat')", 'MV = {'); VD_NAU = VD
_r = np.array(AG.crop((1130, 928, 1230, 1016)).resize((90, 80), Image.LANCZOS)).astype(np.uint8); _x = Image.new('RGBA', (180, 100)); _q = Image.fromarray(_r).convert('RGBA').resize((90, 100), Image.LANCZOS); _x.paste(_q, (0, 0)); _x.paste(ImageOps.mirror(_q), (90, 0)); VD_NAU = [toi(_x, (k, k, k)) for k in (.95, 1.02, 1.08)]                   # vách đất nâu đỏ mép bãi, lấy đúng vách trong ảnh gốc
_q = AG.crop((398, 72, 478, 162)).convert('RGBA').resize((92, 100), Image.LANCZOS); _x = Image.new('RGBA', (184, 100)); _x.paste(_q, (0, 0)); _x.paste(ImageOps.mirror(_q), (92, 0)); VD_DA = [toi(_x, (k, k, k)) for k in (.92, 1., 1.06)]                                                                                          # vách đá cột xám
_q = AG.crop((96, 640, 176, 700)).convert('RGBA').resize((90, 100), Image.LANCZOS); _q2 = AG.crop((300, 578, 372, 640)).convert('RGBA').resize((90, 100), Image.LANCZOS); _x = Image.new('RGBA', (180, 100)); _x.paste(_q, (0, 0)); _x.paste(_q2, (90, 0)); VD_SET = [toi(_x, (k, k, k)) for k in (1.0, 1.06, 1.12)]                      # thành hố đất sét
MV = {k: M(at) for k in ('vach_nam', 'vach_dong', 'vach_nui', 'vach_xa', 'vach_ho')}; MEPV = []; print('vd', VD[0].size)
for k, sd_ in enumerate(SDB):
    VD = VD_NAU if k < 3 else VD_DA
    for q in bao_quanh(sd_):
        V = chia(q); NV = huong(V, sd_); Y1, Y0 = tra(HT, *(V - NV * .5).T), tra(HT, *(V + NV * .7).T); ok = (Y1 - Y0 > .3) & (tra(SDR, *V.T) < .30) & (np.abs(V[:, 0]) < 67) & (V[:, 1] > -79)
        for a, b in doan_lien(ok): vach_dat(MV['vach_nam' if k == 0 else 'vach_dong' if k < 3 else 'vach_nui' if k < 5 else 'vach_xa'], V[a:b], NV[a:b], Y0[a:b], Y1[a:b], .20, .62 if k < 3 else .8, 100 + k * 7 + a); MEPV.append((k, V[a:b], NV[a:b], Y0[a:b], Y1[a:b]))
VD = VD_SET
for q in bao_quanh(SDHO):                                                                    # thành hố: phía ngoài cao, trong thấp
    V = chia(q, .5); NV = -huong(V, SDHO); Y1, Y0 = tra(HT, *(V - NV * .5).T), tra(HT, *(V + NV * .6).T); ok = (Y1 - Y0 > .2) & (tra(SDR, *V.T) < .2); [vach_dat(MV['vach_ho'], V[a:b], NV[a:b], Y0[a:b], Y1[a:b], .18, .5, 500 + a) for a, b in doan_lien(ok)]
for i, sd_ in enumerate(SDBD):                                                               # mặt trước ba bậc đất sét
    for q in bao_quanh(sd_):
        V = chia(q, .5); NV = huong(V, sd_); Y1, Y0 = tra(HT, *(V - NV * .4).T), tra(HT, *(V + NV * .4).T); ok = (Y1 - Y0 > .25) & (tra(SDHO, *V.T) > .45); [vach_dat(MV['vach_ho'], V[a:b], NV[a:b], Y0[a:b], Y1[a:b], .12, .22, 600 + a + i, False) for a, b in doan_lien(ok)]
# ---- hai bên đường lên dốc: vách và đá xếp mép đường ----
DAK = [toi(GT1.crop((x, 8, x + 40, 40)), (k, k, k)) for x, k in ((4, .92), (50, 1.02), (96, .97))]; DAT_ = [phang(c) for c in ((190, 180, 160), (206, 196, 174), (176, 166, 148))]
def tang_da(m, x, y, z, w, h, d, goc, g): i0 = len(m.v); hop6(m, -w / 2, w / 2, -.25, h, d / 2, -d / 2, DAK[int(g.integers(3))], DAT_[int(g.integers(3))]); xoay_m(m, goc, x, z, i0); doi_cho(m, i0, 0, y)
md, g = M(at), np.random.default_rng(12); SO_DA = 0
for q in bao_quanh(SDR):
    V = chia(q, .60); V = V[(np.abs(V[:, 0]) < 66) & (V[:, 1] > -78) & (V[:, 1] < 59)]
    if len(V) < 9: continue
    n = huong(V, SDR); hr, ht = tra(HR, *V.T), tra(HT, *(V + n * .5).T); d = hr - ht; bac_ = V[:, 1] < -22; ho_ = V[:, 0] < -13; VD = VD_DA if bac_.mean() > .4 else VD_SET if (ho_ & (V[:, 1] > 0)).mean() > .5 else VD_NAU
    for dau_ in (1, -1):
        for a, b in doan_lien((d * dau_ > .05) & (V[:, 1] < 58)): vach_dat(MV['vach_nui' if VD is VD_DA else 'vach_ho' if VD is VD_SET else 'vach_dong'], V[a:b], n[a:b] * dau_, np.minimum(hr, ht)[a:b], np.maximum(hr, ht)[a:b], .16, .30, 900 + a, bool(np.max(np.abs(d[a:b])) > 1.2))
    if VD is VD_SET: continue
    t = np.gradient(V, axis=0)
    for i in range(len(V)):
        x, z = V[i]; e = g.random()
        if tr1(SDBAI, x, z) > -.5 or (d[i] < -.9) or e > (.86 if abs(d[i]) > .05 else .5 if x > 10 else 0): continue
        w, h, dd = g.uniform(.52, .78), g.uniform(.18, .40), g.uniform(.42, .58); tang_da(md, x + g.uniform(-.05, .05), max(hr[i], ht[i]), z + g.uniform(-.05, .05), w, h, dd, math.degrees(math.atan2(-t[i][1], t[i][0])) + g.uniform(-12, 12), g); SO_DA += 1
MH['da_duong'] = md; MH.update(MV); moc(f'vach, {SO_DA} tang da')
# ---- vách núi đá cột: từng cột đá dựng đứng áp vào vách ----
_vc = van_da(Image.open(G + '/gen_ai/ban_do/hoa/phuong_hoang_son/ai/vach_2.png').convert('RGBA'), (82, 72, 68), (132, 120, 110), (176, 164, 150)); DINH_X = (150., 152, 92)
m, mx, m2 = M(at), M(at), M(at); g = np.random.default_rng(33); V2 = Vach([_vc], (158., 148, 130), 8); VN = Vach([van_da(Image.open(G + '/gen_ai/ban_do/hoa/phuong_hoang_son/ai/vach_2.png').convert('RGBA'), (104, 66, 46), (156, 106, 74), (200, 148, 104))], (168., 158, 96), 9)
for k, V, NV, Y0, Y1 in MEPV:
    i = int(g.integers(1, 3))
    while i < len(V) - 1:
        x, z = V[i] + NV[i] * g.uniform(-.1, .5); H1 = Y1[i] - Y0[i]
        if NV[i][1] > -.3 and tr1(SDR, x, z) < -1.2 and not (abs(x - CUA_X) < 8.6 and z < -26.6):
            if k < 3:
                if g.random() < .8: r = g.uniform(.42, .85); VN.cot(m2, x, z, r, H1 * g.uniform(.55, .98), Y0[i], False)
            elif k < 5: r = g.uniform(.62, 1.15); V2.cot(m, x, z, r, H1 * (g.uniform(.80, 1.02) if g.random() < .75 else g.uniform(.35, .7)), Y0[i], False)
            else: r = g.uniform(1.2, 2.2); V2.cot(mx, x, z, r, H1 * g.uniform(.8, 1.25), Y0[i], False)
        i += int(g.integers(2, 5)) if k < 3 else int(g.integers(2, 4)) if k < 5 else int(g.integers(4, 7))
for x, z, r, h in ((-58, -61, 5, 6), (-44, -62, 5, 8), (-30, -60, 4.6, 6), (-6, -63, 5, 8), (8, -62, 5.4, 7), (24, -61, 5, 9), (40, -62, 5.4, 8), (56, -60, 5, 7), (-36, -72, 6, 9), (0, -74, 6, 9), (34, -73, 6, 10), (60, -72, 6, 9), (-60, -73, 6, 8)): V2.cot(mx, x, z, r, h, cao_v(x, z))
MH['da_vach'] = m; MH['da_nau'] = m2; MH['nui_xa'] = mx; moc('cot da')

# ======================== bậc đá: hai đoạn phía đông, khe núi, cửa đá ========================
PH = [phang(c) for c in ((206, 194, 170), (192, 181, 158), (214, 203, 180), (182, 171, 149))]; PT = [phang(c) for c in ((140, 128, 110), (128, 117, 101))]
def thang(m, a, b, w, y0, y1, seed, dv=1.45, ro=.05):                                        # bậc đá phiến: mỗi bậc nhiều phiến ghép, mép sáng, khe tối
    g = np.random.default_rng(seed); L = math.hypot(b[0] - a[0], b[1] - a[1]); n = max(2, round((y1 - y0) / .23)); d, h = L / n, (y1 - y0) / n; q = math.degrees(math.atan2(-(b[0] - a[0]), -(b[1] - a[1])))
    for i in range(n):
        i0 = len(m.v); e = [-w - g.uniform(0, .12)]
        while e[-1] < w - .5: e.append(e[-1] + g.uniform(.7, 1.3) * dv)
        e[-1] = w + g.uniform(0, .12)
        for x0, x1 in zip(e, e[1:]): t = PH[int(g.integers(4))]; k = g.uniform(-ro, ro) * .4; hop6(m, x0 + .025, x1 - .025, (i - 1.6) * h, (i + 1) * h + k, -i * d + .05 + g.uniform(-.03, .03), -(i + 1) * d - .03, PT[int(g.integers(2))], t); hop6(m, x0 + .03, x1 - .03, (i + 1) * h + k - .055, (i + 1) * h + k + .012, -i * d + .085, -i * d + .02, PH[2], PH[2])
        xoay_m(m, q, *a, i0); doi_cho(m, i0, 0, y0)
m = M(at); thang(m, T1A, T1B, RDO - .1, YB, YB + 1.6, 1); thang(m, T2A, T2B, RDO - .1, YB + 1.6, YB + 3.2, 2); MH['bac_dong'] = m
m = M(at); _z = [-24.6 - 14.4 * i / 6 for i in range(7)]; _bx = lambda z: float(np.interp(z, [p[1] for p in BAC[::-1]], [p[0] for p in BAC[::-1]]))
for i in range(6): thang(m, (_bx(_z[i]), _z[i]), (_bx(_z[i + 1]), _z[i + 1]), RB - .1, YB + 4 * i / 6, YB + 4 * (i + 1) / 6, 20 + i)
MH['bac_khe'] = m
# ---- cửa đá Lăng Đất Nung ---- (tâm x = 0, mặt cửa z = 0, sàn thềm y = 0)
def cat_goc(o, w, h, k=1.): return toi(AG.crop(o).convert('RGBA').resize((max(2, round(w / U)), max(2, round(h * .839 / U))), Image.LANCZOS), (k, k, k))
m = M(at); hop6(m, -THEM_W, THEM_W, -YT - .3, 0, THEM_Z - CUA_Z, -1.2, cat_goc((740, 262, 890, 272), 3, .5, .9), None); g = np.random.default_rng(4); z0 = THEM_Z - CUA_Z
_ts = np.zeros((round((z0 + .2) / U), round(2 * THEM_W / U), 3)); _P = phien((np.arange(_ts.shape[1]) + .5) * U - THEM_W, (np.arange(_ts.shape[0]) + .5) * U, 5, (.8, 1.1), (1.2, 2.2), (.05, .12), .035); _c = np.array([(198., 186, 164), (186., 174, 152), (208., 197, 175), (178., 167, 146)])[(_P[5][..., 0] * 4).astype(int) % 4]; _ts[:] = (120, 124, 70); k = _P[0] > 0; _ts[k] = _c[k]; _ts[k & (_P[0] < .07) & (_P[2] > 0)] *= .84; _ts *= (1 + .03 * np.round(nd.gaussian_filter(g.standard_normal(_ts.shape[:2]), 3) * 14))[..., None]; _qa(m, YS(_ts), (-THEM_W, .012, z0 + .02), (THEM_W, .012, z0 + .02), (THEM_W, .012, -.18), (-THEM_W, .012, -.18), (0, 1, 0))
i0 = len(m.v); thang(m, (0, BAC_Z - CUA_Z), (0, z0), BAC_W - .3, -YT, 0, 7, 1.7)
for e in (-1, 1):                                                                            # má bậc hai bên, trụ góc thềm phủ rêu
    hop6(m, *sorted((e * (BAC_W - .3), e * (BAC_W + .7))), -YT - .2, -.42, BAC_Z - CUA_Z + .1, z0 + .02, DAK[0], DAT_[1]); hop6(m, *sorted((e * (BAC_W - .4), e * (BAC_W + .85))), -YT - .2, .34, z0 + .55, z0 - .7, DAK[1], DAT_[2]); hop6(m, *sorted((e * (THEM_W - .9), e * (THEM_W + .1))), -YT - .2, .62, z0 + .12, z0 - .9, DAK[2], DAT_[0])
CW, CH = 3.55, 5.5; DK_, DK2 = cat_goc((566, 90, 640, 170), 3, 3.4, 1.0), cat_goc((984, 40, 1040, 150), 2.4, 4.6, 1.0)
VUA_ = cat_goc((742, 40, 890, 52), 6, .5, 1.05)
hop6(m, -8.6, 8.6, -.3, 9.4, -.55, -2.4, DK_, None)                                          # tường đá sau cửa
for e in (-1, 1): hop6(m, *sorted((e * (CW + .02), e * (CW + 1.05))), 0, CH + .1, .34, -.6, DK2, DTB); hop6(m, *sorted((e * (CW + .16), e * (CW + .86))), .36, CH - .2, .46, .30, DK2, DTB); hop6(m, *sorted((e * (CW - .06), e * (CW + 1.22))), 0, .44, .60, -.6, DAK[0], DAT_[0]); hop6(m, *sorted((e * (CW + 1.05), e * (CW + 2.3))), 0, CH - .9, .06, -.6, DK_, DAT_[2])
hop6(m, -CW - 1.5, CW + 1.5, CH + .08, CH + .78, .62, -.6, VUA_, DAT_[1]); hop6(m, -CW - 1.15, CW + 1.15, CH + .78, CH + 1.3, .36, -.6, DK_, DAT_[2]); hop6(m, -CW, CW, CH - .34, CH + .08, .10, -.6, VUA_, None)
for o, x0, x1 in (((712, 74, 808, 228), -CW, -.05), ((812, 74, 898, 228), .05, CW)): hop6(m, x0, x1, 0, CH - .34, -.16, -.6, cat_goc(o, x1 - x0, CH - .34, 1.06), None)      # hai cánh cửa lấy đúng mặt đá và dây leo trong ảnh gốc
hop6(m, -.05, .05, 0, CH - .34, -.24, -.6, phang((52, 46, 42))); MH['cua_da'] = m
# ---- rễ cây khổng lồ quấn quanh khung cửa ----
VRE = mau_lai(VO_N, (156, 106, 72), 96.)
def re_(m, ds, r0, r1, seed, n=8):                                                           # ống cong bám mặt đá: trục phụ lấy theo hướng ra phía trước nên chạy dọc cũng không bẹp
    P0 = np.array(ds, float); s0 = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P0, axis=0), axis=1))]; k = max(6, int(s0[-1] / .34)); u = np.linspace(0, s0[-1], k); from scipy.interpolate import PchipInterpolator as PI; P0 = np.stack([PI(s0, P0[:, i])(u) for i in range(3)], -1); g = np.random.default_rng(seed); P0[:, :2] += nd.gaussian_filter1d(g.standard_normal((k, 2)), 1.6, axis=0) * .16; r_ = np.linspace(r0, r1, k) * (1 + .12 * nd.gaussian_filter1d(g.standard_normal(k), 1.2))
    t = np.gradient(P0, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True); s = np.cross(t, (0, 0, 1.)); s /= np.linalg.norm(s, axis=1, keepdims=True) + 1e-9; w = np.cross(s, t); L = u / U; P = np.zeros((n + 1, k, 3)); uv = np.zeros((n + 1, k, 2)); o = int(g.integers(0, 80))
    for i, a in enumerate(np.linspace(0, 2 * math.pi, n + 1)):
        for j in range(k): vv = a / (2 * math.pi) * min(120, 2 * math.pi * r_[j] / U); P[i, j] = P0[j] + (math.cos(a) * s[j] + math.sin(a) * w[j]) * r_[j] * (1 + .18 * VO_L[int(o + L[j]) % 512, int(vv + o) % 512]); uv[i, j] = (o + L[j] % 400, vv + o)
    luoi(m, P, VRE, uv)
m = M(at); C_ = CW + .5; T_ = CH + .5
for i, (ds, r0, r1) in enumerate((
        ([(.6, T_ + 3.2, -.3), (-.6, T_ + 1.7, .3), (-2.2, T_ + .7, .85), (-C_ + .1, T_ - .1, .95), (-C_ - .5, T_ - 1.6, .8), (-C_ + .1, T_ - 2.9, .75), (-C_ - .45, .9, .8), (-C_ - .9, -.05, 1.3)], .46, .30), ([(.2, T_ + 3.2, -.3), (1.6, T_ + 1.5, .3), (3.0, T_ + .6, .9), (C_ + .2, T_ - .5, .95), (C_ - .2, T_ - 2.1, .8), (C_ + .6, T_ - 3.6, .8), (C_ + .1, .8, .85), (C_ + .8, -.05, 1.4)], .44, .28),
        ([(-3.4, T_ + 2.6, -.2), (-3.2, T_ + 1.2, .5), (-1.4, T_ + .25, .95), (.4, T_ + .1, 1.0), (2.2, T_ + .3, .95), (3.6, T_ + .9, .6), (5.4, T_ + 1.5, .1)], .32, .20), ([(-C_ - .4, T_ - 1.4, .8), (-C_ - 1.4, T_ - 2.4, .45), (-C_ - 1.3, 1.6, .5), (-C_ - 2.0, -.1, .9)], .24, .13), ([(C_ + .1, T_ - 1.8, .8), (C_ + 1.2, T_ - 2.7, .5), (C_ + 1.5, 1.7, .5), (C_ + 1.2, .5, .6), (C_ + 1.9, -.1, 1.0)], .25, .13),
        ([(-C_ + .1, T_ - 2.8, .8), (-CW + .5, T_ - 3.6, .22), (-CW + .3, 1.1, .22), (-CW + .9, .1, .3)], .17, .07), ([(C_ + .1, T_ - .4, .95), (CW - .6, T_ - 1.2, .4), (CW - .3, T_ - 2.6, .2), (CW - .9, T_ - 3.7, .16)], .16, .06), ([(-1.6, T_ + .5, .95), (-1.9, T_ - .5, .5), (-1.5, T_ - 1.5, .1), (-1.9, T_ - 2.3, .08)], .13, .05), ([(2.6, T_ + .4, .95), (2.2, T_ - .5, .5), (2.5, T_ - 1.3, .1)], .11, .05),
        ([(-C_ - 1.6, T_ + 1.6, .1), (-C_ - 1.0, T_ + .2, .7), (-C_ - 1.9, T_ - 1.4, .2), (-C_ - 2.5, 2.2, .2), (-C_ - 3.0, -.2, .6)], .26, .15), ([(C_ + 2.4, T_ + 1.4, .1), (C_ + 1.4, T_ + .1, .6), (C_ + 2.3, T_ - 1.6, .2), (C_ + 2.4, 1.8, .2), (C_ + 3.2, -.3, .7)], .26, .15),
        ([(-C_ - .7, .1, 1.2), (-C_ - .2, .06, 2.1), (-C_ - 1.0, .05, 3.0)], .24, .10), ([(C_ + .6, .1, 1.3), (C_ + .1, .06, 2.2), (C_ + .8, .05, 3.2)], .23, .10))): re_(m, ds, r0, r1, 60 + i)
MH['re_cua'] = m
# ---- dây leo, rêu rủ ----
def day_ru(seed, w, h):                                                                      # mảng lá leo rủ xuống, lá vàng xanh như ảnh gốc
    g = np.random.default_rng(seed); a = np.zeros((h, w, 4), np.uint8); MAU = ((92, 100, 36), (128, 134, 44), (166, 166, 58), (200, 192, 82))
    for _ in range(max(3, w // 7)):
        x = g.uniform(3, w - 3); L = g.uniform(.45, 1.) * h
        for y in np.arange(0, L, 2.):
            x += g.uniform(-.8, .8); r = 3.6 * (1 - y / L) + 1.2
            for _ in range(3):
                u, v = int(x + g.normal(0, r)), int(y + g.uniform(-1, 2)); c = MAU[int(g.choice(4, p=(.28, .34, .26, .12)))]
                for du, dv in ((0, 0), (1, 0), (0, 1)): 0 <= u + du < w and 0 <= v + dv < h and a.__setitem__((v + dv, u + du), (*(int(q * (1 - .16 * dv)) for q in c), 255))
    return Image.fromarray(a)
m = M(at); g = np.random.default_rng(6)
def ru(x, y, z, w, h, seed): im = day_ru(seed, round(w / U), round(h * .839 / U)); i0 = len(m.v); _qa(m, im, (x - w / 2, y - h, z + .1), (x + w / 2, y - h, z + .1), (x + w / 2, y, z), (x - w / 2, y, z), (0, .35, .94)); vai_rung(m, i0, lambda p: .22 * max(0, y - p[1]) / h, 0)
for i, (x, y, z, w, h) in enumerate(((-3.6, T_ + .9, 1.14, 2.4, 2.0), (-1.4, T_ + .5, .72, 1.6, 1.1), (1.0, T_ + .5, .72, 1.4, .9), (2.9, T_ + .8, 1.16, 2.2, 1.7), (4.6, T_ + .5, .92, 1.6, 2.8), (-4.9, T_ + .4, .92, 1.5, 3.0), (-6.4, T_ + 1.2, .3, 1.8, 3.4), (6.4, T_ + 1.0, .3, 1.8, 3.0), (-5.4, 2.4, .66, 1.3, 2.0), (5.2, 2.2, .72, 1.3, 1.8), (0, T_ + 2.6, .1, 3.4, 1.6), (-4.4, T_ + 2.8, .0, 2.6, 2.2), (4.2, T_ + 2.6, .0, 2.6, 2.0))): ru(x, y, z, w, h, 30 + i)
for i in range(26):                                                                          # dây leo rủ trên mặt vách núi
    k = int(g.choice([j for j, v in enumerate(MEPV) if v[0] in (3, 4)])); _, V, NV, Y0, Y1 = MEPV[k]; j = int(g.integers(1, len(V) - 1)); x, z = V[j] + NV[j] * .95; w = g.uniform(1.2, 2.6)
    if abs(x - CUA_X) > 8 and tr1(SDR, x, z) < -2 and NV[j][1] > .5 and Y1[j] - Y0[j] > 2: ru(x - CUA_X, Y1[j] + .15 - YB - YT, z - CUA_Z, w, min(g.uniform(1.4, 3.0), Y1[j] - Y0[j]), 70 + i)
MH['day_leo'] = m; moc('cua da')

# ======================== hàng rào, đồ của thợ gốm ========================
m = M(at); g = np.random.default_rng(3)
for ds in ([(-45, 10), (-43.6, 7), (-41, 4.2), (-37.6, 2.6), (-34, 1.9), (-30, 1.6)], [(-43.6, 19.4), (-40.4, 21.8), (-36.6, 23.0), (-32.6, 23.4)]):
    for (a, b), (c_, d) in zip(ds, ds[1:]):
        for y in (.46, .92): thanh(m, (a, YB + y + g.uniform(-.06, .06), b + .02), (c_, YB + y + g.uniform(-.06, .06), d + .02), .12, .17, GRAO)
    for a, b in ds: h = g.uniform(1.25, 1.5); hop6(m, a - .17, a + .17, YB - .1, YB + h, b + .17, b - .17, GRAO, GRAOT)
MH['rao_ho'] = m; RAO_ = [(-45, 10), (-43.6, 7), (-41, 4.2), (-37.6, 2.6), (-34, 1.9), (-30, 1.6)], [(-43.6, 19.4), (-40.4, 21.8), (-36.6, 23.0), (-32.6, 23.4)]
khoi('xe_keo', cat_('xe_keo'), 16, 4, 1.); khoi('gio_dat', cat_('gio'), 14, 4, 1.); khoi('xeng', cat_('xeng'), 3, 3, 1.); khoi('go_muc', cat_('go_muc'), 22, 4, .84); khoi('go_muc_n', ImageOps.mirror(cat_('go_muc')), 22, 4, .7)
_q = cat_('qua_thong'); m = M(at)
for x, z, g_ in ((0, 0, 0), (.72, .22, 1), (.36, .5, 0)): i0 = len(m.v); phong_m(m, _q.rotate(30 * g_, expand=True), 7, 3); m.v[i0:] = [np.asarray(p) * .62 + np.array((x, 0, z)) for p in m.v[i0:]]
MH['qua_thong'] = m; moc('do nghe')
# ======================== cây, bụi, cỏ, đá ========================
lay_ma('tho_cao_nguyen_do.py', "TG1 = aC_('thong_gio')", 'def cay_nga('); lay_ma('tho_cao_nguyen_do.py', 'def cay_nga(', "cay_nga('thong_gia'"); lay_ma('tho_cao_nguyen_do.py', "khoi('cay_hong', aT_", "moc('cay co')")
def cay(k, im, R, st, tl, la):                                                               # chỉ tán lá lay, thân và gốc đứng yên
    cay_nga(k, im, R, st, tl, 0.); m = MH[k]; h = im.height * U * DOC * tl; vai_rung(m, 0, lambda p: la * max(0, p[1] / h - .32) ** 1.3 * 1.6, 0)
for k, R, tl in (('thong_1', 8, 1.18), ('thong_2', 8, 1.30), ('thong_3', 8, 1.18), ('thong_4', 12, 1.22)): im = cat_(k); cay(k, im, R, 5, tl, .26); k != 'thong_4' and cay(k + '_n', ImageOps.mirror(im), R, 5, tl * .92, .26)
cay('hong', cat_('hong'), 7, 4, 1.08, .34); cay('hong_n', ImageOps.mirror(cat_('hong')), 7, 4, .92, .34); cay('tao', cat_('tao'), 7, 4, 1.12, .34); cay('tao_n', ImageOps.mirror(cat_('tao')), 7, 4, .98, .34); cay('tung', cat_('tung'), 18, 5, 1.12, .24); cay('tung_n', ImageOps.mirror(cat_('tung')), 18, 5, .88, .24); moc('cay co')
