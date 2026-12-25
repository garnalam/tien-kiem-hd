# Mặt đất và vách của tools/tho_cao_nguyen.py (chạy từ tệp đó). GIU_NEN=1: dùng lại nen.png khi chỉ sửa đồ.
VIA = .50
def lat_duong(S_, X, Z, LAT, seed):
    """lát đá liền một mạch trong mặt nạ LAT, có bó vỉa (theo quy tắc anh dặn 22/12/2026)"""
    a0, b0 = on(10, 4, X.shape), on(3, 4, X.shape); LX_ = np.pad(LAT, 40, 'edge'); dt_, (iy, ix) = nd.distance_transform_edt(LX_, return_indices=True); c_ = np.s_[40:-40, 40:-40]; dt_ = dt_[c_] * U; ix, iy = ix[c_] - 40, iy[c_] - 40; doc = np.abs(ix - np.arange(X.shape[1])) > np.abs(iy - np.arange(X.shape[0])[:, None]); ria = np.zeros_like(LAT)
    for a, b in ((3, 2), (2, 1), (1, 1)): ria |= np.roll(LAT, (a, b), (0, 1))
    ria[:5] = ria[:, :5] = False; S_[ria & ~LAT] *= .80; P = phien(X[0], Z[:, 0], seed, (.62, .84), (.78, 1.30), (.05, .12), .026); S_[LAT] = np.array((168., 150, 112)); to_da(S_, dt_ > VIA + .05, P, a0, b0, seed, 9., .97, nut_=0.)
    t = np.where(doc, Z, X); k_ = np.floor(t / 1.9 + .3); m_ = t / 1.9 + .3 - k_; via = LAT & (dt_ <= VIA); goc = doc != np.roll(doc, 1, 1); goc[:, 0] = False
    kk = np.random.default_rng(8).random(997)[(k_.astype(int) * 7 + doc * 131 + (np.where(doc, X, Z) // 6).astype(int) * 29) % 997]; a = np.array((206., 193, 166)) * (.95 + .09 * kk + .022 * np.round(b0 * 1.6) / 1.6)[..., None]; a[dt_ > VIA - 1.8 * U] *= .82; a[dt_ < 1.6 * U] *= 1.06; a[(m_ < .022) | goc] *= .70; S_[via] = a[via]
    ngoai = ~LAT & (np.roll(LAT, (5, 0), (0, 1)) | np.roll(LAT, (-5, 0), (0, 1)) | np.roll(LAT, (0, 5), (0, 1))); ngoai[:8] = ngoai[-8:] = ngoai[:, :8] = False; bui_co(S_, ngoai & (b0 > -.2), 25, 260); return S_
def bong_(san, X, Z, x0, x1, z0, z1, k=.28, r=.5): q = np.hypot(np.maximum(np.maximum(x0 - X, X - x1), 0), np.maximum(np.maximum(z0 - Z, Z - z1), 0)); return san * (1 - k * np.exp(-q / r) * (q < 4))[..., None]
def co_cn(X, Z, seed, nhieu=1.0):                                                            # cỏ cao nguyên cuối thu: gần kín, vệt ngả theo gió (ngang), ít chỗ lộ đất
    a = co_dat(X, Z, seed, nhieu); n = on(7, 4, X.shape); s = nd.gaussian_filter(np.random.default_rng(seed + 8).standard_normal((X.shape[0] // 2 + 1, X.shape[1] // 2 + 1)), (.7, 4.2)); s /= s.std(); s = np.kron(s, np.ones((2, 2)))[:X.shape[0], :X.shape[1]]
    a *= (1 + .045 * np.round(s * 1.4) / 1.4 + .035 * np.round(n * 1.4) / 1.4)[..., None]; k = s > 1.9; a[k] = a[k] * .5 + np.array((214., 200, 124)) * .5; return a
def mon(a, X, Z, ds, r, k=.55):                                                              # lối người đi nhiều: cỏ thấp và nhạt đi, không thành đường đất
    l = np.clip(1.2 - gan_duong(X, Z, ds) / r + .25 * np.round(on(3, 4, X.shape) * 2) / 2, 0, 1); return tron_(a, (198., 180, 116), np.round(l * 4) / 4 * k)

# ======================== mặt tầng dưới -> nen.png ========================
if not (os.environ.get('GIU_NEN') and os.path.exists(OUT + 'nen.png')):
    H_, W_ = round(D0 / U), round(W0 / U); yy, xx = np.mgrid[0:H_, 0:W_]; XX, ZZ = (X0N + (xx + .5) * U).astype(np.float32), (Z0N + (yy + .5) * U).astype(np.float32); san = co_cn(XX, ZZ, 7)
    for ds, r in (([(-36, 6), (-35, 9)], 1.9), ([(-20.4, 5), (-19.6, 9.4)], 1.9), ([(9.6, 5), (8, 8), (2.6, 9.6)], 1.9), ([(2, 12), (12, 9.6), (19.6, 7.6)], 1.7), ([(0, 17), (8, 20.4), (15, 21)], 1.5), ([(-27.6, 3), (-28, 9)], 1.5)): san = mon(san, XX, ZZ, ds, r)
    LAT = ((XX < -15) & (ZZ > 9) & (ZZ < 15)) | ((np.abs(XX - CX_) < 3.1) & (ZZ > ZB0 - .6) & (ZZ < 26.4)); LAT |= np.hypot(XX - SX, ZZ - SZ) < SR - .3; san = lat_duong(san, XX, ZZ, LAT, 31)
    san = bong_(san, XX, ZZ, -70, CX_ - 4.6, -20, -10.8, .32, .8); san = bong_(san, XX, ZZ, CX_ + 4.6, 18, -20, -10.8, .32, .8); san = bong_(san, XX, ZZ, 18, 27, -20, -16.2, .32, .8); san = bong_(san, XX, ZZ, CX_ - 4.5, CX_ + 4.5, -11, ZB0, .28, .45)
    for x, z in NHA: q = np.hypot(XX - x, ZZ - z - .3); san *= (1 - .34 * np.exp(-np.clip(q - 5.1, 0, 9) / .9))[..., None]
    q = np.hypot(XX - SX, ZZ - SZ); san *= (1 - .28 * np.exp(-np.clip(q - SR, 0, 9) / .45))[..., None]
    x0_, z0_ = X0N, Z0N; q = che(DUOI, x0_, z0_, W_, H_); san *= np.where(q < .16, 1.12, np.where(q < .30, .90, 1.))[..., None]; YS(san).save(OUT + 'nen.png'); del san, XX, ZZ, xx, yy, q
def tam_phang(P, y, x0, z0, w, d):                                                           # đa giác phẳng, vân lấy từ một ảnh riêng phủ (x0, z0, w, d)
    m = M(_A1); V = np.array(P, float)
    for t in tam_giac(V): p = [V[i] for i in t[::-1]]; p = p + p[2:]; _quad_dinh(m, [(x, y, z) for x, z in p], [((x - x0) / w, (z - z0) / d) for x, z in p], [(0, 1, 0)] * 4)
    return m
MH['mat_san'] = tam_phang(DUOI, 0, X0N, Z0N, W0, D0); moc('nen')

# ======================== mặt tầng trên, đất dưới bậc nam, bờ bên kia ========================
mt = M(at2); _bo = M(at)                                                                     # _bo: không dùng, doi() đòi một khối để vẽ bờ
def ve_tren(X, Z):
    a = co_cn(X, Z, 41, 1.05)
    for ds, r in (([(CX_, -11), (CX_, -20), (4, -23.4), (14, -24), (24, -21.6)], 2.0), ([(CX_, -19), (-20, -21.4), (-31, -20)], 1.7)): a = mon(a, X, Z, ds, r, .5)
    q = np.hypot((X - 25.2) / 4.6, (Z + 25.) / 3.9); k = q + .16 * on(3, 4, X.shape) < 1; d = np.array(DINHD) * 1.04 * (1 + .05 * np.round(on(4, 4, X.shape) * 1.5) / 1.5 + .03 * np.round(on(1, 2, X.shape)))[..., None]; a[k] = d[k]      # mũi đá: cỏ mỏng, lộ đá
    a = bong_(a, X, Z, 23, 27.4, -26.8, -24.6, .3, .5); return bong_(a, X, Z, CX_ - 4.4, CX_ + 4.4, -12, -11.2, .18, .5)
doi(mt, _bo, o0(TREN), 0, HT, ve_tren, 41)
def ve_hem(X, Z):
    a = co_cn(X, Z, 61, .45) * np.array((.94, .93, .92)); d_ = dat_vang(X, Z, DATV, 5)[0]; k = X + 2.6 * on(9, 4, X.shape) + 1.2 * on(3, 4, X.shape) < -22.5; a[k] = d_[k]      # phía cửa hẻm là đất vàng như bên Thạch Sơn Phái, càng gần bậc càng nhiều cỏ
    LAT = ((np.abs(X - CX_) < 3.5) & (Z > ZS0 - 1.2) & (Z < ZD1)) | ((X < CX_ + 3.5) & (Z > ZD0) & (Z < ZD1)); a = lat_duong(a, X, Z, LAT, 37); a = bong_(a, X, Z, -70, CX_ - 4.6, 20, 27.2, .36, .9); a = bong_(a, X, Z, CX_ + 4.6, 13, 20, 26.8, .36, .9); return bong_(a, X, Z, CX_ - 4.6, CX_ + 4.6, 20, ZS0, .28, .5)
doi(mt, _bo, o0(HEM), YH - 1, YH, ve_hem, 61); doi(mt, _bo, o0(DONG1), -1, 0, lambda X, Z: co_cn(X, Z, 81, .8) * .97, 81); doi(mt, _bo, o0(DONG2), 1, 2.4, lambda X, Z: co_cn(X, Z, 82, .8) * .97, 82); doi(mt, _bo, o0(TRU), 3, 3.6, lambda X, Z: co_cn(X, Z, 83, .5), 83); MH['mat_tren'] = mt; moc('mat tren')
