"""Phác chiêu 3 rìu nữ "Lên Mây" NGAY TRÊN MAP THẬT (24/12): hiệu ứng chỉ quanh hai người, trời đất không đổi, người qua lại vẫn thấy map bình thường.
   Cảnh 1 đánh người, cảnh 2 đánh quái. python tools/phac_riu_nu_map.py [khung,.. ảnh soi]"""
import os, sys; sys.path.insert(0, 'tools')
from phac_riu_nu_c8 import *
from phac_riu_nu_c8 import _k, _bong, _nhuom, _dau, _khung_dt
GX, GY = 640, 556; T1, T2 = 2.75, 2.75; NGHI = .3


def nen_map():      # ảnh chụp map; người đứng giữa ảnh được lấp bằng gạch bên cạnh, dời đúng bước gạch từng hàng
    if 'map' not in _k:
        a = np.array(Image.open('gen_ai/tong_hop/nen_thu_pvp.png').convert('RGBA')); o = a.copy()
        for y in range(232, 404):
            d = int(round(.1 * y + 87.5))
            for x in range(546, 754):
                g = 1. if 556 <= x < 744 and 240 <= y < 396 else .5; s = o[y, x - d] if x < 650 else o[y, x + d]; a[y, x] = (g * s + (1 - g) * o[y, x]).astype('uint8')
        _k['map'] = Image.fromarray(a)
    return _k['map']
HUD = [(0, 0, 385, 125), (1135, 0, 1280, 165), (1028, 165, 1272, 278), (0, 590, 355, 712), (355, 635, 925, 720), (1075, 660, 1280, 720)]
def khach(P, ten, hang, k, x, y, lat=0):      # người chơi khác đi ngang
    if ten not in _k: _k[ten] = Image.open(f'nhan_vat/{ten}_di_chuyen.png').convert('RGBA')
    c = _k[ten].crop((k % 16 * 112, hang * 112, k % 16 * 112 + 112, hang * 112 + 112)); c = ImageOps.mirror(c) if lat else c; giua(P, _bong(c, .25), x, y + 3); dan(P, c, x - 112, y - 176)
def qua_lai(P, t, truoc):      # người phía sau trận đánh / phía trước
    v = t - T1; a, b = (425 + 78 * t, 856 - 80 * t) if v < 0 else (392 + 48 * v, 880 - 48 * v)
    if not truoc: khach(P, 'moc_gay_nam', 5, int(t * 14), a, 430, 1); khach(P, 'tho_dan_nu', 5, int(t * 14), b, 470)
    else: khach(P, 'thuy_truong_nu', 2, int(t * 8), 972, 572)
def bong_dat(P, x, z, rong=1.):      # bóng người trên mặt đất: càng cao càng nhỏ và nhạt
    s = _k.setdefault('bd', (lambda q: Image.fromarray(np.dstack([np.zeros(q.shape + (3,), 'uint8'), (np.clip(1 - q, 0, 1) * 190).astype('uint8')])))(np.hypot(*np.meshgrid(np.linspace(-1, 1, 60), np.linspace(-1, 1, 20))) ** 2)); k = 1 - .45 * min(1, z / 300); giua(P, s.resize((int(60 * k * rong), int(20 * k * rong)), 0), x, GY + 2, .8 * k)
R8 = 'gen_ai/ket_qua/tho/rnu8/'
def am(a):      # chỗ tối nâu xám của cuộn mây: nâng lên hồng đào cho sạch, chỗ sáng và đỏ giữ nguyên
    q = np.array(a).astype(float); L = q[..., :3].mean(-1); d = (np.clip((175 - L) / 90, 0, 1) * ((q[..., 0] - q[..., 2]) < 90))[..., None] * .72; q[..., :3] = q[..., :3] * (1 - d) + np.array([246, 196, 158]) * d; return Image.fromarray(q.astype('uint8'))
def hu8(ten, k):      # hiệu ứng vẽ đúng cỡ: chỉ dán, không phóng to thu nhỏ, không xoay lẻ góc
    if ('h8', ten) not in _k: _k[('h8', ten)] = [am(Image.open(f'{R8}d_{ten}/{f}').convert('RGBA')) if ten in ('nol', 'song') else Image.open(f'{R8}d_{ten}/{f}').convert('RGBA') for f in sorted(os.listdir(f'{R8}d_{ten}'))]
    L = _k[('h8', ten)]; return L[int(np.clip(k, 0, len(L) - 1))]
def chay8(P, ten, w, x, y, nhip_=.024, lat=0, up=0, mo=1., dau=0):      # phát một lần từ khung `dau`
    if w < 0: return
    k = dau + int(w / nhip_); n = len(_k.get(('h8', ten)) or [hu8(ten, 0)] and _k[('h8', ten)])
    if k >= n: return
    a = hu8(ten, k); a = ImageOps.mirror(a) if lat else a; a = ImageOps.flip(a) if up else a; giua(P, a, round(x), round(y), mo)
def may(P, i, x, y, w, tan=9.):      # bậc mây: cuộn tụ lại từ tia vàng, tự xoay, rồi bung thành sợi và tan
    if w < 0: return
    a = hu8('bac', 7 - int(w / .018)) if w < .144 else hu8('baoq', int(w * 14) % 8) if w < tan else hu8('bac', int((w - tan) / .035)) if w < tan + .3 else None
    if a is not None: giua(P, ImageOps.mirror(a) if i % 2 else a, round(x), round(y))
def cong_troi(P, w, mo_, dong_, x=GX, day=GY - 142):      # cổng trời hiện sau lưng: mo_ = lúc cửa mở, dong_ = lúc tan thành hạt vàng bay lên
    if w < 0 or w > dong_ + .5: return
    a = hu8('mon', 0 if w < mo_ else 1 + int((w - mo_) / .035) if w < mo_ + .5 else 10 + int((w - mo_) / .05) % 6).crop((24, 24, 168, 168)); q = np.array(a).astype(float); h_, w_ = q.shape[:2]; yy, xx = np.mgrid[:h_, :w_]; q[..., 3] *= np.clip(np.minimum.reduce([xx, w_ - 1 - xx, yy + 6]) / 12, 0, 1)
    hien = em(w / .24); tan = em((w - dong_) / .42); k = 1 - yy / h_; m = np.clip((hien * 1.3 - k) * 5, 0, 1) * np.clip((1.25 - tan * 1.5 - (1 - k) * .25) * 4, 0, 1); g = np.clip(.9 * np.exp(-np.abs(hien * 1.3 - k) / .14) * (hien < 1) + .75 * tan, 0, 1)[..., None]      # hiện dần từ dưới lên, tan êm lên trên (mờ mịn, không rã hạt)
    q[..., :3] = q[..., :3] * (1 - g) + np.array([255, 238, 180]) * g; q[..., 3] *= m
    giua(P, Image.fromarray(q.astype('uint8')), x, day - h_ - 26 * tan)
def cot_sang(P, w, x, tren, dai=.44):      # ánh sáng từ cửa trời đổ xuống chỗ địch rơi
    if not 0 <= w < dai: return
    a = np.array(hu8('cot', int(w * 26) % 8)); h_ = a.shape[0]; cao = min(236, (GY + 16 - tren) // 2 + 20); a = a[242 - cao:242]; k = np.arange(cao)[:, None] / cao; m = np.clip((em(w / .09) * 1.15 - k) * 12, 0, 1) * np.clip(k * 9, 0, 1); hep = em((w - .24) / .2); xx = np.abs(np.arange(a.shape[1]) - 126); m = m * (xx[None] < 60 * (1 - hep) + 1); a[..., 3] = (a[..., 3] * m).astype('uint8'); b = _nhuom(Image.fromarray(a), (255, 232, 150), .42); dan(P, b, round(x) - 252, GY + 16 - 2 * cao)
def no_dat(P, w, x):      # chạm đất: bùng sáng, sóng mây cuộn ra hai bên rồi tan
    chay8(P, 'song', w - .03, x, GY - 26, .036); chay8(P, 'nol', w, x, GY - 88, .034)


HT = [.42, .66, .9, 1.14, 1.38]; CAO = [0, 62, 122, 182, 238, 286]; DAP, DAT = 1.66, 1.88
def bac(i): return GX + (-1) ** i * 14      # tâm bậc mây thứ i
KH = {0: [(0, 1, 19), (.33, 1, 22)], 1: [(0, 1, 25), (.13, 1, 13), (.2, 1, 14)], 2: [(0, 1, 8), (.06, 1, 10), (.13, 1, 12), (.19, 1, 22)], 3: [(0, 1, 31), (.05, 1, 32), (.13, 2, 9), (.19, 2, 8)], 4: [(0, 2, 9), (.08, 2, 10), (.14, 1, 13), (.19, 1, 14)], 5: [(0, 1, 26), (.06, 1, 9), (.12, 2, 33), (.18, 2, 34), (.24, 1, 30)]}
def pvp(P, t):
    n = sum(t >= h for h in HT); g = t - HT[n - 1] if n else 9; ben = 1 if n % 2 == 0 else -1; ch = em(g / .17) if n else 1; b = ben * (2 * ch - 1) if n else 1
    z = CAO[n - 1] + (CAO[n] - CAO[n - 1]) * em(g / .17) + 16 * np.sin(np.pi * np.clip(g / .22, 0, 1)) if n else 0; kc = 60 + 24 * np.sin(np.pi * np.clip(g / .24, 0, 1)); xg, xd = GX - b * kc, GX + b * kc
    if t < .42: xg, xd = bang([(0, 420), (.42, GX - 62)], t), bang([(0, 850), (.42, GX + 62)], t)
    w = t - DAP; g2 = t - DAT; zg = zd = z
    if w >= 0: zd = float(np.interp(w, [0, .04, DAT - DAP, 9], [CAO[5], CAO[5] - 20, 0, 0])); xd = bang([(0, GX + 60), (DAT - DAP, GX + 74), (DAT - DAP + .28, GX + 140), (9, GX + 140)], w); zg = float(np.interp(w, [0, .1, .34, 9], [CAO[5], CAO[5] + 8, 0, 0])); xg = GX - 58
    bong_dat(P, xg, zg); bong_dat(P, xd, zd); cot_sang(P, w - .06, GX + 72, GY - 250)
    for i in range(1, 6):      # thang mây, bậc dưới tan trước; lúc đánh cắm xuống thì cả thang sập theo
        th = HT[i - 1] + .06; [may(P, i + j, bac(i) + c * 66, GY - CAO[i] + 8 + 5 * j, t - th, min(.34, DAP + .02 - th) if i < 5 else DAP + .06 - th) for j, c in enumerate((-1, 1))]
    q = g if n else t; bo, k = [(c, d) for s, c, d in KH[n] if q >= s - 1e-6][-1]; do = n == 4 and g < .06
    if w < 0:
        e = ('chay', int(t * 26)) if t < .3 else ('j1', 4) if n == 0 else ('j1', (9, 10, 11)[min(2, int(g / .055))]) if n == 4 and g < .16 else ('trung2', 2) if g < .05 else ('trung2', 3) if g < .09 else ('j1', 2) if g < .14 else ('j1', 4) if n < 5 and g < .19 else ('j1', 9) if n < 5 else ('trung2', 4)
        lat = b < 0; dich2(P, e, xd, GY - z, lat, .7 * (n > 0 and g < .045 and n != 4), goc=0); nu(P, *((f'd_bay/east_{bo}', k) if n or t > .36 else ('d_keo/east_1', 4 + int(t * 24) % 20)), xg, GY - z, lat, sang=.3 * do, mau=DOH)
        for i, h in enumerate(HT):
            s_ = 1 if i % 2 == 0 else -1; zc = CAO[i] + 74
            if i != 3: chay8(P, 'vet', t - h, GX + 30 * s_, GY - zc, .026, lat=s_ < 0, up=i in (1, 4), dau=1)
            chay8(P, 'no', t - h, GX, GY - zc, .026)
    else:
        dich2(P, ('nga2', 5) if g2 < .09 else ('nga2', 7) if g2 < .16 else ('nga2', 9), xd, GY - zd - (34 * np.sin(np.pi * np.clip(g2 / .24, 0, 1)) if g2 > 0 else 0), trang=.75 * (w < .05 or 0 <= g2 < .05), goc=-90 if g2 < 0 else 0)
        nu(P, *(('d_bay/east_1', chon([(0, 26), (.06, 9), (.14, 10), (.22, 18)], w)) if w < .33 else ('d_truot/east_1', chon([(.33, 20), (.5, 26), (.6, 6), (.7, 38), (.8, 39)], w))), xg, GY - zg)
        chay8(P, 'vetl', w, GX - 16, GY - CAO[5] - 50, .034, lat=1); chay8(P, 'no', w, GX + 56, GY - CAO[5] - 60, .026)
        no_dat(P, g2, GX + 74)
    RUNG[0] = min(RUNG[0], 3) if g2 < 0 else 9 * np.exp(-g2 / .1)


HQ = [.4, .64, .88, 1.12]; QX = [70, 150, 235]; LQ = [0, 1, 2]
def pve(P, t):      # đánh quái: xúc cả ba con lên mây, nhảy từ con này sang con kia, quạt cả bọn rơi xuống
    cx = 520; w = t - DAP + .16; dap = DAP - .16; dat = dap + .24; g2 = t - dat; zc = [0, 96, 150, 204, 262]; n = sum(t >= h for h in HQ); g = t - HQ[n - 1] if n else 9; Z = []
    for j in range(3):      # độ cao, chỗ từng con
        z = 0 if t < HQ[0] else 84 * em((t - HQ[0]) / .2) + 9 * np.sin(t * 9 + 2 * j) + 12 * abs(np.sin(t * 8 + j)) * (w < 0) + (sum(62 * em((t - h) / .2) for i, h in enumerate(HQ[1:]) if i == j) + sum(40 * em((t - h) / .25) for i, h in enumerate(HQ[1:]) if i < j)); x = cx + QX[j] + (1 - em(t / .4)) * (90 + 40 * j)
        if w > 0: z = z * max(0, 1 - (w / .24) ** 1.7); x += 26 * (j - .4) * em((t - dat) / .3)
        Z.append((x, z)); bong_dat(P, x, z, .9)
    xg = bang([(0, 380), (.36, cx - 10), (HQ[0] + .14, cx - 6), (HQ[1], cx + 6), (HQ[1] + .1, cx + 10), (HQ[2], cx + 84), (HQ[2] + .1, cx + 88), (HQ[3], cx + 166), (HQ[3] + .1, cx + 168), (dap, cx + 60), (9, cx + 40)], t); zg = bang([(0, 0), (HQ[0] + .06, 0), (HQ[1] - .06, zc[1] + 20), (HQ[1] + .06, zc[1]), (HQ[2] - .08, zc[2] + 26), (HQ[2] + .06, zc[2]), (HQ[3] - .08, zc[3] + 26), (HQ[3] + .06, zc[3]), (dap - .1, zc[4] + 14), (dap + .08, zc[4]), (dap + .32, 0), (9, 0)], t); bong_dat(P, xg, zg)
    cot_sang(P, w - .06, cx + 146, GY - 250)
    for i in range(3):      # bậc mây cô đạp để nhảy tiếp
        may(P, i, cx + 8 + 78 * i, GY - zc[i + 1] + 8, t - HQ[i + 1] + .1, .34)
    for j, (x, z) in enumerate(Z):
        may(P, j + 1, x, GY - z + 8, t - HQ[0] - .02 * j, dap - HQ[0] + .02)
        h = HQ[j + 1]; tr = 0 <= t - h < .05 or 0 <= t - HQ[0] < .05 or 0 <= g2 < .05; pu = None if t < HQ[0] else 2 + int(t * 12) % 3 if 0 <= t - h < .3 or 0 <= t - HQ[0] < .14 else (6 + min(3, int(g2 / .07))) if g2 > 0 else 3 if w > 0 else None
        a = quai(LQ[j], int(t * (12 if t > HQ[0] else 8) + j) % 4 if pu is None else pu, pu is not None); a = _nhuom(a, (255, 250, 235), .7) if tr else a; r = 0; A_ = Image.new('RGBA', (160, 160)); A_.paste(a, (32, 95), a); dan(P, A_.rotate(r, center=(80, 130)) if r else A_, x - 160, GY - z - 320)
    KQ = [(0, 1, 19), (.3, 1, 22), (HQ[0], 1, 25), (HQ[0] + .15, 1, 13), (HQ[1] - .04, 1, 14), (HQ[1], 1, 8), (HQ[1] + .08, 1, 10), (HQ[1] + .15, 1, 22), (HQ[2], 1, 25), (HQ[2] + .14, 1, 28), (HQ[3], 1, 31), (HQ[3] + .07, 1, 32), (HQ[3] + .15, 2, 33), (HQ[3] + .24, 1, 30), (dap, 1, 26), (dap + .06, 1, 9), (dap + .14, 1, 10), (dap + .24, 1, 18), (dap + .34, 1, 19), (dap + .52, 1, 36), (dap + .66, 1, 38), (dap + .8, 1, 39)]
    bo, k = [(b_, k_) for s, b_, k_ in KQ if t >= s - 1e-6][-1]; nu(P, *(('d_keo/east_1', 4 + int(t * 24) % 20) if t < .3 else ('d_truot/east_1', chon([(.33, 20), (.5, 26), (.6, 6), (.7, 38), (.8, 39)], t - dap)) if t > dap + .33 else (f'd_bay/east_{bo}', k)), xg, GY - zg)
    chay8(P, 'vet', t - HQ[0], cx + 70, GY - 70, .03)
    for i, h in enumerate(HQ[1:]): chay8(P, 'vet', t - h, cx + 40 + 78 * i, GY - zc[i + 1] - 66, .026, up=i % 2, dau=1); chay8(P, 'no', t - h, cx + 66 + 80 * i, GY - zc[i + 1] - 46, .026)
    chay8(P, 'vetl', w, cx + 120, GY - 226, .034, lat=1); chay8(P, 'no', t - HQ[0], cx + 90, GY - 40, .026)
    no_dat(P, g2, cx + 160)
    RUNG[0] = min(RUNG[0], 3) if g2 < 0 else 9 * np.exp(-g2 / .1)


def khung_m(k):
    t = k * DT; f, u = (pvp, min(t, T1 - DT)) if t < T1 else (pve, min(t - T1, T2 - DT)); m = nen_map(); P = m.copy(); RUNG[0] = 0; cong_troi(P, *((t - 1.1, .28, .92) if t < T1 else (u - .92, .3, .94)), x=GX + 44 if t < T1 else GX + 22); qua_lai(P, t, 0); f(P, u); qua_lai(P, t, 1); r = RUNG[0]
    if r > .5: dx, dy = round(r * (-1) ** k), round(r * .6 * (-1) ** (k // 2)); P = Image.fromarray(np.pad(np.array(P), ((12, 12), (12, 12), (0, 0)), mode='edge')[12 - dy:732 - dy, 12 - dx:1292 - dx])
    for b in HUD: P.paste(m.crop(b), b[:2])
    P = P.convert('RGB'); d = ImageDraw.Draw(P); s = 'Đánh người' if t < T1 else 'Đánh quái'; d.text((400, 18), s, font=F1, fill=(255, 224, 130), stroke_width=3, stroke_fill=(20, 12, 10)); return P
def giam(a): return Image.fromarray(np.asarray(a)).quantize(palette=_k['bm'] if 'bm' in _k else _k.setdefault('bm', Image.open(BM)), dither=0)
BM = 'gen_ai/ket_qua/tho/rnu7/bang_mau_map.png'
def khung_mq(k): return giam(khung_m(k))


if __name__ == '__main__':
    n = int((T1 + T2) / DT); soi = len(sys.argv) > 2; I = [int(x) for x in sys.argv[1].split(',')] if soi else list(range(n))
    with ProcessPoolExecutor(5 if soi else 9) as ex:
        if not soi: M = list(ex.map(khung_m, I[3::17])); V = Image.new('RGB', (1280, 720 * len(M))); [V.paste(a, (0, 720 * j)) for j, a in enumerate(M)]; V.quantize(255, dither=0).crop((0, 0, 8, 8)).save(BM)
        L = list(ex.map(khung_m if soi else khung_mq, I))
    if soi:
        V = Image.new('RGB', (3 * 640, -(-len(L) // 3) * 340))
        for j, a in enumerate(L): V.paste(a.crop((240, 60, 1200, 660)).resize((544, 340)), (j % 3 * 640, j // 3 * 340)); ImageDraw.Draw(V).text((j % 3 * 640 + 548, j // 3 * 340 + 6), str(I[j]), font=F2, fill='yellow')
        V.save(sys.argv[2])
    else:
        with ProcessPoolExecutor(2) as ex: list(ex.map(rn.luu, [(L, f'gen_ai/tong_hop/riu_nu_chieu3_map2{e}.gif', ms) for e, ms in (('', 30), ('_cham', 90))]))
