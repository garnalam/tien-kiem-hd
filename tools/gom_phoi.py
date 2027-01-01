"""Gom phôi tay không của 20 nhân vật (đứng, đi, chạy, 5 hướng) từ hình gốc không vũ khí đã vẽ sẵn: dò từng ô của tấm đang dùng trong game, tìm đúng khung gốc và đúng chỗ đặt.
   python tools/gom_phoi.py gom [tên,...]   -> gen_ai/trang_bi/phoi/<tên>_di.png (cùng cỡ, cùng thứ tự ô với nhan_vat/<tên>_di_chuyen_8h.png)"""
import json, os, sys; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image
RA = 'gen_ai/trang_bi/phoi/'; HUONG = ['north', 'south', 'west']; CHEO = ['south-west', 'north-west']; BO = ['dung', 'di', 'chay']
TEN = 'kim_kiem_nam kim_kiem kim_giao kim_giao_nu moc_cung moc_cung_nu moc_gay_nam moc_gay thuy_truong thuy_truong_nu thuy_quat_nam thuy_quat hoa_dai_dao hoa_dai_dao_nu hoa_tieu4_nam hoa_tieu4 tho_riu tho_riu_nu tho_dan_nam tho_dan_nu'.split()


def nguon(t):
    d = f'gen_ai/ve_lai/{t}/dl'
    if not os.path.isdir(d): import nhan_vat_pixellab as n; d = n.BO[t]['dl']
    ds = [f'{d}/{s}/animations' for s in ('Khong_vu_khi', 'Mat_moi_C') if os.path.isdir(f'{d}/{s}/animations')]; c = f'gen_ai/ve_lai/{t}/cheo/dl'
    return ds, [f'{c}/{s}/animations' for s in os.listdir(c) if os.path.isdir(f'{c}/{s}/animations')]


def khung(ds, h):
    L = []
    for d in ds:
        for a in sorted(os.listdir(d)):
            p = f'{d}/{a}/{h}'
            if os.path.isdir(p) and a.split('_')[0] in ('dung8', 'di16', 'chay16', 'lai', 'di', 'chay'): L += [(f'{a}/{f}', np.array(Image.open(f'{p}/{f}').convert('RGBA'))) for f in sorted(os.listdir(p)) if f.endswith('.png')]
    return L


def lech(o, q, X, Y):      # tỉ lệ điểm của phôi q không khớp ô o khi đặt q ở (X, Y)
    ys, xs = np.nonzero(q[..., 3] > 127); y, x = ys + Y, xs + X; H, W = o.shape[:2]; k = (y >= 0) & (y < H) & (x >= 0) & (x < W)
    if k.mean() < .97: return 1.
    e = np.abs(o[y[k], x[k], :3].astype(int) - q[ys[k], xs[k], :3]).sum(-1); return float(((e > 24) | (o[y[k], x[k], 3] < 128)).mean())


def cho(o, q):      # chỗ đặt khớp nhất, dò bằng tương quan nhanh
    H = max(o.shape[0], q.shape[0]) * 2; f = lambda a, b: np.fft.rfft2(a, (H, H)); s = 0
    for c in range(3): A = np.where(o[..., 3] > 127, o[..., c] - 110., 0); B = np.where(q[..., 3] > 127, q[..., c] - 110., 0); s = s + np.fft.irfft2(f(A, 0) * np.conj(f(B, 0)), (H, H))
    t = []
    for i in np.argsort(-s.ravel())[:6]: y, x = divmod(int(i), H); y, x = (y - H if y > H // 2 else y), (x - H if x > H // 2 else x); t.append((lech(o, q, x, y), x, y))
    return min(t)


def gom1(t):
    os.makedirs(RA, exist_ok=True); g = np.array(Image.open(f'nhan_vat/{t}_di_chuyen_8h.png').convert('RGBA')); O = g.shape[1] // 16; P = np.zeros_like(g); a, b = nguon(t); K = {h: khung(a if h in HUONG else b, h) for h in HUONG + CHEO}; bao = {}
    for r in range(15):
        h = HUONG[r % 3] if r < 9 else CHEO[(r - 9) % 2]; bo = r // 3 if r < 9 else (r - 9) // 2; L = K[h]; dau = ('dung', 'di', 'chay')[bo]; L = [x for x in L if x[0].startswith(dau) or x[0].startswith('lai')] or L; te = []; goi = None; thu = False
        for c in range(16):
            o = g[r * O:r * O + O, c * O:c * O + O]
            if o[..., 3].max() == 0: continue
            tot = None
            if goi: tot = min((lech(o, q, goi[0] + dx, goi[1] + dy), goi[0] + dx, goi[1] + dy, i) for i, (_, q) in enumerate(L) for dx in (0, -1, 1) for dy in (0, -1, 1))
            if (tot is None or tot[0] > .25) and not thu:      # hướng này trong game có thể là bản lật: so cả hai chiều rồi chọn một
                thu = True; v0 = min(cho(o, q)[0] for _, q in L[::4]); L2 = [(k_ + ' lật', q[:, ::-1]) for k_, q in L]; v1 = min(cho(o, q)[0] for _, q in L2[::4])
                if v1 < v0 - .1: L = L2; tot = None
            if tot is None or tot[0] > .5: v = [(*cho(o, q), i) for i, (_, q) in enumerate(L)]; w = min(v); tot = w if tot is None or w[0] < tot[0] else tot
            e, x, y, i = tot; goi = (x, y); q = L[i][1]; te.append(round(e, 2)); ys, xs = np.nonzero(q[..., 3] > 0); yy, xx = ys + y, xs + x; k = (yy >= 0) & (yy < O) & (xx >= 0) & (xx < O); P[r * O + yy[k], c * O + xx[k]] = q[ys[k], xs[k]]
        bao[f'{BO[bo]} {h}'] = max(te) if te else None
    Image.fromarray(P).save(f'{RA}{t}_di.png'); return t, bao


def gom(chon=None):
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(5) as ex:
        for t, b in ex.map(gom1, chon.split(',') if chon else TEN): print(t, ' '.join(f'{k.replace("north", "N").replace("south", "S").replace("west", "W")}={v}' for k, v in b.items()), flush=True)


if __name__ == '__main__': globals()[sys.argv[1]](*sys.argv[2:])
