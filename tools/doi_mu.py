"""Mũ: AI vẽ một lần đủ 5 hướng trên một người, tách ra thành món riêng rồi đội lên phôi của mọi nhân vật (gen_ai/trang_bi/phoi/<tên>_di.png). Máy chỉ cắt, đặt chỗ.
   python tools/doi_mu.py ve <mũ> <seed>     (10 lượt, 5 hướng rìu nam + 4 hướng đàn nữ)"""
import os, sys; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image
T = 'gen_ai/trang_bi/mu/'; HU = ['south', 'south-west', 'west', 'north-west', 'north']; MAU = [('tho_riu', h) for h in HU] + [('tho_dan_nu', h) for h in ('south', 'south-west', 'west', 'north')]
MU = {'dau_lap': 'The character now wears a wide conical East Asian warrior hat (dau lap, bamboo douli hat) lacquered deep black, with a crisp gold metal rim along the brim, thin gold ribs running to a small gold finial on the pointed top, and one short dark red silk tassel hanging from the brim behind the ear. '
      'The hat sits low and level on the brow, slightly wider than the shoulders, and completely covers the top of the head: hair bun, ponytail base, crown and hair ribbon are hidden under it. The face below the brim stays exactly the same and clearly visible. Same hat, same size in every frame, seen from the matching direction. '
      'Keep the face, the lower hair, the clothes, the body, the pose and the pixel art style exactly the same. No weapon.'}


def xoay(t, h):
    import nhan_vat_pixellab as n; r = f'gen_ai/ve_lai/{t}/dl'; r = r if os.path.isdir(r) else n.BO[t]['dl']
    return Image.open(f"{r}/{'Khong_vu_khi' if os.path.isdir(r + '/Khong_vu_khi') else 'Mat_moi_C'}/rotations/{h}.png").convert('RGBA')


def o80(a): b = a.getbbox(); W = Image.new('RGBA', (80, 80)); W.paste(a.crop(b), (40 - (b[2] - b[0]) // 2, 79 - (b[3] - b[1]))); return W


def ve(mu, seed):
    import cuoi_ngua_ai as ai; from thay_ao import cho_job
    d = f'{T}{mu}_{seed}/'; os.makedirs(d, exist_ok=True); u = []
    for t, h in MAU: p = f'{d}goc_{t}_{h}.png'; o80(xoay(t, h)).save(p); u.append(ai.tai_len(p))
    t = ai.mcp('edit_image', dict(image_urls=u, description=MU[mu], width=80, height=80, seed=int(seed), no_background=True)); j = cho_job(t)
    if not j: raise SystemExit(t[:600])
    open(d + 'job.txt', 'w').write(j); ai.cho_xong(j, d + '_{}.png', len(MAU))
    for i, (t, h) in enumerate(MAU): os.replace(f'{d}_{i}.png', f'{d}{t}_{h}.png')
    bang(f'{mu}_{seed}', d + 'soi.png')


def bang(b, ra):
    W = Image.new('RGB', (9 * 210, 2 * 320), (64, 78, 60))
    for i, (t, h) in enumerate(MAU):
        for j, p in enumerate((f'goc_{t}_{h}', f'{t}_{h}')): a = Image.open(f'{T}{b}/{p}.png').convert('RGBA').resize((320, 320), 0); W.paste(a.crop((55, 0, 265, 320)), (i * 210, j * 320), a.crop((55, 0, 265, 320)))
    W.save(ra)


from functools import lru_cache
from scipy import ndimage as nd
from gom_phoi import TEN
K3 = np.ones((3, 3)); hang = {('dung', 'north'): 0, ('dung', 'south'): 1, ('dung', 'west'): 2, ('di', 'north'): 3, ('di', 'south'): 4, ('di', 'west'): 5, ('dung', 'south-west'): 9, ('dung', 'north-west'): 10, ('di', 'south-west'): 11, ('di', 'north-west'): 12}
def vang(q): r, g, b = [q[..., i].astype(int) for i in range(3)]; return (q[..., 3] > 128) & (r > 150) & (g > 100) & (b < 170) & (r - b > 45)
def da(q): r, g, b = [q[..., i].astype(int) for i in range(3)]; return (q[..., 3] > 128) & (r > 200) & (g > 130) & (b > 95) & (r - b > 30) & (r - b < 120) & (r - g > 22)


@lru_cache(None)
def mu(b, h):      # (ảnh mũ, mép dưới vành theo cột, tâm vành x, đáy vành y) lấy từ hình rìu nam đội mũ
    q = np.array(Image.open(f'{T}{b}/tho_riu_{h}.png').convert('RGBA')); v = vang(q); w = v.sum(1); tren = np.nonzero((q[..., 3] > 128).any(1))[0][0]; y0 = tren + 16 + int(np.argmax(w[tren + 16:tren + 25])); co = np.nonzero((q[y0 - 3:y0 + 1, :, 3] > 128).any(0))[0]; x0, x1 = co[0], co[-1]
    day = np.full(80, -1.)
    for x in range(x0, x1 + 1): c = np.nonzero(v[y0 - 5:y0 + 3, x])[0]; day[x] = y0 - 5 + c[-1] if len(c) else np.nan
    k = np.arange(x0, x1 + 1); d = day[k]; ok = ~np.isnan(d); d = np.interp(k, k[ok], d[ok]); d = np.maximum(d, nd.median_filter(d, 9)); d = nd.median_filter(d, 5); day[:] = -1; day[k] = np.round(d)
    yy = np.mgrid[:80, :80][0]; m = (q[..., 3] > 0) & (day[None, :] > 0) & ((yy <= day[None, :]) | ((yy == day[None, :] + 1) & (q[..., :3].max(-1) < 70))); m &= ~(da(q) & (yy > day[None, :] - 1) & ~v)
    tua = np.zeros_like(m); r, g, bb = [q[..., i].astype(int) for i in range(3)]; do = (q[..., 3] > 128) & (yy > day[None, :] - 1) & (yy < y0 + 18) & (day[None, :] > 0)
    benx = np.arange(80); xa = np.abs(benx - (x0 + x1) / 2) > 15; do &= xa[None, :] if h != 'west' else False; lb, n = nd.label(do & (((r > 80) & (g < 90)) | (r + g + bb < 130) | v), K3); s = np.bincount(lb.ravel()); s[0] = 0
    if n and h != 'west': tua = nd.binary_dilation(lb == s.argmax(), K3) & (q[..., 3] > 0) & do
    m |= tua; a = q.copy(); a[~m] = 0; return a, day, (x0 + x1) / 2, y0


def mat(q, h):      # điểm mốc đầu trên hình đứng yên: (x giữa đầu, y cằm)
    ys, xs = np.nonzero(q[..., 3] > 128); t = ys.min(); m = da(q); m[t + 48:] = False; m[:t + 8] = False; lb, n = nd.label(m, K3); s = np.bincount(lb.ravel()); s[0] = 0
    f = lb == s.argmax(); y, x = np.nonzero(f); return x.min(), x.max(), y.min(), y.max(), int(s.max())
CHINH = {}      # (tên, hướng) hoặc tên -> chỉnh tay (dx, dy) sau khi soát
MOC_TAY = {('thuy_truong_nu', 'south'): (34, 46, 32, 44), ('thuy_truong_nu', 'south-west'): (28, 40, 32, 44), ('thuy_truong_nu', 'west'): (27, 34, 32, 43)}      # (tên, hướng) -> (mép trước mặt, mép sau mặt, trán, cằm) khi máy không nhận ra mặt


def giua_dau(q, cam): a = q[max(0, cam - 18):cam - 5, :, 3] > 128; k = np.nonzero(a.any(0))[0]; w = a.sum(0); return float((np.arange(len(w)) * w).sum() / w.sum())


@lru_cache(None)
def dat(t, h):      # chỗ đặt góc ảnh mũ (80x80) so với hình đứng yên của t (80x80, chân ở đáy)
    f = lambda t_, h_: MOC_TAY.get((t_, h_)) or mat(np.array(o80(xoay(t_, h_))), h_); d = CHINH.get((t, h), CHINH.get(t, (0, 0)))
    if h in ('south', 'south-west', 'west'):
        a, m = f(t, h), f('tho_riu', h); dx = a[0] - m[0] if h == 'west' else (a[0] + a[1] - m[0] - m[1]) / 2; dy = a[3] - m[3]
    else:
        a, m = f(t, 'south'), f('tho_riu', 'south'); dy = a[3] - m[3]; dx = giua_dau(np.array(o80(xoay(t, h))), a[3]) - giua_dau(np.array(o80(xoay('tho_riu', h))), m[3])
    return int(round(dx)) + d[0], int(dy) + d[1]


def doi(q, b, h, X, Y, ngoai=None):      # q: thân (RGBA mảng), mũ đặt góc ở (X, Y): giấu tóc phía trên vành rồi đặt mũ
    a, day, cx, y0 = mu(b, h); H, W = q.shape[:2]; r = q.copy(); yy = np.mgrid[:H, :W][0]; k = np.arange(80); v = day > 0; m = np.full(W, float(Y + y0))
    for x in k[v]:
        if 0 <= x + X < W: m[x + X] = Y + day[x]
    r[yy <= m[None, :]] = 0; lb, n = nd.label(r[..., 3] > 128, K3); s = np.bincount(lb.ravel()); s[0] = 0; cao = nd.minimum(yy, lb, range(n + 1)) if n else np.zeros(1); cao = np.asarray(cao); r[(lb != s.argmax()) & (cao[lb] < Y + y0 + 8) & ~((s[lb] >= 45) & (cao[lb] <= Y + y0 + 3))] = 0      # chỏm tóc rời phía sau thì bỏ
    lb, n = nd.label(r[..., 3] > 128, K3); s = np.bincount(lb.ravel()); s[0] = 0; mep = X + k[v][-1] - 2      # đuôi tóc thả dưới vành: nép vào trong mép vành
    for i in range(1, n + 1):
        if i != s.argmax() and s[i] >= 45:
            c = lb == i; ys, xs = np.nonzero(c); t = xs[ys <= ys.min() + 3].max() - mep
            if ys.min() <= Y + y0 + 4 and t > 0: L = r.copy(); L[~c] = 0; r[c] = 0; L = np.roll(L, -int(t), 1); z = (L[..., 3] > 0) & (r[..., 3] == 0); r[z] = L[z]
    ys, xs = np.nonzero(a[..., 3] > 0); y, x = ys + Y, xs + X; o = (y >= 0) & (y < H) & (x >= 0) & (x < W); r[y[o], x[o]] = a[ys[o], xs[o]]; return r


@lru_cache(None)
def tam(t): return tuple(np.array(Image.open(p).convert('RGBA')) for p in (f'gen_ai/trang_bi/phoi/{t}_di.png', f'nhan_vat/{t}_di_chuyen_8h.png'))


@lru_cache(None)
def theo(t, bo, h):      # (có lật không, chỗ góc ảnh 80x80 của hình đứng yên trong từng ô): dò theo phần đầu
    from gom_phoi import cho, lech
    P = tam(t)[0]; O = P.shape[1] // 16; r = hang[bo, h]; q0 = np.array(o80(xoay(t, h))); cam = (MOC_TAY.get((t, 'south')) or mat(np.array(o80(xoay(t, 'south'))), 'south'))[3]; tot = None
    for lat in (False, True) if h[:5] == 'north' else (False,):
        q = q0[:, ::-1].copy() if lat else q0.copy(); q[:max(0, cam - 20)] = 0; q[cam + 3:] = 0; L = []; goi = None; e = 0
        for c in range(16):
            o = P[r * O:r * O + O, c * O:c * O + O]
            v = cho(o, q) if goi is None else min((lech(o, q, goi[0] + dx, goi[1] + dy) + .004 * (abs(dx) + abs(dy)), goi[0] + dx, goi[1] + dy) for dx in range(-4, 5) for dy in range(-4, 5)); goi = v[1:]; e += v[0]; L.append(goi)
        if tot is None or e < tot[0]: tot = (e, lat, L)
    V = np.array(tot[2]); mx = np.median(V[:, 0]); x = nd.median_filter(V[:, 0], 5, mode='wrap').clip(mx - 1, mx + 1); y = nd.median_filter(V[:, 1], 3, mode='wrap')      # đầu không lắc ngang quá 1 điểm; bỏ khung dò nhầm
    return tot[1], [(int(i), int(j)) for i, j in zip(x, y)], tot[0] / 16


def o_nguoi(t, b, bo, h, c, doi_=True):      # một ô: phôi + vũ khí của người đó + mũ
    P, G_ = tam(t); O = P.shape[1] // 16; r = hang[bo, h]; k = (slice(r * O, r * O + O), slice(c * O, c * O + O)); p, g = P[k].copy(), G_[k]; co = p[..., 3] > 128
    vk = (g[..., 3] > 128) & (~co | (np.abs(g[..., :3].astype(int) - p[..., :3]).sum(-1) > 24)); lb, n = nd.label(vk, K3); sz = np.bincount(lb.ravel()); sz[0] = 0; vk &= sz[lb] >= 24; V = g.copy(); V[~vk] = 0; sau = h[:5] != 'north'; A = Image.new('RGBA', (O, O)); 
    if sau: A.alpha_composite(Image.fromarray(V))
    if doi_:
        lat, L, _ = theo(t, bo, h); X, Y = dat(t, h); X, Y = (L[c][0] - X if lat else L[c][0] + X), L[c][1] + Y; f = (lambda z: z[:, ::-1]) if lat else (lambda z: z); Z = O - 80 - X if lat else X
        n = f(doi(f(p).copy(), b, h, Z, Y)); a = mu(b, h)[0]; M = Image.new('RGBA', (O, O)); M.paste(Image.fromarray(a.copy()), (Z, Y)); M = Image.fromarray(f(np.array(M)).copy()); A.alpha_composite(Image.fromarray(n.copy()))
    else: A.alpha_composite(Image.fromarray(p))
    if not sau: A.alpha_composite(Image.fromarray(V))
    if doi_: A.alpha_composite(M)
    return A


CX, CY = 112, 104; NHAN = {'kim_kiem_nam': 'Kiếm nam', 'kim_kiem': 'Kiếm nữ', 'kim_giao': 'Giáo nam', 'kim_giao_nu': 'Giáo nữ', 'moc_cung': 'Cung nam', 'moc_cung_nu': 'Cung nữ', 'moc_gay_nam': 'Gậy nam', 'moc_gay': 'Gậy nữ', 'thuy_truong': 'Trượng nam', 'thuy_truong_nu': 'Trượng nữ', 'thuy_quat_nam': 'Quạt nam', 'thuy_quat': 'Quạt nữ', 'hoa_dai_dao': 'Đao nam', 'hoa_dai_dao_nu': 'Đao nữ', 'hoa_tieu4_nam': 'Phi tiêu nam', 'hoa_tieu4': 'Phi tiêu nữ', 'tho_riu': 'Rìu nam', 'tho_riu_nu': 'Rìu nữ', 'tho_dan_nam': 'Đàn nam', 'tho_dan_nu': 'Đàn nữ'}
def mot_nguoi(a):      # các ô của một người theo thứ tự kịch bản
    t, b, KB = a; ra = []
    for bo, h, c, d_ in KB:
        A = o_nguoi(t, b, bo, h, c, d_); O = A.width; x, y = O // 2 - CX // 2, O // 2 + 32 + 6 - CY; W = Image.new('RGBA', (CX, CY)); W.paste(A.crop((x, y, x + CX, y + CY)), (0, 0)); ra.append(W)
    return ra


def do_mot(t):
    ra = []
    for h in HU: lat, L, e = theo(t, 'di', h); D = np.abs(np.diff(np.array(L + L[:1]), axis=0)); ra.append(f'{h[:1]}{h.split("-")[1][:1] if "-" in h else ""} lệch {e:.2f} nhảy {D.max(0).tolist()}')
    return t + ': ' + ' | '.join(ra)


def do():      # mũ có bám đầu không: độ lệch khi dò đầu và bước nhảy lớn nhất giữa hai khung
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(3) as ex: print('\n'.join(ex.map(do_mot, TEN)))


def gif(b, chon=None, ra=None):
    from concurrent.futures import ProcessPoolExecutor
    from PIL import ImageDraw, ImageFont
    KB = [('di', 'south', c, False) for c in range(16)] + [('di', h, c, True) for h in HU for c in range(16)]; KB = [KB[int(x)] for x in chon.split(',')] if chon else KB
    with ProcessPoolExecutor(4) as ex: A = list(ex.map(mot_nguoi, [(t, b, KB) for t in TEN]))
    F = ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf', 17); R = []
    for k in range(len(KB)):
        W = Image.new('RGB', (5 * CX * 2, 4 * (CY * 2 + 8)), (64, 78, 60)); d = ImageDraw.Draw(W)
        for i, t in enumerate(TEN): im = A[i][k].resize((CX * 2, CY * 2), 0); x, y = i % 5 * CX * 2, i // 5 * (CY * 2 + 8); W.paste(im, (x, y + 8), im); d.text((x + 8, y + 4), NHAN[t], font=F, fill='white')
        R.append(W)
    if ra:
        for j, W in enumerate(R): W.save(ra.replace('.png', f'_{j}.png'))
        return
    q = [x.quantize(160, dither=0) for x in R]; f = 'gen_ai/trang_bi/minh_hoa/mot_mu_20_nguoi.gif'; q[0].save(f, save_all=True, append_images=q[1:], duration=70, loop=0); print(f, len(q), os.path.getsize(f))


def soi(b, ra):
    W = Image.new('RGB', (20 * 116, 5 * 124), (64, 78, 60))
    for i, t in enumerate(TEN):
        for j, h in enumerate(HU):
            G_ = np.zeros((124, 116, 4), np.uint8); G_[40:120, 18:98] = np.array(o80(xoay(t, h))); X, Y = dat(t, h); im = Image.fromarray(doi(G_, b, h, X + 18, Y + 40)); W.paste(im, (i * 116, j * 124), im)
    W.save(ra)
if __name__ == '__main__': globals()[sys.argv[1]](*sys.argv[2:])
