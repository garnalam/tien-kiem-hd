# Vách đá, đáy hẻm của tools/tho_cao_nguyen.py (chạy từ tệp đó).
# ======================== vách đá nhiều khối nứt dọc ========================
VC = van_da(aC('vach_cao_hong').crop((0, 30, 192, 184)), (96., 64, 46), (182., 130, 76), (232., 186, 118), .84); VCW, VCH = VC.size; VC_ = [toi(VC, k) for k in ((1.04, 1.02, 1.0), (.94, .92, .94), (.82, .81, .88), (.70, .71, .80))]; VCT = [toi(VC, (.60, .56, .60)), toi(VC, (.50, .48, .56))]
MOI = [phang((214, 186, 132)), phang((198, 166, 114)), phang((184, 172, 108))]               # gờ đá sáng: đá, đá vàng, bám cỏ
def tam_(m, Q, uv, n):                                                                       # tấm bốn góc, tự lật cho mặt trước quay theo pháp tuyến n (mặt sau bị máy vẽ tính tối)
    Q = [np.asarray(q, float) for q in Q]; e = np.cross(Q[1] - Q[0], Q[2] - Q[0]) + np.cross(Q[2] - Q[0], Q[3] - Q[0])
    if e @ np.asarray(n, float) < 0: Q, uv = [Q[1], Q[0], Q[3], Q[2]], [uv[1], uv[0], uv[3], uv[2]]
    _quad_dinh(m, Q, uv, [n] * 4)
def tam_anh(m, im, a, b, c, d, n): ax, ay = m.at.patch(im); w, h = im.size; tam_(m, [a, b, c, d], [(ax + .02, ay + h - .02), (ax + w - .02, ay + h - .02), (ax + w - .02, ay + .02), (ax + .02, ay + .02)], n)
def vach(m, ds, y0, y1, seed, ben=1, tang=1.9, ra=1., bo_bac=-.35, loe=.35):
    """vách đá dọc đường ds (đất ở bên phải khi đi theo ds nếu ben = 1): từng cột đá thò thụt, mỗi cột gãy góc ở giữa, nứt dọc, đỉnh cao thấp, gờ ngang so le"""
    g = np.random.default_rng(seed); P = np.array(ds, float); L = np.concatenate(([0], np.cumsum(np.hypot(*np.diff(P, axis=0).T)))); S = [0.]
    while S[-1] < L[-1] - .9: S.append(S[-1] + (g.uniform(.35, .6) if g.random() < .20 else g.uniform(1.0, 2.5)))
    S[-1] = L[-1]; at_ = lambda s: np.array([np.interp(s, L, P[:, 0]), np.interp(s, L, P[:, 1])]); Q = [at_(s) for s in S]; n_ = len(Q); NN_ = []
    for i in range(n_): d = Q[min(n_ - 1, i + 1)] - Q[max(0, i - 1)]; d /= np.linalg.norm(d) + 1e-9; NN_.append(np.array((d[1], -d[0])) * ben)
    H = y1 - y0; T = [m.at.patch(t) for t in VC_]; TT = [m.at.patch(t) for t in VCT]; cu = 0.; pt = lambda C, n, q, y: (C[0] + n[0] * q, y, C[1] + n[1] * q)
    for i in range(n_ - 1):
        A, B, na, nb = Q[i], Q[i + 1], NN_[i], NN_[i + 1]; nn = na + nb; nn /= np.linalg.norm(nn) + 1e-9
        ks = (B - A) / (np.linalg.norm(B - A) + 1e-9); A_, B_ = A - ks * (.7 if i == 0 else 0), B + ks * (.7 if i == n_ - 2 else 0); ax, ay = TT[1]; w_ = min(VCW - 4, np.linalg.norm(B_ - A_) / U)      # lớp vách sẫm phía sau: khe nào cũng nhìn thấy đá
        tam_(m, [pt(A_, na, -.8, y0), pt(B_, nb, -.8, y0), pt(B_, nb, -.8, y1 - .02), pt(A_, na, -.8, y1 - .02)], [(ax + 2, ay + VCH - 2), (ax + 2 + w_, ay + VCH - 2), (ax + 2 + w_, ay + 2), (ax + 2, ay + 2)], (nn[0], .14, nn[1]))
        if nn[1] < bo_bac: continue
        w = np.linalg.norm(B - A); tan_ = (B - A) / w; hep = w < .7; o = -g.uniform(.35, .7) if hep else float(g.choice((-.15, .06, .22, .42, .66, .9))) * ra
        if not hep and abs(o - cu) < .12: o += .24
        cu = o; f = g.uniform(.34, .66); C = A + (B - A) * f; nc = nn; lo = [0., 0. if hep else g.uniform(.10, .34), 0.]; lo[0] = -g.uniform(0, .16); lo[2] = -g.uniform(0, .16); DS_ = [(A, na), (C, nc), (B, nb)]      # ba điểm: hai mép lùi, giữa nhô
        cap = y1 - (.035 if o <= .1 else g.uniform(.04, .22) if g.random() < .55 else min(H * .3, g.uniform(.3, 1.1))); k = max(1, round((cap - y0) / tang * g.uniform(.75, 1.25))); ys = [cap] + sorted([cap - (cap - y0) * (l + g.uniform(-.34, .34)) / k for l in range(1, k)], reverse=True) + [y0]; nua = [w * f, w * (1 - f)]; px = [min(VCW - 3, v / U) for v in nua]; u0 = g.uniform(1, VCW - sum(px) - 1) if sum(px) < VCW - 3 else 1.
        for j in (0, 1): c0_, c1_ = DS_[j], DS_[j + 1]; o > -.1 and tam_anh(m, lat2(MOI[g.integers(3)], px[j], 14), pt(*c0_, o + lo[j], cap), pt(*c1_, o + lo[j + 1], cap), pt(*c1_, -.6, cap), pt(*c0_, -.6, cap), (0, 1, 0))
        if cap < y1 - .015:                                                                 # cột thấp hơn mặt đất: bịt mặt đứng phía sau, khỏi hở khe
            ax, ay = T[1]; h_ = min(VCH - 3, (y1 - cap + .1) * .839 / U)
            for j in (0, 1): c0_, c1_ = DS_[j], DS_[j + 1]; u = u0 + (px[0] if j else 0); tam_(m, [pt(*c0_, -.02, cap - .1), pt(*c1_, -.02, cap - .1), pt(*c1_, -.02, y1), pt(*c0_, -.02, y1)], [(ax + u, ay + 1 + h_), (ax + u + px[j], ay + 1 + h_), (ax + u + px[j], ay + 1), (ax + u, ay + 1)], (nn[0], .14, nn[1]))
        for l in range(k):
            ya, yb = ys[l], ys[l + 1]; o2 = o + g.uniform(.02, .15) + loe * (l + 1) / k * .5; hh = min(VCH - 3, (ya - yb) * .839 / U); v0 = ((y1 - ya) * .839 / U + g.uniform(0, 9)) % max(1, VCH - hh - 2); sau_ = y1 - (ya + yb) / 2; q = 0 if sau_ < 3.4 else 1 if sau_ < 7 else 2 if sau_ < 11 else 3
            for j in (0, 1):
                (P0, n0_), (P1, n1_) = DS_[j], DS_[j + 1]; T0 = np.array(pt(P0, n0_, o + lo[j], 0)); T1 = np.array(pt(P1, n1_, o + lo[j + 1], 0)); e = T1 - T0; no = np.array((e[2], 0, -e[0])) * ben; no = no / (np.linalg.norm(no) + 1e-9); t_ = q if j == (1 if ben > 0 else 0) or hep else min(3, q + 1); ax, ay = TT[min(1, q // 2)] if hep else T[t_ if g.random() < .75 else q]; u = u0 + (px[0] if j else 0)
                tam_(m, [pt(P0, n0_, o2 + lo[j], yb), pt(P1, n1_, o2 + lo[j + 1], yb), pt(P1, n1_, o + lo[j + 1], ya), pt(P0, n0_, o + lo[j], ya)], [(ax + u, ay + v0 + hh), (ax + u + px[j], ay + v0 + hh), (ax + u + px[j], ay + v0), (ax + u, ay + v0)], (no[0], .14, no[2]))
            ax, ay = TT[0] if q < 2 else TT[1]
            if not hep:
                for (C_, n), s, lk in ((DS_[0], -1, lo[0]), (DS_[2], 1, lo[2])): W_ = min(40., (o2 + .85) / U); R = [pt(C_, n, -.85, yb), pt(C_, n, o2 + lk, yb), pt(C_, n, o + lk, ya), pt(C_, n, -.85, ya)]; uv = [(ax + 3, ay + v0 + hh), (ax + 3 + W_, ay + v0 + hh), (ax + 3 + W_, ay + v0), (ax + 3, ay + v0)]; tam_(m, R, uv, (tan_[0] * s, .1, tan_[1] * s))
            if l < k - 1:
                o3 = o2 + (g.uniform(.14, .55) if g.random() < .45 else .01)
                if o3 - o2 > .08 and not hep:
                    im = MOI[g.integers(3)] if q < 2 else phang(np.array((150., 132, 104)) * (.9 if q == 2 else .75))
                    for j in (0, 1): tam_anh(m, lat2(im, px[j], max(2, (o3 - o2) / U)), pt(*DS_[j], o3 + lo[j], yb), pt(*DS_[j + 1], o3 + lo[j + 1], yb), pt(*DS_[j + 1], o2 + lo[j + 1] - .05, yb), pt(*DS_[j], o2 + lo[j] - .05, yb), (0, 1, 0))
                o = o3
def chan_vach(m, ds, y, seed, n, xa=(1.0, 2.4)):                                             # đá vỡ rơi quanh chân vách
    g = np.random.default_rng(seed); V3 = Vach([VC], (198., 166, 116), seed); L = [math.hypot(c - a, d - b) for (a, b), (c, d) in zip(ds, ds[1:])]; S = np.cumsum([0] + L)
    for _ in range(n):
        s = g.uniform(.5, S[-1] - .5); i = min(len(L) - 1, int(np.searchsorted(S, s, 'right')) - 1); (a, b), (c, d) = ds[i], ds[i + 1]; t = (s - S[i]) / L[i]; v = g.uniform(*xa); x, z = a + (c - a) * t + (d - b) / L[i] * v, b + (d - b) * t - (c - a) / L[i] * v
        if -47 < x < 34: V3.cot(m, x, z, g.uniform(.34, .85), g.uniform(.3, 1.25), y - .05, False)
mv = M(at); vach(mv, TR_TAY, -.05, HT, 21); vach(mv, TR_DONG, -.05, HT, 22); vach(mv, TR_MUI2, -.05, HT, 23); chan_vach(mv, TR_TAY, 0, 41, 30, (.9, 1.7)); chan_vach(mv, TR_DONG, 0, 42, 11, (.9, 1.7)); MH['vach_tren'] = mv
mh = M(at); vach(mh, TR_MUI1, YD, HT - .02, 24, 1, 2.7, 1.15); vach(mh, DU_DONG, YD, 0, 25, 1, 2.5, 1.15); vach(mh, DU_NAM1, YH - .05, 0, 26); vach(mh, DU_NAM2, YH - .05, 0, 27); vach(mh, HE_DONG, YD, YH, 28, 1, 2.5, 1.1)
vach(mh, D1, YD, 0, 29, 1, 2.5, 1.2, -.2); vach(mh, D2, YD, 2.4, 30, 1, 2.7, 1.2, -.2); vach(mh, TRU + TRU[:1], YD, 3.6, 31, 1, 2.7, .7, loe=2.4); chan_vach(mh, DU_NAM1, YH, 43, 10, (1., 2.4)); chan_vach(mh, DU_NAM2, YH, 44, 26, (1., 2.4)); MH['vach_hem'] = mh; print('tam giac vach', len(mv.v) // 3, len(mh.v) // 3)
m = M(at); V2 = Vach([VC], (188., 158, 112), 5)                                              # tháp đá mọc từ đáy hẻm, chìm dần vào sương
for x, z, r, h in ((33.4, 2.6, 1.8, 8.6), (31.4, 25.4, 1.7, 7.4), (29.4, 46.0, 2.0, 7.0), (47.6, -13., 2.3, 12.4), (50.6, -15.4, 1.6, 9.2), (36.4, -46., 2.4, 11.8), (24.6, -58., 3.0, 13.2), (2., -66., 3.4, 14.0), (-8., -71., 2.6, 10.6), (-26., -62., 3.2, 13.0), (-47., -68., 3.6, 14.6), (-52., -63., 2.4, 10.), (54, -52, 3., 12.)): V2.cot(m, x, z, r, h, YD)
MH['thap_da'] = m
_x0, _z0, _w, _d, _q = -110., -120., 210., 190., 5                                          # đáy hẻm: ảnh nhỏ, xa và mờ sương nên hạt to không lộ
g = np.random.default_rng(77); _n = [nd.gaussian_filter(g.standard_normal((_d * _q if isinstance(_d, int) else int(_d * _q), int(_w * _q))), s) for s in (14, 4, 1.2)]; _n = [n / n.std() for n in _n]; t = np.array((150., 122, 88)) * (1 + .10 * np.round(_n[0] * 1.5) / 1.5 + .07 * np.round(_n[1] * 1.5) / 1.5 + .04 * _n[2])[..., None]; k = np.abs(_n[0] + .4 * _n[1]) < .10; t[k] = t[k] * .5 + np.array((196., 172, 130)) * .5      # vệt lòng suối cạn
m = M(at2); ax, ay = at2.patch(YS(t)); hh, ww = t.shape[:2]; m.quad((_x0, YD, _z0 + _d), (_x0 + _w, YD, _z0 + _d), (_x0 + _w, YD, _z0), (_x0, YD, _z0), (ax + .5, ay + .5, ax + ww - .5, ay + hh - .5), (0, 1, 0)); MH['day_hem'] = m; moc('vach')
m = M(at); cua_hem(m, VC, XCH, (ZD0 + ZD1) / 2, -1, YH - .05); MH['cua_hem'] = m
