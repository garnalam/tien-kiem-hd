"""Sinh vat bien cho vung Thuy: luoi ca 3D tu anh nhin ngang, ca duoi, ca chuon tu anh nhin tren, mong bien duoi den 3D.
   py tools/thuy_sinh_vat.py   (o thu muc project)  ->  canh/thuy/sinh_vat/
   Ca dung loai, dung cho o (tra FishBase/Wikipedia 20/12/2026): ca doi Mugil cephalus (ben cang, cua song), ca trich Sardinella gibbosa (ngoai khoi),
   ca thia soc Abudefduf vaigiensis (san ho, ke da), ca buom Chaetodon auriga (san ho, di doi), ca chuon Exocoetidae (ngoai khoi), ca duoi Aetobatus ocellatus (nuoc sau).
   Chim: mong bien duoi den Larus crassirostris."""
import os, math
import numpy as np
from PIL import Image, ImageDraw

A = 'gen_ai/ban_do/thuy/ben_cang/ai/'; R = 'canh/thuy/sinh_vat/'; os.makedirs(R, exist_ok=True)
K_ = 'gen_ai/ban_do/thuy/pho_kenh/ai/'          # nuoc ngot: ca chep Cyprinus carpio (hoang, koi), vit co xanh Anas platyrhynchos, chuon chuon do (Pho Kenh)
anh = lambda t: (lambda i: i.crop(i.getbbox()))(Image.open((A if os.path.exists(A + t + '.png') else K_) + t + '.png').convert('RGBA'))


def obj(ten, V, T, N, F, C=None):
    """F: cac tam giac (chi so); moi dinh mot uv, mot phap tuyen; C = mau dinh"""
    with open(R + ten + '.obj', 'w', newline='\n') as o:
        for i, p in enumerate(V): o.write('v %.4f %.4f %.4f' % tuple(p) + (' %.2f %.2f %.2f' % tuple(C[i]) if C is not None else '') + '\n')
        for t in T: o.write('vt %.5f %.5f\n' % (t[0], 1 - t[1]))
        for n in N: o.write('vn %.3f %.3f %.3f\n' % tuple(np.asarray(n) / (np.linalg.norm(n) + 1e-9)))
        for f in F: o.write('f ' + ' '.join(f'{j + 1}/{j + 1}/{j + 1}' for j in f) + '\n')


def o_luoi(h, c, k0=0): return [t for i in range(h - 1) for j in range(c - 1) for t in ((k0 + i * c + j, k0 + (i + 1) * c + j, k0 + (i + 1) * c + j + 1), (k0 + i * c + j, k0 + (i + 1) * c + j + 1, k0 + i * c + j + 1))]


def ca_ngang(ten, nguon, day_):
    """hai mat ben phong len theo tiet dien bau duc, vay va duoi mong dan o ria; dau quay +X, dai 1"""
    im = anh(nguon); im.save(R + ten + '.png'); a = np.array(im)[..., 3] > 100; w, h = im.size; K, H = 15, 8; V, T, N, F = [], [], [], []
    tr, du = [], []
    for j in range(K):
        x = min(w - 1, round(j / (K - 1) * (w - 1))); c = np.flatnonzero(a[:, max(0, x - 2):x + 3].any(1)); tr.append(c.min() if len(c) else h / 2); du.append(c.max() + 1 if len(c) else h / 2)
    for s in (1, -1):
        k0 = len(V)
        for i in range(H):
            for j in range(K):
                u = j / (K - 1); y = tr[j] + (du[j] - tr[j]) * i / (H - 1); q = 2 * i / (H - 1) - 1
                than = min(1, max(0, (u - .10) / .42)) ** .8 * min(1, max(0, (1.03 - u) / .26)) ** .6; z = s * day_ * than * math.sqrt(max(0, 1 - (q / .92) ** 2)) if abs(q) < .92 else 0
                V.append((u - .5, (h / 2 - y) / w, z)); T.append(((u * (w - 1) + .5) / w, min(h - .5, max(.5, y)) / h)); N.append((.0, -q * .9, s * (1.05 - abs(q) * .5)))
        F += o_luoi(H, K, k0)
    obj(ten, V, T, N, F); print(ten, im.size, len(F))


def ca_tren(ten, im, dai, kx=12, kz=13):
    """tam phang nhin tu tren, dau quay +X; dai = so px bang do dai 1"""
    im.save(R + ten + '.png'); w, h = im.size; V, T, N = [], [], []
    for i in range(kz):
        for j in range(kx): u, v = j / (kx - 1), i / (kz - 1); V.append(((u - .5) * w / dai, 0, (v - .5) * h / dai)); T.append((u, v)); N.append((0, 1, 0))
    obj(ten, V, T, N, o_luoi(kz, kx)); print(ten, im.size)


ca_ngang('ca_doi', 'ca_doi', .085); ca_ngang('ca_trich', 'ca_trich', .070); ca_ngang('ca_thia', 'ca_thia', .080); ca_ngang('ca_buom', 'ca_buom', .060)
ca_ngang('ca_chep', 'ca_chep', .095); ca_ngang('ca_koi', 'ca_koi', .090)
d = anh('ca_duoi').rotate(-90, expand=True); ca_tren('ca_duoi', d, d.height, 14, 13)
d = anh('ca_chuon'); ca_tren('ca_chuon', d, d.width, 8, 15)

# ---------------- mong bien ----------------
c = anh('canh_au'); c = c.resize((c.width // 2, c.height // 2), Image.LANCZOS); a = np.array(c); a[..., 3] = np.where(a[..., 3] > 120, 255, 0); c = Image.fromarray(a); W, H = c.size
tam = Image.new('RGBA', (128, 64)); tam.paste(c, (0, 0)); g = ImageDraw.Draw(tam); print('canh', c.size)
# than: o (0,34) rong 48 (vong quanh: 0 = bung, 24 = lung), cao 24 (dau -> duoi)
TR, XA, XD, BD = (246, 248, 250, 255), (104, 112, 126, 255), (84, 92, 106, 255), (196, 204, 214, 255)
g.rectangle([0, 34, 47, 57], fill=TR); g.rectangle([0, 40, 9, 57], fill=BD); g.rectangle([38, 40, 47, 57], fill=BD)
g.rectangle([15, 43, 32, 53], fill=XA); g.rectangle([17, 42, 30, 42], fill=XA); g.rectangle([20, 45, 27, 52], fill=XD)
for x in (14, 32): g.rectangle([x, 37, x + 1, 38], fill=(40, 36, 30, 255))                       # mat
# mo: o (52,34): vang, vong den, chop do; duoi: o (66,34) 20x16: trang, bang den, vien trang
for y, m in enumerate(((238, 190, 60), (238, 190, 60), (232, 178, 48), (238, 190, 60), (34, 30, 34), (34, 30, 34), (206, 62, 44), (206, 62, 44))): g.rectangle([52, 34 + y, 60, 34 + y], fill=(*m, 255))
g.rectangle([66, 34, 86, 50], fill=TR); g.rectangle([66, 43, 86, 48], fill=(38, 40, 48, 255)); [g.line([x, 34, x, 48], fill=(214, 220, 228, 255)) for x in (70, 74, 78, 82)]
tam.save(R + 'mong_bien.png'); TW, TH = tam.size; V, T, N, F, C = [], [], [], [], []
px = 1.62 / (W / 2); giua = H * .66
for s in (1, -1):                                                                 # hai canh: luoi 13 x 4, dot o khuyu
    k0 = len(V); X = sorted({*np.linspace(.05, .66, 5), *np.linspace(.66, 1.62, 8)})
    for i in range(4):
        for x in X: v = i / 3 * (H - 1); V.append((s * x, .05, (v - giua) * px)); T.append(((W / 2 + s * x / px) / TW, (v + .5) / TH)); N.append((0, 1, 0)); C.append((0, 1, 0))
    f = o_luoi(4, len(X), k0); F += f if s > 0 else [(p, r, q) for p, q, r in f]
P = [(-.50, .035, .03), (-.46, .070, .03), (-.40, .098, .03), (-.32, .102, .02), (-.22, .105, .0), (-.08, .150, -.01), (.10, .158, -.01), (.26, .115, .0), (.40, .062, .02), (.48, .02, .03)]; n = 12; k0 = len(V)
for i, (z, r, y) in enumerate(P):
    for j in range(n + 1): t = 2 * math.pi * j / n; V.append((r * -math.sin(t), y - r * .92 * math.cos(t), z)); T.append(((.5 + 47 * j / n) / TW, (34.5 + 23 * i / (len(P) - 1)) / TH)); N.append((-math.sin(t), -math.cos(t), 0)); C.append((0, 0, 0))
F += o_luoi(len(P), n + 1, k0); k0 = len(V)
for i, (z, r) in enumerate(((-.48, .038), (-.60, .030), (-.66, .020), (-.70, .004))):           # mo
    for j in range(7): t = 2 * math.pi * j / 6; V.append((r * -math.sin(t), .03 - r * .9 * math.cos(t) - (.02 if i == 3 else 0), z)); T.append(((53 + 6 * j / 6) / TW, (34.5 + 7 * i / 3) / TH)); N.append((-math.sin(t), -math.cos(t), 0)); C.append((0, 0, 0))
F += o_luoi(4, 7, k0); k0 = len(V)
for i, (z, r) in enumerate(((.30, .075), (.52, .13), (.72, .20))):                               # duoi xoe quat
    for j in range(5): q = j / 4 * 2 - 1; V.append((q * r, .03 - .02 * abs(q), z - .03 * abs(q))); T.append(((66.5 + 20 * j / 4) / TW, (34.5 + 14.5 * i / 2) / TH)); N.append((0, 1, 0)); C.append((0, 0, 0))
F += o_luoi(3, 5, k0); obj('mong_bien', V, T, N, F, C); print('mong bien', len(F), 'tam giac')
fs = [Image.open(A + f'au_dau_dt/{i}.png').convert('RGBA') for i in range(8)]; b = [min(f.getbbox()[k] for f in fs) if k < 2 else max(f.getbbox()[k] for f in fs) for k in range(4)]; w, h = b[2] - b[0] + 2, b[3] - b[1]
o = Image.new('RGBA', (w * 8, h)); [o.paste(f.crop((b[0] - 1, b[1], b[2] + 1, b[3])), (i * w, 0)) for i, f in enumerate(fs)]; o.save(R + 'mong_dau.png'); print('mong dau', o.size)


# ---------------- nuoc ngot: vit, chuon chuon ----------------
def vit(ten, nguon, cat_duoi=0):
    """nua tren mat nuoc, dau quay +X, dai 1, day phang o y = 0; than tron, dau thuon"""
    im = Image.open(K_ + nguon + '.png').convert('RGBA'); im = im.crop((0, 0, im.width, im.height - cat_duoi)); im = im.crop(im.getbbox()); im.save(R + ten + '.png'); a = np.array(im)[..., 3] > 100; w, h = im.size; K, H = 25, 15; V, T, N, F = [], [], [], []
    for s in (1, -1):
        k0 = len(V)
        for i in range(H):
            y = i / (H - 1) * (h - 1); hg = np.flatnonzero(a[round(y)]); x0, x1 = (hg.min(), hg.max() + 1) if len(hg) else (w / 2, w / 2)
            dau = np.clip((.50 - y / h) / .10, 0, 1); day_ = .20 * (1 - dau) + .085 * dau
            for j in range(K): q = 2 * j / (K - 1) - 1; x = x0 + (x1 - x0) * j / (K - 1); z = s * day_ * math.sqrt(max(0, 1 - q * q)) ** 1.1 * min(1, .55 + i / H); V.append((x / w - .5, (h - y) / w, z)); T.append((min(w - .5, max(.5, x)) / w, (y + .5) / h)); N.append((q * .5, .55, s))
        F += o_luoi(H, K, k0)
    obj(ten, V, T, N, F); print(ten, im.size, len(F))
vit('vit_duc', 'vit_duc'); vit('vit_cai', 'vit_cai', 64 - 46)
d = anh('chuon').rotate(180); d.save(R + 'chuon.png'); w, h = d.size; V, T, N = [], [], []      # dau quay -Z, hai canh hoi vat len
for i in range(5):
    for j in range(7): u, v = j / 6, i / 4; x = (u - .5) * w / h; V.append((x, abs(x) * .22, v - .5)); T.append((u, v)); N.append((0, 1, 0))
obj('chuon', V, T, N, o_luoi(5, 7)); print('chuon', d.size)
