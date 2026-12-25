# Phần giữa của tools/tho_cao_nguyen.py (chạy từ tệp đó): bậc thang, sàn nghe đàn, nhà đá tròn, mũi đá, cờ, giá dây, cây cỏ.
def mat_ngang(m, x0, x1, z0, z1, y, f):
    hh, ww = round((z0 - z1) / U), round((x1 - x0) / U); v, u = np.mgrid[0:hh, 0:ww]; t = f((x0 + (u + .5) * U).astype(np.float32), (z1 + (v + .5) * U).astype(np.float32)); _qa(m, t if isinstance(t, Image.Image) else YS(t), (x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1), (0, 1, 0))
doi_cho = lambda m, i0, dx=0., dy=0., dz=0.: m.v.__setitem__(slice(i0, None), [np.asarray(p) + np.array((dx, dy, dz)) for p in m.v[i0:]])
DAS, DAS2, DAS3 = phang((198, 184, 156)), phang((214, 200, 170)), phang((146, 132, 110)); DAX = [phang(c) for c in ((168, 156, 134), (186, 172, 146), (150, 138, 118))]; TOI_ = phang((44, 32, 30)); THUNG = phang((232, 216, 176)); THUNGT = phang((196, 172, 126)); TO = phang((250, 244, 226))

# ======================== bậc thang lớn và bậc nam ========================
_mb, _cb = gach(300, 16, (214, 198, 164), 16, 44, 3), gach(300, 7, (164, 148, 122), 7, 44, 8)
def thang_da(m, w, cao, sau, y, z, x):                                                      # bậc đá xám vàng: mép bậc sáng, cổ bậc sẫm cùng màu đá
    n = max(1, round(cao / .23)); h, d = cao / n, sau / n; x0, x1 = x - w / 2, x + w / 2; g = np.random.default_rng(3); hp = max(3, round(d * .9 / U))
    for i in range(n):
        s = int(g.integers(0, 110)); t = np.array(lat2(_mb, 300 + round(w / U), hp).crop((s, 0, s + round(w / U), hp))).astype(float); t[..., :3] *= g.uniform(.95, 1.03); t[-2:, :, :3] *= 1.07; t[:2, :, :3] *= .80; yb, zb = y + i * h, z - i * d
        _qa(m, lat2(_cb, w / U, max(3, h * .839 / U)), (x0, yb, zb), (x1, yb, zb), (x1, yb + h, zb), (x0, yb + h, zb), (0, 0, 1)); _qa(m, Image.fromarray(t.clip(0, 255).astype(np.uint8)), (x0, yb + h, zb), (x1, yb + h, zb), (x1, yb + h, zb - d), (x0, yb + h, zb - d), (0, 1, 0))
def bac_da(k, w, cao, sau, y, z, tru=True):                                                  # chân ở z, lên dần về phía bắc
    m = M(at); thang_da(m, w * 2, cao, sau, y, z, CX_)
    for e in (-1, 1):
        a, b = sorted((e * w, e * (w + .8))); i0 = len(m.v); xien(m, a, b, .1, 0, -sau, cao, .62, GT1, DTN); c_ = e * (w + .4)
        hop6(m, c_ - .58, c_ + .58, 0, 1.5, .8, -.36, GT1, DTB); hop6(m, c_ - .70, c_ + .70, 1.5, 1.74, .92, -.48, DTN); tien(m, [(.44, 1.74), (.34, 1.92), (.40, 2.12), (.22, 2.40), (0, 2.46)], DTN, 10, 60, c_, .22)
        hop6(m, c_ - .56, c_ + .56, cao - .3, cao + 1.36, -sau + .5, -sau - .62, GT1, DTB); hop6(m, c_ - .68, c_ + .68, cao + 1.36, cao + 1.58, -sau + .62, -sau - .74, DTN); tien(m, [(.42, cao + 1.58), (.32, cao + 1.76), (.38, cao + 1.94), (.20, cao + 2.2), (0, cao + 2.26)], DTN, 10, 60, c_, -sau - .06); doi_cho(m, i0, CX_, y, z)
    MH[k] = m
bac_da('bac_lon', BX, HT, ZB0 - ZB1, 0, ZB0); bac_da('bac_nam', 3.9, -YH, ZS0 - ZS1, YH, ZS0)

# ======================== sàn nghe đàn: bảy đường khắc như bảy dây đang rung, vành ngoài mười hai khúc ========================
R1 = SR - .55
def ve_san(X, Z):
    r = np.hypot(X, Z); th = np.arctan2(Z, X); moc_chung.rng = np.random.default_rng(91); n0, n1 = on(12, 4, X.shape), on(3, 4, X.shape); hat = np.kron(np.random.default_rng(92).standard_normal((X.shape[0] // 2 + 1, X.shape[1] // 2 + 1)), np.ones((2, 2)))[:X.shape[0], :X.shape[1]]; a = np.array((212., 198, 168)) * (1 + .020 * np.round(n0 * 2) / 2 + .018 * np.round(n1 * 2) / 2 + .010 * hat)[..., None]
    d, gx, gz, _, _, q = phien(X[0], Z[:, 0], 93, (2.1, 2.7), (2.4, 3.6), (.05, .12), .02); t = r < 7.6; a[t] *= (.97 + .06 * q[..., 1])[t][..., None]; a[t & (d < 0)] *= .84      # phiến lớn, mạch mờ
    def khac(k, sau=.70): a[k] *= sau; m = np.roll(k, 2, 0) & ~k; a[m] *= 1.09
    for i in range(-3, 4):                                                                  # bảy dây: hai đầu đứng yên, giữa rung thành sóng
        L = math.sqrt(max(.1, 7.0 ** 2 - (i * 1.45) ** 2)); A = .52 * np.cos(np.clip(X / L, -1, 1) * math.pi / 2).clip(0) ** .8 * (1.12 - .07 * abs(i)); y = i * 1.45 + A * np.sin(X * (1.05 + .13 * (3 - abs(i))) + i * .9); khac((np.abs(Z - y) < .062 + .008 * (3 - abs(i))) & (np.abs(X) < L))
    k12 = (th / (2 * math.pi) * 12) % 1; vanh = (r > 7.9) & (r < 9.2); a[vanh] = a[vanh] * np.array((.95, .93, .90)); khac(np.abs(r - 7.9) < .05); khac(np.abs(r - 9.2) < .05); khac(vanh & (np.minimum(k12, 1 - k12) * 2 * math.pi / 12 * r < .035), .74)
    th_ = (k12 - .5) * 2 * math.pi / 12 * r; so = (np.floor((th / (2 * math.pi) * 12)).astype(int)) % 12                                                       # mỗi khúc một vân: số nhịp khác nhau
    for j in range(12): n_ = 2 + j % 5; b = vanh & (so == j) & (np.abs(th_) < 1.55) & (np.abs((r - 8.55) - .24 * np.sin(th_ / 3.1 * 2 * math.pi * n_ / 2)) < .050); khac(b, .74)
    a[r > R1 - .16] *= 1.05; return a * (1 - .10 * np.exp(-np.clip(R1 - r, 0, 9) / .25))[..., None]
m = M(at2); hh = round(2 * R1 / U); v, u = np.mgrid[0:hh, 0:hh]; im = YS(ve_san(((u + .5) * U - R1).astype(np.float32), ((v + .5) * U - R1).astype(np.float32))); ax, ay = at2.patch(im); q = [(math.sin(2 * math.pi * i / 40), math.cos(2 * math.pi * i / 40)) for i in range(40)]
for i in range(1, 39, 2): t = [q[0], q[i], q[i + 1], q[(i + 2) % 40]]; _quad_dinh(m, [(p[0] * R1, SY, p[1] * R1) for p in t], [(ax + hh / 2 + p[0] * (hh / 2 - 1), ay + hh / 2 + p[1] * (hh / 2 - 1)) for p in t], [(0, 1, 0)] * 4)
MH['san_dan'] = m; m = M(at); VS = gach(480, 22, (178, 164, 136), 11, 40, 6); tien(m, [(SR + .06, 0), (SR + .02, SY * .46)], VS, 40, 470); tien(m, [(SR + .02, SY * .46), (R1 + .10, SY * .46 + .01)], lat2(DAS2, 480, 24), 40, 470); tien(m, [(R1 + .10, SY * .46), (R1 + .06, SY)], VS, 40, 470); tien(m, [(R1 + .06, SY), (R1 - .04, SY + .004)], lat2(DAS2, 480, 8), 40, 470); MH['bo_san'] = m
def den_da(k):                                                                               # đèn đá thấp trên vành sàn, nặng cho gió khỏi lật
    m = M(at); hop6(m, -.46, .46, 0, .28, .46, -.46, DTT, DTB); tien(m, [(.30, .28), (.22, .46), (.20, 1.0), (.32, 1.16)], DAS, 10, 60); hop6(m, -.44, .44, 1.14, 1.30, .44, -.44, DTB, DTN); hop6(m, -.32, .32, 1.30, 1.86, .32, -.32, DTB, DTN)
    S_ = phang((255, 206, 112)); [_qa(m, S_, *q_) for q_ in (((-.19, 1.38, .33), (.19, 1.38, .33), (.19, 1.80, .33), (-.19, 1.80, .33), (0, 0, 1)), ((.33, 1.38, .19), (.33, 1.38, -.19), (.33, 1.80, -.19), (.33, 1.80, .19), (1, 0, 0)), ((-.33, 1.38, -.19), (-.33, 1.38, .19), (-.33, 1.80, .19), (-.33, 1.80, -.19), (-1, 0, 0)))]
    tien(m, [(.66, 1.84), (.62, 1.98), (.30, 2.22), (.12, 2.30), (.16, 2.42), (0, 2.56)], DTN, 4, 60); MH[k] = m
den_da('den_da')
_y, _x = np.mgrid[0:32, 0:32]; _r = np.hypot(_x - 15.5, _y - 15.5); COI = np.array((226., 188, 112)) * np.where((_r + .6 * np.sin(np.arctan2(_y - 15.5, _x - 15.5) * 9)) % 3.2 < 1.1, .82, 1.)[..., None]; COI[_r > 14] *= .8; COI = YS(COI); COIV = phang((190, 146, 80))
m = M(at); tien(m, [(.62, 0), (.70, .08), (.68, .19), (.60, .23)], COIV, 16, 100); ax, ay = at.patch(COI); q = [(math.sin(2 * math.pi * i / 16), math.cos(2 * math.pi * i / 16)) for i in range(16)]      # nệm cói tròn
for i in range(1, 15, 2): t = [q[0], q[i], q[i + 1], q[(i + 2) % 16]]; _quad_dinh(m, [(p[0] * .61, .232, p[1] * .61) for p in t], [(ax + 16 + p[0] * 15.4, ay + 16 + p[1] * 15.4) for p in t], [(0, 1, 0)] * 4)
MH['nem_coi'] = m; moc('san')

# ======================== nhà đá tròn: tường đá tảng, mái nón đá phiến, dây chão treo đá chống gió ========================
_t = van_da(aC('vach_cao'), (98., 88, 74), (178., 164, 138), (222., 208, 178), .80); _t = _t.resize((116, 116), Image.LANCZOS); VT = lat2(_t, 812, 116); MD_ = van_da(aC('mai_da').crop((0, 0, 160, 82)), (140., 88, 36), (212., 152, 66), (246., 200, 112), .80); MD = [toi(lat2(MD_, 320, 164), (k, k, k)) for k in (.95, 1., 1.05)]; CHAO = phang((222, 198, 150)); NGT_ = phang((150, 100, 48))
CUA = aC('cua_tron').crop((20, 24, 75, 98)); CUA = toi(CUA, (1.05, 1.02, 1.0))
def nha_da(k, seed):
    g = np.random.default_rng(seed); m = M(at); tien(m, [(5.34, 0), (5.26, .44), (5.10, .46)], lat2(DTT, 512, 64), 28, 500); tien(m, [(5.10, .30), (4.98, 1.9), (4.90, 3.72)], VT, 28, 780)
    kw = .84; w, h = CUA.width * U * kw / 2, CUA.height * U * DOC * kw; zc = 5.36; hop6(m, -w - .52, w + .52, 0, .16, zc + .62, 4.6, DTB, DTN); _qa(m, CUA, (-w, .16, zc - .16), (w, .16, zc - .16), (w, .16 + h, zc - .16), (-w, .16 + h, zc - .16), (0, 0, 1))
    for e in (-1, 1):                                                                       # khung cửa đá tảng xếp so le
        y = .10
        for j, hj in enumerate((.72, .60, .74, .58, h - 2.54)): a = .52 if j % 2 else .40; hop6(m, *sorted((e * w, e * (w + a))), y, y + hj + .02, zc + (.10 if j % 2 else .04), 4.5, DAX[(j + int(e > 0)) % 3], DTN); y += hj
    hop6(m, -w - .74, w + .74, .16 + h, .16 + h + .46, zc + .18, 4.4, DAX[1], DTN)
    for i in range(9):                                                                      # đá kê quanh chân tường
        a = g.uniform(.5, 2 * math.pi - .5); r = g.uniform(5.3, 5.6); s = g.uniform(.22, .42); i0 = len(m.v); hop6(m, -s, s, 0, s * g.uniform(.8, 1.3), s * .8, -s * .8, DAX[int(g.integers(3))], DTN); xoay_m(m, math.degrees(a) + g.uniform(-20, 20), r * math.sin(a), r * math.cos(a), i0)
    MH[k] = m; m = M(at); N = 24; RG_ = [(6.05, 3.44), (4.75, 4.12), (3.25, 4.84), (1.85, 5.46), (.85, 5.86)]; P = lambda r, i: (r * math.sin(2 * math.pi * i / N), r * math.cos(2 * math.pi * i / N)); v_ = 163.
    tien(m, [(5.7, 3.30), (6.05, 3.28), (6.07, 3.46)], NGT_, N, 120); tien(m, [(4.6, 3.86), (6.02, 3.30)], phang((70, 48, 36)), N, 120)                          # mép mái dày và mặt dưới
    for (r0, y0), (r1, y1) in zip(RG_, RG_[1:]):
        L = math.hypot(r0 - r1, y1 - y0); hp = L * .85 / U
        if v_ - hp < 1: v_ = 163.
        for i in range(N):
            T = MD[int(g.integers(3))]; ax, ay = at.patch(T); c = 24 + g.integers(0, 270); w0, w1 = 2 * math.pi * r0 / N / U / 2, 2 * math.pi * r1 / N / U / 2; a, b = P(r0, i), P(r0, i + 1); c1, d1 = P(r1, i + 1), P(r1, i); th = 2 * math.pi * (i + .5) / N; n = (math.sin(th) * .48, .88, math.cos(th) * .48)
            _quad_dinh(m, [(a[0], y0, a[1]), (b[0], y0, b[1]), (c1[0], y1, c1[1]), (d1[0], y1, d1[1])], [(ax + c - w0, ay + v_), (ax + c + w0, ay + v_), (ax + c + w1, ay + v_ - hp), (ax + c - w1, ay + v_ - hp)], [n] * 4)
        v_ -= hp
    for j in range(12):                                                                     # mười hai dây chão, đầu dây buộc một hòn đá
        th = math.radians(15 + 30 * j); si, co_ = math.sin(th), math.cos(th); q_ = [(r * si, y + .07, r * co_) for r, y in RG_]; [thanh(m, a, b, .10, .09, CHAO) for a, b in zip(q_, q_[1:])]; h_ = g.uniform(.55, .95); e = (6.12 * si, 3.44, 6.12 * co_); thanh(m, q_[0], e, .10, .09, CHAO); thanh(m, e, (e[0], 3.44 - h_, e[2]), .08, .08, CHAO); s = g.uniform(.24, .33); i0 = len(m.v)
        tien(m, [(.02, 0), (s * .9, s * .35), (s, s * .95), (s * .7, s * 1.5), (.02, s * 1.7)], DAX[j % 3], 7, 50); hop6(m, -s * 1.04, s * 1.04, s * .72, s * .84, s * 1.04, -s * 1.04, CHAO); doi_cho(m, i0, e[0], 3.44 - h_ - s * 1.55, e[2])
    tien(m, [(1.12, 5.74), (1.16, 6.02), (1.0, 6.16), (.62, 6.16), (.58, 5.98), (0, 5.96)], DTN, 14, 110); [hop6(m, -.12 + .1 * j, .12 + .1 * j, 0, 0, 0, 0, DTN) for j in ()]; MH[k + '_mai'] = m
nha_da('nha_da', 3); nha_da('nha_da_n', 8); moc('nha')

# ======================== mũi đá: bàn đặt đàn của trạm, ghế đá mòn ========================
DANC = aT_('dan'); m = M(at); g = np.random.default_rng(4)
for x, a in ((-1.62, 6), (1.62, -5)): i0 = len(m.v); hop6(m, -.42, .42, 0, .40, .62, -.62, DAX[0], DTN); hop6(m, -.36, .36, .40, .84, .56, -.56, DAX[2], DTN); xoay_m(m, a, x, 0, i0)
hop6(m, -2.36, 2.36, .82, 1.10, .84, -.84, DAX[1], DAS2); hop6(m, -2.28, 2.28, .76, .84, .76, -.76, DAX[2])
for x in (-1.35, 1.35): hop6(m, x - .1, x + .1, 1.10, 1.24, .40, -.30, GNT)
i0 = len(m.v); dun_khoi(m, DANC, .26, 0, 1.22, .42, .46, sau=True); vt = 1.22; m.v[i0:] = [np.array((p[0], vt + (p[1] - vt) * .72, p[2] - (p[1] - vt) * .62)) for p in m.v[i0:]]
for x in (-2.02, 2.02): tien(m, [(.16, 1.10), (.20, 1.18), (.12, 1.28), (0, 1.30)], DAX[2], 7, 40, x, .5)                                                     # đá chặn cho gió khỏi lật đàn
MH['ban_dan'] = m
_n = np.random.default_rng(9); _y, _x = np.mgrid[0:40, 0:40]; _r = np.hypot(_x - 19.5, (_y - 19.5) * 1.1); MON = YS(np.array((196., 182, 154)) * (1 + .13 * np.clip(1 - _r / 13, 0, 1) + .03 * np.kron(_n.standard_normal((20, 20)), np.ones((2, 2))))[..., None])      # mặt ghế nhẵn bóng ở giữa vì ngồi sáu năm
m = M(at); tien(m, [(.78, 0), (.86, .16), (.82, .46), (.70, .56)], DAX[0], 9, 110); ax, ay = at.patch(MON); q = [(math.sin(2 * math.pi * i / 9), math.cos(2 * math.pi * i / 9)) for i in range(9)]
for i in range(1, 8, 2): t = [q[0], q[i], q[i + 1], q[(i + 2) % 9]]; _quad_dinh(m, [(p[0] * .71, .555, p[1] * .71) for p in t], [(ax + 20 + p[0] * 19, ay + 20 + p[1] * 19) for p in t], [(0, 1, 0)] * 4)
MH['ghe_mon'] = m

# ======================== giá căng dây tơ ========================
m = M(at)
for e in (-1, 1): hop6(m, e * 2.8 - .15, e * 2.8 + .15, 0, 2.5, .15, -.15, GN); hop6(m, e * 2.8 - .17, e * 2.8 + .17, 0, .18, .80, -.80, GNT); hop6(m, e * 2.8 - .20, e * 2.8 + .20, 2.5, 2.66, .2, -.2, GNT); [thanh(m, (e * 2.8, 1.0, 0), (e * 2.8, .14, f * .66), .10, .12, GN) for f in (-1, 1)]
hop6(m, -2.9, 2.9, .44, .60, .08, -.08, GNN); hop6(m, -2.9, 2.9, 2.24, 2.42, .08, -.08, GNN)
for i in range(7):                                                                         # bảy sợi từ dây to tới dây nhỏ, hai đầu có trục vặn
    y = .82 + i * .21; r = .040 - .002 * i; hop6(m, -2.66, 2.66, y - r, y + r, .14 + r, .14 - r, TO, TO)
    for e in (-1, 1): hop6(m, *sorted((e * 2.62, e * 3.10)), y - .06, y + .06, .20, .08, GNT, GNS)
MH['gia_day'] = m; m = M(at); hop6(m, -1.0, 1.0, .54, .66, .42, -.42, GNN, GNS); [hop6(m, e * .8 - .08, e * .8 + .08, 0, .56, f * .28 + .08, f * .28 - .08, GN) for e in (-1, 1) for f in (-1, 1)]      # ghế thấp để cuộn tơ, giỏ kén
for x, z, h_ in ((-.62, .06, .40), (-.18, -.10, .34), (.22, .12, .40)): tien(m, [(.20, .66), (.20, .70), (.15, .71), (.17, .66 + h_ * .5), (.15, .66 + h_ - .04), (.20, .66 + h_ - .03), (.20, .66 + h_), (0, .67 + h_)], TO, 10, 50, x, z)
tien(m, [(.20, .66), (.28, .82), (.27, .90), (.22, .88)], COIV, 12, 60, .68, 0); dia(m, .24, .87, TO, 12, .68, 0); MH['ban_to'] = m
m = M(at); tien(m, [(.34, 0), (.56, .22), (.62, .60), (.50, .96), (.34, 1.08), (.40, 1.16), (.36, 1.20)], phang((160, 106, 68)), 18, 110); tien(m, [(.44, 1.18), (.46, 1.26), (0, 1.28)], GNS, 14, 60); hop6(m, -.24, .24, 1.26, 1.44, .18, -.16, DAX[1], DTN); MH['chum'] = m      # chum nước chặn nắp bằng đá

# ======================== cột dây vải, cờ đứt đôi, cờ phái Đàn ========================
def dai_mau(w, h, nen, vien, seed, che_=0, xe=0):                                           # vải bay ngang: gốc ở mép phải ảnh (cột), đuôi ở mép trái
    g = np.random.default_rng(seed); v, u = np.mgrid[0:h, 0:w]; d = w - 1 - u; k = 1 + .05 * np.round(np.sin(u * .19 + v * .35) * 2) / 2 + .025 * np.kron(g.standard_normal((h // 2 + 1, w // 2 + 1)), np.ones((2, 2)))[:h, :w]; a = np.array(nen, float) * k[..., None]; b = (v < 2) | (v >= h - 2); a[b] = (np.array(vien, float) * k[..., None])[b]; s = np.ones((h, w), bool)
    if che_: s &= u > che_ * (1 - np.abs(v - (h - 1) / 2) / (h / 2))                         # đuôi chẻ đôi
    if xe:                                                                                  # mép rách nham nhở
        r = np.interp(np.arange(h), np.arange(0, h + 4, 3), g.uniform(0, xe, len(range(0, h + 4, 3)))); s &= u > np.round(r)[:, None]; l = (u - np.round(r)[:, None]) < 3; a[l & s] *= .82
    return Image.fromarray(np.dstack([a.clip(0, 255), np.where(s, 255., 0)]).astype(np.uint8))
def vai_bay(m, im, y, z, dai, cao, n=26, bien=0.):                                          # lưới vải từ cột (x = 0) ra tây; COLOR.r tăng dần ra đuôi
    i0 = len(m.v); ax, ay = m.at.patch(im); w, h = im.size
    for i in range(n): a, b = i / n, (i + 1) / n; f = lambda t: ax + w - .5 - t * (w - 1); m.quad((-b * dai, y - cao / 2, z), (-a * dai, y - cao / 2, z), (-a * dai, y + cao / 2, z), (-b * dai, y + cao / 2, z), (f(b), ay + .3, f(a), ay + h - .3), (0, .75, .66))
    vai_rung(m, i0, lambda p: 0); m.c[i0:] = [(min(1., -p[0] / dai), bien) for p in m.v[i0:]]
VANGD, NAUD, KEMD, NAUV = (232, 172, 78), (172, 108, 48), (246, 230, 184), (164, 108, 58)
for k, ds in (('vai_a', ((VANGD, NAUD, 6.6, .74, 0, .0, 1), (KEMD, NAUV, 5.4, .60, -.95, .45, 2))), ('vai_b', ((KEMD, NAUV, 6.2, .66, 0, .3, 3), (VANGD, NAUD, 5.6, .72, -.92, .8, 4), (VANGD, NAUD, 4.2, .52, -1.7, .1, 5)))):
    m = M(at)
    for nen, vien, dai, cao, y, bien, s in ds: vai_bay(m, dai_mau(round(dai / U * .9), round(cao / U), nen, vien, s, 14), y, .02 * s, dai, cao, 26, bien)
    MH[k] = m
def cot_vai(k, h):
    m = M(at); [hop6(m, *q_) for q_ in ((-.60, .60, 0, .34, .60, -.60, DTT, DTB), (-.42, .42, .34, .62, .42, -.42, DTB, DTN), (-.13, .13, .62, h, .13, -.13, GN), (-.19, .19, h, h + .16, .19, -.19, GNT))]; tien(m, [(.05, h + .16), (.17, h + .34), (.13, h + .54), (0, h + .86)], moc_mai.NOC, 8, 40)
    for y in (h - .42, h - 1.36, h - 2.12): hop6(m, -.18, .18, y - .10, y + .10, .18, -.18, CHAO)
    MH[k] = m
cot_vai('cot_vai', 7.0)
m = M(at); hop6(m, -.52, .52, 0, .40, .52, -.52, DAX[0], DTN); hop6(m, -.11, .11, .3, 5.2, .11, -.11, GN); hop6(m, -.16, .16, 5.2, 5.34, .16, -.16, GNT); MH['cot_co_dut'] = m      # cờ Cao Tịch cắm sáu năm trước, gió xé đứt đôi
for i in range(5): a = i * 72; i0 = len(m.v); hop6(m, -.3, .3, 0, .46 + .07 * (i % 3), .26, -.26, DAX[i % 3], DTN); xoay_m(m, a + 20, .74 * math.sin(math.radians(a)), .74 * math.cos(math.radians(a)), i0)
m = M(at); vai_bay(m, dai_mau(50, 20, KEMD, NAUV, 11, 0, 16), 0, 0, 2.3, .84, 16, .2); vai_bay(m, dai_mau(34, 15, KEMD, NAUV, 12, 0, 15), -1.0, .03, 1.5, .62, 12, .75); MH['co_dut'] = m
cot_co('co_dan', CO_DAN, 5.6, .46); moc('do vat')

# ======================== cây, bụi, cỏ, đá ========================
TG1 = aC_('thong_gio'); TG2 = aC_('thong_gio2'); TG2 = TG2.crop((0, 0, TG2.width, TG2.height - 2)); TG1 = toi(TG1, (.90, .90, .84)); TG2 = toi(TG2, (1.12, 1.10, .86))
def cay_nga(k, im, R, st, tl, la, goc=.0):                                                   # cây có gốc lệch bên phải ảnh: dời cho gốc về giữa chỗ đặt
    khoi(k, im, R, st, tl, la); a = np.array(im)[..., 3] > 0; c = np.flatnonzero(a[-10:].any(0)); dx = (im.width / 2 - (c.min() + c.max()) / 2) * U * tl; m = MH[k]; m.v = [p + np.array((dx, 0, 0)) for p in m.v]
cay_nga('thong_gia', TG1, 26, 6, 1.32, .30); cay_nga('thong_gia_n', TG1, 26, 6, 1.12, .30); cay_nga('thong_lun', TG2, 24, 6, 1.30, .34); cay_nga('thong_lun_n', TG2, 24, 6, 1.0, .34)
khoi('cay_hong', aT_('cay_hong2'), 26, 5, 1.0, .34); khoi('trac_bach', aT_('trac_bach'), 22, 5, .86, .30); khoi('trac_bach_n', ImageOps.mirror(aT_('trac_bach')), 22, 5, .70, .30)
_l = toi(aT_('co_lau'), (1.02, .98, .82)); khoi('co_lau', _l, 10, 4, .66, 1.5); khoi('co_lau_n', ImageOps.mirror(_l), 10, 4, .50, 1.3); khoi('bui_cam', toi(aT_('bui_cam'), (1.12, 1.0, .72)), 12, 4, .56, .55); khoi('bui_cam_n', toi(ImageOps.mirror(aT_('bui_cam')), (1.12, 1.0, .72)), 12, 4, .44, .55)
khoi_da('da_to', [(0, 0, 1.5, 1.7), (1.7, .5, 1.0, 1.05), (-1.5, .6, .8, .8), (.6, 1.4, .6, .5)], 3); khoi_da('da_to_n', [(0, 0, 1.2, 1.25), (-1.4, .4, .9, .8), (1.0, .9, .6, .5)], 7); khoi_da('da_nho', [(0, 0, .62, .6), (.8, .25, .36, .34)], 4)
KHOM = [toi(nho_(_l, .36), (.88, .91, .74)), toi(nho_(ImageOps.mirror(_l), .30), (.82, .87, .68)), nho_(mau_lai(CAYN[1], (196, 180, 104), 150.), .8), nho_(mau_lai(CAYN[2], (182, 172, 96), 150.), .8)]; print('khom co', [t.size for t in KHOM])
def dam_co(k, cho, seed):                                                                   # nhiều khóm cỏ gộp một khối: mỗi khóm một tấm nhìn về máy quay; cho = [(x, y, z, cỡ)]
    g = np.random.default_rng(seed); m = M(at)
    for x, y, z, s in cho:
        im = KHOM[int(g.choice(4, p=(.36, .32, .16, .16)))]; tl = s * (1. if im.height > 20 else 1.) * g.uniform(.85, 1.2); w, h = im.width * U / 2 * tl, im.height * U * DOC * tl; i0 = len(m.v); ax, ay = m.at.patch(im); _quad_dinh(m, [(x - w, y - .05, z), (x + w, y - .05, z), (x + w, y + h, z - .14), (x - w, y + h, z - .14)], [(ax + .02, ay + im.height - .02), (ax + im.width - .02, ay + im.height - .02), (ax + im.width - .02, ay + .02), (ax + .02, ay + .02)], [(0, .80, .60)] * 4); vai_rung(m, i0, lambda p: min(1.3, 1.05 * max(0, p[1] - y) / 1.3), 0)
    MH[k] = m
moc('cay co')
