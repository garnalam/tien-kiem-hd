# Phần cuối của tools/tho_cao_nguyen.py (chạy từ tệp đó): đặt vật, cỏ, va chạm, người, gió, cổng.
P = []
def add(k, x, z, y=0., q=0.): P.append((k, x, y, z, q))
for k in ('mat_tren', 'vach_tren', 'vach_hem', 'thap_da', 'day_hem', 'bac_lon', 'bac_nam', 'cua_hem'): add(k, 0, 0)
add('san_dan', SX, SZ); add('bo_san', SX, SZ)
for a in (35, 145, 215, 325): add('den_da', SX + 9.0 * math.cos(math.radians(a)), SZ + 9.0 * math.sin(math.radians(a)), SY)
for x, z in ((-13.4, 16.0), (-11.2, 17.8), (-3.0, 6.0), (-1.2, 7.8), (-14.0, 7.8)): add('nem_coi', x, z, SY)
for (x, z), k in zip(NHA, ('nha_da', 'nha_da_n', 'nha_da')): add(k, x, z); add(k + '_mai', x, z)
for x, z in ((-32.6, 4.8), (-16.8, 3.8), (-15.9, 3.0), (13.2, 4.2)): add('chum', x, z)
add('ban_dan', 25.2, -25.2, HT); add('ghe_mon', 24.9, -22.7, HT); add('gia_day', 19.5, 5.6); add('ban_to', 23.0, 7.0 - .4)
for x, z, y, k in ((-22., -32., HT, 'vai_b'), (12.6, -34., HT, 'vai_a'), (-33., -17.8, HT, 'vai_a'), (8.6, -15.4, HT, 'vai_b')): add('cot_vai', x, z, y); add(k, x, z, y + 6.58)
XCO, ZCO, YCO = 39., -24.6, 3.6; add('cot_co_dut', XCO, ZCO, YCO); add('co_dut', XCO, ZCO, YCO + 4.7)
for x, z in ((-14.8, 23.2), (1.6, 23.2), (-41.4, 7.2)): add('co_dan', x, z)
CAYT = [('thong_gia', -40., -31., HT), ('thong_lun', -31., -36., HT), ('thong_gia_n', .8, -34.8, HT), ('thong_lun_n', 23.0, -8.8, 0), ('thong_lun', -29.4, 24.2, 0), ('thong_gia_n', -52., -20., HT), ('thong_lun', -56.6, -36., HT), ('thong_lun_n', 16.2, -36.2, HT), ('thong_gia', -53., 20., 0), ('thong_lun', 48., 9., 0), ('thong_lun_n', 40.6, 24., 0), ('thong_gia_n', 52.6, 22., 0), ('thong_lun', 50., -34., 2.4), ('thong_gia_n', -21.6, 31.6, YH), ('thong_lun', 9.4, 42., YH)]
CAYT += [('trac_bach', -47., -40.4, HT), ('trac_bach_n', -44.6, -41.6, HT), ('trac_bach', -8.4, -40.6, HT), ('trac_bach_n', -5.8, -41.8, HT), ('trac_bach', 8.8, -41.4, HT), ('trac_bach_n', -34.6, -42., HT), ('trac_bach', -60., -28., HT), ('trac_bach_n', -21., -42.6, HT), ('cay_hong', 15.2, 21.6, 0)]
for k, x, z, y in CAYT: add(k, x, z, y)
DAT_DA = [('da_to_n', -36.4, -27.4, HT), ('da_to', -10., -36.6, HT), ('da_nho', 6.4, -31.4, HT), ('da_to_n', 17.4, -31.6, HT), ('da_nho', -42., -14.8, HT), ('da_to_n', -37.6, 23.0, 0), ('da_nho', 6.4, 23.4, 0), ('da_nho', 21.4, 13.4, 0), ('da_nho', -42., 4.6, 0), ('da_nho', 21.4, -27.6, HT), ('da_nho', 28.3, -27.0, HT), ('da_nho', 28.5, -21.3, HT), ('da_nho', -18.0, -14.6, HT), ('da_to_n', -49., -14.8, HT), ('da_nho', 1.8, -22.4 - 8, HT), ('da_nho', 2.2, -8.8, 0), ('da_to_n', 16.4, -8.4, 0), ('da_nho', -29.2, -8.6, 0), ('da_to_n', -44.4, -8.2, 0), ('da_nho', -14.2, -8.8, 0),
          ('da_to', 45., 14., 0), ('da_to_n', 38.6, 32., 0), ('da_to', 6.4, 33., YH), ('da_to_n', -15.8, 30.9, YH), ('da_nho', -23.6, 44.4, YH), ('da_to_n', 10.6, 47., YH), ('da_nho', -1.6, 43.8, YH), ('da_to_n', 47., -36., 2.4)]
for k, x, z, y in DAT_DA: add(k, x, z, y)
for k, x, z, y in (('bui_cam', -43.4, -26.6, HT), ('bui_cam_n', -41.8, -25.6, HT), ('bui_cam', 3.0, -13.6, HT), ('bui_cam_n', 5.0, -13.2, HT), ('bui_cam', -34.6, 23.2, 0), ('bui_cam_n', -25.0, 24.4, 0), ('bui_cam', 8.4, 24.0, 0), ('bui_cam_n', 10.2, 23.8, 0), ('bui_cam', 23.4, 1.2, 0), ('bui_cam_n', -43.0, 19.8, 0), ('bui_cam', -17.6, -13.4, HT), ('bui_cam_n', 14.8, -30.0, HT), ('bui_cam', 38.4, 27., 0), ('bui_cam_n', 42., 12.2, 0), ('bui_cam', -25.6, 32.6, YH), ('bui_cam_n', 2.6, 35.2, YH)): add(k, x, z, y)
LAU = [(-27, -30, HT), (-15, -29.6, HT), (-39, -21, HT), (-23.6, -15.4, HT), (4, -26.4, HT), (12.4, -18., HT), (-15.6, -35.4, HT), (-30.4, 6.6, 0), (-23.4, 6.4, 0), (-40.4, 19., 0), (-24, 19.4, 0), (-32, 23.6, 0), (4.8, 6.4, 0), (10., 13.4, 0), (6.4, 21.0, 0), (19.0, 19.4, 0), (22.8, -1.2, 0), (-46., -24., HT), (-34, -39.4, HT), (15.6, -39., HT), (-19.6, 21.6, 0), (3.6, 19.6, 0), (20.8, -13.6, 0), (-13.6, 45.4, YH), (3., 45., YH), (-18.4, 33.0, YH), (43.6, 6., 0), (40.4, 17., 0), (37., 38., 0)]
VUNG_ = {HT: [TREN], 0.: [DUOI, DONG1], YH: [HEM], 2.4: [DONG2], 3.6: [TRU]}
GOC_ = dict(thong_gia=1.7, thong_gia_n=1.4, thong_lun=1.3, thong_lun_n=1.1, trac_bach=.6, trac_bach_n=.5, cay_hong=.9, da_to=2.6, da_to_n=2.1, da_nho=1.0, bui_cam=.8, bui_cam_n=.6, co_lau=.5, co_lau_n=.4, chum=.6, cot_vai=.8, co_dan=.7, cot_co_dut=.6)
def cach_mep(DG, x, z):                                                                     # dương = nằm trong, tính tới mép gần nhất
    d = min(math.hypot(x - a - (c - a) * t, z - b - (e - b) * t) for (a, b), (c, e) in zip(DG, DG[1:] + DG[:1]) for t in [min(1, max(0, ((x - a) * (c - a) + (z - b) * (e - b)) / ((c - a) ** 2 + (e - b) ** 2 + 1e-9)))])
    return d if trong(DG, x, z) else -d
g = np.random.default_rng(5)
for x, z, y in LAU:                                                                        # mỗi chỗ một bụi lau ba khóm so le chiều sâu
    for dx, dz, k in ((0, 0, 'co_lau'), (1.5, .8, 'co_lau_n'), (-1.3, .6, 'co_lau_n')): xx, zz = x + dx + g.uniform(-.2, .2), z + dz + g.uniform(-.15, .15); max(cach_mep(v, xx, zz) for v in VUNG_[y]) > .6 and add(k, xx, zz, y)
moc('dat do')

# ---- người ----
DX = 'huong_dung = "xuong"'; RG = lambda v, n_, them='': f'rieng = {v}\n{DX}\nnhip = {n_}' + them
NGUOI = [('ThayNghe', 'thay_nghe', (-12.0, SY, 10.2), RG(.45, 3.4)), ('ThoDayDan', 'tho_day_dan', (19.5, 0, 7.7), RG(.5, 4.0)), ('DeTuMai', 'de_tu_mai', (-27.9, 0, 2.2), RG(.55, 4.0)), ('DeTuGacTay', 'de_tu_dan_nam', (-39.0, 0, 8.0), RG(.35, 4.0)),
         ('DeTuTrucDan', 'de_tu_dan', (21.4, HT, -21.6), RG(.5, 4.5)), ('DeTuDonKhach', 'de_tu_dan', (-2.0, 0, 21.8), RG(.4, 4.5)), ('DeTuBuocVai', 'de_tu_dan', (-29.6, HT, -16.8), RG(.45, 4.5))]
# ======================== khóm cỏ rải theo gió: dày ở mép vách, thưa giữa bãi, chừa đường, sàn, nhà, chỗ người đứng ========================
TRANH = [(x, z, 6.9) for x, z in NHA] + [(SX, SZ, 10.9), (19.5, 5.9, 3.6), (25.2, -24.6, 3.4), (15.2, 21.6, 1.2), (23., 6.6, 1.6)]
def cam(x, z, y):
    if y == 0 and x < 30 and ((x < -14 and 8.4 < z < 15.6) or (abs(x - CX_) < 3.9 and z > -1.4) or (abs(x - CX_) < 5.2 and z < 0)): return True
    if y == HT and ((abs(x - CX_) < 5.2 and z > -14) or gan_1(x, z, [(CX_, -12), (CX_, -20), (4, -23.4), (14, -24), (22, -22.4)]) < 1.9): return True
    if y == YH and ((abs(x - CX_) < 5.2 and z < ZD1 + 1) or (x < CX_ + 4.4 and ZD0 - .9 < z < ZD1 + 1.5) or (x < XCH + 2 and z > 27)): return True
    if any(abs(x - q[0]) < 2.2 and -1.4 < z - q[2] < 4.2 and abs(y - q[1]) < 1 for _, _, q, _ in NGUOI): return True                    # chừa trước mặt người cho khỏi bị cỏ che
    return any(math.hypot(x - a, z - b) < r for a, b, r in TRANH) if y in (0, HT) else False
def gan_1(x, z, ds): return min(math.hypot(x - a - (c - a) * t, z - b - (d - b) * t) for (a, b), (c, d) in zip(ds, ds[1:]) for t in [min(1, max(0, ((x - a) * (c - a) + (z - b) * (d - b)) / ((c - a) ** 2 + (d - b) ** 2)))])
def rai(seed, DG, y, hop, n, mep=(), n_mep=0, co=(1.0, 1.7), goc=.12):
    g = np.random.default_rng(seed); o = []; x0, x1, z0, z1 = hop; cum = [(g.uniform(x0, x1), g.uniform(z0, z1), g.uniform(1.2, 3.4)) for _ in range(max(3, n // 9))]; dem = 0      # mọc thành đám
    while len(o) < n and dem < n * 40:
        dem += 1; a, b, r = cum[int(g.integers(len(cum)))]; x, z = a + g.normal(0, r * 1.5), b + g.normal(0, r * .8)
        if x0 < x < x1 and z0 < z < z1 and cach_mep(DG, x, z) > .3 and not cam(x, z, y): o.append((x, y, z, g.uniform(*co)))
    for ds in mep:                                                                          # dọc mép vách: cỏ rủ ra ngoài
        L = [math.hypot(c - a, d - b) for (a, b), (c, d) in zip(ds, ds[1:])]; S = np.cumsum([0] + L)
        for s in np.arange(.3, S[-1], S[-1] / max(1, n_mep)):
            i = min(len(L) - 1, int(np.searchsorted(S, s, 'right')) - 1); t = (s - S[i]) / L[i]; (a, b), (c, d) = ds[i], ds[i + 1]; nx, nz = (d - b) / L[i], -(c - a) / L[i]; v = -g.uniform(.05, 1.1) if g.random() < .8 else .12; x, z = a + (c - a) * t + nx * v + g.uniform(-.3, .3), b + (d - b) * t + nz * v
            if g.random() < .86 and cach_mep(DG, x, z) > .3 and x0 < x < x1 and z0 < z < z1 and not cam(x, z, y): o.append((x, y, z, g.uniform(*co) * .95))
    return o
KH = {}
KH['co_tt'] = rai(1, TREN, HT, (-62, -24, -44, -11.4), 96, [TR_TAY], 44); KH['co_tg'] = rai(2, TREN, HT, (-24, 6, -44, -11.4), 84, [TR_TAY, TR_DONG], 42); KH['co_td'] = rai(3, TREN, HT, (6, 32, -42, -11.4), 50, [TR_MUI, TR_DONG], 30)
KH['co_dt'] = rai(4, DUOI, 0, (-62, -14, -12, 27.4), 78, [DU_NAM2], 34); KH['co_dd'] = rai(5, DUOI, 0, (-14, 28, -17, 27.4), 84, [DU_DONG, DU_NAM1], 30); KH['co_hem'] = rai(6, HEM, YH, (-52, 20, 28, 56), 110, [HE_DONG], 14, (1.2, 1.9)); KH['co_ben'] = rai(7, DONG1, 0, (33, 60, -2, 48), 90, [D1], 36, (1.1, 1.8)) + rai(8, DONG2, 2.4, (40, 66, -56, -28), 50, [D2], 20, (1.1, 1.8)) + rai(9, TRU, 3.6, (35, 43, -29, -21), 16, [TRU + TRU[:1]], 16, (.9, 1.3))
for i, (k, ds) in enumerate(KH.items()): dam_co(k, ds, 50 + i); add(k, 0, 0)
print('khom co', {k: len(v) for k, v in KH.items()}); moc('co')

# ---- soát: gốc cây, chân đá, khóm cỏ đều phải nằm trọn trên đất (cách mép ít nhất bằng bán kính gốc) ----
LOI_ = []
for k, x, y, z, q in P:
    if k in GOC_:
        d = max(cach_mep(v, x, z) for v in VUNG_[y])
        if d < GOC_[k]: LOI_.append((k, x, z, y, round(d, 2), GOC_[k]))
CO_ = {k: sum(max(cach_mep(v, x, z) for v in VUNG_[y]) < .1 for x, y, z, _ in v_) for k, v_ in KH.items()}
assert not LOI_ and not any(CO_.values()), ('vat nam ngoai mep dat', LOI_, CO_)
if os.environ.get('CHI_SOAT'): sys.exit()
dung = {p[0] for p in P} | {'mat_san'}
from concurrent.futures import ThreadPoolExecutor
for k in list(MH): MH[k].save(OUT + f'{k}.obj') if k in dung else MH.pop(k)
for a_, t_ in ((at, 'bang_mau'), (at2, 'bang_san')):
    h_ = a_.cur[1] + a_.cur[2]; a_.im.save(OUT + t_ + '.png', compress_level=1); print(t_, 'cao', h_)
mesh = {k: RES + f'{k}.obj' for k in MH}; moc('luu')
HN = [(10.4, 5.6, 0, 0), (8.8, 8.6, 0, 0), (5.4, 10.6, 0, 0)]
HV = dict(nha_da=HN, nha_da_n=HN, den_da=[(.9, .9, 0, 0)], chum=[(1.1, 1.0, 0, 0)], ban_dan=[(4.7, 1.7, 0, 0)], ghe_mon=[(1.6, 1.5, 0, 0)], gia_day=[(6.2, .8, 0, 0)], ban_to=[(2.0, .8, 0, 0)], cot_vai=[(1.1, 1.1, 0, 0)], co_dan=[(1.0, 1.0, 0, 0)], thong_gia=[(2.0, 1.3, 0, 0)], thong_gia_n=[(1.7, 1.2, 0, 0)], thong_lun=[(1.5, 1.1, 0, 0)], thong_lun_n=[(1.2, 1.0, 0, 0)], cay_hong=[(1.5, 1.2, 0, 0)], trac_bach=[(1.0, .9, 0, 0)], trac_bach_n=[(.9, .8, 0, 0)], da_to=[(4.4, 2.6, .1, .3)], da_to_n=[(3.6, 2.2, -.2, .2)], da_nho=[(1.5, 1.1, .2, .1)], bui_cam=[(1.4, .8, 0, 0)], bui_cam_n=[(1.0, .7, 0, 0)])
SP = (CX_, 21.0); gio_ = [k for k in MH if k.startswith(('cay_', 'trac_', 'thong_', 'co_lau', 'bui_', 'co_dan', 'co_t', 'co_dt', 'co_dd', 'co_hem', 'co_ben'))]; mai_ = [k for k in MH if k.endswith('_mai')]; vai_ = ['vai_a', 'vai_b', 'co_dut']; hem_ = ['vach_hem', 'thap_da', 'vach_tren', 'cua_hem']; san_ = ['mat_tren', 'san_dan']; thong_ = [k for k in gio_ if k.startswith(('thong_', 'trac_', 'cay_'))]; gio_ = [k for k in gio_ if k not in thong_]
MAT = {'mat_cc': (RES + 'bang_mau.png', [k for k in MH if k not in gio_ + thong_ + mai_ + vai_ + hem_ + san_ + ['mat_san', 'day_hem']]), 'mat_bs': (RES + 'bang_san.png', san_), 'mat_co': (RES + 'bang_mau.png', gio_), 'mat_cay': (RES + 'bang_mau.png', thong_), 'mat_mai': (RES + 'bang_mau.png', mai_), 'mat_vai': (RES + 'bang_mau.png', vai_), 'mat_vach': (RES + 'bang_mau.png', hem_), 'mat_day': (RES + 'bang_san.png', ['day_hem'])}
TEP = OUT + 'cao_nguyen_gio.tscn'; n = viet_canh(G, 'CaoNguyenGio', RES + 'nen.png', W0, D0, spawn=SP, gioi_min=(-43.4, -37.6), gioi_max=(43.4, 43.0), quai=False, cam_z=SP[1] + 30.2, vat=P, mesh=mesh, vat_lieu=MAT, hop_va_cham=HV, den=(), out=TEP)

# ======================== cảnh ========================
c = open(TEP, encoding='utf8').read(); ER, SR_, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
for s_, i_ in (('nguoi_cho', 's_nguoi'), ('cong_canh', 's_cong'), ('do_hoa_nhe', 's_nhe'), ('loi_dan', 's_dan'), ('mat_cao', 's_cao'), ('gio_bien', 's_gio'), ('gio_cat', 's_cat'), ('dieu_hau', 's_dieu')): ext('Script', f'res://canh/{s_}.gd', i_)
ext('ArrayMesh', RES + 'mat_san.obj', 'm_nen'); la_ho_duong(OUT + 'la_hong.png'); ext('Texture2D', RES + 'la_hong.png', 't_la'); ext('ArrayMesh', 'res://canh/tho/sinh_vat/dieu_hau.obj', 'mb_dieu'); ext('Texture2D', 'res://canh/tho/sinh_vat/dieu_hau.png', 't_dieu')
for k in ('vet_gio', 'co_gio', 'co_rap', 'dai_vai', 'vach_hem', 'hai_au'): ext('Shader', f'res://canh/khong_khi/{k}.gdshader', f'sh_{k}')
def sua(a_, b_, n_=1):
    global c
    assert a_ in c, a_; c = c.replace(a_, b_, n_)
def doi_mau(i, sh, **k):                                                                    # đổi shader và tham số của một vật liệu
    global c
    a_ = c.index(f'[sub_resource type="ShaderMaterial" id="{i}"]'); b_ = c.index('\n[', a_ + 5); t = c[a_:b_].rstrip()
    if sh: t = re.sub(r'shader = ExtResource\("[^"]*"\)', f'shader = ExtResource("{sh}")', t)
    for q, v in k.items(): t = re.sub(rf'\nshader_parameter/{q} = [^\n]*', '', t) + f'\nshader_parameter/{q} = {v}'
    c = c[:a_] + t + '\n' + c[b_:]
for i, sh, k in (('mat_nen', 'sh_co_gio', dict(rom=.55)), ('mat_bs', 'sh_co_gio', dict(rom=.55)), ('mat_co', 'sh_co_rap', dict(ban_kinh=3.0)), ('mat_cay', 'sh_co_rap', dict(ban_kinh=3.6, nga=.10, rap=.35, sang=.08)), ('mat_mai', None, dict(ban_kinh=4.6)), ('mat_cc', None, {}), ('mat_vai', 'sh_dai_vai', {}), ('mat_vach', 'sh_vach_hem', dict(mau_suong='Color(0.78, 0.79, 0.78, 1)')), ('mat_day', 'sh_vach_hem', dict(mau_suong='Color(0.78, 0.79, 0.78, 1)')), ('mat_khoi', None, {})): doi_mau(i, sh, chieu_may=-1.0, **k)
RANH = []
def R2(x0, x1, z0, z1, q=0.): RANH.append((x1 - x0, z1 - z0, (x0 + x1) / 2, (z0 + z1) / 2, q))
def chan(ds, day, ra):                                                                      # chặn dọc mép: dày `day`, tim lệch ra ngoài `ra`
    for a, b in zip(ds, ds[1:]):
        if max(a[0], b[0]) < -46 or min(a[0], b[0]) > 46 or max(a[1], b[1]) < -40: continue
        L = math.hypot(b[0] - a[0], b[1] - a[1]); nx, nz = (b[1] - a[1]) / L, -(b[0] - a[0]) / L; RANH.append((L + .4, day, (a[0] + b[0]) / 2 + nx * ra, (a[1] + b[1]) / 2 + nz * ra, -math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))))
def thua(ds, k=2): return ds[::k] + ([ds[-1]] if (len(ds) - 1) % k else [])
chan(thua(TR_TAY), 1.7, .35); chan(thua(TR_DONG), 1.7, .35); chan(TR_MUI2, 1.7, .35); chan(TR_MUI1, .9, .0); chan(DU_DONG, .9, .0); chan(thua(DU_NAM1), .9, .0); chan(thua(DU_NAM2), .9, .0)
for e in (-1, 1): R2(*sorted((CX_ + e * (BX - .02), CX_ + e * (BX + .84))), ZB1 - .6, ZB0 + .8); R2(*sorted((CX_ + e * 3.88, CX_ + e * 4.8)), ZS1 - .5, ZS0 + 1.4)
R2(XCH + .6, CX_ - 4.7, 26.9, 28.9); R2(CX_ + 4.7, 3.4, 26.9, 28.9); R2(3.0, 4.0, 26.9, 45); R2(XCH + .6, XCH + 1.6, 26.9, 45)      # bãi dưới chân núi: chân vách, mép đông, cửa hẻm
N_.append('[node name="Ranh" type="StaticBody3D" parent="."]')
for i, (w, d, x_, z_, q) in enumerate(RANH): SR_.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:.2f}, 24, {d:.2f})'); N_.append(f'[node name="Ranh{i}" type="CollisionShape3D" parent="Ranh"]{NL}position = Vector3({x_:.2f}, 6, {z_:.2f}){NL}' + (f'rotation_degrees = Vector3(0, {q:.2f}, 0){NL}' if q else '') + f'shape = SubResource("ranh_{i}")')
r2 = lambda x0, x1, z0, z1: f'Rect2({x0:g}, {z0:g}, {x1 - x0:g}, {z1 - z0:g})'
def mat_cao(ten, cao, bac): N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}cao = {cao:g}{NL}bac = Array[Rect2]([{", ".join(r2(*b[:4]) for b in bac)}]){NL}phia_thap = PackedStringArray({", ".join(chr(34) + b[4] + chr(34) for b in bac)})')
def mat_da(ten, cao, ds, them=''): N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}cao = {cao:g}{NL}da_giac = PackedVector2Array({", ".join(f"{x:.2f}, {z:.2f}" for x, z in ds)}){them}')
mat_da('MatTren', HT, [(-70, -46), (17, -46), (17.4, -38), (20.6, -32.2), (27.4, -30.8), (31.6, -26), (31, -20.6), (25.2, -17.4), (19.4, -15.8), (18.4, -11.2), (CX_ + BX + .8, -11.2), (CX_ + BX + .8, ZB1), (CX_ - BX - .8, ZB1), (CX_ - BX - .8, -11.2), (-70, -11.2)])
mat_cao('MatBac', HT, [(CX_ - BX - .1, CX_ + BX + .1, ZB1 - .02, ZB0, 'nam')]); mat_cao('MatNam', YH, [(CX_ - 4., CX_ + 4., ZS1, ZS0 + .02, 'bac')])
mat_da('MatDuoi', YH, [(-70, 26.9), (CX_ - 4, 26.9), (CX_ - 4, ZS0), (CX_ + 4, ZS0), (CX_ + 4, 26.9), (17, 26.9), (17, 66), (-70, 66)])
mat_da('MatSan', SY, [(SX + R1 * math.cos(math.radians(a)), SZ + R1 * math.sin(math.radians(a))) for a in range(0, 360, 15)], f'{NL}doc_ra = 0.7')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_vet"]{NL}shader = ExtResource("sh_vet_gio"){NL}shader_parameter/mau = Vector3(1.0, 0.98, 0.90)'); N_.append(f'[node name="Gio" type="Node3D" parent="."]{NL}script = ExtResource("s_gio"){NL}chat = SubResource("m_vet"){NL}huong = Vector3(-0.97, 0, 0.243){NL}theo_cao = true'); N_.append(f'[node name="GioCat" type="Node3D" parent="."]{NL}script = ExtResource("s_cat"){NL}chieu = -1.0{NL}theo_cao = true')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_dieu"]{NL}shader = ExtResource("sh_hai_au"){NL}shader_parameter/anh = ExtResource("t_dieu"){NL}shader_parameter/sang_duoi = 0.12'); N_.append(f'[node name="DieuHau" type="Node3D" parent="."]{NL}script = ExtResource("s_dieu"){NL}luoi = ExtResource("mb_dieu"){NL}chat = SubResource("m_dieu"){NL}vung = Array[Vector4]([Vector4(33, 6.5, -4, 9), Vector4(31, 10.5, -25, 8), Vector4(-20, 11.5, -26, 10)])')
def v3(ds): return 'PackedVector3Array(' + ', '.join(f'{x:g}, 0, {z:g}' for x, z in ds) + ')'
for ten, a_, cho, them in NGUOI:
    if not any(f'"n_{a_}"' in e for e in ER): ext('Texture2D', f'res://canh/nguoi/{a_}.png', f'n_{a_}'); ext('Texture2D', f'res://canh/nguoi/{a_}_khoi.png', f'k_{a_}')
    N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_nguoi"){NL}position = Vector3({cho[0]:.2f}, {cho[1]:.2f}, {cho[2]:.2f}){NL}anh = ExtResource("n_{a_}"){NL}khoi = ExtResource("k_{a_}"){NL}{them}')
N_.append(f'[node name="LoiDan" type="Node" parent="."]{NL}script = ExtResource("s_dan"){NL}chu = "Cao Nguyên Gió, nhà của Thiên Âm Môn. Nghe cho đúng đã, gảy tính sau."')
# ---- cổng ----
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, x_, z_, w, d, kh, them in (('Nam', XCH + 2.6, (ZD0 + ZD1) / 2, 1.0, 9.6, 'toi = "res://canh/tho/thach_son_phai/thach_son_phai.tscn"\ncong_den = "Dong"', 'vao = Vector3(4, 0, 0)\nhuong_vao = "phai"'), ('Tay', -43.2, 12., 1.0, 6.6, 'toi = "res://canh/tho/dong_co/dong_co.tscn"\ncong_den = "Dong"', 'vao = Vector3(4, 0, 0)\nhuong_vao = "phai"')):
    SR_.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 30, {d})'); N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3({x_:g}, 0, {z_:g}){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{kh}{NL}{them}'); N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 0.5, 0){NL}shape = SubResource("hop_cong_{t_}")')
N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); i_ = c.index('[node '); c = c[:i_] + (NL + NL).join(SR_) + NL + NL + c[i_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.77, 0.78, 0.77, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.86, 0.85, 0.79, 1)'), ('light_color = Color(1, 0.92, 0.78, 1)', 'light_color = Color(1, 0.94, 0.80, 1)'),
               ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 66.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_mode = 0' + NL + 'directional_shadow_max_distance = 80.0'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.03'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\nanh_hoa = ExtResource("t_la")\ncay_roi = PackedStringArray("cay_hong")\nco_buom = false\nchieu_gio = -1.7\n\n[node name="ChienDau"')): sua(a_, b_)
sua('mesh = SubResource("mesh_nen")' + NL, 'mesh = ExtResource("m_nen")' + NL + 'material_override = SubResource("mat_nen")' + NL + 'cast_shadow = 0' + NL)
for k in ('mat_tren', 'san_dan', 'day_hem', *KH): sua(f'mesh = ExtResource("m_{k}")' + NL, f'mesh = ExtResource("m_{k}")' + NL + 'cast_shadow = 0' + NL, -1)
open(TEP, 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat; atlas', at.cur, at2.cur, 'ranh', len(RANH), 'nguoi', len(NGUOI), 'tam giac', sum(len(MH[p[0]].v) // 3 for p in P), {k: len(m.v) // 3 for k, m in MH.items() if len(m.v) > 6000})
