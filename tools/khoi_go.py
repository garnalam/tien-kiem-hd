"""Khoi dung cho lang nui tuyet (Lang Tho Mo Bac...): mai doc phu tuyet go ghe that, thanh go xien, vach nui loi lom, duong ray.
     thanh    : khoi go / sat noi 2 diem bat ky
     luoi     : luoi diem -> mat cong co phap tuyen min
     mai_tuyet: lop tuyet day nam tren mai (mat cat bat ky: hai doc, mot doc), co luong, mep tron, rem bang duoi diem
     vach_nui : vach da chay theo duong gap khuc, mat da loi lom theo anh, tren phu tuyet thoai ra sau
     duong_ray: ray + ta vet theo duong cong"""
import math
import numpy as np
from PIL import Image
from scipy import ndimage as nd
from ban_do import U, DOC, _qa, _tri, lat2, _quad_dinh


def thanh(m, A, B, w, h, tex, dau=None):
    """hop chay tu A toi B (tam o giua), w: be ngang, h: be dung. dau: anh hai dau"""
    A, B = np.asarray(A, float), np.asarray(B, float); d = B - A; L = np.linalg.norm(d); d /= L
    s = np.cross(d, (0, 1, 0)); s = np.array((1., 0, 0)) if np.linalg.norm(s) < .05 else s / np.linalg.norm(s); t = np.cross(s, d)
    for n, hn, he in ((t, h, w), (-t, h, w), (s, w, h), (-s, w, h)):
        c = n * hn / 2; e = np.cross(n, d) * he / 2; _qa(m, lat2(tex, L / U, he / U), A + c - e, B + c - e, B + c + e, A + c + e, tuple(n))
    for P, n, u in ((A, -d, s), (B, d, -s)): u = u * w / 2; v = t * h / 2; _qa(m, dau if dau is not None else lat2(tex, w / U, h / U), P - u - v, P + u - v, P + u + v, P - u + v, tuple(n))


def luoi(m, P, tex, uv, dao=False):
    """P: mang (r, c, 3); uv: (r, c, 2) theo px anh tex. Phap tuyen tinh tu luoi (huong len / ra ngoai)."""
    ax, ay = m.at.patch(tex); R, C = P.shape[:2]
    N = np.cross(np.gradient(P, axis=1), np.gradient(P, axis=0)) * (-1 if dao else 1); N /= np.linalg.norm(N, axis=2, keepdims=True) + 1e-9
    T = np.stack([ax + np.clip(uv[..., 0], .02, tex.width - .02), ay + np.clip(uv[..., 1], .02, tex.height - .02)], -1)
    for r in range(R - 1):
        for c in range(C - 1):
            q = [(r, c), (r, c + 1), (r + 1, c + 1), (r + 1, c)]; _quad_dinh(m, [P[i] for i in q], [tuple(T[i]) for i in q], [tuple(N[i]) for i in q])


BO_R, BO_D = 27.5 * U, 21 * U                                        # co mot bo rom phu tuyet trong anh mai_rom (rong, dai)


def mai_tuyet(m, xa, xb, mc, TUYET, GO, REM=None, day=.36, rng=None, o=BO_D / 4):
    """mc: duong duoi cua lop mai [(y, z)] tu diem truoc -> noc -> diem sau. Tuyet day 'day' nam tren, tung bo rom gap tang, go vien hai dau hoi.
       TUYET: anh cac bo rom (o BO_R x BO_D, cho phinh o duoi)."""
    rng = rng or np.random.default_rng(1); mc = [np.array(p, float) for p in mc]; inoc = max(range(len(mc)), key=lambda i: mc[i][0])
    ps = [mc[0]]
    for a, b in zip(mc, mc[1:]): n = max(2, round(np.linalg.norm(b - a) / o)); ps += [a + (b - a) * i / n for i in range(1, n + 1)]
    ps = np.array(ps); K = len(ps); C = max(8, round((xb - xa) / (BO_R / 5)) + 1); xs = np.linspace(xa, xb, C)
    s_ = np.concatenate(([0], np.cumsum(np.linalg.norm(np.diff(ps, axis=0), axis=1)))); kn = int(np.argmin(np.abs(ps - mc[inoc]).sum(1))); xuong = np.abs(s_ - s_[kn])   # quang duong tu noc xuong
    def on(a, b): n = nd.gaussian_filter(rng.standard_normal((K + 2, C)), (a, b)); return n / np.abs(n).max()
    on1, on2, lech = on(2.2, 4.5), on(.9, 1.1), on(1.6, 2.2) * .16
    bo = np.abs(np.sin(math.pi * (xs - xa) / BO_R)) ** .6; bien = np.minimum(1, np.minimum(np.arange(C), np.arange(C)[::-1]) / 3. + .45)
    P = np.zeros((K + 2, C, 3)); P[..., 0] = xs + lech * (np.minimum(np.arange(C), np.arange(C)[::-1]) > 0); uv = np.zeros((K + 2, C, 2)); uv[..., 0] = (xs - xa) / U
    P[0, :, 1], P[0, :, 2] = ps[0][0] - .06, ps[0][1] - .03; P[-1, :, 1], P[-1, :, 2] = ps[-1][0] - .06, ps[-1][1] + .03
    for j, (y, z) in enumerate(ps):
        mep = .7 if j in (0, K - 1) else 1.; ra = .16 * (1 if j == 0 else -1 if j == K - 1 else 0); bac = (xuong[j] / BO_D) % 1
        P[j + 1, :, 1] = y + (day * mep + .15 * bo * (.45 + .55 * bac) + .12 * bac + .13 * on1[j + 1] + .07 * on2[j + 1]) * bien; P[j + 1, :, 2] = z + ra * (.5 + .6 * bo + .5 * on2[j + 1])
        uv[j + 1, :, 1] = xuong[j] / U
    uv[0, :, 1] = xuong[0] / U + 4; uv[-1, :, 1] = xuong[-1] / U + 4
    W = round((xb - xa) / U); tex = lat2(TUYET, W, math.ceil(xuong.max() / U) + 6); luoi(m, P, tex, uv)
    for c, sd in ((0, -1), (C - 1, 1)):                                                    # hai dau: tuyet + van go vien
        for j in range(K - 1):
            a, b = P[j + 1, c], P[j + 2, c]; a0, b0 = np.array((xs[c], *ps[j])), np.array((xs[c], *ps[j + 1]))
            q = (a0, b0, b, a) if sd > 0 else (b0, a0, a, b); _qa(m, TUYET.crop((0, 0, 8, 8)), *q, (sd, 0, 0))
        for a, b in (zip(mc, mc[1:]) if GO else ()): thanh(m, (xs[c] - sd * .08, a[0] - .12, a[1]), (xs[c] - sd * .08, b[0] - .12, b[1]), .16, .3, GO)
    if REM is not None:
        y, z = ps[0]; h = REM.height * U * DOC; _qa(m, lat2(REM, W, REM.height), (xa, y + .2 - h, z + .13), (xb, y + .2 - h, z + .13), (xb, y + .2, z + .13), (xa, y + .2, z + .13), (0, 0, 1))


def vach_nui(m, ds, im, TUYET, y0=0., tl=.85, loi=1.1, nhap=.5, rng=None, sau=((.35, -1.1), (.9, -3.6), (1.6, -8.), (2.8, -15.))):
    """ds: [(x, z)] tay -> dong, mat quay ve nam. im: anh vach (mep tren la tuyet)."""
    rng = rng or np.random.default_rng(2); ds = np.array(ds, float); seg = np.linalg.norm(np.diff(ds, axis=0), axis=1); s = np.concatenate(([0], np.cumsum(seg))); L = s[-1]
    C = max(4, round(L / .55) + 1); q = np.linspace(0, L, C); X, Z = np.interp(q, s, ds[:, 0]), np.interp(q, s, ds[:, 1]); X, Z = nd.gaussian_filter1d(X, 1.2, mode='nearest'), nd.gaussian_filter1d(Z, 1.2, mode='nearest')
    X[0], Z[0], X[-1], Z[-1] = *ds[0], *ds[-1]; tx, tz = np.gradient(X), np.gradient(Z); l = np.hypot(tx, tz); nx, nz = -tz / l, tx / l
    W = math.ceil(L / (U * tl)); doi = Image.new('RGBA', (im.width * 2, im.height)); doi.paste(im, (0, 0)); doi.paste(im.transpose(Image.FLIP_LEFT_RIGHT), (im.width, 0)); tex = lat2(doi, W, im.height)
    a = np.array(tex).astype(float)[..., :3] @ np.array([.3, .59, .11]) / 255; a = nd.gaussian_filter(a, 5); a = (a - a.mean()) / (a.std() + 1e-6)
    H = im.height * U * DOC * tl; R = 15; on = nd.gaussian_filter(rng.standard_normal((R, C)), (2.2, 2.6)); on /= np.abs(on).max()
    P = np.zeros((R, C, 3)); uv = np.zeros((R, C, 2)); cao_ = nd.gaussian_filter1d(rng.standard_normal(C), 2.4); cao_ = cao_ / np.abs(cao_).max() * nhap                # dinh vach nhap nho
    for r in range(R):
        f = r / (R - 1); v = im.height * f; dx = np.clip(a[min(im.height - 1, int(v)), np.clip((q / (U * tl)).astype(int), 0, W - 1)], -1.5, 1.5) * .28 + on[r] * .9
        ra = loi * (.5 * f + dx * min(1, (1 - f) * 4 + .25) * .7); P[r, :, 0] = X + nx * ra; P[r, :, 2] = Z + nz * ra; P[r, :, 1] = y0 + (H + cao_) * (1 - f); uv[r, :, 0] = q / (U * tl); uv[r, :, 1] = v
    luoi(m, P[::-1], tex, uv[::-1])
    Q = np.zeros((len(sau) + 1, C, 3)); Q[0] = P[0]                                         # tuyet tren dinh thoai ra sau
    for i, (dy, dz) in enumerate(sau): w_ = nd.gaussian_filter1d(rng.standard_normal(C), 2.); w_ /= np.abs(w_).max(); Q[i + 1, :, 0] = X; Q[i + 1, :, 1] = P[0, :, 1].mean() + cao_ * max(0, .75 - i * .25) + dy + w_ * .6; Q[i + 1, :, 2] = Z + dz
    t2 = lat2(TUYET, 1600, 400); uq = np.stack(np.meshgrid(np.linspace(0, 1599, C), np.linspace(390, 5, len(sau) + 1)), -1); luoi(m, Q, t2, uq)
    return H


def cong_muot(ds, buoc=.3):
    """duong cong Catmull-Rom qua cac diem (x, z), chia deu"""
    p = [np.array(d, float) for d in ds]; p = [2 * p[0] - p[1]] + p + [2 * p[-1] - p[-2]]; o = []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):
        for t in np.linspace(0, 1, 24, endpoint=False): o.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    o.append(p[-2]); o = np.array(o); s = np.concatenate(([0], np.cumsum(np.linalg.norm(np.diff(o, axis=0), axis=1)))); q = np.linspace(0, s[-1], max(2, round(s[-1] / buoc) + 1))
    return np.stack([np.interp(q, s, o[:, 0]), np.interp(q, s, o[:, 1])], -1)


def duong_ray(m, ds, GO, SAT, kho=1.15, buoc=.62):
    D = cong_muot(ds, .31); t = np.gradient(D, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True); n = np.stack([-t[:, 1], t[:, 0]], -1)
    for i in range(0, len(D), max(1, round(buoc / .31))):
        a, b = D[i] - n[i] * (kho / 2 + .32), D[i] + n[i] * (kho / 2 + .32); thanh(m, (a[0], .05, a[1]), (b[0], .05, b[1]), .26, .1, GO)
    for e in (-1, 1):
        R = D + n * e * kho / 2
        for a, b in zip(R, R[1:]): d = (b - a) * .04; thanh(m, (a[0] - d[0], .16, a[1] - d[1]), (b[0] + d[0], .16, b[1] + d[1]), .12, .14, SAT)
