"""Rìu nữ chiêu 4 "Búng Rìu", bản theo ý user 24/12: "thích cái cũ hơn, chỉ cần thêm hiệu ứng 5 màu tụ lại lúc búng tay ở bản mới". Hướng ngang = nguyên bản phác cũ (tools/phac_riu_nu_bung.py) + hạt năm màu hút về lưỡi rìu + năm lưỡi sáng xoáy ra.
   Hướng xuống / lên: dáng của tools/gif_chieu_riu_nu_bung.py, hiệu ứng kiểu bản cũ (KHÔNG nổ lớn, vệt khổng lồ, cột sáng, đất nứt, khựng khung). python tools/gif_chieu_riu_nu_bung_chot.py [khung,.. ảnh soi east|south|north]"""
import sys; sys.path.insert(0, 'tools')
import gif_chieu_riu_nu_bung as g6
from gif_chieu_riu_nu_bung import *
from gif_chieu_riu_nu_bung import _k, _nhuom, _khung_dt, _ma


def tu(P, t, x, y, sau):      # trước lúc búng: năm dòng sáng năm màu xoáy hút về lưỡi rìu, năm viên đá sáng dồn lên
    a = KENG - .55; tap = tron(t, KENG - .45, KENG) * (1 - tron(t, KENG + .1, KENG + .5))
    if not a < t < KENG + .5: return
    for i in range(0 if sau else 5): b = _k.setdefault(('cham', i), Image.new('RGBA', (30, 30))); b.paste(MAU4[MAU5[i]] + (255,), (12, 12, 18, 18)); quang(P, b, x + GOC5[i][0], y + GOC5[i][1], 1.2 * tap, 5)
    if t >= KENG or not sau: return      # dòng sáng nằm sau người, quầng đá nằm trên lưỡi rìu
    W = Image.new('RGBA', (400, 400)); D = ImageDraw.Draw(W); r_ = np.random.default_rng(3); N = 46
    for i, c in enumerate(MAU5):      # mỗi dòng: đầu sáng to, đuôi mảnh dần theo đường xoắn
        dau = (t - a - .02 * i) / (.5 - .02 * i)
        for j in range(N):
            v = dau - .4 * j / N; l1, l2, l3 = r_.random(3)
            if not 0 < v < 1: continue
            e = v ** 1.6; r = 186 * (1 - e) + 8 + 10 * (l1 - .5) * (j / N) * 2; g = np.deg2rad(72 * i - 90) + 3.4 * e + .25 * (l2 - .5) * j / N; k = (1 - j / N); q = 2 * (1 + round(2.4 * k)); px, py = 200 + r * np.cos(g), 200 + .82 * r * np.sin(g); px, py = int(px) // 2 * 2, int(py) // 2 * 2; m = tron(v, 0, .15) * (.25 + .75 * k); col = np.array(MAU4[c]) * (1 - .55 * k ** 3) + 255 * .55 * k ** 3; D.rectangle((px - q // 2, py - q // 2, px + q // 2 - 1, py + q // 2 - 1), fill=tuple(int(z) for z in col) + (int(255 * m),))
    quang(P, W, x, y, 1.1, 6); giua(P, W, round(x), round(y), 1.)
def xoay5(P, t, x, y): lon(P, 'Lno5', t - KENG - .01, x, y, .68, 10, .97)      # năm lưỡi sáng năm màu xoáy ra, luôn nằm sau người


def doc2(P, t, H, quai_):      # hướng xuống / lên, xếp trước sau theo chiều sâu
    x, y = cho_nu(H, t); xd, yd = cho_di(H, t); L = []; them = lambda d, f: L.append((d, f)); b, k = tai(NU6[H], t); cao = 40 if b in (S2, M1, S3) and H5[3] + .2 <= t < H5[4] else 0; bong6(P, x, y + g6.chan6(H, b, k, cao), 1 - .3 * (cao > 0))
    qy_ = cho_nu(H, 1.)[1] + (112 if H == 'south' else -112); trung = lambda i: cho_di(H, H5[i]) if not quai_ else (690, qy_)
    them(0 if H == 'north' else y - 1, lambda: xe(P, t - MO + .44, x + 62)); them(y, lambda: nguoi6(P, b, k, x, y, NEO[H]))
    if not quai_:
        bong6(P, xd, yd); e, j = tai(DI6[H], t); n_, mau = (.34 * tron(t, KENG + .08, KENG + .13) * np.exp(-(t - KENG - .08) / .14), (255, 240, 214)) if t > KENG + .08 else (0, VANG)
        for i in range(5):
            if 0 <= t - H5[i] - .02 < .3: n_, mau = (.3 if i < 2 else .5) * np.exp(-(t - H5[i] - .02) / .07), MAU4[MAU5[i]]
        if t >= KENG + .06: b2, k2 = tai(DI6[H], KENG + .12); a = tach(b2, k2)[0]; them(yd - .4, lambda: tan_bui(P, a, round(xd) - 256, round(yd) - 416, t - KENG - .08))
        if e == 'chay': c, q = _khung_dt('chay', int(t * 24), {'south': 'north', 'north': 'south'}[H]); them(yd, lambda: dan(P, c, round(xd) - 2 * q[0], round(yd) - 2 * q[1]))
        else: them(yd, lambda: nguoi6(P, e, j, xd, yd, (128, 208), 0, n_, mau))
        con = 1 - .05 * sum(t >= h for h in H5[:2]) - .07 * sum(t >= h for h in H5[2:]); d = con * (1 - .5 * tron(t, KENG + .1, KENG + .16)); them(9999, lambda: mau_(P, xd, yd - 172, d, con * (1 - .5 * tron(t, KENG + .55, KENG + 1.05)) if t > KENG else con))
    else:
        for loai, qx, qy, z, pu, n_, mau, hien, yeu, w, d, m_, j in g6.bay_quai(H, t):
            if hien > .15: bong6(P, qx, qy, .9 * hien)
            a = quai(loai, int(t * 9 + j) % 4 if pu is None else pu, pu is not None); a = _nhuom(a, mau, n_) if n_ > .03 else a; X0, Y0 = round(qx) - 96, round(qy - z) - 130
            if hien > .02: them(qy, lambda a=a, X0=X0, Y0=Y0, hien=hien: dan(P, a, X0, Y0, hien))
            if w > 0: them(qy - .4, lambda l=loai, X0=X0, Y0=Y0, w=w, yeu=yeu: tan_bui(P, quai(l, 2, True), X0, Y0, w, lech=0 if yeu else 30))
            if not yeu or hien > .5: them(9999, lambda qx=qx, qy=qy, z=z, d=d, m_=m_: mau_(P, qx, qy - z - 104, d, m_, 48))
    tr = max(y, yd) + 60; them(y + (.3 if H != 'north' else -.3), lambda: vet6(P, H, t)); them(tr, lambda: (kham2(P, H, t), da6(P, H, t)))
    for i in range(5):
        if 0 <= t - H5[i] < .8: hx, hy = trung(i); hx -= 8; hy -= (84, 66, 62, 44, 60)[i]; them(tr + 1, lambda i=i, hx=hx, hy=hy: (no4(P, MAU5[i], t - H5[i] - .02, hx, hy, .9), lua3(P, 'no', t - H5[i], hx, hy, .24, .75, 4)))
    if 0 <= t - H5[4] < .6: hx, hy = trung(4); them(tr + 1, lambda: lua3(P, 'nol', t - H5[4] - .02, hx, hy - 92, .5, .8))
    def vong():
        w = t - KENG
        for i, c in enumerate(MAU5):
            v = w - .02 - .075 * i
            if 0 <= v < .72: a = _nhuom(noi('vong', 9 * (v / .72) ** .8), MAU4[c], .62); m = tron(v, 0, .05) * (1 - tron(v, .4, .72)); quang(P, a, x + 20, y - 4, 1.1 * m, 6); giua(P, a, round(x + 20), round(y - 4), m)
    them(-1, vong); them(tr + 2, lambda: (lua3(P, 'no', t - KENG, *dau6(H, KENG), .34, 1., 5), lua3(P, 'v_trang', t - KENG, *dau6(H, KENG), .34, .45, 6)))
    for _, f in sorted(L, key=lambda q: q[0]): f()
def kham2(P, H, t):      # năm viên đã khảm trên rìu
    x, y = dau6(H, t)
    if t > KENG + 1.4: return
    for i in range(5):
        if t < KHAM[i]: continue
        a = _k.setdefault(('nho', i), NG[MAU5[i]].crop(NG[MAU5[i]].getbbox()).resize((9, 9), Image.LANCZOS)); b = Image.new('RGBA', (30, 30)); b.paste(a, (10, 10)); m = 1 - tron(t, KENG + .9, KENG + 1.4); w = t - KHAM[i]; quang(P, _nhuom(b, MAU4[MAU5[i]], .8), x + GOC5[i][0], y + GOC5[i][1], (.75 + 1.2 * np.exp(-w / .1) + .15 * np.sin(6 * t + i)) * m, 4); giua(P, b, round(x + GOC5[i][0]), round(y + GOC5[i][1]), m)


def khung_c(k, H):
    v = k * D3; hai = v >= T5; t = v - T5 if hai else v; m = nen_map(); P = m.copy()
    if H == 'east':
        dx = -8 if hai else 0; khach(P, 'moc_gay_nam', 5, int(v * 12), round(386 + 32 * t), 430, 1); khach(P, 'tho_dan_nu', 5, int(v * 12), round(862 + 40 * t), 470, 1); troi5(P, t); q = pb.dau_t(max(t, KENG) if t > KENG - .05 else t); xoay5(P, t, q[0] + dx, q[1]); tu(P, t, q[0] + dx, q[1], 1); (pb.pve5 if hai else pb.pvp5)(P, t); q = pb.dau_t(t); tu(P, t, q[0] + dx, q[1], 0)
    else:
        khach(P, 'tho_dan_nu', 5, int(v * 12), *((round(880 - 26 * t), 346) if H == 'south' else (round(404 + 16 * t), 380, 1))); troi5(P, t); xoay5(P, t, *dau6(H, KENG)); tu(P, t, *dau6(H, KENG), 1); doc2(P, t, H, hai); tu(P, t, *dau6(H, t), 0)
    w = t - H5[4]; dx, dy = 0, round(4 * tron(w, -.01, .08) * (1 - tron(w, .1, .34))) if 0 <= w < .4 else 0
    if dx or dy: P = Image.fromarray(np.pad(np.array(P), ((12, 12), (12, 12), (0, 0)), mode='edge')[12 - dy:732 - dy, 12 - dx:1292 - dx])
    return P.convert('RGB')
def khung_bac(k):
    W = Image.new('RGB', (1620, 620)); x = 0
    for H, (a, b) in O6.items(): W.paste(khung_c(k, H).crop((a, 20, b, 640)), (x, 0)); ImageDraw.Draw(W).text((x + 12, 8), ('Đánh quái, ' if k * D3 >= T5 else 'Đánh người, ') + TEN[H], font=F2, fill=(255, 224, 130), stroke_width=3, stroke_fill=(20, 12, 10)); x += b - a
    return W
BMC = R10 + 'bang_mau_chot.png'
def bang_chot(V):      # 170 màu của cảnh + 36 màu quái + 50 màu của năm viên đá (đậm, nhạt, pha với nền gạch), để lam và lục không bị xám
    q = V.quantize(170, method=0, dither=0).getpalette()[:510]
    for j in range(3): a = np.array(quai(j, 0, False).convert('RGBA')); q += Image.fromarray(a[a[..., 3] > 200][:, :3][None]).quantize(12, method=0, dither=0).getpalette()[:36]
    nen = np.array([190, 186, 172.])
    for c in MAU5:
        m = np.array(MAU4[c], float)
        for h, f in ((m, .5), (m, .75), (m, 1), (nen, .2), (nen, .4), (nen, .6), (nen, .78), (np.array([255.] * 3), .3), (np.array([255.] * 3), .55), (np.array([255.] * 3), .8)): z = m * f if h is m else m + (h - m) * f; q += [int(v) for v in z.clip(0, 255)]
    b = Image.new('P', (8, 8)); b.putpalette((q + [0] * 768)[:768]); b.save(BMC)
def khung_qc(k): return khung_bac(k).quantize(palette=_k['bmc'] if 'bmc' in _k else _k.setdefault('bmc', Image.open(BMC)), dither=0)
def _soic(v): return khung_c(*v)


if __name__ == '__main__':
    N = int(round(T5 / D3))
    if len(sys.argv) > 2:
        I = [int(x) for x in sys.argv[1].split(',')]; H = sys.argv[3]; a_, b_ = O6[H]; w_ = (b_ - a_) * 2 // 3
        with ProcessPoolExecutor(4) as ex: L = list(ex.map(_soic, [(k, H) for k in I]))
        c = 5; V = Image.new('RGB', (c * (w_ + 6), -(-len(L) // c) * 418))
        for j, a in enumerate(L): V.paste(a.crop((a_, 20, b_, 640)).resize((w_, 413), Image.LANCZOS), (j % c * (w_ + 6), j // c * 418)); ImageDraw.Draw(V).text((j % c * (w_ + 6) + 4, j // c * 418 + 2), str(I[j]), font=F2, fill='yellow')
        V.save(sys.argv[2])
    else:
        m3.BM3 = BMC; C = [30, 40, 59, 64, 82, 111, 118, 146, 151, 158, 166, 176]
        with ProcessPoolExecutor(12) as ex:
            M = list(ex.map(khung_bac, C + [N + c for c in C[1::2]])); V = Image.new('RGB', (1620, 620 * len(M))); [V.paste(a, (0, 620 * j)) for j, a in enumerate(M)]; bang_chot(V); L = list(ex.map(khung_qc, range(2 * N), chunksize=3))
        b = 'gen_ai/tong_hop/riu_nu_chieu4_chot'
        with ProcessPoolExecutor(3) as ex: list(ex.map(rn.luu, [(L[:N], b + '_nguoi.gif', 20), (L[N:], b + '_quai.gif', 20), (L[:N], b + '_nguoi_cham.gif', 60)]))
