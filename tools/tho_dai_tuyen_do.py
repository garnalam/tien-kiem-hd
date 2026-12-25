# Phần giữa của tools/tho_dai_tuyen.py (chạy từ tệp đó): cây, đá, cờ, trống, giá rìu, giá đàn.
cot_co('co_riu', CO_RIU, 5.6, .46); cot_co('co_dan', CO_DAN, 5.6, .46); den_doi('den_doi')
# trống trận: mặt da trơn nhìn ra sân, giá gỗ nâu
_t = aT_('mat_trong'); _a = np.array(_t); _v, _u = np.mgrid[0:_t.height, 0:_t.width]; _r = min(_t.size) / 2 - 1; _a[np.hypot(_u - _t.width / 2 + .5, _v - _r) > _r] = 0; MTR = Image.fromarray(_a).crop((round(_t.width / 2 - _r), 0, round(_t.width / 2 + _r), round(2 * _r))); m = M(at); RT, YT = 1.6, 2.6
_d = np.array(phang((168, 50, 40))).astype(float)
for r0, r1 in ((6, 12), (48, 54)): _d[r0:r1, ::8] = (226, 182, 92, 255); _d[r0:r1, 1::8] = (226, 182, 92, 255)
i0 = len(m.v); tien(m, [(RT * .90, -.95), (RT * 1.02, -.5), (RT * 1.06, 0), (RT * 1.02, .5), (RT * .90, .95)], Image.fromarray(_d.astype(np.uint8)), 26, 127); tien(m, [(RT * .93, .78), (RT * .97, .96), (RT * .88, 1.0)], VANG, 26, 60); dia(m, RT * .92, .97, phang((230, 206, 172)), 24)
m.v[i0:] = [np.array((p[0], YT - p[2], p[1])) for p in m.v[i0:]]; m.n[i0:] = [(n[0], -n[2], n[1]) for n in m.n[i0:]]; w2 = RT * .96; _qa(m, MTR, (-w2, YT - w2, 1.02), (w2, YT - w2, 1.02), (w2, YT + w2, 1.02), (-w2, YT + w2, 1.02), (0, 0, 1))
for x in (-1.95, 1.95):
    for z in (-.8, .8): hop6(m, x - .15, x + .15, 0, 3.5, z + .15, z - .15, GN); hop6(m, x - .19, x + .19, 3.5, 3.68, z + .19, z - .19, GNT)
    hop6(m, x - .13, x + .13, .5, .74, 1.05, -1.05, GNN); hop6(m, x - .13, x + .13, YT - .12, YT + .12, .85, -.85, GNN)
for z in (-.8, .8): hop6(m, -2.2, 2.2, .72, .96, z + .12, z - .12, GNN); hop6(m, -2.3, 2.3, 0, .2, z + .22, z - .22, GNT); hop6(m, -2.1, 2.1, 3.2, 3.38, z + .1, z - .1, GNN)
xoay_m(m, -14); MH['trong_tran'] = m
# giá rìu hai lưỡi: bốn cây dựng nghiêng
_t = aT('riu'); lb, _ = nd.label(np.array(_t)[..., 3] > 0); o = sorted(nd.find_objects(lb), key=lambda q: q[1].start)[0]; RIU = _t.crop((o[1].start, o[0].start, o[1].stop, o[0].stop)); print('riu', RIU.size); m = M(at)
for e in (-1, 1): hop6(m, e * 2.35 - .13, e * 2.35 + .13, 0, 2.15, .13, -.13, GN); hop6(m, e * 2.35 - .15, e * 2.35 + .15, 0, .16, .72, -.72, GNT); hop6(m, e * 2.35 - .18, e * 2.35 + .18, 2.15, 2.3, .18, -.18, GNT)
for y in (.60, 1.52): hop6(m, -2.45, 2.45, y, y + .15, .08, -.08, GNN)
hop6(m, -2.3, 2.3, .10, .22, .66, .14, GNN, GNS)
for i in range(4): i0 = len(m.v); dun_khoi(m, RIU, .09, 0, 0, 0, .36, sau=True); x = -1.65 + 1.1 * i; m.v[i0:] = [np.array((p[0] + x, .22 + p[1], .50 - .13 * p[1] + p[2])) for p in m.v[i0:]]
MH['gia_riu'] = m
# giá đàn bảy dây: hai tầng, mỗi tầng một cây, tầng trước thấp hơn cho thấy rõ dây
DANC = aT_('dan'); print('dan', DANC.size); m = M(at)
for e in (-1, 1):
    x = e * 2.3; hop6(m, x - .13, x + .13, 0, 2.5, -.34, -.60, GN); hop6(m, x - .13, x + .13, 0, 1.25, .56, .30, GN); hop6(m, x - .15, x + .15, 0, .18, .74, -.78, GNT); hop6(m, x - .11, x + .11, 1.0, 1.16, .5, -.4, GNN); hop6(m, x - .18, x + .18, 2.5, 2.64, -.28, -.66, GNT)
hop6(m, -2.4, 2.4, .86, 1.0, .60, .24, GNN, GNS); hop6(m, -2.4, 2.4, 1.72, 1.86, -.24, -.62, GNN, GNS); hop6(m, -2.35, 2.35, .36, .50, -.38, -.54, GNN); hop6(m, -2.3, 2.3, 2.30, 2.44, -.40, -.54, GNN)
for y, z in ((1.0, .50), (1.86, -.32)):
    for x in (-1.3, 1.3): hop6(m, x - .1, x + .1, y, y + .12, z + .06, z - .24, GNT)
    i0 = len(m.v); dun_khoi(m, DANC, .24, 0, y + .10, z + .04, .44, sau=True); vt = y + .10; m.v[i0:] = [np.array((p[0], vt + (p[1] - vt) * .92, p[2] - (p[1] - vt) * .34)) for p in m.v[i0:]]
MH['gia_dan'] = m
# cây, bụi, đá
khoi('cay_hong', aT_('cay_hong2'), 26, 5, 1.0, .28); khoi('cay_hong_n', ImageOps.mirror(aT_('cay_hong2')), 26, 5, .92, .28); khoi('tao_tau', aT_('tao_tau3'), 26, 5, 1.0, .28); khoi('trac_bach', aT_('trac_bach'), 22, 5, .86, .22); khoi('trac_bach_n', ImageOps.mirror(aT_('trac_bach')), 22, 5, .72, .22)
khoi('thong', (lambda t: t.crop(t.getbbox()))(Image.open(G + '/gen_ai/ban_do/thuy/van_dao/ai/thong.png').convert('RGBA')), 24, 5, 1.0, .22)
_l = toi(aT_('co_lau'), (1.02, .96, .84)); khoi('co_lau', _l, 10, 4, .62, .55); khoi('co_lau_n', ImageOps.mirror(_l), 10, 4, .48, .55); khoi('bui_cam', toi(aT_('bui_cam'), (1.12, 1.0, .72)), 12, 4, .56, .3); khoi('bui_cam_n', toi(ImageOps.mirror(aT_('bui_cam')), (1.12, 1.0, .72)), 12, 4, .44, .3)
_c = aT_('cay_chet'); _a = np.array(_c); _y = round(_c.height * .80); _x = np.arange(_c.width)[None]; _a[_y:] = np.where((np.abs(_x - _c.width * .42) < (14 - (np.arange(_y, _c.height)[:, None] - _y) * .2))[..., None], _a[_y:], 0); _c = Image.fromarray(_a).crop((0, 0, _c.width, _y + 10)); _c = _c.crop(_c.getbbox()); khoi('cay_chet', _c, 8, 4, .95, .06); khoi('cay_chet_n', ImageOps.mirror(_c), 8, 4, .72, .06)      # bỏ phần đế dưới rễ
khoi('co_chet', mau_lai(aT_('co_lau'), (112, 92, 116), 150.), 10, 4, .5, 1.6); khoi('co_kho', toi(CAYN[1], (1.1, 1.0, .78)), 10, 4, 1.25, .35); khoi('co_kho_n', toi(CAYN[2], (1.1, 1.0, .78)), 8, 3, 1.15, .35)
khoi_da('da_to', [(0, 0, 1.5, 1.7), (1.7, .5, 1.0, 1.05), (-1.5, .6, .8, .8), (.6, 1.4, .6, .5)], 3); khoi_da('da_to_n', [(0, 0, 1.2, 1.25), (-1.4, .4, .9, .8), (1.0, .9, .6, .5)], 7); khoi_da('da_nho', [(0, 0, .62, .6), (.8, .25, .36, .34)], 4)
moc_chung.GO_S, moc_chung.GO_X = GN, GNN; moc_chung.MH, moc_chung.at = MH, at; moc_chung.rao_thap('rao_3', 3.4); moc_chung.rao_thap('rao_5', 5.1)      # hàng rào gỗ mộc
