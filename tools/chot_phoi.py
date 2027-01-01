"""Chốt phôi người: mỗi nhân vật một phôi tay không chung một khuôn, tách riêng vũ khí đeo lưng (mỗi hướng đúng một hình) và ghi điểm gắn từng khung. Không vẽ gì mới, không tốn lượt.
   python tools/chot_phoi.py lam [tên,...]        -> gen_ai/trang_bi/phoi_chuan/<tên>.png (người), <tên>_vk.png (vũ khí), <tên>.json (điểm gắn)
   python tools/chot_phoi.py soat [tên,...]       ghép người + vũ khí theo điểm gắn rồi so với tấm đang dùng trong game
   python tools/chot_phoi.py moc <tên> <ra.png>   bảng 240 khung có chấm điểm đầu, điểm lưng để soát bằng mắt
Khuôn chung: ô 144x144, chân ở (72, 104), 15 hàng theo HANG, 16 khung mỗi hàng. Quy tắc: docs/phoi_nguoi.md"""
import json, os, sys; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image
from scipy import ndimage as nd
from soat_phoi import HANG, TEN, o, tam, K3
RA = 'gen_ai/trang_bi/phoi_chuan/'; O = 144; CX, CY = 72, 104; HUONG = ['south', 'south-west', 'west', 'north-west', 'north']
import re; CO = {k: float(v) for k, v in re.findall(r'"(\w+)":\s*([\d.]+)', re.search(r'const CO_NGUOI.*?\{(.*?)\}', open('nhan_vat/nhan_vat.gd', encoding='utf8').read(), re.S).group(1))}
NANG = {('hoa_dai_dao', 'north-west'): 5, ('hoa_dai_dao', 'north'): 2, ('hoa_dai_dao', 'west'): 1, ('tho_riu', 'north-west'): 3, ('tho_riu', 'north'): 2, ('kim_kiem_nam', 'north-west'): 1}      # tấm trong game nhấc chân lên bấy nhiêu điểm vì vũ khí thò thấp hơn chân: hạ xuống cho đứng cùng một mặt đất

NHAY = {('thuy_quat', 'chay', 'north')}      # hai khung 1 và 7 quạt nhảy khỏi lưng trong tấm cũ; những hàng khác vũ khí lệch là đi theo người, giữ nguyên


def khuon(a, dx=0, dy=0): W = np.zeros((O, O, 4), np.uint8); s = (O - a.shape[0]) // 2; W[s:O - s, s:O - s] = a; return np.roll(np.roll(W, dy, 0), dx, 1)      # ô nào cũng có chân ở giữa ô + 32 nên chỉ cần thêm viền


def doi(t, P, h):      # chân đứng yên lệch tâm ô bao nhiêu thì dời cả hướng đó về bấy nhiêu, để quay người không nhảy chỗ
    a = o(P, HANG.index(('dung', h)), 0)[..., 3] > 0; ys, xs = np.nonzero(a); f = xs[ys >= ys.max() - 5]; g = xs[ys >= (ys.min() + ys.max()) / 2]; return -int(round(((f.min() + f.max()) / 2 + np.median(g) - a.shape[0] + 1) / 2)), NANG.get((t, h), 0)


def vong(): return json.load(open(RA + 'vong_chay.json', encoding='utf8')) if os.path.exists(RA + 'vong_chay.json') else {}


def lop(p, g): return (g[..., 3] > 0) & ((p[..., 3] == 0) | (np.abs(p[..., :3].astype(int) - g[..., :3]).sum(-1) > 24))


def sach(p, n_=12):      # bỏ đốm lạ dưới 12 điểm nằm rời khỏi người (vũ khí: dưới 8)
    lb, n = nd.label(p[..., 3] > 0, K3); c = np.bincount(lb.ravel()); q = p.copy(); q[(c[lb] < n_) & (lb > 0)] = 0; return q


def khop(k, g, k0, g0, R=10, tam_=(0, 0)):      # dời (k0, g0) bao nhiêu thì trùng (k, g)
    yy, xx = np.nonzero(k); b = (9., 0, 0)
    for dy in range(-R, R + 1):
        for dx in range(-R, R + 1):
            y, x = yy - dy - tam_[1], xx - dx - tam_[0]; z = (y >= 0) & (x >= 0) & (y < O) & (x < O); q = z.copy(); q[z] = k0[y[z], x[z]]
            if q.sum() < .3 * len(yy): continue
            e = np.abs(g[yy[q], xx[q], :3].astype(int) - g0[y[q], x[q], :3]).sum(-1) > 24; s = 1 - (q.sum() - e.sum()) / len(yy) + .0005 * (abs(dx) + abs(dy))
            if s < b[0]: b = (s, dx + tam_[0], dy + tam_[1])
    return b


def vu_khi(F):      # F: [(phôi, tấm game)] của mọi khung cùng hướng -> (hình phía sau thân, hình phía trước thân, chỗ đặt từng khung)
    L = [(lop(p, g), g) for p, g in F]; c0 = int(np.argmax([k.sum() for k, _ in L])); k0, g0 = L[c0]; cho = []; cu = (0, 0)
    tk = np.argwhere(k0).mean(0)
    for k, g in L: t_ = np.round(np.argwhere(k).mean(0) - tk).astype(int); e, dx, dy = min(khop(k, g, k0, g0, 5, (int(t_[1]), int(t_[0]))), khop(k, g, k0, g0, 3)); cho.append((dx, dy, round(e, 3)))
    S = np.zeros((O, O, 4), np.uint8); hien = np.zeros((O, O), int); che = np.zeros((O, O), int); mau = np.zeros((O, O, 3)); 
    for (k, g), (p, _), (dx, dy, _) in zip(L, F, cho):
        sh = lambda a: np.roll(np.roll(a, -dy, 0), -dx, 1); K, G, P = sh(k), sh(g), sh(p[..., 3] > 0); hien += K; che += P & ~K; new = K & (S[..., 3] == 0); S[new] = G[new]
    tren = np.zeros((O, O), int)
    for (k, g), (p, _), (dx, dy, _) in zip(L, F, cho): sh = lambda a: np.roll(np.roll(a, -dy, 0), -dx, 1); tren += sh(k & (p[..., 3] > 0))
    truoc = (S[..., 3] > 0) & (tren > che); it = (S[..., 3] > 0) & (hien < 3) & (che == 0); return S, truoc, it, cho


def dau_mau(t, h):      # mẫu đầu của hình đứng yên + mốc (giữa đầu, cằm) trong ô khuôn
    from doi_mu import mat, MOC_TAY, giua_dau, xoay, o80
    q = np.array(o80(xoay(t, h))); f = lambda h_: MOC_TAY.get((t, h_)) or mat(np.array(o80(xoay(t, h_))), h_); cam = f('south')[3]
    if h in ('south', 'south-west', 'west'): m = f(h); cam = m[3]
    return q, cam, giua_dau(q, cam)


def do_dau(t, h, Fs):      # Fs: các ô phôi cùng hướng -> [(x, y cằm)] theo khung, dò theo màu phần đầu
    q, cam, gx = dau_mau(t, h); ra = None
    for lat in ((False, True) if h[:5] == 'north' else (False,)):
        a = q[:, ::-1] if lat else q; g_ = 79 - gx if lat else gx; ys, xs = np.nonzero(a[..., 3] > 0); s = (ys >= cam - 20) & (ys <= cam + 1); ys, xs = ys[s], xs[s]; c = a[ys, xs, :3].astype(int); L = []; e = 0; cu = None
        for F in Fs:
            b = (9e9,); X = range(CX - 40 - 20, CX - 40 + 21) if cu is None else range(cu[0] - 6, cu[0] + 7); Y = range(CY - 80 - 10, CY - 80 + 13) if cu is None else range(cu[1] - 6, cu[1] + 7)
            for dy in Y:
                for dx in X:
                    y, x = ys + dy, xs + dx; z = (y >= 0) & (y < O) & (x >= 0) & (x < O); v = np.full(len(ys), 260.); w = F[y[z], x[z]]; v[z] = np.where(w[:, 3] > 0, np.minimum(np.abs(w[:, :3].astype(int) - c[z]).sum(1), 220), 260); s_ = v.mean() + (.4 * (abs(dx - cu[0]) + abs(dy - cu[1])) if cu else 0)
                    if s_ < b[0]: b = (s_, dx, dy)
            cu = b[1:]; e += b[0]; L.append((round(float(g_ + cu[0]), 1), int(cam + cu[1]), round(b[0])))
        if ra is None or e < ra[0]: ra = (e, L)
    return ra[1]


def diem_le(a, TL=30, TD=22):      # chấm sáng lẻ một điểm dính ở viền người, viền vũ khí: đưa về màu tối nhất kề bên, trơ trọi quá thì bỏ. Sửa thẳng vào a, trả số điểm
    tot = 0; K8 = [(y, x) for y in (-1, 0, 1) for x in (-1, 0, 1) if y or x]
    for _ in range(3):
        m = a[..., 3] > 0; M = np.pad(m, 1); q = np.pad(lab(a[..., :3].astype(float)), ((1, 1), (1, 1), (0, 0))); A = np.pad(a, ((1, 1), (1, 1), (0, 0))); H, W = m.shape; ys, xs = np.nonzero(m & ~nd.binary_erosion(m, K3)); c = q[ys + 1, xs + 1]
        B = np.stack([q[ys + 1 + y, xs + 1 + x] for y, x in K8], 1); Z = np.stack([M[ys + 1 + y, xs + 1 + x] for y, x in K8], 1); C = np.stack([A[ys + 1 + y, xs + 1 + x] for y, x in K8], 1); g = ((np.linalg.norm(B - c[:, None], axis=-1) < TD) & Z).any(1); sang = np.where(Z, B[..., 0], -1).max(1); L = ~g & (c[:, 0] - sang > TL) & Z.any(1)
        if not L.any(): break
        k = np.where(Z[L], B[L][..., 0], 999).argmin(1); v = C[L][np.arange(L.sum()), k]; v[Z[L].sum(1) <= 2] = 0; a[ys[L], xs[L]] = v; tot += int(L.sum())
    return tot


def rut(a, n):      # cán chéo 45 độ nhìn nghiêng thì ngắn lại: bỏ n nấc giữa cán, kéo phần đuôi lên
    if not n: return a
    yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]; k = yy - xx; b = a.copy(); b[k > 22] = 0; z = (k > 22 + 2 * n) & (a[..., 3] > 0); b[yy[z] - n, xx[z] + n] = a[z]; return b


def lab(c):
    c = c / 255.; c = np.where(c > .04045, ((c + .055) / 1.055) ** 2.4, c / 12.92); x = c @ np.array([[.4124, .3576, .1805], [.2126, .7152, .0722], [.0193, .1192, .9505]]).T / np.array([.9505, 1, 1.089]); f = np.where(x > .008856, np.cbrt(x), 7.787 * x + 16 / 116)
    return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)


def mau_la(N, T=16):      # điểm có màu không hề có trên hình đứng yên của chính người đó (chân xanh, tay cam...): đưa về màu gần nhất của họ
    from scipy.spatial import cKDTree
    M = np.unique(np.concatenate([(lambda p: p[p[..., 3] > 0][:, :3])(N[r * O:r * O + O, :O]) for r, (b, _) in enumerate(HANG) if b == 'dung']), axis=0); m = N[..., 3] > 0; c = N[m][:, :3]; u, i = np.unique(c, axis=0, return_inverse=True); d, k = cKDTree(lab(M.astype(float))).query(lab(u.astype(float))); v = np.where((d > T)[:, None], M[k], u); N[..., :3][m] = v[i.ravel()]; return int((d > T)[i.ravel()].sum())


def vk_nguyen(t):      # tấm vũ khí nguyên cây (tools/vu_khi_deo.py cat) đặt đúng chỗ đeo theo vu_khi/dat.json: mỗi hướng một hình liền, nằm hẳn sau thân hoặc hẳn trước thân
    V = np.zeros((2 * O, 5 * O, 4), np.uint8)
    for j, h in enumerate(HUONG):
        k, lat, x, y, tr, ngan, cat = json.load(open(RA + 'vu_khi/dat.json', encoding='utf8'))[t][h]; a = rut(np.array(Image.open(f'{RA}vu_khi/{t}_{k}.png')), ngan); a = a[:, ::-1] if lat else a; W = np.zeros((O + 80, O + 80, 4), np.uint8); W[40 + y:140 + y, 40 + x:120 + x] = a; W[:, :40 + cat] = 0; V[tr * O:tr * O + O, j * O:j * O + O] = W[40:40 + O, 40:40 + O]      # cat: hướng ngang thì đầu dưới khuất hẳn sau người, không thò mẩu ra trước chân
    return V


def va_khung(t, N):      # vài khung hỏng thấy bằng mắt, vá bằng chính khung lành bên cạnh của người đó
    f = lambda b, h, c: N[HANG.index((b, h)) * O:HANG.index((b, h)) * O + O, c * O:c * O + O]
    if t == 'kim_kiem':      # đi, nhìn chéo sau: chân trái khung 3, 11 vụn thành chấm, lấy chân khung kế
        for c in (3, 11):
            a, b = f('di', 'north-west', c), f('di', 'north-west', c + 1); toi = a[95, 66].copy(); a[95:101, 64:72] = 0; a[97:100, 64:72] = b[97:100, 60:68]; a[96, 65:71] = b[97, 63:69]; a[95, 64:72] = toi; a[96:101, 71] = toi; a[96, 64] = toi; a[97, 72] = toi
    if t == 'kim_giao_nu':      # đi ngang: ngù trắng sau gáy lúc có lúc không (đứng yên không hề có), lấy gáy khung lành
        for c in (0, 1, 2, 3, 9, 10, 11, 12):
            a = f('di', 'west', c); L = []
            for k in (5, 6, 7, 8, 13, 14, 15):
                for dx in (-1, 0, 1):
                    for dy in (-2, -1, 0, 1, 2): w = np.roll(np.roll(f('di', 'west', k), dy, 0), dx, 1); L.append((np.abs(a[34:58, 58:80].astype(int) - w[34:58, 58:80]).sum(), k, dx, dy))
            _, k, dx, dy = min(L); a[36:58, 78:98] = np.roll(np.roll(f('di', 'west', k), dy, 0), dx, 1)[36:58, 78:98]


# phi tiêu nhìn ngang: áp ngoài lưng, tâm trục = điểm đầu + (dx, dy); (đứng và đi, chạy)
TIEU_NGANG = {'hoa_tieu4_nam': ((8, 8), (12, 8)), 'hoa_tieu4': ((13, 3), (12, 3))}


def tieu_ngang(t, D):
    from vu_khi_deo import TIEU
    if t == 'hoa_tieu4_nam': D['khung']['chay']['west']['dau'][1] = list(D['khung']['chay']['west']['dau'][9])      # khung 1 dò đầu lệch 5 điểm
    k, lat, x, y, *_ = json.load(open(RA + 'vu_khi/dat.json', encoding='utf8'))[t]['west']; D['goc_vk']['west'] = [x + TIEU[t][2][0], y + TIEU[t][2][1]]; D['giau'] = {'west': 40}; D['man'] = {'south': 13, 'south-west': 24}
    for bo in ('dung', 'di', 'chay'): K = D['khung'][bo]['west']; dx, dy = TIEU_NGANG[t][bo == 'chay']; m = round(float(np.median([q[0] for q in K['dau']]))); K['lung'] = [[m + dx, q[1] + dy] for q in K['dau']]


def dat1(t):
    N = tam(f'{RA}{t}.png').copy(); va_khung(t, N); n = mau_la(N), diem_le(N); Image.fromarray(N).save(f'{RA}{t}.png'); V = vk_nguyen(t); v = diem_le(V); D = json.load(open(f'{RA}{t}.json', encoding='utf8')); tieu_ngang(t, D) if t in TIEU_NGANG else 0; D['lop'] = {h: 'trước thân' if V[O:, j * O:j * O + O, 3].any() else 'sau thân' for j, h in enumerate(HUONG)}; Image.fromarray(V).save(f'{RA}{t}_vk.png'); json.dump(D, open(f'{RA}{t}.json', 'w', encoding='utf8'), ensure_ascii=False)
    return f'{t} màu lạ {n[0]} | chấm lẻ trên người {n[1]} | trên vũ khí {v}'


def dat_vk(chon=None):      # chỉ thay tấm vũ khí, vá khung hỏng, chuốt màu lạ và chấm lẻ; giữ nguyên điểm gắn
    from concurrent.futures import ProcessPoolExecutor
    L = chon.split(',') if chon else TEN
    if len(L) == 1: return print(dat1(L[0]), flush=True)
    with ProcessPoolExecutor(5) as ex:
        for x in ex.map(dat1, L): print(x, flush=True)


def lam1(t):
    os.makedirs(RA, exist_ok=True); P, G = tam(f'gen_ai/trang_bi/phoi/{t}_di.png'), tam(f'nhan_vat/{t}_di_chuyen_8h.png'); N = np.zeros((15 * O, 16 * O, 4), np.uint8); D = {'co': CO.get(t, 1.0), 'o': O, 'chan': [CX, CY], 'lop': {}, 'khung': {}}; bao = []; nhay = []
    for j, h in enumerate(HUONG):
        R = [r for r in range(15) if HANG[r][1] == h]; d = doi(t, P, h); V_ = vong().get(t, {}).get(h, range(16)); F = [(sach(khuon(o(P, r, k), *d)), khuon(o(G, r, k), *d)) for r in R for k in (V_ if HANG[r][0] == 'chay' else range(16))]; D.setdefault('doi', {})[h] = d
        for i, (p, _) in enumerate(F): r, c = R[i // 16], i % 16; N[r * O:r * O + O, c * O:c * O + O] = p
        S, truoc, it, cho = vu_khi(F); S[it] = 0; S = sach(S, 8); H = do_dau(t, h, [p for p, _ in F])
        # điểm lưng = tâm khối vũ khí
        ys, xs = np.nonzero(S[..., 3] > 0); mx, my = float(np.round(xs.mean())), float(np.round(ys.mean())); D.setdefault('goc_vk', {})[h] = [int(mx), int(my)]
        for b in range(len(R)):
            K = cho[b * 16:b * 16 + 16]; bo = HANG[R[b]][0]; q = np.array([k[:2] for k in K]); m = np.array([np.median(q[[(c + i) % 16 for i in range(-3, 4)]], 0) for c in range(16)]); nh = (np.abs(q - m).max(1) > 4) & ((t, bo, h) in NHAY); K = [(*(m[c].astype(int).tolist() if nh[c] else K[c][:2]), K[c][2]) for c in range(16)]; nhay += [f'{bo} {h} {c}' for c in np.nonzero(nh)[0]]; D['khung'].setdefault(bo, {})[h] = dict(dau=[[x, y] for x, y, _ in H[b * 16:b * 16 + 16]], lung=[[int(mx) + x, int(my) + y] for x, y, _ in K]); bao.append(f'{bo} {h}: vk lệch {max(k[2] for k in K):.2f}, đầu lệch {max(x[2] for x in H[b * 16:b * 16 + 16])}')
    Image.fromarray(N).save(f'{RA}{t}.png'); json.dump(D, open(f'{RA}{t}.json', 'w', encoding='utf8'), ensure_ascii=False); dat_vk(t); return t, bao, nhay


def lam(chon=None):
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(5) as ex:
        for t, b, n in ex.map(lam1, chon.split(',') if chon else TEN): print(t, '| vk', max(float(x.split('lệch ')[1].split(',')[0]) for x in b), '| đầu', max(int(x.split('đầu lệch ')[1]) for x in b), '|', '; '.join(x for x in b if float(x.split('lệch ')[1].split(',')[0]) > .06), 'vũ khí nhảy lẻ đã giữ yên: ' + ', '.join(n) if n else '', flush=True)


def ghep(N, V, D, bo, h, c, vk=True):      # người + vũ khí theo điểm gắn
    r = HANG.index((bo, h)); j = HUONG.index(h); p = N[r * O:r * O + O, c * O:c * O + O]; gx, gy = D['goc_vk'][h]; x, y = D['khung'][bo][h]['lung'][c]; sh = lambda a: np.roll(np.roll(a, y - gy, 0), x - gx, 1); W = np.zeros((O, O, 4), np.uint8)
    if vk:      # mẩu vũ khí dưới 8 điểm lọt qua kẽ tay, kẽ tóc nhìn như chấm bẩn: giấu đi
        if h in D.get('giau', {}):      # mẩu dải tóc bị vũ khí che cụt, ló ra rời khỏi người: giấu
            p = p.copy(); T = sh(V[O:, j * O:j * O + O]); lb, n = nd.label((p[..., 3] > 0) & (T[..., 3] == 0), K3); p[(np.bincount(lb.ravel())[lb] < D['giau'][h]) & (lb > 0)] = 0
        S = sh(V[:O, j * O:j * O + O]); lb, n = nd.label((S[..., 3] > 0) & (p[..., 3] == 0), K3); S[(np.bincount(lb.ravel())[lb] < D.get('man', {}).get(h, 8)) & (lb > 0)] = 0
    for a in ((S, p, sh(V[O:, j * O:j * O + O])) if vk else (p,)): m = a[..., 3] > 0; W[m] = a[m]
    return W


def nap(t): return tam(f'{RA}{t}.png'), tam(f'{RA}{t}_vk.png'), json.load(open(f'{RA}{t}.json', encoding='utf8'))


def soat1(t):
    N, V, D = nap(t); G = tam(f'nhan_vat/{t}_di_chuyen_8h.png'); xau = []; tot = 0; Q = vong().get(t, {})
    for r, (bo, h) in enumerate(HANG):
        for c in range(16):
            w, g = ghep(N, V, D, bo, h, c), khuon(o(G, r, Q[h][c] if bo == 'chay' and h in Q else c), *D['doi'][h]); e = int((((w[..., 3] > 0) != (g[..., 3] > 0)) | ((w[..., 3] > 0) & (g[..., 3] > 0) & (np.abs(w[..., :3].astype(int) - g[..., :3]).sum(-1) > 24))).sum()); tot += e
            if e > 25: xau.append((e, f'{bo} {h} {c}'))
    return t, tot / 240, sorted(xau, reverse=True)[:6], len(xau)


def soat(chon=None):
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(5) as ex:
        for t, e, x, n in ex.map(soat1, chon.split(',') if chon else TEN): print(f'{t:16} trung bình {e:5.1f} điểm khác mỗi khung | {n} khung khác trên 25 điểm', x, flush=True)


def moc(t, ra, vk=1):
    N, V, D = nap(t); w, h_ = 76, 96; W = Image.new('RGB', (16 * w, 15 * h_), (64, 78, 60))
    for r, (bo, h) in enumerate(HANG):
        for c in range(16):
            a = ghep(N, V, D, bo, h, c, bool(int(vk))).copy(); K = D['khung'][bo][h]
            for (x, y), m in ((K['dau'][c], (255, 0, 255, 255)), (K['lung'][c], (0, 255, 255, 255))): x, y = int(round(x)), int(y); a[y, max(0, x - 3):x + 4] = m; a[y - 3:y + 4, x] = m
            a = Image.fromarray(a).crop((CX - w // 2, CY + 6 - h_, CX + w // 2, CY + 6)); W.paste(a, (c * w, r * h_), a)
    W.save(ra)


def cham1(t):      # chấm bộ đã chốt theo docs/phoi_nguoi.md: quy tắc 4, 5, 6, 8
    N, V, D = nap(t); L = []; A = lambda bo, h, c: N[HANG.index((bo, h)) * O:(HANG.index((bo, h)) + 1) * O, c * O:c * O + O]
    if ((N[..., 3] > 0) & (N[..., 3] < 255)).any() or ((V[..., 3] > 0) & (V[..., 3] < 255)).any(): L.append('có điểm mờ')
    for bo, h in HANG:
        S0 = [A('dung', h, c)[..., 3] > 0 for c in (0, 8)]
        for c in range(16):
            w = ghep(N, V, D, bo, h, c); m = A(bo, h, c)[..., 3] > 0; e = w[..., 3] > 0
            if m.sum() < 300: L.append(f'{bo} {h} {c} trống')
            if e[0].any() or e[-1].any() or e[:, 0].any() or e[:, -1].any(): L.append(f'{bo} {h} {c} chạm mép')
            if nd.label(m, K3)[1] > 1 and (np.bincount(nd.label(m, K3)[0].ravel())[1:] < 12).any(): L.append(f'{bo} {h} {c} có đốm')
            if bo == 'dung' and c == 0:
                ys, xs = np.nonzero(m); f = xs[ys >= ys.max() - 5]; x, y = (f.min() + f.max() + 1) / 2 - CX, ys.max() - CY
                if abs(x) > 2.5 or abs(y) > 1: L.append(f'đứng {h}: chân lệch ngang {x:+.1f}, dọc {y:+d}')
    return t, L


def cham(chon=None):
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(5) as ex:
        for t, L in ex.map(cham1, chon.split(',') if chon else TEN): print(f'{t:16}', 'ĐẠT' if not L else L, flush=True)


NEN = (64, 78, 60); TAM = [('south', 0), ('south-west', 0), ('west', 0), ('north-west', 0), ('north', 0), ('north-west', 1), ('west', 1), ('south-west', 1)]      # 8 hướng, số 1 là lật ngang


def hien(B, t, bo, h, lat, c, vk, w, hh, K=2):      # một ô đúng cỡ trong game (CO_NGUOI), mặt đất cách đáy ô 8 điểm
    N, V, D = B[t]; z = D['co']; a = Image.fromarray(ghep(N, V, D, bo, h, c, vk)); a = a.transpose(0) if lat else a
    if z != 1: a = a.resize((round(O * K * z) * 4, round(O * K * z) * 4), 0).resize((round(O * K * z), round(O * K * z)), Image.BOX); a.putalpha(a.getchannel('A').point(lambda v: 255 if v > 127 else 0))
    else: a = a.resize((O * K, O * K), 0)
    R = Image.new('RGBA', (w * K, hh * K)); R.paste(a, (w * K // 2 - round(CX * K * z), (hh - 8) * K - round(CY * K * z))); return R


def anh(K=2):      # 20 người x 5 hướng, tay không
    from PIL import ImageDraw; from xem_phoi import f, NHAN
    B = {t: nap(t) for t in TEN}; w, h = 80, 98; W = Image.new('RGB', (10 * w * K, 2 * (5 * h * K + 40)), NEN); d = ImageDraw.Draw(W)
    for i, t in enumerate(TEN):
        x, y = i % 10 * w * K, i // 10 * (5 * h * K + 40); d.text((x + w * K // 2, y + 18), NHAN[t], font=f(18), fill='white', anchor='mm')
        for j, (hg, _) in enumerate(TAM[:5]): im = hien(B, t, 'dung', hg, 0, 0, False, w, h, K); W.paste(im, (x, y + 34 + j * h * K), im)
    W.save('gen_ai/trang_bi/minh_hoa/phoi_chuan_20_nguoi.png'); print(W.size)


def canh(a):      # một đoạn ảnh động
    from PIL import ImageDraw; from xem_phoi import f, NHAN
    (ten, bo, hg, lat, vk, C, ms), K = a; B = {t: nap(t) for t in TEN}; w, h = 116, 106; R = []
    for c in C:
        W = Image.new('RGB', (5 * w * K, 4 * (h * K + 8) + 34), NEN); d = ImageDraw.Draw(W); d.text((10, 4), ten, font=f(20), fill=(255, 214, 120))
        for i, t in enumerate(TEN): im = hien(B, t, bo, hg, lat, c, bool(vk), w, h, K); x, y = i % 5 * w * K, 34 + i // 5 * (h * K + 8); W.paste(im, (x, y + 8), im); d.text((x + 8, y + 2), NHAN[t], font=f(17), fill='white')
        R.append((W.quantize(255, method=Image.MAXCOVERAGE, kmeans=1, dither=0), ms))      # đủ 255 màu, không thì ảnh động tự sinh chấm lạ
    return R


def gif(K=2):      # đứng quay 8 hướng, đi, chạy, rồi đeo vũ khí lên lưng và chạy tiếp
    from concurrent.futures import ProcessPoolExecutor
    KB = [('Đứng, tay không', 'dung', x, y, 0, range(0, 16, 4), 110) for x, y in TAM] + [('Đi, tay không', 'di', *TAM[i], 0, range(0, 16, 2), 90) for i in (0, 2, 4)] + [('Chạy, tay không', 'chay', *TAM[i], 0, range(16), 40) for i in (0, 1, 2, 3, 4)] + [('Đeo vũ khí của mình', 'chay', *TAM[i], 1, range(16), 40) for i in (0, 2, 4, 6)] + [('Đeo vũ khí của mình', 'dung', *TAM[i], 1, range(0, 16, 4), 110) for i in (0, 1, 2, 3, 4)]
    with ProcessPoolExecutor(5) as ex: R = [x for y in ex.map(canh, [(k, K) for k in KB]) for x in y]
    R[0][0].save('gen_ai/trang_bi/minh_hoa/phoi_chuan_20_nguoi.gif', save_all=True, append_images=[x for x, _ in R[1:]], duration=[m for _, m in R], loop=0); print(len(R), sum(m for _, m in R) / 1000, 'giây')


if __name__ == '__main__': globals()[sys.argv[1]](*sys.argv[2:])
