"""Cầm vũ khí đang đeo trong 5 chiêu (01/01/2027): như lap_tay.py nhưng cho các khung kn mà bộ chiêu mới thật sự dùng (gen_ai/trang_bi/vu_khi/khung_chieu_moi.json, xuất từ các bảng tu_the_*.gd).
   python tools/lap_tay_chieu.py chon <người> [luồng]      thế của cây ở từng khung, nối liền theo đúng thứ tự diễn; có bảng đo sẵn (giáo, gậy) thì dò tinh quanh bảng ấy
   python tools/lap_tay_chieu.py soi <ra.png> <người> <trai|xuong|len> [bậc] [chiêu,…]      hàng trên khung gốc, hàng dưới cầm cây mới; vạch đỏ = giữ cây gốc
   python tools/lap_tay_chieu.py sua <người>      đè các khung chỉnh tay (tools/lap_tay_chieu_sua.txt) lên bản máy chọn
   python tools/lap_tay_chieu.py luoi <ra.png> <người> <tấm> <khung,…> [K]      soi to có thước để chỉnh tay
   python tools/lap_tay_chieu.py xuat <người>      ghi trang_bi/<người>/tay_kn*.png và dựng lại cay_<bậc>.png
   Chạy lại "lap_tay.py xuat <người> combo" thì phải chạy lại xuat ở đây: nó dựng cay_<bậc>.png không có các ô góc thêm của 5 chiêu."""
import json, os, pickle, re, sys; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image, ImageDraw
import do_vu_khi as dv, lap_tay as lt
KM = json.load(open(f'{dv.D}khung_chieu_moi.json')); TEN = lambda a: a if isinstance(a, str) else f'kn{a}'
def doan(ng): return {k: [(TEN(a), r, q) for a, r, q, _ in v['khung']] for k, v in KM[ng].items()}


def bang_do(ng):      # {(tấm, hàng, cột): (đuôi, mũi)} đo sẵn cho hiệu ứng
    R = {}
    if 'giao' in ng:
        s = open('chien_dau/giao_cho.gd', encoding='utf8').read()
        for t, v in re.findall(r'"%s_(kn\d|mot_tay)": (\[\[.*\]\])' % ng, s):
            c = dv.md.tam(ng)[t][0]
            for i, e in enumerate(json.loads(v)):
                if e: R[t, i // c, i % c] = (np.array(e[:2], float), np.array(e[2:], float))
    if 'gay' in ng:
        s = open(f'chien_dau/gay_cho_{ng}.gd', encoding='utf8').read()
        for t, v in re.findall(r'"(kn\d)": (\[[-\d, ]+\])', s.split('const SAU')[0]):
            A, cw, ch, c = dv.tam(ng, t); v = np.array(json.loads(v), float).reshape(-1, 4)
            for i, e in enumerate(v):
                if e.any(): o = np.array([cw / 2, ch / 2]); R[t, i // c, i % c] = (e[2:] + o, e[:2] + o)
    return R
def mau(ng):
    G = lt.mau(ng); f = f'{dv.D}{ng}/muot_chieu.pkl'; G['muot'] = pickle.load(open(f, 'rb')) if os.path.exists(f) else {}; G['chac'] = 'giao' in ng or 'gay' in ng; return G      # chac: có bảng đo sẵn, không khung nào được giữ cây gốc
_g = {}
def _khung(ng, o):
    if _g.get('ng') != ng: _g.clear(); _g.update(ng=ng, G=mau(ng), B=bang_do(ng), A={})
    if o[0] not in _g['A']: _g['A'][o[0]] = dv.tam(ng, o[0])
    A, cw, ch, cot = _g['A'][o[0]]; return A[o[1] * ch:o[1] * ch + ch, o[2] * cw:o[2] * cw + cw]
def _tinh(F, C, x0, y0, z, G):      # dò tinh quanh một thế
    z = np.array(z, float); g0 = z.copy(); f = lambda w: lt.cham(C, (0, w[0] - x0, w[1] - y0, *w[2:]), G, True) - .012 * np.hypot(w[0] - g0[0], w[1] - g0[1]); d = f(z); b = np.array([1.5, 1.5, .06, .03 * z[3]]); gh = np.array([4, 4, .15, .1 * z[3]])
    for _ in range(3):
        doi = True
        while doi:
            doi = False
            for j in range(4):
                for e in (1, -1):
                    w = z.copy(); w[j] += e * b[j]
                    if abs(w[j] - g0[j]) > gh[j]: continue
                    c = f(w)
                    if c > d + 1e-4: d, z, doi = c, w, True
        b = b / 2
    return d, z
def _ung(x):      # ứng viên của một khung, đã chấm lại
    ng, o, K = x; F = _khung(ng, o); G = _g['G']; ys, xs = np.nonzero(F[..., 3] > 127); y0, x0 = max(ys.min() - 30, 0), max(xs.min() - 30, 0); C = F[y0:ys.max() + 31, x0:xs.max() + 31]; B = np.zeros((0, 6))
    if K is not None: B = K.copy(); B[:, 0] = [lt.cham(C, (p[0], p[1] - x0, p[2] - y0, *p[3:]), G) + .8 * p[0] for p in B]
    if o in _g['B']:
        D, M = _g['B'][o]; lo, hi = G['st'][:, 0].min(), G['st'][:, 0].max(); d = M - D if G['duoi'] < 0 else D - M; g = np.arctan2(d[1], d[0]); a = float(np.clip(np.hypot(*d) / (hi - lo), .4, 1.15)); u = lo if G['duoi'] < 0 else hi; p = D - u * a * np.array([np.cos(g), np.sin(g)]); L = []
        for b in (.95, -.95): t, z = _tinh(F, C, x0, y0, [*p, g, a, b], G); L.append([t + .9, *z])      # bảng đo sẵn được tin hơn máy dò
        B = np.vstack([B, L])
    return o, B[np.argsort(-B[:, 0])]
def chon(ng, n=8):
    from multiprocessing import Pool
    f = f'{dv.D}{ng}/do_chieu.pkl'; K = pickle.load(open(f, 'rb')) if os.path.exists(f) else {}; D = doan(ng); O = sorted({o for v in D.values() for o in v})
    with Pool(int(n)) as p: U = dict(p.imap_unordered(_ung, [(ng, o, K.get(o)) for o in O], 4))
    P = {}
    for v in D.values():
        v = [o for o in v if len(U[o])]; j = lt.noi([U[o] for o in v])
        for o, i in zip(v, j):
            if o not in P or U[o][i][0] > P[o][0]: P[o] = U[o][i]
    BU = 2 * np.pi / lt.GOC_; lech = lambda a, b: abs(np.angle(np.exp(1j * (a - b)))); da = set()
    for v in D.values():      # cây gần như đứng yên thì giữ nguyên ô góc, khỏi rung qua lại giữa hai góc vẽ sẵn
        tr = None
        for o in v:
            if o not in P: tr = None; continue
            p = P[o]
            if tr is not None and o not in da:
                k = round(tr[3] / BU) * BU
                if tr[5] * p[5] > 0 and lech(p[3], tr[3]) < 1.2 * BU and np.hypot(p[1] - tr[1], p[2] - tr[2]) < 6 and lech(p[3], k) < .8 * BU: p = p.copy(); p[3] = k; P[o] = p
            da.add(o); tr = p
    G = mau(ng); G['muot'] = {}; E = {}; MU = {}
    for o in P: F = _khung(ng, o); _tach(F, P[o], G); E[o] = G['_e'].copy()
    for v in D.values():
        for i, o in enumerate(v):
            if o not in P: continue
            e = np.zeros_like(E[o]); thay_ = {o}
            for c in (-1, 1):
                for j in range(1, 4):
                    if not 0 <= i + c * j < len(v): break
                    z = v[i + c * j]
                    if z not in P or P[z][5] * P[o][5] < 0 or lech(P[z][3], P[o][3]) > .2 or np.hypot(P[z][1] - P[o][1], P[z][2] - P[o][2]) > 7: break
                    if z not in thay_: thay_.add(z); e += E[z] * (.95, .8, .6)[j - 1]
            h = _khung(ng, o).tobytes()
            if len(thay_) > 1 and h not in MU: MU[h] = e
    pickle.dump(MU, open(f'{dv.D}{ng}/muot_chieu.pkl', 'wb'))
    for t in sorted({o[0] for o in O}):
        A, cw, ch, cot = dv.tam(ng, t); R = {r: [P.get((t, r, q)) for q in range(cot)] for r in sorted({o[1] for o in O if o[0] == t})}; pickle.dump(R, open(f'{dv.D}{ng}/the_{t}.pkl', 'wb'))
    L = [p[0] for p in P.values()]; print(ng, len(L), 'khung, điểm', np.percentile(L, [5, 10, 25, 50]).round(2), flush=True)


_da, _tach = lt.da_tay, lt.tach_tay


def soi(ra, ng, mat, bac=5, ch_=None):
    D = doan(ng); G = mau(ng); R = {}; H = []; bac = int(bac)
    for k in sorted(D):
        if not k.endswith('_' + mat) or ch_ and k[0] not in ch_.split(','): continue
        L = []; co = set()
        for o in D[k]:
            if o in co: continue
            co.add(o); R.setdefault(o[0], lt.thay(ng, o[0])); F = _khung(ng, o); p = R[o[0]][o[1]][o[2]]; m = None if p is None else _tach(F, p, G); W = F if m is None else lt.ve(F, m, lt.the(p, G), ng, G, bac)[1]; L.append((o, F, W, m is None, 0 if p is None else p[0]))
        H.append((k, L))
    w, h = 116, 108; N = 15; hang = [(k, L[i:i + N]) for k, L in H for i in range(0, len(L), N)]; T = Image.new('RGB', (N * w, len(hang) * 2 * h), (109, 130, 106)); d = ImageDraw.Draw(T)
    for y, (k, L) in enumerate(hang):
        for x, (o, F, W, loi, diem) in enumerate(L):
            ys, xs = np.nonzero(F[..., 3] > 127); cx, cy = (xs.min() + xs.max()) // 2, (ys.min() + ys.max()) // 2; P = lambda X: Image.fromarray(np.pad(X, ((99, 99), (99, 99), (0, 0)))[cy + 99 - h // 2:cy + 99 + h // 2, cx + 99 - w // 2:cx + 99 + w // 2])
            for i, X in enumerate((F, W)): f = P(X); T.paste(f, (x * w, (2 * y + i) * h), f)
            d.text((x * w + 2, 2 * y * h + 1), f'{o[0][-3:]} {o[1]}:{o[2]}', fill=(255, 255, 0)); d.text((x * w + 2, (2 * y + 1) * h + 1), f'{diem:.1f}', fill=(255, 255, 255))
            if loi: d.rectangle((x * w, (2 * y + 1) * h, x * w + w, (2 * y + 1) * h + 3), fill=(255, 0, 0))
        d.line((0, 2 * y * h, T.width, 2 * y * h), fill=(0, 0, 0)); d.text((2, 2 * y * h + 12), k, fill=(255, 255, 255))
    T.save(ra); print(T.size, 'giữ cây gốc', [o for _, L in H for o, _, _, l, _ in L if l])


def _ds(ng, t, v):      # "9:6-10:1,13:0" -> các khung được dùng của tấm ấy
    cot = dv.md.tam(ng)[t][0]; O = sorted({(r, q) for L in doan(ng).values() for t_, r, q in L if t_ == t}); R = []
    for x in v.split(','): a, _, b = x.partition('-'); a = tuple(map(int, a.split(':'))); b = tuple(map(int, b.split(':'))) if b else a; R += [o for o in O if a <= o <= b and o not in R]
    return [(t, *o) for o in R]
def _bam(F, N, tam=34):      # người trong khung F nằm lệch bao nhiêu so với khung N (so cả hình)
    ys, xs = np.nonzero(N[..., 3] > 127); i = np.random.default_rng(1).permutation(len(ys))[:500]; P = np.c_[xs, ys][i]; M = N[ys, xs, :3][i].astype(np.int64); A = np.nonzero(F[..., 3] > 127); import dan_chieu as dc
    dx, dy = int((A[1].min() + A[1].max() - xs.min() - xs.max()) / 2), int(A[0].max() - ys.max()); F = F.astype(np.int64); e, x, y = dc.bam(F, P[:120], M[:120], dx - tam, dx + tam + 1, dy - tam, dy + tam + 1, 2); return dc.bam(F, P, M, x - 2, x + 3, y - 2, y + 3)
def _ex(co): return dict(ngan='n' in co, giu='g' in co, mat='m' in co, trong='k' in co, xam='x' in co, con=[], chi='h' in co, vang=False, nang=0, che='s' if 's' in co else 't' if 't' in co else '', xoa=[], an=[], quat='q' in co, a=1.)
def _mep(F, k): ys, xs = np.nonzero(F[..., 3] > 127); i = xs == xs.min() if k == 'trai' else ys == ys.min(); return np.array([np.median(xs[i]), np.median(ys[i])])      # chỗ chìa ra xa nhất của khung: mũi giáo
def _quat(F, N, goc, arg, kv, G):
    ng = G['ng']
    from scipy import ndimage as nd
    H, C = (np.array(list(map(float, x.split(',')))) for x in arg[:2]); co = arg[2] if len(arg) > 2 else 't'; d = np.zeros(2) if goc else np.array(_bam(F, N)[1:], float) if 'mep' not in kv else _mep(F, kv['mep']) - _mep(N, kv['mep']); H, C = H + d, C + d; a = F[..., 3] > 127; yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]; r, g, b = (F[..., i].astype(int) for i in range(3)); det = float(kv.get('det', 1))
    if 'e' in kv:
        V = np.zeros(a.shape, bool)
        for e in kv['e'].split(';'): cx, cy, rx, ry, do = (list(map(float, e.split(','))) + [0.])[:5]; t = np.radians(do); X, Y = xx - cx - d[0], yy - cy - d[1]; V |= ((X * np.cos(t) + Y * np.sin(t)) / rx) ** 2 + ((-X * np.sin(t) + Y * np.cos(t)) / ry) ** 2 <= 1
    else:
        kem = a & (r > 235) & (g > 235) & (r - b > 12) & (r - b < 42) & (np.hypot(xx - C[0], yy - C[1]) < 15); l, n = nd.label(nd.binary_dilation(kem, np.ones((3, 3)))); z = np.bincount(l[kem], minlength=n + 1); z[0] = 0; kem &= z[l] >= max(6, .15 * z.max()); ys, xs = np.nonzero(kem); I = Image.new('1', a.shape[::-1])
        if len(ys) > 5:
            from scipy.spatial import ConvexHull; P = np.c_[xs, ys].astype(float); P = np.vstack([P, P + (.3, .3), P - (.3, .3), P + (.3, -.3)]); Q = P[ConvexHull(P).vertices]; ImageDraw.Draw(I).polygon([tuple(q) for q in Q], fill=1, outline=1)
        V = nd.binary_dilation(np.array(I), lt.disk(2)); C = np.array([xs.mean(), ys.mean()]) if len(ys) else C
    n = C - H; m = np.hypot(*n); n = n / m; u, v = (xx - H[0]) * n[0] + (yy - H[1]) * n[1], -(xx - H[0]) * n[1] + (yy - H[1]) * n[0]; V |= (u > -2) & (u < m) & (np.abs(v) < 1.7)
    if 's' in co and ng == 'thuy_quat': V &= ~((b > r + 8) & (np.maximum(r, b) < 150))      # tóc, áo sẫm đè lên quạt thì để nguyên
    gg = float(np.arctan2(n[1], n[0])); gon = float(kv.get('gon', 1)); x, y = H + 16 * n if ng == 'thuy_quat' else H + 11.4 * gon * n; x, y = (x, y) if 'dx' not in kv else (x + float(kv['dx']), y); lat = 'lat' in kv; gg += G.get('nghieng', 0.) * (1 if lat else -1); x, y = (x, y) if '_quat' in ng else C - gon * abs(G['dau_u']) * n; gg += 0. if G['duoi'] < 0 else np.pi; det = min(det, .99) if 'nghieng' in G else det      # quạt tròn: gốc mặt quạt nằm ở tay; quạt xếp: chốt quạt nằm ở tay
    return [.5, float(x), float(y), gg, gon, -1. if lat else 1., {'a': gon, 'det': det, 'dan': [], 'mat_na': V, 'tay': [float(z) + w for z, w in zip(kv['tay'].split(','), (*d, 0))] if 'tay' in kv else [*map(float, H), float(kv.get('r', 6))], 'che': 's' if 's' in co else 't', 'giu': [], 'co': co, 'goc': gg, 'nua': [*map(float, H), *map(float, n)]}]
def sua(ng):      # cut=nửa bề ngang: cắt đuôi cán cũ còn thò ra; tools/lap_tay_chieu_sua.txt, mỗi dòng: <người> <tấm> <khung,…> an | co <cờ> | nhu <tấm> <khung> [cờ] | cam x,y x,y [cờ] [xoa=ô;…] [an=ô;…] | tron/elip tay mũi [t|s] [gon=ngắn dọc cây] [det=dẹt ngang] [e=tâm x,y,rx,ry,độ;… vùng bóc cây cũ] [tay=x,y,r chỗ giữ bàn tay] [mep=trai|tren bám theo mũi] [lat=1]  (cờ: t trước thân, s sau thân, n ngắn lại, g m k x h như lap_tay_sua.json, ! không dò tinh)
    G = mau(ng); R = {}; D = doan(ng); T = {t: pickle.load(open(f'{dv.D}{ng}/the_{t}.pkl', 'rb')) for t in sorted({o[0] for L in D.values() for o in L})}; n = 0; P = [p for K in T.values() for C in K.values() for p in C if p is not None]; a0 = np.median([p[4] for p in P]); b0 = np.median([abs(p[5]) for p in P]); lo, hi = G['st'][:, 0].min(), G['st'][:, 0].max()
    def dat(o, p): T[o[0]][o[1]][o[2]] = p
    for l in open('tools/lap_tay_chieu_sua.txt', encoding='utf8'):
        w = l.split('#')[0].split()
        if not w or w[0] != ng: continue
        t, L, lenh, arg = w[1], _ds(ng, w[1], w[2]), w[3], w[4:]; assert L, l; kv = dict(x.split('=') for x in arg if '=' in x); arg = [x for x in arg if '=' not in x]; o6 = lambda s_: [list(map(float, z.split(','))) for z in s_.split(';')] if s_ else []; n += len(L)
        if lenh == 'an': [dat(o, None) for o in L]; continue
        if lenh in ('tron', 'elip'):      # quạt: tron tay tâm [cờ] [det=dẹt] tự tìm mặt quạt màu kem quanh tâm; elip ... e=tâm x,tâm y,rx,ry,độ tự khoanh
            for o in L: dat(o, _quat(_khung(ng, o), _khung(ng, L[0]), o == L[0], arg, kv, G))
            continue
        if lenh == 'co':
            for o in L: p = T[o[0]][o[1]][o[2]]; e = _ex(arg[0]); e['xoa'], e['an'], e['cut'] = o6(kv.get('xoa')), o6(kv.get('an')), float(kv.get('cut', 0)); dat(o, [*map(float, p[:6]), e])
            continue
        if lenh == 'nhu': g = (arg[0], *map(int, arg[1].split(':'))); p0 = T[g[0]][g[1]][g[2]]; co = arg[2] if len(arg) > 2 else ''
        else:
            g = L[0]; co = arg[2] if len(arg) > 2 else ''; B, M = (np.array(list(map(float, x.split(',')))) for x in arg[:2]); d = M - B if G['duoi'] < 0 else B - M; gg = np.arctan2(d[1], d[0]); a = np.hypot(*d) / (hi - lo); u = lo if G['duoi'] < 0 else hi; x, y = B - u * a * np.array([np.cos(gg), np.sin(gg)]); b = float(kv.get('b', b0)); F = _khung(ng, g); ys, xs = np.nonzero(F[..., 3] > 127); y0, x0 = max(ys.min() - 30, 0), max(xs.min() - 30, 0); C = F[y0:ys.max() + 31, x0:xs.max() + 31]; U = []
            if 'nghieng' in G: f = G['nghieng']; m = d / np.hypot(*d); x, y = B + 11.4 * m; gg = np.arctan2(m[1], m[0])
            for z in ([x, y, gg - f, a0, b0], [x, y, gg + f, a0, -b0]) if 'nghieng' in G else ([x, y, gg, a, abs(b)], [x, y, gg, a, -abs(b)]) if 'l' not in kv else ([x, y, gg, a, abs(b) * float(kv['l'])],): U.append((0, np.array(z)) if '!' in co else _tinh(F, C, x0, y0, z, G))
            d, z = max(U, key=lambda q: q[0]); e = _ex(co); e['a'] = float(np.clip(z[3] / a0, .38, 1)) if 'n' in co else 1.; p0 = [float(d), *map(float, z), e]
        if len(p0) > 6 and lenh == 'nhu' and co: p0 = [*p0[:6], {**_ex(co), 'a': p0[6].get('a', 1.)}]
        elif lenh == 'nhu' and co: p0 = [*map(float, p0[:6]), _ex(co)]
        for o in L:
            if o == g: q, x, y = 0, 0, 0
            else: q, x, y = _bam(_khung(ng, o), _khung(ng, g))
            p = [float(p0[0]), p0[1] + x, p0[2] + y, *map(float, p0[3:6])]
            if len(p0) > 6 or kv: e = dict(p0[6]) if len(p0) > 6 else _ex(co); r6 = lambda V: [[z[0] + x, z[1] + y, z[2] + x, z[3] + y] for z in V]; e['xoa'] = r6(o6(kv.get('xoa')) or e['xoa']); e['an'] = r6(o6(kv.get('an')) or e['an']); p.append(e)
            dat(o, p)
            if q > 60: print('bám kém', o, round(float(q)))
    [pickle.dump(K, open(f'{dv.D}{ng}/the_{t}_sua.pkl', 'wb')) for t, K in T.items()]; print(ng, 'chỉnh tay', n, 'khung')
def luoi(ra, ng, t, v, K=4, bac=0):      # soi to có thước: số trên thước là toạ độ trong ô, dùng cho lệnh cam
    G = mau(ng); L = [(o, j) for o in _ds(ng, t, v) for j in range(2 if int(bac) else 1)]; R = lt.thay(ng, t); K = int(K); w, h = 104, 104; N = max(1, 1760 // (w * K)); T = Image.new('RGB', (N * w * K, -(-len(L) // N) * h * K), (109, 130, 106)); d = ImageDraw.Draw(T)
    for i, (o, j) in enumerate(L):
        F = _khung(ng, o); ys, xs = np.nonzero(F[..., 3] > 127); p = R[o[1]][o[2]] if j else None; m = _tach(F, p, G) if p is not None else None; F = F if m is None else lt.ve(F, m, lt.the(p, G), ng, G, int(bac))[1]      # bac: kèm bản đã cầm cây mới
        x0, y0 = (xs.min() + xs.max()) // 2 - w // 2, (ys.min() + ys.max()) // 2 - h // 2; f = Image.fromarray(np.pad(F, ((99, 99), (99, 99), (0, 0)))[y0 + 99:y0 + 99 + h, x0 + 99:x0 + 99 + w]).resize((w * K, h * K), 0); X, Y = i % N * w * K, i // N * h * K; T.paste(f, (X, Y), f)
        for z in range(-(-x0 // 10) * 10, x0 + w, 10): d.line((X + (z - x0) * K, Y, X + (z - x0) * K, Y + h * K), fill=(130, 150, 126) if z % 20 else (165, 185, 160)); z % 20 or d.text((X + (z - x0) * K + 2, Y + 12), str(z), fill=(255, 255, 255))
        for z in range(-(-y0 // 10) * 10, y0 + h, 10): d.line((X, Y + (z - y0) * K, X + w * K, Y + (z - y0) * K), fill=(130, 150, 126) if z % 20 else (165, 185, 160)); z % 20 or d.text((X + 2, Y + (z - y0) * K + 1), str(z), fill=(255, 255, 255))
        T.paste(f, (X, Y), f); d.text((X + 30, Y + 1), f'{o[0]} {o[1]}:{o[2]}', fill=(255, 255, 0)); d.rectangle((X, Y, X + w * K - 1, Y + h * K - 1), outline=(0, 0, 0))
    T.save(ra); print(T.size, len(L))


def _tach_tam(x):      # một tấm: chỗ bóc, chỗ vá, thế của cây
    ng, t = x; G = mau(ng); R = lt.thay(ng, t); A, cw, ch, cot = dv.tam(ng, t); ao = np.array(Image.open(f'trang_bi/{ng}/ao_{t}.png').convert('L')) > 127; V = np.zeros(A.shape[:2], np.uint8); M = np.zeros((*V.shape, 4), np.uint8); T = {}; thieu = []; W = {}
    for r, q in sorted({(r, q) for v in doan(ng).values() for t_, r, q in v if t_ == t}):
        p = R[r][q]; s = np.s_[r * ch:r * ch + ch, q * cw:q * cw + cw]; m = None if p is None else _tach(A[s], p, G, ao[s])
        if m is None: thieu.append((r, q)); continue
        T[r, q] = lt.the(p, G); k = m[..., 3]; V[s] = np.select([k == 85, k == 170, k == 30, k >= 240], [1, 2, 3, 4], 0); M[s] = np.where((k >= 240)[..., None], m, 0); W[r, q] = lt.ve(A[s], m, T[r, q], ng, G, 5)[1]
    return t, V, M, T, thieu, W
def xuat(ng, n=5):      # bảng cây xoay cay_<bậc>.png dùng chung với đòn thường: ô cũ giữ nguyên chỗ, ô mới nối vào sau
    from multiprocessing import Pool; import do_vao_game as dg
    G = lt.mau(ng); p = f'trang_bi/{ng}/'; OX = lt.OX; o = {k: k for k in range(lt.GOC_)}; S = np.array(Image.open(p + 'tay_combo_so.png').convert('RGBA')); Rc = lt.thay(ng, 'combo')
    for r in Rc:
        for q, z in enumerate(Rc[r]):
            if z is not None and S[r + 1, 2 * q, 1] and S[r + 1, 2 * q, 0] >= lt.GOC_: k = lt.the(z, G)[0]; i = int(S[r + 1, 2 * q, 0]); assert o.get(k, i) == i; o[k] = i
    with Pool(int(n)) as P: L = P.map(_tach_tam, [(ng, t) for t in sorted({o_[0] for v in doan(ng).values() for o_ in v})], 1)
    cu = max(o.values()) + 1; moi = sorted({t[0] for x in L for t in x[3].values() if t[0] not in o}); o.update({k: cu + i for i, k in enumerate(moi)}); assert len(o) <= 255 and cu + len(moi) <= 255, len(o)
    for b in range(1, 7):
        C = np.array(Image.open(f'{p}cay_{b}.png').convert('RGBA')); H = -(-(cu + len(moi)) // 8) * OX; C = C[:-(-cu // 8) * OX]; C = np.pad(C, ((0, H - len(C)), (0, 0), (0, 0)))
        for k in moi: i = o[k]; C[i // 8 * OX:i // 8 * OX + OX, i % 8 * OX:i % 8 * OX + OX] = lt.o_xoay(ng, G, b, k)
        if moi: Image.fromarray(C).save(f'{p}cay_{b}.png', optimize=True); dg.nhap(f'{p}cay_{b}.png', 'texture')
        if b == 5: C5 = C
    for t, V, M, T, thieu, W in L:
        A, cw, ch, cot = dv.tam(ng, t); hg = A.shape[0] // ch; z = V == 4; m = M[z]; m[:, 3] = np.where(m[:, 3] == 240, 255, 128); U = np.zeros((0, 4), np.uint8)
        if len(m):
            U, inv, sl = np.unique(m, axis=0, return_inverse=True, return_counts=True); inv = inv.ravel()
            if len(U) > 252:
                C = U[np.argsort(-sl)[:1]].astype(int); d = np.abs(U.astype(int) - C[0]).sum(1) * np.sqrt(sl)
                while len(C) < 252: j = d.argmax(); C = np.vstack([C, U[j]]); d = np.minimum(d, np.abs(U.astype(int) - U[j]).sum(1) * np.sqrt(sl))
                j = np.array([np.abs(C - u).sum(1).argmin() for u in U.astype(int)]); inv = j[inv]; U = C.astype(np.uint8)
            V[z] = 4 + inv
        S = np.zeros((hg + 1, max(256, 2 * cot), 4), np.uint8); S[1:, :, 3] = 255; S[0, 4:4 + len(U)] = U
        for (r, q), (k, lat, x, y) in T.items(): x += 40; y += 40; assert 0 <= x < 512 and 0 <= y < 512, (ng, t, r, q, x, y); S[r + 1, 2 * q] = (o[k], 1 + lat, (x >> 8) + 2 * (y >> 8), 255); S[r + 1, 2 * q + 1] = (x & 255, y & 255, 0, 255)
        Image.fromarray(V).save(f'{p}tay_{t}.png', optimize=True); Image.fromarray(S).save(f'{p}tay_{t}_so.png', optimize=True); [dg.nhap(f'{p}{f}.png', 'texture') for f in (f'tay_{t}', f'tay_{t}_so')]; sai = 0; C = C5
        for (r, q) in T:      # đọc lại, tính như shader, so với bản soi
            s = np.s_[r * ch:r * ch + ch, q * cw:q * cw + cw]; F = A[s]; v = V[s]; g = F.copy(); g[v == 2] = 0; g[v > 3] = S[0][v[v > 3]]; g[v > 3, 3] = 255; a, b = S[r + 1, 2 * q].astype(int), S[r + 1, 2 * q + 1].astype(int); yy, xx = np.mgrid[:ch, :cw]; X, Y = xx - (b[0] + a[2] % 2 * 256 - 40) + 58, yy - (b[1] + a[2] // 2 * 256 - 40) + 58; k = (X >= 0) & (Y >= 0) & (X < OX) & (Y < OX) & ((v == 1) | (v == 2) | (v > 3) | (v == 0) & (F[..., 3] < 128)); X = np.where(a[1] > 1, OX - 1 - X, X)
            w = np.zeros_like(g); w[k] = C[a[0] // 8 * OX + Y[k], a[0] % 8 * OX + X[k]]; g = np.where(w[..., 3:] > 127, w, g); sai += int((np.abs(np.where(g[..., 3:] > 127, g, 0).astype(int) - np.where(W[r, q][..., 3:] > 127, W[r, q], 0)).sum(-1) > 60).sum())
        print(ng, t, 'khung', len(T), 'giữ cây gốc', thieu, 'màu vá', len(U), 'ô xoay', len(o), 'điểm lệch', sai, flush=True)


if __name__ == '__main__': globals()[sys.argv[1]](*sys.argv[2:])
