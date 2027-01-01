"""Đội mũ (tools/mu_tru.py) cho kiếm nam trong các chiêu phím 1-5: đọc bảng người của game chien_dau/kim_kiem_nam_kn<n>.png, dò chỗ và hướng đầu từng khung.
python tools/mu_chieu.py do <chiêu>            dò đầu -> gen_ai/trang_bi/mu/tru_7/kn<chiêu>.json
python tools/mu_chieu.py soi <chiêu> <hướng 0 trái|1 xuống|2 lên> <ảnh> [từ] [đến]"""
import os, sys, json, re; sys.path.insert(0, 'tools')
from mu_tru import *
import mu_tru as m
KN = 'chien_dau/kim_kiem_nam_kn{}.png'; BANG = 'chien_dau/kim_kiem_nam_kn.gd'; T7 = f'{T}7/'
RW = 252
@lru_cache(None)
def tin(so):      # (cột, hàng mỗi hướng, cao ô, số khung từng hướng)
    b = re.findall(r'\{cot = (\d+), mot = (\d+), cao = (\d+), chan = (\d+), gio = \{(.*?)\}, lech', open(BANG, encoding='utf8').read(), re.S)[so - 1]; return int(b[0]), int(b[1]), int(b[2]), [len(re.search(h + r' = \[([^\]]*)\]', b[4]).group(1).split(',')) for h in ('trai', 'xuong', 'len')]
@lru_cache(None)
def bang_kn(so): return doc(KN.format(so))
def o_kn(so, hg, i): cot, mot, cao, _ = tin(so); A = bang_kn(so); w = A.shape[1] // cot; r, c = hg * mot + i // cot, i % cot; return A[r * cao:r * cao + cao, c * w:c * w + w]
HN = {0: [('west', 0), ('south-west', 0), ('south', 0), ('west', 1), ('south-west', 1)], 1: [('south', 0), ('south-west', 0), ('south-west', 1), ('west', 1), ('west', 0)], 2: [('north', 0), ('north-west', 0), ('north-west', 1), ('west', 0), ('west', 1)]}


@lru_cache(None)
def mau_vm(h):      # mẫu dò: vương miện (vàng) nặng, tóc trán và mặt nhẹ
    g = doc(f'{T7}goc_{SO[h]}.png'); x0, x1, y0, y1 = MAT[h]; k = np.zeros((80, 80), bool); k[y0:y1, x0:x1] = True; k &= g[..., 3] > 128; ys, xs = np.nonzero(k); w = np.where(cung(g), 4., 1.)[ys, xs]; return g[ys, xs, :3].astype(int), ys, xs, w
def tim(q, h, lat):      # quét cả ô: tương quan bằng tích chập từng kênh thì nhanh, ở đây quét thưa quanh các đám vàng
    c, ys, xs, w = mau_vm(h); xs = 79 - xs if lat else xs; H, W = q.shape[:2]; r, b = q[..., 0].astype(int), q[..., 2].astype(int); vang = (q[..., 3] > 128) & (r > b + 60) & (r > 150)
    gv = cung(doc(f'{T7}goc_{SO[h]}.png')); vm = (ys < HOP[h][2] + 2) & gv[ys, (79 - xs if lat else xs)]; ky, kx = ys[vm], xs[vm]      # điểm vương miện
    P = np.pad(vang.astype(np.float32), 130); F = np.zeros((H + 40, W + 60), np.float32); X0, Y0 = -30, -20
    for y, x in zip(ky, kx): F += P[130 + Y0 + y:130 + Y0 + y + H + 40, 130 + X0 + x:130 + X0 + x + W + 60]
    D_ = []
    for _ in range(6):
        i = int(F.argmax()); fy, fx = divmod(i, F.shape[1]); F[max(0, fy - 4):fy + 5, max(0, fx - 4):fx + 5] = 0
        for dy in range(-2, 3):
            for dx in range(-2, 3):
                x, y = xs + fx + X0 + dx, ys + fy + Y0 + dy; z = (x >= 0) & (x < W) & (y >= 0) & (y < H); e = np.full(len(ys), 300.); a = q[y[z], x[z]]; e[z] = np.where(a[:, 3] > 128, np.minimum(np.abs(a[:, :3].astype(int) - c[z]).sum(1), 260), 300); D_.append((float((e * w).sum() / w.sum()), fx + X0 + dx, fy + Y0 + dy))
    return min(D_)
def do1(a): so, hg, i = a; q = o_kn(so, hg, i); return sorted((*tim(q, h, l), h, l) for h, l in HN[hg])[:4]
def do(so):
    from concurrent.futures import ProcessPoolExecutor
    so = int(so); K = [(so, hg, i) for hg in range(3) for i in range(tin(so)[3][hg])]
    with ProcessPoolExecutor(5) as ex: R = list(ex.map(do1, K, chunksize=6))
    json.dump([[k[1], k[2], r] for k, r in zip(K, R)], open(f'{T7}kn{so}.json', 'w'))
    for hg in range(3): print(hg, ' | '.join(f'{k[2]}:' + ' '.join(f'{"~" if x[4] else ""}{"".join(z[0] for z in x[3].split("-"))}{x[0]:.0f}@{x[1]},{x[2]}' for x in r[:2]) for k, r in zip(K, R) if k[1] == hg))


def soi(so, hg, ra, a=0, b=999, K=4):      # đầu từng khung phóng to + khung chữ nhật chỗ dò
    from PIL import ImageDraw
    so, hg = int(so), int(hg); R = {(x[0], x[1]): x[2] for x in json.load(open(f'{T7}kn{so}.json'))}; I = [i for i in range(tin(so)[3][hg]) if int(a) <= i <= int(b)]; W = Image.new('RGB', (10 * 64 * K, -(-len(I) // 10) * 64 * K), (64, 78, 60)); d = ImageDraw.Draw(W)
    for j, i in enumerate(I):
        e, X, Y, h, l = R[hg, i][0]; x, y = X + 8, Y + 6; q = Image.fromarray(o_kn(so, hg, i)).crop((x, y, x + 64, y + 64)).resize((64 * K, 64 * K), 0); W.paste(q, (j % 10 * 64 * K, j // 10 * 64 * K), q); d.text((j % 10 * 64 * K + 3, j // 10 * 64 * K + 2), f'{i} {"~" if l else ""}{h} {e:.0f}', fill='yellow')
    W.save(ra)



# ---- khung người trên bảng game <-> khung gốc của ảnh động duyệt (biết sẵn đường lưỡi kiếm)
HG_ = ('east', 'south', 'north')
@lru_cache(None)
def khoa(so, hg):      # khung thứ i trên bảng -> (clip, khung) gốc; và nhịp 0,03 giây -> khung thứ i
    import gif_kiem_nam_b3 as g, gif_kiem_nam_b3b as gb, gif_kiem_nam_huong as gd
    z = gd.goc(so) if hg == 0 else gd.BaiD(so, HG_[hg]); n = int(z.het / g.DT); N = []
    for k in range(n):
        tau, _ = g.rn._warp(k * g.DT, z.PA)
        N.append((g.BAI[min(len(g.BAI) - 1, int(np.searchsorted(g.S, tau, 'right')) - 1)][:2] if so == 1 else gb.khoa(z, tau)) if hg == 0 else gd.ve_nguoi(z, tau)[0])
    L, nh = [], []
    for a in N:
        if not L or L[-1] != a: L.append(a)
        nh.append(len(L) - 1)
    assert len(L) == tin(so)[3][hg], (len(L), tin(so)[3][hg]); return L, nh
@lru_cache(None)
def kiem_kn(so, hg, i):      # (chắn tay x, y, góc) trong ô của bảng game
    import gif_kiem_nam_b3 as g, gif_kiem_nam_huong as gd
    if (so, hg, i) in KIEM_: return KIEM_[so, hg, i]
    k = khoa(so, hg)[0][i]; cot, mot, cao, _ = tin(so); nua = bang_kn(so).shape[1] // cot // 2; chan = int(re.findall(r'chan = (\d+)', open(BANG, encoding='utf8').read())[so - 1])
    if hg == 0: x, y, a = g.kiem(*k[:2]); return nua - (x - g.FX), chan + y - g.FY, -a
    x, y, a = gd.kiemd(k[0], k[1], k[2]); return nua + x - gd.ch.CHAN[k[2]][0], chan + y - gd.ch.CHAN[k[2]][1], a


@lru_cache(None)
def luoi_kn(so, hg, i):      # điểm ảnh thanh kiếm đang thấy: nằm trong dải theo đường kiếm, không phải màu tóc
    q = o_kn(so, hg, i); x, y, a = kiem_kn(so, hg, i); a = np.radians(a); yy, xx = np.mgrid[:q.shape[0], :q.shape[1]]; u = (xx - x) * np.sin(a) - (yy - y) * np.cos(a); v = (xx - x) * np.cos(a) + (yy - y) * np.sin(a)
    r_, b_ = q[..., 0].astype(int), q[..., 2].astype(int); co = q[..., 3] > 128; w = 8 if hg == 0 else 6; tc = (b_ >= r_ + 22) & (b_ < r_ + 78); da = (r_ > 200) & (q[..., 1] > 165) & (b_ > 145) & (r_ > b_ + 22); dai = (np.abs(v) <= w) & (u > 3) & (u < 66) | (np.abs(v) <= 13) & (np.abs(u) <= 4) & (r_ >= b_ + 25)
    m = co & dai & ~tc & ~da; m = loc(m, 10); return m | nd.binary_fill_holes(m) & co & dai & (np.abs(v) <= w - 2)
def soi_luoi(so, hg, ra, K=2):
    from PIL import ImageDraw
    so, hg, K = int(so), int(hg), int(K); n = tin(so)[3][hg]; W = Image.new('RGB', (12 * 130 * K, -(-n // 12) * 130 * K), (64, 78, 60)); d = ImageDraw.Draw(W); R = {(x[0], x[1]): x[2] for x in json.load(open(f'{T7}kn{so}.json'))}
    for i in range(n): q = o_kn(so, hg, i).copy(); m = luoi_kn(so, hg, i); q[m] = q[m] // 2 + np.array([127, 0, 0, 128], np.uint8); _, X, Y, _, _ = R[hg, i][0]; x0, y0 = X - 25, Y - 30; a = Image.fromarray(q).crop((x0, y0, x0 + 130, y0 + 130)).resize((130 * K, 130 * K), 0); W.paste(a, (i % 12 * 130 * K, i // 12 * 130 * K), a); d.text((i % 12 * 130 * K + 3, i // 12 * 130 * K + 2), str(i), fill='yellow')
    W.save(ra)



# ---- khung đặt tay: (chiêu, hướng, khung) -> (hướng mũ, quay ngược, góc nghiêng, tâm xoay x, y, góc cửa sổ X, Y)
DAT = {(1, 1, 14): ('west', 0, 30, 152, 113, 115, 85), (1, 1, 15): ('west', 0, 40, 150, 113, 121, 85), (1, 1, 16): ('west', 0, 40, 150, 100, 132, 81), (1, 1, 17): ('south-west', 0, 30, 146, 110, 106, 86),
       (1, 2, 9): ('north', 0, -10, 126, 95, 93, 75), (1, 2, 17): ('north-west', 0, -35, 118, 115, 74, 87), (1, 2, 18): ('north-west', 0, -30, 114, 116, 76, 90), (1, 2, 19): ('north', 0, -30, 114, 116, 87, 86), (1, 2, 21): ('north', 0, 20, 142, 120, 105, 89), (1, 2, 16): ('north-west', 0, -35, 124, 115, 80, 87)}
KIEM_ = {(1, 1, 22): (137, 163, 132), (1, 2, 61): (113, 126, -19.4), (1, 2, 15): (146, 91, 90)}      # đường kiếm đo tay
XOA = {(1, 1, 16): (154, 120, 178, 148), (1, 1, 17): (107, 98, 114, 116), (1, 2, 16): (102, 106, 113, 122), (1, 2, 34): (108, 100, 122, 122)}      # mảnh vương miện, chùm tóc, vệt AI vẽ sót
_k6 = [(88, 156, 90, 159, 0), (78, 161, 79, 162, 0), (81, 161, 83, 162, 0), (44, 174, 46, 175, 0)]
XOA2 = {(1, 2, 12): [(133, 96, 136, 112, 1)], (1, 1, 12): [(117, 92, 124, 118, 1)], (1, 2, 28): [(124, 38, 128, 40, 0), (124, 40, 126, 42, 0), (128, 38, 129, 41, 0), (129, 38, 133, 49, 0)], (1, 1, 33): [(89, 157, 102, 167, 0), (99, 169, 104, 182, 0)], (1, 1, 6): _k6, (1, 1, 49): _k6}      # sợi tóc cũ dính lưỡi kiếm, vết lem sẵn trong hình gốc: bỏ sau cùng (số cuối 1: cả màu vàng)
KHUAT = {(1, 2, 28), (1, 2, 29), (1, 2, 30), (1, 2, 31), (1, 2, 33)}      # chắn kiếm khuất sau đầu: kéo lưỡi kiếm xuống tận mũ
GIU = {(1, 2, 15): (124, 76, 154, 92)}      # bàn tay nắm kiếm ngay trên đỉnh đầu
HET = {(1, 2, 16), (1, 2, 17), (1, 2, 18), (1, 1, 14), (1, 1, 15), (1, 1, 16)}      # khung ngả đầu: bỏ hẳn chùm tóc cũ
SAU_ = set()      # hướng ngang / xuống nhưng kiếm nằm sau mũ
@lru_cache(None)
def ds_kn(so): return {(x[0], x[1]): x[2] for x in json.load(open(f'{T7}kn{so}.json'))}
def cho_kn(so, hg, i):      # -> hướng mũ, lật, góc, tâm, X, Y
    if (so, hg, i) in DAT: h, l, g, x, y, X, Y = DAT[so, hg, i]; return h, bool(l), g, (x, y), X, Y
    chinh = ('west', 'south', 'north')[hg]; b = ds_kn(so)[hg, i]; e, X, Y, h, l = next((x for x in b if x[3] == chinh and (hg == 0 or not x[4])), b[0]) if hg else b[0]
    if hg == 2 and b[0][3] == 'north-west': e, X, Y, h, l = b[0]
    return h, bool(l), 0, (0, 0), X, Y
def quay_(q, g, c): return q if not g else np.array(Image.fromarray(q).rotate(g, Image.NEAREST, center=c))


@lru_cache(None)
def vm_mau(h):      # vương miện cũ trên hình đứng yên (cửa sổ 80x80)
    g = doc(f'{T7}goc_{SO[h]}.png'); r, b = g[..., 0].astype(int), g[..., 2].astype(int); m = (g[..., 3] > 128) & (r >= b + 25); m[MAT[h][2] + 18:] = False; m[:, :MAT[h][0] - 4] = False; m[:, MAT[h][1] + 4:] = False; lb, n = nd.label(m, K3); z = np.bincount(lb.ravel()); z[0] = 0; return lb == z.argmax()
@lru_cache(None)
def dai_kn(so, hg, i):      # dải lưỡi kiếm: (u dọc lưỡi, v ngang lưỡi, nửa bề rộng, các u thấy đủ hai mép vàng)
    q = o_kn(so, hg, i); x, y, a = kiem_kn(so, hg, i); a = np.radians(a); yy, xx = np.mgrid[:q.shape[0], :q.shape[1]]; u = (xx - x) * np.sin(a) - (yy - y) * np.cos(a); v = (xx - x) * np.cos(a) + (yy - y) * np.sin(a); w = 7.2 if hg == 0 else 4.6
    r_, b_ = q[..., 0].astype(int), q[..., 2].astype(int); vang = (q[..., 3] > 128) & (r_ >= b_ + 25); g = vang & (np.abs(v) <= w + 2.5) & (u > 14) & (u < 52); vv = v[g]
    if len(vv) > 20: v = v - (np.percentile(vv, 4) + np.percentile(vv, 96)) / 2
    du = np.floor(u).astype(int); t = [k for k in range(4, 68) if (vang & (du == k) & (v > w - 3) & (v < w + 1.6)).any() and (vang & (du == k) & (v < 3 - w) & (v > -w - 1.6)).any()]
    dv = np.round(v).astype(int); n_ = int(w); giua = {k: np.median(q[(du >= 24) & (du <= 48) & (dv == k) & (q[..., 3] > 128)][:, :3], 0) if ((du >= 24) & (du <= 48) & (dv == k) & (q[..., 3] > 128)).sum() > 6 else None for k in range(-n_, n_ + 1)}      # mặt cắt mẫu của lưỡi: chỗ khác hẳn mẫu là bị tóc / vương miện che
    def lech(k): o = [np.abs(q[m][:, :3].astype(float) - giua[j]).mean() if (m := (du == k) & (dv == j)).any() and giua[j] is not None else 0 for j in giua]; return np.mean(o)
    t = [k for k in t if lech(k) < 34]; return u, v, w, t


def doi2(q, h, X, Y, L, lat, truoc, luoi_, dai=None, tay=None, het=False, chan=None, lung=None):      # đội mũ, bỏ tóc cũ theo mảng nối liền từ vương miện. truoc: phần nằm trước mũ; luoi_: lưỡi kiếm; dai: để dựng lại đoạn lưỡi bị tóc che
    f = (lambda m: None if m is None else m[:, ::-1]) if lat else (lambda m: m); q, truoc, luoi_, tay = f(q), f(truoc), f(luoi_), f(tay); H, W_ = q.shape[:2]; X = W_ - 80 - X if lat else X; dai = dai and (f(dai[0]), f(dai[1]), *dai[2:])
    def dan(W, a, x0, y0): ys, xs = np.nonzero(a[..., 3] > 0); y, x = ys + y0, xs + x0; z = (y >= 0) & (y < H) & (x >= 0) & (x < W_); W[y[z], x[z]] = a[ys[z], xs[z]]
    M = np.zeros_like(q); dan(M, mu(7, h)[0], X, Y); che = M[..., 3] > 0; ys, xs = np.nonzero(che); xa, xb, day = xs.min(), xs.max(), ys.max(); x0, x1, yn, vt = HOP[h]; tren = Y + vt; giua = X + (x0 + x1) // 2; yy, xx = np.mgrid[:H, :W_]
    r_, g_, b_ = [q[..., k].astype(int) for k in range(3)]; co = q[..., 3] > 128; sg = sang(q); vang = co & (r_ >= b_ + 12); toi = co & ~vang & (sg < 98)
    vm = np.zeros((H, W_), bool); y, x = np.nonzero(nd.binary_dilation(np.pad(vm_mau(h), 3), K3, 2)[3:-3, 3:-3]); y, x = y + Y, x + X; z = (y >= 0) & (y < H) & (x >= 0) & (x < W_); vm[y[z], x[z]] = True; vm &= vang & ~((sg > 150) & (g_ > 170) & (b_ > 150))
    if chan is not None: vm &= ~f(chan)
    # tóc: mảng sáng tím nhạt nối liền từ đỉnh đầu
    loi = co & (sg >= 98) & (b_ >= r_ + 8) & ~luoi_; loi |= co & (b_ >= r_ + 22) & (sg >= 86) & ~luoi_; loi |= co & (sg >= 205) & (b_ >= r_ + 1) & ~luoi_
    mat = (yy > tren) & ((xx >= xa) & (xx <= xb) if h == 'south' else (xx >= xa) & (xx < X + x1 - 3) if h in ('west', 'south-west') else np.zeros((H, W_), bool))      # khuôn mặt: không đụng
    if tay is not None: loi &= ~tay
    goc = loi & (np.abs(xx - giua) <= 13) & (yy > tren - 26) & (yy < tren + 4); lb, n = nd.label(loi, K1); T_ = np.isin(lb, list(set(np.unique(lb[goc])) - {0})); T_ = (nd.binary_closing(np.pad(T_, 3), K3)[3:-3, 3:-3] & co & ~vang & ~luoi_) | T_
    dx = np.maximum(xx - xb, 0) if h != 'north' else np.maximum(np.maximum(xx - xb, xa - xx), 0); duoc = yy >= day - 2 - .22 * dx if h != 'north-west' else (yy >= day - 13 - .1 * dx) & (xx > xb - 6) | (yy >= day - 2)
    if h == 'south': bo = T_ & ((yy < tren) | (((xx > xb) | (xx < xa)) & (yy < day + 14)))
    elif h[:5] == 'north': bo = T_ & ~duoc; bo |= T_ & (xx < xa) & (yy < day + 2) if h != 'north' else False
    else:      # nhìn ngang: chùm tóc trên vương miện thì bỏ, lọn tóc dài bay sau gáy thì giữ
        ng = T_ & ~che & ((xx > X + x1 - 3) | (yy < tren)); lb, n = nd.label(ng, K3); chum = np.isin(lb, list(set(np.unique(lb[ng & (yy < Y + 36)])) - {0})) & ng
        def lan(goc, trong):
            dd = np.full((H, W_), 1e9); cu = goc & trong; dd[cu] = 0; k = 0
            while cu.any() and k < 70: k += 1; m_ = nd.binary_dilation(cu, K1) & trong & (dd > 1e8); dd[m_] = k; cu = m_
            return dd
        a_ = lan(chum & (yy <= tren + 1), chum); b2 = lan(chum & ((yy >= day + 11) | (yy > day - 2) & (yy <= day + 4) & (xx <= xb + 2)), chum); bo = chum & ((a_ <= b2) | ~duoc); bo |= T_ & (xx < xa) & (yy < day)
        if het: bo |= ng
    if het and h[:5] == 'north': bo |= T_
    bo = (bo | vm) & ~che; ho = nd.binary_dilation(~co, K3)      # viền tối ngoài cùng của phần tóc bị bỏ
    sat = nd.binary_dilation(bo, K3) & toi & ~che & ~luoi_; giu_ = co & ~toi & ~bo & ~che; bo |= sat & (ho | ~nd.binary_dilation(giu_, K3)); 
    if tay is not None: bo &= ~tay | vm
    a = q.copy(); a[bo] = 0
    mep = T_ & ~bo & ~che & nd.binary_dilation(bo & T_, K1); c = q[nd.binary_dilation(T_, K1) & toi & (b_ > r_ + 25)]; a[mep, :3] = np.median(c[:, :3], 0) if len(c) else (72, 66, 118)
    if dai:      # đoạn lưỡi từng bị tóc / vương miện che: lặp lại mặt cắt sạch gần nhất
        u, v, w, t = dai; du = np.floor(u).astype(int); sach = [k for k in t if not (vm & (du == k) & (np.abs(v) <= w + 1)).any()]; sach = [k for k in sach if k + 1 in sach and k + 2 in sach]
        if sach:
            S_ = np.array(sach); can = (np.abs(v) <= w + .4) & (u >= 5) & (u <= max(sach)) & ~che & (a[..., 3] == 0) & bo; can |= bo & (np.abs(v) <= w + .4) & vm & (u >= 5) & (u <= max(sach)); can |= (np.abs(v) <= w + .4) & (u >= lung) & (u < min(sach)) & (co | bo) if lung is not None else False
            a[can & ~che] = 0
            for y, x in zip(*np.nonzero(can & ~che)):
                k = S_[np.argmin(np.abs(S_ - du[y, x]))]; k += (du[y, x] - k) % 3 if abs(du[y, x] - k) > 3 else 0; m = (np.abs(u - k - .5) <= 1.2) & co & (np.abs(v - v[y, x]) <= .8); p = np.argwhere(m)
                if len(p): p = p[np.argmin([abs(v[b0, b1] - v[y, x]) for b0, b1 in p])]; a[y, x] = q[p[0], p[1]]; luoi_ = luoi_.copy(); luoi_[y, x] = True; truoc = truoc.copy(); truoc[y, x] |= truoc.any()
    tr = truoc & ~(vm & ~luoi_); c2 = a[..., 3] > 128; lb, n = nd.label(c2 | che, K3); z = np.bincount(lb.ravel()); z[0] = 0; gan = (yy < day + 8) & (np.abs(xx - giua) < 46); a[c2 & (z[lb] < (70 if h == 'north' else 40)) & ~luoi_ & gan & ~mat & ~(chan if chan is not None and h == 'north' else np.zeros_like(c2))] = 0
    lb, n = nd.label(c2 & ~che & (T_ | toi | ~vang), K3); z = np.bincount(lb.ravel()); z[0] = 0; a[c2 & ~che & (z[lb] < 22) & ~luoi_ & gan & (z[lb] > 0) & ~nd.binary_dilation(tay if tay is not None else np.zeros_like(c2), K3) & (T_ | (yy < tren)) & ~mat] = 0
    lb, n = nd.label((a[..., 3] > 128) & ~che, K3); z = np.bincount(lb.ravel()); z[0] = 0; a[(lb > 0) & (z[lb] < 14) & gan & (yy < (day - 5 if h[:5] == 'north' else tren + 6)) & ~(chan if chan is not None else np.zeros_like(che))] = 0
    a[che & ~tr] = M[che & ~tr]; D_ = np.zeros_like(q); dan(D_, L, X - 16, Y - 24); D_[tr & co] = 0; return f(a), f(D_), f(tr)


def doi_kn(so, hg, i, L_k=0, kieu='bay'):      # một ô người đội mũ; L_k: khung lông trĩ
    q = o_kn(so, hg, i).copy(); h, lat, g, c, X, Y = cho_kn(so, hg, i); co = q[..., 3] > 128; u, v, w, t = dai_kn(so, hg, i); du = np.floor(u).astype(int); kk = luoi_kn(so, hg, i); kk = (kk & (du >= min(t, default=0)) if hg == 2 else kk) | (co & (np.abs(v) <= w) & np.isin(du, t)); vang = co & (q[..., 0].astype(int) >= q[..., 2].astype(int) + 12); chan = vang & (np.abs(u) <= 4) & (np.abs(v) <= 14)
    if hg == 2: chan = np.zeros_like(co)
    if (so, hg, i) in GIU: x0, y0, x1, y1 = GIU[so, hg, i]; chan[y0:y1, x0:x1] = co[y0:y1, x0:x1]
    if (so, hg, i) in XOA: x0, y0, x1, y1 = XOA[so, hg, i]; b_ = np.zeros_like(co); b_[y0:y1, x0:x1] = True; q[b_ & ~kk & ((q[..., 0].astype(int) >= q[..., 2].astype(int) + 12) | (sang(q) > 78))] = 0; co = q[..., 3] > 128
    tr = kk if hg < 2 and (so, hg, i) not in SAU_ else np.zeros_like(kk)
    lk = long_khung(7, kieu, h); ch_ = CHUOI.get(h) if kieu == 'bay' else None; L = lk[ch_[L_k % len(ch_)] if ch_ else L_k % 12]; tay = None
    if hg == 1:      # cánh tay từ chắn kiếm tới vai: không được bỏ
        gx, gy, _ = kiem_kn(so, hg, i); sx, sy = X + 40 + (9 if gx > X + 40 else -9), Y + 56; yy, xx = np.mgrid[:q.shape[0], :q.shape[1]]; dl = max(1e-6, (sx - gx) ** 2 + (sy - gy) ** 2); k = np.clip(((xx - gx) * (sx - gx) + (yy - gy) * (sy - gy)) / dl, 0, 1); tay = np.hypot(xx - gx - k * (sx - gx), yy - gy - k * (sy - gy)) <= 8
    xo = lambda m: m if not g or m is None else quay_(m.astype(np.uint8) * 255, g, c) > 0
    a, D_, _ = doi2(quay_(q, g, c), h, X, Y, L, lat, xo(tr), xo(kk), (u, v, w, t) if not g else None, xo(tay), (so, hg, i) in HET, xo(chan), None if hg < 2 else -9 if (so, hg, i) in KHUAT else 5); a, D_ = np.ascontiguousarray(a), np.ascontiguousarray(D_)
    for x0, y0, x1, y1, tat in XOA2.get((so, hg, i), []): b_ = np.zeros_like(co); b_[y0:y1, x0:x1] = True; a[b_ & (sang(a) > 70) & ((a == q).all(-1) | bool(tat)) & (bool(tat) | (a[..., 0].astype(int) < a[..., 2].astype(int) + 12))] = 0
    if g:      # chỉ xoay phần mũ và phần bị bỏ, thân người giữ nguyên điểm ảnh
        p = quay_(q, g, c); m_ = (a[..., 3] > 0) & (a != p).any(-1); bo = quay_((((p[..., 3] > 0) & (a[..., 3] == 0)) * 255).astype(np.uint8), -g, c) > 0; M = a.copy(); M[~m_] = 0; M = quay_(M, -g, c); D_ = quay_(D_, -g, c); a = q.copy(); a[bo & ~kk] = 0; m_ = (M[..., 3] > 0) & ~tr; a[m_] = M[m_]; D_[tr & co] = 0
    lb, n_ = nd.label(a[..., 3] > 0, K3); z = np.bincount(lb.ravel()); z[0] = 0; a[(z[lb] < 14) & ~kk] = 0
    W = Image.fromarray(a.copy()); W.alpha_composite(Image.fromarray(D_.copy())); return W


def bang(so, hg, ra, ds=None, K=3, truoc=0):      # trên: gốc, dưới: đội mũ (truoc=1)
    from PIL import ImageDraw
    so, hg, K, truoc = int(so), int(hg), int(K), int(truoc); I = range(tin(so)[3][hg]) if not ds else [int(v) for v in ds.split(',')] if ':' not in ds else range(*[int(v) for v in ds.split(':')]); cw, chh = 104, 104; n = 24 // K; hs = -(-len(I) // n) * (1 + truoc); W = Image.new('RGB', (n * cw * K, hs * chh * K), (64, 78, 60)); d = ImageDraw.Draw(W)
    for j, i in enumerate(I):
        h, l, g, c, X, Y = cho_kn(so, hg, i); mx = X + (HOP[h][0] + HOP[h][1]) // 2 if not l else X + 79 - (HOP[h][0] + HOP[h][1]) // 2; x0, y0 = mx - cw // 2, Y - 20
        for t in range(1 + truoc): im = doi_kn(so, hg, i, i) if t == truoc else Image.fromarray(o_kn(so, hg, i)); a = im.crop((x0, y0, x0 + cw, y0 + chh)).resize((cw * K, chh * K), 0); p = (j % n * cw * K, (j // n * (1 + truoc) + t) * chh * K); W.paste(a, p, a); d.text((p[0] + 3, p[1] + 2), f'{i} {"~" if l else ""}{h} {g or ""}', fill='yellow')
    W.save(ra)


# ---- ghép vào cảnh đã duyệt của chiêu (map, đối thủ, hiệu ứng giữ nguyên, chỉ thay hình người)
VE_TU = {(1, 0): 36, (1, 1): 62, (1, 2): 63}      # từ khung này là đứng yên: lông trĩ đung đưa nhẹ
@lru_cache(None)
def gio_long(so, hg):      # nhịp -> (kiểu, khung lông); đồng hồ lông đứng lại lúc khựng đòn
    import gif_kiem_nam_b3 as g, gif_kiem_nam_huong as gd
    z = gd.goc(so) if hg == 0 else gd.BaiD(so, HG_[hg]); L, nh = khoa(so, hg); R = []; ve = VE_TU.get((so, hg), 999); d0 = None
    for k, i in enumerate(nh):
        tau, _ = g.rn._warp(k * g.DT, z.PA); b = int(tau / .06); h = cho_kn(so, hg, i)[0]
        if i < ve: R.append(('bay', b)); cu = (h, b); continue
        if d0 is None:      # nối vào khung đung đưa giống nhất
            ch_ = CHUOI.get(cu[0]); A = long_khung(7, 'bay', cu[0])[ch_[cu[1] % len(ch_)] if ch_ else cu[1] % 12].astype(int); D = [np.abs(A - x.astype(int)).sum() for x in long_khung(7, 'dua', h)]; d0 = int(np.argmin(D)); t0 = k * g.DT
        R.append(('dua', d0 + int((k * g.DT - t0) / .09)))
    return R
_o = {}
def o_mu(so, hg, i, L_k, kieu):
    if (so, hg, i, L_k, kieu) not in _o: _o[so, hg, i, L_k, kieu] = doi_kn(so, hg, i, L_k, kieu)
    return _o[so, hg, i, L_k, kieu]
def khung_mu(a):      # một khung ảnh động: người đội mũ
    so, hg, k = a; import gif_kiem_nam_b3 as g, gif_kiem_nam_b3b as gb, gif_kiem_nam_huong as gd
    L, nh = khoa(so, hg); i = nh[k]; kieu, l = gio_long(so, hg)[k]; kiem_kn(so, hg, i); [kiem_kn(so, hg, j) for j in set(nh)]
    if '_goc' not in _o: _o['_goc'] = (g.nguoi, gb.nguoi, gd.nguoid, gd.ve_nguoi)
    n0, n1, d0, v0 = _o['_goc']; m_ = g if so == 1 else gb; tim_ = lambda key: i if L[i][:len(key)] == key else next((j for j, x in enumerate(L) if x[:len(key)] == key), None); cot, mot, cao, _ = tin(so); nua = bang_kn(so).shape[1] // cot // 2; chan = int(re.findall(r'chan = (\d+)', open(BANG, encoding='utf8').read())[so - 1])
    try:
        if hg == 0:
            def nguoi_(c, f):
                j = tim_((c, f)); im = (n0 if so == 1 else n1)(c, f)
                if j is None: return im
                q = o_mu(so, 0, j, l, kieu).transpose(Image.FLIP_LEFT_RIGHT); W = Image.new('RGBA', im.size); W.paste(q, (g.FX - nua + 1, g.FY - chan)); return W
            m_.nguoi = nguoi_; return m_.khung(k) if so == 1 else None
        def ve_(z, u): key, im, neo = v0(z, u); j = tim_(key); return (key, o_mu(so, hg, j, l, kieu), (nua, chan)) if j is not None else (key, im, neo)
        def nguoid_(c, f, h):
            im = d0(c, f, h); j = next((j for j, x in enumerate(L) if x == (c, f, h)), None)
            if j is None: return im
            W = Image.new('RGBA', im.size); W.paste(o_mu(so, hg, j, l, kieu), (gd.ch.CHAN[h][0] + gd.LE - nua, gd.ch.CHAN[h][1] + gd.LE - chan)); return W
        def ve2(z, u): gd.nguoid = d0; r = ve_(z, u); gd.nguoid = nguoid_; return r
        gd.ve_nguoi = ve2; gd.nguoid = nguoid_; return gd.khungd((so, HG_[hg], k))
    finally: g.nguoi, gb.nguoi, gd.nguoid, gd.ve_nguoi = _o['_goc']
def mau_gif(A):
    rg = np.random.default_rng(1); q = np.concatenate([np.array(a).reshape(-1, 3)[rg.integers(a.size[0] * a.size[1], size=1700)] for a in A[::2]]); s = np.concatenate([(lambda v: v[v[:, 3] > 128][:, :3])(np.array(doi_kn(1, hg, i, 3)).reshape(-1, 4)) for hg, i in ((0, 0), (0, 10), (1, 0), (1, 4), (2, 0), (2, 7))]); s = s[rg.integers(len(s), size=90000)]; return Image.fromarray(np.concatenate([q, s]).astype(np.uint8)[None]).quantize(255, kmeans=3)
def gif(so, ra, phan='nd', nhan=5):      # phần n: đánh ngang -> ra.gif; phần d: xuống | lên -> ra_doc.gif (chạy hai phần cùng lúc cho nhanh)
    from concurrent.futures import ProcessPoolExecutor
    import gif_kiem_nam_b3 as g
    so = int(so)
    def luu(F, p): bm = mau_gif(F); g.rn.luu(([a.quantize(palette=bm, dither=0) for a in F], p, 30)); print(p, len(F), round(os.path.getsize(p) / 1e6, 1), 'MB')
    with ProcessPoolExecutor(int(nhan)) as ex: ve = lambda h: list(ex.map(khung_mu, [(so, h, k) for k in range(len(khoa(so, h)[1]))], chunksize=6)); N = ve(0) if 'n' in phan else []; D, B = (ve(1), ve(2)) if 'd' in phan else ([], [])
    if N: luu(N, ra + '.gif')
    if D:
        W, H = D[0].size; T = []
        for k in range(max(len(D), len(B))): a = Image.new('RGB', (2 * W + 6, H), (20, 18, 24)); a.paste(D[min(k, len(D) - 1)], (0, 0)); a.paste(B[min(k, len(B) - 1)], (W + 6, 0)); T.append(a)
        luu(T, ra + '_doc.gif')
def soi_gif(so, hg, ds, ra, k_=1.):      # vài khung ảnh động xếp cạnh nhau để soát
    from concurrent.futures import ProcessPoolExecutor
    from PIL import ImageDraw
    so, hg, k_ = int(so), int(hg), float(k_); I = [int(v) for v in ds.split(',')] if ':' not in ds else list(range(*[int(v) for v in ds.split(':')]))
    with ProcessPoolExecutor(5) as ex: A = list(ex.map(khung_mu, [(so, hg, k) for k in I], chunksize=2))
    w, h = int(A[0].width * k_), int(A[0].height * k_); c = max(1, 2500 // w); W = Image.new('RGB', (c * w, -(-len(A) // c) * h)); d = ImageDraw.Draw(W)
    for j, a in enumerate(A): W.paste(a.resize((w, h), Image.LANCZOS) if k_ != 1 else a, (j % c * w, j // c * h)); d.text((j % c * w + 4, j // c * h + 3), str(I[j]), fill='red')
    W.save(ra)


if __name__ == '__main__': globals()[sys.argv[1]](*sys.argv[2:])
