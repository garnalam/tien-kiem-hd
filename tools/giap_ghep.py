"""Mặc giáp lên mọi khung đứng, đi, chạy của phôi mà tốn ít lượt nhất.
   1. chon: chọn ít dáng mẫu nhất cần PixelLab vẽ (khung nào gần giống dáng đã có thì khỏi vẽ).
   2. ve: PixelLab mặc bộ giáp đã duyệt lên các dáng đó (transfer_outfit, hai đợt x 15 dáng = 20 lượt một bộ một người).
   3. do: dò mỗi điểm của khung còn lại ứng với điểm nào ở dáng mẫu gần nhất (chỉ nhìn phôi, nên dò một lần dùng cho mọi bộ).
   4. mac_het: chép điểm giáp sang. Đầu, mặt, tóc, tay không đổi thì giữ điểm của phôi.
   python tools/giap_ghep.py chon <người>
   python tools/giap_ghep.py ve <người> <bộ> <đợt> [seed]
   python tools/giap_ghep.py do <người>
   python tools/giap_ghep.py xem <ra.png> <người> <bộ,bộ> <động tác> <hướng> [K]"""
import json, os, pickle, sys; sys.path.insert(0, 'tools')
import numpy as np, numba as nb
from PIL import Image
from scipy import ndimage as nd
import giap_ve as g
D = 'gen_ai/trang_bi/giap/'; BO3 = ('dung', 'di', 'chay'); HANG = ('south', 'south-west', 'west', 'north-west', 'north'); K48 = [(b, c) for b in BO3 for c in range(16)]
g.H['di'] = {'north': 3, 'south': 4, 'west': 5, 'south-west': 11, 'north-west': 12}
X0, X1, Y0, Y1, R = 30, 118, 40, 114, 11; N = 2 * R + 1; CX, CY = 40, 44      # vùng dò; góc ô 64x64 gửi PixelLab
def phoi(ng, h): return {k: np.array(g.o(ng, k[0], h, k[1])) for k in K48}
def goc_(h): return [(m[0], m[2]) for m in g.MAU if m[1] == h]

@nb.njit(cache=True, fastmath=True)
def kc_(a, b):      # hai khung khác nhau bao nhiêu ở phần thân, cho dời cả người 2 điểm
    best = 1e9
    for dy in range(-2, 3):
        for dx in range(-2, 3):
            s = 0.
            for y in range(56, 110):
                for x in range(28, 118):
                    p = a[y, x, 3] > 0; q = b[y + dy, x + dx, 3] > 0
                    if p and q: s += min(60., (abs(a[y, x, 0] - b[y + dy, x + dx, 0]) + abs(a[y, x, 1] - b[y + dy, x + dx, 1]) + abs(a[y, x, 2] - b[y + dy, x + dx, 2])) / 3.)
                    elif p or q: s += 60.
            best = min(best, s)
    return best / 60.
def bang_kc(P): F = {k: v.astype(np.float32) for k, v in P.items()}; return {(a, b): kc_(F[a], F[b]) for a in K48 for b in K48}
NHOM = ({'south': 5, 'south-west': 5, 'west': 5}, {'north-west': 8, 'north': 7})      # hai đợt vẽ: mặt trước + ngang, mặt sau. Một hướng không được lẫn hai đợt, không thì vai và áo choàng chớp
def chon_h(ng, h, n):      # dáng nào thêm vào làm mọi khung còn lại gần dáng mẫu nhất thì chọn
    d = bang_kc(phoi(ng, h)); co = [('dung', 0)]
    while len(co) < n: co.append(min((k for k in K48 if k not in co), key=lambda k: sum(min(min(d[u, x] for x in co), d[u, k]) ** 1.5 for u in K48)))
    return co, round(max(min(d[u, x] for x in co) for u in K48))
def chon(ng):
    from multiprocessing import Pool; kc_(np.zeros((144, 144, 4), np.float32), np.zeros((144, 144, 4), np.float32))
    with Pool(5) as p: R = dict(zip(HANG, p.starmap(chon_h, [(ng, h, n) for x in NHOM for h, n in x.items()], chunksize=1)))
    [print(ng, h, *R[h]) for h in HANG]; json.dump([[(k[0], h, k[1]) for h in x for k in R[h][0]] for x in NHOM], open(f'{D}{ng}/dang.json', 'w'))
def dot(ng): return [[tuple(m) for m in b] for b in json.load(open(f'{D}{ng}/dang.json', encoding='utf8'))]      # các đợt dáng gửi PixelLab, mỗi đợt tối đa 15 dáng (động tác, hướng, khung)
def mau_(ng):      # {dáng: (đợt, số thứ tự)}; động tác nào có đợt sau vẽ từ 5 dáng trở lên thì bỏ dáng của đợt trước
    ra = {}
    for d, b in enumerate(dot(ng)):
        for i, m in enumerate(b): ra[m] = (d + 1, i)
        for x in {m[:2] for m in b}:
            if sum(m[:2] == x for m in b) >= 5 and d >= 2: ra = {m: v for m, v in ra.items() if m[:2] != x or v[0] == d + 1}
    return ra
def ds_chon(ng): return list(mau_(ng))
def ve(ng, b, d=1, seed=1):      # đợt d
    import cuoi_ngua_ai as ai; from thay_ao import cho_job; from concurrent.futures import ThreadPoolExecutor
    ds = dot(ng)[int(d) - 1]; o = (CX, CY, CX + 64, CY + 64); q = f'{D}{ng}/goc64_{d}/'; r = f'{D}{ng}/{b}/them_{d}/'; [os.makedirs(x, exist_ok=True) for x in (q, r)]
    for i, m in enumerate(ds): g.o(ng, *m).crop(o).save(f'{q}{i}.png')
    Image.fromarray(g.mac(ng, b, 1 if int(d) == 1 else 3)).crop(o).save(r + 'mau.png')
    with ThreadPoolExecutor(5) as ex: u = list(ex.map(ai.tai_len, [f'{q}{i}.png' for i in range(len(ds))] + [r + 'mau.png']))
    t = g.BO[b.rsplit('_', 1)[0]]; t = 'Dress him in exactly the armour of the reference picture, in every frame, from every viewing side. ' + t + ' '+('These frames show him from behind: the back of the outfit looks exactly like the reference picture, with the same folds and the same colours in every frame.' if int(d) >= 2 else 'The shoulder guards have exactly the same shape and size in every frame, they hug the shoulders and never stick out in points.')+' Keep the pose, the hands, the hair and the face of each frame. Crisp clean pixel art, no weapon, no loose dots.'
    s = ai.mcp('transfer_outfit', dict(frame_urls=u[:-1], reference_image_url=u[-1], additional_instructions=t, width=64, height=64, seed=int(seed), no_background=True)); j = cho_job(s)
    if not j: print(s[:600]); return
    open(r + 'job.txt', 'w').write(j); ai.cho_xong(j, r + 've_{}.png', len(ds)); print(ng, b, 'xong', len(ds))
def soi(ra, ng, b, d=1, K=4):      # hàng trên phôi, hàng dưới dáng PixelLab vừa mặc
    ds = dot(ng)[int(d) - 1]; K = int(K); W = Image.new('RGB', (8 * 66 * K, 4 * 66 * K), (109, 130, 106))
    for i, m in enumerate(ds):
        for j, a in enumerate((g.o(ng, *m).crop((CX, CY, CX + 64, CY + 64)), Image.open(f'{D}{ng}/{b}/them_{d}/ve_{i}.png').convert('RGBA'))): a = a.resize((64 * K, 64 * K), 0); W.paste(a, (i % 8 * 66 * K, (i // 8 * 2 + j) * 66 * K), a)
    W.save(ra)

# ---- dò và chép ----
@nb.njit(cache=True, fastmath=True)
def gia(B, A, KN):      # giá khi điểm (y, x) của B lấy từ điểm (y + dy, x + dx) của A: so cả mảng nhỏ quanh điểm
    H, W = B.shape[:2]; C = np.zeros((H, W, N, N), np.float32); T = np.zeros((H, W), np.float32); r = len(KN) // 2
    for i in range(N):
        for j in range(N):
            for y in range(H):
                for x in range(W):
                    sy, sx = y + i - R, x + j - R; q = 0 <= sy < H and 0 <= sx < W and A[sy, sx, 3] > 0
                    if B[y, x, 3] > 0 and q: T[y, x] = min(60., (abs(B[y, x, 0] - A[sy, sx, 0]) + abs(B[y, x, 1] - A[sy, sx, 1]) + abs(B[y, x, 2] - A[sy, sx, 2])) / 3.)
                    else: T[y, x] = 70. if (B[y, x, 3] > 0) != q else 0.
            for y in range(H):
                for x in range(W):
                    v = 0.
                    for u in range(-r, r + 1):
                        yy = min(max(y + u, 0), H - 1)
                        for w in range(-r, r + 1): v += KN[u + r] * KN[w + r] * T[yy, min(max(x + w, 0), W - 1)]
                    C[y, x, i, j] = .75 * v + .25 * T[y, x] + .25 * (abs(i - R) + abs(j - R))
    return C
@nb.njit(cache=True, fastmath=True)
def lan(C, l1, tr):      # làm trơn theo 4 chiều: hai điểm cạnh nhau phải lấy từ hai điểm gần cạnh nhau
    H, W, n, _ = C.shape; T = np.zeros_like(C); L = np.zeros_like(C); M = np.zeros((n, n), np.float32)
    for d in range(4):
        dy = (0, 0, 1, -1)[d]; dx = (1, -1, 0, 0)[d]
        for yy in range(H):
            y = yy if dy >= 0 else H - 1 - yy
            for xx in range(W):
                x = xx if dx >= 0 else W - 1 - xx; py, px = y - dy, x - dx
                if not (0 <= py < H and 0 <= px < W): L[y, x] = C[y, x]; continue
                M[:] = L[py, px]; m = M.min()
                for i in range(n):
                    for j in range(1, n): M[i, j] = min(M[i, j], M[i, j - 1] + l1)
                    for j in range(n - 2, -1, -1): M[i, j] = min(M[i, j], M[i, j + 1] + l1)
                for i in range(1, n):
                    for j in range(n): M[i, j] = min(M[i, j], M[i - 1, j] + l1)
                for i in range(n - 2, -1, -1):
                    for j in range(n): M[i, j] = min(M[i, j], M[i + 1, j] + l1)
                for i in range(n):
                    for j in range(n): L[y, x, i, j] = C[y, x, i, j] + min(M[i, j], m + tr) - m
        T += L
    return T
def cat(a): return np.asarray(a)[Y0:Y1, X0:X1].astype(np.float32)
KN = np.exp(-np.arange(-3, 4) ** 2 / (2 * 1.4 ** 2)).astype(np.float32); KN /= KN.sum()
def do_ep(ng, h, k, x, l1=9., tr=55.):      # dò khung k chỉ từ một khung x
    P = cat(g.o(ng, k[0], h, k[1])); v = lan(gia(P, cat(g.o(ng, x[0], h, x[1])), KN), np.float32(l1), np.float32(tr)).reshape(*P.shape[:2], -1); q = v.argmin(-1); return (k, [(x, (q // N - R).astype(np.int8), (q % N - R).astype(np.int8), np.ones(P.shape[:2], bool))])
def ep(ng, h, *cap):      # sửa tay: 'di:1=dung:0' = khung đi 1 chỉ lấy từ khung đứng 0; ghi vào do.pkl
    f = f'{D}{ng}/do.pkl'; M = pickle.load(open(f, 'rb')); t = lambda z: (z.split(':')[0], int(z.split(':')[1]))
    for c in cap: k, x = map(t, c.split('=')); M[h] = [e for e in M[h] if e[0] != k] + [do_ep(ng, h, k, x)]
    pickle.dump(M, open(f, 'wb')); print('đã sửa', cap)
def do_huong(ng, h, l1=9., tr=55.):      # khung giống dáng đã xong nhất làm trước; nguồn: khung đã xong gần nhất + hai dáng mẫu gần nhất
    P = phoi(ng, h); d = bang_kc(P); Q = {k: cat(v) for k, v in P.items()}; mau = [(m[0], m[2]) for m in ds_chon(ng) if m[1] == h]; xong = list(mau); con = [k for k in K48 if k not in mau]; kq = []
    while con:
        k, cha = min(((k, x) for k in con for x in xong), key=lambda t: d[t] + (0 if t[1] in mau else 25)); con.remove(k); xong.append(k)
        if d[k, cha] < 6 and np.abs(Q[k] - Q[cha]).sum() < 6 * 180: kq.append((k, [(cha, None, None, None)])); continue
        ng_ = list(dict.fromkeys([cha] + sorted(mau, key=lambda m: d[k, m])[:2])); H, W = Q[k].shape[:2]; V = []; E = []
        for t, x in enumerate(ng_): v = lan(gia(Q[k], Q[x], KN), np.float32(l1), np.float32(tr)).reshape(H, W, -1); V.append(v.argmin(-1)); E.append(nd.uniform_filter(v.min(-1), 9) + (0 if t == 0 else 10))
        c = np.argmin(E, 0); kq.append((k, [(x, (V[t] // N - R).astype(np.int8), (V[t] % N - R).astype(np.int8), c == t) for t, x in enumerate(ng_)]))
    return kq
def do(ng, huong=','.join(HANG)):
    import time; from multiprocessing import Pool; t = time.time(); lan(gia(np.zeros((9, 9, 4), np.float32), np.zeros((9, 9, 4), np.float32), KN), np.float32(9), np.float32(55))
    hs = huong.split(','); f = f'{D}{ng}/do.pkl'; M = pickle.load(open(f, 'rb')) if os.path.exists(f) and len(hs) < 5 else {}
    with Pool(len(hs)) as p: M.update(zip(hs, p.starmap(do_huong, [(ng, h) for h in hs], chunksize=1)))
    pickle.dump(M, open(f'{D}{ng}/do.pkl', 'wb')); print(ng, 'dò xong', round(time.time() - t), 'giây')
def don(F, B):      # vá lỗ một điểm, bỏ gai một điểm ở phần áo vừa thay
    k = np.ones((3, 3), int); dem = lambda a: nd.convolve(a.astype(int), k, mode='constant') - a; a = F[..., 3] > 0; doi = np.abs(F.astype(int) - B.astype(int)).max(-1) > 0; F = F.copy(); F[a & doi & (dem(a) <= 2)] = 0; a = F[..., 3] > 0
    for y, x in zip(*np.nonzero(~a & (dem(a) >= 6))):
        v = [F[y + i, x + j].astype(int) for i in (-1, 0, 1) for j in (-1, 0, 1) if 0 <= y + i < F.shape[0] and 0 <= x + j < F.shape[1] and a[y + i, x + j]]; F[y, x] = min(v, key=lambda c: sum(int(np.abs(c - u).sum()) for u in v))
    l, n = nd.label(F[..., 3] > 0, k); z = np.bincount(l.ravel()); z[0] = 0; F[z[l] < 12] = 0; return F
def mac64(ng, b, d, i, m):      # dáng PixelLab mặc thêm, đặt lại vào ô 144; chỗ gần như không đổi thì lấy lại điểm phôi
    P = np.array(g.o(ng, *m)); s = np.s_[CY:CY + 64, CX:CX + 64]; G = P[s].astype(int); A = np.array(Image.open(f'{D}{ng}/{b}/them_{d}/ve_{i}.png').convert('RGBA')).astype(int); A[A[..., 3] < 128] = 0; A[A[..., 3] >= 128, 3] = 255; yy = np.mgrid[:64, :64][0] + CY
    gan = (np.abs(A - G).max(-1) <= np.where(yy < 67, 40, 12)) & (G[..., 3] > 0) & (A[..., 3] > 0); Q = np.where(gan[..., None], G, A); Q[yy < 53] = G[yy < 53]; F = P.copy(); F[s] = Q; l, n = nd.label(F[..., 3] > 0, np.ones((3, 3))); z = np.bincount(l.ravel()); z[0] = 0; F[z[l] < 12] = 0; return F
def mac_het(ng, b, huong=HANG):      # {(động tác, hướng, khung): ô 144 đã mặc giáp}
    M = pickle.load(open(f'{D}{ng}/do.pkl', 'rb')); ra = {}
    for h in huong:
        P = phoi(ng, h); G = {(m[0], m[2]): mac64(ng, b, d, i, m) for m, (d, i) in mau_(ng).items() if m[1] == h}
        for k, ng_ in M[h]:
            if ng_[0][1] is None: G[k] = G[ng_[0][0]].copy(); continue
            b0 = cat(P[k]); t = b0.copy(); H, W = b0.shape[:2]; yy, xx = np.mgrid[:H, :W]
            for x, fy, fx, m in ng_: a, f = cat(P[x]), cat(G[x]); sy, sx = np.clip(yy + fy, 0, H - 1), np.clip(xx + fx, 0, W - 1); doi = (np.abs(a - f).max(-1) > 0)[sy, sx]; t[m] = np.where(doi[..., None], f[sy, sx], b0)[m]
            F = P[k].copy(); F[Y0:Y1, X0:X1] = don(t.astype(np.uint8), b0); G[k] = F
        ra.update({(k[0], h, k[1]): v for k, v in G.items()})
    return ra
def xem(ra, ng, b, K=2, huong='south,south-west,west,north-west,north'):      # mỗi hướng 4 hàng: đi, chạy; phôi ở trên, giáp ở dưới; dấu trắng = dáng PixelLab vẽ
    K = int(K); hs = huong.split(','); F = mac_het(ng, b, hs); w, hh = 66, 72; W = Image.new('RGB', (16 * w * K, len(hs) * 4 * hh * K), (109, 130, 106)); mau = set(ds_chon(ng))
    for i, h in enumerate(hs):
        for j, bo in enumerate(('di', 'chay')):
            for c in range(16):
                for t, a in enumerate((g.o(ng, bo, h, c), Image.fromarray(F[bo, h, c]))):
                    a = a.crop((38, 40, 38 + w, 40 + hh)).resize((w * K, hh * K), 0); W.paste(a, (c * w * K, (i * 4 + j * 2 + t) * hh * K), a)
                    if t and (bo, h, c) in mau: W.paste((255, 255, 255), (c * w * K + 4, (i * 4 + j * 2 + 1) * hh * K + 4, c * w * K + 14, (i * 4 + j * 2 + 1) * hh * K + 14))
    W.save(ra); print(ra, W.size)

# ---- ảnh động trên bản đồ thật ----
BD = {}
def nguoi(ng, F, mu, bo, h, c, k, vk=True):      # người mặc giáp F (None = phôi), đội mũ (None = đầu gốc), đeo vũ khí
    import mu_dong as M, chot_phoi as cp
    q = np.array(g.o(ng, bo, h, c)) if F is None else F[bo, h, c]
    if mu:
        M.mot(mu, 'dung', h, 0, 0, False); cu = M.o_; M.o_ = lambda b_, h_, c_: q if (b_, h_, c_) == (bo, h, c) else cu(b_, h_, c_)
        try: q = np.asarray(M.mot(mu, bo, h, c, k, False))
        finally: M.o_ = cu
    if not vk: return Image.fromarray(q)
    V_ = BD.setdefault(('nap', ng), None) or BD.__setitem__(('nap', ng), cp.nap(ng)) or BD[('nap', ng)]; N_ = V_[0].copy(); r = cp.HANG.index((bo, h)); N_[r * 144:r * 144 + 144, c * 144:c * 144 + 144] = q; W = cp.ghep(N_, V_[1], V_[2], bo, h, c); return W if isinstance(W, Image.Image) else Image.fromarray(W)
def mo(ds): BD['ds'] = ds; BD['F'] = {(ng, b): mac_het(ng, b) for ng, b, *_ in ds if b}      # ds: [(người, bộ, mũ, tên, x, y)]
def khung_gif(i, K=2, thang=False):
    from PIL import ImageDraw, ImageFont, ImageOps; import mu_dong as M
    bo, h, c, k, x, y = M.kich()[i]; lat = h in ('north-east', 'east', 'south-east'); hh = h.replace('east', 'west') if lat else h; P = M.nen_().copy(); L = [(nguoi(ng, BD['F'].get((ng, b)), mu, bo, hh, c, k), ten, round(gx + x), round(gy + y)) for ng, b, mu, ten, gx, gy in sorted(BD['ds'], key=lambda z: z[5])]
    if thang: return [q for q, *_ in L]
    B = Image.new('RGBA', P.size); d = ImageDraw.Draw(B); [d.ellipse((a - 34, b - 9, a + 34, b + 9), fill=(20, 24, 40, 95)) for _, _, a, b in L]; P.alpha_composite(B)
    for q, _, a, b in L: q = ImageOps.mirror(q) if lat else q; P.alpha_composite(q.resize((288, 288), 0), (a - 144, b - 208))
    P = P.crop(BD['cat']).convert('RGB'); P = P.resize((P.width * K, P.height * K), 0); d = ImageDraw.Draw(P); f = ImageFont.truetype(M.PHONG, 19)
    for _, ten, a, b in L: d.text(((a - BD['cat'][0]) * K, (b + 15 - BD['cat'][1]) * K), ten, font=f, fill=(255, 236, 170), anchor='mm', stroke_width=2, stroke_fill=(30, 22, 30))
    return P
def mo_het(ds, cat_): BD['cat'] = cat_; mo(ds)
def gif(ra, ds, cat_=(400, 190, 880, 560)):
    from concurrent.futures import ProcessPoolExecutor; import mu_dong as M; n = len(M.kich()); mo_het(ds, cat_)
    U = np.concatenate([np.unique(a[a[..., 3] > 0][:, :3], axis=0) for i in (0, 60, 120, 214) for a in map(np.asarray, khung_gif(i, thang=True))])
    def gom(X, m): X = np.resize(X, (max(1, len(X) // 64) * 64, 3)).reshape(-1, 64, 3).astype(np.uint8); return Image.fromarray(X).quantize(m, method=0, kmeans=2, dither=0).getpalette()[:m * 3]
    v = gom(U, 135) + gom(np.asarray(M.nen_().crop(cat_).convert('RGB')).reshape(-1, 3), 116) + [255, 236, 170, 30, 22, 30, 143, 129, 100, 86, 76, 65]; pal = Image.new('P', (1, 1)); pal.putpalette(v + v[:3])
    with ProcessPoolExecutor(5, initializer=mo_het, initargs=(ds, cat_)) as ex: Q = [np.asarray(r.quantize(palette=pal, dither=0)).copy() for r in ex.map(khung_gif, range(n), chunksize=6)]
    for q in Q: q[q == 255] = 0
    I = []
    for f in [Q[0]] + [np.where(b == a, 255, b).astype(np.uint8) for a, b in zip(Q, Q[1:])]: x = Image.fromarray(f); x.putpalette(pal.getpalette()); I.append(x)
    I[0].save(ra, save_all=True, append_images=I[1:], duration=60, loop=0, optimize=False, transparency=255, disposal=1); print(ra, I[0].size, n, 'khung', os.path.getsize(ra) // 1024, 'KB')
if __name__ == '__main__': globals()[sys.argv[1]](*sys.argv[2:])
