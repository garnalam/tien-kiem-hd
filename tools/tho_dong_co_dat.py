# Phần cuối của tools/tho_dong_co.py: đặt vật, cỏ, va chạm, người, bò, quái, gió, nước, cổng.
P = []; RANH = []
def add(k, x, z, y=None, q=0.): P.append((k, x, cao_d(x, z) if y is None else y, z, q))
def R2(x0, x1, z0, z1, q=0.): RANH.append((x1 - x0, z1 - z0, (x0 + x1) / 2, (z0 + z1) / 2, q))
def ranh_doan(a, b, day=.8, them=.4): a, b = np.array(a, float), np.array(b, float); c_ = (a + b) / 2; d_ = b - a; RANH.append((float(np.hypot(*d_)) + them, day, float(c_[0]), float(c_[1]), -math.degrees(math.atan2(d_[1], d_[0]))))
def thua(ds, k=2): return list(ds[::k]) + ([ds[-1]] if (len(ds) - 1) % k else [])
for k in ('mat_duoi', 'vach_nam', 'vach_hem', 'day_hem', 'bac_nam', 'khe_da', 'da_suoi', 'cau_da', 'ke_ranh', 'tuong_nam', 'mat_ruong', 'bo_ruong', 'ruong_ke'): add(k, 0, 0, 0)
add('mang_da', -13., -20.6, 0); add('nha_rom', *NHA, 0); add('nha_rom_mai', *NHA, 0); add('chuong', *CHU, 0); add('mai_chuong', *CHU, 0); add('dong_rom', *ROM, 0); add('bo_sao', CHU[0] + 5.4, CHU[1] + 7.0, 0)
KHUC = [('khuc_go', -34.8, 7.3, 14), ('khuc_go_n', -27.6, 6.3, -4), ('khuc_go_n', -38.6, 21.6, 62)]
for k, x, z, q in KHUC: add(k, x, z, 0, q)
for x, z in ((-38.6, -25.4), (-37.6, -24.7), (-26.4, -25.4)): add('chum', x, z, 0)
CAYT = [('thong_gia', 44, -36), ('thong_gia_n', 38.4, -38.4), ('thong_lun', 49.4, -37.2), ('thong_lun_n', 50, 4.4), ('trac_bach', -45.6, -41.6), ('trac_bach_n', -43.0, -42.6), ('trac_bach', -22.4, -40.4), ('trac_bach_n', -19.8, -41.4), ('trac_bach', 6, -40.4), ('trac_bach_n', 8.8, -39.2), ('trac_bach_n', 34, -43.4), ('thong_lun', 12.4, -43.4), ('thong_gia_n', -33, -43.6), ('cay_hong', -41.4, -37.0), ('cay_hong_n', -22.8, -34.6), ('thong_lun_n', 62, -27), ('thong_gia_n', 63, 9), ('thong_lun', 60.6, 24.6), ('thong_gia', -9.4, -45), ('trac_bach', 55.6, -42)]
CAYT += [('thong_lun', 13.4, 45.4, YH), ('thong_gia_n', -14.6, 38.4, YH), ('thong_lun_n', -27, 47, YH)]
for k, x, z, *y in CAYT: add(k, x, z, *y)
DAT_DA = [('da_to', 43.6, 16.8), ('da_to_n', 47.2, 19.8), ('da_nho', 41.2, 18.6), ('da_to_n', 30.4, -20.6), ('da_nho', 32.6, -21.4), ('da_nho', 34.2, 22.0), ('da_to_n', 50, -14.0), ('da_nho', 48.2, -13.2), ('da_nho', 8.2, 13.2), ('da_to_n', -40.6, 24.8), ('da_nho', 37.4, 8.0), ('da_to_n', 41.4, 26.4), ('da_nho', 47.4, -29.2), ('da_to_n', 36.6, -31.6), ('da_nho', -16.4, -15.6), ('da_nho', 28.6, 7.8), ('da_nho', 50.6, 10.2), ('da_nho', -24, 25.8), ('da_nho', -9.4, -41.4), ('da_to_n', 1.4, -43.4), ('da_nho', 13.2, 24.6),
          ('da_to', -7.8, 36.4, YH), ('da_to_n', 9.6, 37.0, YH), ('da_nho', -6.4, 47, YH), ('da_nho', 7.2, 46.4, YH), ('da_to_n', -21, 43, YH)]
for k, x, z, *y in DAT_DA: add(k, x, z, *y)
BUI = [('bui_cam', -41, -20.6), ('bui_cam_n', -39.2, -19.6 - 1.6), ('bui_cam', 12.4, -33), ('bui_cam_n', -12.4, 24.8), ('bui_cam', 33, -30.2), ('bui_cam_n', 48.4, -1.6), ('bui_cam', 36, 26.6), ('bui_cam_n', 27.4, -12.4), ('bui_cam', -20.4, -6.8 - 9.6), ('bui_cam_n', 4.2, -36.6), ('bui_cam', 52, 22), ('bui_cam', 10.6, 38.6 + 3, YH), ('bui_cam_n', -10, 42.4, YH)]
for k, x, z, *y in BUI: add(k, x, z, *y)
LAU = [(28, -27), (30, -14), (27.8, -9.4), (47, -10.8), (51, -24), (28.4, 6.6), (33, 13), (30.6, 17.4), (46, 6), (51.6, 13.6), (37, 24.4), (48, 25.4), (41, 8.4), (52, 1.6), (35.4, -26.4), (11.6, 23.2), (-41.6, 26), (-9.4, 25.4), (1.8, -40), (13.4, -28.4), (40, -13.4), (45.6, -21.8), (36.6, -16.4), (39.4, 13.6), (46.4, 13), (13, 9.6), (-20, -43), (56, -16), (57, 18), (-16, 35, YH), (13.6, 37, YH), (-9.6, 45, YH)]
g = np.random.default_rng(5); cd_ = lambda x, z: float(gan_d(np.array([float(x)]), np.array([float(z)]), SU)[0])
for x, z, *y in LAU:
    for dx, dz, k in ((0, 0, 'co_lau'), (1.5, .8, 'co_lau_n'), (-1.3, .6, 'co_lau_n')):
        xx, zz = x + dx + g.uniform(-.2, .2), z + dz + g.uniform(-.15, .15)
        if y or (cd_(xx, zz) > 3.7 and zz < 29.6): add(k, xx, zz, *y)
# ---- người, bò, quái ----
RG = lambda v, n_, h='xuong', them='': f'rieng = {v}\nhuong_dung = "{h}"\nnhip = {n_}' + them
NGUOI = [('OngChanBo', 'chan_bo', (-15.2, 0, 11.8), RG(.45, 5.0, 'trai')), ('BeLuaBe', 'lua_be', (5.2, 0, -11.2), RG(.6, 6.0, 'phai', '\nco = 0.74')), ('LinhGiuCau', 'linh_thach_son', (10.4, 0, 5.6), RG(.35, 4.0))]
BO = [(-12, -31.4, 0, 0), (-3.4, -29.4, 1, 0), (-24, -10.2, 0, 4.6), (-21.4, -8.8, 2, 0), (-9.4, -10.4, 1, 4.2), (-6.8, -9.2, 2, 0), (12.6, -13.6, 1, 0), (12.5, -9.2, 0, 0), (10.0, -10.9, 2, 0), (-37.6, 24, 1, 2.4), (-35.4, 25, 2, 0), (10.6, 10.2, 0, 3.6), (6.6, 21.4, 0, 3.0), (9.2, 22.6, 2, 0)]; YEN = [0, 1, 6, 7, 8]
# ======================== cỏ rải theo gió: bờ đông cao và dày, bờ tây bò gặm nên thấp, thưa ========================
TRANH = [(*NHA, 8.2), (NHA[0], NHA[1] + 5, 6.4), (*ROM, 3.2), (-13, -20.6, 4.4), (VONG[0], VONG[1], 10.2)] + [(x, z, 1.7) for _, x, z, *y in CAYT if not y] + [(x, z, 2.0) for x, z in (KH_ for KH_ in ((a, b) for _, a, b, _ in KHUC))]
def cam(x, z):
    a, b = np.array([float(x)]), np.array([float(z)]); d = lambda ds: float(gan_d(a, b, ds)[0])
    if d(SU) < 3.9 + (3.4 if abs(z - BAI[1]) < 6 and x < 17 else 0) or d(DDA) < 3.5 or d(DTAY) < 2.9 or d(DNHA) < 1.7 or d(DCH) < 1.5 or d(RANHN) < 1.1 or z > float(mep_nam(x)) - .35: return True
    if abs(x - CHU[0]) < CW + .8 and abs(z - CHU[1]) < 6.4 or z > 26.7 and x < 27 and z < 29.4: return True
    if any(trong(RUONG[i], x, z) or cach(RUONG[i], x, z) < .5 for i in (0, 3)): return True
    if any(abs(x - q[0]) < 2.0 and -1.0 < z - q[2] < 3.6 for _, _, q, _ in NGUOI): return True
    return any(math.hypot(x - p, z - q) < r for p, q, r in TRANH)
def rai(seed, hop, n, co, rong=(1.2, 3.4)):
    g = np.random.default_rng(seed); o = []; x0, x1, z0, z1 = hop; cum = [(g.uniform(x0, x1), g.uniform(z0, z1), g.uniform(*rong)) for _ in range(max(3, n // 9))]; dem = 0
    while len(o) < n and dem < n * 40:
        dem += 1; a, b, r = cum[int(g.integers(len(cum)))]; x, z = a + g.normal(0, r * 1.5), b + g.normal(0, r * .8)
        if x0 < x < x1 and z0 < z < z1 and not cam(x, z): o.append((x, cao_d(x, z), z, g.uniform(*co)))
    return o
def doc_mep(seed, x0, x1, n, co): g = np.random.default_rng(seed); return [(x, 0., float(mep_nam(x)) - g.uniform(.4, 1.1), g.uniform(*co)) for x in np.linspace(x0, x1, n) + g.uniform(-.4, .4, n) if g.random() < .85 and abs(x) > 4.4 and cd_(x, 31) > 4.6]
KH = {}; TH, CA = (.8, 1.35), (1.15, 1.95)
KH['co_tb'] = rai(1, (-60, -20, -46, -2), 70, TH); KH['co_tn'] = rai(2, (-60, -18, 3, 30), 74, TH) + doc_mep(3, -60, -5, 40, TH); KH['co_gb'] = rai(4, (-20, 18, -46, -2), 78, TH); KH['co_gn'] = rai(5, (-18, 25, 3, 30), 78, TH) + doc_mep(6, 5, 26, 14, TH)
KH['co_db'] = rai(7, (22, 70, -46, -11), 130, CA); KH['co_dg'] = rai(8, (24, 70, -10, 8), 74, CA); KH['co_dn'] = rai(9, (27, 70, 8, 30.6), 120, CA) + doc_mep(10, 35, 68, 24, CA)
_g = np.random.default_rng(12); KH['co_duoi'] = [(x, YH, z, _g.uniform(1.1, 1.8)) for x, z in zip(_g.uniform(-46, 19, 90), _g.uniform(32.6, 58, 90)) if abs(x) > 4.2 or z < 32]
for x, z in ((14.0, -26.2), (22.6, -33.4), (26.0, -30), (13.6, -4.8), (25, -6.6), (23.4, 6.6), (15.6, 8.2), (20.4, 14.6), (26.8, 12.0), (22.8, 24.0), (30.6, 20.6), (33.6, 25.2)):                       # cỏ mọc sát mép nước
    for dx, dz in ((0, 0), (.7, .5), (-.6, .7)): KH['co_gn' if x < 24 else 'co_dg'].append((x + dx, max(-.1, cao_d(x + dx, z + dz)), z + dz, .9)) if cd_(x + dx, z + dz) > 3.1 else None
for i, (k, ds) in enumerate(KH.items()): dam_co(k, ds, 50 + i); add(k, 0, 0, 0)
print('khom co', {k: len(v) for k, v in KH.items()}); moc('co')
GOC_ = dict(thong_gia=1.7, thong_gia_n=1.4, thong_lun=1.3, thong_lun_n=1.1, trac_bach=.6, trac_bach_n=.5, cay_hong=.9, cay_hong_n=.7, da_to=2.6, da_to_n=2.1, da_nho=1.0, bui_cam=.8, bui_cam_n=.6, co_lau=.5, co_lau_n=.4); LOI_ = []
for k, x, y, z, q in P:                                                                     # soát: gốc cây, chân đá không lấn suối, đường, mép vực
    if k in GOC_ and y > -1:
        r = GOC_[k]; a, b = np.array([float(x)]), np.array([float(z)])
        if cd_(x, z) < 2.7 + r or gan_d(a, b, DDA)[0] < 3.1 + r * .8 or gan_d(a, b, DTAY)[0] < 2.4 + r * .8 or z > float(mep_nam(x)) - r or gan_d(a, b, RANHN)[0] < .5 + r * .8 or any(trong(RUONG[i], x, z) for i in (0, 3)): LOI_.append((k, x, z, round(cd_(x, z), 1)))
print('dat sai cho', LOI_)
# ======================== ảnh phụ cho nước, chỗ trũng ========================
sau = np.clip((-.55 - CAO_) / .80, 0, 1); bot = np.zeros_like(sau)
for x, z, r in DASU:                                                                        # nước rẽ quanh đá, đuôi bọt kéo về phía nam
    dx, dz = bx - x, bz - z; i = min(range(len(SU)), key=lambda i: math.hypot(SU[i][0] - x, SU[i][1] - z)); (a, b), (c_, e) = SU[max(0, i - 1)], SU[min(len(SU) - 1, i + 1)]; L = math.hypot(c_ - a, e - b); tx, tz = (c_ - a) / L, (e - b) / L; u, v = dx * tx + dz * tz, -dx * tz + dz * tx; d = np.hypot(u, v)
    bot = np.maximum(bot, np.clip(1.25 - np.abs(d - r * 1.05) / .34, 0, 1) * (u < r * .6)); bot = np.maximum(bot, np.clip(1 - u / 3.4, 0, 1) * np.clip(1.1 - np.abs(np.abs(v) - r * .8) / .34, 0, 1) * (u > -.2))
bot = np.maximum(bot, np.clip((bz - ZT + 1.5) / 1.3, 0, 1) * .8); bot = np.maximum(bot, np.clip(1.4 - np.hypot(bx - 24, (bz + 38.7) / 1.0) / 1.5, 0, 1)); bot = nd.gaussian_filter(bot, .7)
Image.fromarray(np.dstack([sau * 255, bot * 255, sau * 0]).clip(0, 255).astype(np.uint8)).save(OUT + 'suoi.png'); Image.fromarray(np.round(np.clip(-CAO_ / 1.4, 0, 1) * 255).astype(np.uint8)).save(OUT + 'lom.png')
def rong_suoi(s, e):                                                                        # mép nước nông: chỗ đất sâu .42 thì chặn, tính theo từng bên
    (a, b), (c_, f) = SU[max(0, s - 1)], SU[min(len(SU) - 1, s + 1)]; L = math.hypot(c_ - a, f - b); nx, nz = (f - b) / L * e, -(c_ - a) / L * e
    for r in np.arange(1.6, 8, .1):
        if cao_d(SU[s][0] + nx * r, SU[s][1] + nz * r) > -.40: return SU[s][0] + nx * (r - .35), SU[s][1] + nz * (r - .35)
    return SU[s][0] + nx * 3, SU[s][1] + nz * 3
dung = {p[0] for p in P} | {'mat_co', 'suoi', 'suoi_nguon', 'ranh_nuoc', 'thac', 'thac_nho', 'thac_nguon', 'nuoc_mang'}
for k in list(MH): MH[k].save(OUT + f'{k}.obj') if k in dung else MH.pop(k)
for a_, t_ in ((at, 'bang_mau'), (at2, 'bang_san')): a_.im.save(OUT + t_ + '.png', compress_level=1); print(t_, 'cao', a_.cur[1] + a_.cur[2])
RIENG = ('mat_co', 'suoi', 'suoi_nguon', 'ranh_nuoc', 'thac', 'thac_nho', 'thac_nguon', 'nuoc_mang'); mesh = {k: RES + f'{k}.obj' for k in MH if k not in RIENG}; moc('luu')
HV = dict(nha_rom=[(12.4, 7.8, 0, 0), (3.4, 3.4, 7.7, 1.6)], dong_rom=[(4.6, 3.6, 0, 0), (3.0, 4.6, 0, 0)], bo_sao=[(1.8, .8, 0, -.2)], khuc_go=[(3.4, .9, 0, 0)], khuc_go_n=[(2.7, .8, 0, 0)], mang_da=[(6.5, 2.6, 0, 0)], chum=[(1.1, 1.0, 0, 0)], thong_gia=[(2.0, 1.3, 0, 0)], thong_gia_n=[(1.7, 1.2, 0, 0)], thong_lun=[(1.5, 1.1, 0, 0)], thong_lun_n=[(1.2, 1.0, 0, 0)], cay_hong=[(1.5, 1.2, 0, 0)], cay_hong_n=[(1.2, 1.0, 0, 0)], trac_bach=[(1.0, .9, 0, 0)], trac_bach_n=[(.9, .8, 0, 0)], da_to=[(4.4, 2.6, .1, .3)], da_to_n=[(3.6, 2.2, -.2, .2)], da_nho=[(1.5, 1.1, .2, .1)], bui_cam=[(1.4, .8, 0, 0)], bui_cam_n=[(1.0, .7, 0, 0)],
          chuong=[(19.8, .9, 0, CZ0), (.9, 11.8, -CW, .1), (.9, 11.8, CW, .1), (19.8, .9, 0, CZ1)])
SP = (47.6, -6.4); cay_ = [k for k in MH if k.startswith(('cay_', 'trac_', 'thong_'))]; gio_ = [k for k in MH if k.startswith(('co_', 'bui_', 'ruong_ke'))]; mai_ = ['nha_rom_mai', 'mai_chuong']; hem_ = ['vach_hem']; san_ = ['mat_duoi', 'mat_ruong']
MAT = {'mat_cc': (RES + 'bang_mau.png', [k for k in mesh if k not in cay_ + gio_ + mai_ + hem_ + san_ + ['day_hem']]), 'mat_bs': (RES + 'bang_san.png', san_), 'mat_co': (RES + 'bang_mau.png', gio_), 'mat_cay': (RES + 'bang_mau.png', cay_), 'mat_mai': (RES + 'bang_mau.png', mai_), 'mat_vach': (RES + 'bang_mau.png', hem_), 'mat_day': (RES + 'bang_san.png', ['day_hem'])}
TEP = OUT + 'dong_co.tscn'; n = viet_canh(G, 'DongCo', RES + 'nen.png', W0, D0, spawn=SP, gioi_min=(-53.6, -41.4), gioi_max=(53.6, 44.4), quai=True, cam_z=SP[1] + 30.2, vat=P, mesh=mesh, vat_lieu=MAT, hop_va_cham=HV, den=(), out=TEP)
# ======================== chặn đường ========================
for ds in (TN_T, TN_D): [ranh_doan(a, b, .9) for a, b in zip(thua(ds), thua(ds)[1:])]
for a, b in (((-43.6, 27.2), (-46.4, 21.4)), ((-4.6, 27.6), (-3.7, 30.2)), ((4.6, 27.6), (3.7, 30.2)), ((26.4, 27.4), (28.2, 27.0))): ranh_doan(a, b)
for i in (0, 3): ds = [p for p in thua(list(RUONG[i])[:-1], 3) if p[0] > -58]; [ranh_doan(a, b, .8) for a, b in zip(ds, ds[1:])]
_x = [x for x in np.arange(33., 57, 3.)]; [ranh_doan((a, float(mep_nam(a)) - .9), (b, float(mep_nam(b)) - .9)) for a, b in zip(_x, _x[1:])]
for e in (-1, 1):
    ds = [(SU[i][1], rong_suoi(i, e)) for i in range(0, len(SU), 2)]; [ranh_doan(p, q, .7, .3) for (za, p), (zb, q) in zip(ds, ds[1:]) if not (min(p[1], q[1]) < 3.4 and max(p[1], q[1]) > -3.2)]
    a = [p for _, p in ds]; t_ = max((p for p in a if p[1] <= -3.2), key=lambda p: p[1]); d_ = min((p for p in a if p[1] >= 3.4), key=lambda p: p[1]); xb = CX0 - .1 if a[0][0] < 24 else CX1 + .1; ranh_doan(t_, (xb, -3.4), .7); ranh_doan(d_, (xb, 3.6), .7)
R2(CX0 - .4, CX1 + .4, -3.6, -3.1); R2(CX0 - .4, CX1 + .4, 3.3, 3.8); R2(15.8, 32.8, -46, -37.6)
MOK = [i for i, (x, z) in enumerate(RANHN) if x < 15.4]; ds = [RANHN[i] for i in MOK]
for a, b in zip(ds, ds[1:]):                                                                # rãnh nước: chỉ qua được ở hai phiến đá
    for x0 in (-32.9, -7.0):
        if min(a[0], b[0]) < x0 + 1.5 and max(a[0], b[0]) > x0 - 1.5: break
    else: ranh_doan(a, b, .9, .1)
for e in (-1, 1): R2(*sorted((e * 3.1, e * 3.95)), 29.4, 41.2)
R2(-9.4, -8.4, 31, 47); R2(8.4, 9.4, 31, 47); R2(-9.4, -3.6, 40.0, 40.6) if False else None; [R2(*sorted((e * 3.6, e * 9.)), 31.2, 33.4) for e in (-1, 1)]
# ======================== cảnh ========================
c = open(TEP, encoding='utf8').read(); ER, SR_, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]') if not any(f'id="{i}"' in e for e in ER) else None; return i
for s_, i_ in (('nguoi_cho', 's_nguoi'), ('cong_canh', 's_cong'), ('do_hoa_nhe', 's_nhe'), ('loi_dan', 's_dan'), ('mat_cao', 's_cao'), ('mat_cao_anh', 's_caoanh'), ('gio_bien', 's_gio'), ('gio_cat', 's_cat'), ('dieu_hau', 's_dieu'), ('dan_bo', 's_bo'), ('bo_huc', 's_huc'), ('bui_nuoc', 's_bui')): ext('Script', f'res://canh/{s_}.gd', i_)
for k in RIENG: ext('ArrayMesh', RES + k + '.obj', 'l_' + k)
for t_, i_ in ((RES + 'nen_co.png', 't_nen'), (RES + 'cao_thap.png', 't_cao'), (RES + 'lom.png', 't_lom'), (RES + 'suoi.png', 't_suoi'), ('res://canh/tho/sinh_vat/dieu_hau.png', 't_dieu')): ext('Texture2D', t_, i_)
for k in ('bo_cai', 'bo_cai_b', 'be', 'bo_mong', 'bo_mong_b'): ext('Texture2D', RES + k + '.png', 't_' + k); ext('Texture2D', RES + k + '_khoi.png', 'k_' + k)
ext('ArrayMesh', 'res://canh/tho/sinh_vat/dieu_hau.obj', 'mb_dieu'); la_ho_duong(OUT + 'la_hong.png'); ext('Texture2D', RES + 'la_hong.png', 't_la')
for k in ('vet_gio', 'co_gio', 'co_rap', 'vach_hem', 'hai_au', 'suoi', 'thac'): ext('Shader', f'res://canh/khong_khi/{k}.gdshader', f'sh_{k}')
def sua(a_, b_, n_=1):
    global c
    assert a_ in c, a_; c = c.replace(a_, b_, n_)
def doi_mau(i, sh, **k):
    global c
    a_ = c.index(f'[sub_resource type="ShaderMaterial" id="{i}"]'); b_ = c.index('\n[', a_ + 5); t = c[a_:b_].rstrip()
    if sh: t = re.sub(r'shader = ExtResource\("[^"]*"\)', f'shader = ExtResource("{sh}")', t)
    for q, v in k.items(): t = re.sub(rf'\nshader_parameter/{q} = [^\n]*', '', t) + f'\nshader_parameter/{q} = {v}'
    c = c[:a_] + t + '\n' + c[b_:]
SUONG = 'Color(0.78, 0.79, 0.78, 1)'
for i, sh, k in (('mat_bs', 'sh_co_gio', dict(rom=.30)), ('mat_co', 'sh_co_rap', dict(ban_kinh=3.0)), ('mat_cay', 'sh_co_rap', dict(ban_kinh=3.6, nga=.10, rap=.35, sang=.08)), ('mat_mai', None, dict(ban_kinh=4.6)), ('mat_cc', None, {}), ('mat_vach', 'sh_vach_hem', dict(mau_suong=SUONG)), ('mat_day', 'sh_vach_hem', dict(mau_suong=SUONG)), ('mat_khoi', None, {})): doi_mau(i, sh, chieu_may=-1.0, **k)
sua('[node name="MatDat" type="MeshInstance3D" parent="."]', '[node name="MatDat" type="MeshInstance3D" parent="."]\nvisible = false')
V2_ = lambda a, b: f'Vector2({a:g}, {b:g})'
def vl(i, sh, **k): SR_.append(f'[sub_resource type="ShaderMaterial" id="{i}"]{NL}shader = ExtResource("sh_{sh}")' + ''.join(f'{NL}shader_parameter/{q} = {v}' for q, v in k.items()))
def luoi_(ten, k, m, pos=(0, 0, 0)): N_.append(f'[node name="{ten}" type="MeshInstance3D" parent="."]{NL}position = Vector3({pos[0]:g}, {pos[1]:g}, {pos[2]:g}){NL}cast_shadow = 0{NL}material_override = SubResource("{m}"){NL}mesh = ExtResource("l_{k}")')
vl('m_dat', 'co_gio', anh='ExtResource("t_nen")', rom=.30, chieu_may=-1.0); luoi_('MatCo', 'mat_co', 'm_dat')
_N = dict(anh='ExtResource("t_nen")', do_sau='ExtResource("t_suoi")', goc=V2_(BX0, BZ0), rong=V2_(W0, D0), chieu_may=-1.0); vl('m_suoi', 'suoi', **_N); vl('m_ranh', 'suoi', **{**_N, 'toc': .55, 'co_dinh': .45}); luoi_('Suoi', 'suoi', 'm_suoi'); luoi_('RanhNuoc', 'ranh_nuoc', 'm_ranh'); vl('m_nguon', 'suoi', **{**_N, 'co_dinh': .62, 'day_rieng': 'Color(0.50, 0.50, 0.40, 1)'}); luoi_('SuoiNguon', 'suoi_nguon', 'm_nguon'); luoi_('NuocMang', 'nuoc_mang', 'm_ranh', (-13, 0, -20.6))
vl('m_thac', 'thac', mau_suong=SUONG, chieu_may=-1.0); luoi_('Thac', 'thac', 'm_thac'); luoi_('ThacNho', 'thac_nho', 'm_thac'); luoi_('ThacNguon', 'thac_nguon', 'm_thac')
for t_, pos, k in (('BuiThac', (XT, YD + 1.0, ZT + 5.0), dict(amount=22, ngang=4.2, cao_len=4.0, to=4.2, dam=.42, giot=0)), ('BuiDau', (XT, YN - .1, ZT + 1.9), dict(amount=12, ngang=2.2, cao_len=1.5, to=1.5, dam=.26, giot=16)), ('KhoiBep', (NHA[0] + 2.85, 7.3, NHA[1] - 1.45), dict(amount=14, ngang=.14, cao_len=3.0, to=1.15, dam=.36, giot=0, ti=.3)), ('BuiNguon', (24., 2.9, -43.9), dict(amount=14, ngang=1.9, cao_len=1.8, to=2.0, dam=.30, giot=14)), ('BuiKhe', (24., YN + .1, -38.9), dict(amount=10, ngang=1.2, cao_len=1.1, to=1.3, dam=.26, giot=14))): N_.append(f'[node name="{t_}" type="CPUParticles3D" parent="."]{NL}position = Vector3({pos[0]:.2f}, {pos[1]:.2f}, {pos[2]:.2f}){NL}script = ExtResource("s_bui")' + ''.join(f'{NL}{q} = {v}' for q, v in k.items()))
N_.append('[node name="Ranh" type="StaticBody3D" parent="."]')
for i, (w, d, x_, z_, q) in enumerate(RANH): SR_.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:.2f}, 24, {d:.2f})'); N_.append(f'[node name="Ranh{i}" type="CollisionShape3D" parent="Ranh"]{NL}position = Vector3({x_:.2f}, 6, {z_:.2f}){NL}' + (f'rotation_degrees = Vector3(0, {q:.2f}, 0){NL}' if q else '') + f'shape = SubResource("ranh_{i}")')
r2 = lambda x0, x1, z0, z1: f'Rect2({x0:g}, {z0:g}, {x1 - x0:g}, {z1 - z0:g})'
for t_, a_, h_ in (('CaoThap', 't_cao', CMAX), ('LomSuoi', 't_lom', -1.4)): N_.append(f'[node name="{t_}" type="Node3D" parent="."]{NL}script = ExtResource("s_caoanh"){NL}anh = ExtResource("{a_}"){NL}goc = {V2_(BX0, BZ0)}{NL}rong = {V2_(W0, D0)}{NL}he = {h_:g}')
def mat(ten, cao, *r): N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}cao = {cao:g}{NL}mat = {r2(*r)}')
mat('MatCau', .05, CX0, CX1, -3.3, 3.5)
for i, x in enumerate((-32.9, -7.0)): z = float(np.interp(x, [p[0] for p in RANHN[::-1]], [p[1] for p in RANHN[::-1]])); mat(f'MatPhien{i}', .16, x - 1.5, x + 1.5, z - 1.15, z + 1.15)
N_.append(f'[node name="MatNam" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}cao = {YH:g}{NL}bac = Array[Rect2]([{r2(-4, 4, ZS1, ZS0 + .02)}]){NL}phia_thap = PackedStringArray("bac")')
N_.append(f'[node name="MatDuoi" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}cao = {YH:g}{NL}da_giac = PackedVector2Array(-60, 31, -4, 31, -4, {ZS0}, 4, {ZS0}, 4, 31, 20, 31, 20, 66, -60, 66)')
# ---- gió, chim, khói bếp ----
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_vet"]{NL}shader = ExtResource("sh_vet_gio"){NL}shader_parameter/mau = Vector3(1.0, 0.98, 0.90)'); N_.append(f'[node name="Gio" type="Node3D" parent="."]{NL}script = ExtResource("s_gio"){NL}chat = SubResource("m_vet"){NL}huong = Vector3(-0.97, 0, 0.243){NL}theo_cao = true'); N_.append(f'[node name="GioCat" type="Node3D" parent="."]{NL}script = ExtResource("s_cat"){NL}chieu = -1.0{NL}theo_cao = true')
V4 = lambda ds: 'Array[Vector4]([' + ', '.join('Vector4(' + ', '.join(f'{v:g}' for v in d) + ')' for d in ds) + '])'
vl('m_dieu', 'hai_au', anh='ExtResource("t_dieu")', sang_duoi=.12); N_.append(f'[node name="DieuHau" type="Node3D" parent="."]{NL}script = ExtResource("s_dieu"){NL}luoi = ExtResource("mb_dieu"){NL}chat = SubResource("m_dieu"){NL}bong_dat = true{NL}vung = {V4([(36, 9.0, 4, 9), (-22, 10.5, 2, 11), (12, 11.5, -24, 9)])}')
# ---- bò, người, quái ----
N_.append(f'[node name="DanBo" type="Node3D" parent="."]{NL}script = ExtResource("s_bo"){NL}' + NL.join(f'anh_{a} = ExtResource("t_{b}"){NL}khoi_{a} = ExtResource("k_{b}")' for a, b in (('cai', 'bo_cai'), ('cai_b', 'bo_cai_b'), ('be', 'be'))) + f'{NL}con = {V4(BO)}{NL}dung_yen = PackedInt32Array({", ".join(map(str, YEN))})')
N_.append(f'[node name="BoHuc" type="Node3D" parent="."]{NL}position = Vector3({VONG[0]}, 0, {VONG[1]}){NL}script = ExtResource("s_huc"){NL}' + NL.join(f'anh_{a} = ExtResource("t_{b}"){NL}khoi_{a} = ExtResource("k_{b}")' for a, b in (('a', 'bo_mong'), ('b', 'bo_mong_b'))))
for ten, a_, cho, them in NGUOI: ext('Texture2D', f'res://canh/nguoi/{a_}.png', f'n_{a_}'); ext('Texture2D', f'res://canh/nguoi/{a_}_khoi.png', f'k_{a_}'); N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_nguoi"){NL}position = Vector3({cho[0]:.2f}, {cho[1]:.2f}, {cho[2]:.2f}){NL}anh = ExtResource("n_{a_}"){NL}khoi = ExtResource("k_{a_}"){NL}{them}')
N_.append(f'[node name="LoiDan" type="Node" parent="."]{NL}script = ExtResource("s_dan"){NL}chu = "Đồng Cỏ Chăn Thả. Bò ở đây thắng nhau bằng chân, con nào trượt trước thì thua."')
QUAI = [(x, z, 'soi_co') for x, z in SOI] + [(x, z, 'bo_hoang') for x, z in HOANG]
sua('script = ExtResource("cd")\n', 'script = ExtResource("cd")\ntha_rieng = PackedVector3Array(' + ', '.join(f'{x:g}, 0, {z:g}' for x, z, _ in QUAI) + ')\ntha_loai = PackedStringArray(' + ', '.join(f'"{t}"' for *_, t in QUAI) + ')\nhoi_sinh = 18.0\n')
# ---- cổng ----
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, x_, z_, w, d, kh, them in (('Dong', 53.0, -7., 1.2, 7.4, 'toi = "res://canh/tho/cao_nguyen_gio/cao_nguyen_gio.tscn"\ncong_den = "Tay"', 'vao = Vector3(-4.4, 0, 0)\nhuong_vao = "trai"'), ('Tay', -53.0, 2., 1.2, 7.4, 'toi = "res://canh/tho/doi_bac_thang/doi_bac_thang.tscn"\ncong_den = "Dong"', 'vao = Vector3(4.4, 0, 0)\nhuong_vao = "phai"'), ('Nam', 0., 43.6, 8., 1.2, 'khoa = "Đường xuống Thác Đá chưa mở."', 'vao = Vector3(0, 0, -2.6)\nhuong_vao = "len"')):
    SR_.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 40, {d})'); N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3({x_:g}, 0, {z_:g}){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{kh}{NL}{them}'); N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 0.5, 0){NL}shape = SubResource("hop_cong_{t_}")')
N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); i_ = c.index('[node '); c = c[:i_] + (NL + NL).join(SR_) + NL + NL + c[i_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.77, 0.78, 0.77, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.86, 0.85, 0.79, 1)'), ('light_color = Color(1, 0.92, 0.78, 1)', 'light_color = Color(1, 0.94, 0.80, 1)'),
               ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 66.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_mode = 0' + NL + 'directional_shadow_max_distance = 80.0'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.03'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\nanh_hoa = ExtResource("t_la")\ncay_roi = PackedStringArray("cay_hong")\nco_buom = false\nchieu_gio = -1.7\n\n[node name="ChienDau"')): sua(a_, b_)
for k in ('mat_duoi', 'mat_ruong', 'day_hem', *KH): sua(f'mesh = ExtResource("m_{k}")' + NL, f'mesh = ExtResource("m_{k}")' + NL + 'cast_shadow = 0' + NL, -1)
open(TEP, 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat; atlas', at.cur, at2.cur, 'ranh', len(RANH), 'tam giac', sum(len(MH[p[0]].v) // 3 for p in P), {k: len(m.v) // 3 for k, m in MH.items() if len(m.v) > 6000})
