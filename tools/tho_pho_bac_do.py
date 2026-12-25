# Phần giữa của tools/tho_pho_bac.py (chạy từ tệp đó): nhà hang, quán mì, quán trọ, lò rèn, xưởng đàn, cối đá, đồ treo, cây. Mỗi món dựng quanh gốc, đặt sau.
LGO, LGO2 = phang((226, 178, 112)), phang((204, 154, 92)); GANG, GANG2 = phang((74, 70, 72)), phang((104, 98, 98)); SU, SU2 = phang((222, 204, 168)), phang((186, 168, 138)); DATN = phang((170, 108, 68)); THAN_ = phang((46, 40, 42))
# ======================== vải mái ========================
_v = np.array(Image.open(G + '/gen_ai/ban_do/hoa/pho_da_do/ai/vai_kem.png').convert('RGBA').crop((0, 0, 256, 66))).astype(float); _L = lum(_v); _L = np.clip(_L / np.median(_L), .5, 1.6)
def vai_mau(c, g=.20): a = np.dstack([(np.array(c, float) * ((1 - g) + g * _L)[..., None]).clip(0, 255), np.full(_L.shape, 255.)]).astype(np.uint8); return Image.fromarray(np.concatenate([a, a[::-1]], 0)).crop((0, 0, 256, 118))
def diem_vai(nen_, chi, mep):                                                               # diềm vải răng cưa tròn, một đường chỉ
    d = np.zeros((14, 240, 4), np.uint8); x = np.arange(240); rc = 8 + np.round(4 * np.abs(np.sin(x * math.pi / 20))).astype(int)
    for r in range(14): d[r] = np.where((r < rc)[:, None], np.array((nen_ if r != 3 else chi) + (255,)), 0); d[r][r == rc - 1] = mep + (255,)
    return Image.fromarray(d)
VM_ = {'do': (vai_mau((178, 58, 44), .26), diem_vai((158, 44, 36), (236, 184, 84), (112, 30, 30))), 'kem': (vai_mau((240, 222, 178)), diem_vai((228, 204, 156), (178, 116, 56), (176, 144, 102))), 'xam': (vai_mau((134, 118, 100), .26), diem_vai((116, 100, 84), (156, 138, 112), (82, 70, 60)))}
def khung(k, w, zf, yb, yf, mau, tru=.15, nhip=2):                                          # khung quán dựa vách: mặt vách ở z = 0, cột sau z = .7, cột trước z = zf; mái để lưới riêng
    m = M(at); v, d = VM_[mau]; mai_vai(m, -w - .3, w + .3, .30, yb, zf + .45, yf, v, .20, nhip, d, .72, .10); MH['mai_' + k] = m; m = M(at)
    for x in (-w, w):
        for z, y in ((.7, yb - .15), (zf, yf - .02)): hop6(m, x - tru, x + tru, 0, y, z + tru, z - tru, GN, GNT); hop6(m, x - tru - .1, x + tru + .1, 0, .28, z + tru + .1, z - tru - .1, DTT, DTB); hop6(m, x - tru - .03, x + tru + .03, y, y + .40, z + tru + .03, z - tru - .03, GN, GNN)
        thanh(m, (x, yf - .3, zf), (x, yb - .4, .7), .13, .15, GN)
    for z, y in ((.7, yb - .56), (zf, yf - .40)): hop6(m, -w - .55, w + .55, y, y + .18, z + .09, z - .09, GNN)
    for e in (-1, 1): thanh(m, (e * w, yf - 1.05, zf), (e * (w - .8), yf - .30, zf), .11, .12, GN)
    return m
def ban_go(m, x0, x1, y, z0, z1): hop6(m, x0, x1, y - .14, y, z0, z1, GNN, GNS); hop6(m, x0 + .15, x1 - .15, y - .34, y - .14, z0 - .12, z1 + .12, GNT); [hop6(m, x - .10, x + .10, 0, y - .3, z + .10, z - .10, GN) for x in (x0 + .25, x1 - .25) for z in (z0 - .2, z1 + .2)]; hop6(m, x0 + .3, x1 - .3, .30, .42, (z0 + z1) / 2 + .06, (z0 + z1) / 2 - .06, GNN)
def chong_bat(m, x, y, z, n, r=.20): [tien(m, [(r * .5, y + i * .09), (r, y + i * .09 + .14), (r * .86, y + i * .09 + .14)], SU, 12, 30, x, z) for i in range(n)]; dia(m, r * .86, y + (n - 1) * .09 + .10, SU2, 12, x, z)

# ======================== nhà hang trong vách ========================
_m = aS_('mat_hang'); w, h = _m.size; v, u = np.mgrid[0:h, 0:w]; TRG = np.where(v < 82, ((u - 90) / 65.) ** 2 + ((v - 82) / 64.) ** 2 < 1, np.abs(u - 90) < 65); _a = np.array(_m); vong = _a.copy(); vong[TRG] = 0; vong[~nd.binary_erosion(np.pad(_a[..., 3] > 128, ((0, 1), (0, 0)), 'edge'), iterations=1)[:-1]] = 0; ruot = _a.astype(float); ruot[~nd.binary_dilation(TRG, iterations=2)] = 0
_x = np.abs(ruot[..., 0] - ruot[..., 2]) < 26; ruot[_x, :3] = ruot[_x, :3] * np.array((1.16, 1.03, .80)); vong = vong.astype(float); _x = np.abs(vong[..., 0] - vong[..., 2]) < 26; vong[_x, :3] = vong[_x, :3] * np.array((1.12, 1.02, .82)); vong[..., :3] *= 1.08; k_ = [nho_(Image.fromarray(i.clip(0, 255).astype(np.uint8)), .66) for i in (vong, ruot)]
m = M(at); dun_khoi(m, k_[0], 1.6, 0, 0, 0, 1.); dun_khoi(m, k_[1], .12, 0, 0, -.55, 1.); hop6(m, -1.05, 1.05, 0, .12, .16, -.55, DTB, DTN); MH['nha_hang'] = m; print('nha hang cao', round(k_[0].height * U * DOC, 2))
VC = toi(van_hem(), (1.0, .96, .90)); VX_ = Vach([VC], (206., 160, 100), 23); m = M(at); DATC = []
for zv, y, ds in ((V1, 0, (-43.0, -25.6, -6.0, 8.0, 17.4, 34.4, 41.4)), (V2, Y1, (-42.4, -14.4, -1.8, 26.4, 42.6)), (V3, Y2, (-41.2, -24.0, -7.6, 43.8))):      # gờ đá cột nhô khỏi vách, chỗ trống giữa các nhà
    for x in ds: r = rng.uniform(.75, 1.1); VX_.cot(m, x, zv + .15, r, HT * rng.uniform(.70, .96), y, False); VX_.cot(m, x + rng.choice((-1, 1)) * rng.uniform(1.1, 1.5), zv + .25, r * .72, HT * rng.uniform(.30, .60), y, False); DATC.append((x, zv, r))
MH['cot_vach'] = m
m = M(at); hop6(m, -.62, .62, 0, 1.35, .62, -.62, toi(GT1, (.96, .90, .82)), DTB); hop6(m, -.76, .76, 1.35, 1.58, .76, -.76, DTB, DTN); hop6(m, -.40, .40, 1.58, 1.66, .40, -.40, THAN_); MH['ong_khoi'] = m; moc('nha hang')

# ======================== quán mì ========================
m = khung('mi', 5.8, 4.3, 4.35, 3.75, 'do', nhip=3); hop6(m, -5.4, 5.4, 0, 3.4, .75, .55, GNS, GNT)
for y in (1.35, 2.35): hop6(m, -4.8, 4.8, y, y + .10, 1.35, .75, GNN, GNS)
for x, n_ in ((-4.2, 5), (-3.5, 4), (-2.8, 6), (2.6, 5), (3.4, 3), (4.2, 5)): chong_bat(m, x, 1.45, 1.05, n_, .24)
MH['quan_mi'] = m; m = M(at)                                                                 # bếp đất và nồi mì to
tien(m, [(1.02, 0), (1.06, .12), (.98, .72), (.86, .92), (.70, .94)], DATN, 20, 150); hop6(m, -.36, .36, .10, .58, 1.06, .7, THAN_); hop6(m, -.46, .46, .56, .68, 1.10, .7, DTB)
tien(m, [(.40, .82), (.74, 1.00), (.90, 1.32), (.88, 1.62), (.98, 1.70), (.98, 1.78), (.84, 1.78), (.80, 1.62)], GANG, 22, 130); dia(m, .82, 1.64, phang((238, 214, 150)), 20)
for e in (-1, 1): hop6(m, *sorted((e * .92, e * 1.18)), 1.46, 1.58, .16, -.16, GANG2)
thanh(m, (.30, 1.64, .1), (.95, 2.45, -.25), .07, .07, LGO2); [thanh_ for thanh_ in ()]; MH['noi_mi'] = m
m = M(at); ban_go(m, -2.1, 2.1, 1.12, .66, -.66)                                             # bàn bày: bát mì, bột nhào, xửng hấp
for x, z in ((-1.65, .22), (-1.05, .30), (-1.36, -.28)): tien(m, [(.13, 1.12), (.29, 1.32), (.25, 1.32)], SU, 14, 40, x, z); dia(m, .25, 1.28, phang((236, 206, 138)), 12, x, z)
hop6(m, -.42, .74, 1.12, 1.18, .40, -.34, LGO, LGO); tien(m, [(.24, 1.18), (.30, 1.26), (.20, 1.38), (0, 1.42)], phang((244, 232, 206)), 14, 60, .0, .02); thanh(m, (.34, 1.24, .28), (.62, 1.24, -.26), .09, .09, LGO2)
for i in range(3): tien(m, [(.42, 1.12 + i * .22), (.44, 1.14 + i * .22), (.44, 1.31 + i * .22), (.40, 1.33 + i * .22)], LGO2 if i % 2 else LGO, 18, 90, 1.45, -.05)
dia(m, .41, 1.79, LGO, 16, 1.45, -.05); MH['ban_mi'] = m
m = M(at); hop6(m, -1.3, 1.3, .52, .64, .24, -.24, GNN, GNS); [hop6(m, x - .08, x + .08, 0, .54, z + .07, z - .07, GN) for x in (-1.0, 1.0) for z in (.13, -.13)]; hop6(m, -1.0, 1.0, .22, .32, .04, -.04, GNT); MH['ghe_bang'] = m

# ======================== quán trọ: gốc ở giữa mặt vách ========================
LN, YL, ZW, ZP = .32, 4.35, 3.4, 4.7; MT_ = toi(aP('mat_tro'), (1.30, 1.16, 1.02)); CUA_, SO_ = MT_.crop((165, 13, 234, 87)), MT_.crop((80, 13, 141, 87)); TLC = 1.02; GS2 = gach(300, 26, (176, 162, 134), 13, 34, 11)
m = M(at); hop6(m, -6.5, 6.5, 0, LN, ZP + .55, -.4, GS2, DTB); hop6(m, -6.58, 6.58, LN - .12, LN + .03, ZP + .62, ZP + .30, DTN); hop6(m, -1.9, 1.9, 0, .17, ZP + 1.0, ZP + .5, DTB, DTN); hop6(m, -6.2, 6.2, LN, YL + .3, ZW, ZW - .3, GNS, GNT); hop6(m, -6.24, 6.24, LN, LN + 1.05, ZW + .06, ZW - .34, GS2, DTB)
def o_mat(im, x, tl, z):                                                                    # một ô cửa: ảnh phẳng lùi sau khung gỗ nổi
    w, h = im.width * U * tl / 2, im.height * U * DOC * tl; _qa(m, im, (x - w, LN, z), (x + w, LN, z), (x + w, LN + h, z), (x - w, LN + h, z), (0, 0, 1))
    for e in (-1, 1): hop6(m, *sorted((x + e * w, x + e * (w + .2))), LN, LN + h + .18, z + .16, ZW, GN, GNT)
    hop6(m, x - w - .2, x + w + .2, LN + h, LN + h + .22, z + .18, ZW, GNN, GNT)
o_mat(CUA_, 0, TLC, ZW + .07); [o_mat(ImageOps.mirror(SO_) if e > 0 else SO_, e * 3.35, TLC, ZW + .07) for e in (-1, 1)]
for e in (-1, 1): hop6(m, *sorted((e * 6.0, e * 6.28)), LN, YL + .3, ZW + .02, 0, GNS, GNT)
CT_ = [-6.0, -2.0, 2.0, 6.0]
for x in CT_: hop6(m, x - .34, x + .34, LN, LN + .26, ZP + .34, ZP - .34, DTT, DTB); tien(m, [(.24, LN + .26), (.23, YL)], GN, 14, 60, x, ZP); thanh(m, (x, YL - 1.0, ZP), (x + (.7 if x < 0 else -.7), YL - .42, ZP), .13, .15, GN); hop6(m, x - .16, x + .16, YL - .1, YL + .28, ZP - .3, ZW, GNT)
hop6(m, -6.4, 6.4, YL - .46, YL - .06, ZP + .18, ZP - .18, GNN); hop6(m, -6.7, 6.7, YL - .06, YL + .30, ZP + .26, ZP - .26, GNT)
for x in np.linspace(-6.4, 6.4, 13): hop6(m, x - .11, x + .11, YL, YL + .28, ZP + .85, ZP + .2, GN)
for x in (-4.0, 4.0): den_treo(m, x, YL - .48, ZP + .06, .46, .10, .05, DEN)
hop6(m, -1.2, 1.2, YL - 1.28, YL - .50, ZP + .34, ZP + .20, GNT); hop6(m, -1.08, 1.08, YL - 1.18, YL - .60, ZP + .40, ZP + .3, GNS); hop6(m, -.5, .5, YL - .95, YL - .83, ZP + .43, ZP + .38, DONG)      # biển gỗ trơn
MH['quan_tro'] = m; m = M(at); YQ = mai_lon(m, -7.7, 7.7, 2.1, 3.95, YL + .50, 2.7, (2.3, 2.3), .95, kt=1.3); MH['mai_tro'] = m; print('noc quan tro', round(YQ, 2)); moc('quan')

# ======================== lò rèn rìu ========================
m = khung('ren', 4.0, 4.1, 4.45, 3.85, 'xam'); LO_ = aP_('cua_lo'); _b = np.array(LO_)[..., 3] > 128; r0 = next(i for i in range(LO_.height) if _b[i].sum() > LO_.width * .55); LO_ = toi(LO_.crop((0, r0, LO_.width, LO_.height)), (1.16, 1.02, .88)); dun_khoi(m, LO_, 1.7, -1.7, 0, 3.0, .56); LOH = LO_.height * U * DOC * .56; print('lo ren', LO_.size, round(LOH, 2))
for i, (r, y0, y1) in enumerate(((.62, LOH - .3, 3.3), (.50, 3.3, 5.9))): hop6(m, -1.7 - r, -1.7 + r, y0, y1, 1.5 + r * .8, 1.5 - r * .8, toi(GT1, (.80, .74, .68)), DTT)
hop6(m, -2.34, -1.06, 5.9, 6.12, 2.05, .95, DTB, DTN); hop6(m, -2.02, -1.38, 6.12, 6.18, 1.8, 1.2, THAN_)
hop6(m, .8, 3.4, 0, .62, 2.3, 1.1, GNT, THAN_); g = np.random.default_rng(3)
for _ in range(16): x, z, s = g.uniform(1.0, 3.2), g.uniform(1.25, 2.15), g.uniform(.10, .22); hop6(m, x - s, x + s, .55, .62 + s * 1.3, z + s, z - s, THAN_, GANG)      # thùng than
hop6(m, .3, 3.7, 1.55, 1.68, .95, .62, GNN, GNS)
for x, h_ in ((.7, .8), (1.3, 1.0), (1.9, .7), (2.5, .95), (3.1, .75)): hop6(m, x - .045, x + .045, 1.72, 1.72 + h_, .84, .76, GN); hop6(m, x - .16, x + .16, 1.60 + h_, 1.78 + h_, .90, .70, GANG2)      # đồ nghề gác vách
MH['lo_ren'] = m; khoi('de', anh('de_ren', G + '/gen_ai/ban_do/kim/pho_ren_kiem/ai/'), 5, 2, .55)
m = M(at); tien(m, [(.44, 0), (.52, .36), (.50, .80), (.46, .82)], GNS, 16, 90); [tien(m, [(.53, y), (.55, y + .04), (.53, y + .10)], GANG, 16, 60) for y in (.16, .58)]; dia(m, .46, .72, phang((86, 116, 132)), 14); thanh(m, (.1, .7, .1), (.42, 1.5, -.1), .06, .06, GANG2); MH['thung_nuoc'] = m
_t = aT('riu'); lb, _ = nd.label(np.array(_t)[..., 3] > 0); o = sorted(nd.find_objects(lb), key=lambda q: q[1].start)[0]; RIU = _t.crop((o[1].start, o[0].start, o[1].stop, o[0].stop)); m = M(at)      # giá rìu mới rèn
for e in (-1, 1): hop6(m, e * 1.75 - .13, e * 1.75 + .13, 0, 2.15, .13, -.13, GN); hop6(m, e * 1.75 - .15, e * 1.75 + .15, 0, .16, .72, -.72, GNT); hop6(m, e * 1.75 - .18, e * 1.75 + .18, 2.15, 2.3, .18, -.18, GNT)
for y in (.60, 1.52): hop6(m, -1.85, 1.85, y, y + .15, .08, -.08, GNN)
hop6(m, -1.7, 1.7, .10, .22, .66, .14, GNN, GNS)
for i in range(3): i0 = len(m.v); dun_khoi(m, RIU, .09, 0, 0, 0, .36, sau=True); x = -1.1 + 1.1 * i; m.v[i0:] = [np.array((p[0] + x, .22 + p[1], .50 - .13 * p[1] + p[2])) for p in m.v[i0:]]
MH['gia_riu'] = m

# ======================== xưởng đàn: thân đàn còn mộc ========================
DM = aP_('dan_moc'); m = khung('dan', 5.0, 4.0, 4.35, 3.75, 'kem'); hop6(m, -4.6, 4.6, 0, 3.3, .75, .55, GNS, GNT)
hop6(m, -4.4, 4.4, .9, 1.02, 1.7, .8, GNN, GNS); hop6(m, -4.4, 4.4, 0, .9, 1.6, .85, GNT)
MH['xuong_dan'] = m; m = M(at)                                                               # giá dựng thân đàn: ba tấm còn mộc, một cây đã lên dây
for y in (.42, 1.95): hop6(m, -2.75, 2.75, y, y + .15, .08, -.08, GNN)
for x in (-2.6, 2.6): hop6(m, x - .12, x + .12, 0, 2.3, .13, -.13, GN); hop6(m, x - .14, x + .14, 0, .16, .95, -.6, GNT); hop6(m, x - .17, x + .17, 2.3, 2.44, .17, -.17, GNT)
hop6(m, -2.55, 2.55, .08, .20, .92, .60, GNN, GNS); DXONG = aT_('dan').rotate(90, expand=True); DXONG = DXONG.crop(DXONG.getbbox())
for i, (im, tl) in enumerate(((toi(DM, (1.0, .96, .90)), .43), (toi(ImageOps.mirror(DM), (1.06, 1.0, .90)), .45), (toi(DXONG, (1.12, 1.04, .96)), .30), (toi(DM, (.94, .86, .76)), .42))): i0 = len(m.v); dun_khoi(m, im, .14, 0, 0, 0, tl, sau=True); x = -1.86 + 1.24 * i; m.v[i0:] = [np.array((p[0] + x, .20 + p[1], .78 - .20 * p[1] + p[2])) for p in m.v[i0:]]
MH['gia_than_dan'] = m; m = M(at)                                                             # chồng ván gỗ ngô đồng chờ làm đàn
VAN = [phang((222, 184, 128)), phang((206, 164, 108)), phang((234, 202, 150))]; g = np.random.default_rng(6)
for t in range(5):
    y = t * .30; [hop6(m, x - .10, x + .10, y, y + .12, .80, -.80, GNT) for x in (-1.5, 0, 1.5)]
    for j in range(4 - (t > 3)): z = .60 - .40 * j; d = g.uniform(-.14, .14); hop6(m, -2.1 + d, 2.1 + d, y + .12, y + .30, z + .17, z - .17, VAN[int(g.integers(3))], VAN[int(g.integers(3))])
MH['chong_van'] = m; m = M(at); XK = toi(aP_('xe_ke'), (1.06, 1.0, .90)); _a = np.array(XK); _k = _a[..., 3] > 128; _t = nd.binary_erosion(_k, iterations=3) & (lum(_a.astype(float)) > 95); _i = nd.distance_transform_edt(~_t, return_distances=False, return_indices=True); _b = _a[_i[0], _i[1]]; _b[..., 3] = np.where(_k, 255, 0)
dun_khoi(m, Image.fromarray(_b), .95, 0, 0, .44, .62); _w, _h = XK.width * U * .62 / 2, XK.height * U * DOC * .62; _qa(m, XK, (-_w, 0, .47), (_w, 0, .47), (_w, _h, .47), (-_w, _h, .47), (0, 0, 1)); MH['xe_ke'] = m; m = M(at); ban_go(m, -2.3, 2.3, 1.05, .62, -.62); DN = DM.rotate(90, expand=True); i0 = len(m.v); dun_khoi(m, DN, .16, -.15, 0, 0, .46, sau=True); m.v[i0:] = [np.array((p[0], 1.10 + .30 * p[1], .40 - .72 * p[1] + p[2] * .6)) for p in m.v[i0:]]      # bàn thợ: một thân đàn đang bào
thanh(m, (1.75, 1.12, .3), (2.05, 1.12, -.2), .16, .20, GN); g = np.random.default_rng(8)
for _ in range(14): x, z = g.uniform(-2.0, 2.0), g.uniform(.35, .58); hop6(m, x - .07, x + .07, 1.05, 1.10, z + .04, z - .04, LGO)
MH['ban_dan'] = m; m = M(at)
for _ in range(26): x, z = g.uniform(-2.4, 2.4), g.uniform(-.9, 1.0); i0 = len(m.v); hop6(m, -.12, .12, 0, .05, .05, -.05, LGO, LGO); xoay_m(m, g.uniform(0, 180), x, z, i0)      # dăm gỗ rơi quanh bàn
MH['dam_go'] = m; moc('lo ren, xuong dan')

# ======================== cối đá, cây táo trong bồn ========================
_n = np.random.default_rng(9); hh, ww = 60, 200; _w = nd.gaussian_filter(_n.standard_normal((hh, ww)), 4, mode='wrap'); _w /= _w.std(); DAC = YS(np.array((176., 166, 146)) * (1 + .05 * np.kron(_n.standard_normal((hh // 2, ww // 2)), np.ones((2, 2))) + .06 * np.round(_w * 1.5) / 1.5)[..., None]); HKE = YS(np.array((232., 190, 92)) * (1 + .10 * np.kron(_n.standard_normal((30, 100)), np.ones((2, 2))))[..., None])
m = M(at); tien(m, [(1.62, 0), (1.62, .14), (1.52, .20), (1.50, .52), (1.66, .58), (1.66, .74), (1.40, .74)], gach(300, 40, (186, 172, 144), 13, 28, 4), 26, 290); tien(m, [(1.64, .745), (1.38, .73)], HKE, 26, 190); dia(m, 1.42, .73, HKE, 22); tien(m, [(1.02, .72), (1.05, .78), (1.02, 1.10), (.96, 1.12)], DAC, 22, 190); dia(m, .98, 1.12, HKE, 18); MH['coi_de'] = m
m = M(at); tien(m, [(.94, 1.14), (.98, 1.20), (.96, 1.56), (.88, 1.62)], DAC, 22, 190); dia(m, .90, 1.62, DAC, 18); tien(m, [(.30, 1.62), (.34, 1.66), (.32, 1.74), (.20, 1.74)], HKE, 12, 60, -.36, .30)      # thớt trên quay theo người đẩy: cần gỗ dài về phía +x
for i in range(8): a = math.radians(45 * i); hop6(m, *sorted((.97 * math.sin(a) - .05, .97 * math.sin(a) + .05)), 1.22, 1.52, .97 * math.cos(a) + .04, .97 * math.cos(a) - .04, DTT)
thanh(m, (-.75, 1.76, 0), (2.62, 1.66, 0), .17, .17, GN); hop6(m, -.16, .16, 1.62, 2.0, .16, -.16, GNT); thanh(m, (2.40, 1.68, -.62), (2.40, 1.68, .62), .13, .13, GNS); MH['coi_tren'] = m
RB_, HB_ = 2.7, .86; VSB = gach(480, 26, (188, 172, 142), 12, 34, 6); m = M(at); tien(m, [(RB_ + .12, 0), (RB_ + .10, .16), (RB_, .20), (RB_ - .02, HB_ - .16), (RB_ + .10, HB_ - .12), (RB_ + .10, HB_), (RB_ - .46, HB_), (RB_ - .48, HB_ - .2)], VSB, 34, 470)
DATB = YS(np.array((158., 112, 68)) * (1 + .07 * np.kron(_n.standard_normal((80, 80)), np.ones((2, 2))))[..., None]); dia(m, RB_ - .46, HB_ - .16, DATB, 28); g = np.random.default_rng(12)
for _ in range(34): a, r = g.uniform(0, 6.28), g.uniform(.6, 2.1); x, z, s = r * math.sin(a), r * math.cos(a), g.uniform(.06, .11); hop6(m, x - s, x + s, HB_ - .15, HB_ - .11, z + s * .7, z - s * .7, (phang((214, 176, 66)), phang((166, 146, 62)), phang((150, 44, 38)))[int(g.integers(3))])      # lá vàng, vài quả táo rụng
MH['bon_cay'] = m; khoi('tao_tau', aT_('tao_tau3'), 26, 5, 1.26, .28)

# ======================== đồ treo trên vách, bao kê, giỏ táo ========================
CTAO, CKE = aP_('chuoi_tao'), toi(aP_('chum_ke'), (1.08, 1.02, .92))
def day_treo(k, ims, buoc, tl):
    m = M(at); n = len(ims); L = (n - 1) * buoc / 2 + .75; hop6(m, -L, L, 3.52, 3.66, .07, -.07, GNN)
    for e in (-1, 1): hop6(m, e * (L - .28) - .07, e * (L - .28) + .07, 3.50, 3.64, .06, -.9, GN)
    for i, im in enumerate(ims): i0 = len(m.v); h = im.height * U * DOC * tl; dun_khoi(m, im, .22, (i - (n - 1) / 2) * buoc, 3.60 - h, .16, tl, sau=False); vai_rung(m, i0, lambda p: .10 * max(0, 3.6 - p[1]) / h)
    MH[k] = m
day_treo('day_tao', [CTAO, ImageOps.mirror(CTAO)], .92, .50); day_treo('day_ke', [CKE, ImageOps.mirror(CKE), CKE], 1.22, .44)
BB, BB2 = phang((206, 178, 126)), phang((186, 156, 104)); g = np.random.default_rng(4); m = M(at)
def bao(m, x, z, s, mo, y=0.):                                                               # bao gai: mở miệng đầy hạt kê, hoặc buộc túm
    t = BB if g.random() < .6 else BB2
    if mo: tien(m, [(.40 * s, y), (.56 * s, y + .16 * s), (.58 * s, y + .62 * s), (.50 * s, y + .92 * s), (.58 * s, y + 1.02 * s), (.50 * s, y + 1.04 * s), (.46 * s, y + .94 * s)], t, 16, 80, x, z); tien(m, [(.48 * s, y + .94 * s), (.30 * s, y + 1.06 * s), (0, y + 1.12 * s)], HKE, 14, 60, x, z)
    else: tien(m, [(.40 * s, y), (.58 * s, y + .16 * s), (.60 * s, y + .56 * s), (.44 * s, y + .90 * s), (.16 * s, y + 1.06 * s), (.13 * s, y + 1.12 * s), (.24 * s, y + 1.30 * s), (.10 * s, y + 1.28 * s)], t, 16, 80, x, z); tien(m, [(.17 * s, y + 1.05 * s), (.18 * s, y + 1.10 * s), (.15 * s, y + 1.15 * s)], GNT, 10, 40, x, z)
for x, z, s, mo in ((-1.9, -.35, 1., 0), (-.7, -.5, 1.05, 0), (.55, -.4, .98, 0), (1.75, -.5, 1.02, 0), (-1.35, .62, .95, 1), (-.1, .72, 1., 0), (1.2, .66, .96, 1)): bao(m, x, z, s, mo)
bao(m, -.05, -.45, .92, 0, 1.0); MH['bao_ke'] = m
def hat_qua(c0, c1, n=1500, s=100):                                                         # mặt giỏ táo: quả tròn chen nhau
    g = np.random.default_rng(5); a = np.zeros((s, s, 3)); a[:] = np.array(c0) * .45; v, u = np.mgrid[0:s, 0:s]
    for _ in range(n // 5): x, y, r = g.uniform(0, s), g.uniform(0, s), g.uniform(3.2, 4.4); d = np.hypot(u - x, v - y); c = np.array(c0) + (np.array(c1) - np.array(c0)) * g.random(); k = d < r; a[k] = c; a[(d >= r - 1) & k] *= .7; a[np.hypot(u - x + 1.2, v - y + 1.4) < 1.1] = c * 1.45 + 26
    return YS(a)
QTAO = hat_qua((132., 34, 34), (176., 62, 44)); _g = np.array((190., 142, 84)) * (1 + .16 * ((np.arange(40)[:, None] // 3 + np.arange(120)[None] // 5) % 2) - .08)[..., None]; DAN_ = YS(_g)
def gio(m, x, z, s, tex): tien(m, [(.36 * s, 0), (.48 * s, .52 * s), (.52 * s, .60 * s), (.52 * s, .68 * s), (.44 * s, .66 * s)], DAN_, 16, 110, x, z); tien(m, [(.46 * s, .62 * s), (.30 * s, .74 * s), (0, .80 * s)], tex, 14, 90, x, z)
m = M(at); gio(m, 0, 0, 1.15, QTAO); gio(m, 1.15, .22, 1., QTAO); MH['gio_tao'] = m; m = M(at); gio(m, 0, 0, 1.1, HKE); MH['gio_ke'] = m
m = M(at); tien(m, [(.34, 0), (.56, .22), (.62, .60), (.50, .96), (.34, 1.08), (.40, 1.16), (.36, 1.20)], phang((166, 104, 66)), 18, 110); tien(m, [(.42, 1.18), (.44, 1.24), (.10, 1.30), (0, 1.38)], GNS, 14, 60); MH['chum'] = m
m = M(at); [hop6(m, x - .55, x + .55, y, y + .72, z + .45, z - .45, GNS, GNN) or hop6(m, x - .58, x + .58, y + .56, y + .66, z + .48, z - .48, GNT) for x, y, z in ((0, 0, 0), (1.25, 0, .1), (.55, .72, 0))]; MH['thung_go'] = m
m = M(at); hop6(m, -.42, .42, 0, .26, .42, -.42, DTT, DTB); hop6(m, -.20, .20, .26, .92, .20, -.20, DTB); hop6(m, -.38, .38, .92, 1.06, .38, -.38, DTB, DTN); hop6(m, -.28, .28, 1.06, 1.54, .28, -.28, phang((255, 214, 128)))      # đèn đá thấp
for a in (-1, 1): [hop6(m, a * .28 - .05, a * .28 + .05, 1.06, 1.54, b * .28 + .05, b * .28 - .05, DTB) for b in (-1, 1)]
hop6(m, -.50, .50, 1.54, 1.70, .50, -.50, DTT, DTB); hop6(m, -.30, .30, 1.70, 1.86, .30, -.30, DTB, DTN); hop6(m, -.10, .10, 1.86, 2.04, .10, -.10, DTN); MH['den_da'] = m
cot_co('co_ke', la_co((240, 214, 142), (166, 104, 48), toi(aP_('huy_ke'), (.72, .52, .40))), 5.4, .44); den_doi('den_doi'); moc('do')

# ======================== cây, bụi, đá ========================
khoi('cay_hong', aT_('cay_hong2'), 26, 5, 1.0, .28); khoi('cay_hong_n', ImageOps.mirror(aT_('cay_hong2')), 26, 5, .92, .28); khoi('trac_bach', aT_('trac_bach'), 22, 5, .86, .22); khoi('trac_bach_n', ImageOps.mirror(aT_('trac_bach')), 22, 5, .72, .22)
_l = toi(aT_('co_lau'), (1.02, .96, .84)); khoi('co_lau', _l, 10, 4, .62, .55); khoi('co_lau_n', ImageOps.mirror(_l), 10, 4, .48, .55); khoi('bui_cam', toi(aT_('bui_cam'), (1.12, 1.0, .72)), 12, 4, .56, .3); khoi('bui_cam_n', toi(ImageOps.mirror(aT_('bui_cam')), (1.12, 1.0, .72)), 12, 4, .44, .3)
khoi('co_kho', toi(CAYN[1], (.94, .88, .66)), 10, 4, 1.15, .35); khoi('co_kho_n', toi(CAYN[2], (.92, .88, .68)), 8, 3, 1.05, .35)
khoi_da('da_to_n', [(0, 0, 1.2, 1.25), (-1.4, .4, .9, .8), (1.0, .9, .6, .5)], 7); khoi_da('da_nho', [(0, 0, .62, .6), (.8, .25, .36, .34)], 4)
_l = toi(aP_('day_leo'), (1.10, 1.02, .86)); HL = _l.height * U * DOC
for k, im, tl in (('day_leo', _l, .72), ('day_leo_n', ImageOps.mirror(_l), .56)):            # câu kỷ dại rủ từ mép sân trên xuống mặt vách; gốc ở ngang mép sân
    m = M(at); phong_m(m, im, 9, 4); h = HL * tl; m.v = [np.asarray(p) * tl for p in m.v]; m.v = [p + np.array((0, .42 - h, 0)) for p in m.v]; vai_rung(m, 0, lambda p: .12 * max(0, .1 - p[1]) / h); MH[k] = m
print('day leo', _l.size, round(HL * .72, 2)); moc('cay')
