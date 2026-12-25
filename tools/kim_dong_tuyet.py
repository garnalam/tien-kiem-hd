"""Bản đồ Kim 11 - Đồng Tuyết Trắng, MAP CÓ QUÁI (ảnh chốt gen_ai/ban_do/kim/y_tuong/dong_tuyet_trang_chot_moi.png,
   bố cục duyệt 23/12/2026: gen_ai/ban_do/kim/dong_tuyet/ban_phac_bo_cuc.png).
   py -X utf8 tools/kim_dong_tuyet.py <thu-muc-project>   ->  canh/kim/dong_tuyet/     (GIU_NEN=1: khỏi vẽ lại mặt đất)
   Bắc: cổng nam Đài Tuyển Người. Tây: Tuyết Lĩnh, nam: Doanh Trại (chưa có, khóa). Bãi sói phía tây nam, bãi khe nứt phía đông (quỷ nhỏ nhảy từ khe lên).
   Khe nứt là lỗ thật: nền khoét (nen_ke.gdshader), bên dưới xếp nhiều lớp vách tối dần, đáy sáng tím (canh/khong_khi/day_khe.gdshader)."""
from tho_chung import *
from ban_do import _qa, _quad_dinh, Atlas
import moc_chung, time
T0 = time.time(); moc = lambda t: print(f'{time.time() - T0:5.1f}s', t, flush=True)
KIM = G + '/gen_ai/ban_do/kim/'; AID = KIM + 'dong_tuyet/ai/'; aD = lambda k, d=AID: Image.open(d + k + '.png').convert('RGBA'); cat_ = lambda t: t.crop(t.getbbox())
OUT = G + '/canh/kim/dong_tuyet/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/kim/dong_tuyet/'
rng = np.random.default_rng(1111); moc_chung.rng = rng; at = Atlas(4096); atk = Atlas(4096)
W0, D0 = 148., 98.; ZO = 5.                                                              # nền rộng hơn phần đi được (x -54..54, z -44..42) để mép map không hụt; tâm nền z = 5
NAM = [(0, -46), (0, -30), (.4, -20), (-1, -8), (-1.6, 6), (-1, 22), (0, 34), (0, 56)]; TAY = [(-1, -8), (-14, -7.4), (-28, -10), (-40, -15), (-56, -16), (-76, -16)]
nac = lambda v, n=5: np.round(np.clip(v, 0, 1) * n) / n
NAMC, TAYC = [cong_muot(d, .8) for d in (NAM, TAY)]
def _gay(a, b, g, lech, n=3):                                                               # đường gãy khúc răng cưa giữa hai điểm
    P = [np.array(a, float), np.array(b, float)]
    for _ in range(n):
        Q = [P[0]]
        for p, q in zip(P, P[1:]): d = q - p; L = np.hypot(*d); Q += [p + d * g.uniform(.38, .62) + np.array((-d[1], d[0])) / L * g.uniform(-lech, lech) * L, q]
        P = Q; lech *= .92
    return P
def _khe(c, A, B, w, seed, so=9):                                                          # một khe lớn + nhánh nứt toả hai bên, nhánh lại đẻ nhánh con
    g = np.random.default_rng(seed); G0 = _gay(A, B, g, .30, 4); N = [(w, G0)]; d0 = np.subtract(B, A); goc0 = math.atan2(d0[1], d0[0])
    for i in range(so):
        k = int((.10 + .80 * (i + g.uniform(.2, .8)) / so) * (len(G0) - 1)); p = G0[k]; giua = math.sin(k / (len(G0) - 1) * math.pi); go = goc0 + (1 if i % 2 else -1) * g.uniform(.65, 1.25); L = g.uniform(3.0, 5.2) * (.55 + .45 * giua); q = p + np.array((math.cos(go), math.sin(go) * .85)) * L; Pn = _gay(p, q, g, .27, 3); N.append((.24 + .30 * giua * g.uniform(.7, 1.1), Pn))
        for _ in range(2): j = int(g.integers(2, 6)); gg = go + g.choice((-1, 1)) * g.uniform(.5, .9); N.append((.13, _gay(Pn[j], Pn[j] + np.array((math.cos(gg), math.sin(gg) * .85)) * g.uniform(.7, 1.5), g, .22, 2)))
    return dict(c=c, nhanh=N, A=A, B=B)
KHE = [_khe((20.6, 1.4), (-5.0, -3.0), (5.0, 2.0), 1.12, 5), _khe((37.2, 5.8), (4.8, -2.6), (-4.8, 1.9), 1.05, 8), _khe((27.4, 13.6), (-4.6, 2.3), (4.4, -2.2), 1.0, 14)]
VET = [([(3.6, -27.4), (4.6, -25.4), (6.0, -23.2)], .42, .14, 1), ([(13.0, -24.6), (17.6, -21.0), (20.6, -13.6), (17.0, -7.0), (15.6, -1.8)], .46, .15, 1), ([(-29., 12.), (-25.6, 7.0), (-22.0, 1.4), (-20.6, -6), (-19.4, -14), (-20.4, -22), (-19.2, -27.6)], .40, .12, 0), ([(-26., 13.), (-19.4, 10.8), (-13.0, 14.4), (-6.0, 17.0)], .40, .12, 0), ([(-33.6, 24.), (-28.6, 26.6), (-20.6, 26.2), (-12.0, 25.4), (-6.0, 27.4)], .40, .12, 0)]
GO = [(-33., -25.4, 12.5, 4.0, 1.15), (32.5, -24.6, 13.5, 4.6, 1.3), (24.0, 26.6, 10.5, 3.8, .95), (-13.4, 9.4, 5.4, 2.4, .62)]      # gò tuyết thoải, đi lên được: x, z, bán kính, cao

# ======================== khe nứt: dương = trong lỗ ========================
def khe_f(X, Z, k, lon=0):                                                                   # lon=1: chỉ khe chính (quầng tím quanh miệng)
    g = np.random.default_rng(40 + k); n = nd.gaussian_filter(g.standard_normal((X.shape[0] // 3 + 2, X.shape[1] // 3 + 2)), 1.0); n = np.kron(n / n.std(), np.ones((3, 3)))[:X.shape[0], :X.shape[1]]; f = np.full(X.shape, -9.); cx, cz = KHE[k]['c']
    for w, ps in KHE[k]['nhanh'][:1 if lon else None]:
        ps = np.array(ps, float); L = np.concatenate(([0], np.cumsum(np.hypot(*np.diff(ps, axis=0).T)))); goc = w == max(q[0] for q in KHE[k]['nhanh'])
        for (a, b), (la, lb) in zip(zip(ps, ps[1:]), zip(L, L[1:])):
            d = b - a; t = np.clip(((X - cx - a[0]) * d[0] + (Z - cz - a[1]) * d[1]) / (d @ d), 0, 1); u = (la + (lb - la) * t) / L[-1]; rong = w * (np.sin(np.clip(u, .02, .98) * math.pi) ** .8 if goc else (1 - u) ** .9); f = np.maximum(f, rong / 2 + .07 * n * np.minimum(.6, rong) - np.hypot(X - cx - a[0] - d[0] * t, (Z - cz - a[1] - d[1] * t)))
    return f

# ======================== mặt đất ========================
def st(X, Z, ds):                                                                          # toạ độ dọc đường s và lệch ngang t
    D = np.full(X.shape, 99., np.float32); S_ = np.zeros(X.shape, np.float32); T_ = np.zeros(X.shape, np.float32); s0 = 0.
    for (a, b), (c, e) in zip(ds, ds[1:]):
        vx, vz = c - a, e - b; L = math.hypot(vx, vz); m_ = (np.abs(X - (a + c) / 2) < 9) & (np.abs(Z - (b + e) / 2) < 9); xx, zz = X[m_] - a, Z[m_] - b; t = np.clip((xx * vx + zz * vz) / L / L, 0, 1); d = np.hypot(xx - t * vx, zz - t * vz); tot = d < D[m_]; i = np.where(m_); i = (i[0][tot], i[1][tot]); D[i] = d[tot]; S_[i] = s0 + t[tot] * L; T_[i] = ((xx * vz - zz * vx) / L)[tot]; s0 += L
    return D, S_, T_
def f0(X, Z):
    sh = X.shape; r = np.random.default_rng(7); on_ = lambda sg, c=4: (lambda n: np.kron(n / n.std(), np.ones((c, c)))[:sh[0], :sh[1]])(nd.gaussian_filter(r.standard_normal((sh[0] // c + 1, sh[1] // c + 1)), sg)).astype(np.float32)
    hat = np.kron(r.random((sh[0] // 2 + 1, sh[1] // 2 + 1)), np.ones((2, 2)))[:sh[0], :sh[1]].astype(np.float32); n0, n1, n2 = on_((9, 34)), on_((3.4, 13)), on_((1.2, 4))
    k = n0 * .72 + n1 * .44 + n2 * .16                                                      # sống tuyết gió thổi: dải dài theo chiều gió, mặt sáng và lưng xanh
    for x, z, p, q, h in GO: d = np.hypot((X - x) / p, (Z - z) / q); k += np.where(d < 1.15, .9 * np.clip((z - Z) / q + .15, -1, 1) * np.exp(-(d / .95) ** 6), 0)
    k += (hat - .5) * .34; TONG = np.array([(182, 188, 224), (196, 200, 230), (211, 212, 234), (223, 221, 237), (232, 228, 239), (240, 235, 241)], np.float32); NG = (-1.35, -.75, -.15, .50, 1.35); a = TONG[np.digitize(k, NG)]
    a[(hat > .9965)] = (252, 250, 252)
    for ds, w, sd in ((TAYC, 2.8, 5), (NAMC, 3.2, 6)):                                        # đường đá liền một mạch dưới lớp tuyết mỏng đã nện, hai bờ tuyết gạt
        D, S_, T_ = st(X, Z, ds); g = np.random.default_rng(sd); mep = D + .22 * n2 + .12 * n1; co_ = D < w + 2; hg = np.floor(S_ / .92).astype(int); lech = g.random(400)[hg % 400]; vr = 1.28; o_ = np.floor((T_ + 20) / vr + lech * .8 + (hg % 2) * .5).astype(int); u = (T_ + 20) / vr + lech * .8 + (hg % 2) * .5 - o_; v = S_ / .92 - hg
        sac = g.random(1013)[(hg * 37 + o_ * 101) % 1013]; da_ = np.array((176, 170, 196), np.float32) * (.93 + .13 * np.round(sac * 4) / 4)[..., None]; da_ *= (1 + .03 * np.round(n2 * 1.5))[..., None]; khe_ = (u < .036) | (v < .05); da_[khe_] = (134, 130, 164); sg = ~khe_ & ((u < .075) | (v < .10)); da_[sg] *= 1.07
        if ds is NAMC: tp = Z < -31.0 + .10 * n2; da_[tp] = da_[tp] * np.array((.60, .69, .80), np.float32)                          # trong cổng: đá xanh của Đài Tuyển Người, gần như quét sạch tuyết
        phu = nac(.46 + .15 * n1 + .10 * n2 + .55 * np.clip((mep - w + 1.35) / 1.2, 0, 1) - .16 * np.exp(-((np.abs(T_) - .85) / .34) ** 2), 6); phu = np.where(khe_, phu * .72, phu); nen_ = np.array((226, 221, 236), np.float32); duong = da_ * (1 - phu[..., None]) + nen_ * phu[..., None]
        duong = np.where((Z < -31.0 + .10 * n2)[..., None], da_ * .86 + nen_ * .14 * (phu > .5)[..., None] + da_ * .14 * (phu <= .5)[..., None], duong) if ds is NAMC else duong; trong = mep < w; a[trong & co_] = duong[trong & co_]; bo = (mep >= w) & (mep < w + .55); tb = (mep - w) / .55; a[bo] = np.where((tb < .42)[..., None], np.array((188, 192, 226), np.float32), np.where((tb < .72)[..., None], np.array((246, 241, 245), np.float32), np.array((234, 230, 241), np.float32)))[bo]
    xam_ = lambda a, k, c=(168, 174, 214): a * (1 - k[..., None]) + np.array(c, np.float32) * k[..., None]; a = xam_(a, .55 * nac(np.clip((-29.2 - Z + .25 * n1) / 1.6, 0, 1), 5) * (np.abs(X) > 3.2))            # chân tường thành khuất nắng
    for ds, buoc, rg, kieu in VET:                                                          # vết chân in trên tuyết: người từ cổng ra, sói từ ổ xuống sát tường thành
        q = np.array(cong_muot(ds, .3)); L = np.concatenate(([0], np.cumsum(np.hypot(*np.diff(q, axis=0).T))))
        for i, s_ in enumerate(np.arange(.5, L[-1], buoc)):
            x, z = np.interp(s_, L, q[:, 0]), np.interp(s_, L, q[:, 1]); j = min(np.searchsorted(L, s_), len(q) - 1); t = (q[j] - q[j - 1]) / np.hypot(*(q[j] - q[j - 1])); e = (1 if i % 2 else -1) * rg; cx, cz = x - t[1] * e, z + t[0] * e
            if min(float(gan_duong(np.array([[cx]]), np.array([[cz]]), NAMC)[0, 0]), float(gan_duong(np.array([[cx]]), np.array([[cz]]), TAYC)[0, 0])) < 3.7: continue
            r0, c0 = round((cz - ZO + D0 / 2) / U), round((cx + W0 / 2) / U); w_ = np.s_[r0 - 8:r0 + 8, c0 - 8:c0 + 8]; dx, dz = X[w_] - cx, Z[w_] - cz; u, v = dx * t[0] + dz * t[1], -dx * t[1] + dz * t[0]
            lun = (u / .17) ** 2 + (v / .10) ** 2 < 1 if kieu else ((u + .06) / .10) ** 2 + (v / .10) ** 2 < 1
            if not kieu:
                for a_, b_ in ((.08, -.10), (.12, 0), (.08, .10)): lun |= (u - a_) ** 2 + (v - b_) ** 2 < .052 ** 2
            b = a[w_]; m2 = np.roll(lun, 1, 0) & ~lun; b[lun] = (176, 182, 220); b[m2] = (248, 244, 250); a[w_] = b
    al = np.full(sh, 255, np.uint8)
    for i in range(3):
        cx, cz = KHE[i]['c']; m_ = np.s_[max(0, round((cz - ZO + D0 / 2 - 5.2) / U)):round((cz - ZO + D0 / 2 + 5.2) / U), round((cx + W0 / 2 - 7) / U):round((cx + W0 / 2 + 7) / U)]; f = khe_f(X[m_], Z[m_], i); b = a[m_]
        fl = khe_f(X[m_], Z[m_], i, 1); t = nac((fl + 1.1) / 1.6, 7) * (f < 0); b *= 1 - t[..., None] * np.array((.24, .29, .10)); v = f > -.13; b[v] = b[v] * .42 + np.array((112, 96, 160)) * .58; v = f > -.05; b[v] = (72, 56, 112); s = (f > -.24) & (f <= -.13) & (np.roll(f, -3, 0) < f); b[s] = (250, 244, 252); a[m_] = b; al[m_] = np.where(f > 0, 0, 255)
    x_ = np.clip((np.abs(X) - 48) / 6, 0, 1) + np.clip((Z - 37) / 5, 0, 1) * np.clip((np.abs(X) - 4) / 7, 0, 1); a = xam_(a, .40 * np.clip(x_ + .06 * n1 * (x_ > 0), 0, 1)); return np.dstack([a.clip(0, 255), al]).astype(np.uint8)
_raw = os.path.join(os.environ.get('DEM', ''), 'dt_nen.npy')
if os.environ.get('GIU_NEN') and os.path.exists(OUT + 'nen.png'): pass
else: yy, xx = np.mgrid[0:round(D0 / U), 0:round(W0 / U)]; Image.fromarray(f0(((xx + .5) * U - W0 / 2).astype(np.float32), ((yy + .5) * U - D0 / 2 + ZO).astype(np.float32))).save(OUT + 'nen.png'); del yy, xx
moc('nen'); NEN = Image.open(OUT + 'nen.png').convert('RGBA')
class _A1: n = 1.
m = M(_A1); uv0 = lambda x, z: ((x + W0 / 2) / W0, (z - ZO + D0 / 2) / D0); X0, X1, Z0, Z1 = -74, 74, -44, 54; _quad_dinh(m, [(X0, 0, Z1), (X1, 0, Z1), (X1, 0, Z0), (X0, 0, Z0)], [uv0(*p) for p in ((X0, Z1), (X1, Z1), (X1, Z0), (X0, Z0))], [(0, 1, 0)] * 4)
for x, z, p, q, h in GO:                                                                    # gò: lưới nổi trên nền, cùng ảnh nền nên liền mặt tuyết
    n = 26; k = 12; P_ = lambda i, j: (x + (i / n * 2 - 1) * p, z + (j / k * 2 - 1) * q); H_ = lambda a, b: h * max(0., 1 - ((a - x) / p) ** 2 - ((b - z) / q) ** 2) ** 1.5
    def N_g(a, b): e = .15; v = np.array((H_(a - e, b) - H_(a + e, b), 2 * e, H_(a, b - e) - H_(a, b + e))); return tuple(v / np.linalg.norm(v))
    for i in range(n):
        for j in range(k):
            c = [P_(i, j + 1), P_(i + 1, j + 1), P_(i + 1, j), P_(i, j)]
            if max(H_(*t) for t in c) > 0: _quad_dinh(m, [(a, H_(a, b) + .012, b) for a, b in c], [uv0(*t) for t in c], [N_g(*t) for t in c])
MH['mat_san'] = m
m = M(atk); LOPK = ((-.10, 0, (66, 54, 98)), (-.28, .04, (48, 37, 80)), (-.52, .08, (34, 25, 63)), (-.82, .12, (26, 17, 54)), (-1.18, .17, (28, 15, 60)), (-1.62, .23, (44, 22, 88)))      # vách trong khe: từng lớp đá lùi dần
for i in range(3):
    cx, cz = KHE[i]['c']; h_, w_ = 252, 336; v, u = np.mgrid[0:h_, 0:w_]; X_, Z_ = cx - 7 + (u + .5) * U, cz - 5.25 + (v + .5) * U; f = khe_f(X_.astype(np.float32), Z_.astype(np.float32), i); g = np.random.default_rng(i)
    for y, e, c in LOPK: n = np.kron(g.random((h_ // 2, w_ // 2)), np.ones((2, 2))); al = (f < e + .05 * n) & (f > -.5); t = np.array(c, float) * (1 + .22 * (n > .8) - .16 * (n < .2))[..., None]; _qa(m, Image.fromarray(np.dstack([t.clip(0, 255), al * 255.]).astype(np.uint8)), (cx - 7, y, cz + 5.25), (cx + 7, y, cz + 5.25), (cx + 7, y, cz - 5.25), (cx - 7, y, cz - 5.25), (0, 1, 0))
MH['khe_vach'] = m; moc('khe')
here = os.path.dirname(os.path.abspath(__file__)); chay = lambda t: exec(open(os.path.join(here, t), encoding='utf8').read(), globals())
chay('kim_dong_tuyet_do.py'); chay('kim_dong_tuyet_dat.py')
