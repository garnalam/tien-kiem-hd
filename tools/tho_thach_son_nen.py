# Mặt đất của tools/tho_thach_son.py (chạy từ tệp đó) -> nen.png. Đặt GIU_NEN=1 để dùng lại ảnh cũ khi chỉ sửa đồ.
H_, W_ = round(D0 / U), round(W0 / U); yy, xx = np.mgrid[0:H_, 0:W_]; XX, ZZ = ((xx + .5) * U - W0 / 2).astype(np.float32), ((yy + .5) * U - D0 / 2).astype(np.float32); san, n0, n1 = dat_vang(XX, ZZ, DATV, 5)
lt = np.zeros((H_, W_))                                                                    # lối mòn do người đi nhiều
for ds, r in (([(0, 3), (3.4, 11), (3.6, 21), (-2, 22.6), (-13, 21.6), (-26, 14.6), (-26.4, 4)], 2.3), ([(3, 2), (22, 1.6), (34, 1.2), (70, .6)], 2.7), ([(22, 2), (22, 14), (18.4, 20.4), (4, 22)], 2.2)): lt = np.maximum(lt, np.clip(1.25 - gan_duong(XX, ZZ, ds) / r + .22 * np.round(n1 * 2) / 2, 0, 1))
san = tron_(san, SOIV, np.round(lt * 4) / 4 * .5)
CO_ = []                                                                                    # cỏ mọc ven: (khoảng cách, bề rộng)
q = gan_duong(XX, ZZ, [(-70, ZV + .5), (-5, ZV + .5)]); q = np.minimum(q, gan_duong(XX, ZZ, [(5, ZV + .5), (70, ZV + .5)])); CO_.append((q, 1.0))
CO_.append((gan_duong(XX, ZZ, RIA0[::3] + [RIA0[-1]]), 1.5)); CO_.append((gan_duong(XX, ZZ, [(-3, 34.6), (13, 34.8)]), 2.4)); CO_.append((gan_duong(XX, ZZ, [tg(-20, -4), tg(9.6, -4)]), 1.2)); CO_.append((gan_duong(XX, ZZ, [(-42, 14), (-42, 20)]), 2.0)); CO_.append((gan_duong(XX, ZZ, [(30, 23), (29, 17), (31, 11.4), (37, 8.6), (70, 7)]), 1.1)); CO_.append((gan_duong(XX, ZZ, [(48, -3.6), (70, -3.6)]), 3.0)); CO_.append((gan_duong(XX, ZZ, [(47, 7.6), (70, 7.6)]), 3.0))
_cd = co_dat(XX, ZZ, 7, .35); k = np.zeros((H_, W_), bool)
for q, r in CO_: k |= q + .75 * n1 + .5 * n0 < r
san[k] = _cd[k]; del _cd
# Quy tắc lát (anh dặn 22/12/2026): đường gạch liền một mạch từ cổng tây qua chân bậc thang lớn tới cổng đông (cửa hẻm sang Cao Nguyên Gió), có bó vỉa; phần còn lại toàn đất.
def o_dat(x0, x1, z0, z1): return np.s_[round((z0 + D0 / 2) / U):round((z1 + D0 / 2) / U), round((x0 + W0 / 2) / U):round((x1 + W0 / 2) / U)]
moc_chung.rng = np.random.default_rng(77); o = o_dat(-68, 68, -5, 9); X, Z = XX[o], ZZ[o]; a0, b0 = on(10, 4, X.shape), on(3, 4, X.shape); VIA = .50; LAT = (Z > -1.2) & (Z < 5.0)
LX_ = np.pad(LAT, ((0, 0), (40, 0)), 'edge'); dt_, (iy, ix) = nd.distance_transform_edt(LX_, return_indices=True); dt_ = dt_[:, 40:] * U; ix = ix[:, 40:] - 40; iy = iy[:, 40:]; doc = np.abs(ix - np.arange(X.shape[1])) > np.abs(iy - np.arange(X.shape[0])[:, None]); S_ = san[o]
ria = np.zeros_like(LAT)
for a, b in ((3, 2), (2, 1), (1, 1)): ria |= np.roll(LAT, (a, b), (0, 1))
ria[:5] = ria[:, :5] = False; S_[ria & ~LAT] *= .80; P = phien(X[0], Z[:, 0], 31, (.62, .84), (.78, 1.30), (.05, .12), .026); S_[LAT] = np.array((190., 160, 118)); to_da(S_, dt_ > VIA + .05, P, a0, b0, 31, 9., .98, nut_=0.)
t = np.where(doc, Z, X); k_ = np.floor(t / 1.9 + .3); m_ = t / 1.9 + .3 - k_; via = LAT & (dt_ <= VIA); goc = doc != np.roll(doc, 1, 1); goc[:, 0] = False
kk = np.random.default_rng(8).random(997)[(k_.astype(int) * 7 + doc * 131 + (np.where(doc, X, Z) // 6).astype(int) * 29) % 997]; a = np.array((212., 196, 166)) * (.95 + .09 * kk + .022 * np.round(b0 * 1.6) / 1.6)[..., None]; a[dt_ > VIA - 1.8 * U] *= .82; a[dt_ < 1.6 * U] *= 1.06; a[(m_ < .022) | goc] *= .70; S_[via] = a[via]      # bó vỉa
bui = a0 * .6 + b0 * .4 + .55 * np.exp(-dt_ / .7); bui = (.13 * (bui > .5) + .13 * (bui > .8))[..., None] * LAT[..., None]; S_ = S_ * (1 - bui) + np.array((216., 172, 112)) * bui; ngoai = ~LAT & (np.roll(LAT, (5, 0), (0, 1)) | np.roll(LAT, (-5, 0), (0, 1)) | np.roll(LAT, (0, 5), (0, 1))); ngoai[:8] = ngoai[-8:] = ngoai[:, :8] = False; bui_co(S_, ngoai & (b0 > .1), 25, 110); san[o] = S_
def bong(x0, x1, z0, z1, k=.28, r=.5): o = o_dat(max(-68, x0 - 4), min(68, x1 + 4), max(-52, z0 - 4), min(52, z1 + 4)); san[o] = bong_(san[o], XX[o], ZZ[o], x0, x1, z0, z1, k, r)      # bóng dồn quanh chân khối
bong(-68, -4.6, -20, ZV + .5, .30, .7); bong(4.6, 68, -20, ZV + .5, .30, .7); bong(-4.6, 4.6, -11, ZB0, .3, .45)
o = o_dat(0, 68, 0, 48); X, Z = XX[o], ZZ[o]; q = (X - TA_[0]) * -UZ + (Z - TA_[1]) * UX; san[o] *= (1 - .32 * np.exp(-np.clip(-HWT - .2 - q, 0, 9) / .8) * (X < 42))[..., None]      # chân Trường Thành phía sân
q = np.hypot((XX - 12.9) / 5.0, (ZZ - 13.4) / 3.0); san *= (1 - .30 * np.exp(-np.clip(q - .9, 0, 9) * 3.2))[..., None]                                   # chân tảng đá
YS(san).save(OUT + 'nen.png'); moc('nen')
