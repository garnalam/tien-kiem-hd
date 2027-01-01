"""Soát phôi người theo bộ quy tắc docs/phoi_nguoi.md (đứng, đi, chạy, 5 hướng, 16 khung mỗi hàng).
   python tools/soat_phoi.py do [tên,...]              chấm từng quy tắc bằng máy
   python tools/soat_phoi.py bang <tên> <ra.png> [K]   bảng 240 khung để soát bằng mắt"""
import os, sys; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image
from scipy import ndimage as nd
from gom_phoi import TEN
D = 'gen_ai/trang_bi/phoi/'; K3 = np.ones((3, 3)); HANG = [('dung', 'north'), ('dung', 'south'), ('dung', 'west'), ('di', 'north'), ('di', 'south'), ('di', 'west'), ('chay', 'north'), ('chay', 'south'), ('chay', 'west'), ('dung', 'south-west'), ('dung', 'north-west'), ('di', 'south-west'), ('di', 'north-west'), ('chay', 'south-west'), ('chay', 'north-west')]


def tam(p): return np.array(Image.open(p).convert('RGBA'))
def o(a, r, c): O = a.shape[1] // 16; return a[r * O:r * O + O, c * O:c * O + O]


def do1(t):
    P, G = tam(f'{D}{t}_di.png'), tam(f'nhan_vat/{t}_di_chuyen_8h.png'); O = P.shape[1] // 16; ra = []
    if P.shape != G.shape: return t, ['khác cỡ tấm trong game']
    if ((P[..., 3] > 0) & (P[..., 3] < 255)).any(): ra.append('có điểm mờ')
    for r, (bo, h) in enumerate(HANG):
        dinh, day, gx, le, lo, khac, bien, thieu = [], [], [], [], [], [], [], []
        for c in range(16):
            p, g = o(P, r, c), o(G, r, c); m = p[..., 3] > 0; ys, xs = np.nonzero(m)
            if len(ys) < 300: ra.append(f'{bo} {h} khung {c} trống'); continue
            dinh.append(ys.min()); day.append(ys.max()); u = ys < ys.min() + 34; gx.append(np.median(xs[u])); lb, n = nd.label(m, K3); s = np.bincount(lb.ravel())[1:]; le.append(int((s < 12).sum())); f = nd.binary_fill_holes(m) & ~m; lb, n = nd.label(f); s = np.bincount(lb.ravel())[1:]; lo.append(int((s <= 3).sum()))
            e = m & (g[..., 3] > 0) & (np.abs(p[..., :3].astype(int) - g[..., :3]).sum(-1) > 24); khac.append((e | (m & (g[..., 3] == 0))).sum() / m.sum()); bien.append(bool(m[0].any() | m[:, 0].any() | m[:, -1].any() | m[-1].any())); thieu.append(int((m & (g[..., 3] == 0)).sum()))
        nh = lambda v: int(np.abs(np.diff(v + v[:1])).max()); ra.append((bo, h, dict(dinh=(min(dinh), max(dinh)), day=(min(day) - O // 2, max(day) - O // 2), nhay=(nh([float(x) for x in gx]), nh([int(x) for x in dinh])), le=sum(le), lo=sum(lo), khac=round(max(khac), 2), thieu=max(thieu), bien=sum(bien))))
    return t, ra


def do(chon=None):
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(5) as ex:
        for t, R in ex.map(do1, chon.split(',') if chon else TEN):
            print('==', t)
            for x in R: print('  ', x if isinstance(x, str) else f'{x[0]:5}{x[1]:11}' + ' '.join(f'{k}={v}' for k, v in x[2].items()))


def bang(t, ra, K=1, goc=0):
    K = int(K); P = tam(f'{D}{t}_di.png' if not int(goc) else f'nhan_vat/{t}_di_chuyen_8h.png'); w, h = 76, 96; O = P.shape[1] // 16; W = Image.new('RGB', (16 * w * K, 15 * h * K), (64, 78, 60))
    for r in range(15):
        for c in range(16): a = Image.fromarray(o(P, r, c).copy()); y = O // 2 + 32 + 6 - h; a = a.crop((O // 2 - w // 2, y, O // 2 + w // 2, y + h)).resize((w * K, h * K), 0); W.paste(a, (c * w * K, r * h * K), a)
    W.save(ra)


if __name__ == '__main__': globals()[sys.argv[1]](*sys.argv[2:])
