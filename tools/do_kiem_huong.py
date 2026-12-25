"""Dò thanh kiếm của kiếm nam ở hướng xuống / lên: mẫu kiếm cắt từ chính các thế khóa (mỗi thế kiếm dài ngắn khác nhau), khớp xoay từng 3 độ.
python tools/do_kiem_huong.py the ảnh (soi các thế khóa);  python tools/do_kiem_huong.py south|north [đoạn,..] -> moi/<đoạn>/do_<hướng>.json {khung: [chắn tay x, y, góc, dài, điểm lệch]}"""
import sys, os, json, math; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image, ImageDraw
from scipy import fft as sf
import chieu_kiem_nam_huong as ch
G = ch.G; HOP = {'south': dict(T=(94, 80, 116, 120), Q=(0, 0, 98, 224), P=(162, 0, 256, 224), C=(95, 0, 118, 98), V=(150, 0, 256, 128), H=(0, 152, 98, 224), D=(118, 176, 140, 224), N=(95, 0, 122, 98), K=(0, 0, 104, 224)),
                 'north': dict(T=(136, 90, 170, 145), Q=(166, 0, 256, 224), P=(0, 0, 92, 224), C=(134, 0, 160, 125), V=(140, 0, 256, 128), H=(0, 150, 92, 224), D=(118, 0, 140, 130), N=(134, 0, 170, 120), K=(150, 0, 256, 224))}
TAY = {('south', 'P'): (160, 149, 83, 53.), ('north', 'T'): (131, 153, 27, 45.), ('north', 'C'): (142, 150, 0, 65.), ('north', 'N'): (140, 150, 0, 65.), ('north', 'K'): (129, 169, 88, 39.)}      # sửa tay
_m = {}
def kim(h, s):      # thế khóa -> (chắn tay x, y, góc, dài)
    if (h, s) in TAY: return TAY[(h, s)]
    if (h, s) in _m: return _m[(h, s)]
    a = np.array(ch.the(h, ch.TH[h][s])); r = a[..., :3].astype(int); al = a[..., 3] > 128; x0, y0, x1, y1 = HOP[h][s]; yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]; b = al & (xx >= x0) & (xx < x1) & (yy >= y0) & (yy < y1); p = np.stack([xx[b], yy[b]], 1).astype(float); c = p.mean(0); w, v = np.linalg.eigh(np.cov((p - c).T)); u = v[:, 1]; than = np.array(ch.CHAN[h]) - (0, 40)
    if (c - than) @ u < 0: u = -u
    n = np.array((-u[1], u[0])); gx, gy = xx - c[0], yy - c[1]; S = gx * u[0] + gy * u[1]; T = gx * n[0] + gy * n[1]; vang = al & (r[..., 0] > 150) & (r[..., 0] - r[..., 2] > 50); mui = S[b & (abs(T) < 6)].max(); best = None
    for s_ in np.arange(mui - 78, mui - 34, 1.):      # chắn tay: hàng vàng rộng nhất
        q = vang & (abs(S - s_) < 1.6) & (abs(T) < 9); d = (q & (T > 5)).sum() + (q & (T < -5)).sum(); best = (d, s_) if best is None or d > best[0] else best
    s_ = best[1]; o = c + u * s_; _m[(h, s)] = (float(o[0]), float(o[1]), math.degrees(math.atan2(u[0], -u[1])) % 360, float(mui - s_)); return _m[(h, s)]
def mau(h, s):      # thanh kiếm dựng đứng trong ô 180x180, chắn tay ở giữa
    if ('m', h, s) not in _m:
        a = np.array(ch.the(h, ch.TH[h][s])); x, y, g, dai = kim(h, s); yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]; u = math.radians(g); s_ = (xx - x) * math.sin(u) - (yy - y) * math.cos(u); t = abs(-(xx - x) * math.cos(u) - (yy - y) * math.sin(u)); a[~((s_ > 2) & (s_ < dai + 2) & (t < 5.8) | (abs(s_) < 4) & (t < 9)) | (a[..., 3] < 128)] = 0; b = Image.new('RGBA', (180, 180)); b.paste(Image.fromarray(a), (90 - round(x), 90 - round(y))); _m[('m', h, s)] = b.resize((1440, 1440), 0).rotate(g, Image.NEAREST)
    return _m[('m', h, s)]
def xoay(h, s, g): return mau(h, s).rotate(-g, Image.NEAREST).resize((180, 180), 0)
SZ = (420, 440); _F = {}
def do(f, h, ds):
    a = np.array(Image.open(f).convert('RGBA')).astype(np.float32); H, W = a.shape[:2]; A = np.zeros((H + 180, W + 180, 3), np.float32); A[:] = (0, 255, 0); al = (a[..., 3:] > 128).astype(np.float32); A[90:90 + H, 90:90 + W] = a[..., :3] * al + np.array((0, 255, 0), np.float32) * (1 - al); F2, FA = sf.rfft2((A ** 2).sum(-1), SZ), sf.rfft2(A, SZ, axes=(0, 1)); best = (1e9,)
    for s in ds:
        if (h, s) not in _F:
            _F[(h, s)] = {}
            for g in range(0, 360, 4): t = np.array(xoay(h, s, g)); k = (t[..., 3] > 0).astype(np.float32); T = t[..., :3].astype(np.float32) * k[..., None]; _F[(h, s)][g] = (np.conj(sf.rfft2(k, SZ)), np.conj(sf.rfft2(T, SZ, axes=(0, 1))), float((T ** 2).sum()), float(k.sum()))
        for g, (K, T, tt, n) in _F[(h, s)].items():
            r = (sf.irfft2(F2 * K - 2 * (FA * T).sum(-1), SZ)[:H, :W] + tt) / n; i = np.unravel_index(np.argmin(r), r.shape)
            if r[i] < best[0]: best = (float(r[i]), g, i[1], i[0], s)
    e, g, x, y, s = best; return [float(x), float(y), float(g), round(kim(h, s)[3], 1), round(max(e, 0) ** .5, 1), s]
def mot(v): h, c, k, ds = v; return do(f'{G}{c}/{h}_1/{k:02d}.png', h, ds)
if __name__ == '__main__':
    if sys.argv[1] == 'the':
        V = Image.new('RGB', (9 * 220, 2 * 224), (64, 78, 60)); d = ImageDraw.Draw(V)
        for r, h in enumerate(HOP):
            for i, s in enumerate(HOP[h]): a = ch.the(h, ch.TH[h][s]).crop((18, 0, 238, 224)); V.paste(a, (i * 220, r * 224), a); x, y, g, L = kim(h, s); u = math.radians(g); X, Y = i * 220 + x - 18, r * 224 + y; d.line((X, Y, X + L * math.sin(u), Y - L * math.cos(u)), fill='red'); d.line((X - 9 * math.cos(u), Y - 9 * math.sin(u), X + 9 * math.cos(u), Y + 9 * math.sin(u)), fill='cyan'); d.text((i * 220 + 3, r * 224 + 3), f'{s} {x:.0f},{y:.0f} {g:.0f} L{L:.0f}', fill='yellow')
        V.save(sys.argv[2]); sys.exit()
    from concurrent.futures import ProcessPoolExecutor
    h = sys.argv[1]; B = ch.NOI | ch.MUA; C = sys.argv[2].split(',') if len(sys.argv) > 2 else [c for c in B if c != 'n0']; T = [(h, c, k, [s for s in dict.fromkeys(B[c][:2]) if s != 'L'] or ['Q']) for c in C for k in (range(12) if c not in ch.MUA else range(41))]
    with ProcessPoolExecutor(int(os.environ.get('NHAN', 6))) as ex: R = list(ex.map(mot, T, chunksize=4))
    D = {}
    for (_, c, k, _), q in zip(T, R): D.setdefault(c, {})[k] = q
    for c, q in D.items(): json.dump(q, open(f'{G}{c}/do_{h}.json', 'w')); print(c, ' '.join(f'{k}:{v[0]:.0f},{v[1]:.0f},{v[2]:.0f}{v[5]}/{v[4]:.0f}' for k, v in q.items()))
