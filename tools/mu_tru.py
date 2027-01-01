"""Mũ khó: mũ trụ tướng có hai lông trĩ dài, đội cho kiếm nam (đứng, đi, chạy, đánh). AI vẽ mũ, máy tách, đặt chỗ, ghép.
   python tools/mu_tru.py ve <seed>     (10 lượt: 5 hướng đứng + 4 dáng chạy)"""
import os, sys; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image
T = 'gen_ai/trang_bi/mu/tru_'; PHOI = 'gen_ai/trang_bi/phoi/kim_kiem_nam_di.png'; O = 128
HG = {'dung': {'south': 1, 'south-west': 9, 'west': 2, 'north-west': 10, 'north': 0}, 'di': {'south': 4, 'south-west': 11, 'west': 5, 'north-west': 12, 'north': 3}, 'chay': {'south': 7, 'south-west': 13, 'west': 8, 'north-west': 14, 'north': 6}}
MAU = [('dung', h, 0) for h in HG['dung']] + [('chay', 'west', 4), ('chay', 'south-west', 4), ('chay', 'south', 4), ('chay', 'north', 4)]
CUA = {'south': (24, 0), 'north': (24, 0), 'south-west': (30, 0), 'west': (32, 0), 'north-west': (32, 0)}      # góc cửa sổ 80x80 trong ô 128 (chân ở y=96): nửa người trên + khoảng trống cho lông trĩ
TA = ('The young swordsman now wears an ornate ancient East Asian general battle helmet that replaces the small gold crown and the white plume ponytail on top of his head. '
      'The helmet is a smooth rounded dome of deep midnight navy lacquered steel with polished gold ribs and a thick gold brow band, a gold flame-shaped crest plate in the front center with one small red gem, and a navy scale-armour neck guard with gold trim hanging down over the ears and the nape. '
      'From the top of the helmet rise two very long slender pheasant tail feathers, cream and golden brown with dark bands, sweeping up and then curving backward and down in one elegant arc behind him, like a heroic general in Chinese opera. '
      'The helmet fits snugly on his head, it covers the forehead hair and the top of the head completely. The face, eyes and the long silver white hair falling below the helmet stay exactly the same. Same helmet, same size in every frame, seen from the matching direction. '
      'Keep the face, the clothes, the shoulder armour, the pose and the crisp pixel art style exactly the same. No horns, no weapon.')


def o(bo, h, c): P = Image.open(PHOI).convert('RGBA'); r = HG[bo][h]; return P.crop((c * O, r * O, c * O + O, r * O + O))
def cua(a, h): x, y = CUA[h]; return a.crop((x, y, x + 80, y + 80))


def ve(seed):
    import cuoi_ngua_ai as ai; from thay_ao import cho_job
    d = f'{T}{seed}/'; os.makedirs(d, exist_ok=True); u = []
    for i, (bo, h, c) in enumerate(MAU): p = f'{d}goc_{i}.png'; cua(o(bo, h, c), h).save(p); u.append(ai.tai_len(p))
    t = ai.mcp('edit_image', dict(image_urls=u, description=TA, width=80, height=80, seed=int(seed), no_background=True)); j = cho_job(t)
    if not j: raise SystemExit(t[:600])
    open(d + 'job.txt', 'w').write(j); ai.cho_xong(j, d + 've_{}.png', len(MAU)); bang(seed)


def bang(seed, ra=None):
    d = f'{T}{seed}/'; W = Image.new('RGB', (9 * 240, 480), (64, 78, 60))
    for i in range(9):
        for j, p in enumerate(('goc', 've')):
            if os.path.exists(f'{d}{p}_{i}.png'): a = Image.open(f'{d}{p}_{i}.png').convert('RGBA').resize((240, 240), 0); W.paste(a, (i * 240, j * 240), a)
    W.save(ra or d + 'soi.png')



# lông trĩ đung đưa: khung đầu = khung cuối nên lặp liền; ô 96x96 thì 12 khung = 1 lượt
LONG = {'dua': 'The two long pheasant tail feathers on top of the helmet sway softly and bob up and down, a slow ripple travels from the root of the feathers to their thin tips. ',
        'bay': 'He is running fast into the wind: the two long pheasant tail feathers on top of the helmet stream backward, whipping and bouncing up and down in smooth waves from root to tip. '}
YEN = 'Everything else is frozen like a statue: the helmet, the head, the face, the hair, the arms and the body do not move at all. The feathers keep the same length, thickness and colour. Seamless loop, clean crisp pixel art, no particles, no wind lines.'
def long(seed, kieu, chon):      # chon: số hình trong MAU, cách nhau dấu phẩy
    import cuoi_ngua_ai as ai; from thay_ao import cho_job; from concurrent.futures import ThreadPoolExecutor
    d = f'{T}{seed}/'
    def mot(i):
        W = Image.new('RGBA', (96, 96)); a = Image.open(f'{d}ve_{i}.png').convert('RGBA'); W.paste(a, (8, 16)); p = f'{d}vao_{i}.png'; W.save(p); u = ai.tai_len(p); h = MAU[i][1]
        t = ai.mcp('animate_image_pixminimax', dict(description=LONG[kieu] + YEN, frame_count=12, first_frame_url=u, last_frame_url=u, direction=h, view='low top-down', subject_description='upper body of a young warrior with long silver white hair wearing a navy and gold ancient East Asian general helmet with two very long pheasant tail feathers', initial_pose='standing still', seed=40 + i))
        j = cho_job(t)
        if not j: print(t[:300]); return
        r = f'{d}{kieu}_{i}'; os.makedirs(r, exist_ok=True); ai.cho_xong(j, r + '/{:02d}.png', 13); print(r, flush=True)
    with ThreadPoolExecutor(5) as ex: list(ex.map(mot, [int(x) for x in chon.split(',')]))


def bang_long(seed, chon, ra, K=3):
    K = int(K)
    d = f'{T}{seed}/'; C = chon.split(','); W = Image.new('RGB', (13 * 96 * K, len(C) * 96 * K), (64, 78, 60))
    for j, c in enumerate(C):
        for k in range(13): a = Image.open(f'{d}{c}/{k:02d}.png').convert('RGBA').resize((96 * K, 96 * K), 0); W.paste(a, (k * 96 * K, j * 96 * K), a)
    W.save(ra)



from functools import lru_cache
from scipy import ndimage as nd
K3 = np.ones((3, 3)); K1 = nd.generate_binary_structure(2, 1); SO = {h: i for i, (b, h, c) in enumerate(MAU) if b == 'dung'}
def doc(p): return np.array(Image.open(p).convert('RGBA'))
def sang(q): return q[..., :3].astype(int).sum(-1) / 3
def toc(q): r, g, b = [q[..., i].astype(int) for i in range(3)]; return (q[..., 3] > 128) & (b >= r + 4) & (b - r < 75) & (sang(q) > 88)      # tóc bạc ánh tím
def loc(m, n, k=K3): lb, c = nd.label(m, k); z = np.bincount(lb.ravel()); z[0] = 0; return z[lb] >= n


# hộp thân mũ (x0, x1, hàng đáy núm mũ) trong cửa sổ 80x80, hàng vành trán: đo trên hình AI vẽ
HOP = {'south': (28, 58, 29, 47), 'south-west': (17, 50, 29, 46), 'west': (17, 50, 32, 47), 'north-west': (24, 56, 26, 44), 'north': (18 + 0, 49, 27, 44)}
@lru_cache(None)
def mu(seed, h):      # tách mũ ra khỏi hình AI vẽ: (thân mũ, lông trĩ), ô 80x80 như cửa sổ
    i = SO[h]; g, v = (doc(f'{T}{seed}/{p}_{i}.png') for p in ('goc', 've')); a, b = g[..., 3] > 128, v[..., 3] > 128; x0, x1, yn, _ = HOP[h]; yy, xx = np.mgrid[:80, :80]
    df = np.abs(g[..., :3].astype(int) - v[..., :3]).sum(-1); m = b & (~a | (df > 30)); r_, g_, b_ = [v[..., k].astype(int) for k in range(3)]
    nau = b & ((r_ >= b_ + 12) | (sang(v) > 185)); ria = {'south-west': xx >= 43 + 0 * yy, 'north-west': xx >= 49 + (yy - 26) * .27}.get(h, xx > 99)      # lông trĩ thả sát mép mũ
    L0 = nau & ria & (yy >= yn - 1) & (yy < 58); trong = (yy >= yn) & (xx >= x0) & (xx <= x1) & ~L0; than = nd.binary_opening(np.pad(m & trong, 4), K3)[4:-4, 4:-4]; than = nd.binary_dilation(than, K3) & m & trong; than = loc(than, 60)
    lo = nd.binary_fill_holes(nd.binary_closing(np.pad(than, 4), K3))[4:-4, 4:-4] & b & trong; t_ = toc(v) | ((r_ > 215) & (g_ > 160) & (b_ > 130))      # chấm trùng màu với hình cũ trong lòng mũ; tóc, da dưới mép thì bỏ
    day = np.array([np.nonzero(than[:, x] & ~t_[:, x])[0].max() if (than[:, x] & ~t_[:, x]).any() else -1 for x in range(80)]); than = lo & (yy <= day[None, :])
    for _ in range(4): than &= ~(t_ & (yy > HOP[h][3] - 3) & ~np.roll(than, -1, 0))
    if h == 'north-west': than &= ~(nau & (xx >= 54)) & ~(nau & (xx >= 51) & (yy < 43))
    than = loc(than, 40); L = b & ~than & (~a | (df > 30)) & (nau | (yy < yn)) & ((yy < yn) | (xx < x0) | (xx > x1 - 2) | L0); L = loc(L, 24) | (L & nd.binary_dilation(loc(L, 24), np.ones((5, 5))))
    if h == 'south': than &= ~((sang(v) < 62) & (yy >= 50) & ((xx <= 30) | (xx >= 55)))
    A, B = v.copy(), v.copy(); A[~than] = 0; B[~L] = 0; return A, B


def soi_mu(seed, ra, K=7):
    W = Image.new('RGB', (5 * 80 * K, 3 * 80 * K), (150, 60, 150))
    for i, h in enumerate(SO):
        A, B = mu(seed, h); g = doc(f'{T}{seed}/goc_{SO[h]}.png'); C = Image.fromarray(g); 
        for j, q in enumerate((A, B)): im = Image.fromarray(q).resize((80 * K, 80 * K), 0); W.paste(im, (i * 80 * K, j * 80 * K), im)
        C.alpha_composite(Image.fromarray(A)); C.alpha_composite(Image.fromarray(B)); C = C.resize((80 * K, 80 * K), 0); W.paste(C, (i * 80 * K, 2 * 80 * K), C)
    W.save(ra)



# ---- dò đầu: mẫu = vương miện + mặt (phần cứng, không lung lay theo tóc) của hình đứng yên
MAT = {'south': (28, 58, 19, 53), 'south-west': (18, 48, 19, 53), 'west': (17, 42, 20, 53), 'north-west': (24, 50, 16, 46), 'north': (18, 48, 17, 44)}
def cung(q):      # màu vàng vương miện / da / mắt đậm: phần dùng để dò
    r, g, b = [q[..., i].astype(int) for i in range(3)]; return (q[..., 3] > 128) & (r >= b + 12)
@lru_cache(None)
def mau(h):
    g = doc(f'{T}7/goc_{SO[h]}.png'); x0, x1, y0, y1 = MAT[h]; m = np.zeros((80, 80), bool); m[y0:y1, x0:x1] = True; m &= g[..., 3] > 128; w = np.where(cung(g), 3., 1.) * m; ys, xs = np.nonzero(m); return g[ys, xs, :3].astype(int), ys, xs, w[ys, xs]


def diem(q, h, dx, dy, lat=False):      # lệch màu trung bình khi đặt góc cửa sổ của mẫu ở (dx, dy)
    c, ys, xs, w = mau(h); H, W = q.shape[:2]; x = (79 - xs if lat else xs) + dx; y = ys + dy; o = (x >= 0) & (x < W) & (y >= 0) & (y < H); e = np.full(len(ys), 400.); a = q[y[o], x[o]]; e[o] = np.where(a[:, 3] > 128, np.minimum(np.abs(a[:, :3].astype(int) - c[o]).sum(1), 300), 330); return float((e * w).sum() / w.sum())


def do_dau(q, h, tam_, r=7, lat=False): return min((diem(q, h, tam_[0] + dx, tam_[1] + dy, lat) + .3 * (abs(dx) + abs(dy)), tam_[0] + dx, tam_[1] + dy) for dx in range(-r, r + 1) for dy in range(-r, r + 1))


def theo_di(bo, h):      # chỗ cửa sổ mũ trong 16 ô 128 của một hàng
    return [do_dau(np.array(o(bo, h, c)), h, CUA[h]) for c in range(16)]


def do_het(seed=7):
    from concurrent.futures import ProcessPoolExecutor
    K = [(bo, h) for bo in HG for h in HG[bo]]
    with ProcessPoolExecutor(4) as ex: R = list(ex.map(theo_di, *zip(*K)))
    for (bo, h), r in zip(K, R): print(f'{bo:5}{h:11}', 'lệch', round(max(x[0] for x in r)), ' '.join(f'{x[1] - CUA[h][0]},{x[2] - CUA[h][1]}' for x in r))



# ---- lông trĩ từng khung, đặt theo núm mũ của hình đứng yên
@lru_cache(None)
def lech_mu(seed, k):      # mũ trong hình thứ k nằm lệch bao nhiêu so với mũ của hình đứng yên cùng hướng
    h = MAU[k][1]; A = mu(seed, h)[0]; v = doc(f'{T}{seed}/ve_{k}.png'); ys, xs = np.nonzero(A[..., 3] > 0); c = A[ys, xs, :3].astype(int); tot = (9e9,)
    for dx in range(-8, 9):
        for dy in range(-10, 11):
            x, y = xs + dx, ys + dy; z = (x >= 0) & (x < 80) & (y >= 0) & (y < 80); e = np.full(len(xs), 300.); a = v[y[z], x[z]]; e[z] = np.where(a[:, 3] > 128, np.abs(a[:, :3].astype(int) - c[z]).sum(1), 300); tot = min(tot, (e.mean(), dx, dy))
    return tot


@lru_cache(None)
def long_khung(seed, kieu, h):      # 12 khung lông trĩ (ô 112x112, góc cửa sổ mũ ở (16, 24))
    k = next((i for i, x in enumerate(MAU) if x[0] == ('chay' if kieu == 'bay' else 'dung') and x[1] == h), SO[h]); d = f'{T}{seed}/{kieu}_{k}/'; F = [doc(f'{d}{i:02d}.png') for i in range(12)]; _, dx, dy = lech_mu(seed, k); A = mu(seed, h)[0][..., 3] > 0
    H = np.zeros((96, 96), bool); ys, xs = np.nonzero(A); H[ys + dy + 16, xs + dx + 8] = True; v = np.zeros((96, 96, 4), np.uint8); v[16:, 8:88] = doc(f'{T}{seed}/ve_{k}.png'); n0 = HOP[h][2] + dy + 16; yy, xx = np.mgrid[:96, :96]; R = []
    yen = sum((f[..., 3] > 128).astype(int) for f in F) >= 12      # chỗ khung nào cũng có hình: thân người, mũ
    B = np.zeros((96, 96), bool); 
    for f in F:
        r, g, b = [f[..., i].astype(int) for i in range(3)]; nau = (f[..., 3] > 128) & (r >= b + 12); ro = (f[..., 3] > 128) & (yy < n0); med = np.median(np.stack([q[..., :3] for q in F]), 0); khac = np.abs(f[..., :3].astype(int) - med).sum(-1) > 70
        m = ro | (nau & ~H & (~yen | khac) & (yy < 74)); m |= nau & H & khac & (yy > n0 + 2) & (xx > np.nonzero(H.any(0))[0].max() - 8); lb, c = nd.label(m, K3); z = np.bincount(lb.ravel()); z[0] = 0; goc = set(np.unique(lb[n0 - 5:n0 + 1])) - {0}; m = np.isin(lb, list(goc)) | (z[lb] >= 14)
        q = f.copy(); q[~m] = 0; W = np.zeros((112, 112, 4), np.uint8); y, x = np.nonzero(m); W[y + 8 - dy, x + 8 - dx] = q[y, x]; R.append(W)
    return R


# ---- đội mũ vào một ô bất kỳ. (X, Y): góc cửa sổ 80x80 trong ô; lat: đầu quay ngược lại
def doi(q, h, X, Y, L, lat=False, truoc=None, seed=7, giu=None):      # truoc: mặt nạ phần nằm trước mũ (lưỡi kiếm); L: khung lông trĩ
    if lat: q = q[:, ::-1]; X = q.shape[1] - 80 - X; truoc = None if truoc is None else truoc[:, ::-1]; giu = None if giu is None else giu[:, ::-1]
    A = mu(seed, h)[0]; O_ = q.shape[0]; M = np.zeros((O_, q.shape[1], 4), np.uint8); D_ = np.zeros_like(M)
    def dan(W, a, x0, y0): ys, xs = np.nonzero(a[..., 3] > 0); y, x = ys + y0, xs + x0; z = (y >= 0) & (y < W.shape[0]) & (x >= 0) & (x < W.shape[1]); W[y[z], x[z]] = a[ys[z], xs[z]]
    dan(M, A, X, Y); che = M[..., 3] > 0; r = q.copy(); yy, xx = np.mgrid[:O_, :q.shape[1]]; x0, x1, yn, vt = HOP[h]; ys, xs = np.nonzero(che); day = ys.max(); tren = Y + vt; giua = X + (x0 + x1) // 2
    co = r[..., 3] > 128; tr = truoc if truoc is not None else np.zeros_like(co); gk = tr | (giu if giu is not None else np.zeros_like(co)); r_, g_, b_ = [r[..., i].astype(int) for i in range(3)]
    toc2 = (b_ >= r_ + 22) & (b_ - r_ < 78); toc2 |= co & (b_ >= r_) & (nd.convolve(toc2.astype(int), np.ones((3, 3), int), mode='constant') >= 4); mien = co & ~gk & ~che; t_ = mien & (toc2 | (sang(r) < 95)); hop = (np.abs(xx - giua) <= 15) & (yy < Y + yn + 5)      # hộp quanh vương miện cũ
    if h in ('west', 'south-west', 'north-west'): mien &= xx >= xs.min() - 3
    bo = mien & (yy < tren) & (toc2 | hop)
    # tóc hai bên / sau gáy: chùm tóc cũ (nối từ trên xuống) thì bỏ, tóc xoã (nối từ dưới diềm gáy) thì giữ
    vung = t_ & (yy >= tren - 2) & (yy < day + 14); xa = np.full(co.shape, 1e9); 
    ngoai = vung & ((xx > xs.max() - 1) | (xx < xs.min() + 1) if h in ('south', 'north') else (xx > X + x1 - 3)) 
    def lan(goc, trong, n=60):
        dd = np.full(goc.shape, 1e9); cu = goc & trong; dd[cu] = 0; k = 0
        while cu.any() and k < n: k += 1; m = nd.binary_dilation(cu, K1) & trong & (dd > 1e8); dd[m] = k; cu = m
        return dd
    a_ = lan(ngoai & (yy <= tren + 1), ngoai); b_ = lan(ngoai & (yy >= day + 11) | (ngoai & (yy > day - 2) & (yy <= day + 4) & (xx <= xs.max() + 2)), ngoai); bo |= ngoai & (a_ < 1e8) & ((a_ <= b_) | (yy < day - 1)); bo |= ngoai & (yy < day - 3)
    r[bo] = 0; c2 = r[..., 3] > 128; lb, n = nd.label(c2 | che, K3); z = np.bincount(lb.ravel()); z[0] = 0; r[c2 & (z[lb] < 40) & ~gk] = 0
    lb, n = nd.label(c2 & ~che, K1); z = np.bincount(lb.ravel()); z[0] = 0; r[c2 & ~che & (z[lb] < 26) & toc(r) & ~gk & (yy < day + 8)] = 0
    dan(D_, L, X - 16, Y - 24); r[che & ~tr] = M[che & ~tr]; 
    return (r[:, ::-1], D_[:, ::-1]) if lat else (r, D_)


GAME = 'nhan_vat/kim_kiem_nam_di_chuyen_8h.png'
@lru_cache(None)
def tam(): return doc(PHOI), doc(GAME)
@lru_cache(None)
def cho_dau(bo, h): return [x[1:] for x in theo_di(bo, h)]
CHUOI = {'south': [0, 1, 2, 1, 0, 5, 4, 5], 'north': [0, 1, 2, 1, 0, 11, 10, 11]}      # nhìn thẳng, nhìn lưng mà chạy: lông chỉ nảy vừa phải
def khung_long(bo, h, k, seed=7):
    if bo != 'chay': return long_khung(seed, 'dua', h)[k % 12]
    c = CHUOI.get(h, range(12)); return long_khung(seed, 'bay', h)[c[k % len(c)]]


def ghep(bo, h, c, k, mu_=True, kiem=True):      # một ô 128 hoàn chỉnh: phôi + kiếm sau lưng + mũ
    P, G = tam(); r = HG[bo][h]; s_ = (slice(r * O, r * O + O), slice(c * O, c * O + O)); p, g = P[s_].copy(), G[s_]; co = p[..., 3] > 128; vk = (g[..., 3] > 128) & (~co | (np.abs(g[..., :3].astype(int) - p[..., :3]).sum(-1) > 24)); vk = loc(vk, 24); vk |= nd.binary_closing(np.pad(vk, 3), K3)[3:-3, 3:-3] & (g[..., 3] > 128) & (np.abs(g[..., :3].astype(int) - p[..., :3]).sum(-1) > 0); V = g.copy(); V[~vk] = 0; W = Image.new('RGBA', (O, O)); sau = h[:5] != 'north'
    if mu_: X, Y = cho_dau(bo, h)[c]; p, D_ = doi(p, h, X, Y, khung_long(bo, h, k))
    if sau and kiem: W.alpha_composite(Image.fromarray(V))
    W.alpha_composite(Image.fromarray(p.copy()))
    if not sau and kiem: W.alpha_composite(Image.fromarray(V))
    if mu_: W.alpha_composite(Image.fromarray(D_.copy()))
    return W


def bang_ghep(ra, bo, K=2):
    K = int(K); W = Image.new('RGB', (8 * 112 * K, 5 * 2 * 104 * K), (64, 78, 60))
    for j, h in enumerate(HG[bo]):
        for c in range(16): a = ghep(bo, h, c, c).crop((8, 0, 120, 104)).resize((112 * K, 104 * K), 0); W.paste(a, (c % 8 * 112 * K, (j * 2 + c // 8) * 104 * K), a)
    W.save(ra)



# ---- đòn đánh J, JJ, JJJ: ô 150, chân ở (75, 112)
DON = 'chien_dau/kim_kiem_nam_combo.png'; OD = 150
@lru_cache(None)
def bang_don():
    A = doc(DON).copy(); q, n = A[OD:2 * OD, 6 * OD:7 * OD], A[OD:2 * OD, 3 * OD:4 * OD]      # khung 7 của JJ hướng ngang cụt mũi kiếm từ trước: nối bằng mũi kiếm khung 4
    m = np.array([[q[y, x, 3] > 128 for x in range(26, 40)] for y in range(90, 118)]); tot = min((float(np.abs(np.where(m[..., None], q[90:118, 26:40, :3], 0).astype(int) - np.where(n[90 + dy:118 + dy, 26 + dx:40 + dx, 3:] > 128, n[90 + dy:118 + dy, 26 + dx:40 + dx, :3], 0)).mean()), dx, dy) for dx in range(4, 16) for dy in range(-6, 7)); _, dx, dy = tot
    for y in range(80, 130):
        for x in range(0, 26):
            if n[y + dy, x + dx, 3] > 128: q[y, x] = n[y + dy, x + dx]
    return A
def o_don(r, c): return bang_don()[r * OD:r * OD + OD, c * OD:c * OD + OD]
def do_don(r):
    from itertools import product
    R = []; cu = None; HN = {0: ('west', 'south-west', 'north-west', 'south', 'north'), 1: ('south', 'south-west', 'west'), 2: ('north', 'north-west', 'west')}[r // 3]
    for c in range(17):
        q = o_don(r, c)
        if (q[..., 3] > 128).sum() < 200: R.append(None); continue
        B = []
        for h, lat in product(HN, (False, True)):
            x0 = CUA[h][0] + 11 if not lat else OD - 80 - CUA[h][0] - 11; tam_ = (x0, 16) if cu is None else (cu[0] if cu[2] == lat else 70 - cu[0], cu[1]); b = None
            for dx in range(-24, 25, 2):
                for dy in range(-14, 23, 2): e = diem(q, h, tam_[0] + dx, tam_[1] + dy, lat); b = min(b, (e, dx, dy)) if b else (e, dx, dy)
            e, X, Y = do_dau(q, h, (tam_[0] + b[1], tam_[1] + b[2]), 2, lat); B.append((e, h, lat, X, Y))
        B.sort(); R.append(B[:3]); cu = (B[0][3], B[0][4], B[0][2])
    return R


def do_het_don():
    from concurrent.futures import ProcessPoolExecutor
    import json
    with ProcessPoolExecutor(5) as ex: R = list(ex.map(do_don, range(9)))
    json.dump(R, open(f'{T}7/don.json', 'w'))
    for r, x in enumerate(R): print(r, ' | '.join('-' if b is None else ' '.join(f'{"~" if y[2] else ""}{"".join(w[0] for w in y[1].split("-"))}{y[0]:.0f}@{y[3]},{y[4]}' for y in b[:2]) for b in x))


def soi_o(ra, ds, K=5):      # ds: dung-west-3,... ; trên bản gốc, dưới đội mũ
    D_ = ds.split(','); W = Image.new('RGB', (len(D_) * 100 * K, 2 * 104 * K), (64, 78, 60))
    for i, x in enumerate(D_):
        bo, h, c = x.split(':'); c = int(c)
        for j, m in enumerate((False, True)): a = ghep(bo, h, c, c, m).crop((14, 0, 114, 104)).resize((100 * K, 104 * K), 0); W.paste(a, (i * 100 * K, j * 104 * K), a)
    W.save(ra)



HD = {(2, 2): ('south-west', 0), (2, 3): ('south', 0), (2, 4): ('south', 0), (2, 5): ('south-west', 1), (2, 10): ('south', 0), (2, 11): ('south', 0)}      # khung đầu đang quay: hướng đặt tay
KIEM = {(7, 1): (101.5, 39.2, 82, 63.7, 4.6), (7, 11): (85.4, 25.4, 78.3, 53.3, 4.6), (8, 16): (98.5, 32.9, 81, 66.9, 4.6), (8, 2): (42.7, 31.9, 56.3, 58.5, 4.6), (5, 3): (87.1, 32.7, 68.3, 67.9, 4.4), (0, 5): (104.6, 44.5, 88.5, 77, 7.2)}
for k_ in ((6, 0), (6, 10), (7, 0), (7, 12), (8, 0)): KIEM[k_] = (93.2, 29.2, 79.8, 56.4, 4.6)      # (mũi x, y, gốc x, y, nửa bề rộng): khung tóc dính lưỡi, đo tay
@lru_cache(None)
def ds_don(): import json; return json.load(open(f'{T}7/don.json'))
@lru_cache(None)
def cho_don(r, c):
    b = ds_don()[r][c]; h, lat = HD.get((r, c), ({0: b[0][1], 1: 'south', 2: 'north'}[r // 3], b[0][2] if r < 3 else 0)); lat = bool(lat); q = o_don(r, c)
    if (r, c) not in HD: k = next(x for x in b if x[1] == h and bool(x[2]) == lat); return h, lat, k[3], k[4]
    # đầu quay: khớp theo vương miện
    x = b[0][3] if b[0][2] == lat else 70 - b[0][3]; best = min((diem(q, h, x + dx, b[0][4] + dy, lat), x + dx, b[0][4] + dy) for dx in range(-14, 15) for dy in range(-5, 6)); return h, lat, best[1], best[2]


def so_khung(r): return sum(x is not None for x in ds_don()[r])
DAI = {}
@lru_cache(None)
def luoi(r, c):      # thanh kiếm: thép xám (khác tóc tím) + viền vàng, nắn theo đường thẳng
    q = o_don(r, c); r_, g_, b_ = [q[..., i].astype(int) for i in range(3)]; co = q[..., 3] > 128; yy, xx = np.mgrid[:OD, :OD]
    thep = co & (b_ - r_ >= 8) & (b_ - r_ <= 21) & (r_ >= 98) & (r_ < 208); vang = co & (r_ >= b_ + 25); trg = co & (sang(q) > 215); lb, n = nd.label(nd.binary_closing(np.pad(thep, 3), K3)[3:-3, 3:-3], K3); ra = np.zeros((OD, OD), bool); trg &= nd.binary_dilation(thep, K3); DAI[r, c] = []; h, lat, X, Y = cho_don(r, c); gx = X + ((HOP[h][0] + HOP[h][1]) / 2 if not lat else 79 - (HOP[h][0] + HOP[h][1]) / 2)
    if (r, c) in KIEM:
        x0, y0, x1, y1, w = KIEM[r, c]; L = np.hypot(x1 - x0, y1 - y0); d = np.array([(x1 - x0) / L, (y1 - y0) / L]); u = (xx - x0) * d[0] + (yy - y0) * d[1]; vv = -(xx - x0) * d[1] + (yy - y0) * d[0]; tc = co & (b_ >= r_ + 22)
        th = (thep | trg | vang) & (np.abs(vv) <= w + 3) & (u >= 8) & (u <= L); v_ = vv[th]; tam_ = (np.percentile(v_, 3) + np.percentile(v_, 97)) / 2 if r != 0 else 0; vv = vv - tam_; DAI[r, c].append((u, vv, w, 0, L, d)); return co & (np.abs(vv) <= w) & (u >= -2) & (u <= L + (2 if r == 0 else 0)) & ~(tc & (r == 0))
    for i in range(1, n + 1):
        lt = (lb == i) & thep; ys, xs = np.nonzero(lt)
        if len(ys) < 10: continue
        vien = nd.binary_dilation(lb == i, K3) & ~(lb == i); ti = ((vang | trg) & vien).sum() / vien.sum()
        P = np.stack([xs, ys], 1).astype(float); tb = P.mean(0); w, V = np.linalg.eigh(np.cov((P - tb).T)); 
        if ti < .5 or w[1] < 3.2 * max(w[0], .2): continue
        if ys.max() < Y + HOP[h][2] + 4 and abs(xs.mean() - gx) < 12 and np.ptp(ys) < 18 and np.ptp(xs) < 18: continue      # chấm sáng trên vương miện
        d = V[:, 1]; e = np.array([-d[1], d[0]]); v = (P - tb) @ e; U = (P - tb) @ d; v0, v1 = np.percentile(v, 6), np.percentile(v, 94); tam_ = (v0 + v1) / 2; nua = min((v1 - v0) / 2, 6 if r < 3 else 3.4) + 2.6; u = (xx - tb[0]) * d[0] + (yy - tb[1]) * d[1]; vv = (xx - tb[0]) * e[0] + (yy - tb[1]) * e[1] - tam_
        DAI[r, c].append((u, vv, nua, U.min(), U.max(), d)); bang_ = np.abs(vv) <= nua; ra |= co & (np.abs(vv) <= nua - 1) & (u >= U.min() - 1) & (u <= U.max() + 1) | bang_ & (thep | vang | trg) & (u >= U.min() - 1) & (u <= U.max() + 1) | bang_ & vang & (u >= U.min() - 20) & (u <= U.max() + 20)
    return ra


TRUOC = {(1, 7), (1, 8), (1, 9), (1, 10)}      # hướng ngang: kiếm vắt qua trước đầu
def noi_tu(q, a, tc, che, r, c, r2, c2):      # lưỡi bị tóc che quá nửa: lấy mặt cắt lưỡi của khung bên cạnh, xoay theo hướng lưỡi
    luoi(r2, c2); q2 = o_don(r2, c2); u2, v2, n2, a0, a1, d2 = max(DAI[r2, c2], key=lambda t: t[4] - t[3]); hx = cho_don(r2, c2)[2] + 39; yy, xx = np.mgrid[:OD, :OD]
    dau = -1 if d2[0] > 0 else 1; u2 = u2 * dau; v2 = v2 * dau; giua = (a0 + a1) / 2 * dau; pc = (np.abs(u2 - giua) <= 3) & (q2[..., 3] > 128); py, px = np.nonzero(pc & (np.abs(v2) <= n2 + 1.5)); PU, PV = u2[py, px] - giua, v2[py, px]
    u, vv, w, _, L, d = DAI[r, c][0]; m = (np.abs(vv) <= np.abs(PV).max()) & (u >= 12) & (u <= L + 14) & ~che & (q[..., 3] > 128) & (yy < np.nonzero(che)[0].max() - 1); tua = (a[..., 3] == 0) | tc
    for y, x in zip(*np.nonzero(m)):
        if tua[y, x]: k = np.argmin(((((u[y, x] + 3) % 6) - 3) - PU) ** 2 * .3 + (vv[y, x] - PV) ** 2); a[y, x] = q2[py[k], px[k]] if abs(vv[y, x] - PV[k]) < 1 else 0
    return a


def noi_luoi(q, a, r, c):      # đoạn lưỡi từng bị tóc che: lặp lại mặt cắt sạch gần nhất của chính lưỡi kiếm ấy
    h, lat, X, Y = cho_don(r, c); A = mu(7, h)[0][..., 3] > 0; A = A[:, ::-1] if lat else A; che = np.zeros((OD, OD), bool); ys, xs = np.nonzero(A); che[ys + Y, xs + X] = True
    r_, b_ = q[..., 0].astype(int), q[..., 2].astype(int); co = q[..., 3] > 128; tc = co & (b_ >= r_ + 22); a = a.copy(); luoi(r, c)
    if r > 0 and (r, c) in KIEM: tc = tc & ~luoi(r, c)
    if (r, c) == (0, 5): return noi_tu(q, a, tc, che, r, c, 0, 2)
    cx, cy = X + 39, Y + 40; day = np.nonzero(che)[0].max()
    for u, vv, nua, u0, u1, d in DAI[r, c]:
        th = co & (b_ - r_ >= 8) & (b_ - r_ <= 21); du = np.floor(u).astype(int); vi = np.nonzero((np.abs(vv) <= nua) & (u >= u0 - 1) & (u <= u1 + 1)); 
        if not len(vi[0]): continue
        xh = [np.hypot(xx_ - cx, yy_ - cy) for xx_, yy_ in ((vi[1][np.argmin(u[vi])], vi[0][np.argmin(u[vi])]), (vi[1][np.argmax(u[vi])], vi[0][np.argmax(u[vi])]))]; chieu = 1 if xh[0] < xh[1] else -1      # +1: đầu gần mũ ở phía u nhỏ
        sach = []
        for k in range(int(u0), int(u1) + 1):
            m = (du == k) & (np.abs(vv) <= nua - 1)
            if m.sum() and co[m].all() and not tc[m].any() and not che[m].any(): sach.append(k)
        S_ = [k for k in sach if (k + 1 in sach and k + 2 in sach and k + 3 in sach)] 
        Q = q; dq = d; ds_ = 0
        if not S_: continue
        k0 = min(S_) if chieu > 0 else max(S_); k0 += chieu; goc = k0 + .5
        ngoai = (u < goc) if chieu > 0 else (u > goc); m = (np.abs(vv) <= nua + .6) & ngoai & (np.abs(u - goc) < 26) & co & ~che & (np.mgrid[:OD, :OD][0] < day - 1) & (tc | (a[..., 3] == 0) | (np.abs(vv) <= nua))
        for y, x in zip(*np.nonzero(m)):
            t = (goc - u[y, x]) * chieu; t = np.ceil(t / 3) * 3 * chieu; x2, y2 = int(round(x + d[0] * t)), int(round(y + d[1] * t))
            if not (0 <= x2 < OD and 0 <= y2 < OD): continue
            if co[y2, x2] and not tc[y2, x2]: a[y, x] = q[y2, x2]
            elif tc[y, x]: a[y, x] = 0
    return a


def ghep_don(r, c, mu_=True, kl=None):
    q = o_don(r, c).copy()
    if not mu_: return Image.fromarray(q)
    h, lat, X, Y = cho_don(r, c); n = so_khung(r); k = kl if kl is not None else c if r in (3, 4, 5, 6, 7, 8) else round(c * 12 / n); L = khung_long('chay', h, k); kk = luoi(r, c); tr = kk if r in (3, 4, 5) or (r, c) in TRUOC else None; tay = None
    if (r, c) in TRUOC:      # bàn tay giơ trước mặt cũng nằm trước mũ
        r_, b_ = q[..., 0].astype(int), q[..., 2].astype(int); yy, xx = np.mgrid[:OD, :OD]; tay = (q[..., 3] > 128) & (xx >= 56) & (xx <= 77) & (yy >= 52) & (yy <= 84) & ~((b_ >= r_ + 26) & (sang(q) > 60)); tay &= ~((b_ >= r_ + 4) & (sang(q) > 140) & (yy < 63)); tay = loc(tay, 12, K1); tr = tr | tay
    a, D_ = doi(q, h, X, Y, L, lat, tr, giu=kk); a = np.ascontiguousarray(a); D_ = np.ascontiguousarray(D_)
    if tr is None: a = noi_luoi(q, a, r, c)
    lb, n_ = nd.label(a[..., 3] > 0, K3); z = np.bincount(lb.ravel()); z[0] = 0; a[(z[lb] < 14) & (np.mgrid[:OD, :OD][0] < Y + 62)] = 0      # chấm lẻ quanh đầu
    if tr is not None: D_[tr & (q[..., 3] > 128)] = 0
    W = Image.fromarray(a); W.alpha_composite(Image.fromarray(D_)); return W


def bang_don_(ra, rs, K=3):
    K = int(K); rs = [int(x) for x in rs.split(',')]; W = Image.new('RGB', (9 * 110 * K, len(rs) * 2 * 104 * K), (64, 78, 60))
    for j, r in enumerate(rs):
        for c in range(so_khung(r)): a = ghep_don(r, c).crop((20, 0, 130, 104)).resize((110 * K, 104 * K), 0); W.paste(a, (c % 9 * 110 * K, (j * 2 + c // 9) * 104 * K), a)
    W.save(ra)



def soi_kiem(ra, K=2):      # lưỡi kiếm dò được tô đỏ
    W = Image.new('RGB', (17 * 100 * K, 9 * 96 * K), (64, 78, 60))
    for r in range(9):
        for c in range(so_khung(r)): q = o_don(r, c).copy(); q[luoi(r, c)] = (255, 0, 0, 255); a = Image.fromarray(q).crop((0 + 25, 14, 125, 110)).resize((100 * K, 96 * K), 0); W.paste(a, (c * 100 * K, r * 96 * K), a)
    W.save(ra)



def soi_don(ra, ds, K=5):
    D_ = [tuple(int(y) for y in x.split(':')) for x in ds.split(',')]; K = int(K); W = Image.new('RGB', (len(D_) * 90 * K, 2 * 84 * K), (64, 78, 60))
    for i, (r, c) in enumerate(D_):
        for j, m in enumerate((False, True)): a = ghep_don(r, c, m).crop((32, 4, 122, 88)).resize((90 * K, 84 * K), 0); W.paste(a, (i * 90 * K, j * 84 * K), a)
    W.save(ra)



# ---- ảnh động gửi xem
H5 = ('south', 'south-west', 'west', 'north-west', 'north')
def tren_di(t):      # hàng trên: đứng 24, đi 48, chạy 48
    bo, c = ('dung', t) if t < 24 else ('di', t - 24) if t < 72 else ('chay', t - 72); return [ghep(bo, h, c % 16, c) for h in H5]
def day_don(i):      # J, JJ, JJJ nối liền: 41 khung, giữ thêm 7 khung ở cuối đòn cho đủ 48
    R = []
    for j, giu in zip(range(3), (2, 2, 3)): r = i * 3 + j; n = so_khung(r); R += [(r, c) for c in range(n)] + [(r, n - 1)] * giu
    return R
def duoi_don(t):
    t %= 60; R = []
    for i, h in enumerate(('west', 'south', 'north')):
        if t < 48: r, c = day_don(i)[t]; R.append(ghep_don(r, c, kl=t))
        else: W = Image.new('RGBA', (OD, OD)); a = ghep('dung', h, t - 48, t - 48); W.paste(a, (11, 16), a); R.append(W)
    return R


def mot_anh(t):
    K = 3; NEN = (64, 78, 60); W = Image.new('RGB', (540, 224), NEN)
    for i, a in enumerate(tren_di(t)): a = a.crop((8, 0, 116, 104)); W.paste(a, (i * 108, 2), a)
    for i, a in enumerate(duoi_don(t)): a = a.crop((0, 2, 150, 120)); W.paste(a, (20 + i * 175, 106), a)
    return W.resize((540 * K, 224 * K), 0)


def gif(ra='gen_ai/trang_bi/minh_hoa/mu_tru_kiem_nam.gif'):
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(5) as ex: R = list(ex.map(mot_anh, range(120), chunksize=8))
    P = Image.new('RGB', (R[0].width, R[0].height * 3)); [P.paste(R[t], (0, R[0].height * i)) for i, t in enumerate((3, 80, 95))]; pal = P.quantize(255, dither=0); R = [x.quantize(palette=pal, dither=0) for x in R]
    R[0].save(ra, save_all=True, append_images=R[1:], duration=70, loop=0, optimize=False); print(ra, R[0].size, len(R), os.path.getsize(ra) // 1024, 'KB')


def truoc_sau(ra='gen_ai/trang_bi/minh_hoa/mu_tru_truoc_sau.png', K=4):
    W = Image.new('RGB', (5 * 100 * K, 2 * 104 * K), (64, 78, 60))
    for i, h in enumerate(H5):
        for j in (0, 1): a = ghep('dung', h, 0, 0, bool(j)).crop((14, 0, 114, 104)).resize((100 * K, 104 * K), 0); W.paste(a, (i * 100 * K, j * 104 * K), a)
    W.save(ra)


if __name__ == '__main__': globals()[sys.argv[1]](*sys.argv[2:])
