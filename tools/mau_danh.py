"""Lúc ra đòn (J, JJ, JJJ, K, chiêu 1-5) áo mang màu bộ đang mặc: không vẽ gì mới, không tốn lượt.
Học từ các khung đi lại: màu nào của áo môn phái thành màu nào ở bộ mới, rồi tô lại phần áo trong tấm ra đòn. Dáng áo và mũ vẫn là dáng cũ.
   python tools/mau_danh.py lam <người,…|het> [số luồng]   -> trang_bi/<người>/mau.png (bảng màu 7 bộ), ao_combo.png, ao_kn1..5.png (chỗ nào là áo)
   python tools/mau_danh.py soi <ra.png> <người> <bậc,…> [tấm] [K]"""
import sys; sys.path.insert(0, 'tools')
import json, os, re
import numpy as np
from PIL import Image
from scipy import ndimage as nd
from scipy.spatial import cKDTree
import mac_do as m, do_vao_game as dg
Image.MAX_IMAGE_PIXELS = None; O = 144; K3 = np.ones((3, 3)); K4 = m.K4; DIA = nd.iterate_structure(K4, 4); GOC = [(np.cos(a), np.sin(a)) for a in np.arange(0, np.pi, np.pi / 36)]
bin_ = lambda c: (c[..., 0].astype(int) >> 3) << 10 | (c[..., 1].astype(int) >> 3) << 5 | c[..., 2].astype(int) >> 3
LUM = np.array([.3, .59, .11])
KHOA_HET = {'kim_kiem_nam', 'tho_dan_nam', 'tho_dan_nu'}      # vũ khí to, trùng màu áo: màu nào có trên vũ khí thì không đổi
KHOA_HON = {'thuy_quat_nam', 'thuy_quat', 'hoa_tieu4_nam', 'hoa_tieu4', 'hoa_dai_dao', 'hoa_dai_dao_nu'}      # màu có trên vũ khí nhiều hơn trên áo thì không đổi
XA = {'kim_giao': 12}      # màu giống vũ khí nằm cách trục thân quá ngần này điểm là vũ khí
VET = ('thuy', 'hoa')      # tấm có vệt nước, vệt lửa vẽ liền: mảng phẳng một màu không phải là áo


def mat_do(cay, n, D, r=10.):      # tỉ lệ điểm của nhóm này có màu gần D
    s = np.zeros(len(D)); L = cay.query_ball_point(D, r)
    for i, x in enumerate(L): s[i] = n[x].sum()
    return s / n.sum()
def dem(v): u, n = np.unique(v.reshape(-1, v.shape[-1])[:, :3], axis=0, return_counts=True); return cKDTree(u.astype(float)), n


def hoc(ng):      # -> bảng màu [7, 32768, 4], loại màu theo ngăn: tóc-da, vũ khí, mũ cũ
    G = dg.phoi_(ng); T = np.array(m.tran_(ng)); c = m.CO(ng); V = np.array(Image.open(f'gen_ai/trang_bi/phoi_chuan/{ng}_vk.png').convert('RGBA')); X = []; I = []; dau = []; mu = []
    for L in m.dang2_(ng):
        for bo, h, q in L:
            r = m.HANG_.index((bo, h)); s = np.s_[r * O + c - 3:r * O + 108, q * O:q * O + O]; I.append(s); X.append(G[s]); t = T[r * O:r * O + c - 4, q * O:q * O + O]; g = G[r * O:r * O + c - 4, q * O:q * O + O]; y0 = int(np.nonzero((t[..., 3] > 0).any(1))[0][0]); dau.append(t[y0:][t[y0:, :, 3] > 0]); k = (dg.khac(g, t) > 24) & (g[..., 3] > 0); mu.append(g[k])
    kx = [x[..., 3] > 0 for x in X]; gx = np.concatenate([x[k] for x, k in zip(X, kx)])[:, :3]; D = (np.stack(np.meshgrid(*[np.arange(32)] * 3, indexing='ij'), -1).reshape(-1, 3) * 8 + 3.5).astype(float)
    cx = cKDTree(gx.astype(float)); gan = cx.query(D)[0] < 22; ds = np.nonzero(gan)[0]; dau, ndau = dem(np.concatenate(dau)); vai, nvai = dem(gx); vk, nvk = dem(V[V[..., 3] > 0])
    toc = np.zeros(32768, bool); vu = toc.copy(); mu_ = toc.copy(); a, b, v = mat_do(dau, ndau, D[ds]), mat_do(vai, nvai, D[ds]), mat_do(vk, nvk, D[ds]); toc[ds] = a > b * 1.1; vu[ds] = v > .004; mu = np.concatenate(mu)
    khoa = np.zeros(len(ds), bool) | (vu[ds] if ng in KHOA_HET else (v > b) & vu[ds] if ng in KHOA_HON else False)
    if ng == 'tho_riu_nu': khoa |= (np.ptp(D[ds], axis=1) < 62) & (D[ds] @ LUM > 55) & (D[ds][:, 0] - D[ds][:, 2] < 62)      # thép lưỡi rìu, trùng màu cổ lông
    if ng == 'hoa_tieu4_nam': khoa |= (D[ds][:, 0] > 200) & (D[ds][:, 1] > 70)
    if len(mu) > 200: q = mat_do(*dem(mu), D[ds]); mu_[ds] = q > .01
    _, ke = cx.query(D[ds], k=400); ke = ke[:, np.sort(np.random.default_rng(1).permutation(400)[:100])]; R = np.zeros((7, 32768, 4), np.uint8); lot = dg.ao_lot(ng)
    for b_ in range(1, 8):
        A = lot if b_ == 7 else np.array(Image.open(f'{m.D}{ng}/ao_{b_}.png').convert('RGBA')); y = np.concatenate([np.where((A[s][..., 3:] > 0), A[s][..., :3], 255 * (A[s][..., 3:] < 0))[k] for s, k in zip(I, kx)]).astype(np.float32); co = np.concatenate([(A[s][..., 3] > 0)[k] for s, k in zip(I, kx)]); Y = y[ke]; C = co[ke]; ra = np.zeros((len(ds), 3))
        for i0 in range(0, len(ds), 512):      # màu chính: nhóm đông nhất trong 80 điểm có màu gốc gần nhất
            Q, w = Y[i0:i0 + 512], C[i0:i0 + 512].astype(np.float32); d = np.abs(Q[:, :, None] - Q[:, None]).max(-1) < 26; n = (d * w[:, None]).sum(-1) * w; j = n.argmax(1); z = d[np.arange(len(Q)), j] * w; ra[i0:i0 + 512] = (Q * z[..., None]).sum(1) / np.maximum(z.sum(1), 1)[:, None]
        if b_ == 1: gb = cKDTree(gx.astype(float)[::3]); nang = np.array([len(x) for x in gb.query_ball_point(D[ds], 7)], np.float32) + .2; hx = cKDTree(D[ds]).query_ball_point(D[ds], 27)
        r2 = ra.copy()
        for i, x in enumerate(hx):      # màu gốc gần nhau thì cùng về một màu mới, cho áo khỏi lốm đốm
            q = ra[x]; w = nang[x]; d = np.abs(q[:, None] - q[None]).max(-1) < 34; j = int((d * w[None]).sum(1).argmax()); z = d[j] * w; r2[i] = (q * z[:, None]).sum(0) / z.sum()
        ra = r2; goc = D[ds]; lg = goc @ LUM; lr = ra @ LUM; ck = cKDTree(ra); tb = np.array([lg[x].mean() for x in ck.query_ball_point(ra, 24)]); f = 1 + np.clip((lg - tb) / 255 * .75, -.28, .28); ra = np.clip(ra * f[:, None], 0, 255)      # nhiều màu gốc dồn về một màu mới: giữ lại chỗ đậm nhạt của nếp áo
        dung = (np.abs(ra - goc).max(1) > 20) & ~toc[ds] & ~khoa; R[b_ - 1, ds[dung], :3] = ra[dung].round(); R[b_ - 1, ds[dung], 3] = 255
    return R, toc, vu, mu_


def tam(ng):      # các tấm ra đòn: {tên: (ô ngang, ô dọc)}
    t = open(f'chien_dau/{ng}_combo.gd', encoding='utf8').read(); so = lambda k: int(re.search(r'const %s\b[^=]*= *(\d+)' % k, t).group(1)); R = {'combo': (so('COT'), so('HANG'))}
    for i, (c, mot, cao) in enumerate(re.findall(r'\{cot = (\d+), mot = (\d+), cao = (\d+)', open(f'chien_dau/{ng}_kn.gd', encoding='utf8').read())[:5], 1): R[f'kn{i}'] = (int(c), -int(cao))
    if ng in ('kim_giao', 'kim_giao_nu'): R['mot_tay'] = R['kn2' if ng == 'kim_giao' else 'kn5']      # chiêu 4: tấm cầm thương một tay, cùng số ô (chieu_moi_giao.gd _khoac_tam)
    return R


def cho_ao(ng, ten, co, R, toc, vu, mu_):      # True ở điểm thuộc áo quần
    A = np.array(Image.open(f'chien_dau/{ng}_{ten}.png').convert('RGBA')); H, W = A.shape[:2]; cw = W // co[0]; ch = -co[1] if co[1] < 0 else H // co[1]; c = m.CO(ng); T = np.array(m.tran_(ng)); cao_dau = c - min(int(np.nonzero(T[r * O:r * O + O, :O, 3].any(1))[0][0]) for r in (0, 1, 2)); B = bin_(A); LS = A[..., :3] @ LUM; al = A[..., 3] > 127; co_doi = R[..., 3].any(0)[B] & al; M = np.zeros((H, W), bool); lt = toc[B] & al; lv = vu[B] & al; lm = mu_[B] & al
    for r in range(H // ch):
        for q in range(co[0]):
            s = np.s_[r * ch:r * ch + ch, q * cw:q * cw + cw]; a = al[s]
            if a.sum() < 60: continue
            yy, xx = np.mgrid[:ch, :cw]; k = co_doi[s].copy(); l, n = nd.label(nd.binary_opening(a, DIA), K3)
            if n:
                z = np.bincount(l.ravel()); z[0] = 0; loi = nd.binary_dilation(l == z.argmax(), K4, 4); k &= loi | ~lv[s]      # màu giống vũ khí chỉ tính là áo khi sát thân
                if nd.binary_dilation(l == z.argmax(), K4, 9).sum(): k &= nd.binary_dilation(l == z.argmax(), K4, 12)
                ngoai = lv[s] & ~nd.binary_dilation(l == z.argmax(), K4, 1); y_, x_ = np.nonzero(ngoai); best = (0,)      # vũ khí dài là một đường thẳng: tìm đường dài nhất qua các điểm màu vũ khí nằm ngoài thân
                if len(y_) >= 12:
                    for c_, s_ in GOC:
                        d_ = np.round(x_ * s_ - y_ * c_).astype(int); t_ = np.round(x_ * c_ + y_ * s_).astype(int); u = np.unique(np.stack([d_, t_], 1), axis=0); dv, dn = np.unique(u[:, 0], return_counts=True); i = int(dn.argmax()); best = max(best, (int(dn[i]), c_, s_, int(dv[i])))
                    if best[0] >= 12: _, c_, s_, d0 = best; k &= ~(lv[s] & (np.abs(xx * s_ - yy * c_ - d0) <= 2.2))
            t = nd.binary_opening(lt[s], np.ones((2, 2))); l, n = nd.label(nd.binary_closing(np.pad(t, 2), K3)[2:-2, 2:-2], K3)
            if n:
                z = np.bincount(l.ravel()); z[0] = 0; d = l == z.argmax(); y0 = int(np.nonzero(d.any(1))[0][0]); cx = np.median(xx[d & (yy < y0 + 16)]); cam = y0 + cao_dau
                k &= ~((yy < cam - 1) & (np.abs(xx - cx) <= 15)); k &= ~((yy < cam + 2) & lm[s] & (np.abs(xx - cx) <= 24) & (yy < y0 + 12))
                if ng == 'tho_riu_nu':      # phần vàng của đầu rìu nằm sát lưỡi thép
                    v = A[s][..., :3].astype(int); th = a & (np.ptp(v, axis=2) < 62) & (LS[s] > 105); l, n = nd.label(th, K3)
                    for i in range(1, n + 1):
                        g = l == i
                        if g.sum() >= 24 and (abs(xx[g].mean() - cx) > 12 or yy[g].mean() > cam + 16): k &= ~(nd.binary_dilation(g, K3, 11) & (np.hypot(np.maximum(np.abs(xx - cx) - 7, 0), np.maximum(np.maximum(cam - yy, yy - cam - 26), 0)) > 0))
                if ng == 'kim_giao':      # lưỡi giáo nằm ngay sau chùm tua đỏ, phía xa thân
                    v = A[s][..., :3].astype(int); do = a & (v[..., 0] > 150) & (v[..., 1] < 75) & (v[..., 2] < 90)
                    if do.sum() >= 12:
                        ry, rx = np.median(yy[do]), np.median(xx[do]); uy, ux = ry - cam - 12, rx - cx; q_ = max(1., np.hypot(uy, ux)); k &= ~((LS[s] > 95) & (np.hypot(yy - ry, xx - rx) < 24) & ((yy - ry) * uy + (xx - rx) * ux > 0))
                if ng in XA: k &= ~(lv[s] & (np.hypot(np.maximum(np.abs(xx - cx) - 4, 0), np.maximum(np.maximum(cam - yy, yy - cam - 34), 0)) > XA[ng]))
            if ng.startswith(VET):
                v = B[s].astype(np.int32); p = a & (LS[s] > 105) & (nd.maximum_filter(v, 5) == nd.minimum_filter(v, 5))
                if p.any():
                    song = np.zeros_like(a)
                    for t_ in np.unique(v[p]):
                        l, n = nd.label((v == t_) & a, K3); w_ = np.isin(l, np.unique(l[p & (v == t_)])); k &= ~w_; song |= w_
                    if ng == 'thuy_truong_nu' and song.sum() > 120: k &= ~(nd.binary_dilation(song, K3, 5) & (LS[s] > 70))      # mép vệt nước
            if ng == 'thuy_quat_nam':      # hoa văn quạt và sợi tóc là mảnh vụn, vải là mảng liền
                f3 = (nd.maximum_filter(LS[s], 3) - nd.minimum_filter(LS[s], 3) < 26) & nd.minimum_filter(k, 3); l, n = nd.label(f3, K3); z = np.bincount(l.ravel()); z[0] = 0; k &= nd.binary_dilation(z[l] >= 3, K3, 2)
            l, n = nd.label(k, K3); z = np.bincount(l.ravel()); z[0] = 0; M[s] = z[l] >= 4
    return M


def lam1(ng):
    R, toc, vu, mu_ = hoc(ng); dg.ghi(Image.fromarray(R.reshape(7 * 128, 256, 4)), f'trang_bi/{ng}/mau.png'); n = 0
    for ten, co in tam(ng).items(): M = cho_ao(ng, ten, co, R, toc, vu, mu_); dg.ghi(Image.fromarray(M).convert('1'), f'trang_bi/{ng}/ao_{ten}.png'); n += int(M.sum())
    for f in ['mau'] + ['ao_' + t for t in tam(ng)]: dg.nhap(f'trang_bi/{ng}/{f}.png', 'texture')
    return ng, n
def them(ng, ten):      # chỉ làm chỗ áo cho một tấm mới, mau.png và các tấm khác để nguyên
    R, toc, vu, mu_ = hoc(ng); assert (np.array(Image.open(f'trang_bi/{ng}/mau.png').convert('RGBA')).reshape(R.shape) == R).all(); M = cho_ao(ng, ten, tam(ng)[ten], R, toc, vu, mu_); dg.ghi(Image.fromarray(M).convert('1'), f'trang_bi/{ng}/ao_{ten}.png'); dg.nhap(f'trang_bi/{ng}/ao_{ten}.png', 'texture'); print(ng, ten, int(M.sum()))
def lam(s, n=8):
    from multiprocessing import Pool
    with Pool(int(n)) as p:
        for x in p.imap_unordered(lam1, m.ds(s)): print(*x, flush=True)
def to(ng, ten, b):      # tấm ra đòn sau khi đổi màu, đúng như shader làm
    A = np.array(Image.open(f'chien_dau/{ng}_{ten}.png').convert('RGBA')); M = np.array(Image.open(f'trang_bi/{ng}/ao_{ten}.png').convert('L')) > 127; L = np.array(Image.open(f'trang_bi/{ng}/mau.png').convert('RGBA')).reshape(7, 32768, 4)[b - 1]; v = L[bin_(A)]; k = M & (v[..., 3] > 0); A[k, :3] = v[k, :3]; return A
def soi(ra, ng, bs, ten='combo', K=2, tu=0, n=14):
    K = int(K); co = tam(ng)[ten]; A = np.array(Image.open(f'chien_dau/{ng}_{ten}.png').convert('RGBA')); cw = A.shape[1] // co[0]; ch = -co[1] if co[1] < 0 else A.shape[0] // co[1]; M = np.array(Image.open(f'trang_bi/{ng}/ao_{ten}.png').convert('L')) > 127; o = [(r, q) for r in range(A.shape[0] // ch) for q in range(co[0]) if M[r * ch:r * ch + ch, q * cw:q * cw + cw].sum() > 60]; o = o[int(tu)::max(1, len(o) // int(n))][:int(n)]; L = [A] + [to(ng, ten, int(b)) for b in bs.split(',')]; w, h = 92, 88; T = Image.new('RGB', (len(o) * w, len(L) * h), (109, 130, 106))
    for j, (r, q) in enumerate(o):
        ys, xs = np.nonzero(M[r * ch:r * ch + ch, q * cw:q * cw + cw]); y, x = int(np.median(ys)) - 52, int(np.median(xs)) - w // 2
        for i, B in enumerate(L): f = Image.fromarray(np.pad(B[r * ch:r * ch + ch, q * cw:q * cw + cw], ((100, 100), (100, 100), (0, 0)))[y + 100:y + 100 + h, x + 100:x + 100 + w]); T.paste(f, (j * w, i * h), f)
    T.resize((T.width * K, T.height * K), 0).save(ra)
if __name__ == '__main__': globals()[sys.argv[1]](*sys.argv[2:])
