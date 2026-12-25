"""Do nghe thu hai cho vung Moc, tach tu tools/moc_hoa_vien.py (user duyet 'Dat' 20/12/2026): mai ngoc cong bon phia rong sau tuy y,
   cot / san / rao go cua cung, be canh cong 3D, vien tan la, ong than tre, bo dong co la. Hoa Vien Cung van dung ban rieng cua no.
   Dung:  from moc_mai import *   (keo theo ca moc_chung)"""
from moc_chung import *
import moc_chung
from ban_do import _qa, _quad_dinh
AI2 = G + '/gen_ai/ban_do/moc/dai_tuyen_nguoi/ai/'; AI3 = G + '/gen_ai/ban_do/moc/hoa_vien_cung/ai/'
a2 = lambda k: anh(k, AI2); a3 = lambda k: anh(k, AI3)

def vong(q, n=10):                                                               # noi muot qua cac diem, vong kin
    o = []; k = len(q)
    for i in range(k):
        a, b, c_, e = (np.array(q[j % k], float) for j in (i - 1, i, i + 1, i + 2))
        for t in np.linspace(0, 1, n, endpoint=False): o.append(.5 * (2 * b + (c_ - a) * t + (2 * a - 5 * b + 4 * c_ - e) * t * t + (3 * b - a - 3 * c_ + e) * t ** 3))
    return np.array(o)
def chia(q, buoc, kin=True):                                                     # chia deu theo do dai
    q = np.vstack([q, q[:1]]) if kin else np.array(q, float); s = np.concatenate(([0], np.cumsum(np.hypot(*np.diff(q, axis=0).T)))); n = max(2, round(s[-1] / buoc)); t = np.linspace(0, s[-1], n + 1)
    return np.stack([np.interp(t, s, q[:, 0]), np.interp(t, s, q[:, 1])], -1)
def nau(im, k=1.):                                                               # go do sam cua anh cua -> nau am cung tong cung; giu o giay sang
    a = np.array(im.convert('RGBA')).astype(float); L = lum(a); vang = (a[..., 0] > 170) & (a[..., 1] > 140); r_ = np.dstack([L * 1.75 + 8, L * 1.18 + 2, L * .80 + 4]) * k
    a[..., :3] = np.where(vang[..., None], a[..., :3] * np.array([1.04, .93, 1.25]), r_); return Image.fromarray(a.clip(0, 255).astype(np.uint8))
LC = toi(a2('lan_can'), (1.5, 1.45, 1.2)); DG_ = a2('den_go')
NGT = MC.crop((96, 30, 156, 66)); _a = np.array(NGT).astype(float)
for i in range(36): _a[i, :, :3] *= (.80, 1.0, 1.10, 1.04, 1.0, .97, .94, .9, .86)[i % 9]
_a[..., :3] *= np.array([.80, 1.02, 1.12]); NGT = Image.fromarray(_a.clip(0, 255).astype(np.uint8)); NGT = Image.fromarray(np.concatenate([np.array(NGT), np.array(ImageOps.mirror(NGT))], 1))
NOC = toi(MC.crop((84, 13, 228, 21)), (1.28, 1.22, 1.06)); NOC_N = NOC.rotate(90, expand=True)
DA_S = toi(DA_T, (1.16, 1.14, 1.14), .25); DA_G = toi(DA_K, (1.0, 1.0, 1.04), .3); DA_O = toi(DA_G, (.62, .60, .64)); DA_X = [toi(DA_G.crop((x, 2, x + 60, 32)), (k_, k_, k_)) for x, k_ in ((4, .94), (70, 1.06), (150, 1.), (220, 1.12))]
def mat_dung(m, im, x0, x1, y0, y1, z, n=(0, 0, 1)): _qa(m, im, (x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), n)

# ======================== mai ngoc co the lam rong sau tuy y ========================
def mai_lon(m, xa, xb, zc, hz, ye, RH, hoi=(2.4, 2.4), cong=.95, cat_=1., kt=1.25, sung=True):
    """mai ngoi cong bon phia. ye: cao do diem giua; RH: cao noc; hoi: do thu vao cua hai dau; cat_ < 1: chi lam tang duoi (mai hien) toi ty le do."""
    f = lambda s: .58 * s + .42 * s * s; S = np.linspace(0, cat_, 9 if cat_ == 1 else 6); w = xb - xa; nx = max(8, round(w / .75)); u_ = np.linspace(0, 1, nx + 1); doc = math.hypot(hz, RH) / U / kt
    def diem(s, t): x0, x1 = xa + hoi[0] * min(1, s / .7), xb - hoi[1] * min(1, s / .7); return x0 + (x1 - x0) * t
    def vuot(x): return cong * (max(0, (xa + 2.8 - x) / 2.8) ** 2 * (hoi[0] > 0) + max(0, (x - xb + 2.8) / 2.8) ** 2 * (hoi[1] > 0))
    tex = lat2(NGT, w / U / kt + 2, doc + 2); P = np.zeros((len(S), nx + 1, 3)); uv = np.zeros((len(S), nx + 1, 2))
    for i, s in enumerate(S):
        for j, t in enumerate(u_): x = diem(s, t); P[i, j] = (x, ye + RH * f(s) + vuot(xa + w * t) * (1 - s) ** 2.4, hz * (1 - s)); uv[i, j] = ((x - xa) / U / kt, tex.height - 1 - s * doc)
    Q = P.copy(); Q[..., 2] += zc; luoi(m, Q, tex, uv); Q = P[:, ::-1].copy(); Q[..., 2] = zc - Q[..., 2]; luoi(m, Q, tex, uv[:, ::-1])
    for j, sd, h_ in ((0, -1, hoi[0]), (-1, 1, hoi[1])):                          # hai hoi
        nz = max(6, round(2 * hz / .8)); R = np.zeros((len(S), nz + 1, 3)); ur = np.zeros((len(S), nz + 1, 2)); tr = lat2(NGT, 2 * hz / U / kt + 2, doc + 2)
        for i, s in enumerate(S):
            e = P[i, j]
            for c_, t in enumerate(np.linspace(-1, 1, nz + 1)): z_ = e[2] * t * -sd; R[i, c_] = (e[0], ye + RH * f(s) + cong * (h_ > 0) * max(0, (abs(t) - .55) / .45) ** 2 * (1 - s) ** 2.4, zc + z_); ur[i, c_] = ((z_ + hz) / U / kt, tr.height - 1 - s * doc)
        luoi(m, R, tr, ur)
    for lop, (tex_, y0, y1, ra) in enumerate(((GO_T, -.40, -.12, -.10), (GO_X, -.20, -.02, .0), (DONG, -.04, .07, .05))):                     # diem mai: hai lop go, vien vang
        for a, b in zip(P[0], P[0][1:]):
            t_ = lat2(tex_, (b[0] - a[0]) / U, max(2, (y1 - y0) / U))
            for s2 in (1, -1): A, B = (a, b) if s2 > 0 else (b, a); _qa(m, t_, (A[0], A[1] + y0, zc + s2 * (A[2] + ra)), (B[0], B[1] + y0, zc + s2 * (B[2] + ra)), (B[0], B[1] + y1, zc + s2 * (B[2] + ra)), (A[0], A[1] + y1, zc + s2 * (A[2] + ra)), (0, 0, s2))
        for j, sd in ((0, -1), (-1, 1)):
            for z0, z1 in zip(np.linspace(-hz, hz, 9), np.linspace(-hz, hz, 9)[1:]):
                yv = lambda z: ye + cong * (hoi[j] > 0) * max(0, (abs(z / hz) - .55) / .45) ** 2; A, B = (z0, z1) if sd < 0 else (z1, z0); x = P[0, j, 0] + sd * ra; _qa(m, lat2(tex_, (z1 - z0) / U, max(2, (y1 - y0) / U)), (x, yv(A) + y0, zc + A), (x, yv(B) + y0, zc + B), (x, yv(B) + y1, zc + B), (x, yv(A) + y1, zc + A), (sd, 0, 0))
    for j, sd, h_ in ((0, -1, hoi[0]), (-1, 1, hoi[1])):                          # song hoi + dau dao
        if not h_: continue
        for s2 in (1, -1):
            E = [(P[i, j, 0], P[i, j, 1] + .10, zc + s2 * P[i, j, 2]) for i in range(len(S))][::-1]; e = E[-1]; E += [(e[0] + sd * .42, e[1] + .34, e[2] + s2 * .34), (e[0] + sd * .66, e[1] + .86, e[2] + s2 * .5)]
            ong(m, E, [.17] * (len(E) - 2) + [.14, .05], NOC_N, 6)
    if cat_ == 1:
        a, b = P[-1, 0], P[-1, -1]; hop6(m, a[0] - .1, b[0] + .1, a[1] - .1, a[1] + .34, zc + .2, zc - .2, NOC); hop6(m, a[0] - .16, b[0] + .16, a[1] + .34, a[1] + .44, zc + .25, zc - .25, DONG)
        if sung:
            for p, sd, h_ in ((a, -1, hoi[0]), (b, 1, hoi[1])):
                if h_: ong(m, [(p[0] - sd * .5, p[1] + .2, zc), (p[0] + sd * .1, p[1] + .35, zc), (p[0] + sd * .5, p[1] + .8, zc), (p[0] + sd * .42, p[1] + 1.35, zc)], [.22, .24, .17, .05], NOC_N, 7)
    return P[-1, 0, 1]
def cot(m, x, z, y0, y1, r=.2): hop6(m, x - r, x + r, y0, y1, z + r, z - r, GO_S); hop6(m, x - r - .1, x + r + .1, y0, y0 + .3, z + r + .1, z - r - .1, DA_S); hop6(m, x - r - .05, x + r + .05, y1 - .8, y1 - .66, z + r + .05, z - r - .05, DONG)
def cong3(ds, n=10):
    p = [np.array(d, float) for d in ds]; p = [2 * p[0] - p[1]] + p + [2 * p[-1] - p[-2]]; o = []
    for a, b, c_, d in zip(p, p[1:], p[2:], p[3:]):
        for t in np.linspace(0, 1, n, endpoint=False): o.append(.5 * (2 * b + (c_ - a) * t + (2 * a - 5 * b + 4 * c_ - d) * t * t + (3 * b - a - 3 * c_ + d) * t ** 3))
    return np.array(o + [p[-2]])
def vien_la(im, sau_=9):                                                          # day cum la bi cat phang -> vien go ghe theo chum la
    a = np.array(im); H, W = a.shape[:2]; x = np.arange(W); r_ = np.random.default_rng(W)
    cat__ = H - 2 - sau_ * np.abs(np.sin(x * .21 + 1.1 * np.sin(x * .07))) - H * .34 * np.abs(2 * x / W - 1) ** 2.4; cat__ = np.repeat(cat__[::2], 2)[:W]
    a[np.arange(H)[:, None] > cat__[None, :], 3] = 0; return Image.fromarray(a)
CL = vien_la(CL); moc_chung.CL = CL
