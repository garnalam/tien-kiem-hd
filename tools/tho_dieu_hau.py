"""Diều hâu Milvus migrans (loài chim săn mồi thường gặp trên cao nguyên đất vàng, đuôi chẻ nông) -> canh/tho/sinh_vat/dieu_hau.obj + .png
   py -X utf8 tools/tho_dieu_hau.py   Cánh lấy từ ảnh PixelLab canh_dieu.png, thân, đầu, đuôi dựng khối. Khớp với canh/khong_khi/hai_au.gdshader (COLOR.g = 1 là cánh)."""
import os, math
import numpy as np
from PIL import Image, ImageDraw
R = 'canh/tho/sinh_vat/'; os.makedirs(R, exist_ok=True)
c = Image.open('gen_ai/ban_do/tho/cao_nguyen_gio/ai/canh_dieu.png').convert('RGBA'); a = np.array(c); a[a[..., 3] < 128] = 0; W = a.shape[1]; cot = np.flatnonzero((a[..., 3] > 0).any(0)); g0, g1 = cot.min(), cot.max() + 1; giua = (g0 + g1) / 2
b = a.copy(); x = np.abs(np.arange(W) + .5 - giua); ng = b[:, x > 11]; r = np.flatnonzero((ng[..., 3] > 0).any(1)); b[:r.min()] = 0; b[r.max() + 1:] = 0
b[r.min():r.min() + 9, x < 10] = 0; canh = Image.fromarray(b[r.min():r.max() + 1, g0:g1]); W, H = canh.size; print('canh', canh.size)
tam = Image.new('RGBA', (128, 64)); tam.paste(canh, (0, 0)); g = ImageDraw.Draw(tam); N1, N2, N3, NS = (72, 50, 42, 255), (54, 38, 36, 255), (98, 70, 52, 255), (168, 134, 98, 255)
g.rectangle([0, 34, 47, 57], fill=N1); [g.point((i, j), fill=N2 if (i * 7 + j * 3) % 5 else N3) for i in range(48) for j in range(39, 58) if (i + 2 * j) % 4 == 0]; g.rectangle([0, 34, 47, 38], fill=NS); [g.point((i, 38), fill=N1) for i in range(0, 48, 2)]      # đầu nhạt hơn thân
for q in (14, 32): g.rectangle([q, 36, q + 1, 37], fill=(26, 20, 20, 255))
for y, m in enumerate(((214, 178, 84), (214, 178, 84), (60, 54, 56), (40, 36, 40), (40, 36, 40), (30, 26, 30), (30, 26, 30), (30, 26, 30))): g.rectangle([52, 34 + y, 60, 34 + y], fill=(*m, 255))
g.rectangle([66, 34, 98, 52], fill=N1); [g.line([66, y, 98, y], fill=N2) for y in (39, 43, 47)]; [g.line([q, 34, q, 52], fill=N3) for q in (70, 76, 82, 88, 94)]; g.rectangle([66, 50, 98, 52], fill=NS); tam.save(R + 'dieu_hau.png'); TW, TH = tam.size
V, T, N, F, C = [], [], [], [], []
def o_luoi(h, c, k0=0): return [t for i in range(h - 1) for j in range(c - 1) for t in ((k0 + i * c + j, k0 + (i + 1) * c + j, k0 + (i + 1) * c + j + 1), (k0 + i * c + j, k0 + (i + 1) * c + j + 1, k0 + i * c + j + 1))]
SAI = 1.72; px = SAI / (W / 2); gz = H * .46
for s in (1, -1):                                                                           # hai cánh, đốt ở khuỷu .66
    k0 = len(V); X = sorted({*np.linspace(.04, .66, 5), *np.linspace(.66, SAI - .01, 8)})
    for i in range(5):
        for x in X: v = i / 4 * (H - 1); V.append((s * x, .05, (v - gz) * px)); T.append(((W / 2 + s * x / px) / TW, (v + .5) / TH)); N.append((0, 1, 0)); C.append((0, 1, 0))
    f = o_luoi(5, len(X), k0); F += f if s > 0 else [(p, r_, q) for p, q, r_ in f]
P = [(-.62, .04, .03), (-.57, .085, .03), (-.48, .105, .03), (-.38, .11, .02), (-.24, .14, .0), (-.06, .165, -.01), (.14, .15, -.01), (.32, .10, .0), (.46, .055, .02)]; n = 12; k0 = len(V)
for i, (z, r_, y) in enumerate(P):
    for j in range(n + 1): t = 2 * math.pi * j / n; V.append((r_ * -math.sin(t), y - r_ * .86 * math.cos(t), z)); T.append(((.5 + 47 * j / n) / TW, (34.5 + 23 * i / (len(P) - 1)) / TH)); N.append((-math.sin(t), -math.cos(t), 0)); C.append((0, 0, 0))
F += o_luoi(len(P), n + 1, k0); k0 = len(V)
for i, (z, r_) in enumerate(((-.60, .046), (-.68, .034), (-.73, .018), (-.72, .004))):         # mỏ quặp
    for j in range(7): t = 2 * math.pi * j / 6; V.append((r_ * -math.sin(t), .03 - r_ * .9 * math.cos(t) - (0, .005, .022, .06)[i], z)); T.append(((53 + 6 * j / 6) / TW, (34.5 + 7 * i / 3) / TH)); N.append((-math.sin(t), -math.cos(t), 0)); C.append((0, 0, 0))
F += o_luoi(4, 7, k0); k0 = len(V)
for i, (z, r_) in enumerate(((.34, .08), (.66, .17), (1.02, .30))):                             # đuôi chẻ nông: hai mép dài hơn giữa
    for j in range(7): q = j / 6 * 2 - 1; V.append((q * r_, .03 - .02 * abs(q), z - (.13 * (1 - abs(q)) if i == 2 else 0))); T.append(((66.5 + 31 * j / 6) / TW, (34.5 + 17 * i / 2) / TH)); N.append((0, 1, 0)); C.append((0, 0, 0))
F += o_luoi(3, 7, k0)
with open(R + 'dieu_hau.obj', 'w', newline='\n') as o:
    for p, m in zip(V, C): o.write('v %.4f %.4f %.4f %.2f %.2f %.2f\n' % (*p, *m))
    for t in T: o.write('vt %.5f %.5f\n' % (t[0], 1 - t[1]))
    for q in N: o.write('vn %.3f %.3f %.3f\n' % tuple(np.asarray(q) / (np.linalg.norm(q) + 1e-9)))
    for f in F: o.write('f ' + ' '.join(f'{j + 1}/{j + 1}/{j + 1}' for j in f) + '\n')
print('dieu hau', len(F), 'tam giac')
