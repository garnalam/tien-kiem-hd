"""Mặc 120 bộ đồ riêng (tools/do_rieng.py) lên mọi khung đứng, đi, chạy của phôi. Một bộ = MỘT lần gọi transfer_outfit 15 dáng (10 lượt), máy tự nối các khung còn lại.
   python tools/mac_do.py dang <người,…|het>            chọn 3 dáng mỗi hướng (nhìn phôi, làm một lần)
   python tools/mac_do.py ve <người:bậc,…|het> [luồng]   gọi PixelLab, bộ nào có rồi thì bỏ qua
   python tools/mac_do.py do <người,…|het>              dò điểm từng khung (nhìn phôi, dùng cho mọi bộ)
   python tools/mac_do.py xem <ra> <người> <bậc> [K]"""
import json, os, pickle, sys; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image
from scipy import ndimage as nd
import giap_ghep as gg, do_rieng as dr
import ctypes; ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x4000)      # chạy nhường máy
g = gg.g; HANG = gg.HANG; K48 = gg.K48; D = 'gen_ai/trang_bi/mac_do/'; Y = 43; HET = dr.HET
gg.X0, gg.X1, gg.Y0, gg.Y1 = 24, 120, 40, 112
def ds(s): return HET if s == 'het' else s.split(',')
def cot(ng, m):      # mép trái cửa sổ 64 của dáng m: giữa thân
    a = np.array(g.o(ng, *m))[60:105, :, 3] > 0; x = np.nonzero(a.any(0))[0]; return int(np.clip((x[0] + x[-1] + 1) // 2 - 32, 0, 80))
def chon1(ng, h): return gg.chon_h(ng, h, 3)
def dang(s):
    from multiprocessing import Pool; L = ds(s)
    with Pool(5) as p: R = p.starmap(chon1, [(ng, h) for ng in L for h in HANG], chunksize=1)
    for i, ng in enumerate(L):
        q = R[i * 5:i * 5 + 5]; os.makedirs(D + ng, exist_ok=True); json.dump([[k[0], h, k[1]] for h, (co, _) in zip(HANG, q) for k in co], open(f'{D}{ng}/dang.json', 'w')); print(ng, [(h[:7], co[1:], x) for h, (co, x) in zip(HANG, q)], flush=True)
def dang_(ng): return [tuple(m) for m in json.load(open(f'{D}{ng}/dang.json'))]
LOI = ('Dress this person in exactly the outfit of the reference picture, in every frame, seen from the matching side. The outfit is: {}. Frames that show the person from behind show the back of the very same outfit with the same colours and the same length. '
       'Same shape, size and colours in every frame, the clothes hug the small chibi body and bend with it, the hem has the same length in every frame. Keep the pose, the hands, the legs, the feet, the hair and the face of each frame exactly. Crisp clean pixel art, few flat colours, thin dark outline, no weapon, no loose dots. The hair stays plain: no headwear, no hairpin, no ribbon in the hair.')
def tai(ng):      # đưa 15 dáng của phôi lên một lần cho cả sáu bộ
    import cuoi_ngua_ai as ai; from concurrent.futures import ThreadPoolExecutor
    q = f'{D}{ng}/goc/'; os.makedirs(q, exist_ok=True)
    for i, m in enumerate(dang_(ng)): x = cot(ng, m); g.o(ng, *m).crop((x, Y, x + 64, Y + 64)).save(f'{q}{i}.png')
    with ThreadPoolExecutor(5) as ex: return list(ex.map(ai.tai_len, [f'{q}{i}.png' for i in range(15)]))
def ve1(ng, b, u, seed=1):
    import cuoi_ngua_ai as ai; from thay_ao import cho_job; r = f'{D}{ng}/{b}/'
    if os.path.exists(r + 've_14.png'): return f'{ng} {b} có rồi'
    os.makedirs(r, exist_ok=True); x = cot(ng, ('dung', 'south-west', 0)); dr.hinh(ng, b).crop((x, Y, x + 64, Y + 64)).save(r + 'mau.png'); v = ai.tai_len(r + 'mau.png')
    s = ai.mcp('transfer_outfit', dict(frame_urls=u, reference_image_url=v, additional_instructions=LOI.format(dr.R[ng][b][1] if b in dr.R.get(ng, {}) else 'as in the picture')[:1990], width=64, height=64, seed=int(seed), no_background=True)); j = cho_job(s)
    if not j: return f'{ng} {b} HỎNG {s[:200]}'
    open(r + 'job.txt', 'w').write(j); ai.cho_xong(j, r + 've_{}.png', 15); return f'{ng} {b} xong'
def ve(s, luong=6):
    from concurrent.futures import ThreadPoolExecutor, as_completed
    L = [(ng, b) for ng in HET for b in range(1, 7)] if s == 'het' else [(x.split(':')[0], int(x.split(':')[1])) for x in s.split(',')]; L = [x for x in L if not os.path.exists(f'{D}{x[0]}/{x[1]}/ve_14.png')]; U = {}
    with ThreadPoolExecutor(int(luong)) as ex:
        for ng in dict.fromkeys(x[0] for x in L): U[ng] = tai(ng)
        for f in as_completed([ex.submit(ve1, ng, b, U[ng]) for ng, b in L]): print(f.result() if not f.exception() else f'LỖI {f.exception()!r}'[:300], flush=True)
def do_h(ng, h): gg.ds_chon = dang_; gg.X0, gg.X1, gg.Y0, gg.Y1 = 24, 120, 40, 112; return gg.do_huong(ng, h)
def do(s):
    import time; from multiprocessing import Pool; L = [ng for ng in ds(s) if not os.path.exists(f'{D}{ng}/do.pkl')]; t = time.time()
    with Pool(5) as p:
        W = {ng: [p.apply_async(do_h, (ng, h)) for h in HANG] for ng in L}
        for ng in L: pickle.dump({h: x.get() for h, x in zip(HANG, W[ng])}, open(f'{D}{ng}/do.pkl', 'wb')); print(ng, 'dò xong', round(time.time() - t), 'giây', flush=True)
def mau(ng, b, i, m):      # dáng PixelLab vẽ, đặt lại vào ô 144; đầu tóc và chỗ gần như không đổi thì lấy lại điểm phôi
    P = np.array(g.o(ng, *m)); x = cot(ng, m); s = np.s_[Y:Y + 64, x:x + 64]; G = P[s].astype(int); A = np.array(Image.open(f'{D}{ng}/{b}/ve_{i}.png').convert('RGBA')).astype(int); A[A[..., 3] < 128] = 0; A[A[..., 3] >= 128, 3] = 255; yy = np.mgrid[:64, :64][0] + Y
    gan = (np.abs(A - G).max(-1) <= np.where(yy < 67, 40, 12)) & (G[..., 3] > 0) & (A[..., 3] > 0); Q = np.where(gan[..., None], G, A); Q[yy < 58] = G[yy < 58]; F = P.copy(); F[s] = Q; l, n = nd.label(F[..., 3] > 0, np.ones((3, 3))); z = np.bincount(l.ravel()); z[0] = 0; F[z[l] < 12] = 0; return F
def mac_het(ng, b, huong=HANG):
    M = pickle.load(open(f'{D}{ng}/do.pkl', 'rb')); ra = {}; cat = gg.cat; X0, X1, Y0, Y1 = gg.X0, gg.X1, gg.Y0, gg.Y1
    for h in huong:
        P = gg.phoi(ng, h); G = {(m[0], m[2]): mau(ng, b, i, m) for i, m in enumerate(dang_(ng)) if m[1] == h}
        for k, ng_ in M[h]:
            if ng_[0][1] is None: G[k] = G[ng_[0][0]].copy(); continue
            b0 = cat(P[k]); t = b0.copy(); H, W = b0.shape[:2]; yy, xx = np.mgrid[:H, :W]
            for x, fy, fx, m in ng_: a, f = cat(P[x]), cat(G[x]); sy, sx = np.clip(yy + fy, 0, H - 1), np.clip(xx + fx, 0, W - 1); doi = (np.abs(a - f).max(-1) > 0)[sy, sx]; t[m] = np.where(doi[..., None], f[sy, sx], b0)[m]
            F = P[k].copy(); F[Y0:Y1, X0:X1] = gg.don(t.astype(np.uint8), b0); G[k] = F
        ra.update({(k[0], h, k[1]): v for k, v in G.items()})
    return ra
def soi(ra, ng, b, K=4):      # 15 dáng: hàng trên phôi, hàng dưới PixelLab vẽ
    K = int(K); W = Image.new('RGB', (15 * 62 * K, 2 * 66 * K), (109, 130, 106))
    for i in range(15):
        for j, p in enumerate((f'{D}{ng}/goc/{i}.png', f'{D}{ng}/{b}/ve_{i}.png')): a = Image.open(p).convert('RGBA').resize((64 * K, 64 * K), 0); W.paste(a, (i * 62 * K, j * 66 * K), a)
    W.save(ra)
def xem(ra, ng, b, K=2, huong='south,south-west,west,north-west,north'):
    K = int(K); hs = huong.split(','); F = mac_het(ng, int(b), hs); w, hh = 66, 84; W = Image.new('RGB', (16 * w * K, len(hs) * 2 * hh * K), (109, 130, 106)); ma = set(dang_(ng))
    for i, h in enumerate(hs):
        for j, bo in enumerate(('di', 'chay')):
            for c in range(16):
                a = Image.fromarray(F[bo, h, c]).crop((39, 24, 39 + w, 24 + hh)).resize((w * K, hh * K), 0); W.paste(a, (c * w * K, (i * 2 + j) * hh * K), a)
                if (bo, h, c) in ma: W.paste((255, 255, 255), (c * w * K + 4, (i * 2 + j) * hh * K + 4, c * w * K + 14, (i * 2 + j) * hh * K + 14))
    W.save(ra); print(ra, W.size)
# ---- thân áo: hai lần gọi một bộ. Lần 1: chéo trước 8 dáng + ngang 7 dáng (hai hướng chạy dang chân nhiều nhất); lần 2: trước, chéo sau, sau, mỗi hướng 5 dáng ----
NHOM = ({'south-west': 8, 'west': 7}, {'south': 5, 'north-west': 5, 'north': 5})
def dang2(s):
    from multiprocessing import Pool; L = ds(s); V = [(h, n) for x in NHOM for h, n in x.items()]
    with Pool(4) as p: R = p.starmap(gg.chon_h, [(ng, h, n) for ng in L for h, n in V], chunksize=1)
    for i, ng in enumerate(L):
        q = dict(zip([h for h, _ in V], R[i * 5:i * 5 + 5])); json.dump([[(k[0], h, k[1]) for h in x for k in q[h][0]] for x in NHOM], open(f'{D}{ng}/dang2.json', 'w')); print(ng, {h[:7]: (x, [f'{k[0][0]}{k[1]}' for k in co]) for h, (co, x) in q.items()}, flush=True)
# ---- đầu trần: bỏ miện, trâm, lông, băng trán, dải lụa có sẵn trên phôi (một lần cho mỗi người) ----
def dau_cua(ng, m):      # góc cửa sổ 64 ôm cả đầu lẫn dải lụa
    a = np.array(g.o(ng, *m))[..., 3] > 0; y0 = max(0, int(np.nonzero(a.any(1))[0][0]) - 2); x = np.nonzero(a[y0:min(y0 + 64, 76)].any(0))[0]; return int(np.clip((x[0] + x[-1] + 1) // 2 - 32, 0, 80)), y0
TRAN = ('Remove every ornament from the hair and the forehead: crown, coronet, hairpin, golden tassels, beads, jewels, flowers, leaves, feathers, plume of white horse hair, forehead band, bows and hanging ribbons are all gone. Where they were there is only plain hair, bare forehead skin or empty background. '
        'The person has {}: the same hair colour, the same hairstyle, the bun, ponytail and long hair keep exactly the same shape and place, tied with a thin plain tie of the same dark hair colour. The face, the eyes, the clothes, the hands and the pose stay exactly the same, pixel by pixel. Crisp clean pixel art, thin dark outline, no new ornaments.')
def tran1(ng, seed=1):
    import cuoi_ngua_ai as ai; from thay_ao import cho_job; from concurrent.futures import ThreadPoolExecutor; q = f'{D}{ng}/tran_{seed}/'
    if os.path.exists(q + 've_14.png'): return f'{ng} có rồi'
    os.makedirs(q, exist_ok=True)
    for i, m in enumerate(dang_(ng)): x, y = dau_cua(ng, m); g.o(ng, *m).crop((x, y, x + 64, y + 64)).save(f'{q}goc_{i}.png')
    with ThreadPoolExecutor(4) as ex: u = list(ex.map(ai.tai_len, [f'{q}goc_{i}.png' for i in range(15)]))
    s = ai.mcp('edit_animation', dict(frames=u, description=TRAN.format(dr.TOC(ng)), width=64, height=64, seed=int(seed), no_background=True)); j = cho_job(s)
    if not j: return f'{ng} HỎNG {s[:300]}'
    open(q + 'job.txt', 'w').write(j); ai.cho_xong(j, q + 've_{}.png', 15); return f'{ng} trần xong'
def tran(s, seed=1):
    from concurrent.futures import ThreadPoolExecutor, as_completed
    with ThreadPoolExecutor(7) as ex:
        for f in as_completed([ex.submit(tran1, ng, seed) for ng in ds(s)]): print(f.result() if not f.exception() else f'LỖI {f.exception()!r}'[:300], flush=True)
import numba as nb
@nb.njit(cache=True, fastmath=True)
def gia2(B, A, KN, R):      # như gg.gia nhưng tầm dò R tùy chọn
    H, W = B.shape[:2]; N = 2 * R + 1; C = np.zeros((H, W, N, N), np.float32); T = np.zeros((H, W), np.float32); U = np.zeros((H, W), np.float32); r = len(KN) // 2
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
                    for w in range(-r, r + 1): v += KN[w + r] * T[y, min(max(x + w, 0), W - 1)]
                    U[y, x] = v
            for y in range(H):
                for x in range(W):
                    v = 0.
                    for w in range(-r, r + 1): v += KN[w + r] * U[min(max(y + w, 0), H - 1), x]
                    C[y, x, i, j] = .75 * v + .25 * T[y, x] + .25 * (abs(i - R) + abs(j - R))
    return C
def do_chung(P, mau, win, R, l1=9., tr=55.):      # P: {khung: ô 144}; mau: khung đã vẽ; win: (y0, y1, x0, x1)
    y0, y1, x0, x1 = win; N = 2 * R + 1; ct = lambda a: a[y0:y1, x0:x1].astype(np.float32); d = {(a, b): gg.kc_(P[a].astype(np.float32), P[b].astype(np.float32)) for a in P for b in P}; Q = {k: ct(v) for k, v in P.items()}; xong = list(mau); con = [k for k in P if k not in mau]; kq = []
    while con:
        k, cha = min(((k, x) for k in con for x in xong), key=lambda t: d[t] + (0 if t[1] in mau else 25)); con.remove(k); xong.append(k)
        if d[k, cha] < 6 and np.abs(Q[k] - Q[cha]).sum() < 6 * 180: kq.append((k, [(cha, None, None, None)])); continue
        ng_ = list(dict.fromkeys([cha] + sorted(mau, key=lambda m: d[k, m])[:2])); H, W = Q[k].shape[:2]; V = []; E = []
        for t, x in enumerate(ng_): v = gg.lan(gia2(Q[k], Q[x], gg.KN, R), np.float32(l1), np.float32(tr)).reshape(H, W, -1); V.append(v.argmin(-1)); E.append(nd.uniform_filter(v.min(-1), 9) + (0 if t == 0 else 10))
        c = np.argmin(E, 0); kq.append((k, [(x, (V[t] // N - R).astype(np.int8), (V[t] % N - R).astype(np.int8), c == t) for t, x in enumerate(ng_)]))
    return kq
def trai(P, G, kq, win):      # chép chỗ đã đổi từ khung mẫu sang mọi khung còn lại
    y0, y1, x0, x1 = win; ct = lambda a: a[y0:y1, x0:x1].astype(np.float32); G = dict(G)
    for k, ng_ in kq:
        if ng_[0][1] is None: G[k] = G[ng_[0][0]].copy(); continue
        b0 = ct(P[k]); t = b0.copy(); H, W = b0.shape[:2]; yy, xx = np.mgrid[:H, :W]
        for x, fy, fx, m in ng_: a, f = ct(P[x]), ct(G[x]); sy, sx = np.clip(yy + fy, 0, H - 1), np.clip(xx + fx, 0, W - 1); doi = (np.abs(a - f).max(-1) > 0)[sy, sx]; t[m] = np.where(doi[..., None], f[sy, sx], b0)[m]
        F = P[k].copy(); F[y0:y1, x0:x1] = gg.don(t.astype(np.uint8), b0); G[k] = F
    return G
WD = (0, 104, 24, 120); SEEDT = {}      # người nào bản trần phải vẽ lại thì khai seed
def tran_mau(ng, i, m):      # ô 144 đầu trần ở dáng mẫu: chỗ AI chỉ lệch màu chút ít hoặc lệch lẻ tẻ thì giữ điểm gốc
    P = np.array(g.o(ng, *m)); x, y = dau_cua(ng, m); s = np.s_[y:min(144, y + 64), x:x + 64]; G = P[s].astype(int); A = np.array(Image.open(f'{D}{ng}/tran_{SEEDT.get(ng, 1)}/ve_{i}.png').convert('RGBA')).astype(int); A[A[..., 3] < 128] = 0; A[A[..., 3] >= 128, 3] = 255
    yy_ = np.mgrid[:64, :64][0] + y; k = (np.abs(A - G).max(-1) > 40); k = nd.binary_closing(np.pad(k, 2), np.ones((3, 3)))[2:-2, 2:-2]; l, n = nd.label(k, np.ones((3, 3))); z = np.bincount(l.ravel()); z[0] = 0; v = np.zeros(n + 1); v[1:] = nd.maximum(np.abs(A - G).max(-1), l, range(1, n + 1)) if n else 0; k = (z[l] >= 9) | (v[l] > 100) & (l > 0) & (yy_ < 60); k[-3:] &= False; F = P.copy(); F[s] = np.where(k[..., None], A, G); l, n = nd.label(F[..., 3] > 0, np.ones((3, 3))); z = np.bincount(l.ravel()); z[0] = 0; F[z[l] < 12] = 0; return F
def don_sot(P, G, mau):      # mẩu miện, trâm còn sót cạnh chỗ đã bỏ: điểm mang màu chỉ có ở phụ kiện thì lấy màu tóc kề bên
    from scipy.spatial import cKDTree; mu = []; co = []
    for k in mau: d = (np.abs(P[k].astype(int) - G[k]).max(-1) > 0); mu.append(P[k][d & (P[k][..., 3] > 0)][:, :3]); a = G[k]; ys = np.nonzero(d.any(1))[0]; y1 = ys.max() + 4 if len(ys) else 60; co.append(a[:y1][a[:y1, :, 3] > 0][:, :3])
    U = np.unique(np.concatenate(mu), axis=0).astype(float); V = np.unique(np.concatenate(co), axis=0).astype(float)
    if not len(U): return G
    U = U[cKDTree(V).query(U)[0] > 34]      # màu chỉ có ở phụ kiện
    if not len(U): return G
    cay = cKDTree(U); cay2 = cKDTree(V)
    for k, a in G.items():
        if k in mau: continue
        d = np.abs(P[k].astype(int) - a).max(-1) > 0; gan = nd.binary_dilation(d, np.ones((3, 3)), 6); gan[:58] |= a[:58, :, 3] > 0; m = gan & (a[..., 3] > 0); c = a[m][:, :3].astype(float)
        if not len(c): continue
        x = (cay.query(c)[0] < 12) & (cay2.query(c)[0] > 25); yy, xx = np.nonzero(m); xau = set(zip(yy[x], xx[x])); a = a.copy()
        for _ in range(4):
            if not xau: break
            for y, x_ in list(xau):
                v = [a[y + i, x_ + j] for i in (-1, 0, 1) for j in (-1, 0, 1) if (i or j) and (y + i, x_ + j) not in xau]; q = [w for w in v if w[3] > 0]
                if len(q) >= 3: a[y, x_] = min(q, key=lambda c_: sum(int(np.abs(c_[:3].astype(int) - u[:3]).sum()) for u in q)); xau.discard((y, x_))
                elif len(v) - len(q) >= 5: a[y, x_] = 0; xau.discard((y, x_))
        G[k] = a
    return G
def tran_h(ng, h): P = gg.phoi(ng, h); K = [(i, m) for i, m in enumerate(dang_(ng)) if m[1] == h]; G = {(m[0], m[2]): tran_mau(ng, i, m) for i, m in K}; mau = list(G); f = f'{D}{ng}/noi_dau_{h}.pkl'; kq = pickle.load(open(f, 'rb')) if os.path.exists(f) else do_chung(P, mau, WD, 7); pickle.dump(kq, open(f, 'wb')); return don_sot(P, trai(P, G, kq, WD), mau)
def tran_het(s):      # -> gen_ai/trang_bi/mac_do/<người>/tran.png: phôi đầu trần, cùng khuôn với phoi_chuan
    import chot_phoi as cp, time; from multiprocessing import Pool; L = [ng for ng in ds(s) if not os.path.exists(f'{D}{ng}/tran.png')]; t = time.time()
    with Pool(5) as p:
        V = {ng: [p.apply_async(tran_h, (ng, h)) for h in HANG] for ng in L}
        for ng in L:
            W = np.zeros((15 * 144, 16 * 144, 4), np.uint8)
            for h, x in zip(HANG, V[ng]):
                for (bo, c), a in x.get().items(): r = cp.HANG.index((bo, h)); W[r * 144:r * 144 + 144, c * 144:c * 144 + 144] = a
            Image.fromarray(W).save(f'{D}{ng}/tran.png'); print(ng, 'trải xong', round(time.time() - t), 'giây', flush=True)
def bang(ra, f, K=2, hang=None, x0=30, y0=4, w=84, hh=104):      # mọi khung của một tấm
    x0, y0, w, hh = map(int, (x0, y0, w, hh))
    a = Image.open(f).convert('RGBA'); K = int(K); hang = range(3, 15) if hang is None else [int(q) for q in hang.split(',')]; W = Image.new('RGB', (16 * w * K, len(hang) * hh * K), (109, 130, 106))
    for j, r in enumerate(hang):
        for c in range(16): q = a.crop((c * 144 + x0, r * 144 + y0, c * 144 + x0 + w, r * 144 + y0 + hh)).resize((w * K, hh * K), 0); W.paste(q, (c * w * K, j * hh * K), q)
    W.save(ra)
def soi_tran(ra, s, seed=1, K=2):
    L = ds(s); K = int(K); W = Image.new('RGB', (15 * 62 * K, len(L) * 2 * 65 * K), (109, 130, 106))
    for r, ng in enumerate(L):
        for i in range(15):
            for j, t in enumerate(('goc', 've')): a = Image.open(f'{D}{ng}/tran_{seed}/{t}_{i}.png').convert('RGBA').resize((64 * K, 64 * K), 0); W.paste(a, (i * 62 * K, (r * 2 + j) * 65 * K), a)
    W.save(ra)
# ---- vẽ áo và mũ lên phôi đầu trần ----
from functools import lru_cache
@lru_cache(32)
def tran_(ng): return Image.open(f'{D}{ng}/tran.png').convert('RGBA')
def ot(ng, bo, h, c): r = g.H[bo][h]; return tran_(ng).crop((c * 144, r * 144, c * 144 + 144, r * 144 + 144))
def dang2_(ng): return [[tuple(m) for m in x] for x in json.load(open(f'{D}{ng}/dang2.json'))]
def tai2(ng):
    import cuoi_ngua_ai as ai; from concurrent.futures import ThreadPoolExecutor; q = f'{D}{ng}/goc2/'; os.makedirs(q, exist_ok=True); V = []
    for d, L in enumerate(dang2_(ng)):
        for i, m in enumerate(L): x = cot(ng, m); ot(ng, *m).crop((x, Y, x + 64, Y + 64)).save(f'{q}{d}_{i}.png'); V.append(f'{q}{d}_{i}.png')
    with ThreadPoolExecutor(4) as ex: u = list(ex.map(ai.tai_len, V))
    return u[:15], u[15:]
def mau_ao(ng, b):      # hình mẫu: áo của bản đã duyệt, đầu trần của phôi (không thì dải lụa trên mũ lây sang tóc mọi khung)
    A = np.array(dr.hinh(ng, b)); T = np.array(ot(ng, 'dung', 'south-west', 0)); c = CO(ng); F = A.copy(); from scipy.spatial import cKDTree
    q = c - 3; v = T[:c - 14]; m = np.nonzero((T[c - 14:c - 4, :, 3] > 0).any(0))[0]; x0 = int(m[0]) + 3; v = np.concatenate([v[v[..., 3] > 0], T[c - 14:c - 5, x0:x0 + 17].reshape(-1, 4)]); mau_dau = np.unique(v[v[:, 3] > 0][:, :3], axis=0).astype(float); d = cKDTree(mau_dau).query(T[:q, :, :3].reshape(-1, 3).astype(float))[0].reshape(q, 144); dau = (T[:q, :, 3] > 0) & ((d < 16) | (np.arange(q)[:, None] < c - 12)); l, n = nd.label(dau, np.ones((3, 3))); z = np.bincount(l.ravel()); z[0] = 0; dau = z[l] >= 30
    trong = nd.binary_dilation(T[:q, :, 3] > 0, np.ones((3, 3))) & (np.arange(q)[:, None] >= c - 12); F[:q] = np.where(dau[..., None], T[:q], np.where(trong[..., None], A[:q], 0))      # đầu trần của phôi; sát cổ thì giữ cổ áo mới, không lấy vai áo cũ
    if ng == 'kim_kiem_nam': F[c - 12:80, 89:] = 0
    n_ = F[:q + 2].copy(); n_[:q][dau] = 0; l, n = nd.label(n_[..., 3] > 0, np.ones((3, 3)))      # mẩu dải lụa còn sót cạnh gáy: không nối xuống vai thì bỏ
    for i, o in enumerate(nd.find_objects(l), 1):
        if o[0].stop < q + 2: F[:q + 2][l == i] = 0
    l, n = nd.label(F[..., 3] > 0, np.ones((3, 3))); q = np.bincount(l.ravel()); q[0] = 0; F[q[l] < 60] = 0; return Image.fromarray(F)
@lru_cache(32)
def CO(ng): return 62 if ng == 'hoa_tieu4_nam' else int(np.median([q[1] for q in json.load(open(f'gen_ai/trang_bi/phoi_chuan/{ng}.json', encoding='utf8'))['khung']['dung']['south-west']['dau']]))      # hàng của cằm
def ao1(ng, b, d, U, seed=1):
    import cuoi_ngua_ai as ai; from thay_ao import cho_job; r = f'{D}{ng}/{b}/ao{d}_{seed}/'
    if os.path.exists(r + 've_14.png'): return f'{ng} {b} {d} có rồi'
    os.makedirs(r, exist_ok=True); x = cot(ng, ('dung', 'south-west', 0)); mau_ao(ng, b).crop((x, Y, x + 64, Y + 64)).save(r + 'mau.png'); v = ai.tai_len(r + 'mau.png')
    for lan in range(3):
        s = ai.mcp('transfer_outfit', dict(frame_urls=U[ng][d], reference_image_url=v, additional_instructions=LOI.format(dr.R[ng][b][1] if b in dr.R.get(ng, {}) else 'as in the picture')[:1990], width=64, height=64, seed=int(seed), no_background=True)); j = cho_job(s)
        if j: break
        import time; time.sleep(20)
    if not j: return f'{ng} {b} {d} HỎNG {s[:200]}'
    open(r + 'job.txt', 'w').write(j); ai.cho_xong(j, r + 've_{}.png', 15); return f'{ng} {b} {d} xong'
def ao(s, luong=8, seed=1):      # s: het | người,người | người:bậc,…
    from concurrent.futures import ThreadPoolExecutor, as_completed; import time
    L = [(x.split(':')[0], int(x.split(':')[1])) for x in s.split(',')] if ':' in s else [(ng, b) for ng in ds(s) for b in range(1, 7)]; V = [(ng, b, d) for ng, b in L for d in (0, 1) if not os.path.exists(f'{D}{ng}/{b}/ao{d}_{seed}/ve_14.png')]; U = {}
    with ThreadPoolExecutor(int(luong)) as ex:
        F = []
        for ng in dict.fromkeys(v[0] for v in V):
            while not (os.path.exists(f'{D}{ng}/tran.png') and time.time() - os.path.getmtime(f'{D}{ng}/tran.png') > 6): time.sleep(5)
            U[ng] = tai2(ng); F += [ex.submit(ao1, *v, U, seed) for v in V if v[0] == ng]
        for f in as_completed(F): print(f.result() if not f.exception() else f'LỖI {f.exception()!r}'[:300], flush=True)
HM = ('south', 'west', 'north-west', 'north')
def cua_mu(ng, b=None):      # góc cửa sổ 64 ở phần đầu hình đứng yên, chung cho mọi hướng: chừa chỗ cho mũ cao nhất
    a = np.array(ot(ng, 'dung', 'south-west', 0))[..., 3] > 0; t = int(np.nonzero(a.any(1))[0][0]); return {h: int(np.clip(round(np.nonzero((np.array(ot(ng, 'dung', h, 0))[..., 3] > 0)[t:68].any(0))[0][[0, -1]].mean()) - 31, 0, 80)) for h in HANG}, max(0, min(t - 12, 68 - 44))
MU = ('The pictures are three groups of five, always the same person. Pictures 1, 6 and 11 are finished and must stay exactly as they are: there the person wears headwear, seen from the front diagonal. '
      'In pictures 2, 3, 4, 5 put on the headwear of picture 1: {}. In pictures 7, 8, 9, 10 put on the headwear of picture 6: {}. In pictures 12, 13, 14, 15 put on the headwear of picture 11: {}. '
      'In each group the four empty heads are seen from the front, from the left side, from the back diagonal and from the back: draw the same headwear turned to that side, with the same size, colours and materials, sitting at the same place on the head. '
      'Only the headwear is added. The face, the hair shape, the hair colour, the clothes and the position stay exactly the same, pixel by pixel. Crisp clean pixel art, thin dark outline, no loose dots.')
def mu1(ng, k, seed=1):      # k = 0: bậc 1-3, k = 1: bậc 4-6
    import cuoi_ngua_ai as ai; from thay_ao import cho_job; from concurrent.futures import ThreadPoolExecutor; r = f'{D}{ng}/mu{k}_{seed}/'
    if os.path.exists(r + 've_14.png'): return f'{ng} mũ {k} có rồi'
    import time
    while not (os.path.exists(f'{D}{ng}/tran.png') and time.time() - os.path.getmtime(f'{D}{ng}/tran.png') > 6): time.sleep(5)
    os.makedirs(r, exist_ok=True); X, y = cua_mu(ng); B = [k * 3 + i for i in (1, 2, 3)]
    for i, b in enumerate(B):
        for j, h in enumerate(('south-west',) + HM): a = dr.hinh(ng, b) if j == 0 else ot(ng, 'dung', h, 0); x = X[h]; a.crop((x, y, x + 64, y + 64)).save(f'{r}goc_{i * 5 + j}.png')
    with ThreadPoolExecutor(4) as ex: u = list(ex.map(ai.tai_len, [f'{r}goc_{i}.png' for i in range(15)]))
    t = MU.format(*[(dr.R[ng][b][0] if b in dr.R.get(ng, {}) else 'as in the picture') for b in B]); assert len(t) < 2000, (ng, k, len(t))
    s = ai.mcp('edit_image', dict(image_urls=u, description=t, width=64, height=64, seed=int(seed), no_background=True)); j = cho_job(s)
    if not j: return f'{ng} mũ {k} HỎNG {s[:300]}'
    open(r + 'job.txt', 'w').write(j); ai.cho_xong(j, r + 've_{}.png', 15); return f'{ng} mũ {k} xong'
def mu(s, luong=6, seed=1):
    from concurrent.futures import ThreadPoolExecutor, as_completed; V = [(x.split(':')[0], int(x.split(':')[1])) for x in s.split(',')] if ':' in s else [(ng, k) for ng in ds(s) for k in (0, 1)]
    with ThreadPoolExecutor(int(luong)) as ex:
        for f in as_completed([ex.submit(mu1, ng, k, seed) for ng, k in V]): print(f.result() if not f.exception() else f'LỖI {f.exception()!r}'[:300], flush=True)
def soi_mu(ra, s, seed=1, K=2):
    V = [(ng, k) for ng in ds(s) for k in (0, 1) if os.path.exists(f'{D}{ng}/mu{k}_{seed}/ve_14.png')]; K = int(K); W = Image.new('RGB', (15 * 62 * K, len(V) * 2 * 65 * K), (109, 130, 106))
    for r, (ng, k) in enumerate(V):
        for i in range(15):
            for j, t in enumerate(('goc', 've')): a = Image.open(f'{D}{ng}/mu{k}_{seed}/{t}_{i}.png').convert('RGBA').resize((64 * K, 64 * K), 0); W.paste(a, (i * 62 * K, (r * 2 + j) * 65 * K), a)
    W.save(ra)
# ---- nối áo ra mọi khung ----
WA = (40, 112, 24, 120)
def ot_h(ng, h): return {k: np.array(ot(ng, k[0], h, k[1])) for k in K48}
def noi_ao(ng, h):      # dò một lần cho mỗi người, dùng cho cả sáu bộ
    f = f'{D}{ng}/noi_ao_{h}.pkl'
    if not os.path.exists(f): P = ot_h(ng, h); pickle.dump(do_chung(P, [(m[0], m[2]) for x in dang2_(ng) for m in x if m[1] == h], WA, 11), open(f, 'wb'))
    return pickle.load(open(f, 'rb'))
def noi(s):
    import time; from multiprocessing import Pool; t = time.time(); L = ds(s)
    with Pool(5) as p:
        V = [(ng, h, p.apply_async(noi_ao, (ng, h))) for ng in L for h in HANG]
        for ng, h, x in V: x.get(); h == HANG[-1] and print(ng, 'nối xong', round(time.time() - t), 'giây', flush=True)
SEEDA = {}      # (người, bậc, đợt): seed của bản vẽ lại
def ao_mau(ng, b, d, i, m):
    P = np.array(ot(ng, *m)); x = cot(ng, m); s = np.s_[Y:Y + 64, x:x + 64]; G = P[s].astype(int); A = np.array(Image.open(f'{D}{ng}/{b}/ao{d}_{SEEDA.get((ng, b, d), 1)}/ve_{i}.png').convert('RGBA')).astype(int); A[A[..., 3] < 128] = 0; A[A[..., 3] >= 128, 3] = 255; yy = np.mgrid[:64, :64][0] + Y
    gan = (np.abs(A - G).max(-1) <= np.where(yy < 67, 40, 12)) & (G[..., 3] > 0) & (A[..., 3] > 0); Q = np.where(gan[..., None], G, A); cat = max(58, CO(ng) - 5); l, n = nd.label((np.abs(Q - G).max(-1) > 40) & (yy < cat + 8), np.ones((3, 3))); giu = np.zeros((64, 64), bool)      # trên cổ trả lại đầu trần, trừ mảng áo (khăn choàng, cổ lông, vai giáp) nối liền từ dưới lên
    for i_, o in enumerate(nd.find_objects(l), 1):
        if o[0].stop + Y > cat + 4 and (l == i_).sum() >= 20: giu |= l == i_
    t = (yy < cat) & ~giu; Q[t] = G[t]; F = P.copy(); F[s] = Q; l, n = nd.label(F[..., 3] > 0, np.ones((3, 3))); z = np.bincount(l.ravel()); z[0] = 0; F[z[l] < 12] = 0; return F
def ao_h(ng, b, h):      # {(động tác, khung): ô 144 đầu trần, mặc bộ b}
    G = {(m[0], m[2]): ao_mau(ng, b, d, i, m) for d, x in enumerate(dang2_(ng)) for i, m in enumerate(x) if m[1] == h}; return trai(ot_h(ng, h), G, noi_ao(ng, h), WA)
K4 = np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], bool)
def vien_mau(L, y0):      # từ các khung AI vẽ thẳng: (màu phía trong, màu viền) của mép áo
    A, B = [], []
    for a in L:
        m_ = a[..., 3] > 0; v = m_ & ~nd.binary_erosion(m_, K4); t = nd.binary_erosion(m_, K4, 2); v[:y0] = False; i = nd.distance_transform_edt(~t, return_distances=False, return_indices=True); A.append(a[i[0][v], i[1][v]][:, :3]); B.append(a[v][:, :3])
    return np.concatenate(A).astype(float), np.concatenate(B).astype(float)
def mep(a, T, cap, y0):      # khung nối: vá răng cưa ở mép áo rồi trả lại viền đúng màu viền của khung vẽ thẳng. T: khung đầu trần cùng dáng (tay, chân, tóc giữ nguyên)
    from scipy.spatial import cKDTree
    a = a.copy(); m_ = a[..., 3] > 0; yy = np.mgrid[:144, :144][0]; moi = (np.abs(a.astype(int) - T).max(-1) > 24) | ~m_; vung = (yy >= y0) & nd.binary_dilation(moi & m_, K4, 2)
    d = nd.binary_closing(np.pad(m_, 4), nd.iterate_structure(K4, 2))[4:-4, 4:-4] & vung & ~m_; n_ = nd.convolve((m_ | d).astype(int), np.ones((3, 3), int)); bo = m_ & vung & moi & (n_ <= 3); i = nd.distance_transform_edt(~(m_ & ~bo), return_distances=False, return_indices=True); a[d] = a[i[0][d], i[1][d]]; a[bo] = 0
    m_ = a[..., 3] > 0; l, _ = nd.label(~m_, K4); z = np.bincount(l.ravel()); lo = ~m_ & (z[l] <= 3) & vung; i = nd.distance_transform_edt(~m_, return_distances=False, return_indices=True); a[lo] = a[i[0][lo], i[1][lo]]; m_ |= lo
    v = m_ & ~nd.binary_erosion(m_, K4) & vung & moi; t = nd.binary_erosion(m_, K4, 2)
    if not v.any() or not t.any(): return a
    i = nd.distance_transform_edt(~t, return_distances=False, return_indices=True); trong = a[i[0][v], i[1][v]][:, :3].astype(float); A, B = cap; dd, q = cKDTree(A).query(trong, k=9); u = np.median(B[q], 1); cu = a[v][:, :3].astype(float); sang = lambda x: x @ (.3, .59, .11); k = (sang(cu) > sang(u) + 18)[:, None]; a[v] = np.concatenate([np.where(k, u, cu).round(), np.full((len(cu), 1), 255.)], 1).astype(np.uint8); return a
def bang_ve(L):      # bảng màu của các khung AI vẽ thẳng (bỏ màu quá hiếm: mẩu đồ cũ còn sót)
    from scipy.spatial import cKDTree
    v, n = np.unique(np.concatenate([a[a[..., 3] > 0][:, :3] for a in L]), axis=0, return_counts=True); t = cKDTree(v.astype(float)); g_ = np.array([n[x].sum() for x in t.query_ball_point(v.astype(float), 12)]); return cKDTree(v[g_ >= max(6, 4e-4 * n.sum())].astype(float))
def bo_la(a, bang_):      # điểm mang màu không có trong bộ đồ mới: lấy màu điểm kề bên
    a = a.copy(); m_ = a[..., 3] > 0; d = np.zeros((144, 144)); d[m_] = bang_.query(a[m_][:, :3].astype(float))[0]; la = m_ & (d > 22)
    for _ in range(4):
        if not la.any(): break
        for y, x in zip(*np.nonzero(la & nd.binary_dilation(m_ & ~la, K4))):
            o = [a[y + j, x + k] for j, k in ((1, 0), (0, 1), (0, -1), (-1, 0)) if m_[y + j, x + k] and not la[y + j, x + k]]; a[y, x] = min(o, key=lambda q: np.abs(q[:3].astype(int) - a[y, x, :3]).sum())
        la &= ~nd.binary_dilation(m_ & ~la, K4)
    return a
def mep_tam(ng, b, W):      # W: tấm áo 15 x 16 ô
    ve = {(x[0], x[1], x[2]) for L in dang2_(ng) for x in L}; y0 = CO(ng) + 6; T = np.array(tran_(ng))
    bv = bang_ve([W[np.s_[HANG_.index((bo, h)) * 144:HANG_.index((bo, h)) * 144 + 144, c * 144:c * 144 + 144]] for bo, h, c in ve])
    for h in HANG:
        o = lambda bo, c: np.s_[HANG_.index((bo, h)) * 144:HANG_.index((bo, h)) * 144 + 144, c * 144:c * 144 + 144]
        cap = vien_mau([W[o(bo, c)] for bo, h_, c in ve if h_ == h], y0)
        for bo in ('dung', 'di', 'chay'):
            for c in range(16):
                if (bo, h, c) not in ve and not (bo == 'chay' and (bo, h, (c + 8) % 16) in ve): W[o(bo, c)] = mep(bo_la(W[o(bo, c)], bv), T[o(bo, c)], cap, y0)
    return W
def ao_tam(ng, b):
    import chot_phoi as cp; W = np.zeros((15 * 144, 16 * 144, 4), np.uint8)
    for h in HANG:
        for (bo, c), a in ao_h(ng, b, h).items(): r = cp.HANG.index((bo, h)); W[r * 144:r * 144 + 144, c * 144:c * 144 + 144] = a
    Image.fromarray(mep_tam(ng, b, W)).save(f'{D}{ng}/ao_{b}.png'); return f'{ng} {b} tấm áo xong'
def ao_het(s):
    from multiprocessing import Pool; L = [(x.split(':')[0], int(x.split(':')[1])) for x in s.split(',')] if ':' in s else [(ng, b) for ng in ds(s) for b in range(1, 7)]
    with Pool(5) as p:
        for x in [p.apply_async(ao_tam, v) for v in L]: print(x.get(), flush=True)
def soi_ao(ra, ng, b, K=2, seed=1):
    K = int(K); W = Image.new('RGB', (15 * 62 * K, 4 * 65 * K), (109, 130, 106))
    for d in (0, 1):
        for i in range(15):
            for j, p in enumerate((f'{D}{ng}/goc2/{d}_{i}.png', f'{D}{ng}/{b}/ao{d}_{seed}/ve_{i}.png')): a = Image.open(p).convert('RGBA').resize((64 * K, 64 * K), 0); W.paste(a, (i * 62 * K, (d * 2 + j) * 65 * K), a)
    W.save(ra)
HANG_ = sorted(g.H[bo][h] * 100 + i for i, (bo, h) in enumerate((bo, h) for bo in ('dung', 'di', 'chay') for h in HANG)); HANG_ = [[(bo, h) for bo in ('dung', 'di', 'chay') for h in HANG][x % 100] for x in HANG_]
def sach_toc(ng):      # điểm màu lạ trên tóc, mặt (mẩu trâm, miện gốc còn sót khi dò nét): màu không hề có trên các đầu trần AI đã vẽ thì lấy màu kề bên
    from scipy.spatial import cKDTree
    f = f'{D}{ng}/tran.png'; A = np.array(Image.open(f).convert('RGBA')); G = np.array(Image.open(f'gen_ai/trang_bi/phoi_chuan/{ng}.png').convert('RGBA')); c = CO(ng); tot = 0; V = []; U = []; Z = {}
    for r in range(15):
        for q in range(16):
            k = np.s_[r * 144:r * 144 + 144, q * 144:q * 144 + 144]; a, g_ = A[k], G[k]; m_ = a[..., 3] > 0; t = int(np.nonzero(m_.any(1))[0][0]); y1 = min(c - 8, t + 34); Z[r, q] = (k, y1); kh = (np.abs(a.astype(int) - g_).max(-1) > 40); V.append(a[:y1][m_[:y1] & ~kh[:y1]][:, :3]); U.append(g_[:y1][kh[:y1] & (g_[:y1, :, 3] > 0)][:, :3])
    if not sum(map(len, U)): return 0
    v, n = np.unique(np.concatenate(V), axis=0, return_counts=True); T = cKDTree(v.astype(float)); gop = np.array([n[x].sum() for x in T.query_ball_point(v.astype(float), 14)]); T = cKDTree(v[gop > .004 * n.sum()].astype(float)); R = cKDTree(np.unique(np.concatenate(U), axis=0).astype(float))      # T: màu tóc, da, mắt (nhiều); R: màu trang sức gốc
    bong = {}      # bóng đầu trần của khung AI vẽ thẳng, theo hướng: chỉ soi phần nhô ra ngoài bóng này (mắt, tóc trong đầu không đụng tới)
    for r in range(15):
        h = HANG_[r][1]; a0 = np.array(ot(ng, 'dung', h, 0)); y1 = Z[r, 0][1]
        for q in range(16):
            a = A[Z[r, q][0]]; m_ = a[..., 3] > 0; b0 = a0[..., 3] > 0; t, t0 = (int(np.nonzero(x.any(1))[0][0]) for x in (m_, b0)); best = (9e9,)
            for dy in range(t - t0 - 6, t - t0 + 7):
                for dx in range(-9, 10): w = np.roll(np.roll(b0, dy, 0), dx, 1); e = int((w[:c - 14] != m_[:c - 14]).sum()); best = min(best, (e, abs(dx) + abs(dy - t + t0), dx, dy))
            w = np.roll(np.roll(b0, best[3], 0), best[2], 1); ngoai = m_ & ~nd.binary_dilation(w, np.ones((3, 3))) & (np.arange(144)[:, None] < c + min(best[3], 0) - 2); ngoai[c + min(best[3], 0) - 9:] &= ~nd.binary_dilation(w, np.ones((3, 3)), 2)[c + min(best[3], 0) - 9:]; x = a[..., :3].reshape(-1, 3).astype(float); d = T.query(x)[0].reshape(144, 144); la = m_ & (d > 16) & (R.query(x)[0].reshape(144, 144) < d); tam_ = la & ngoai & (np.arange(144)[:, None] < c + min(best[3], 0) - 7)
            if not tam_.any(): continue
            l, n = nd.label(ngoai | (la & nd.binary_dilation(ngoai, np.ones((3, 3)), 2)), np.ones((3, 3)))
            for i_ in np.unique(l[tam_]):
                v_ = l == i_; co = int((v_ & la).sum())
                manh = v_.sum() <= 60 and not nd.binary_erosion(v_, np.ones((3, 3))).any()
                if not manh and (co < 2 or co < .15 * v_.sum() or v_.sum() > 120): continue
                toi = a[..., :3].astype(int).sum(-1) < 170; bo = v_.copy() if manh else v_ & la
                for _ in range(3): bo |= v_ & toi & nd.binary_dilation(bo, np.ones((3, 3)))
                a[bo & ngoai] = 0; tot += int((bo & ngoai).sum()); con = bo & ~ngoai
                for y, x_ in zip(*np.nonzero(con)):      # chỗ dính vào mép tóc: tô lại bằng màu tóc kề bên
                    o = [a[y + j_, x_ + k_] for j_, k_ in ((1, 0), (0, 1), (0, -1), (-1, 0)) if a[y + j_, x_ + k_][3] > 0 and not bo[y + j_, x_ + k_]]
                    if o: a[y, x_] = o[0]
            l, n = nd.label(a[..., 3] > 0, np.ones((3, 3))); z = np.bincount(l.ravel()); z[0] = 0; roi = np.array([0] + [int(x[0].stop) for x in nd.find_objects(l)]); a[(z[l] < 12) | ((z[l] < 50) & (roi[l] < c))] = 0
    Image.fromarray(A).save(f); return tot
def sach_toc_het(s):
    from multiprocessing import Pool
    with Pool(6) as p:
        for ng, x in zip(ds(s), p.imap(sach_toc, ds(s))): print(ng, 'điểm lạ', x, flush=True)
def mau_dau(ng, T):      # bảng màu tóc, da của đầu trần; bảng màu quần áo cũ
    from scipy.spatial import cKDTree
    c = CO(ng); V = []; Q = []
    for r in range(15):
        for q in range(0, 16, 3): a = T[r * 144:r * 144 + 144, q * 144:q * 144 + 144]; t = int(np.nonzero((a[..., 3] > 0).any(1))[0][0]); V.append(a[:min(c - 10, t + 34)].reshape(-1, 4)); Q.append(a[c + 6:c + 30].reshape(-1, 4))
    def cay(L, p): v = np.concatenate(L); v, n = np.unique(v[v[:, 3] > 0][:, :3], axis=0, return_counts=True); k = cKDTree(v.astype(float)); s = np.array([n[x].sum() for x in k.query_ball_point(v.astype(float), 10)]); return cKDTree(v[s > p * n.sum()].astype(float))
    return cay(V, .004), cay(Q, .01)
DAU_DI = {('tho_riu_nu', 'south', 'di'), ('hoa_dai_dao_nu', 'south', 'di'), ('kim_giao_nu', 'south', 'chay')}      # khung còn mẩu nơ gốc dính ngoài mép tóc: nửa trên của đầu lấy lại từ khung đứng yên
BIM = {('tho_riu_nu', 'south'): 9}      # tóc bện vung ra ngoài thân: từ cách giữa thân ngần này điểm trở ra thì lấy lại nguyên tóc của phôi
def va(ng):      # vá khung nối: lỗ thủng giữa mặt, tóc bị mất một mảng; điểm trả lại đều lấy từ phôi đầu trần
    import pickle, os; f = f'{D}{ng}/tran.png'; T = np.array(tran_(ng)); G = np.array(Image.open(f'gen_ai/trang_bi/phoi_chuan/{ng}.png').convert('RGBA')); c0 = CO(ng); den = []; toc, vai = mau_dau(ng, T); doi = False
    lo_ = lambda a: nd.binary_fill_holes(a[..., 3] > 0) & (a[..., 3] == 0)
    def lap(a, k): i = nd.distance_transform_edt(a[..., 3] == 0, return_distances=False, return_indices=True); a[k] = a[i[0][k], i[1][k]]
    for r in range(15):
        for q in range(16):
            s = np.s_[r * 144:r * 144 + 144, q * 144:q * 144 + 144]; a, g_ = T[s], G[s]; k = lo_(a) & (g_[..., 3] > 0)
            if k.any():
                d = toc.query(g_[..., :3].reshape(-1, 3).astype(float))[0].reshape(144, 144); z = k & (d < 14); a[z] = g_[z]; lap(a, k & ~z); doi = True
    if doi: Image.fromarray(T).save(f)
    ve = {(x[0], x[1], x[2]) for L in dang2_(ng) for x in L}; kq = []
    d1 = np.full(T.shape[:2], 999.); d2 = d1.copy(); m_ = T[..., 3] > 0; d1[m_] = toc.query(T[m_][:, :3].astype(float))[0]; d2[m_] = vai.query(T[m_][:, :3].astype(float))[0]
    import do_vao_game as dg; doi_ = dg.doi_dau(ng)
    def dau_dung(A, h, bo, q):      # chép nửa trên của đầu khung đứng yên sang khung đi, chạy
        i, r = HANG_.index(('dung', h)), HANG_.index((bo, h)); dx, dy = doi_[bo, h, q]; w = np.roll(np.roll(T[i * 144:i * 144 + 144, :144], dy, 0), dx, 1); y = c0 + dy - 13; A[r * 144:r * 144 + y, q * 144:q * 144 + 144] = w[:y]; x = int(np.median(np.nonzero(w[y - 12:y, :, 3])[1])) + 9; A[r * 144 + y:r * 144 + y + 6, q * 144 + x:q * 144 + 144] = w[y:y + 6, x:]
    for n_, h, bo_ in DAU_DI:
        if n_ == ng:
            for q in range(16): dau_dung(T, h, bo_, q)
            Image.fromarray(T).save(f)
    for b in range(1, 7):
        p = f'{D}{ng}/ao_{b}.png'; A = np.array(Image.open(p).convert('RGBA')); tot = 0; cu = A.copy()
        for n_, h, bo_ in DAU_DI:
            if n_ == ng:
                for q in range(16): dau_dung(A, h, bo_, q)
        for r in range(15):
            bo, h = HANG_[r]
            for q in range(16):
                s = np.s_[r * 144:r * 144 + 144, q * 144:q * 144 + 144]; a, t, e1, e2 = A[s], T[s], d1[s], d2[s]; yy, xx = np.mgrid[:144, :144]; cam = c0 + doi_[bo, h, q][1]; la_toc = (t[..., 3] > 0) & (e1 < 14) & ((e2 > e1) | (yy < cam - 8))
                mat = la_toc & (a[..., 3] == 0) & (yy < cam + 3); l, n = nd.label(mat, np.ones((3, 3))); z = np.bincount(l.ravel()); z[0] = 0; mat = z[l] >= 3; a[mat] = t[mat]
                if (ng, h) in BIM and bo != 'dung':
                    C = t[..., :3].astype(int); lum = C @ np.array([.3, .59, .11]); tam = np.median(np.nonzero(a[cam - 14:cam - 2, :, 3] > 0)[1]); xa = np.abs(xx - tam) > BIM[ng, h]; vg = (t[..., 3] > 0) & xa & (yy > cam - 8) & (yy < cam + 26)
                    do_ = vg & (C[..., 0] - C[..., 1] > .44 * C[..., 0]) & (C[..., 0] > 66) & (lum < 128); l, n = nd.label(nd.binary_closing(do_, np.ones((3, 3))) & vg, np.ones((3, 3))); z = np.bincount(l.ravel()); z[0] = 0; k = z[l] >= 12
                    if k.any(): k |= nd.binary_dilation(k, K4) & vg & (lum < 46); a[k] = t[k]
                    m_ = a[..., 3] > 0; thua = m_ & ~nd.binary_opening(m_, nd.iterate_structure(K4, 3)) & xa & ~k & (yy > cam - 6) & (yy < cam + 14) & (a[..., :3].astype(int).sum(-1) < 330); l, n = nd.label(thua, np.ones((3, 3))); z = np.bincount(l.ravel()); z[0] = 0; a[(z[l] >= 4) & nd.binary_dilation(k, np.ones((3, 3)), 9)] = 0
                    continue
                k = lo_(a) & (t[..., 3] > 0); z = k & (e1 < 14); a[z] = t[z]; lap(a, k & ~z)
        kq.append(int((np.abs(A.astype(int) - cu).max(-1) > 0).sum())); Image.fromarray(A).save(p)
    return ng, doi, kq
def va_het(s, n=8):
    from multiprocessing import Pool
    with Pool(int(n)) as p:
        for x in p.imap_unordered(va, ds(s)): print(*x, flush=True)
if __name__ == '__main__': globals()[sys.argv[1]](*sys.argv[2:])
