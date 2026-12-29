"""Rìu nữ chiêu 3 "Lên Mây", bản dựng ba hướng (24/12, user duyệt bản phác mượt hướng ngang: "Đạt, dựng thật"). Hướng ngang = tools/phac_riu_nu_map3.py; ở đây thêm hướng xuống / lên cùng nhịp, cùng hiệu ứng, xếp trước sau theo chiều sâu.
   Người: tools/chieu_riu_nu_may.py. python tools/gif_chieu_riu_nu_may.py [khung,.. ảnh soi [east|south|north]]"""
import os, sys; sys.path.insert(0, 'tools')
import phac_riu_nu_map3 as m3
from phac_riu_nu_map3 import *
from phac_riu_nu_map3 import _k, _nhuom, _khung_dt, _bong
C1, C2, C3, DAP, DAT = m3.C1, m3.C2, m3.C3, m3.DAP, m3.DAT; HK = .7      # độ cao thu lại khi nhìn dọc
# (giây bắt đầu, bộ, khung, khung lấy vệt chém)
S1, S2, B1, B2 = 'm_leo/south_1', 'm_chot/south_1', 'm_leo3/north_2', 'm_chot/north_2'
BL = B1 + '~'      # ~ = lật ngang: nhát hất thứ ba cũng ở bên có đối thủ
def day(t0, buoc, bo, ks): return [(round(t0 + i * buoc, 4), bo, k, None) for i, k in enumerate(ks)]
NU3 = {'south': day(0, .04, 'm_chay/south_1', range(2, 11)) + [(.36, S1, 5, None), (.42, S1, 6, None), (.48, S1, 7, None), (.545, S1, 11, None)] + day(.67, .045, S1, range(12, 17)) + [(.895, S1, 21, None), (.95, S1, 22, None), (1., S1, 23, None), (1.06, S1, 24, None), (1.14, S1, 25, None), (1.25, S1, 29, None), (1.36, S1, 30, None)]
                + day(1.41, .04, S2, range(8, 21)) + [(1.93, S2, 23, None)] + day(2.0, .055, S2, range(24, 41)),
       'north': day(0, .04, 'm_chay/north_1', range(2, 11)) + [(.36, B1, 3, None), (.42, B1, 5, None), (.46, B1, 7, None), (.5, B1, 8, None), (.55, B1, 10, None), (.635, B1, 11, None), (.68, B1, 12, None), (.74, B1, 13, None), (.81, B1, 14, None), (.885, B1, 15, None), (.92, B1, 16, None), (.955, B1, 20, None), (1.01, BL, 21, None), (1.055, BL, 23, None), (1.1, BL, 25, None), (1.15, BL, 27, None), (1.2, BL, 28, None), (1.25, BL, 30, None), (1.32, BL, 31, None)]
                + day(1.4, .083, B2, range(8, 14)) + [(1.9, B2, 14, None), (1.935, B2, 15, None), (1.98, B2, 17, None), (2.04, B2, 18, None)] + day(2.1, .055, B2, range(19, 37))}
A1, A2, D1, D2 = 'd_do/north_2', 'd_roi/north_2', 'd_do/south_2', 'd_roi/south_2'
DI3 = {'south': [(0, 'chay', 0, None), (C1 - .2, A1, 2, None), (C1 - .15, A1, 3, None)] + day(C1 - .08, .05, A1, range(6, 11)) + [(C2 - .12, A1, 11, None), (C2 - .07, A1, 12, None), (C2 - .025, A1, 13, None), (C2 + .015, A1, 16, None), (C2 + .07, A1, 17, None), (C2 + .13, A1, 18, None), (C2 + .19, A1, 23, None), (C2 + .24, A1, 24, None), (C2 + .28, A1, 25, None)] + day(C3 - .03, .11, A1, range(28, 33)) + day(DAP, .034, A2, range(4, 10)) + day(DAP + .204, .05, A2, range(10, 41)),
       'north': [(0, 'chay', 0, None), (C1 - .2, D1, 2, None), (C1 - .15, D1, 3, None)] + day(C1 - .08, .055, D1, range(6, 10)) + [(C2 - .15, D1, 10, None), (C2 - .1, D1, 11, None), (C2 - .06, D1, 12, None), (C2 - .015, D1, 15, 14), (C2 + .05, D1, 16, None), (C2 + .12, D1, 20, None), (C2 + .17, D1, 21, None), (C2 + .21, D1, 23, None), (C2 + .26, D1, 25, None)] + day(C3 - .03, .11, D1, range(28, 33)) + day(DAP, .034, D2, range(4, 10)) + day(DAP + .204, .05, D2, range(10, 41))}
for L in (*NU3.values(), *DI3.values()): assert all(a[0] < b[0] for a, b in zip(L, L[1:])), [x[:3] for x in L]
# vệt chém của cô: (lúc hiện, bộ, khung lấy vệt, lật, lệch x, lệch y tính theo điểm ảnh gốc từ chân)
VT = {'south': [(.525, S1, 8, 0, 0, 0), (.55, S1, 9, 0, 0, 0), (.89, S1, 17, 0, 0, 0), (1.23, S1, 26, 0, 0, 0), (1.255, S1, 27, 0, 0, 0), (1.92, S2, 21, 0, 0, 0)],
      'north': [(.525, S1, 8, 0, 0, -24), (.55, S1, 9, 0, 0, -24), (1.23, S1, 26, 0, 0, -24), (1.255, S1, 27, 0, 0, -24), (1.92, S2, 21, 0, 6, -34)]}
CHAN = {'south': 184, 'north': 216}
# đất dưới chân: cô / đối thủ (y trên ảnh), chỗ đứng ngang
XG, XD = 598, 678
YN = {'south': PC([0, .36, C1, C2, C3, DAP - .3, DAP, DAT, 9], [366, 412, 422, 416, 422, 416, 432, 440, 440]), 'north': PC([0, .36, C1, C2, C3, DAP - .3, DAP, DAT, 9], [636, 590, 580, 586, 580, 586, 574, 568, 568])}
YD = {'south': PC([0, .38, C1, C1 + .2, C2, C2 + .2, C3, C3 + .25, DAP, DAT, DAT + .4, 9], [680, 552, 536, 546, 532, 544, 534, 546, 540, 552, 566, 566]), 'north': PC([0, .38, C1, C1 + .2, C2, C2 + .2, C3, C3 + .25, DAP, DAT, DAT + .4, 9], [396, 446, 460, 452, 464, 454, 462, 452, 458, 448, 438, 438])}
DAYC = {'south': 392, 'north': 398}


def nguoi(P, bo, k, x, y, d, am_=0., mau=VANG):      # chân giữa x=128
    lat = bo[-1] == '~'; a, _ = tach(bo.rstrip('~'), k); a = ImageOps.mirror(a) if lat else a; a = _nhuom(a, mau, am_) if am_ > .02 else a; dan(P, a, round(x) - 256, round(y) - 2 * d)
def cat_vet(bo, kv):      # vệt chém: bỏ hoa trắng và bụi AI vẽ ở mũi dưới
    if ('cv', bo, kv) not in _k:
        v = tach(bo, kv)[1]
        if v is not None and bo == S2: v = v.copy(); v.paste((0, 0, 0, 0), (0, 199, 256, 256))
        _k[('cv', bo, kv)] = v
    return _k[('cv', bo, kv)]
def vets(P, L, t, X_, Y_, Z_, d, dai=.24, mo=1.):
    for s, bo, k, kv in L:
        if kv is not None and 0 <= t - s < dai and cat_vet(bo, kv) is not None: v = cat_vet(bo, kv); m = mo * (1 - tron(t - s, .03, dai)); y = round(Y_(s) - Z_(s)) - 2 * d; quang(P, v, X_ - 256 + v.width, y + v.height, .5 * m, 5); dan(P, v, X_ - 256, y, m)
def vet_co(P, H, t, dai=.25):
    for s, bo, kv, lat, dx, dy in VT[H]:
        if 0 <= t - s < dai: v = cat_vet(bo, kv); v = ImageOps.mirror(v) if lat else v; m = 1 - tron(t - s, .04, dai); x = XG - 256 + 2 * dx; y = round(YN[H](s) - ZN(s) * HK) - 2 * 184 + 2 * dy; quang(P, v, x + v.width, y + v.height, .6 * m, 5); dan(P, v, x, y, m)
def bong3(P, x, y, z, r=1.):      # như bong_dat nhưng đất ở y
    bong_dat(P, x, z, r) if 0 else giua(P, _bd(z, r), x, y + 2, .8 * (1 - .45 * min(1, z / 300)))
def _bd(z, r):
    if 'bd' not in _k: bong_dat(Image.new('RGBA', (8, 8)), 0, 0)
    k = 1 - .45 * min(1, z / 300); return _k['bd'].resize((int(60 * k * r), int(20 * k * r)), 0)
def cot4(P, w, x, tren, duoi):      # cột sáng của map3 nhưng chân cột ở `duoi`
    g = m3.GY; m3.GY = duoi; cot3(P, w, x, tren); m3.GY = g


def doc(P, t, H, quai_=False):      # cả trận nhìn dọc, xếp theo chiều sâu
    zn, zd = ZN(t) * HK, ZD(t) * HK; yn, yd = YN[H](t), YD[H](t); L = []; them = lambda d, f: L.append((d, f)); d_ = CHAN[H]; XX = [(XD, 1.)] if not quai_ else [(XD - 42, .88), (XD + 34, 1.), (XD + 110, .94)]
    bong3(P, XG, yn, zn)
    for i, (x, r) in enumerate(XX): bong3(P, x, yd + 7 * (i % 2) * quai_, zd * r)
    for i, (s, z) in enumerate(BUOC):      # bậc mây dưới chân
        so = .5 if i < 3 else DAP - s - .02; them(yn - 1, lambda s=s, z=z, i=i, so=so: may3(P, t - s, XG - 2, YN[H](s) - z * HK + 6, i % 2, so))
        if not quai_: them(yd - 1, lambda s=s, z=z, i=i, so=so: may3(P, t - s - .02, XD + 4, YD[H](s) - z * HK + 6, 1 - i % 2, so))
    b, k = [(q[1], q[2]) for q in NU3[H] if t >= q[0] - 1e-6][-1]; them(yn, lambda: nguoi(P, b, k, XG, yn - zn, d_)); them(yn + (.4 if H == 'south' else -.4), lambda: vet_co(P, H, t))
    if not quai_:
        e, j = [(q[1], q[2]) for q in DI3[H] if t >= q[0] - 1e-6][-1]; nong = .28 * np.exp(-(t - DAP) / .1) if t >= DAP else 0; them(yd + (.4 if H == 'north' else -.4), lambda: vets(P, DI3[H], t, XD, YD[H], lambda s: ZD(s) * HK, 208, .2, .8))
        if e == 'chay': a, q = _khung_dt('chay', int(t * 24), {'south': 'north', 'north': 'south'}[H]); them(yd, lambda: dan(P, a, XD - 2 * q[0], round(yd) - 2 * q[1]))
        else: them(yd, lambda: nguoi(P, e, j, XD, yd - zd, 208, nong, (255, 240, 200)))
    else:
        for i, (x, r) in enumerate(XX):
            z = float(ZD(t - .025 * i)) * HK * r; y = yd + 7 * (i % 2); x = x + (1 - tron(t, 0, C1 - .06)) * (-40, 6, 44)[i] + 5 * np.sin(3 * t + i) + (-20, 4, 24)[i] * tron(t, DAT, DAT + .3); them(y - 1, lambda x=x, y=y, z=z, i=i: may3(P, t - C1 - .05 - .03 * i, x, y - z + 14, i % 2, DAP + .02 - C1))
            u = min([t - h - .03 * i for h in (C1, C2, C3, DAP) if t >= h + .03 * i] or [9]); g = t - DAT - .02 * i; pu = 6 + min(3, int(g / .08)) if g > 0 else (2 + min(2, int(u / .09))) if u < .27 or t > DAP else None; a = quai(i, int(t * 9 + i) % 4 if pu is None else pu, pu is not None); q = .25 * np.exp(-u / .1); a = _nhuom(a, (255, 238, 196), q) if q > .03 else a; them(y, lambda a=a, x=x, y=y, z=z: dan(P, a, round(x) - 96, round(y - z) - 130))
    giu = max(yn, yd) + 1
    for s in (C1, C2, C3): them(giu, lambda s=s: lua3(P, 'no', t - s, (XG + XD) / 2 + 12, (YN[H](s) + YD[H](s)) / 2 - ZN(s) * HK - (52 if H == 'south' else 74), .3, .7, 4.5))
    them(yd - .6, lambda: cot4(P, t - DAP - .05, XD + 2, DAYC[H] - 116, int(YD[H](DAT)) + 6)); them(giu + 1, lambda: lua3(P, 'song', t - DAT + .02, XD, yd - 22, .74, .92)); them(yd + .5, lambda: lua3(P, 'nol', t - DAT, XD + 2, yd - 84, .5, .95))
    for _, f in sorted(L, key=lambda q: q[0]): f()


def khung_h(k, H):
    if H == 'east': return khung3(k)
    t = k * D3; hai = t >= T1; u = min(t - T1 if hai else t, T1 - .02); m = nen_map(); P = m.copy(); cong3(P, u, C3 - .08, C3 + .24, DAT + .2, XD, DAYC[H])
    khach(P, 'moc_gay_nam', 5, int(t * 12), round(395 + 46 * u), 410, 1); khach(P, 'tho_dan_nu', 5, int(t * 12), round(884 - 46 * u), 424); doc(P, u, H, hai); dx, dy = (round(q) for q in rung3(u))
    if dx or dy: P = Image.fromarray(np.pad(np.array(P), ((12, 12), (12, 12), (0, 0)), mode='edge')[12 - dy:732 - dy, 12 - dx:1292 - dx])
    return P.convert('RGB')
O = {'east': (384, 1000), 'south': (424, 864), 'north': (424, 864)}; TEN = {'east': 'ngang', 'south': 'xuống', 'north': 'lên'}
def khung_ba(k):
    W = Image.new('RGB', (616 + 440 + 440, 620)); x = 0
    for H, (a, b) in O.items(): W.paste(khung_h(k, H).crop((a, 14, b, 634)), (x, 0)); ImageDraw.Draw(W).text((x + 12, 8), ('Đánh quái, ' if k * D3 >= T1 else 'Đánh người, ') + TEN[H], font=F2, fill=(255, 224, 130), stroke_width=3, stroke_fill=(20, 12, 10)); x += b - a
    return W
BM4 = 'gen_ai/ket_qua/tho/rnu8/bang_mau_ba.png'
def khung_baq(k): return khung_ba(k).quantize(palette=_k['bm4'] if 'bm4' in _k else _k.setdefault('bm4', Image.open(BM4)), dither=0)
def _soi(v): return khung_h(*v)


if __name__ == '__main__':
    n = int((T1 + T2) / D3); soi = len(sys.argv) > 2
    if soi:
        I = [int(x) for x in sys.argv[1].split(',')]; H = sys.argv[3]
        with ProcessPoolExecutor(5) as ex: L = list(ex.map(_soi, [(k, H) for k in I]))
        V = Image.new('RGB', (6 * 310, -(-len(L) // 6) * 420))
        for j, a in enumerate(L): V.paste(a.crop((424, 14, 864, 634)).resize((298, 420), Image.LANCZOS), (j % 6 * 310, j // 6 * 420)); ImageDraw.Draw(V).text((j % 6 * 310 + 4, j // 6 * 420 + 2), str(I[j]), font=F2, fill='yellow')
        V.save(sys.argv[2])
    else:
        m3.BM3 = BM4
        with ProcessPoolExecutor(11) as ex:
            M = list(ex.map(khung_ba, [30, 52, 72, 98, 114, 135, 196, 215, 250, 284])); V = Image.new('RGB', (1496, 620 * len(M))); [V.paste(a, (0, 620 * j)) for j, a in enumerate(M)]; luu_bang(V); L = list(ex.map(khung_baq, range(n), chunksize=4))
        with ProcessPoolExecutor(2) as ex: list(ex.map(rn.luu, [(L, f'gen_ai/tong_hop/riu_nu_chieu3_3huong{e}.gif', ms) for e, ms in (('', 20), ('_cham', 60))]))
