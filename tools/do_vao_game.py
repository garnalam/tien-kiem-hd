"""Đóng gói áo, mũ của 20 người vào game (thư mục trang_bi/). Không vẽ gì mới, không tốn lượt.
   Áo = tấm người đầu trần mặc áo đó, đã đeo vũ khí (ao_0 là áo gốc). Mũ = lớp dán theo đầu từng khung + phần tóc phải giấu. Mũ gốc (mu_0) = phần chênh giữa phôi và đầu trần.
   python tools/do_vao_game.py soi_mieng <ra.png> <người,…>    xem mảnh mũ tách ra, đội thử lên đầu trần đứng yên"""
import json, os, pickle, sys; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image
from scipy import ndimage as nd
from functools import lru_cache
import mac_do as m, chot_phoi as cp, do_rieng as dr
K3 = np.ones((3, 3)); HET = list(dr.HET); HANG = m.HANG; O = 144
SEED_MU = {('thuy_quat_nam', 1): 2, ('moc_cung', 0): 2}      # (người, nhóm 0|1): seed bản vẽ lại

NHO_MU = {('thuy_truong_nu', 6, 'north-west'): 14, ('thuy_truong_nu', 6, 'north'): 14, ('thuy_quat', 6, 'north'): 14}      # mảnh lạc to hơn mức chung


@lru_cache(32)
def phoi_(ng): return np.array(Image.open(f'gen_ai/trang_bi/phoi_chuan/{ng}.png').convert('RGBA'))
def o_goc(ng, bo, h, c): r = cp.HANG.index((bo, h)); return phoi_(ng)[r * O:r * O + O, c * O:c * O + O]
def khac(a, b): return np.where((a[..., 3] > 0) & (b[..., 3] > 0), np.abs(a[..., :3].astype(int) - b[..., :3]).max(-1), np.where((a[..., 3] > 0) != (b[..., 3] > 0), 255, 0))


def nho(k, n):      # bỏ mảng nhỏ hơn n điểm
    l, _ = nd.label(k, K3); z = np.bincount(l.ravel()); z[0] = 0; return z[l] >= n


def mieng(ng, b, h):      # mũ bậc b nhìn hướng h trên khung đứng yên: (hình 144, chỗ tóc phải giấu)
    T = np.array(m.ot(ng, 'dung', h, 0)); c = m.CO(ng); yy = np.mgrid[:O, :O][0]
    if h == 'south-west':
        A = np.array(dr.hinh(ng, b)); k = khac(A, T) > 40; p = f'{m.D}{ng}/ao_{b}.png'
        B = np.array(Image.open(p).crop((0, m.g.H['dung'][h] * O, O, m.g.H['dung'][h] * O + O))) if os.path.exists(p) else None
        tren = k & (yy < c - 6); tren &= ~((khac(A, B) <= 40) & (yy > c - 22)) if B is not None else True; v = A[tren & (A[..., 3] > 0)][:, :3]
        if B is not None and len(v):
            from scipy.spatial import cKDTree
            than = khac(A, B) > 40; d = cKDTree(np.unique(v, axis=0).astype(float)).query(A[..., :3].reshape(-1, 3).astype(float))[0].reshape(O, O); duoi = k & than & (yy >= c - 6) & (d < 12) & (A[..., 3] > 0); q = tren | duoi; l, _ = nd.label(q, K3); k = q & np.isin(l, np.unique(l[tren & (l > 0)]))
        else: k = tren
    else:
        nh = (b - 1) // 3; i = (b - 1) % 3 * 5 + 1 + m.HM.index(h); r = f'{m.D}{ng}/mu{nh}_{SEED_MU.get((ng, nh), 1)}/'; X, y = m.cua_mu(ng); x = X[h]; A = T.copy(); w = np.array(Image.open(f'{r}ve_{i}.png').convert('RGBA')); w[w[..., 3] < 128] = 0; w[w[..., 3] > 0, 3] = 255; A[y:y + 64, x:x + 64] = w; k = khac(A, T) > 40; k[y + 61:] = False
    if h == 'south-west' and (k & (A[..., 3] == 0)).sum() > 20 and mieng(ng, b, 'west')[1].sum() + mieng(ng, b, 'south')[1].sum() < 12: k &= A[..., 3] > 0      # bản mẫu vẽ mất búi tóc mà các hướng khác vẫn còn: giữ búi
    if h == 'south-west':      # bản mẫu mặc cả giáp: mảng giáp cùng màu dính theo mũ thì bỏ, mũ không dài hơn ở hai hướng bên cạnh
        d = [np.nonzero(mieng(ng, b, x)[0][..., 3].any(1))[0] for x in ('south', 'west')]; d = [int(x[-1]) for x in d if len(x)]
        if d: k[max(d) + 4:] = False
    k = nho(k, NHO_MU.get((ng, b, h), 6)); z = k & (A[..., 3] > 0); lap = nd.binary_closing(np.pad(z, 3), np.ones((3, 3)), 2)[3:-3, 3:-3] & (A[..., 3] > 0) if z.sum() > 150 else z; H = np.zeros((O, O, 4), np.uint8); H[lap] = A[lap]; return H, k & (A[..., 3] == 0)


def soi_mieng(ra, s, K=2):
    K = int(K); L = m.ds(s); W = Image.new('RGB', (6 * 5 * 60 * K, len(L) * 2 * 64 * K), (109, 130, 106))
    for r, ng in enumerate(L):
        y = m.cua_mu(ng)[1]
        for b in range(1, 7):
            for j, h in enumerate(m.HANG):
                H, x_ = mieng(ng, b, h); T = np.array(m.ot(ng, 'dung', h, 0)); F = T.copy(); F[x_] = 0; F[H[..., 3] > 0] = H[H[..., 3] > 0]; x = m.cua_mu(ng)[0][h]; G = H.copy(); G[x_] = (255, 0, 255, 255)
                for t, a in enumerate((G, F)): a = Image.fromarray(a).crop((x + 2, y, x + 62, y + 64)).resize((60 * K, 64 * K), 0); W.paste(a, (((b - 1) * 5 + j) * 60 * K, (r * 2 + t) * 64 * K), a)
    W.save(ra)


# ---- hình món đồ trong túi (AI bỏ người, chỉ để lại món đồ; 16 món một lần gọi) ----
ICON = {'ao': 'Each picture shows a small person wearing an outfit. Turn each picture into an inventory item icon of that outfit alone: remove the head, the hair, the face, the neck, the hands and the bare skin, keep only the clothes or armour, standing upright by itself as if on an invisible stand, seen from the front, with an empty dark neck opening. Same colours, same pattern, same shoulder pieces, same belt and same skirt or trousers as in the picture. Centered, filling the picture, crisp clean pixel art with a thin dark outline, plain empty background, no person, no weapon, no text, no loose dots.',
        'mu': 'Each picture shows the head of a small person wearing a headwear. Turn each picture into an inventory item icon of that headwear alone: remove the person, the face, the hair and the clothes, keep only the headwear (hat, helmet, crown, hairpin, headband, flower or ribbon), complete and larger, about 48 pixels wide, seen from the front diagonal. Same shape, same colours and same materials as in the picture. Centered, crisp clean pixel art with a thin dark outline, plain empty background, no head, no hair, no text, no loose dots.'}
def icon(loai, seed=1, luong=4, chi=None):
    import cuoi_ngua_ai as ai; from thay_ao import cho_job; from concurrent.futures import ThreadPoolExecutor
    L = [(ng, b) for ng in HET for b in range(1, 7)]; r0 = f'{m.D}icon_{loai}_{seed}/'; os.makedirs(r0, exist_ok=True)
    def mot(k):
        r = f'{r0}{k}/'; os.makedirs(r, exist_ok=True)
        if os.path.exists(f'{r}ve_{len(L[k * 16:k * 16 + 16]) - 1}.png'): return f'{loai} {k} có rồi'
        V = []
        for i, (ng, b) in enumerate(L[k * 16:k * 16 + 16]):
            if loai == 'ao': x, y = m.cot(ng, ('dung', 'south-west', 0)), m.Y; a = m.mau_ao(ng, b).crop((x, y, x + 64, y + 64))
            else: X, y = m.cua_mu(ng); a = dr.hinh(ng, b).crop((X['south-west'], y, X['south-west'] + 64, y + 64)); q = np.array(a); q[m.CO(ng) + 6 - y:] = 0; a = Image.fromarray(q)
            a.save(f'{r}goc_{i}.png'); V.append(ai.tai_len(f'{r}goc_{i}.png'))
        s = ai.mcp('edit_image', dict(image_urls=V, description=ICON[loai], width=64, height=64, seed=int(seed), no_background=True)); j = cho_job(s)
        if not j: return f'{loai} {k} HỎNG {s[:300]}'
        open(r + 'job.txt', 'w').write(j); ai.cho_xong(j, r + 've_{}.png', len(V)); return f'{loai} {k} xong'
    with ThreadPoolExecutor(int(luong)) as ex:
        for x in ex.map(mot, [int(c) for c in chi.split(',')] if chi else range((len(L) + 15) // 16)): print(x, flush=True)


def soi_icon(ra, loai, ks, seed=1, K=2):
    W = Image.new('RGB', (16 * 62 * int(K), len(ks.split(',')) * 128 * int(K)), (64, 58, 52)); K = int(K)
    for r, k in enumerate(ks.split(',')):
        for i in range(16):
            for t, n in enumerate(('goc', 've')):
                p = f'{m.D}icon_{loai}_{seed}/{k}/{n}_{i}.png'
                if os.path.exists(p): a = Image.open(p).convert('RGBA').resize((64 * K, 64 * K), 0); W.paste(a, (i * 62 * K, (r * 2 + t) * 64 * K), a)
    W.save(ra)


def icon_goc(seed=1):      # hình 20 áo gốc và các mũ gốc (người nào vốn có mũ, trâm)
    import cuoi_ngua_ai as ai; from thay_ao import cho_job; from concurrent.futures import ThreadPoolExecutor
    V = [('ao', ng) for ng in HET] + [('mu', ng) for ng in HET if (khac(o_goc(ng, 'dung', 'south-west', 0), np.array(m.ot(ng, 'dung', 'south-west', 0))) > 24).sum() >= 8]; L = [[v for v in V if v[0] == t][i:i + 16] for t in ('ao', 'mu') for i in (0, 16)]; r0 = f'{m.D}icon_goc_{seed}/'; os.makedirs(r0, exist_ok=True)
    def mot(k):
        U = []
        for t, ng in L[k]:
            if t == 'ao': x, y = m.cot(ng, ('dung', 'south-west', 0)), m.Y; a = Image.fromarray(np.array(m.ot(ng, 'dung', 'south-west', 0))).crop((x, y, x + 64, y + 64))
            else: X, y = m.cua_mu(ng); a = np.array(Image.fromarray(o_goc(ng, 'dung', 'south-west', 0)).crop((X['south-west'], y, X['south-west'] + 64, y + 64))); a[m.CO(ng) + 6 - y:] = 0; a = Image.fromarray(a)
            a.save(f'{r0}{t}_{ng}_goc.png'); U.append(ai.tai_len(f'{r0}{t}_{ng}_goc.png'))
        j = cho_job(ai.mcp('edit_image', dict(image_urls=U, description=ICON[L[k][0][0]], width=64, height=64, seed=int(seed), no_background=True))); ai.cho_xong(j, r0 + f'{k}_{{}}.png', len(U))
        for i, (t, ng) in enumerate(L[k]): os.replace(f'{r0}{k}_{i}.png', f'{r0}{t}_{ng}.png')
        return f'gốc {k} {len(U)} xong'
    with ThreadPoolExecutor(4) as ex:
        for x in ex.map(mot, [k for k in range(4) if L[k]]): print(x, flush=True)
def soi_icon_goc(ra, seed=1, K=2):
    r0 = f'{m.D}icon_goc_{seed}/'; W = Image.new('RGB', (20 * 62 * K, 256 * K), (64, 58, 52))
    for i, ng in enumerate(HET):
        for j, (t, d) in enumerate((('ao', '_goc'), ('ao', ''), ('mu', '_goc'), ('mu', ''))):
            if os.path.exists(f'{r0}{t}_{ng}{d}.png'): a = Image.open(f'{r0}{t}_{ng}{d}.png').convert('RGBA').resize((64 * K, 64 * K), 0); W.paste(a, (i * 62 * K, j * 64 * K), a)
    W.save(ra)


# ---- đóng gói ----
RA = 'trang_bi/'; BO = ('dung', 'di', 'chay')
def tran_o(ng, bo, h, c): return np.array(m.ot(ng, bo, h, c))
def doi_dau(ng):      # đầu từng khung lệch bao nhiêu so với khung đứng yên cùng hướng: {(bo, h, c): (dx, dy)}
    f = f'{m.D}{ng}/doi_dau.pkl'; dau = os.path.getmtime(f'{m.D}{ng}/tran.png')
    if os.path.exists(f):
        d, t = pickle.load(open(f, 'rb'))
        if t == dau: return d
    c = m.CO(ng); R = {}
    for h in HANG:
        T = tran_o(ng, 'dung', h, 0).astype(int); t0 = int(np.nonzero((T[..., 3] > 0).any(1))[0][0]); ys, xs = np.nonzero(T[..., 3] > 0); s = (ys >= t0) & (ys < c - 2); tx = np.median(xs[s & (ys > t0 + 8)]); s &= np.abs(xs - tx) <= 22; ys, xs = ys[s], xs[s]; v = T[ys, xs, :3]
        for bo in BO:
            for q in range(16):
                F = tran_o(ng, bo, h, q).astype(int); t1 = int(np.nonzero((F[..., 3] > 0).any(1))[0][0]); best = (9e9,)
                for dy in range(t1 - t0 - 9, t1 - t0 + 10):
                    for dx in range(-13, 14):
                        w = F[np.clip(ys + dy, 0, O - 1), np.clip(xs + dx, 0, O - 1)]; e = np.where(w[:, 3] > 0, np.minimum(np.abs(w[:, :3] - v).sum(1), 160), 200).mean() + .15 * (abs(dx) + abs(dy)); best = min(best, (e, dx, dy))
                R[bo, h, q] = best[1:]
    pickle.dump((R, dau), open(f, 'wb')); return R
def roll(a, dx, dy): return np.roll(np.roll(a, dy, 0), dx, 1)
def sx(D, h): return -int(D['doi'][h][0])      # trả về đúng chỗ đứng ngang của tấm đang dùng trong game, để ra đòn không nhảy chỗ


def mu_khung(ng, b):      # {(bo, h, c): (hình 144, chỗ giấu)} của mũ bậc b; b = 0: mũ gốc
    N, V, D = cp.nap(ng); doi = doi_dau(ng); c0 = m.CO(ng); R = {}; yy = np.mgrid[:O, :O][0]
    for h in HANG:
        j = cp.HUONG.index(h); gx, gy = D['goc_vk'][h]
        if b:
            H, X = mieng(ng, b, h); S0 = tran_o(ng, 'dung', h, 0)[..., 3] > 0; giu = nd.binary_dilation(S0 & ~X, K3)
        for bo in BO:
            for c in range(16):
                T = tran_o(ng, bo, h, c); m_ = T[..., 3] > 0
                if b:
                    dx, dy = doi[bo, h, c]; P = roll(H, dx, dy); x = roll(X, dx, dy) & m_
                    if X.sum() >= 25:      # mũ giấu cả búi, đuôi tóc: phần tóc bay ra ngoài bóng đứng yên, dính vào chỗ giấu, cũng giấu
                        q = m_ & ~roll(giu, dx, dy) & (P[..., 3] == 0) & (yy < c0 + dy - 4); l, _ = nd.label(q | x, K3); x |= q & np.isin(l, np.unique(l[x & (l > 0)]))
                    con = m_ & ~x | (P[..., 3] > 0); l, n = nd.label(con, K3); z = np.bincount(l.ravel())
                    for i, o in enumerate(nd.find_objects(l), 1):      # mẩu tóc rời ra lơ lửng
                        if z[i] < 60 and o[0].stop < c0 + dy and not (P[..., 3] > 0)[l == i].any(): x |= (l == i) & m_
                else:
                    G = o_goc(ng, bo, h, c); k = khac(G, T) > 24; l, _ = nd.label(k, K3); k &= np.isin(l, np.unique(l[k & (yy < c0 - 4)])); k = nho(k, 3); P = np.zeros((O, O, 4), np.uint8); z = k & (G[..., 3] > 0); P[z] = G[z]; x = k & (G[..., 3] == 0) & m_
                R[bo, h, c] = P, x & (P[..., 3] == 0)      # vũ khí là lớp riêng (xuat_vk), mũ chỉ lo phần đầu
    return R


def khoi(a):      # bản đồ khối 16 nấc mỗi trục, đủ mịn cho hình pixel mà tệp nhỏ
    import di_cheo; n = np.array(di_cheo.khoi_hinh(Image.fromarray(a))).astype(float); q = np.round(n[..., :2] / 17) * 17; n[..., :2] = q; xy = q / 127.5 - 1; n[..., 2] = np.sqrt(np.clip(1 - (xy ** 2).sum(-1), 0, 1)) * 127.5 + 127.5; n[a[..., 3] == 0] = (128, 128, 255); return n.astype(np.uint8)
def bot_mau(A):      # về 255 màu + trong suốt
    so = lambda x: x[:, 0].astype(np.uint32) << 16 | x[:, 1].astype(np.uint32) << 8 | x[:, 2]; m_ = A[..., 3] > 0; v = A[m_][:, :3]
    if len(np.unique(so(v))) > 255: v = np.array(Image.fromarray(v.reshape(1, -1, 3)).quantize(255, method=Image.MAXCOVERAGE, kmeans=3, dither=0).convert('RGB'))[0]
    u, inv = np.unique(so(v), return_inverse=True); i = np.zeros(A.shape[:2], np.uint8); i[m_] = inv.ravel() + 1; pal = np.zeros((256, 3), np.uint8); pal[1:len(u) + 1] = np.stack([u >> 16, u >> 8 & 255, u & 255], 1); im = Image.fromarray(i, 'P'); im.putpalette(pal.tobytes()); return im
def khoi_bang(K):      # bản đồ khối 16 x 16 hướng nghiêng: đúng 256 màu, số 0 (không bao giờ xảy ra) để cho nền
    i = (K[..., 0] // 17 * 16 + K[..., 1] // 17).astype(np.uint8); nen = (K[..., 0] == 128); i[nen] = 0; x, y = np.mgrid[:16, :16].reshape(2, -1) * 17.; z = np.sqrt(np.clip(1 - (x / 127.5 - 1) ** 2 - (y / 127.5 - 1) ** 2, 0, 1)) * 127.5 + 127.5; pal = np.stack([x, y, z], 1).astype(np.uint8); pal[0] = (128, 128, 255); im = Image.fromarray(i, 'P'); im.putpalette(pal.tobytes()); return im
def ghi(im, p, **k): os.makedirs(os.path.dirname(p), exist_ok=True); im.save(p, optimize=True, **k)


def ao_lot(ng):      # tháo giáp: bộ vải trơn bậc 1 nhuộm về màu vải mộc trắng (tay, mặt, tóc giữ nguyên vì chỗ ấy sáu bộ giống hệt nhau)
    L = [np.array(Image.open(f'{m.D}{ng}/ao_{b}.png').convert('RGBA')).astype(int) for b in range(1, 7)]; A = L[0].copy(); m_ = A[..., 3] > 0; vai = m_ & (sum((np.abs(A - x).max(-1) > 14) for x in L[1:]) >= 3); vai &= (np.mgrid[:15 * O, :1][0] % O) > m.CO(ng) - 8; vai = nd.binary_closing(vai, K3) & m_ & (sum((np.abs(A - x).max(-1) > 14) for x in L[1:]) >= 1)
    y = A[..., :3] @ np.array([.3, .59, .11]); v = y[vai]; lo, hi = np.percentile(v, 4), np.percentile(v, 96); t = np.clip((y - lo) / max(hi - lo, 1), 0, 1) ** .8; R = np.array([(74, 62, 66), (142, 128, 122), (205, 194, 180), (240, 233, 218)], float); i = np.clip((t * 3).astype(int), 0, 2); f = t * 3 - i; f = np.round(f * 2) / 2; C = R[i] * (1 - f[..., None]) + R[i + 1] * f[..., None]; A[vai, :3] = C[vai].round(); return A.astype(np.uint8)
def xuat(ng):      # viết trang_bi/<người>/: ao_0..6.png + _khoi, mu_0..6.png (hình / khối / chỗ giấu xếp chồng), trả về số liệu cho Godot
    N, V, D = cp.nap(ng); out = {'mu': {}}; T0 = m.tran_(ng); AO = {}
    T0 = np.array(T0); sach = [np.array(Image.open(f'{m.D}{ng}/ao_{b}.png').convert('RGBA')) for b in (1, 2, 4)]; dau = (np.mgrid[:15 * O, :1][0] % O < m.CO(ng) - 8) & (sach[0] == sach[1]).all(-1) & (sach[0] == sach[2]).all(-1); T0[dau] = sach[0][dau]      # đầu trần lấy bản đã lọc mẩu trang sức cũ
    for b in range(8):
        A = T0 if b == 0 else ao_lot(ng) if b == 7 else np.array(Image.open(f'{m.D}{ng}/ao_{b}.png').convert('RGBA')); W = np.zeros_like(A); Kh = np.full((15 * O, 16 * O, 3), (128, 128, 255), np.uint8)
        for r, (bo, h) in enumerate(cp.HANG):
            for c in range(8 if bo == 'chay' else 16): s = np.s_[r * O:r * O + O, c * O:c * O + O]; W[s] = roll(A[s], sx(D, h), 0); Kh[s] = khoi(W[s])
        AO[b] = W; ghi(bot_mau(W), f'{RA}{ng}/ao_{b}.png', transparency=0); ghi(khoi_bang(Kh), f'{RA}{ng}/ao_{b}_khoi.png')
    for b in range(7):
        R = mu_khung(ng, b); co = sum(int((P[..., 3] > 0).sum() + x.sum()) for P, x in R.values()) / 240
        if co < 8: continue
        hop = np.zeros((O, O), bool); L = {}
        for r, (bo, h) in enumerate(cp.HANG):
            for c in range(8 if bo == 'chay' else 16): P, x = (roll(a, sx(D, h), 0) for a in R[bo, h, c]); L[r, c] = P, x; hop |= (P[..., 3] > 0) | x
        ys, xs = np.nonzero(hop); y0, y1, x0, x1 = int(ys.min()), int(ys.max()) + 1, int(xs.min()), int(xs.max()) + 1; w, hh = x1 - x0, y1 - y0; co_x = any(x.any() for _, x in L.values()); W = np.zeros((15 * hh * (3 if co_x else 2), 16 * w, 4), np.uint8)
        for (r, c), (P, x) in L.items():
            F = AO[0][r * O:r * O + O, c * O:c * O + O].copy(); F[x] = 0; z = P[..., 3] > 0; F[z] = P[z]; k = np.dstack([khoi(F), np.where(z, 255, 0).astype(np.uint8)]); k[~z] = 0
            for t, a in enumerate((P, k) + ((np.dstack([np.full((O, O, 3), 255, np.uint8), np.where(x, 255, 0).astype(np.uint8)]) * (x[..., None]),) if co_x else ())): W[(t * 15 + r) * hh:(t * 15 + r) * hh + hh, c * w:c * w + w] = a[y0:y1, x0:x1]
        ghi(Image.fromarray(W), f'{RA}{ng}/mu_{b}.png'); out['mu'][b] = [x0, y0, w, hh]
    json.dump(out, open(f'{m.D}{ng}/xuat.json', 'w')); return ng, out
def xuat_vk(ng):      # vũ khí đeo lưng: vk_<bậc>.png (5 hướng, hàng trên hình, hàng dưới khối), chỗ đặt từng khung, và vun.png = mẩu vụn phải giấu của từng cặp áo x vũ khí
    import vu_khi_bac as vb
    N, _, D = cp.nap(ng); V = [vb.tam_deo(ng, b) for b in range(7)]; tr = [[int(V[b][O:, j * O:j * O + O, 3].any()) for j in range(5)] for b in (0, 1)]; L = [[np.maximum(v[:O, j * O:j * O + O], v[O:, j * O:j * O + O]) for j in range(5)] for v in V]
    hop = np.any([a[..., 3] > 0 for v in L for a in v], 0); ys, xs = np.nonzero(hop); x0, y0, x1, y1 = int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1; w, hh = x1 - x0, y1 - y0
    for b in range(7):
        W = np.zeros((2 * hh, 5 * w, 4), np.uint8)
        for j, a in enumerate(L[b]): k = np.dstack([khoi(a), a[..., 3]]); k[a[..., 3] == 0] = 0; W[:hh, j * w:j * w + w] = a[y0:y1, x0:x1]; W[hh:, j * w:j * w + w] = k[y0:y1, x0:x1]
        ghi(Image.fromarray(W), f'{RA}{ng}/vk_{b}.png')
    cho = [[(lambda q, g: (q[0] - g[0] + sx(D, h), q[1] - g[1]))(D['khung'][bo][h]['lung'][c], D['goc_vk'][h]) for c in range(8 if bo == 'chay' else 16)] for bo, h in cp.HANG]
    AO = [np.array(Image.open(f'{RA}{ng}/ao_{a}.png').convert('RGBA'))[..., 3] > 0 for a in range(8)]; vun = [[] for _ in range(56)]; tran = 0
    for r, (bo, h) in enumerate(cp.HANG):
        j = cp.HUONG.index(h); man, giau = D.get('man', {}).get(h, 8), D.get('giau', {}).get(h, 0)
        for c, (dx, dy) in enumerate(cho[r]):
            for b in range(7):
                m0 = L[b][j][..., 3] > 0; S = np.zeros((O, O), bool); q = np.argwhere(m0) + (dy, dx); t = ((q >= 0) & (q < O)).all(1); tran = max(tran, int((~t).sum())); S[q[t, 0], q[t, 1]] = True
                for a in range(8):
                    B = AO[a][r * O:r * O + O, c * O:c * O + O]; T, n, loai = (S & ~B, man, 255) if not tr[b > 0][j] else (B & ~S, giau, 254)
                    if not n or not T.any(): continue
                    l, _ = nd.label(T, K3); z = np.bincount(l.ravel()); z[0] = 9999; vun[a * 7 + b] += [(r * 16 + c, x, y, loai) for y, x in np.argwhere(z[l] < n)]
    W = np.zeros((56, max(map(len, vun)) + 1, 4), np.uint8)
    for i, v in enumerate(vun):
        if v: W[i, :len(v)] = v
    ghi(Image.fromarray(W), f'{RA}{ng}/vun.png'); json.dump(dict(o=[x0, y0, w, hh], tr=tr, cho=cho), open(f'{m.D}{ng}/xuat_vk.json', 'w')); return ng, [x0, y0, w, hh], tr, 'tràn ô', tran, 'vụn', W.shape[1]
def xuat_vk_het(s, n=8):
    from multiprocessing import Pool
    with Pool(int(n)) as p:
        for x in p.imap_unordered(xuat_vk, m.ds(s)): print(*x, flush=True)
def xuat_het(s, n=5):
    from multiprocessing import Pool
    with Pool(int(n)) as p:
        for x in p.imap_unordered(xuat, m.ds(s)): print(*x, flush=True)


def bang_bt(ng):      # trang_bi/<người>/bieu_tuong.png: 7 cột x 2 hàng ô 64 (giáp 0..6, mũ 0..6), món nằm giữa ô
    W = Image.new('RGBA', (7 * 64, 128)); i = HET.index(ng); to = []
    for r, t in enumerate(('ao', 'mu')):
        for b in range(7):
            k = i * 6 + b - 1; p = f'{m.D}icon_goc_1/{t}_{ng}.png' if b == 0 else f'{m.D}icon_{t}_1/{k // 16}/ve_{k % 16}.png'
            if not os.path.exists(p): continue
            a = np.array(Image.open(p).convert('RGBA')); a[a[..., 3] < 128] = 0; a[a[..., 3] > 0, 3] = 255
            if (ng, t, b) == ('kim_kiem', 'mu', 6): a[40:] = 0; z = (a[..., :3].min(-1) > 150) & (np.mgrid[:64, :64][0] > 30); a[z] = 0      # vòng khăn choàng lọt vào hình cây trâm
            l, n = nd.label(a[..., 3] > 0, K3); z = np.bincount(l.ravel()); z[0] = 0; a[z[l] < 5] = 0
            q = Image.fromarray(a).crop(Image.fromarray(a).getbbox()); to.append(max(q.size)); W.paste(q, (b * 64 + 32 - q.width // 2, r * 64 + 32 - q.height // 2), q)
    ghi(W, f'{RA}{ng}/bieu_tuong.png'); return to
def rut_cheo(a, to=52):      # biểu tượng trong ô túi: cây dài thì bỏ bớt một khúc giữa cán (chỗ hai mép khớp màu nhất), không thu nhỏ hình
    a = np.array(Image.fromarray(a).crop(Image.fromarray(a).getbbox())); H, W = a.shape[:2]; n = max(H, W) - to
    if n <= 0: return a
    yy, xx = np.mgrid[:H, :W]; t = xx - yy; m_ = a[..., 3] > 0; tot = (9e9,)
    for t0 in range(int(t[m_].min()) + 2 * n + 6, int(t[m_].max()) - 6):      # giữ t >= t0, kéo phần t < t0 - 2n lên n nấc
        A, B, c = {}, {}, int((m_ & (t < t0) & (t >= t0 - 2 * n)).sum())
        for y, x in np.argwhere(m_ & (t >= t0) & (t < t0 + 2)): A[int(x + y), int(t[y, x] - t0)] = a[y, x, :3].astype(int)
        for y, x in np.argwhere(m_ & (t >= t0 - 2 * n) & (t < t0 - 2 * n + 2)): B[int(x + y), int(t[y, x] - t0 + 2 * n)] = a[y, x, :3].astype(int)
        e = sum(np.abs(A[k] - B[k]).sum() if k in A and k in B else 500 for k in set(A) | set(B)) + 25 * c; tot = min(tot, (e, t0))
    t0 = tot[1]; b = np.zeros((H + n, W + n, 4), np.uint8); z = m_ & (t >= t0); b[yy[z] + n, xx[z]] = a[z]; z = m_ & (t < t0 - 2 * n); b[yy[z], xx[z] + n] = a[z]; return np.array(Image.fromarray(b).crop(Image.fromarray(b).getbbox()))
def bang_vk(ng):      # bieu_tuong_vk.png: 7 ô 64, cây nào cũng nằm chéo, đầu ở góc phải trên
    import vu_khi_bac as vb
    W = Image.new('RGBA', (7 * 64, 64)); nguoc = {Image.Transpose.FLIP_TOP_BOTTOM: 1, Image.Transpose.FLIP_LEFT_RIGHT: 1, Image.Transpose.ROTATE_180: 1}; to = []
    for b in range(7): a = Image.fromarray(vb.cay(ng, b)); a = a.transpose(vb.QUAY[ng]) if ng in vb.QUAY else a; a = np.array(a); a = a if 'tieu' in ng else rut_cheo(a); q = Image.fromarray(a); q = q.crop(q.getbbox()); to.append(q.size); W.paste(q, (b * 64 + 32 - q.width // 2, 32 - q.height // 2), q)
    ghi(W, f'{RA}{ng}/bieu_tuong_vk.png'); return ng, to
import re
def nhap(p, loai):      # tệp .import: 'image' = chỉ nạp vào bộ nhớ thường để ghép; 'texture' = như mọi hình khác
    if os.path.exists(p + '.import') and f'importer="{loai}"' in open(p + '.import', encoding='utf8').read(): return
    if os.path.exists(p + '.import'): os.remove(p + '.import')      # đang để sai kiểu nhập
    if loai == 'texture': from cuoi_ngua_game import imp; imp(p); return
    open(p + '.import', 'w', encoding='utf8', newline='\n').write(f'[remap]\n\nimporter="image"\ntype="Image"\n\n[deps]\n\nsource_file="res://{p}"\n\n[params]\n')
TEN_KIEU = {('kim_kiem_nam', 3): 'Giáp vảy choàng đỏ'}      # kiểu trùng tên với loại giáp
def du_lieu():      # biểu tượng, tệp .import, bảng số cho Godot
    R = ['extends RefCounted', '## Máy tự viết (tools/do_vao_game.py du_lieu), đừng sửa tay. mu: bậc -> [x, y, rộng, cao] của ô mũ trong ô 144; kieu: tên kiểu áo bậc 1..6; kvk, tvk: tên kiểu, lời tả vũ khí bậc 1..6;', '## o_vk: [x, y, rộng, cao] của ô vũ khí; truoc: 5 hướng, 1 = đeo trước lưng (nhìn từ sau); cho: từng hàng, từng khung lệch (x, y) so với chỗ đứng yên.', '', 'const NGUOI := {']
    for ng in HET:
        import vu_khi_dang as vd, vu_khi_loi as vl; js = lambda x: json.dumps(x, ensure_ascii=False)
        bang_bt(ng); bang_vk(ng); K = json.load(open(f'{m.D}{ng}/xuat_vk.json')); X = json.load(open(f'{m.D}{ng}/xuat.json'))['mu']; R.append(f'\t"{ng}": {{"truyen": "{dr.TA[ng][1]}", "kieu": {json.dumps([TEN_KIEU.get((ng, i + 1), t) for i, t in enumerate(dr.TA[ng][2])], ensure_ascii=False)},')
        R.append(f'\t\t"kvk": {js([x for x, _ in vd.TK[ng][1]])},'); R.append(f'\t\t"tvk": {js(vl.KE[ng])},'); R.append(f'\t\t"o_vk": {K["o"]}, "truoc": {K["tr"]}, "cho": {js([[v for q in r for v in q] for r in K["cho"]])},')
        R.append('\t\t"mu": {' + ', '.join(f'{k}: {v}' for k, v in X.items()) + '}},')
        for f in sorted(os.listdir(RA + ng)):
            if f.endswith('.png'): nhap(f'{RA}{ng}/{f}', 'image' if re.match(r'(ao|mu|vk)_\d|vun', f) else 'texture')
    open(RA + 'du_lieu.gd', 'w', encoding='utf8', newline='\n').write('\n'.join(R + ['}', '']))


def mac_thu(ng, ao, mu, vk=0):      # ghép áo + mũ + vũ khí từ thư mục trang_bi/ đúng như game làm: tấm 15 x 16 ô
    W = np.array(Image.open(f'{RA}{ng}/ao_{ao}.png').convert('RGBA')); X = json.load(open(f'{m.D}{ng}/xuat.json'))['mu'].get(str(mu))
    if mu is None or X is None: return deo_thu(ng, W, ao, vk)
    x0, y0, w, hh = X; M = np.array(Image.open(f'{RA}{ng}/mu_{mu}.png').convert('RGBA')); co_x = M.shape[0] == 45 * hh
    for r in range(15):
        for c in range(16):
            F = W[r * O + y0:r * O + y0 + hh, c * O + x0:c * O + x0 + w]; o = lambda t: M[(t * 15 + r) * hh:(t * 15 + r) * hh + hh, c * w:c * w + w]
            if co_x: F[o(2)[..., 3] > 0] = 0
            z = o(0)[..., 3] > 0; F[z] = o(0)[z]
    return deo_thu(ng, W, ao, vk)
def deo_thu(ng, W, ao, vk):
    K = json.load(open(f'{m.D}{ng}/xuat_vk.json')); x0, y0, w, h = K['o']; V = np.array(Image.open(f'{RA}{ng}/vk_{vk}.png').convert('RGBA')); U = np.array(Image.open(f'{RA}{ng}/vun.png').convert('RGBA'))[ao * 7 + vk].astype(int); U = U[U[:, 3] > 0]; T = np.zeros_like(W); S = T.copy()
    for a in U: (W if a[3] == 254 else S)[a[0] // 16 * O + a[2], a[0] % 16 * O + a[1]] = 0 if a[3] == 254 else 1
    for tr in (0, 1):
        for r, j in enumerate([4, 0, 2, 4, 0, 2, 4, 0, 2, 1, 3, 1, 3, 1, 3]):
            if K['tr'][vk > 0][j] != tr: continue
            for c, (dx, dy) in enumerate(K['cho'][r]):
                f = np.zeros((O + 200, O + 200, 4), np.uint8); f[100 + y0 + dy:100 + y0 + dy + h, 100 + x0 + dx:100 + x0 + dx + w] = V[:h, j * w:j * w + w]; f = f[100:100 + O, 100:100 + O]; z = f[..., 3] > 0; T[r * O:r * O + O, c * O:c * O + O][z] = f[z]
        if tr == 0: T[S.any(-1)] = 0; z = W[..., 3] > 0; T[z] = W[z]
    return T
def soi_goi(ra, ng, cap, cot='0:0,1:0,2:0,9:0,12:0,3:3,4:3,5:3,10:3,13:3,6:1,6:5,7:1,7:5,8:1,8:5,11:1,11:5,14:1,14:5', K=2):      # cap: áo:mũ,áo:mũ… ; cot: hàng:khung
    K = int(K); C = [tuple(map(int, c.split(':'))) for c in cot.split(',')]; L = [tuple(None if x == '-' else int(x) for x in c.split(':')) for c in cap.split(',')]; T = Image.new('RGB', (len(C) * 66 * K, len(L) * 96 * K), (109, 130, 106))
    for i, (a, b) in enumerate(L):
        W = mac_thu(ng, a, b)
        for j, (r, c) in enumerate(C): f = Image.fromarray(W[r * O + 16:r * O + 112, c * O + 39:c * O + 105]).resize((66 * K, 96 * K), 0); T.paste(f, (j * 66 * K, i * 96 * K), f)
    T.save(ra)


if __name__ == '__main__': globals()[sys.argv[1]](*sys.argv[2:])
