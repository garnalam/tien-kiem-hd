"""Kiếm nam bản 3: múa kiếm liên hoàn rồi mới bung chiêu (user 24/12: bảng hiệu ứng "được rồi nhưng muốn những đường múa kiếm uy lực mãn nhãn", ảnh động trước "nhạt nhòa").
Chiêu 1 Kim Quang Nhất Thiểm: sáu nhát khác nhau, mỗi nhát để lại vệt sáng treo -> thủ thấp, mọi vệt sáng bị hút vào lưỡi kiếm -> lướt xuyên -> nửa nhịp sau bùng.
python tools/gif_kiem_nam_b3.py [khung,khung ảnh soi]"""
import os, sys, math; sys.path.insert(0, 'tools')
from gif_kiem_nam_moi import *
from gif_kiem_nam_moi import _P, _m, _bong, _nhuom, _khung_dt, _dau, _vang
import gif_kiem_nam_moi as g2
M33, M32, M22 = 'm3/east_3', 'm3/east_2', 'm2/east_2'
CAT = (205, 156, 1045, 596); W_, H_ = CAT[2] - CAT[0], CAT[3] - CAT[1]; X0 = 522; Y0 = 556; NET = None
_ha = g2.ha
def ha(c, k):
    if c in (M33, M32, M22) and ('h', c, k) not in _m and not (c == M33 and k in (10, 11, 12, 13, 14)):
        x, y, g = kiem(c, k, 0); u = math.radians(g); a = np.array(anh(f'{G}{c}/{k:02d}.png'))[..., 3] > 0; yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]; dx, dy = math.sin(u), -math.cos(u); s_ = (xx - x) * dx + (yy - y) * dy; t_ = abs((xx - x) * dy - (yy - y) * dx); a &= ~((s_ > -6) & (s_ < 62) & (t_ < 11)); h = np.nonzero(a.sum(1) > 4)[0]; _m[('h', c, k)] = FY - 1 - int(h[-1])
    return _ha(c, k)
g2.ha = ha


# ---- lớp sáng nền đen (AI vẽ) phủ lên map: chỗ sáng che nền theo độ sáng nên giữ được vàng đậm, thêm quầng sáng nhẹ
def den(p):
    if ('d', p) not in _m: a = Image.open(V + p).convert('RGBA'); q = np.array(a).astype(float); q[..., :3] *= q[..., 3:] / 255; q = q[..., :3]; q[q.max(-1) < 30] = 0; _m[('d', p)] = q
    return _m[('d', p)]
def phu(C, e, x, y, k=1., quang=.5):      # e: mảng sáng cỡ sprite; (x, y): góc trên trái trên màn; C: khung màn dạng số thực
    if k <= .01: return
    e = np.clip(e * k, 0, 255); e = np.repeat(np.repeat(e, 2, 0), 2, 1); m = 24; e = np.pad(e, ((m, m), (m, m), (0, 0))); x, y = round(x) - m - CAT[0], round(y) - m - CAT[1]; x0, y0, x1, y1 = max(0, x), max(0, y), min(W_, x + e.shape[1]), min(H_, y + e.shape[0])
    if x1 <= x0 or y1 <= y0: return
    b = nd.gaussian_filter(e[::4, ::4], (3, 3, 0)); b = np.repeat(np.repeat(b, 4, 0), 4, 1)[:e.shape[0], :e.shape[1]]; s = (slice(y0 - y, y1 - y), slice(x0 - x, x1 - x)); e, b = e[s], b[s]; v = C[y0:y1, x0:x1]; a = np.clip(e.max(-1, keepdims=True) / 200, 0, 1) ** .8; v[:] = v * (1 - .92 * a) + e; v[:] = 255 - (255 - v.clip(0, 255)) * (1 - np.clip(b * quang, 0, 255) / 255)
def vien(e, tr, ph, tren, duoi):      # làm mờ dần mép hình để không thấy đường cắt vuông
    h, w = e.shape[:2]; yy, xx = np.mgrid[:h, :w].astype(float); f = lambda v, n: np.clip(v / n, 0, 1) if n else 1.; return e * (f(xx, tr) * f(w - 1 - xx, ph) * f(yy, tren) * f(h - 1 - yy, duoi))[..., None]
def lua_kiem():      # duỗi vệt trăng khuyết của bảng phác thành dải (cột 0 = đuôi, cột cuối = đầu lưỡi; hàng 0 = mép ngoài)
    if 'lk' not in _m:
        a = den('tc2_1_0.png'); cx, cy = 98., 78.; n = 200; o = np.zeros((56, n, 3))
        mep = []
        for j in range(n):
            g = math.radians(-88 + 112 * j / (n - 1)); r = np.arange(95, 10, -.5); X = (cx + np.cos(g) * r).round().astype(int).clip(0, 255); Y = (cy + np.sin(g) * r).round().astype(int).clip(0, 146); c = a[Y, X]; k = np.nonzero(c.max(-1) > 150)[0]; mep.append(r[k[0]] if len(k) else np.nan)
        mep = np.array(mep); ok = ~np.isnan(mep); mep = nd.gaussian_filter1d(np.interp(np.arange(n), np.nonzero(ok)[0], mep[ok]), 8, mode='nearest')
        for j in range(n): g = math.radians(-88 + 112 * j / (n - 1)); r = mep[j] + 1 - np.arange(56); X = (cx + np.cos(g) * r).round().astype(int).clip(0, 255); Y = (cy + np.sin(g) * r).round().astype(int).clip(0, 146); o[:, j] = a[Y, X]
        _m['lk'] = o
    return _m['lk']
def vetb(n1, n2, chieu, h, d, det=1., day=.8, dai=1.2, manh=0., S=420):      # vệt rực uốn theo lưỡi; manh > 0: chỉ còn mép sáng mảnh (vệt treo)
    T = lua_kiem(); g1, g2_ = n1[2], n2[2]; g2_ = g1 + ((g2_ - g1) % 360 if chieu > 0 else -((g1 - g2_) % 360)); n = 700 if dai < 1.6 else 1300; m = 90 if dai < 1.6 else 190; u = np.linspace(d, h, n); w = (u - d) / max(1e-6, h - d); g = np.radians(g1 + (g2_ - g1) * u); sx, sy = np.sin(g), -np.cos(g); R = 56 * dai; o = np.zeros((S, S, 3)); of = S // 2 - 110
    cx, cy = n1[0] + (n2[0] - n1[0]) * u, n1[1] + (n2[1] - n1[1]) * u; v = np.linspace(0, 1, m); be = day * np.minimum(1, w / .7) ** .7 * np.minimum(1, (1 - w) / .05 + .6); be = be * (1 - manh) + manh * .07 * np.minimum(1, np.minimum(w, 1 - w) / .3)
    r = R * (1 - v[None] * be[:, None]); xx = np.round(cx[:, None] + sx[:, None] * r + of).astype(int); yy = np.round(cy[:, None] + sy[:, None] * r * det + of).astype(int); tu = np.clip((w * 199).astype(int), 0, 199); tv = np.clip((v[None] * (55 if manh < .5 else 9)).astype(int), 0, 55); c = T[np.broadcast_to(tv, (n, m)), tu[:, None]]; k = (xx >= 0) & (xx < S) & (yy >= 0) & (yy < S)
    o[yy[:, ::-1][k[:, ::-1]], xx[:, ::-1][k[:, ::-1]]] = c[:, ::-1][k[:, ::-1]]; return o, of
def dam_sang(n, q, dai=1.5):      # nhát đâm: ngọn giáo sáng dọc lưỡi
    T = lua_kiem(); x, y, g = n; g = math.radians(g); u = np.array((math.sin(g), -math.cos(g))); p = np.array((-u[1], u[0])); o = np.zeros((420, 420, 3)); L0, L1 = 4 + 60 * em(q * 1.2), 58 + 62 * dai * min(1, q * 5 + .3)
    for s in np.linspace(L0, L1, 500):
        w = (s - L0) / max(1, L1 - L0); b = 15 * (1 - q) ** .8 * min(1, w / .5) * min(1, (1 - w) / .5)
        for t in np.linspace(-b, b, max(2, int(b * 4))): X, Y = np.round(np.array((x, y)) + u * s + p * t + 100).astype(int); X, Y = min(X, 419), min(Y, 419); o[Y, X] = T[min(55, int(abs(t) / 15 * 34)), int(40 + w * 150)]
    return o, 100


BAI = [(M32, 0, .1), (M32, 1, .06), (M32, 2, .05), (M32, 4, .05), (M32, 5, .06), (M33, 9, .05), (M33, 10, .04), (M33, 12, .06), (M33, 13, .08), (M33, 14, .06), (M33, 17, .06), (M33, 18, .07), (M33, 19, .06), (M33, 21, .06), (M22, 23, .05), (M22, 25, .09), (M22, 27, .05), (M22, 29, .08), (M22, 30, .05), (M22, 33, .06), (M22, 34, .05), (M22, 36, .05), (M22, 38, .06),
       (C1, 12, .1), (C1, 15, .12), (C1, 18, .12), (C1, 21, .12), (C1, 24, .06), (C1, 28, .06), (C1, 30, .16), (C1, 32, .18), (C1, 34, .24), (C1, 36, .12), (C1, 37, .08), (C1, 38, .08), (C1, 39, .08), (C1, 40, .5)]
S = np.r_[0, np.cumsum([b[2] for b in BAI])]
# nhát: khung trước, khung chạm, chiều, dẹt, dày, dài
NHAT = [(2, 3, 1, 1, .8, 1.25), (6, 7, -1, 1, .85, 1.3), (9, 10, 1, 1, .95, 1.5), (12, 13, 1, .34, .85, 1.45), None, (18, 19, -1, 1, .85, 1.35), (20, 21, -1, 1, .85, 1.35)]; DAM = 16; LUOT = 28; CUON = 23
CHAM = [3, 7, 10, 13, 16, 19]; T_ = [S[i] for i in CHAM]; TL = S[LUOT]; TB = TL + .42      # giờ trúng, giờ lướt, giờ bùng
PA = [(T_[0], .05), (T_[1], .06), (T_[2], .12), (T_[3], .05), (T_[4], .08), (T_[5], .05), (TL, .1), (TB, .1)]
that = lambda v: v + sum(p for th, p in PA if th < v - 1e-6); HET = S[-1] + sum(p for _, p in PA)
DI = PchipInterpolator([0, S[2], S[3], S[5], S[7], S[9], S[10], S[12], S[13], S[15], S[16], S[18], S[20], S[23], S[27], TL, TL + .3, 99], [-1.9, -1.8, -1.2, -1.1, -.75, -.45, .1, .15, .3, .1, 1.0, 1.05, .9, -.5, -.6, 4.0, 4.35, 4.35])
KC = [2.65, 2.2, 2.35, 2.35, 2.8, 2.4]
_d = [(0, 3.2), (T_[0] - .02, float(DI(T_[0])) + 2.2)]
for j, t_ in enumerate(T_): x_ = max(_d[-1][1], float(DI(t_)) + KC[j]); _d += [(t_ + .002, x_), (t_ + .1, x_ + [.12, .15, .25, .15, .35, .2][j])]
_d += [(S[25], _d[-1][1] + .25), (TL - .02, 2.75), (TL + .1, 2.6), (TB, 2.55), (TB + .3, 1.7), (TB + .5, 1.5), (99, 1.5)]; _d = np.array(_d); DOI = PchipInterpolator(_d[:, 0], _d[:, 1])
CAO = PchipInterpolator([0, T_[1], T_[1] + .1, T_[2] - .02, T_[2] + .1, T_[2] + .16, T_[2] + .22, TB, TB + .16, TB + .34, TB + .42, TB + .5, 99], [0, 0, 62, 70, 0, 12, 0, 0, 74, 0, 12, 0, 0])


def dt(tau, hh='west'):
    if tau < T_[0]: d = T_[0] - tau; return _khung_dt('j1', max(0, min(4, int(4 - d / .05))), hh) if d < .22 else _khung_dt('chay', int(tau * 26), hh)
    if tau >= TB: return _dau('nga2', [3, 4, 5, 6, 7, 8, 9][min(6, int((tau - TB) / .075))], hh)
    if tau >= TL: return _khung_dt('j1', 4 if tau < TL + .05 else 12, hh)
    if tau > S[25]: d = TL - tau; return _khung_dt('j1', max(0, min(4, int(4 - d / .05))), hh) if d < .24 else _khung_dt('chay', int(tau * 26), hh)
    j = max(i for i, v in enumerate(T_) if tau >= v); w = tau - T_[j]
    if j == 1: return _dau('nga2', 3 if w < .07 else 4, hh)
    if j == 2: return _dau('nga2', 6 if w < .07 else 8 if w < .13 else 7, hh)
    return _dau('trung2', rn.TRUNG[min(10, int(w / .034))], hh)


def in_ra(c, k):      # canh() -> một khung ảnh động
    P = nen_map().copy(); C = np.array(P.crop(CAT).convert('RGB')).astype(float); yy, xx = np.mgrid[:H_, :W_]; gx, gy = c['tam'][0] - CAT[0], c['tam'][1] - CAT[1]; mk = np.exp(-(((xx - gx) / c['mk'][0]) ** 2 + ((yy - gy) / c['mk'][1]) ** 2) ** 1.6); C *= 1 - (c['toi'] * mk)[..., None] * (1 - np.array([.62, .6, .86]) * .35)
    for loai, ds in c['lop']:
        if not ds: continue
        if loai == 'sang':
            for v in ds: phu(C, *v)
            continue
        L_ = Image.new('RGBA', P.size); _P[0] = L_
        for g in ds: g()
        a = np.array(L_.crop(CAT)).astype(float); al = a[..., 3:] / 255; C[:] = C.clip(0, 255) * (1 - al) + a[..., :3] * al
    rung = c['rung']; A = Image.fromarray(C.clip(0, 255).astype(np.uint8)); return ImageChops.offset(A, round(rung * (-1) ** k), round(rung * .5 * (-1) ** (k // 2))) if rung >= 1 else A
P_ = lambda: _P[0]
def khung(k): return in_ra(canh(k), k)
def canh(k):      # một nhịp: các lớp theo thứ tự vẽ ('hinh', [hàm vẽ]) / ('sang', [mảng sáng]) + chỗ người, đối thủ, độ tối, độ rung
    t = k * DT; tau, dung = rn._warp(t, PA); i = min(len(BAI) - 1, int(np.searchsorted(S, tau, 'right')) - 1); c, f, _ = BAI[i]; im = nguoi(c, f); xm = lambda v: X0 + float(DI(v)) * MX; x = xm(tau); ox, oc = X0 + float(DOI(tau)) * MX, float(CAO(tau)); d, q = dt(tau); rung = 0; r_ = 3 * (-1) ** k if dung else 0
    # bóng tối dồn quanh trận: nhẹ khi múa, sâu khi hút sáng, tắt êm sau khi bùng
    toi = .34 * em(tau / .3) + .3 * em((tau - S[CUON] + .05) / .3); toi *= 1 - em((t - that(TB)) / .35); tam = (x * .55 + ox * .45, Y0 - 60)
    # ---- vệt treo của từng nhát, rồi bị hút về lưỡi kiếm
    hut = em((tau - S[CUON]) / .4); nk = kiem(C1, 15); u_ = math.radians(nk[2]); hx, hy = x + 2 * (nk[0] + math.sin(u_) * 30 - FX), Y0 + 2 * (nk[1] - math.cos(u_) * 30 - FY)
    sau, truoc = [], []
    for m, nh in enumerate(NHAT):
        if nh is None: continue
        i0, i1, ch, det, day, dai = nh; T0 = S[i1]; w = t - that(T0 - 1e-5)
        if w < 0 or hut >= 1: continue
        n1, n2 = kiem(*BAI[i0][:2]), kiem(*BAI[i1][:2]); xa = xm(T0); h = min(1, .55 + w / .05); dd = em((w - .07) / .2)
        if dd < .97 and not (m == 5 and tau >= S[21]): e, of = vetb(n1, n2, ch, h, dd * .96, det, day * (1 - .85 * dd), dai); sau.append((e, xa - 2 * (FX + of), Y0 - 2 * (FY + of), 1.12 * (1 - em((dd - .45) / .4)), .55))
        if w > .1:      # mép sáng ở lại, chảy về lưỡi kiếm khi bị hút
            e, of = vetb(n1, n2, ch, 1, .06, det, day, dai, 1.); px, py = xa - 2 * (FX + of), Y0 - 2 * (FY + of)
            if hut > 0: s = 1 - .92 * hut; cx_, cy_ = xa + 2 * (n2[0] - FX), Y0 + 2 * (n2[1] - FY); e = nd.zoom(e, (s, s, 1), order=0) if s < .99 else e; px, py = (px - cx_) * s + cx_ + (hx - cx_) * hut, (py - cy_) * s + cy_ + (hy - cy_) * hut
            sau.append((e, px, py, .62 * em((w - .1) / .15) * (1 - .3 * hut), .9))
    w = t - that(S[DAM] - 1e-5)
    if 0 <= w < .3: e, of = dam_sang(kiem(*BAI[DAM][:2]), w / .3); truoc.append((e, xm(S[DAM]) - 2 * (FX + of), Y0 - 2 * (FY + of), 1.1, .6))
    w = tau - S[CUON] + .03; w2 = tau - TL
    if 0 <= w and w2 < 0: e = den(f'd_hut_2/{int(w / .035) % 18 + 1:02d}.png'); e = vien(e, 34, 70, 40, 24); sau.append((e, hx - 2 * 54, hy - 2 * 113, em(w / .16) * (.75 + .35 * em(w / .5)), .6))
    # lưỡi kiếm nóng lên
    kc = kiem(c, f)
    if CUON <= i <= LUOT + 1:
        a_ = em((tau - S[CUON]) / .4) * (1 - em((tau - TL - .05) / .3)); u = math.radians(kc[2]); s_ = np.zeros((420, 420, 3)); T = lua_kiem()
        for s in np.linspace(2, 60, 200):
            b = (8 + 3 * math.sin(t * 40)) * min(1, (62 - s) / 14)
            for v in np.linspace(-b, b, 40): s_[int(round(kc[1] - math.cos(u) * s + math.sin(u) * v + 100)), int(round(kc[0] + math.sin(u) * s + math.cos(u) * v + 100))] = T[min(55, int(abs(v) / 11 * 30)), 150]
        truoc.append((s_, x - 2 * (FX + 100), Y0 - 2 * (FY + 100), a_ * .85, .8))
    # lướt: đường sáng dài sát đất + trăng khuyết dẹt + bóng để lại
    vb = []; wL = t - that(TL - 1e-5)
    if 0 <= wL < 1.2:
        tb = t - that(TB); mo = 1 - em((tb) / .12); L0, L1 = xm(TL - .1) - 60, xm(TL + .3) + 150; n = int((L1 - L0) / 2); T = lua_kiem(); da = min(1, wL / .05); hh = 9 if wL < .1 else 9 - 6 * em((wL - .1) / .2); e = np.zeros((44, n, 3)); uu = np.arange(n) / n; jj = (60 + uu * 130).astype(int)
        for v in range(44):
            be = hh * np.minimum(1, np.minimum(uu, 1 - uu) / .16) + .3; q_ = abs(v - 22) / be; e[v] = np.where(((q_ < 1) & (uu < da))[:, None], T[np.clip((q_ * 30).astype(int), 0, 55), jj], 0)
        if mo > 0: sau.append((e, L0, Y0 - 62 - 44, 1.15 * mo, 1.))
        if wL < .4: n1, n2 = kiem(C1, 24), kiem(C1, 28); dd = em((wL - .07) / .28); e, of = vetb(n1, n2, -1, min(1, .5 + wL / .05), dd * .96, .4, .9, 1.75); sau.append((e, xm(TL + .06) - 2 * (FX + of), Y0 - 2 * (FY + of), 1.15, .6))
        for j in range(2):
            mo2 = .5 * (1 - em((wL - .03 - .04 * j) / .16)); xj = xm(TL - .06) + (xm(TL + .02) - xm(TL - .06)) * (.25 + .4 * j)
            if mo2 > .03: vb.append(lambda xj=xj, mo2=mo2: dan(P_(), _vang(nguoi(C1, 28), 1., mo2), xj - 2 * FX, Y0 - 2 * FY))
    tren = []; wB = t - that(TB - 1e-5)
    for j, i1 in enumerate(CHAM):
        w = t - that(S[i1] - 1e-5); lon = j == 2; hxj = X0 + float(DOI(S[i1] + .003)) * MX + 8; hyj = Y0 - (100 if j == 1 else 40 if lon else 74) - (30 if j == 1 else 0)
        if 0 <= w < .055: d = _nhuom(d, (255, 236, 170), .2)
        if 0 <= w < .15: s = co(sao(lon), (.8 if lon else .5) * (.7 + .3 * min(1, w / .05))); tren.append(lambda s=s, hxj=hxj, hyj=hyj, w=w: giua(P_(), s, hxj, hyj, 1 - em((w - .06) / .09)))
        tia(tren, that(S[i1]), t, hxj, hyj, 34 if lon else 20, 21 + j, 1.3 if lon else 1., .42 if lon else .32)
        if w >= 0: rung = max(rung, (13 if lon else 5) * math.exp(-w / .07))
    if 0 <= wL < .3: rung = max(rung, 8 * math.exp(-wL / .07))
    bong = [lambda: giua(P_(), _bong(im, .34), x + 2 * (128 - FX), Y0 + 4), lambda: giua(P_(), _bong(d, .32 - .12 * min(1, oc / 90)), ox, Y0 + 5)]
    # bùng sáng sau lưng địch
    if 0 <= wB < .62:
        kf = 0 if wB < .1 else min(20, 1 + int((wB - .1) / .05)); e = den(f'ta3_1_0.png') if kf == 0 else den(f'd_bung_1/{kf:02d}.png'); s = 1.18; e = nd.zoom(vien(e[:168], 24, 24, 46, 0), (s, s, 1), order=0); sau.append((e, X0 + float(DOI(TB)) * MX - 2 * 111 * s, Y0 + 10 - 2 * 164 * s, 1.1 * em((wB + .03) / .05), .7)); rung = max(rung, 20 * math.exp(-wB / .1))
        if wB < .07: d = _nhuom(d, (120, 40, 20), .35)
    tia(tren, that(TB), t, X0 + float(DOI(TB)) * MX, Y0 - 90, 60, 77, 1.7, .6)
    return dict(lop=[('bong', bong), ('hinh', vb), ('sang', sau), ('dich', [lambda: dan(P_(), d, ox + r_ - 2 * q[0], Y0 - oc - 2 * q[1])]), ('sang', truoc), ('nguoi', [lambda: dan(P_(), im, x - 2 * FX, Y0 - 2 * FY)]), ('hinh', tren)], toi=toi, tam=tam, mk=(330, 190), rung=rung, nguoi=((c, f, 0), im, x, Y0, Y0, (FX, FY)), dich=(ox + r_, Y0, oc))


def mau_chung(A):      # một bảng màu cho cả ảnh động, lấy từ mọi khung
    rg = np.random.default_rng(1); q = np.concatenate([np.array(a).reshape(-1, 3)[rg.integers(W_ * H_, size=1800)] for a in A]); s = np.concatenate([(lambda z: z[z[:, 3] > 0][:, :3])(np.array(im).reshape(-1, 4)) for im in (nguoi(C1, 12), nguoi(M32, 5), nguoi(M33, 13), _khung_dt('j1', 3, 'west')[0], _khung_dt('chay', 3, 'west')[0])]); s = s[rg.integers(len(s), size=70000)]; return Image.fromarray(np.concatenate([q, s]).astype(np.uint8)[None]).quantize(255, kmeans=3)
if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    n = int(HET / DT); soi = len(sys.argv) > 1; I = [int(v) for v in sys.argv[1].split(',')] if soi else range(n); print(n, 'khung', round(HET, 2), 'giây; trúng', [round(that(v) / DT) for v in T_], 'hút', round(that(S[CUON]) / DT), 'lướt', round(that(TL) / DT), 'bùng', round(that(TB) / DT))
    with ProcessPoolExecutor(9) as ex: A = list(ex.map(khung, [min(v, n - 1) for v in I]))
    if soi:
        W = Image.new('RGB', (4 * 480, -(-len(I) // 4) * 252))
        for j, a in enumerate(A): W.paste(a.resize((480, 252), Image.LANCZOS), (j % 4 * 480, j // 4 * 252)); ImageDraw.Draw(W).text((j % 4 * 480 + 4, j // 4 * 252 + 4), str(I[j]), fill='red')
        W.save(sys.argv[2])
        if len(I) <= 6:
            Z = Image.new('RGB', (2 * W_, -(-len(I) // 2) * H_)); [Z.paste(a, (j % 2 * W_, j // 2 * H_)) for j, a in enumerate(A)]; Z.save(sys.argv[2])
    else:
        bm = mau_chung(A[::2]); B = [a.quantize(palette=bm, dither=0) for a in A]
        for ten, ms in (('', 30), ('_cham', 80)): rn.luu((B, f'gen_ai/tong_hop/kiem_nam_b3_chieu1{ten}.gif', ms))
