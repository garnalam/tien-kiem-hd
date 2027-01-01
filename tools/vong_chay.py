"""Vòng chạy không được lẫn khung đang đứng yên (cứ nửa giây lại khựng một cái). Tìm đoạn khung chạy thật nối đầu với đuôi liền nhất rồi trải ra 16 khung.
   python tools/vong_chay.py do        -> gen_ai/trang_bi/phoi_chuan/vong_chay.json: {tên: {hướng: [16 số khung gốc]}}
   python tools/vong_chay.py bang <ra.png> [tên,...]   mỗi hàng chạy đã sửa: trên là gốc, dưới là vòng mới"""
import json, sys; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image
from soat_phoi import D, HANG, TEN, o, tam
# Hàng đã soát bằng mắt và chọn tay: (khung đầu, số khung). None = để nguyên (váy dài, khung giống đứng chỉ là lúc hai chân khép qua nhau)
TAY = {('hoa_dai_dao', 'north'): (3, 8), ('hoa_dai_dao', 'south'): (4, 7), ('hoa_dai_dao_nu', 'south'): (9, 6), ('thuy_truong_nu', 'south'): (5, 8), ('moc_cung_nu', 'south'): (4, 6), ('tho_riu', 'south'): (4, 11), ('thuy_truong_nu', 'west'): None}
THAY = {('hoa_tieu4_nam', 'west'): {0: 8}, ('moc_cung_nu', 'west'): {0: 11}}      # khung 0 là lúc mới cất bước, người còn đứng thẳng: thay bằng khung cùng nhịp ở vòng sau
RA = 'gen_ai/trang_bi/phoi_chuan/vong_chay.json'


def khac(a, b):
    tot = 9e9
    for dx in (-2, 0, 2):
        for dy in (-2, 0, 2): w = np.roll(np.roll(b, dy, 0), dx, 1); p, q = a[..., 3] > 0, w[..., 3] > 0; m = p | q; e = np.where(p & q, np.minimum(np.abs(a[..., :3].astype(int) - w[..., :3]).sum(-1), 200), 200); tot = min(tot, (e * m).sum() / m.sum())
    return tot


def mot(a):
    t, r = a; P = tam(f'{D}{t}_di.png'); h = HANG[r][1]; F = [o(P, r, c) for c in range(16)]; st = [o(P, HANG.index(('dung', h)), c) for c in (0, 4, 8, 12)]
    s = np.array([min(khac(f, x) for x in st) for f in F]); dung = (s < 45) | (s < .6 * np.median(s))
    if ('chay', h) == HANG[r] and TAY.get((t, h), 0) is None or not dung.any(): return t, h, None, ''
    M = np.array([[khac(F[i], F[j]) if j < i else 0 for j in range(16)] for i in range(16)]); M = M + M.T; buoc = np.median([M[i, i + 1] for i in range(15) if not dung[i] and not dung[i + 1]]); tot = None
    if max(M[i, i + 8] for i in range(8)) < .2 * buoc: return t, h, None, ''      # đã là vòng 8 khung lặp đúng: khung giống đứng chỉ là lúc hai chân khép qua nhau
    for L in range(5, 16):
        for x in range(0, 17 - L):
            if dung[x:x + L].any(): continue
            noi = M[x + L - 1, x]; kk = [M[i, i + L] for i in range(16 - L) if not dung[i] and not dung[i + L]]; lap = np.mean(kk) if len(kk) >= 2 else buoc * .5; g = lap / buoc + .5 * max(0, noi / buoc - 1.05) + .012 * abs(round(16 / L) * L - 16) + (.25 if L < 6 else 0)
            if tot is None or g < tot[0]: tot = (g, x, L, noi / buoc, lap / buoc)
    if tot is None: return t, h, None, f'KHÔNG tìm được vòng, khung đứng {np.nonzero(dung)[0].tolist()}'
    if (t, h) in TAY: x, L = TAY[t, h]; tot = (0, x, L, M[x + L - 1, x] / buoc, 0)
    g, x, L, noi, lap = tot; n = max(1, round(16 / L)); v = [x + int(k * n * L / 16) % L for k in range(16)]; return t, h, v, f'bỏ khung đứng {np.nonzero(dung)[0].tolist()} | vòng {x}..{x + L - 1} ({L} khung x {n}) nối {noi:.2f} lặp {lap:.2f}'


def do():
    from concurrent.futures import ProcessPoolExecutor
    R = {}
    with ProcessPoolExecutor(5) as ex:
        for t, h, v, g in ex.map(mot, [(t, r) for t in TEN for r in (6, 7, 8, 13, 14)]):
            if g: print(f'{t:15} {h:10} {g}')
            if v: R.setdefault(t, {})[h] = v
    for (t, h), z in THAY.items(): R.setdefault(t, {})[h] = [z.get(c, c) for c in range(16)]
    json.dump(R, open(RA, 'w', encoding='utf8')); print(sum(len(x) for x in R.values()), 'hàng')


def bang(ra, chon=None):
    R = json.load(open(RA, encoding='utf8')); L = [(t, h) for t in (chon.split(',') if chon else R) for h in R.get(t, {})]; w, hh = 76, 90; W = Image.new('RGB', (16 * w, len(L) * 2 * hh), (64, 78, 60))
    for i, (t, h) in enumerate(L):
        P = tam(f'{D}{t}_di.png'); r = HANG.index(('chay', h)); O = P.shape[1] // 16
        for j, V in enumerate((range(16), R[t][h])):
            if j == 0: W.paste((50, 60, 48), (0, i * 2 * hh, W.width, i * 2 * hh + hh))
            for k, c in enumerate(V): a = Image.fromarray(o(P, r, c).copy()).crop((O // 2 - w // 2, O // 2 + 36 - hh, O // 2 + w // 2, O // 2 + 36)); W.paste(a, (k * w, (i * 2 + j) * hh), a)
    W.save(ra); print(W.size)


if __name__ == '__main__': globals()[sys.argv[1]](*sys.argv[2:])
