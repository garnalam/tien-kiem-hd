"""Khuon dung KHOI THAT dung chung cho moi map (user 19/12/2026: 'nhin lai map Trung Chau, bat chuoc cach lam').
   Rut tu cach Cho Dong / Pho Tay lam nha: nha dung rieng, xoay ~20 do nhin vao san, thay mat tien + hong + mai;
   mai cong lom co be day; do vat co be day that.
     dun_khoi : dun anh pixel thanh khoi day (gia, rao, long den, co, dau dao) - co mat tren va hai canh
     hop6     : khoi hop du mat tren
     mai_khoi : mai that 4 phia tu MOT anh mai nhin thang (mat truoc = anh, cong lom; hai hong + mat sau lop ngoi)
     nha_mo   : nha mo mat tien (xuong ren, quan, sap lon): nen da, cot, xa, vach hong, vach sau, long nha sau that"""
import math
import numpy as np
from PIL import Image
from ban_do import U, DOC, _qa, _tri, lat2, _nm, _quad_dinh

CS, SN = .839, .545                                              # chieu dung / chieu sau len man hinh


def _dai_chay(d):
    """mang bool 1 chieu -> cac doan lien tiep (a, b)"""
    e = np.flatnonzero(np.diff(np.concatenate(([0], d.astype(int), [0])))); return list(zip(e[::2], e[1::2]))


def dun_khoi(m, im, day=.3, x=0., y=0., z=0., tl=1., sau=False):
    """dun anh thanh khoi day 'day' ra phia sau mat z; chan anh o y, giua theo x. Mau canh lay tu pixel mep."""
    im = im.convert('RGBA'); a = np.array(im); a[a[..., 3] < 128] = 0; H, W = a.shape[:2]; s = a[..., 3] > 0
    ax, ay = m.at.patch(Image.fromarray(a)); X = lambda c: x + (c - W / 2) * U * tl; Y = lambda r: y + (H - r) * U * DOC * tl; zs = z - day
    m.quad((X(0), Y(H), z), (X(W), Y(H), z), (X(W), Y(0), z), (X(0), Y(0), z), (ax + .02, ay + .02, ax + W - .02, ay + H - .02), (0, 0, 1))
    if sau: m.quad((X(0), Y(H), zs), (X(W), Y(H), zs), (X(W), Y(0), zs), (X(0), Y(0), zs), (ax + .02, ay + .02, ax + W - .02, ay + H - .02), (0, 0, -1))
    p = np.pad(s, 1)
    for r in range(H):
        for c0, c1 in _dai_chay(s[r] & ~p[r, 1:-1]):             # mat tren
            m.quad((X(c0), Y(r), z), (X(c1), Y(r), z), (X(c1), Y(r), zs), (X(c0), Y(r), zs), (ax + c0 + .02, ay + r + .3, ax + c1 - .02, ay + r + .7), (0, 1, 0))
    for c in range(W):
        for sd, ke in ((-1, p[1:-1, c]), (1, p[1:-1, c + 2])):   # hai canh
            for r0, r1 in _dai_chay(s[:, c] & ~ke):
                xx = X(c if sd < 0 else c + 1)
                m.quad((xx, Y(r1), z), (xx, Y(r1), zs), (xx, Y(r0), zs), (xx, Y(r0), z), (ax + c + .3, ay + r0 + .02, ax + c + .7, ay + r1 - .02), (sd, 0, 0))


def hop6(m, x0, x1, y0, y1, z0, z1, mat, tren=None, hong=None):
    """hop: z0 mat truoc, z1 mat sau (z1 < z0); tren = anh mat tren"""
    hong = hong or mat; h = max(1, (y1 - y0) * CS / U)
    _qa(m, lat2(mat, (x1 - x0) / U, h), (x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0), (0, 0, 1))
    _qa(m, lat2(mat, (x1 - x0) / U, h), (x1, y0, z1), (x0, y0, z1), (x0, y1, z1), (x1, y1, z1), (0, 0, -1))
    t = lat2(hong, (z0 - z1) / U, h)
    _qa(m, t, (x1, y0, z0), (x1, y0, z1), (x1, y1, z1), (x1, y1, z0), (1, 0, 0)); _qa(m, t, (x0, y0, z1), (x0, y0, z0), (x0, y1, z0), (x0, y1, z1), (-1, 0, 0))
    _qa(m, lat2(tren or mat, (x1 - x0) / U, max(1, (z0 - z1) / U)), (x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1), (0, 1, 0))


def mai_khoi(m, im, r_noc, r_diem, vien, ye, zc, hz, NGOI, GO, x=0., day_noc=.34, day_diem=.16, tl=1.):
    """mai that tu 1 anh mai nhin thang.
       r_noc / r_diem: hang anh cua duong noc va cua mep diem mai; vien: [(hang, cot trai)] song mai tu noc xuong diem (khong tinh dau dao cong len);
       ye: cao do mep diem; zc: tam nha theo z; hz: nua be sau mai (tinh ca phan che ra). Tra ve (cao noc, cao do tai moi s)."""
    im = im.convert('RGBA'); W, H = im.size; u = U * tl
    ax, ay = m.at.patch(im); X = lambda c: x + (c - W / 2) * u
    RH = ((r_diem - r_noc) * u - hz * SN) / CS; assert RH > .3, f'mai qua bet: {RH:.2f}'
    f = lambda s: .5 * s + .5 * s * s                             # cong lom: duoi thoai, tren doc
    S = np.linspace(0, 1, 400); px_ = (RH * f(S) * CS + hz * S * SN) / u
    tai = lambda r: float(np.interp(r_diem - r, px_, S))         # hang anh -> vi tri doc mai
    YZ = lambda r: (ye + RH * f(tai(r)), hz * (1 - tai(r)))
    def bang(r1, r0, P1, P0, n, z_):                              # dai anh hang r0..r1 (r1 duoi)
        uv = (ax + .02, ay + r0 + .02, ax + W - .02, ay + r1 - .02)
        m.quad((X(0), P1[0], zc + P1[1]), (X(W), P1[0], zc + P1[1]), (X(W), P0[0], zc + P0[1]), (X(0), P0[0], zc + P0[1]), uv, n)
        if z_: m.quad((X(0), P1[0], zc - P1[1]), (X(W), P1[0], zc - P1[1]), (X(W), P0[0], zc - P0[1]), (X(0), P0[0], zc - P0[1]), uv, (n[0], n[1], -n[2]))
    if r_diem < H: bang(H, r_diem, (ye - (H - r_diem) * u * DOC, hz), (ye, hz), (0, 0, 1), False)                    # dai go duoi diem, treo thang
    hs = np.linspace(r_diem, r_noc, 8)
    for a, b in zip(hs, hs[1:]):
        Pa, Pb = YZ(a), YZ(b); bang(a, b, Pa, Pb, _nm(0, Pa[1] - Pb[1], Pb[0] - Pa[0]), False)
    yn = ye + RH; hn = r_noc + 5                                  # bo noc + dau dao: dun khoi, dung thang tren noc
    if r_noc > 2: dun_khoi(m, im.crop((0, 0, W, hn)), day_noc, x, yn - 5 * u * DOC, zc + day_noc / 2, tl, sau=True)
    V_ = sorted(vien); cr = np.interp(hs, [v[0] for v in V_], [v[1] for v in V_])
    for (a, ca), (b, cb) in zip(zip(hs, cr), zip(hs[1:], cr[1:])):  # hai hong mai: noi song truoc voi song sau
        (ya, za), (yb, zb) = YZ(a), YZ(b); dx = (cb - ca) * u; n = _nm(yb - ya, max(.05, dx), 0)
        t = lat2(NGOI, max(2, 2 * za / u), max(2, math.hypot(yb - ya, dx) / u))
        for sd in (-1, 1):
            xa, xb = (X(ca + 2), X(cb + 2)) if sd < 0 else (X(W - ca - 2), X(W - cb - 2)); q0, q1 = (-1, 1) if sd < 0 else (1, -1)
            tx, ty = m.at.patch(t); V = lambda z_, v: (tx + min(t.width - .02, max(.02, t.width / 2 + z_ / u)), ty + v)      # song ngoi chay thang len noc (khong gay khuc giua hai tam giac)
            _quad_dinh(m, [(xa, ya, zc + q0 * za), (xa, ya, zc + q1 * za), (xb, yb, zc + q1 * zb), (xb, yb, zc + q0 * zb)], [V(q0 * za, t.height - .02), V(q1 * za, t.height - .02), V(q1 * zb, .02), V(q0 * zb, .02)], [(sd * n[0], n[1], 0)] * 4)
    for (a, ca), (b, cb) in zip(zip(hs, cr), zip(hs[1:], cr[1:])):  # mat sau
        (ya, za), (yb, zb) = YZ(a), YZ(b); n = _nm(0, za - zb, -(yb - ya))
        t = lat2(NGOI, W - 2 * ca, max(2, math.hypot(yb - ya, za - zb) / u * .8)); tx, ty = m.at.patch(t); V = lambda c, v: (tx + min(t.width - .02, max(.02, c - ca)), ty + v)      # song ngoi thang len noc, nhu hai hong
        _quad_dinh(m, [(X(W - ca - 2), ya, zc - za), (X(ca + 2), ya, zc - za), (X(cb + 2), yb, zc - zb), (X(W - cb - 2), yb, zc - zb)], [V(W - ca - 2, t.height - .02), V(ca + 2, t.height - .02), V(cb + 2, .02), V(W - cb - 2, .02)], [n] * 4)
    c0 = cr[0]                                                    # be day diem hai hong
    t = lat2(GO, 2 * hz / u, max(2, day_diem * CS / U))
    for sd in (-1, 1):
        xa = X(c0 + 2) if sd < 0 else X(W - c0 - 2)
        _qa(m, t, (xa, ye - day_diem, zc - hz), (xa, ye - day_diem, zc + hz), (xa, ye, zc + hz), (xa, ye, zc - hz), (sd, 0, 0))
    return yn


def cot_go(m, x, z, y0, y1, GO, DA, r=.17):
    """cot go vuong + chan da"""
    hop6(m, x - r - .12, x + r + .12, y0, y0 + .42, z + r + .12, z - r - .12, DA); hop6(m, x - r, x + r, y0 + .42, y1, z + r, z - r, GO)


def nha_mo(m, W, D, h, GO, TUONG, DA, SAN, LONG=None, lung=1.05, hien=.8, san=.28, mo=3.9, tuong_sau=True, XA=None):
    """than nha mo mat tien: mat truoc o z=0, sau toi z=-D. LONG: anh vach trong cung (dat giua, chan sat san).
       lung: cao tuong lung hai gian ben (0 = de trong); mo: be rong gian giua; hien: the da chia ra truoc."""
    w = W / 2; y0 = san; XA = XA or GO                                                              # GO: go doc (cot), XA: go ngang (xa, nep)
    hop6(m, -w - .55, w + .55, 0, san, hien, -D - .25, DA, SAN)                                 # nen da
    hop6(m, -mo / 2 - .2, mo / 2 + .2, 0, san * .5, hien + .42, hien, DA, SAN)                  # bac len
    for x_ in (-w + .2, -mo / 2, mo / 2, w - .2): cot_go(m, x_, -.2, y0, h, GO, DA)
    hop6(m, -w, w, h - .42, h, -.02, -.38, XA)                                                  # xa ngang truoc
    if tuong_sau:
        hop6(m, -w, w, y0, h, -D + .22, -D, TUONG)                                              # vach sau
        for s in (-1, 1):                                                                       # hai vach hong: chan da, tren van go + nep cot
            x_ = s * (w - .13); hop6(m, x_ - .13, x_ + .13, y0, h, -.3, -D, TUONG)
            for zc_ in (-D * .5, -D + .15): hop6(m, x_ - .2, x_ + .2, y0, h, zc_ + .14, zc_ - .14, GO)
            hop6(m, x_ - .18, x_ + .18, h * .52, h * .52 + .2, -.3, -D, XA); hop6(m, x_ - .18, x_ + .18, h - .3, h, -.3, -D, XA)
    if lung:
        for s in (-1, 1):
            a, b = sorted((s * (mo / 2 + .15), s * (w - .35))); hop6(m, a, b, y0, y0 + lung, -.06, -.36, TUONG, DA)
    if LONG is not None:
        _qa(m, LONG, (-LONG.width * U / 2, y0, -D + .24), (LONG.width * U / 2, y0, -D + .24), (LONG.width * U / 2, y0 + LONG.height * U * DOC, -D + .24), (-LONG.width * U / 2, y0 + LONG.height * U * DOC, -D + .24), (0, 0, 1))


def rao_3d(m, L, GO, TUYET, h=1.5, cach=2.2, r=.17, XA=None):
    """rao go that: coc vuong doi mu tuyet + 2 thanh ngang"""
    n = max(1, round(L / cach))
    for i in range(n + 1):
        x_ = -L / 2 + r + (L - 2 * r) * i / n
        hop6(m, x_ - r, x_ + r, 0, h, r, -r, GO); hop6(m, x_ - r - .05, x_ + r + .05, h, h + .13, r + .05, -r - .05, TUYET)
    for y_ in (.45, 1.0): hop6(m, -L / 2, L / 2, y_, y_ + .2, .09, -.09, XA or GO, TUYET)
