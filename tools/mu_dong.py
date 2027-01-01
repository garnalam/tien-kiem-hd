"""Sáu mũ kiếm nam (bộ đã duyệt 29/12) đội lên phôi khi đứng, đi, chạy; lụa và ngù bay.
   PIXELLAB_KHOA=3 python tools/mu_dong.py clip [tên,...]   AI vẽ lụa bay: 12 khung lặp liền, 1 lượt mỗi hướng -> gen_ai/trang_bi/mu/dong/<tên>/<dua|bay>_<hướng>/00..12.png"""
import os, sys; sys.path.insert(0, 'tools')
import mu_dep as m; from mu_dep import *
Q = 'gen_ai/trang_bi/mu/dong/'; H5 = ('south', 'south-west', 'west', 'north-west', 'north')
MEM = {'tramA_2': 'the two crimson red silk ribbons tied at his hair', 'ngach3_2': 'the two long black silk ribbon tails with crimson red ends of his forehead band', 'khoi3_1': 'the long crimson red horse hair plume on top of his helmet',
       'phong3_1': 'the two long cobalt blue silk ribbons with gold edges tied at his hair', 'anh4_1': 'the two crimson red silk ribbons tied under his black hood', 'tien3_1': 'the two very long broad crimson red silk ribbons with gold borders tied at his hair'}
YEN = ' Everything else is frozen like a statue: the head, the face, the hair, the headwear, the arms, the legs, the robe and the body do not move at all. The moving part keeps the same length, width and colour in every frame. Seamless loop, clean crisp pixel art, no particles, no wind lines.'
KIEU = {'dua': 'A light breeze: {} sway softly, a slow smooth ripple travels from the root to the tips.', 'bay': 'He runs fast into the wind: {} stream backward behind him and flutter in smooth waves from the root to the tips.'}


def so(kieu, h): return next((i for i, x in enumerate(MAU) if x[0] == ('chay' if kieu == 'bay' else 'dung') and x[1] == h), next(i for i, x in enumerate(MAU) if x[0] == 'dung' and x[1] == h))
def goc96(h): return CUA[h][0] - 8, 8      # góc ô 96x96 trong ô 144


def clip(ten=''):
    import cuoi_ngua_ai as ai; from thay_ao import cho_job; from concurrent.futures import ThreadPoolExecutor
    def mot(a):
        t, k, h = a; d = f'{Q}{t}/{k}_{h}'
        if os.path.exists(d + '/12.png'): return
        os.makedirs(d, exist_ok=True); x, y = goc96(h); p = f'{Q}{t}/vao_{k}_{h}.png'; lap(t, so(k, h)).crop((x, y, x + 96, y + 96)).save(p); u = ai.tai_len(p)
        r = ai.mcp('animate_image_pixminimax', dict(description=KIEU[k].format(MEM[t]) + YEN, frame_count=12, first_frame_url=u, last_frame_url=u, direction=h, view='low top-down', subject_description='a young warrior with long silver white hair, white and navy robe and golden shoulder armour, wearing ' + MEM[t].replace('the ', '', 1), initial_pose='standing still' if k == 'dua' else 'running', seed=40))
        j = cho_job(r)
        if not j: print(a, r[:300], flush=True); return
        open(d + '/job.txt', 'w').write(j); ai.cho_xong(j, d + '/{:02d}.png', 13); print(*a, 'xong', flush=True)
    with ThreadPoolExecutor(15) as ex: list(ex.map(mot, [(t, k, h) for t in (ten.split(',') if ten else MEM) for k in KIEU for h in H5]))


# ---- tách lớp: phần cứng (mũ, chỗ tóc lộ ra khi bỏ vương miện cũ) và phần mềm (lụa, ngù)
import json; import numpy as np; from functools import lru_cache; from scipy import ndimage as nd
import mu_tru as T
K3 = np.ones((3, 3)); K1 = nd.generate_binary_structure(2, 1); ST = {h: i for i, h in enumerate(H5)}
KH = {'dung': 'dung', 'di': 'di', 'chay': 'chay'}; HG = {'dung': H['dung'], 'di': {'north': 3, 'south': 4, 'west': 5, 'south-west': 11, 'north-west': 12}, 'chay': H['chay']}
def loc(b, n, k=K3): lb, c = nd.label(b, k); z = np.bincount(lb.ravel()); z[0] = 0; return z[lb] >= n
@lru_cache(None)
def phoi(): return np.array(Image.open(PHOI).convert('RGBA'))
def o_(bo, h, c): r = HG[bo][h]; return phoi()[r * O:r * O + O, c * O:c * O + O]
def kenh(q): return [q[..., i].astype(int) for i in range(4)]
DEN = np.array([(74, 69, 80), (63, 58, 74), (52, 46, 63), (75, 69, 89), (56, 51, 74), (37, 32, 47), (61, 57, 86)]); VIEN = np.array([(21, 18, 31), (26, 22, 43), (30, 25, 46), (23, 18, 39)])
def gan_mau(q, M_, n): return (np.abs(q[..., None, :3].astype(int) - M_).max(-1).min(-1) <= n) & (q[..., 3] > 128)
def mem_(q, t, k='dua', h=None):      # điểm thuộc lụa / ngù trong một hình (theo màu riêng của món đó)
    r, g, b, a = kenh(q); co = a > 128; do = co & (r - g > 38) & (b >= g - 6) & (r > 1.75 * g) & (r > 60)
    if t == 'phong3_1':
        lam = loc(co & (b - r > 62) & (b > 105) & (b - g > 45), 6); vang = co & (r > b + 25); m = lam | (nd.binary_dilation(lam, K3) & vang); m |= nd.binary_dilation(m, K3) & co & (r + g + b < 170); return loc(m, 20)
    if t == 'ngach3_2':
        yy, xx = np.mgrid[:q.shape[0], :q.shape[1]]; toi = co & (r + g + b < 285) & ((b <= 82) | (b - r < 30)); toi &= ~((r > b + 8) & ~do)      # lụa đen: mọi màu tối trừ viền tóc tím và viền vàng
        if h is None: vung = yy > 0
        elif k == 'dua': G = o_('dung', h, 0); vung = (G[..., 3] == 0) | (np.abs(q[..., :3].astype(int) - G[..., :3]).max(-1) > 34); vung &= yy < 90
        elif h == 'north': vung = (yy > 47) & (yy < 80)
        else: vung = (yy < 79) & (xx > 72) & (yy > 40) & ((yy < 65) | (xx > 80))
        m = (toi | do) & vung; m |= nd.binary_closing(np.pad(m, 4), K3)[4:-4, 4:-4] & co & (r + g + b < 330); lb, n = nd.label(m, K3); kd = np.bincount(lb[do & vung], minlength=n + 1) >= 4; kd &= np.bincount(lb.ravel(), minlength=n + 1) >= 18; kd[0] = False; return kd[lb]
    m = loc(do, 20); m |= nd.binary_closing(np.pad(m, 4), K3, 2)[4:-4, 4:-4] & co
    return m


# ---- đầu mỗi khung lệch bao nhiêu so với hình đứng yên khung 0 của cùng hướng
MATH = {'south': (22, 56, 10, 54), 'south-west': (12, 48, 10, 54), 'west': (10, 42, 10, 54), 'north-west': (12, 46, 8, 46), 'north': (22, 58, 8, 44)}
@lru_cache(None)
def mau_dau(h):
    g = o_('dung', h, 0)[8:88, CUA[h][0]:CUA[h][0] + 80]; x0, x1, y0, y1 = MATH[h]; b = np.zeros((80, 80), bool); b[y0:y1, x0:x1] = True; b &= g[..., 3] > 128; r, _, bb, _ = kenh(g); w = np.where(r >= bb + 12, 3., 1.) * b; ys, xs = np.nonzero(b); return g[ys, xs, :3].astype(int), ys + 8, xs + CUA[h][0], w[ys, xs]
def khop(q, c, ys, xs, w, tam=(0, 0), R=9):      # dời mẫu bao nhiêu thì trùng hình q
    tot = (9e9, 0, 0); n, m_ = q.shape[:2]
    for dx in range(tam[0] - R, tam[0] + R + 1):
        for dy in range(tam[1] - R, tam[1] + R + 1):
            x, y = xs + dx, ys + dy; z = (x >= 0) & (x < m_) & (y >= 0) & (y < n); e = np.full(len(xs), 330.); a = q[y[z], x[z]]; e[z] = np.where(a[:, 3] > 128, np.minimum(np.abs(a[:, :3].astype(int) - c[z]).sum(1), 300), 330); tot = min(tot, (float((e * w).sum() / w.sum()) + .3 * (abs(dx) + abs(dy)), dx, dy))
    return tot
def do_1(a): bo, h = a; R = [khop(o_(bo, h, c), *mau_dau(h)) for c in range(16)]; return bo + ' ' + h, [[x[1], x[2]] for x in R], round(max(x[0] for x in R))
def do_dau():
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(5) as ex: R = list(ex.map(do_1, [(b, h) for b in HG for h in H5]))
    for k, v, e in R: print(f'{k:16} khớp lệch {e:3}', ' '.join(f'{x},{y}' for x, y in v))
    json.dump({k: v for k, v, e in R}, open(Q + 'dau.json', 'w'))
@lru_cache(None)
def ds_dau(): return json.load(open(Q + 'dau.json'))
def dau(bo, h, c): return ds_dau()[bo + ' ' + h][c]


GOC_LUA = {'ngach3_2': {'south': 53, 'south-west': 53, 'west': 53, 'north-west': 50, 'north': 52}, 'tien3_1': dict.fromkeys(H5, 34), 'phong3_1': dict.fromkeys(H5, 38)}      # lụa bắt đầu từ hàng nào, trên đó là phần cứng
DAY = {'ngach3_2': 57, 'tien3_1': 56}
KHOI = ('khoi3_1', 'anh4_1')      # hai chiếc trùm kín đầu: phải giấu cả đuôi tóc cũ
def dich(a, dx, dy):
    R = np.zeros_like(a); n, m_ = a.shape[:2]; ys, xs = np.nonzero(a[..., 3] > 0) if a.ndim == 3 else np.nonzero(a); y, x = ys + dy, xs + dx; z = (y >= 0) & (y < n) & (x >= 0) & (x < m_); R[y[z], x[z]] = a[ys[z], xs[z]]; return R
def tam144(t, k, h, c): x, y = goc96(h); W = np.zeros((O, O, 4), np.uint8); W[y:y + 96, x:x + 96] = np.array(Image.open(f'{Q}{t}/{k}_{h}/{c:02d}.png').convert('RGBA')); W[W[..., 3] < 128] = 0; W[W[..., 3] > 0, 3] = 255; return W


@lru_cache(None)
def vuong_mien(h):      # vương miện vàng của phôi (hình đứng yên khung 0)
    r, g, b, a = kenh(o_('dung', h, 0)); v = (a > 128) & (r >= b + 22) & (np.mgrid[:O, :O][0] < 46); return loc(v, 8)
@lru_cache(None)
def cung(t, h):      # (hình phần cứng, chỗ phải xoá trên phôi) trong ô 144, đúng chỗ của hình đứng yên khung 0
    L = np.array(lap(t, ST[h])); G = o_('dung', h, 0); a, b = G[..., 3] > 0, L[..., 3] > 0; yy = np.mgrid[:O, :O][0]; me = mem_(L, t, 'dua', h); khac = (a != b) | ((np.abs(L[..., :3].astype(int) - G[..., :3]).max(-1) > 48) & a & b)
    me &= yy >= GOC_LUA.get(t, {}).get(h, 0); r, g, bb, _ = kenh(L); me |= nd.binary_dilation(me, K3) & b & (r + g + bb < 190) & (yy > 40) if t not in KHOI else False
    A = L.copy(); vm = nd.binary_dilation(vuong_mien(h), K3); m = loc(khac & b & ~me, 5) | (vm & b & ~me & (khac | (r >= bb + 14)))
    if t not in KHOI: m &= yy < DAY.get(t, 46)
    if t in KHOI:
        if t == 'anh4_1': m &= yy < {'south': 68, 'south-west': 68, 'west': 70, 'north-west': 68, 'north': 67}[h]
        hinh = T.toc(L) & (L[..., :3].mean(-1) > (125 if t == 'khoi3_1' else 88)); m &= ~(hinh & (yy > 58)); lb, n = nd.label(m, K3); z = np.bincount(lb.ravel()); z[0] = 0; m = lb == z.argmax(); p = np.pad(m, 6); m = nd.binary_fill_holes(nd.binary_closing(p, K3, 2))[6:-6, 6:-6] & b & (~me | m) & ~(hinh & (yy > 58))
        m |= nd.binary_closing(np.pad(m, 4), K3)[4:-4, 4:-4] & b & ~me & ~hinh
    else: m |= nd.binary_closing(np.pad(m, 4), K3)[4:-4, 4:-4] & b & ~me & (yy < 60)
    # phần mũ nằm khuất sau lụa / ngù: lấy ở khung lụa bay đi chỗ khác
    F = [tam144(t, 'dua', h, c) for c in range(12)]; can = me & (yy < 72)
    if t == 'khoi3_1':
        S_ = np.stack([f[..., :3].astype(float) for f in F]); lo = np.stack([(f[..., 3] > 0) & ~mem_(f, t) for f in F]); n = lo.sum(0); S_[~lo] = np.nan
        with np.errstate(all='ignore'): import warnings; warnings.simplefilter('ignore'); md = np.nanmedian(S_, 0)
        r_, b_ = md[..., 0], md[..., 2]; duoc = can & (n >= 2) & ~((b_ >= r_ + 22) & (md.mean(-1) > 100)); A[duoc, :3] = md[duoc].astype(np.uint8); A[duoc, 3] = 255; m |= duoc
        if h in ('north', 'north-west', 'west', 'south-west', 'south'):      # chỗ không khung nào hở: nối màu theo hàng ngang từ hai bên
            p = np.pad(m, 6); trong = nd.binary_fill_holes(nd.binary_closing(p, K3, 5))[6:-6, 6:-6] & ~m & me; ids = nd.distance_transform_edt(~m, sampling=(4, 1), return_indices=True, return_distances=False); A[trong] = A[ids[0][trong], ids[1][trong]]; m |= trong
    A[~m] = 0; return A, (khac & a & ~b & (yy < 62)) | (vm & a & ~b)


CHAY_DUA = {('chay', 'south'): None, ('phong3_1', 'north'): 1}
def kieu_(t, bo, h): return 'dua' if bo != 'chay' or (h == 'south' and t != 'anh4_1') or (t, h) == ('phong3_1', 'north') or (h == 'north-west' and t not in KHOI) else 'bay'
@lru_cache(None)
def mem(t, k, h):      # 12 khung lụa / ngù, dời về đúng chỗ của hình đứng yên khung 0
    A = cung(t, h)[0]; ys, xs = np.nonzero(A[..., 3] > 0); c0 = A[ys, xs, :3].astype(int); r, g, b, _ = kenh(A); w = np.where(~T.toc(A), 3., .3)[ys, xs]; bo, _, c = MAU[so(k, h)]; tam_ = dau(bo, h, c); R = []; LE = []
    for i in range(12):
        f = tam144(t, k, h, i); e, dx, dy = khop(f, c0, ys, xs, w, tuple(tam_), 3 if k == 'dua' else 9); LE.append((dx, dy)); B = dich(f, -dx, -dy); B[~mem_(B, t, k, h)] = 0
        tr = (B[..., 3] > 0) & (A[..., 3] > 0) & (np.abs(B[..., :3].astype(int) - A[..., :3]).max(-1) < 40); B[tr] = 0; bb = loc(B[..., 3] > 0, 12)
        if t in GOC_LUA: lb, n = nd.label(bb, K3); dy_ = nd.maximum(np.mgrid[:O, :O][0], lb, range(n + 1)); bb &= (np.atleast_1d(dy_) >= (52 if t != 'ngach3_2' else 48))[lb]; bb &= ~((np.mgrid[:O, :O][0] < GOC_LUA[t][h] - 1) & (A[..., 3] > 0))
        B[~bb] = 0; R.append(B)
    return R, LE


@lru_cache(None)
def hop(t, h): A = cung(t, h)[0][8:88, CUA[h][0]:CUA[h][0] + 80, 3] > 0; ys, xs = np.nonzero(A); y0 = np.nonzero(A.sum(1) >= 8)[0][0]; return int(xs.min()), int(xs.max()), int(y0 + 2), int(y0 + (19 if t == 'khoi3_1' else 21))
def toc_(q, n=95): r, g, b, a = kenh(q); return (a > 0) & (b >= r + 10) & (b - r < 78) & (q[..., :3].astype(int).mean(-1) > n)
def lan(goc, trong): lb, n = nd.label(trong | goc, K1); k = set(np.unique(lb[goc])) - {0}; return np.isin(lb, list(k)) & trong
@lru_cache(None)
def toc_gay(t, k, h):      # tóc xoã dưới diềm gáy của khôi: lấy từ chính đoạn AI vẽ, 12 khung, dời về chỗ hình đứng yên
    H_ = cung(t, h)[0][..., 3] > 0; yy, xx = np.mgrid[:O, :O]; day = np.nonzero(H_)[0].max(); xg = np.nonzero(H_)[1].mean(); _, LE = mem(t, k, h); R = []
    for i in range(12):
        f = tam144(t, k, h, i); f[mem_(f, t)] = 0; f = dich(f, -LE[i][0], -LE[i][1]); r, g, b, a = kenh(f); vung = (xx > xg + 7) & (yy > day - 12) & (yy < day + 26) & ~H_; tc = toc_(f, 60) & vung; m = lan(nd.binary_dilation(H_, K3, 2) & tc & toc_(f, 110), tc); m = loc(m, 25); B = f.copy(); B[~m] = 0; R.append(B)
    return R
def doi_khoi(t, q, h, dx, dy, k, ki):
    A = cung(t, h)[0][8:88, CUA[h][0]:CUA[h][0] + 80]; T.mu = lambda seed, h_: (A, A); T.HOP = {h: hop(t, h)}; g = q.copy(); q = T.doi(q, h, CUA[h][0] + dx, 8 + dy, np.zeros((112, 112, 4), np.uint8))[0]; H_ = dich(cung(t, h)[0], dx, dy)[..., 3] > 0; yy, xx = np.mgrid[:O, :O]; day = np.nonzero(H_)[0].max(); xg = np.nonzero(H_)[1].mean()
    if h in ('south', 'south-west', 'west'):      # tóc mái trong lòng mũ trùm: trả lại như cũ
        duoi = np.maximum.accumulate(H_, 0) & ~H_ & (g[..., 3] > 0) & (q[..., 3] == 0) & (yy < day + 2); duoi &= (xx < xg + ((22 if h != 'west' else 4) if t == 'anh4_1' else {'south': 14, 'south-west': 6, 'west': -4}[h])); q[duoi] = g[duoi]
    if h == 'south':      # đuôi tóc cũ thò ra ngoài hai vai: bỏ
        du = toc_(q, 45) & ~H_ & (np.abs(xx - xg) >= 13) & (yy > day - 14) & (yy < day + 9); truoc = nd.binary_closing(np.pad((q[..., 3] > 0) & ~du, 4), K3)[4:-4, 4:-4]; q[du] = 0; kin = du & truoc
        if kin.any(): ids = nd.distance_transform_edt(q[..., 3] == 0, return_indices=True, return_distances=False); q[kin] = q[ids[0][kin], ids[1][kin]]
    if t == 'khoi3_1' and h in ('south-west', 'west'):      # tóc gáy cũ dính với đuôi tóc: bỏ hết, thay bằng tóc gáy AI vẽ cho chính chiếc khôi này
        vung = (xx > xg + 7) & (yy > day - 14) & (yy < day + 26) & ~H_; tc = toc_(q, 60) & vung; bo = lan(nd.binary_dilation(H_, K3, 6) & tc & toc_(q, 110), tc); truoc = q[..., 3] > 0; q[bo] = 0; B = dich(toc_gay(t, ki, h)[k % 12], dx, dy); co = (B[..., 3] > 0) & ~H_ & ((q[..., 3] == 0) | (xx > xg + 14)); q[co] = B[co]
        kin = nd.binary_fill_holes(q[..., 3] > 0) & (q[..., 3] == 0); kin &= ~loc(kin, 5, K1)      # chỉ vá lỗ kim; khoảng trống lớn giữa tóc và vạt áo là trời, để nguyên
        if kin.any(): ids = nd.distance_transform_edt(q[..., 3] == 0, return_indices=True, return_distances=False); q[kin] = q[ids[0][kin], ids[1][kin]]
    return q


VAI = np.array([(21, 18, 31), (37, 32, 47), (52, 46, 63), (63, 58, 74), (74, 69, 80)])      # thang màu vải đen của mũ trùm
def khoac(q, h, dx, dy):      # mũ trùm: tóc xoã sau lưng thành vạt khăn đen dài, giữ nguyên nếp bay của tóc
    if h == 'south': return q
    H_ = dich(cung('anh4_1', h)[0], dx, dy)[..., 3] > 0; yy, xx = np.mgrid[:O, :O]; s = q[..., :3].astype(int).mean(-1); day = np.nonzero(H_)[0].max(); giua = np.nonzero(H_)[1].mean(); vung = ~H_ & (yy > day - 10) & (yy < {'north': 86, 'north-west': 83, 'west': 84, 'south-west': 84}[h] + dy)
    if h in ('west', 'south-west'): vung &= xx > giua + (6 if h == 'west' else 10)
    else: vung &= np.abs(xx - giua) < (17 if h == 'north' else 19)
    sang_ = (toc_(q, 100) | ((q[..., 3] > 0) & (s > 212) & (q[..., 2].astype(int) >= q[..., 0]))) & vung; v = lan(nd.binary_dilation(H_, K3, 3) & sang_, sang_); v |= nd.binary_dilation(v, K3) & toc_(q, 55) & vung; v = nd.binary_dilation(v, K1) & toc_(q, 55) & vung | v; v |= nd.binary_fill_holes(v) & (s > 100); q = q.copy(); q[v, :3] = VAI[np.clip(((s[v] - 75) / 135 * 4).round().astype(int), 0, 4)]; return q


def mot(t, bo, h, c, k=None, vk=True):      # một ô 144 hoàn chỉnh: người + mũ + lụa bay + kiếm trên lưng
    import chot_phoi as cp; k = c if k is None else k; q = o_(bo, h, c).copy(); dx, dy = dau(bo, h, c); A, xoa = cung(t, h)
    if t in KHOI:
        q = doi_khoi(t, q, h, dx, dy, k, kieu_(t, bo, h))
        if t == 'anh4_1': q = khoac(q, h, dx, dy)
    else:
        X = dich(xoa, dx, dy); q[X] = 0; B = dich(A, dx, dy); co = B[..., 3] > 0; q[co] = B[co]; vm = nd.binary_dilation(dich(vuong_mien(h), dx, dy), K3, 2) & ~co; r, g, b, a = kenh(q); du = vm & (a > 0) & (r >= b + 14)      # vệt vàng của vương miện cũ còn sót
        if du.any(): tot = (q[..., 3] > 0) & ~du & ~co; ids = nd.distance_transform_edt(~tot, return_indices=True, return_distances=False); q[du] = q[ids[0][du], ids[1][du]]
    S_ = dich(mem(t, kieu_(t, bo, h), h)[0][k % 12], dx, dy); co = S_[..., 3] > 0; q[co] = S_[co]; lb, n = nd.label(q[..., 3] > 0, K3); z = np.bincount(lb.ravel()); z[0] = 0; q[(z[lb] < z.max())] = 0      # mẩu rời khỏi người: bỏ
    if t == 'khoi3_1':      # chân ngù hở chỏm vàng một hai điểm: nối ngù xuống
        for n_ in (1, 2, 3):
            tren = np.zeros_like(co); tren[n_:] = co[:-n_]; H_ = dich(A, dx, dy)[..., 3] > 0; duoi = np.zeros_like(co); duoi[:-(4 - n_)] = H_[4 - n_:]; ho = (q[..., 3] == 0) & tren & duoi; ys, xs = np.nonzero(ho); q[ys, xs] = S_[ys - n_, xs]
    if (t, h) == ('anh4_1', 'south'):      # dải lụa vai phải: tay vung vào trong làm hở, nối lụa vào sát người
        for y in np.nonzero(co.any(1))[0]:
            x = np.nonzero(co[y] & (np.arange(O) > 72))[0]
            if len(x) and 1 <= (g_ := x[0] - 1 - max(np.nonzero(q[y, :x[0], 3])[0], default=-99)) <= 5: q[y, x[0] - g_:x[0]] = q[y, x[0]]
    if not vk: return Image.fromarray(q)
    N, V, D_ = nap_(); N = N.copy(); r_ = cp.HANG.index((bo, h)); N[r_ * O:r_ * O + O, c * O:c * O + O] = q; W = cp.ghep(N, V, D_, bo, h, c); return W if isinstance(W, Image.Image) else Image.fromarray(W)
@lru_cache(None)
def nap_(): import chot_phoi as cp; return cp.nap('kim_kiem_nam')


def soi_lop(ra, K=3):
    W = Image.new('RGB', (10 * 84 * K, 6 * 84 * K), (150, 60, 150))
    for j, t in enumerate(MEM):
        for i, h in enumerate(H5):
            A, x = cung(t, h); A = A.copy(); A[x & (A[..., 3] == 0)] = (0, 255, 0, 255)
            for k, q in enumerate((A, mem(t, kieu_(t, 'chay', h), h)[0][4])): im = Image.fromarray(q).crop((38, 8, 122, 92)).resize((84 * K, 84 * K), 0); W.paste(im, ((i * 2 + k) * 84 * K, j * 84 * K), im)
    W.save(ra)


def bang_khung(ra, t, bo, K=2, vk=False):
    K = int(K); W = Image.new('RGB', (16 * 84 * K, 5 * 100 * K), (110, 130, 105))
    for j, h in enumerate(H5):
        for c in range(16): a = mot(t, bo, h, c, vk=vk).crop((38, 8, 122, 108)).resize((84 * K, 100 * K), 0); W.paste(a, (c * 84 * K, j * 100 * K), a)
    W.save(ra)


TAM8 = ['south', 'south-west', 'west', 'north-west', 'north', 'north-east', 'east', 'south-east']
PHONG = 'C:/Windows/Fonts/segoeuib.ttf'
DI = {'south': (0, 1), 'south-west': (-.707, .707), 'west': (-1, 0), 'north-west': (-.707, -.707), 'north': (0, -1), 'north-east': (.707, -.707), 'east': (1, 0), 'south-east': (.707, .707)}
def kich():      # từng khung: (bộ, hướng, khung người, khung lụa, x, y): đứng, đi một vòng tám hướng, chạy hai vòng
    R = [('dung', 'south', i, i, 0., 0.) for i in range(16)]; x = y = 0.; n = 16
    for bo, so_, moi, v in (('di', 1, 12, 4.6), ('chay', 2, 8, 7.)):
        c = 0
        for _ in range(so_):
            for h in TAM8:
                for _ in range(moi): x += DI[h][0] * v; y += DI[h][1] * v * .8; R.append((bo, h, c % 16, n, x, y)); c += 1; n += 1
    return R
CHO = [(540, 355), (658, 355), (776, 355), (599, 515), (717, 515), (835, 515)]; CAT = (330, 140, 950, 632)      # hai hàng so le để tên không đè đầu người sau
@lru_cache(None)
def nen_():
    from phac_riu_nu_map import nen_map; return nen_map().copy()
def khung_bd(i, K=2):
    from PIL import ImageDraw, ImageFont, ImageOps; import mu_dep as MD
    P = nen_().copy(); bo, h, c, k, x, y = kich()[i]; lat = h in ('north-east', 'east', 'south-east'); hh = h.replace('east', 'west') if lat else h; F = ImageFont.truetype(PHONG, 19); L = []
    for (t, ten, _, _), (gx, gy) in sorted(zip(MD.CHON, CHO), key=lambda z: z[1][1]): L.append((mot(t, bo, hh, c, k), ten, round(gx + x), round(gy + y)))
    B = Image.new('RGBA', P.size); d = ImageDraw.Draw(B); [d.ellipse((a - 34, b - 9, a + 34, b + 9), fill=(20, 24, 40, 95)) for _, _, a, b in L]; P.alpha_composite(B)
    for q, _, a, b in L: q = ImageOps.mirror(q) if lat else q; P.alpha_composite(q.resize((288, 288), 0), (a - 144, b - 208))
    P = P.crop(CAT).convert('RGB'); P = P.resize((P.width * K, P.height * K), 0); d = ImageDraw.Draw(P)
    for _, ten, a, b in L: d.text(((a - CAT[0]) * K, (b + 15 - CAT[1]) * K), ten, font=F, fill=(255, 236, 170), anchor='mm', stroke_width=2, stroke_fill=(30, 22, 30))
    return P
def bang_mau():      # nửa bảng màu cho người và mũ, nửa cho nền: để lụa lam, vàng, đỏ không bị nền lấn mất
    import mu_dep as MD; mau = [np.asarray(mot(t, bo, h, c)) for t, *_ in MD.CHON for bo, h, c in (('dung', 'south', 0), ('chay', 'west', 4), ('di', 'north', 3), ('chay', 'south-west', 6))]; U = np.unique(np.concatenate([a[a[..., 3] > 0][:, :3] for a in mau]), axis=0)
    def gom(X, n): X = np.resize(X, (max(1, len(X) // 64) * 64, 3)).reshape(-1, 64, 3).astype(np.uint8); return Image.fromarray(X).quantize(n, method=0, kmeans=2, dither=0).getpalette()[:n * 3]
    N = np.asarray(nen_().crop(CAT).convert('RGB')).reshape(-1, 3); v = gom(U, 135) + gom(N, 116) + [255, 236, 170, 30, 22, 30, 143, 129, 100, 86, 76, 65]; P = Image.new('P', (1, 1)); P.putpalette(v + v[:3]); return P
def gif_bd(ra):
    from concurrent.futures import ProcessPoolExecutor
    n = len(kich()); pal = bang_mau()
    with ProcessPoolExecutor(5) as ex: R = list(ex.map(khung_bd, range(n), chunksize=6))
    Q_ = [np.asarray(r.quantize(palette=pal, dither=0)).copy() for r in R]
    for q in Q_: q[q == 255] = 0
    F_ = [Q_[0]] + [np.where(b == a, 255, b).astype(np.uint8) for a, b in zip(Q_, Q_[1:])]; I = []      # điểm không đổi thì để trong suốt cho tệp nhẹ
    for f in F_: x = Image.fromarray(f); x.putpalette(pal.getpalette()); I.append(x)
    I[0].save(ra, save_all=True, append_images=I[1:], duration=60, loop=0, optimize=False, transparency=255, disposal=1); print(ra, R[0].size, n, os.path.getsize(ra) // 1024, 'KB')
    g = Image.open(ra); pl = np.array(pal.getpalette(), np.uint8).reshape(-1, 3); sai = 0
    for i in range(0, n, 13): g.seek(i); sai = max(sai, int((np.asarray(g.convert('RGB')) != pl[Q_[i]]).any(-1).sum()))
    print('khung đọc lại lệch', sai, 'điểm, số khung', g.n_frames)


if __name__ == '__main__': globals()[sys.argv[1]](*sys.argv[2:])
