"""Giáo nam: dọn vệt AI vẽ dính ở khung vung nhanh, dán lại cây thương thật; dò mũi thương mọi khung.
python tools/don_giao_nam.py -> gen_ai/don_moi/kim_giao/moi/<đoạn>/sach/NN.png + kiem.json [x, y (56 điểm sau mũi), sai số, góc 0 = lên]; 'soi ảnh' xem khung đã dọn; 'do ảnh' xem chỗ dò"""
import sys, os, json, math; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
D = 'gen_ai/don_moi/kim_giao/'; G = D + 'moi/'; O = np.ones((3, 3))
SEED = {'q3': 2, 'q5': 2, 'g1': 2, 'h1': 2, 'i3': 2, 'n1': 2}
VET = {'q2': {3: (57, 162.5, 276), 4: (193, 197, 119), 5: (202, 181, 104), 6: (200, 167, 90)}, 'q3': {2: (206, 175.5, 90), 3: (61, 163, 279), 4: (60, 162.5, 280)}, 'q5': {2: (221, 167.5, 90), 3: (220, 167.5, 90)}, 'g1': {5: (157.7, 185.9, 99), 6: (153.3, 177, 93)}, 'h1': {3: (80.5, 188.8, 251), 7: (164, 114, 7)}, 'i3': {3: (177.8, 189.2, 111), 5: (177, 189, 106), 6: (175.3, 190.7, 107)}, 'n1': {4: (151.4, 104, 7), 5: (36.4, 146.2, 264)}, 'n2': {1: (213, 147, 73), 2: (71.3, 191.8, 255), 3: (66, 190.7, 257)}}
CHOT = {**{('q4', k): (37.5, 146, 264) for k in range(3, 21)}, ('q5', 0): (37.5, 146, 264), **{('n1', k): (37.5, 146, 264) for k in range(6, 21)}, ('n2', 0): (37.5, 146, 264)}; CAT = {('i3', 3): (0, 0, 94, 224), ('g1', 6): (134, 0, 256, 160)}      # máy dò nhầm lông mũ: gõ tay; ô xóa hẳn
CHAN = {('q2', 4): (5, -1, 184), ('q3', 3): (4, 0, 182), ('q5', 2): (3, 0, 172), ('n2', 2): (3, 5)}      # chân bị vệt che: lấy phần dưới của khung kề, dịch sang phải mấy điểm
_a = Image.open(D + 'kn1_xuyen_van/sach/east/12.png').convert('RGBA'); _b = _a.getbbox(); DAU = _a.crop((_b[2] - 39, _b[1] + 39, _b[2], _b[1] + 58)); CAN = _a.crop((_b[2] - 47, _b[1] + 45, _b[2] - 41, _b[1] + 48)); LUOI = _a.crop((_b[2] - 24, _b[1] + 40, _b[2], _b[1] + 53))      # đầu thương (tua + lưỡi), mẩu cán, riêng lưỡi
def thuong(dai=88):      # cả cây thương nằm ngang, mũi ở (150, 60)
    o = Image.new('RGBA', (180, 120)); x0 = 150 - dai
    for x in range(x0, 150 - 33, CAN.width): o.paste(CAN.crop((0, 0, min(CAN.width, 118 - x), 3)), (x, 58))
    o.paste((214, 170, 78, 255), (x0, 58, x0 + 3, 61)); o.alpha_composite(DAU, (150 - DAU.width, 51)); return o
TIM = {('q2', 4): 150, ('q2', 5): 150, ('q2', 6): 180}; CHUM = {('q3', 3): (106, 112, 138, 137), ('q3', 4): (104, 110, 126, 137)}      # vệt tím sẫm sót lại dưới hàng y này; ô chùm lông mũ giữ nguyên bản gốc
def dan_thuong(kho, x, y, g, dai=88):      # cây thương thật xoay tới góc g, mũi ở (x, y)
    m = 220; b = Image.new('RGBA', (2 * m, 2 * m)); b.paste(thuong(dai), (m - 150, m - 60)); b = b.resize((8 * m, 8 * m), 0).rotate(90 - g, Image.NEAREST).resize((2 * m, 2 * m), 0); o = Image.new('RGBA', kho); o.paste(b, (round(x) - m, round(y) - m)); return o
def _mau(g): b = Image.new('RGBA', (70, 70)); b.paste(LUOI, (35 - LUOI.width, 35 - 7)); return np.array(b.resize((560, 560), 0).rotate(90 - g, Image.NEAREST).resize((70, 70), 0))
MAU = {g: _mau(g) for g in range(0, 360, 4)}
def do(a):      # dò mũi: khớp riêng lưỡi thép xoay từng 4 độ (chỗ khớp phải gần tua đỏ)
    q = np.zeros((a.shape[0] + 140, a.shape[1] + 140, 3), np.float32); q[:] = (0, 255, 0); al = a[..., 3:] > 0; q[70:-70, 70:-70] = np.where(al, a[..., :3], (0, 255, 0)); r = q; do_ = (r[..., 0] > 150) & (r[..., 1] < 70) & (r[..., 2] < 80); gan = nd.binary_dilation(do_, O, 30)[::1, ::1]; best = (1e9, 0, 0, 0)
    from scipy import fft as sf
    S = (sf.next_fast_len(q.shape[0] + 70), sf.next_fast_len(q.shape[1] + 70)); F2, FA = sf.rfft2((q ** 2).sum(-1), S), sf.rfft2(q, S, axes=(0, 1))
    for g, m in MAU.items():
        k = (m[..., 3] > 0).astype(np.float32); T = m[..., :3] * k[..., None]; e = (sf.irfft2(F2 * np.conj(sf.rfft2(k, S)) - 2 * (FA * np.conj(sf.rfft2(T, S, axes=(0, 1)))).sum(-1), S)[:q.shape[0] - 70, :q.shape[1] - 70] + (T ** 2).sum()) / k.sum(); e = np.where(gan[35:35 + e.shape[0], 35:35 + e.shape[1]], e, 1e9); i = np.unravel_index(e.argmin(), e.shape)
        if e[i] < best[0]: best = (float(e[i]), g, i[1] + 35 - 70, i[0] + 35 - 70)
    return best[2], best[3], best[1], max(0, best[0]) ** .5
def don(a, x, y, g, hop=None):
    r = a[..., :3].astype(int); al = a[..., 3] > 0; vang = al & (r[..., 0] > 190) & (r[..., 1] > 140) & (r[..., 2] < 120); yv, xv = np.nonzero(vang); yc = yv.min(); xc = int(np.median(xv[yv < yc + 8])); sang = al & (r[..., 2] >= r[..., 0] - 8) & (r.min(-1) > 118); hop = hop or (slice(yc - 20, yc + 26), slice(xc - 44, xc + 8)); bad = np.zeros(al.shape, bool); key = r[..., 0] // 10 * 4096 + r[..., 1] // 10 * 64 + r[..., 2] // 10
    for w in np.unique(key[sang]):
        L, n = nd.label((key == w) & sang, O); z = np.bincount(L.ravel(), minlength=n + 1); z[0] = 0
        for h in np.nonzero(z >= 34)[0]:
            m = L == h; mh = m[hop].sum()
            if mh < m.sum() or (mh and m.sum() > 330): bad |= m
    if bad.any(): giu = np.zeros_like(bad); giu[hop] = 1; bad = nd.binary_dilation(bad, O, 60, mask=(sang & ~giu) | bad)
    do_ = al & (r[..., 0] > 100) & (r[..., 1] < 62) & (r[..., 2] < 75); u = math.radians(g); dx, dy = math.sin(u), -math.cos(u); yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]; s = (x - xx) * dx + (y - yy) * dy; t = abs((xx - x) * dy - (yy - y) * dx); luoi = (s > -8) & (s < 25) & (t < 9); o = a.copy(); o[bad | do_ | luoi] = 0
    vm = nd.binary_dilation(bad, O, 1) & (r.max(-1) < 125) & al & ~nd.binary_dilation(al & ~bad & (r.max(-1) >= 125), O, 1); o[vm] = 0; L, n = nd.label(o[..., 3] > 0, O); z = np.bincount(L.ravel(), minlength=n + 1); z[0] = 0; o[L != z.argmax()] = 0; return o
def mot(v):
    c, k = v; s = SEED.get(c, 1); a = np.array(Image.open(f'{G}{c}/east_{s}/{k:02d}.png').convert('RGBA'))
    if (c, k) in CAT: x0, y0, x1, y1 = CAT[(c, k)]; a[y0:y1, x0:x1] = 0
    if k in VET.get(c, {}):
        x, y, g = VET[c][k]; o_ = don(a, x, y, g)
        if (c, k) in CHUM: x0, y0, x1, y1 = CHUM[(c, k)]; o_[y0:y1, x0:x1] = a[y0:y1, x0:x1]
        if (c, k) in TIM: q_ = o_[..., :3].astype(int); t_ = (np.abs(q_ - (75, 75, 104)).sum(-1) < 26) & (o_[..., 3] > 0); t_[:TIM[(c, k)]] = 0; L, n = nd.label(t_, O); z = np.bincount(L.ravel(), minlength=n + 1); z[0] = 0; o_[nd.binary_dilation(z[L] > 20, O)  & (o_[..., :3].max(-1) < 125)] = 0; L, n = nd.label(o_[..., 3] > 0, O); z = np.bincount(L.ravel(), minlength=n + 1); z[0] = 0; o_[L != z.argmax()] = 0
        o = Image.fromarray(o_); T = dan_thuong(o.size, x, y, g); sai = 0
        if (c, k) in CHAN: j, dx, *yc_ = CHAN[(c, k)]; w = Image.fromarray(np.array(Image.open(f'{G}{c}/sach/{j:02d}.png'))) if os.path.exists(f'{G}{c}/sach/{j:02d}.png') else o; w = np.array(w); w[:yc_[0] if yc_ else 182] = 0; n_ = Image.new('RGBA', o.size); n_.paste(Image.fromarray(w), (dx, 0)); T.alpha_composite(n_) if 0 else None; n_.alpha_composite(T); T = n_
        T.alpha_composite(o); a = np.array(T)
    else:
        L, n = nd.label(a[..., 3] > 0, O); z = np.bincount(L.ravel(), minlength=n + 1); z[0] = 0; a[L != z.argmax()] = 0; x, y, g, sai = (*CHOT[(c, k)], 0) if (c, k) in CHOT else do(a)
    os.makedirs(f'{G}{c}/sach', exist_ok=True); Image.fromarray(a).save(f'{G}{c}/sach/{k:02d}.png'); u = math.radians(g); return c, k, [round(x - 56 * math.sin(u), 1), round(y + 56 * math.cos(u), 1), round(float(sai), 1), int(g)]
if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    C = sorted(c for c in os.listdir(G) if len(c) == 2 and c != 'n4' and (sys.argv[1:2] != ['chi'] or c in sys.argv[2].split(','))); T = [(c, k) for c in C for k in range(21)]
    with ProcessPoolExecutor(10) as ex: R = list(ex.map(mot, T, chunksize=4))
    if CHAN: R = [mot(v[:2]) if v[:2] in CHAN else v for v in R]
    K = {}; [K.setdefault(c, []).append(q) for c, k, q in R]
    for c, q in K.items(): json.dump(q, open(f'{G}{c}/sach/kiem.json', 'w')); print(c, ' '.join(f'{i}:{v[3]}/{v[2]:.0f}' for i, v in enumerate(q)))
    def bang(L, ra, cot=8):
        V = Image.new('RGB', (cot * 260, -(-len(L) // cot) * 210), (64, 78, 60)); d = ImageDraw.Draw(V)
        for i, (c, k) in enumerate(L): a = Image.open(f'{G}{c}/sach/{k:02d}.png').crop((26, 66, 226, 226)).resize((260, 208), 0); X, Y = i % cot * 260, i // cot * 210; V.paste(a, (X, Y), a); q = K[c][k]; u = math.radians(q[3]); f = lambda s: (X + (q[0] + s * math.sin(u) - 26) * 1.3, Y + (q[1] - s * math.cos(u) - 66) * 1.3); d.line((*f(0), *f(56)), fill='cyan') if 'do' in sys.argv else None; d.text((X + 3, Y + 2), f'{c}/{k}', fill='yellow')
        V.save(ra)
    bang([(c, k) for c in VET if c in C for k in VET[c]], G + 'soi_vet.png', 4); bang([(c, k) for c in C for k in (0, 2, 4, 6, 9, 14)], G + 'soi_do.png', 12) if 'do' in sys.argv else None
