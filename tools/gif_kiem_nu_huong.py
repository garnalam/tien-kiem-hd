"""Kiếm nữ, 5 chiêu làm lại, hướng xuống (south) và lên (north): cùng nhịp, cùng hiệu ứng với bản ngang đã duyệt (tools/gif_kiem_nu_b3.py).
NHAN=6 python tools/gif_kiem_nu_huong.py <1..5> [south|north khung,.. ảnh soi]     dáng: tools/chieu_kiem_nu_huong.py + tools/don_kiem_nu_huong.py; ra gen_ai/tong_hop/kiem_nu_b3_chieu<n>_doc.gif (trái: xuống, phải: lên)"""
import os, sys, math, json; sys.path.insert(0, 'tools')
import gif_kiem_nu_b3 as g; from gif_kiem_nu_b3 import *
from gif_kiem_nu_b3 import _P, _m, _bong, _nhuom, _khung_dt, _dau
import chieu_kiem_nu_huong as ch
KY, HS, XG = 30., .82, 640; CATD = (XG - 240, 24, XG + 240, 650); NGUOC = {'south': 'north', 'north': 'south'}; SG = {'south': 1, 'north': -1}
YC = {1: 430, 2: 428, 3: 452, 4: 430, 5: 400}; LEDT = {1: 66, 2: 66, 3: 74, 4: 0, 5: 0}      # giữa trận trên màn; đối thủ đứng lệch ngang cho khỏi che nhau
def dat_cat(c): g.b3.CAT = g.CAT = c; g.b3.W_ = g.W_ = c[2] - c[0]; g.b3.H_ = g.H_ = c[3] - c[1]


def nguoid(c, k, h):      # c: 'l5' theo hướng h; 'e:l23' = dáng nhìn ngang; '4' / '5' = thế gốc
    if c[:2] == 'e:': return nguoi(c[2:], k), (FX, FY)
    q = ('nd', c, k, h)
    if q not in _m:
        if c[0] in 'lk': a = Image.open(f'{GN}{c}/sach_{h}/{k:02d}.png').convert('RGBA')
        else: a = ch.the(h, f'{c}/{k}')
        _m[q] = a
    return _m[q], ch.CHAN[h]
def kiemd(c, k, h):
    if c[:2] == 'e:': return kiem(c[2:], k)
    if ('kd', c, h) not in _m: _m[('kd', c, h)] = json.load(open(f'{GN}{c}/sach_{h}/kiem.json'))
    v = _m[('kd', c, h)][k]; return v[0], v[1], v[3]


# chiêu 4: chạy vòng bên phải địch rồi quay lại; chiêu 5: ba lượt chém ngang qua hoa sen, đáp xuống ở phía trước
# PixelLab vẽ mỗi hướng vung kiếm ở khung khác nhau: đổi khung cho nhát chém rơi đúng nhịp bản ngang
DOI = {'south': {'k1': {11: 4, 13: 5, 15: 8, 17: 9}, 'l1': {2: 0, 3: 1, 4: 2, 5: 3, 6: 4, 8: 6}, 'l3': {1: 3, 2: 4, 3: 7, 4: 8, 5: 9, 7: 11, 9: 13}, 'l9': {1: 0, 2: 3, 3: 4, 4: 5, 6: 7, 8: 9}, 'l13': {4: 3}, 'l23': {0: 1, 1: 2, 2: 4, 3: 5, 4: 6, 5: 7, 6: 8}},
       'north': {'k1': {3: 3, 11: 6, 13: 9, 15: 13, 17: 16}, 'l3': {1: 4, 2: 5, 3: 8, 4: 9, 5: 10, 7: 12, 9: 14}, 'l12': {2: 3, 3: 4, 4: 5, 6: 7, 8: 9}, 'l5': {1: 0, 2: 1, 3: 1, **{i: i - 2 for i in range(4, 21)}}, 'l9': {0: 2, 1: 3, 2: 4, 3: 5, 4: 6, 6: 8, 8: 10}, 'l10': {1: 3, 2: 4, 3: 5, 5: 7, 7: 9}, 'l11': {1: 0, 2: 1, 3: 2, **{i: i - 1 for i in range(4, 21)}}, 'l15': {2: 3, 4: 7, 6: 9, 7: 10, 8: 11, 10: 13, 12: 15}, 'l16': {i: i - 1 for i in range(1, 21)}, 'l18': {1: 0, 2: 1}, 'l23': {0: 3, 1: 4, 2: 5, 3: 6, 4: 7, 5: 8, 6: 9}, 'l24': {4: 3, 5: 4}}}
def bai_doc(so, h):
    L = []; la = 0
    for c, k, d, o in SK[so]['bai']: la = o.get('lat', la); L.append((c, DOI[NGUOC[h] if la and so == 4 else h].get(c, {}).get(k, k), d, dict(o)))
    if so == 4:
        for c, k, d, o in L:
            if 'h' in o: o['l'] = {0: 0., 34: 1.2, 40: 1.75, 26: 1.5}.get(o.pop('h'), 0.)
        n = max(i for i, q in enumerate(L) if 'l' in q[3]); L[n][3]['l'] = .9; L[-1][3]['l'] = .8
    if so == 5:
        for i, (c, k, d, o) in enumerate(L):
            ex = o.pop('x', None); s = z5 = o.get('t')
            if c == '5': o.update({'x': ex, 'l': 0.} if ex is not None else {})
            elif c == 'l22': o.update({} if ex is None else {'x': {-4.4: -4.4, -3.2: -2.4, -2.2: .2}[ex], 'l': {-4.4: 0., -3.2: -1.6, -2.2: -2.7}[ex]})
            elif c == 'l5': o.update({} if ex is None else {'x': ex, 'l': {3.2: .9, 4.2: .5}.get(ex, .4)})
            else: L[i] = ('e:' + c, k, d, o); o.update({} if ex is None else {'x': .5 if ex != 2.0 else 1.6, 'l': ex - .5 if ex != 2.0 else 1.1})
    return L


class BaiD(Bai):
    def __init__(z, so, h):
        cu = SK[so]; SK[so] = dict(cu, bai=bai_doc(so, h)); Bai.__init__(z, so); SK[so] = cu; z.h = h; z.sg = SG[h]; d = [(z.S[i], b[3]['l']) for i, b in enumerate(z.bai) if 'l' in b[3]]; d += [(97, d[-1][1]), (98, d[-1][1])] if d else [(0, 0.), (98, 0.)]; z.XL = PchipInterpolator(*zip(*d))
        z.giu_ = float(np.mean([min(z.X(u) for u in np.linspace(0, z.S[-1], 80)), max(max(z.X(u), z.DX(u)) for u in np.linspace(0, z.S[-1], 80))]))
    def dat(z, m): return YC[z.so] + z.sg * KY * (m - z.giu_)      # chỗ đứng trên đất ở quãng m mét
    def cho(z, u): return XG - LEDT[z.so] / 2 + float(z.XL(u)) * MX, z.dat(float(z.X(u))) - (HS * max(0, float(z.Y(u))) if u > z.Y0_ else 0)
    def dcho(z, u): return XG + LEDT[z.so] / 2, HS * Bai.dcho(z, u)[1]
    def ddat(z, u): return z.dat(float(z.DX(u)))


def canhd(so, h, k):
    z = _m.get(('zd', so, h)) or _m.setdefault(('zd', so, h), BaiD(so, h)); t = k * DT; tau, dung = rn._warp(t, z.PA); S = z.S; la = z.lat(tau); i = min(len(z.bai) - 1, int(np.searchsorted(S, tau, 'right')) - 1); c, f = z.bai[i][:2]; ngang = c[:2] == 'e:'; hh = NGUOC[h] if la and so == 4 else h; im, (ax, ay) = nguoid(c, f, hh); im = im.transpose(Image.FLIP_LEFT_RIGHT) if ngang and la else im; ax = 256 - ax if ngang and la else ax
    x, yh = z.cho(tau); dn = z.dat(float(z.X(tau))); ox, oc = z.dcho(tau); dd_ = z.ddat(tau); r_ = 3 * (-1) ** k if dung else 0; rung = 0; hero = lambda: dan(P_(), im, x - 2 * ax, yh - 2 * ay); d, q = doi_thu(z, tau, NGUOC[hh]); d = d.copy(); w = lambda m: z.w(t, m); wC = t - z.that(z.T[-1] - 1e-5)
    toi = (.36 * em(tau / .3) + .26 * em((tau - z.T[-1] + .6) / .4)) * (1 - em((wC - .3) / .5)); tam = (x * .4 + ox * .6, (dn + dd_) / 2 - 70)
    quang, nen, sau, giu, mat, truoc, tren = [], [], [], [], [], [], []
    H = globals()[f'hinhd{so}'](z, t, tau, w, x, yh, ox, oc, dict(quang=quang, nen=nen, sau=sau, mat=mat, truoc=truoc, tren=tren, giu=giu), h)
    if H: rung = H
    for m, (t0, t1, chieu, det, day, dai) in enumerate(z.chem):
        i0, i1 = z.I[t0], z.I[t1]; v = w(S[i0 + 1]) if i1 > i0 + 1 else w(S[i1]); qua = max(.03, S[i1] - S[i0 + 1] + .03); cuoi = m == len(z.chem) - 1; dd = em((v - qua - (.05 if cuoi else .02)) / (.26 if cuoi else .2)); ke = S[z.I[z.chem[m + 1][1]]] if m + 1 < len(z.chem) else 99
        if v < 0 or dd >= .97 or tau >= ke: continue
        l1 = z.lat(S[i1]); c1 = z.bai[i1][0]; h1 = NGUOC[h] if l1 and so == 4 else h; cu_ = CHIEU.get((h1, z.bai[i0][0] + '>' + c1), (chieu, None)); n1, n2 = kiemd(z.bai[i0][0], z.bai[i0][1] if cu_[1] is None else cu_[1], h1), kiemd(*z.bai[i1][:2], h1); n1 = (n1[0], n1[1], cu_[2]) if len(cu_) > 2 else n1; a1 = (FX, FY) if c1[:2] == 'e:' else ch.CHAN[h1]; xa, ya = z.cho(min(tau, S[i1])); ch_ = cu_[0]
        e, of = g.b3.vetb(n1, n2, ch_, min(1, .4 + .6 * v / qua), dd * .96, det, day * (1 - .8 * dd), dai); lt = l1 and c1[:2] == 'e:'; e = e[:, ::-1] if lt else e; sau.append((e, xa - 2 * (e.shape[1] - 1 - a1[0] - of if lt else a1[0] + of), ya - 2 * (a1[1] + of), 1.1 * (1 - em((dd - .45) / .4)), .55))
    for m, dai in z.dam:
        v = w(m)
        if 0 <= v < .28: n = kiemd(*z.bai[z.I[m]][:2], h); e, of = g.b3.dam_sang((n[0], n[1], 180 if h == 'south' else 0), v / .28, dai * .8); xa, ya = z.cho(z.M[m]); (truoc if h == 'south' else sau).append((e, xa - 2 * (ch.CHAN[h][0] + of), ya - 2 * (ch.CHAN[h][1] + of), 1.05, .5))
    for j, (t0, kieu, p, lon, hy_) in enumerate(z.H):
        v = t - z.that(t0 - 1e-5); hx, hc = z.dcho(t0); hy = z.ddat(t0) - hy_ - hc; cuoi = j == len(z.H) - 1
        if 0 <= v < .055: d = _nhuom(d, (250, 236, 255), .22)
        if 0 <= v < .15: s = co(sao(lon), (.75 if lon else .5) * (.7 + .3 * min(1, v / .05))); tren.append(lambda s=s, hx=hx, hy=hy, v=v: giua(P_(), s, hx, hy, 1 - em((v - .06) / .09)))
        tia(tren, z.that(t0 - 1e-5), t, hx, hy, 60 if cuoi else 32 if lon else 18, 21 + j, 1.7 if cuoi else 1.3 if lon else 1., .55 if cuoi else .32)
        if v >= 0: rung = max(rung, (18 if cuoi else 10 if lon else 5) * math.exp(-v / (.1 if cuoi else .07)))
    cao = dn - yh; bong = [lambda: giua(P_(), _bong(im, .34 * (1 - .5 * min(1, cao / 150))), x + 2 * (128 - ax), dn + 4), lambda: giua(P_(), _bong(d, .32 - .12 * min(1, oc / 90)), ox, dd_ + 5)]; D_ = ('dich', [lambda: dan(P_(), d, ox + r_ - 2 * q[0], dd_ - oc - 2 * q[1])]); N_ = ('nguoi', [hero]); hai = [D_, ('hinh', giu), N_] if dn >= dd_ - 4 or so == 5 else [N_, D_, ('hinh', giu)]
    return dict(lop=[('bong', bong), ('sang', quang), ('hinh', nen), ('sang', sau)] + hai + [('hinh', mat), ('sang', truoc), ('hinh', tren)], toi=toi, tam=tam, rung=rung, nguoi=((c, f, bool(la and ngang), hh), im, x, yh, dn, (ax, ay)), dich=(ox + r_, dd_, oc, z, tau))
# chiều quét của vệt chém khi khác bản ngang: (hướng, 'đoạn đầu>đoạn cuối') -> (chiều, khung bắt đầu hoặc None)
CHIEU = {('south', 'l11>l11'): (1, None), ('south', 'l18>l18'): (1, None), ('south', 'l23>l23'): (-1, None), ('south', 'l7>l7'): (1, 3),
         ('north', 'l12>l12'): (1, None, 280), ('north', 'l1>l1'): (-1, None), ('north', 'l5>l5'): (-1, 2), ('north', 'l8>l8'): (1, None), ('north', 'l10>l10'): (-1, None), ('north', 'l11>l11'): (1, None)}
def khungd(a): so, h, k = a; dat_cat(CATD); return in_ra(canhd(so, h, k), k)


def xoay_neo(im, g_, p, lat=0):      # xoay hình (độ, ngược kim đồng hồ), trả hình + điểm neo mới; lat: lật trên dưới sau khi xoay
    o = im.rotate(g_, Image.NEAREST, expand=True); r = math.radians(g_); dx, dy = p[0] - im.width / 2, p[1] - im.height / 2; q = (o.width / 2 + dx * math.cos(r) + dy * math.sin(r), o.height / 2 - dx * math.sin(r) + dy * math.cos(r)); return (o.transpose(Image.FLIP_TOP_BOTTOM), (q[0], o.height - 1 - q[1])) if lat else (o, q)
def lua_bay(z, tau, m0, m1, dai, cao, uon, day):      # dải sáng theo đường bay thẳng đứng, đuôi uốn sang bên
    a, b = z.M[m0], z.M[m1]; u1 = min(tau, b); u0 = max(a, u1 - dai); D = [z.cho(u) for u in np.linspace(u0, u1, 26)]; return bang_theo([(p[0] + uon * ((1 - i / 25) ** 2 - .2 * math.sin(i / 25 * 6.2)), p[1] - cao) for i, p in enumerate(D)], 0, 0, day)


def hinhd1(z, t, tau, w, x, yh, ox, oc, L, h):
    v = w('bay')
    if v >= 0 and w('dam') < .3:
        e = lua_bay(z, tau, 'bay', 'dam', .34, 90, 78, 10); mo = 1 - em((w('dam') - .06) / .22)
        if e: L['sau'].append((e[0], e[1], e[2], 1.05 * mo, .7))
    v = w('len')
    if v >= 0:      # én xòe cánh, bổ theo hướng chém, chạm đất rồi vút thẳng đi
        wc = w('cham')
        if tau < z.M['cham']: im = dac('mo', int(min(20, 9 + v / .038))); mo = em(v / .1); ax, ay = x + 4, yh - 62; p = (140, 116)
        else: k = min(4, int(wc / .05)); im = dac('en') if wc <= .1 else dac('bay', k); mo = 1 - em((wc - .22) / .26); xc, yc = z.cho(z.M['cham'] + .002); ax, ay = xc, yc - 62 + z.sg * 190 * em(wc / .5) ** 1.3; p = (145, 128)
        if h == 'north': im = im.rotate(180); p = (im.width - 1 - p[0], im.height - 1 - p[1])
        bx, by = ax - 2 * p[0], ay - 2 * p[1]
        if mo > .02: im = im if mo > .98 else mo_(im, mo); L['nen'].append(lambda: dan(P_(), im, bx, by)); L['quang'].append((so_(im) * np.array([.8, .7, 1]), bx, by, (.35 + .7 * (math.exp(-wc / .12) if wc >= 0 else 0)) * mo, 1.7))
    return 0


RC = (127, 86); RR = 63      # tâm, bán kính vòng vàng nhìn thẳng trong ảnh
def vongd(t, pha=0., nong=0.):
    a = np.array(dac('vongd')).astype(float); yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]; d = np.abs((np.arctan2(yy - RC[1], xx - RC[0]) - t * 5 - pha + math.pi) % (2 * math.pi) - math.pi); w_ = np.clip(np.exp(-(d / .42) ** 2)[..., None] * .75 + nong, 0, 1); a[..., :3] = a[..., :3] * (1 - w_ * .8) + np.array([255, 246, 222]) * w_ * .8; return Image.fromarray(a.clip(0, 255).astype(np.uint8))
def manhd(ds, w, x, y, sd, S=1.):
    if not 0 <= w < .62: return
    a = np.array(dac('vongd')); yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]; gg = np.arctan2(yy - RC[1], xx - RC[0]); n = 8; rg = np.random.default_rng(sd); G = rg.uniform(-.3, .3, n); V = rg.uniform(.6, 1.2, n); Q = rg.uniform(60, 230, n) * rg.choice([-1, 1], n)
    for i in range(n):
        g0 = -math.pi + 2 * math.pi * i / n; b = a.copy(); b[~((gg >= g0) & (gg < g0 + 2 * math.pi / n))] = 0; gi = g0 + math.pi / n; cx, cy = RC[0] + RR * math.cos(gi), RC[1] + RR * math.sin(gi); c = Image.fromarray(b).crop((round(cx) - 34, round(cy) - 34, round(cx) + 34, round(cy) + 34)); q = 1 - (1 - w / .62) ** 2.4; c = c.rotate(Q[i] * q, Image.NEAREST); c = co(c, S); go = gi + G[i]; v = 52 * V[i]; px, py = x + 2 * S * (cx - RC[0]) + math.cos(go) * 2 * v * q, y + 2 * S * (cy - RC[1]) + math.sin(go) * 1.5 * v * q + 90 * w * w
        ds.append(lambda c=c, px=px, py=py: giua(P_(), c, px, py, 1 - em((w - .3) / .28)))
def nua_duoi(im, duoi): a = np.array(im); a[RC[1] + 14:] = a[RC[1] + 14:] if duoi else 0; a[:RC[1] + 14] = 0 if duoi else a[:RC[1] + 14]; return Image.fromarray(a)
def hinhd2(z, t, tau, w, x, yh, ox, oc, L, h):      # năm vòng nhìn thẳng, xếp thành đường hầm; nửa trên luôn nằm sau người để không che mặt
    r = 0; wn = w('no'); XV = XG - LEDT[2] / 2; dn = z.dat(float(z.X(tau))); V = sorted(enumerate(VONG), key=lambda q: z.dat(q[1][1]))
    for o_, (j, (m, xm)) in enumerate(V):
        S_ = .6 + .075 * o_; v = w(m) - .03; yg = z.dat(xm); y = yg - 14 - 126 * S_ + 2 * math.sin(t * 4 + j); wv = wn - .055 * (j - 4)
        if v < 0: continue
        bx, by = XV - 2 * S_ * RC[0], y - 2 * S_ * RC[1]
        if wv < 0:
            qua = tau >= z.M['bay'] and float(z.X(tau)) > xm; nong = .55 * em((tau - z.M['ngam'] + .1) / .25) * (.5 + .5 * math.sin(t * 22 - j * 1.1)) * (tau < z.M['bay'])
            if qua: u = next((u for u in np.linspace(z.M['bay'], z.M['den'], 60) if float(z.X(u)) > xm), z.M['den']); nong = .95 * math.exp(-(t - z.that(u)) / .16) + .25
            im = vongd(t, j, max(nong, .95 * math.exp(-max(0, v - .12) / .08)))
            if v < .15:      # mũi kiếm vẽ vòng: hiện dần theo góc, đầu nét có sao sáng
                a = np.array(im); yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]; s0 = math.pi / 2 if j % 2 else -math.pi / 2; gg = ((np.arctan2(yy - RC[1], xx - RC[0]) - s0) * (-1) ** j) % (2 * math.pi); gd = 2 * math.pi * em(v / .15); a[gg > gd] = 0; im = Image.fromarray(a); ga = s0 + (-1) ** j * gd; L['tren'].append(lambda ga=ga, y=y, S_=S_: giua(P_(), co(sao(1), .6), XV + 2 * S_ * RR * math.cos(ga), y + 2 * S_ * RR * math.sin(ga)))
            sau_ = yg <= dn + 2; d_ = nua_duoi(im, 1) if not sau_ else None; t_ = im if sau_ else nua_duoi(im, 0); im, t_ = co(im, S_), co(t_, S_)
            L['nen'].append(lambda im=t_, bx=bx, by=by: dan(P_(), im, bx, by)); L['quang'].append((so_(im) * np.array([1, .8, .7]), bx, by, .2 + .55 * nong, 1.3))
            if not sau_: L['mat'].append(lambda im=co(d_, S_), bx=bx, by=by: dan(P_(), im, bx, by))
        else:
            manhd(L['nen'], wv, XV, y, 40 + j, S_); r = max(r, 4 * math.exp(-wv / .06))
            if wv < .1: L['quang'].append((so_(co(vongd(t, j, 1.), S_)), bx, by, 1.2 * (1 - wv / .1), 2.4))
    if w('bay') >= 0 and wn < .34:
        e = lua_bay(z, tau, 'bay', 'den', .5, 96, 0, 9 if wn < 0 else max(2, int(9 - 7 * em(wn / .3)))); mo = 1 - em((wn - .08) / .24)
        if e: L['sau'].append((e[0], e[1], e[2], 1.1 * mo, .9))
    return r


def hinhd3(z, t, tau, w, x, yh, ox, oc, L, h):      # ba lưỡi trăng nằm ngang chắn đường địch, hút về kiếm, bật ra một nhát khổng lồ
    wh = w('hut')
    for j, (m, xm, s, vm) in enumerate(LUOI):
        v = w(m)
        if v < 0: continue
        k_ = em((wh - .04 * (2 - j)) / .36); xv, yv = XG - 6, z.dat(xm) - 62
        if k_ >= .99: continue
        n = kiemd('l7', 12, h); bx, by = x + 2 * (n[0] - ch.CHAN[h][0]), yh + 2 * (n[1] - ch.CHAN[h][1]); im = dac('luoi', 1 + int(t / .045 + 6 * j) % 19).rotate(-90 * z.sg, Image.NEAREST, expand=True); s_ = s * (1 - .72 * k_); im = co(im, s_) if s_ < .99 else im; px, py = xv + (bx - xv) * k_ ** 1.4, yv + (by - yv) * k_ - 40 * math.sin(math.pi * k_)
        if v < .13: A = np.array(im); a_ = int(A.shape[1] * (.1 + .85 * v / .13)); A[:, a_:] = 0; im = Image.fromarray(A if j % 2 else A[:, ::-1])
        wv = w(vm); nong = .9 * math.exp(-wv / .12) if wv >= 0 else 0; nong = max(nong, math.exp(-v / .1)); lac = 5 * math.sin(wv * 60) * math.exp(-wv / .09) if wv >= 0 else 0
        L['nen'].append(lambda im=im, px=px, py=py, lac=lac: giua(P_(), im, px, py + lac)); L['quang'].append((so_(im) * np.array([.85, .75, 1]), px - im.width, py + lac - im.height, .28 + .7 * nong, 1.5))
    v = w('e1') + .035
    if v >= 0:
        xa, ya = z.cho(z.M['e1']); mo = 1 - em((v - .68) / .16)
        if v < .4: im = dac('dai'); n = v / .085
        else: im = dac('tan', [3, 5, 6, 7, 8, 9, 10, 11, 12, 13][min(9, int((v - .4) / .045))]); n = 5
        if n < 1: a = np.array(im); yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]; a[((xx - 13) / 220 + (162 - yy) / 158) / 2 > .1 + .95 * n] = 0; im = Image.fromarray(a)
        im = co(im, .86); im, p = xoay_neo(im, -50 if h == 'south' else 130, (168 * .86, 112 * .86)); dx = 70 * em((v - .06) / .7); bx, by = XG + 14 - 2 * p[0], z.ddat(z.M['e1']) - 62 + z.sg * (10 + dx) - 2 * p[1]
        if mo > .02: im = im if mo > .98 else mo_(im, mo); L['nen'].append(lambda: dan(P_(), im, bx, by)); L['quang'].append((so_(im) * np.array([1, .8, .95]), bx, by, (.3 + .8 * math.exp(-v / .12)) * mo, 2.))
    return 0


def hinhd4(z, t, tau, w, x, yh, ox, oc, L, h):
    v = w('nem') - .03; wb = w('b1') + .04; sg = z.sg
    if v < 0: return 0
    cx, cy = XG, z.dat(1.0) - 78; h0 = z.cho(z.M['nem']); hx, hy = h0[0], h0[1] - 70 + sg * 26; vg = w('goi'); NEM = .15; p0_ = math.pi / 2 if sg > 0 else -math.pi / 2; sau_dich = sg > 0
    def cho_kiem(u):
        if u < NEM: q = u / NEM; return hx + (cx - hx) * q + 22 * math.sin(math.pi * q), hy + (cy - sg * 34 - hy) * q, 1
        ph = p0_ + (u - NEM) * 2 * math.pi / .36; return cx + 118 * math.cos(ph), cy - 34 * math.sin(ph) + 26 * math.sin((u - NEM) * 5.2 + 1.2), 0 if math.sin(ph) > 0 else 1
    if wb < 0:
        k_ = 1 + v / .5 * 19; im = dac('vao', int(k_)) if k_ < 20 else dac('xoay', 1 + int((v - .5) / .034) % 10); siet = em((tau - z.M['bat']) / .4) if tau > z.M['bat'] else 0; im = co(im, 1 - .16 * siet, 1.) if siet > .02 else im
        if k_ < 6: im = im.crop((0, 40, 128, 172)).rotate(-90 * sg, Image.NEAREST, expand=True); im = co(im, 1., min(1., abs(cy - hy) / 2 / im.height + .12)); bx, by = cx - im.width, (hy if sg > 0 else hy - 2 * im.height); L['nen'].append(lambda: dan(P_(), im, bx, by)); L['quang'].append((so_(im) * np.array([1, .8, .7]), bx, by, .22, 1.3))
        else:
            bx, by = cx - im.width, cy - 168; a = np.array(im); tr = a.copy(); l = a[..., :3].astype(int); tim = l[..., 2] > l[..., 0] * .95; sa = a.copy(); sa[~tim] = 0; tr[tim] = 0; A, B_ = Image.fromarray(sa), Image.fromarray(tr); L['nen'].append(lambda: dan(P_(), A, bx, by)); L['giu'].append(lambda: dan(P_(), B_, bx, by)); L['quang'].append((so_(im) * np.array([1, .8, .7]), bx, by, .22, 1.3))
        if tau < z.M['bat']:
            p1, p0 = cho_kiem(v), cho_kiem(max(0, v - .012)); gg = math.degrees(math.atan2(p1[0] - p0[0], -(p1[1] - p0[1]))) if v > .012 else (180 if sg > 0 else 0); px, py, tr_ = p1
            if vg > 0: q = min(1, vg / .15); s0 = cho_kiem(v - vg); tx, ty = x + (-40 if h == 'north' else 40), yh - 76; px, py = s0[0] + (tx - s0[0]) * q, s0[1] + (ty - s0[1]) * q - 40 * math.sin(math.pi * q); gg = 270 + 360 * q; tr_ = 1
            else:
                D = [cho_kiem(max(0, v - .1 + .1 * j / 12))[:2] for j in range(13)]; e = bang_theo(D, 0, 0, 5)
                if e: L['truoc' if tr_ else 'sau'].append((e[0], e[1], e[2], .95, .7))
            s = kiem_roi(gg); u_ = math.radians(gg); L['giu' if tr_ else 'nen'].append(lambda: dan(P_(), s, px - 110 - 40 * math.sin(u_), py - 110 + 40 * math.cos(u_)))
    else:      # lụa xòe về phía địch (cô đã quay ngược lại)
        im = dac('lua2') if wb < .14 else mem_mep(dac('bung', 1 + (wb - .14) / .055), 22); mo = 1 - em((wb - .85) / .14); n = wb / .1; a = np.array(im)
        if n < 1: yy, xx = np.mgrid[:172, :256]; a[np.hypot(xx - 38, yy - 118) > 40 + 210 * n] = 0
        im = co(Image.fromarray(a), .86); im, p = xoay_neo(im, 58, (38 * .86, 118 * .86), h == 'north'); xa, ya = z.cho(z.M['b1']); xt = (xa + cx) / 2; bx, by = xt - 2 * p[0] + 10, ya - 60 + sg * 10 - 2 * p[1] - sg * 44 * em((wb - .1) / .6)
        if mo > .02: im = im if mo > .98 else mo_(im, mo); L['nen'].append(lambda: dan(P_(), im, bx, by)); L['quang'].append((so_(im) * np.array([1, .8, .6]), bx, by, (.16 + .8 * math.exp(-wb / .1)) * mo, 1.8))
    return 0


def hinhd5(z, t, tau, w, x, yh, ox, oc, L, h):      # hoa sen giống hệt bản ngang, chỉ đổi chỗ
    X_, Y_ = g.X0, g.Y0; g.X0, g.Y0 = XG - .5 * MX, z.dat(.5)
    try: r = hinh5(z, t, tau, w, x, yh, ox, oc, L)
    finally: g_y = g.Y0; g.X0, g.Y0 = X_, Y_
    for k_ in ('nen', 'giu', 'tren', 'mat'): L[k_][:] = [(lambda f=f: _voi(f, XG - .5 * MX, g_y)) for f in L[k_]]      # hàm vẽ chạy sau nên phải nhớ chỗ
    return r
def _voi(f, X_, Y_):
    a = g.X0, g.Y0; g.X0, g.Y0 = X_, Y_
    try: f()
    finally: g.X0, g.Y0 = a


if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    so = int(sys.argv[1]); z = BaiD(so, 'south'); n = int(z.het / DT); N = int(os.environ.get('NHAN', 6)); W, H = CATD[2] - CATD[0], CATD[3] - CATD[1]
    if len(sys.argv) > 2:
        h = sys.argv[2]; I = list(range(*[int(v) for v in sys.argv[3].split(':')])) if ':' in sys.argv[3] else [int(v) for v in sys.argv[3].split(',')]
        with ProcessPoolExecutor(N) as ex: A = list(ex.map(khungd, [(so, h, min(v, n - 1)) for v in I]))
        k = 1 if len(I) <= 6 else .5; c = 3 if len(I) <= 6 else 8; w_, h_ = int(W * k), int(H * k); V = Image.new('RGB', (c * w_, -(-len(I) // c) * h_))
        for j, a in enumerate(A): V.paste(a.resize((w_, h_), Image.LANCZOS) if k < 1 else a, (j % c * w_, j // c * h_)); ImageDraw.Draw(V).text((j % c * w_ + 4, j // c * h_ + 4), str(I[j]), fill='red')
        V.save(sys.argv[4]); print(so, h, n, 'khung', {m: round(z.that(v) / DT) for m, v in z.M.items()}); sys.exit()
    with ProcessPoolExecutor(N) as ex: A = list(ex.map(khungd, [(so, h, k) for k in range(n) for h in ('south', 'north')], chunksize=4))
    T = [Image.new('RGB', (2 * W + 6, H), (20, 18, 24)) for _ in range(n)]; [T[i // 2].paste(a, (i % 2 * (W + 6), 0)) for i, a in enumerate(A)]
    rg = np.random.default_rng(1); q = np.concatenate([np.array(a).reshape(-1, 3)[rg.integers(W * H, size=1600)] for a in A[::3]]); s = np.concatenate([(lambda v: v[v[:, 3] > 0][:, :3])(np.array(v).reshape(-1, 4)) for v in (nguoid('l1', 0, 'south')[0], nguoid('l1', 12, 'south')[0], nguoid('l9', 10, 'south')[0], nguoid('l1', 12, 'north')[0], _khung_dt('j1', 3, 'south')[0], _khung_dt('j1', 3, 'north')[0], _dau('nga2', 5, 'west')[0])]); s = s[rg.integers(len(s), size=70000)]
    bm = Image.fromarray(np.concatenate([q, s]).astype(np.uint8)[None]).quantize(255, kmeans=3); B_ = [a.quantize(palette=bm, dither=0) for a in T]; rn.luu((B_, f'gen_ai/tong_hop/kiem_nu_b3_chieu{so}_doc.gif', 30)); print(so, n, 'khung', round(z.het, 2), 'giây')
