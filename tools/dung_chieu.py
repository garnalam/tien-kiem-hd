"""Dựng lại hình từ các lớp game đặt trong lúc chạy thử không cửa sổ (tools/_thu_chieu.gd, DUMP=...). Góc máy 33 độ, có so độ sâu từng điểm ảnh như shader.
python tools/dung_chieu.py dump.jsonl ra.png <lượt i> t1,t2,... [số cột]   |   ra.gif: cả lượt"""
import sys, json, math
import numpy as np
from PIL import Image, ImageDraw
_a = {}; PX, PY, PZ = 54.5, 45.7, 29.7; S33, C33 = math.sin(math.radians(33)), math.cos(math.radians(33)); VW = np.array((255, 205, 96))


def anh(p):
    if p not in _a: _a[p] = np.array(Image.open(p.replace('res://', '')).convert('RGBA'))
    return _a[p]


def day(W, Z, s, g):      # vệt sáng sau kiếm: dải tam giác, chấm dày theo từng đoạn
    A = anh(s['a']); P = np.array(s['d']); U = np.array(s['uv']); cx, cy = W.shape[1] * g[2], W.shape[0] * g[3]
    for i in range(0, len(P) - 3, 2):
        for a in np.linspace(0, 1, 12):
            for b in np.linspace(0, 1, 14):
                q = (P[i] * (1 - b) + P[i + 1] * b) * (1 - a) + (P[i + 2] * (1 - b) + P[i + 3] * b) * a; u = (U[i] * (1 - b) + U[i + 1] * b) * (1 - a) + (U[i + 2] * (1 - b) + U[i + 3] * b) * a
                c = A[min(int(u[1] * A.shape[0]), A.shape[0] - 1), min(int(max(u[0], 0) * A.shape[1]), A.shape[1] - 1)]; x, y = int(cx + (q[0] - g[0]) * PX), int(cy - q[1] * PY + (q[2] - g[1]) * PZ); d = q[1] * S33 + (q[2] - g[1]) * C33
                if c[3] > 127 and 0 <= x < W.shape[1] and 0 <= y < W.shape[0] and d > Z[y, x]: W[y, x] = c[:3]; Z[y, x] = d


def ve(W, Z, s, g):
    if 'd' in s: return day(W, Z, s, g)
    A = anh(s['a']); cw, ch = A.shape[1] // s['hf'], A.shape[0] // s['vf']; fx, fy = s['f'] % s['hf'], s['f'] // s['hf']; c = A[fy * ch:(fy + 1) * ch, fx * cw:(fx + 1) * cw]
    R = PZ / PY; M = np.array([[s['x'][0], s['y'][0]], [s['x'][1] - s['x'][2] * R, s['y'][1] - s['y'][2] * R]]) * s['ps']; H = [(x + s['o'][0], y + s['o'][1]) for x in (-cw / 2, cw / 2) for y in (-ch / 2, ch / 2)]
    wx, wy, wz = s['p'][0] - g[0], s['p'][1], s['p'][2] - g[1]; Q = [M @ h for h in H]; cx, cy = W.shape[1] * g[2], W.shape[0] * g[3]
    x0, x1 = [int(f(cx + (wx + q[0]) * PX for q in Q)) for f in (min, max)]; y0, y1 = [int(f(cy - (wy + q[1]) * PY + wz * PZ for q in Q)) for f in (min, max)]
    x0, y0, x1, y1 = max(x0, 0), max(y0, 0), min(x1 + 1, W.shape[1]), min(y1 + 1, W.shape[0])
    if x0 >= x1 or y0 >= y1: return
    Y, X = np.mgrid[y0:y1, x0:x1] + .5; lx = (X - cx) / PX - wx; ly = (cy + wz * PZ - Y) / PY - wy; I = np.linalg.inv(M)
    u = I[0, 0] * lx + I[0, 1] * ly - s['o'][0] + cw / 2; v = ch / 2 - (I[1, 0] * lx + I[1, 1] * ly - s['o'][1])
    if s['fl']: u = cw - u
    ok = (u >= 0) & (u < cw) & (v >= 0) & (v < ch); C = c[np.clip(v, 0, ch - 1).astype(int), np.clip(u, 0, cw - 1).astype(int)].copy(); ok &= C[..., 3] > 127
    zl = ((u if not s['fl'] else cw - u) + s['o'][0] - cw / 2) * s['x'][2] * s['ps'] + (ch / 2 - v + s['o'][1]) * s['y'][2] * s['ps']; k = s['cat']; yy = ly + wy + zl * R
    if any(k[:3]): ok &= (lx + s['p'][0]) * k[0] + yy * k[1] + (s['p'][2] + zl) * k[2] >= k[3]
    if s['tan'] > 0: ok &= np.random.default_rng(1).random((ch, cw))[np.clip(v, 0, ch - 1).astype(int), np.clip(u, 0, cw - 1).astype(int)] >= s['tan']
    zz = np.where(yy < .06, wz + zl + (.06 - yy) * PY / PZ, wz + zl); d = np.maximum(yy, .06) * S33 + zz * C33 - (s.get('lui', 1) - 1) * 25; ok &= d > Z[y0:y1, x0:x1]
    if s['bong'] > 0: m = C[..., :3].mean(2, keepdims=True) / 255; C[..., :3] = (VW * (.35 + .65 * m)).clip(0, 255)
    W[y0:y1, x0:x1][ok] = C[..., :3][ok]; Z[y0:y1, x0:x1][ok] = d[ok]


def khung(r, g, co=(900, 620)):
    W = np.full((co[1], co[0], 3), (64, 78, 60), np.uint8); Z = np.full(W.shape[:2], -1e9)
    for s in r['L']: ve(W, Z, s, g)
    im = Image.fromarray(W); ImageDraw.Draw(im).text((8, 6), f"luot {r['i']} t {r['t']}", fill='white'); return im


if __name__ == '__main__':
    tep, ra, luot = sys.argv[1:4]; R = [json.loads(l) for l in open(tep)]; R = {r['t']: r for r in R if r['i'] == int(luot)}; n0 = R[min(R)]['n']; h = int(luot) % 5
    g = (*n0, *{0: (.8, .75), 1: (.5, .3), 2: (.5, .85), 3: (.2, .75), 4: (.2, .4)}[h])
    if ra.endswith('.gif'):
        F = [khung(R[t], g).quantize(220, dither=0) for t in sorted(R)[:200:2]]; F[0].save(ra, save_all=True, append_images=F[1:], duration=30, loop=0)
    else:
        T = [int(x) for x in sys.argv[4].split(',')]; cot = int((sys.argv + [0, 3])[5] or 3) if len(sys.argv) > 5 else 3; V = Image.new('RGB', (cot * 600, -(-len(T) // cot) * 413))
        for j, t in enumerate(T): V.paste(khung(R[t], g).resize((600, 413)), (j % cot * 600, j // cot * 413))
        V.save(ra)
