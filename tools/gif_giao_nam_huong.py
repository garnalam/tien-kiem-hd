"""Giáo nam, 5 chiêu làm lại, hướng xuống (south) và lên (north): cùng nhịp, cùng hiệu ứng với bản ngang đã duyệt (tools/gif_giao_nam_b3.py).
NHAN=6 python tools/gif_giao_nam_huong.py <1..5> [south|north khung,.. ảnh soi]     dáng: tools/chieu_giao_nam_huong.py + tools/don_giao_nam_huong.py; ra gen_ai/tong_hop/giao_nam_b3_chieu<n>_doc.gif (trái: xuống, phải: lên)"""
import os, sys, math, json; sys.path.insert(0, 'tools')
import gif_giao_nam_b3 as g; from gif_giao_nam_b3 import *
from gif_giao_nam_b3 import _P, _m, _bong, _nhuom, _khung_dt, _dau
import chieu_giao_nam_huong as ch
KY, HS, XG = 30., .82, 640; CATD = (XG - 250, 24, XG + 250, 650); NGUOC = {'south': 'north', 'north': 'south'}; SG = {'south': 1, 'north': -1}
LY = {('south', 5): 60, ('south', 4): 30}      # chỉ để ảnh xem thử không bị mép ảnh cắt mất phần trên
YC = {1: 400, 2: 400, 3: 410, 4: 430, 5: 410}; LEDT = {1: 26, 2: 30, 3: 40, 4: 40, 5: 26}      # giữa trận trên màn; đối thủ đứng lệch ngang cho khỏi che nhau
def dat_cat(c): nu.b3.CAT = nu.CAT = g.CAT = c; nu.b3.W_ = nu.W_ = g.W_ = c[2] - c[0]; nu.b3.H_ = nu.H_ = g.H_ = c[3] - c[1]
def nguoid(c, k, h):
    q = ('nd', c, k, h)
    if q not in _m: _m[q] = Image.open(f'{GN}{c}/sach_{h}/{k:02d}.png').convert('RGBA')
    return _m[q]
def kiemd(c, k, h):
    if ('kd', c, h) not in _m: _m[('kd', c, h)] = json.load(open(f'{GN}{c}/sach_{h}/kiem.json'))
    v = _m[('kd', c, h)][k]; return v[0], v[1], v[3]


DOI = {'south': {'h1': {1: 2}, 'q1': {1: 2}, 'q3': {1: 2}, 'n1': {6: 7}}, 'north': {'g2': {2: 3}, 'h3': {6: 8, 7: 8}, 'n1': {5: 6}}}      # đoạn: {khung bản ngang: khung bản dọc}: AI vẽ mỗi hướng vung ở khung khác nhau
def bai_doc(so, h):
    L = [(c, DOI[h].get(c, {}).get(k, k), d, dict(o)) for c, k, d, o in SK[so]['bai']]
    if so == 13: L = [('q6' if c == 'g4' else c, DOI[h].get('q6', {}).get(k, k) if c == 'g4' else k, d, o) for c, k, d, o in L]
    return L
class BaiD(Bai):
    def __init__(z, so, h):
        cu = SK[so]; SK[so] = dict(cu, bai=bai_doc(so, h)); Bai.__init__(z, so); SK[so] = cu; z.h = h; z.sg = SG[h]; U = np.linspace(0, z.S[-1], 80); z.giu_ = float(np.mean([min(z.X(u) for u in U), max(max(z.X(u), z.DX(u)) for u in U)])); z.n = so - 10
    def dat(z, m): return YC[z.n] + LY.get((z.h, z.n), 0) + z.sg * KY * (m - z.giu_)      # chỗ đứng trên đất ở quãng m mét
    def cho(z, u): return XG - LEDT[z.n] / 2, z.dat(float(z.X(u))) - (HS * max(0, float(z.Y(u))) if u > z.Y0_ else 0)
    def dcho(z, u): return XG + LEDT[z.n] / 2, HS * max(0, float(z.DY(u)))
    def ddat(z, u): return z.dat(float(z.DX(u)))


def tron(p):      # nắn đường mũi thương cho cong đều, không gãy góc
    from scipy import ndimage as nd
    p = np.array(p, float); q = nd.gaussian_filter1d(p, 4, axis=0, mode='nearest'); q[-1] = p[-1]; return [tuple(v) for v in q]
def q90(im, sg, p=(0, 0)):      # quay hình đang hướng sang phải về hướng đánh (xuống / lên), không mất điểm ảnh nào; p: điểm neo
    k = ('q90', id(im), sg)
    if k not in _m: _m[k] = (im.transpose(Image.ROTATE_270 if sg > 0 else Image.ROTATE_90), im)
    return _m[k][0], ((im.height - 1 - p[1], p[0]) if sg > 0 else (p[1], im.width - 1 - p[0]))
def canhd(so, h, k):
    s1 = so + 10; z = _m.get(('zd', so, h)) or _m.setdefault(('zd', so, h), BaiD(s1, h)); t = k * DT; tau, dung = rn._warp(t, z.PA); S = z.S; i = min(len(z.bai) - 1, int(np.searchsorted(S, tau, 'right')) - 1); c, f = z.bai[i][:2]; im = nguoid(c, f, h); ax, ay = ch.CHAN[h]
    g.FX, g.FY = ax, ay; g.kiem = lambda c_, k_: kiemd(c_, k_, h); g.nguoi = lambda c_, k_: nguoid(c_, k_, h)
    x, yh = z.cho(tau); dn = z.dat(float(z.X(tau))); ox, oc = z.dcho(tau); dd_ = z.ddat(tau); r_ = 3 * (-1) ** k if dung else 0; rung = 0; hero = lambda: dan(P_(), im, x - 2 * ax, yh - 2 * ay); d, q = g.doi_thu(z, tau, NGUOC[h]); d = d.copy(); w = lambda m: z.w(t, m); wC = t - z.that(z.T[-1] - 1e-5)
    toi = (.36 * em(tau / .3) + .26 * em((tau - z.T[-1] + .6) / .4)) * (1 - em((wC - .3) / .5)); tam = (x * .4 + ox * .6, (dn + dd_) / 2 - 70); L = {k_: [] for k_ in ('quang', 'nen', 'sau', 'giu', 'mat', 'truoc', 'tren')}
    for t0, kieu, p, lon, hy_ in z.H:      # tia chạm lớn vẽ sau lưng người
        v = t - z.that(t0 - 1e-5)
        if lon and 0 <= v < .16: hx, hc = z.dcho(t0); dat(L, 'nen', toe('cham', (v - .06) / .1, (56, 56), .4 + v / .04), hx - 112, z.ddat(t0) - hy_ - hc - 112, .3 * (1 - v / .16), 1.5)
    rung = globals()[f'hinhd{so}'](z, t, tau, w, x, yh, ox, oc, L, h) or 0
    for m, (t0, t1, chieu, det, day, dai) in enumerate(z.chem):
        i0, i1 = z.I[t0], z.I[t1]; v = w(S[i0 + 1]) if i1 > i0 + 1 else w(S[i1]); qua = max(.03, S[i1] - S[i0 + 1] + .03); cuoi = m == len(z.chem) - 1; dd = em((v - qua - (.05 if cuoi else .02)) / (.26 if cuoi else .2)); ke = S[z.I[z.chem[m + 1][1]]] if m + 1 < len(z.chem) else 99
        if v < 0 or dd >= .97 or tau >= ke: continue
        n1, n2 = kiemd(*z.bai[i0][:2], h), kiemd(*z.bai[i1][:2], h); cu_ = CHIEU.get((h, so, t0), (chieu, None, None)); n1 = (n1[0], n1[1], n1[2] if cu_[1] is None else cu_[1]); n2 = (n2[0], n2[1], n2[2] if cu_[2] is None else cu_[2]); xa, ya = z.cho(min(tau, S[i1])); nu.lua_nu = lambda: T_()
        e, of = nu.b3.vetb(n1, n2, cu_[0], min(1, .4 + .6 * v / qua), dd * .96, det, day * (1 - .8 * dd), dai); L['sau'].append((e, xa - 2 * (ax + of), ya - 2 * (ay + of), 1.1 * (1 - em((dd - .45) / .4)), .55))
    for j, (t0, kieu, p, lon, hy_) in enumerate(z.H):
        v = t - z.that(t0 - 1e-5); hx, hc = z.dcho(t0); hy = z.ddat(t0) - hy_ - hc; cuoi = j == len(z.H) - 1
        if 0 <= v < .055: d = _nhuom(d, (255, 244, 226), .2)
        if 0 <= v < .15 and not lon: L['tren'].append(lambda hx=hx, hy=hy, v=v: giua(P_(), sao(), hx, hy, 1 - em((v - .06) / .09)))
        tia(L['tren'], z.that(t0 - 1e-5), t, hx, hy, 60 if cuoi else 32 if lon else 18, 21 + j, 1.7 if cuoi else 1.3 if lon else 1., .55 if cuoi else .32)
        if v >= 0: rung = max(rung, (18 if cuoi else 10 if lon else 5) * math.exp(-v / (.1 if cuoi else .07)))
    cao = dn - yh; bong = [lambda: giua(P_(), _bong(im, .34 * (1 - .5 * min(1, cao / 150))), x + 2 * (128 - ax), dn + 4), lambda: giua(P_(), _bong(d, .32 - .12 * min(1, oc / 90)), ox, dd_ + 5)]; D_ = ('dich', [lambda: dan(P_(), d, ox + r_ - 2 * q[0], dd_ - oc - 2 * q[1])]); N_ = ('nguoi', [hero]); hai = [D_, ('hinh', L['giu']), N_] if dn >= dd_ - 4 else [N_, D_, ('hinh', L['giu'])]
    return dict(lop=[('bong', bong), ('sang', L['quang']), ('hinh', L['nen']), ('sang', L['sau'])] + hai + [('hinh', L['mat']), ('sang', L['truoc']), ('hinh', L['tren'])], toi=toi, tam=tam, rung=rung, nguoi=((c, f, h), im, x, yh, dn, (ax, ay)), dich=(ox + r_, dd_, oc, z, tau))
CHIEU = {}      # (hướng, chiêu, mốc đầu nhát) -> (chiều quét, góc đầu, góc cuối) khi khác bản ngang
def khungd(a): so, h, k = a; dat_cat(CATD); return nu.in_ra(canhd(so, h, k), k)


# ---------------------------------------------------------------- 1
def hinhd1(z, t, tau, w, x, yh, ox, oc, L, h):
    r = 0; sg = z.sg; mx, my = mui_dung(z, tau); v = w('thu'); vd = w('dam'); vx = w('xuyen') - .02
    if -.2 <= v < .12 and tau > z.S[1]: them(L, 'sau', bang(tron([mui_(z, u) for u in np.linspace(max(z.S[1], tau - .16), tau, 26)]), 6), 1 - em(v / .12), .5)
    if v >= 0 and vd < 0:
        hut(L['tren'], t, v, mx, my, 34, 4, .34, 120)
        if em(v / .26) > .4 and int(t / .06) % 2: L['tren'].append(lambda: giua(P_(), sao(), mx, my))
    if vd >= 0 and vx < .5:      # mũi thương sáng: phần từ lưỡi trở ra đè lên địch, phần đuôi nằm dưới
        ext = 34 + 110 * em(vd / .1) + 110 * em(vx / .07) + 34 * em((vx - .2) / .3); im = net('mui', lien(0, t, .04, 1, 8)) if vx < .2 else net('muit', 1 + (vx - .2) / .03); a = np.array(im); lo = int(np.clip(251 - (ext + 250 * em(vd / .06)) / 2, 0, 256)); c_ = int(np.clip(251 - (ext + 40) / 2, 0, 256))
        for lop, x0, x1, s_ in (('nen', lo, c_, .25), ('giu', c_, None, .3)): i_, p = q90(cat_(im, x0=x0, x1=x1), sg, (251, 56)); dat(L, lop, i_, mx - 2 * p[0], my + sg * ext - 2 * p[1], s_, 1.2)
        r = 5 * (vd < .3)
    if 0 <= vx < .67:      # vòng mây nhìn thẳng: anh chui qua giữa vòng
        ya = z.cho(z.M['xuyen'])[1] + sg * 40 - 78; im = net('mtrd', [10, 8, 6, 4, 2][int(vx / .03)]) if vx < .15 else net('mtrs', 1 + (vx - .15) / .045) if vx < .42 else net('mtrt', 1 + (vx - .42) / .036); dat(L, 'nen', im, XG - im.width, ya - im.height, .1 + .5 * math.exp(-vx / .1), 1.5); r = max(r, 18 * math.exp(-vx / .12)); tia_mau(L['tren'], t - vx, t, XG, ya, 34, 8, [(206, 220, 244), (255, 224, 150), (255, 190, 80)], 1.8, .5)
    return r
# ---------------------------------------------------------------- 2
def cay_doc(q, sg):      # thương dựng đứng (q = 0) ngả dần về hướng đánh (q = 1): ngắn lại theo phối cảnh
    a_ = math.pi / 2 * (1 - q); s = (math.sin(a_) - .8 * math.cos(a_)) if sg > 0 else max(.8, math.sin(a_) + .8 * math.cos(a_) * .55); cay_goc(0); return bien(_m['cg'], -90 if s > 0 else 90, max(.16, abs(round(s * 20) / 20)), 1, khoa='giao')
def hinhd2(z, t, tau, w, x, yh, ox, oc, L, h):
    r = 0; sg = z.sg; v = w('cam'); va = w('ha'); v3 = w('d3')
    if v < 0: return 0
    xc, y0_ = x, z.dat(float(z.X(z.M['cam']))); dn = z.dat(float(z.X(tau))); r = 9 * math.exp(-v / .08)
    if .02 < v < .72: im = net('vongt', [5, 5, 4, 3, 2, 1][int(v / .025)]) if v < .15 else net('vong', lien(0, t, .05, 1, 8)) if v < .56 else net('vongt', 2 + (v - .56) / .044); bx, by = xc - 256, y0_ - 4 - 128; dat(L, 'nen', cat_(im, y1=64), bx, by, .2, 1.3); dat(L, 'mat', cat_(im, y0=64), bx, by, .2, 1.3); tia(L['tren'], t - v, t, xc, y0_, 30, 3, 1.2, .4, -math.pi / 2)
    mx, my = mui_dung(z, tau); th = max([0] + [math.exp(-w(m) / .09) for m in ('d1', 'd2') if w(m) >= 0])
    if v3 < 0:
        for i in range(8):
            dx = (i - 3.5) * 50 + (22 if i > 3 else -22); q = em((v - .015 * abs(i - 3.5)) / .16); q = 1 - (1 - q) ** 2
            if q <= .02: continue
            hq = em((va - .02 * abs(i - 3.5)) / .22); im = cay_doc(hq, sg); xd, yd = xc + dx, dn - 16 - 104 + 208 * (1 - q) + 2 * math.sin(t * 5 + i); yn = dn - 76 + sg * (62 + 34 * th - 7 * abs(i - 3.5)); px, py = xd - dx * .1 * hq, yd + (yn - yd) * hq
            if q < .99: im = cat_(im, y1=max(0, int((dn - 12 - (py - im.height)) / 2)))
            dat(L, 'nen' if hq < .5 or sg < 0 else 'giu', im, px - im.width, py - im.height, .1 + .5 * math.exp(-v / .14) + .3 * th, 1.2)
            if th > .1 and hq > .9: them(L, 'sau', bang([(px, py + sg * (-190 + 260 * u)) for u in np.linspace(0, 1, 12)], 6, 'do' if i % 3 == 0 else 'vang'), 1.1 * th, .6)
        for m in ('d1', 'd2'):
            c = w(m)
            if 0 <= c < .4: [tia(L['tren'], t - c, t, xc + (j - 2) * 80, dn - 60 + sg * 110, 9, 30 + j, 1.1, .3, sg * math.pi / 2) for j in range(5)]
    else:
        rg = np.random.default_rng(12); dd_ = z.ddat(tau); yg = z.dat(float(z.X(z.M['d3']))) - 60
        for j in range(52):
            t0 = 0 if j < 8 else rg.uniform(.02, .47); dx = (j - 3.5) * 46 if j < 8 else rg.uniform(-190, 190); q = v3 - t0; ys = yg - sg * rg.uniform(20, 110); vt = rg.uniform(1300, 1700); hd = rg.uniform(26, 112); lui = rg.uniform(-30, 30)
            if q < 0: continue
            dich, cd = ox + lui, dd_ - oc - hd; vx_, vy_ = dich - (x + dx), cd - ys; vy_ = sg * max(60, sg * vy_); L_ = math.hypot(vx_, vy_); ux, uy = vx_ / L_, vy_ / L_; di = vt * q; q2 = (di + 90 - L_) / vt
            if q2 >= 0:
                if q2 < .3: tia(L['tren'], t - q2, t, dich, cd, 9, 90 + j, 1.3, .28)
                if q2 < .07 and j % 5 == 0: L['tren'].append(lambda s=sao(), a=dich, b=cd - sg * 20: giua(P_(), s, a, b))
                continue
            px, py = x + dx + ux * di, ys + uy * di; mo = min(1, q / .03); im = cay_goc(math.degrees(math.atan2(ux, -uy))); lop = 'giu' if sg < 0 or py > dn + 10 else 'nen'; L[lop].append(lambda px=px, py=py, mo=mo, im=im: giua(P_(), im, px, py, mo)); them(L, 'sau', bang([(px - ux * (190 - 200 * u), py - uy * (190 - 200 * u)) for u in np.linspace(0, 1, 12)], 5, 'do' if j % 3 == 0 else 'vang'), .8 * mo, .35)
        r = max(r, 6 * (1 - em((v3 - .4) / .1)))
    return r
# ---------------------------------------------------------------- 3
DPD = [('hoa_dai_dao_nu', 96, .35, 1.1), ('thuy_quat_nam', -88, .75, .8)]      # hai địch phụ trong ảnh động: tên, lệch ngang (điểm), lệch sâu (mét), bay cao hơn
def dich_phu_doc(z, t, tau, L):
    for i, (ten, dx, dm, cao) in enumerate(DPD):
        j = max([q for q, v in enumerate(z.T) if tau >= v], default=-1); ox, h_ = z.dcho(tau); w = tau - z.T[j] if j >= 0 else 9; hh = NGUOC[z.h]; vu = tau - z.VU[0] - .1 * i; h_ *= cao; xe = ox + dx * (1 + .4 * em((tau - z.T[-1]) / .4)); y = z.dat(float(z.DX(tau)) + dm)
        c, p = dk.khung_doc(ten, 'dau', 0 if w < .2 else 2 if w < .52 else 3, hh) if j == 2 else dk.khung_doc(ten, 'dau', 0 if w < .16 else 1, hh) if j >= 0 and w < .3 else dk.khung_doc(ten, 'j1', 0 if vu < .1 else 9, hh) if -.12 < vu < .3 else dk.khung_doc(ten, 'chay', int(tau * 22 + 5 * i), hh)
        v = t - z.that(z.T[j] - 1e-5) if j >= 0 else 9; c = _nhuom(c, (255, 240, 220), .14) if 0 <= v < .055 else c; lop = 'nen' if z.sg < 0 else 'giu'
        L[lop].append(lambda c=c, x=xe, y=y, h=h_: giua(P_(), _bong(c, .3 - .1 * min(1, h / 90)), x, y + 5)); L[lop].append(lambda c=c, p=p, x=xe, y=y, h=h_: dan(P_(), c, round(x - 2 * p[0]), round(y - h - 2 * p[1])))
        if 0 <= v < .15: L['tren'].append(lambda x=xe, y=y, h=h_: giua(P_(), sao(), x, y - h - 38)); tia_mau(L['tren'], t - v, t, xe, y - h_ - 38, 20, 31 + i + j, CO, 1.3, .3)
def hinhd3(z, t, tau, w, x, yh, ox, oc, L, h):
    r = 0; sg = z.sg; mx, my = mui_dung(z, tau); vn = w('nhac'); v0 = w('g0'); v1 = w('g1')
    for m, lat in (('s', sg < 0), ('r', sg > 0)):      # vệt quét ôm phía trước anh
        v = w(m + '0')
        if 0 <= v < .5:
            im = net('cvnd', [8, 6, 4, 3, 1][int(v / .02)]) if v < .1 else net('cvn') if v < .17 else net('cvnt', 1 + (v - .17) / .034); im = im.transpose(Image.FLIP_LEFT_RIGHT) if lat else im; im = im.transpose(Image.FLIP_TOP_BOTTOM) if sg < 0 else im; ya = z.dat(float(z.X(min(tau, z.M[m + '1'] + .06)))) - 14; by = ya - 2 * 58 if sg > 0 else ya - 2 * 78; c_ = 46 if sg > 0 else 70; dat(L, 'nen', cat_(im, y1=c_), x - 224, by, .3 * math.exp(-v / .15), 1.5); dat(L, 'mat' if sg > 0 else 'nen', cat_(im, y0=c_), x - 224, by, .3 * math.exp(-v / .15), 1.5)
    if vn >= 0 and v0 < 0:
        hut(L['tren'], t, vn % .3, mx, my, 30, 7 + int(vn / .3), .3, 120, CO); r = 2.5
        if -.13 < v0: L['tren'].append(lambda: giua(P_(), sao(), mx, my))
    if v0 >= 0 and v1 < .95:      # lá cờ trận: mép trăng đi trước, vải cờ kéo dài về phía anh
        im = net('cld', [9, 8, 7, 6, 5, 4, 3, 2, 1][int(v0 / .021)]) if v0 < .189 else net('cls', lien(0, v0 - .189, .035, 1, 12)) if v1 < .46 else net('clt', 1 + (v1 - .46) / .032)
        q = em(min(1, v0 / .3)); ye = z.dat(float(z.X(z.M['g1']))) - 40 + sg * (250 + 44 * em(v1 / .5) - 130 * (1 - q)); im, p = q90(im, sg, (250, 88)); dat(L, 'nen', im, XG - 2 * p[0], ye - 2 * p[1], .12 + .5 * math.exp(-max(0, v1) / .14), 1.6)
        if v1 >= 0: r = 20 * math.exp(-v1 / .15); tia_mau(L['tren'], t - v1, t, XG, ye - sg * 50, 70, 9, CO, 2.2, .7, sg * math.pi / 2)
    if g.CO_PHU: dich_phu_doc(z, t, tau, L)
    return r
# ---------------------------------------------------------------- 4: sét đánh thẳng đứng nên giống hệt bản ngang, chỉ đổi mặt đất
def hinhd4(z, t, tau, w, x, yh, ox, oc, L, h):
    cu = g.Y0; g.COT_CAO = 50; g.Y0 = z.dat(float(z.X(z.M['cam'] if w('bo') >= 0 else z.M['bat'])))
    try: return g.hinh14.__closure__[0].cell_contents(z, t, tau, w, x, yh, ox, oc, L)
    finally: g.Y0 = cu; g.COT_CAO = 0
# ---------------------------------------------------------------- 5
def hinhd5(z, t, tau, w, x, yh, ox, oc, L, h):
    r = 0; sg = z.sg; dn = z.dat(float(z.X(tau))); va = w('a1') + .02; vb = w('b0') + .06; vl = w('lao') + .07; vd = w('dung'); y0_ = z.dat(float(z.X(z.M['a1']))); hy = y0_ + (dn - y0_) * em((tau - z.M['c0']) / .5) if tau > z.M['c0'] else y0_; bx, by = x - 256, hy + 56 - 444
    def vong_(im, sang): dat(L, 'nen', cat_(im, y1=170), bx, by, sang, 1.5); dat(L, 'mat', cat_(im, y0=170), bx, by, sang, 1.5)
    if va >= 0 and vb < 0:
        for j in range(12):
            a_ = math.pi + 2 * math.pi * j / 12; v = va - .034 * j
            if v < 0: continue
            im = net('duoc', lien(j, t, .05, 1, 8)); im = im.crop((16, 8, 48, 56)); im = cat_(im, y0=int(30 * (1 - v / .06))) if v < .06 else im; px, py = bx + 2 * (128 + 100 * math.cos(a_)), by + 2 * (118 + 82 * math.sin(a_)); dat(L, 'nen' if math.sin(a_) < .5 else 'mat', im, px - 32, py - 50, .2 + .8 * math.exp(-v / .07), 1.6); tia(L['tren'], t - v, t, px, py - 14, 9, 60 + j, .5, .26, -math.pi / 2)
    vm = w('lao') + .34
    if vb >= 0 and vm < 0: k = vb / .046; im = net('rmo', 1 + k) if k < 19 else net('rong', lien(0, (vb - .874), .055, 0, 15)); vong_(im, .14); r = 3 if 6 < k < 19 else 1.5
    if vm >= 0 and vd < .42:      # rồng duỗi mình, vừa xoay đầu về hướng đánh vừa lao cùng anh
        mx, my = mui_dung(z, tau); fy = my + sg * 112; tr = (250, 58)      # đầu rồng trong hình lao
        if vm < .42:
            q = em(vm / .42) ** 1.5; k = int(vm / .03); im = net('rnoi', 1 + k) if k < 12 else net('rlao', k - 6); go = round(sg * 90 * em(vm / .36) / 6) * 6; o = bien(im, go, khoa=('rx', k)); f_, p = q90(net('lao', 1), sg, tr); cx1, cy1 = x - 2 * p[0] + f_.width, fy - 2 * p[1] + f_.height; cx0, cy0 = bx + 256, by + 224; cx, cy = cx0 + (cx1 - cx0) * q, cy0 + (cy1 - cy0) * q; dat(L, 'nen', o, cx - o.width, cy - o.height, .16, 1.6)
        else: im = net('lao', lien(0, t, .045, 1, 12)) if vd < .08 else net('laoc', 1 + (vd - .08) / .042); im, p = q90(im, sg, tr); dat(L, 'nen', im, x - 2 * p[0], fy - 2 * p[1], .14, 1.6)
        r = max(r, 7 if vl > 0 else 3)
    if vd >= 0:
        mx, my = mui_dung(z, z.M['dung'] + .001); r = 20 * math.exp(-vd / .14)
        if vd < .55: im, p = q90(toe('nov', (vd - .16) / .36, (32, 104), .3 + vd / .05), sg, (32, 104)); dat(L, 'nen', im, mx - 2 * p[0], my - sg * 10 + sg * 40 * em(vd / .5) - 2 * p[1], .15 + .6 * math.exp(-vd / .12), 1.7)
        tia_mau(L['tren'], t - vd, t, mx, my + sg * 24, 90, 5, VANG + [(230, 70, 20)], 2.1, .7)
    return r


if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    so = int(sys.argv[1]); z = BaiD(so + 10, 'south'); n = int(z.het / DT); N = int(os.environ.get('NHAN', 6)); W, H = CATD[2] - CATD[0], CATD[3] - CATD[1]
    if len(sys.argv) > 2:
        h = sys.argv[2]; I = list(range(*[int(v) for v in sys.argv[3].split(':')])) if ':' in sys.argv[3] else [int(v) for v in sys.argv[3].split(',')]
        with ProcessPoolExecutor(N) as ex: A = list(ex.map(khungd, [(so, h, min(v, n - 1)) for v in I]))
        k = 1 if len(I) <= 6 else .5; c = 3 if len(I) <= 6 else 8; w_, h_ = int(W * k), int(H * k); V = Image.new('RGB', (c * w_, -(-len(I) // c) * h_))
        for j, a in enumerate(A): V.paste(a.resize((w_, h_), Image.LANCZOS) if k < 1 else a, (j % c * w_, j // c * h_)); ImageDraw.Draw(V).text((j % c * w_ + 4, j // c * h_ + 4), str(I[j]), fill='red')
        V.save(sys.argv[4]); print(so, h, n, 'khung', {m: round(z.that(v) / DT) for m, v in z.M.items()}); sys.exit()
    with ProcessPoolExecutor(N) as ex: A = list(ex.map(khungd, [(so, h, k) for k in range(n) for h in ('south', 'north')], chunksize=4))
    T = [Image.new('RGB', (2 * W + 6, H), (20, 18, 24)) for _ in range(n)]; [T[i // 2].paste(a, (i % 2 * (W + 6), 0)) for i, a in enumerate(A)]
    rg = np.random.default_rng(1); q = np.concatenate([np.array(a).reshape(-1, 3)[rg.integers(W * H, size=1600)] for a in A[::3]]); s = np.concatenate([(lambda v: v[v[:, 3] > 0][:, :3])(np.array(v).reshape(-1, 4)) for v in (nguoid('g1', 0, 'south'), nguoid('g2', 12, 'south'), nguoid('n1', 10, 'south'), nguoid('g1', 0, 'north'), _khung_dt('j1', 3, 'south')[0], _khung_dt('j1', 3, 'north')[0], _dau('nga2', 5, 'west')[0])]); s = s[rg.integers(len(s), size=70000)]
    bm = Image.fromarray(np.concatenate([q, s]).astype(np.uint8)[None]).quantize(255, kmeans=3); B_ = [a.quantize(palette=bm, dither=0) for a in T]; rn.luu((B_, f'gen_ai/tong_hop/giao_nam_b3_chieu{so}_doc.gif', 30)); print(so, n, 'khung', round(z.het, 2), 'giây')
