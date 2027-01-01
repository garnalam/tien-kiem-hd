"""Thân chung: một thân nam mặc giáp (gen_ai/trang_bi/thay_ao) + đầu gốc của từng nhân vật + vũ khí riêng. Đầu và vũ khí mỗi thứ một hình, chỉ đặt chỗ, xoay (không vẽ).
   python tools/than_chung.py soi <ảnh>     thân bỏ đầu + lắp đầu, từng khung
   python tools/than_chung.py gif           gen_ai/trang_bi/minh_hoa/than_chung.gif"""
import sys; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps
from scipy import ndimage as nd
from functools import lru_cache
D = 'gen_ai/trang_bi/thay_ao/son_nhac_7/doan/'; K3 = np.ones((3, 3))
BAI = [('Jd_11', k) for k in (0, 1, 4, 5, 6, 8)] + [('Tc_11', k) for k in (1, 4, 5, 6)] + [('Tp_11', k) for k in (1, 2, 3, 4, 5, 6, 7, 8)] + [('m_11', 1)] + [('m_12', k) for k in (3, 4, 5, 6, 7)]
# đầu gốc: (tấm đi lại, cỡ ô, viền đầu trong khung đã cắt sát, điểm cằm trước)
DAU = {'rìu nam': (None, 0, [(9, 0), (16, 1), (20, 8), (31, 6), (37, 15), (37, 24), (32, 27), (31, 33), (24, 33), (22, 30), (13, 29), (9, 28), (5, 25), (0, 22), (0, 10), (4, 4)], (31, 32)),
       'giáo nam': ('kim_giao', 112, [(21, 14), (24, 3), (30, 0), (38, 1), (41, 6), (45, 6), (46, 12), (56, 12), (59, 22), (59, 28), (56, 30), (55, 38), (52, 39), (46, 39), (44, 35), (36, 35), (34, 38), (29, 36), (27, 30), (24, 29), (21, 30), (21, 17)], (54, 38)),
       'kiếm nam': ('kim_kiem_nam', 128, [(11, 14), (15, 2), (19, 0), (28, 2), (33, 0), (35, 12), (42, 16), (46, 24), (45, 30), (42, 33), (42, 39), (39, 41), (34, 39), (33, 36), (26, 36), (21, 40), (20, 50), (16, 48), (13, 40), (16, 30), (10, 26)], (42, 39)),
       'đao nam': ('hoa_dai_dao', 128, [(15, 19), (18, 16), (28, 16), (30, 25), (40, 23), (42, 27), (46, 29), (48, 34), (48, 39), (45, 42), (44, 47), (41, 49), (35, 48), (33, 45), (28, 45), (24, 44), (22, 42), (21, 36), (20, 33), (16, 31), (14, 27), (13, 24)], (43, 48))}
LOI = [(14, 11), (20, 9), (30, 7), (37, 16), (37, 23), (32, 27), (31, 33), (25, 33), (22, 29), (14, 29), (12, 22)]      # lõi đầu rìu nam (bỏ đuôi tóc) để dò chỗ


def da(q): r, g, b = [q[..., i].astype(int) for i in range(3)]; return (q[..., 3] > 128) & (r > 205) & (g > 125) & (b > 85) & (r - b > 34) & (r - g > 27) & (g - b < 70)
def toc(q): r, g, b = [q[..., i].astype(int) for i in range(3)]; return (q[..., 3] > 128) & (r > 48) & (r < 160) & (r - g > 24) & (b - g > -8)      # tóc nâu đỏ (áo choàng cam có b nhỏ hơn g)
def vung(pl, co): k = Image.new('L', (co[1], co[0])); ImageDraw.Draw(k).polygon(pl, fill=1, outline=1); return np.array(k) > 0


@lru_cache(None)
def goc_riu(): a = Image.open('gen_ai/trang_bi/thay_ao/son_nhac_7/theT_east.png').convert('RGBA'); return np.array(a.crop(a.getbbox()))


@lru_cache(None)
def dau(ten):      # (ảnh đầu, điểm cằm)
    f, w, pl, cam = DAU[ten]
    if f: a = Image.open(f'nhan_vat/{f}_di_chuyen_8h.png').convert('RGBA'); a = ImageOps.mirror(a.crop((0, 2 * w, w, 3 * w))); q = np.array(a.crop(a.getbbox()))
    else: q = goc_riu().copy()
    m = vung(pl, q.shape[:2]); q = q.copy(); r, g, b = [q[..., i].astype(int) for i in range(3)]; yy, xx = np.mgrid[:q.shape[0], :q.shape[1]]
    if ten == 'giáo nam': m &= ~((r - g > 70) & (xx < 26))      # tua thương sát đầu
    if ten == 'kiếm nam': m &= ~((r - b > 45) & (xx < 20) & (yy > 18))      # chuôi kiếm đeo lưng
    if ten == 'đao nam': m &= ~((r - b > 60) & (g > 90) & (xx < 22))      # cổ đao đeo lưng
    q[~m] = 0; return q, cam


@lru_cache(None)
def khung(i):      # ảnh khung đã bỏ vệt sáng AI vẽ dính
    import chieu_riu_tay as crt; g, k = BAI[i]; return np.array(crt._nguoi(Image.open(f'{D}{g}/{k:02d}.png').convert('RGBA')))


@lru_cache(None)
def cho_dau(i):      # chỗ góc trái trên của khung mẫu rìu nam trong khung i
    T = goc_riu(); M = vung(LOI, T.shape[:2]); ys, xs = np.nonzero(M); t = T[ys, xs].astype(int); q = khung(i).astype(int); h = toc(khung(i)); yy, xx = np.nonzero(h); y0, x0 = int(np.percentile(yy, 2)), int(np.median(xx)); tot = None
    for y in range(y0 - 8, y0 + 9):
        for x in range(x0 - 34, x0 + 6):
            o = q[ys + y, xs + x]; e = np.where(o[:, 3] > 128, np.minimum(np.abs(o[:, :3] - t[:, :3]).sum(-1), 240), 240).mean()
            if tot is None or e < tot[0]: tot = (e, x, y)
    return tot


@lru_cache(None)
def than(i):      # thân bỏ đầu cũ
    q = khung(i).copy(); _, x, y = cho_dau(i); yy, xx = np.mgrid[:q.shape[0], :q.shape[1]]; r, g, b = [q[..., j].astype(int) for j in range(3)]; co = q[..., 3] > 128
    quanh = (yy < y + 34) & (xx > x - 14) & (xx < x + 40); T = goc_riu(); L = np.zeros_like(co); m = vung(LOI, T.shape[:2]); L[y:y + m.shape[0], x:x + m.shape[1]] = m[:q.shape[0] - y, :q.shape[1] - x]
    bo = toc(q) & quanh; bo |= L & co; mat = da(q) & quanh & (yy < y + 33) & (xx < x + 34) & (xx > x + 14); bo |= mat
    vuong = (r > 170) & (g > 110) & (b < 130) & (yy < y + 17) & quanh & co; bo |= vuong
    toi = co & (q[..., :3].max(-1) < 62) & quanh; con = co & ~bo & ~toi; gan = nd.binary_dilation(con & (yy > y + 26), K3, 2); bo |= toi & nd.binary_dilation(bo, K3, 2) & ~gan & (yy < y + 32)      # viền đen của đầu
    q[bo] = 0; lb, n = nd.label(q[..., 3] > 0, K3); dt = np.bincount(lb.ravel()); dt[0] = 0; q[(lb > 0) & (dt[lb] < 40) & (yy < y + 40)] = 0; return q


def lap(i, ten):      # thân chung + đầu của ten
    q = than(i).copy(); _, x, y = cho_dau(i); h, cam = dau(ten); cx, cy = x + 31 - cam[0], y + 32 - cam[1]; ys, xs = np.nonzero(h[..., 3] > 128); q[ys + cy, xs + cx] = h[ys, xs]; return q


def soi(ra, K=2):
    n = len(BAI); W = Image.new('RGB', (14 * 92 * K, 0 + 5 * 2 * 88 * K), (64, 78, 60)); d = ImageDraw.Draw(W)
    for i in range(n):
        for j, f in enumerate([than(i)] + [lap(i, t) for t in DAU]):
            a = Image.fromarray(f).crop((44, 46, 136, 134)).resize((92 * K, 88 * K), 0); W.paste(a, (i % 14 * 92 * K, (i // 14 * 5 + j) * 88 * K), a)
        d.text((i % 14 * 92 * K + 2, i // 14 * 5 * 88 * K), f'{BAI[i][0]} {BAI[i][1]} {cho_dau(i)[0]:.0f}', fill='white')
    W.save(ra); print(W.size)


# ---- đòn đánh mẫu: cùng thân, mỗi người một vũ khí ----
NHIP = [4, 2, 2, 2, 2, 3, 3, 2, 2, 2, 1, 2, 2, 2, 2, 3, 4, 2, 2, 2, 2, 2, 2, 2, 6]      # số nhịp 0,03 giây của từng khung (khung cuối = dáng đứng)
V_ = 'gen_ai/ket_qua/'
VU = {'rìu nam': (V_ + 'tho/tu_dien/p_riu_1_0.png', 26, .88, 'chem'), 'giáo nam': (V_ + 'kim/giao_bay/giao.png', 34, 1.12, 'dam'), 'kiếm nam': (V_ + 'kim/kiem_bay/kiem_3.png', 13, .86, 'chem'), 'đao nam': (V_ + 'hoa/xich_lua/p_dao_1_0.png', 42, .82, 'chem')}
# góc vũ khí theo khung thân (độ, 0 = chỉ tới trước, tăng = ngẩng lên rồi ra sau); chỗ cầm trượt dọc cán
GOC = {'chem': [55, 62, 110, 150, 178, 196, 200, 20, 0, -4, -10, -22, -28, -30, -30, -30, -30, -28, -8, 18, 38, 50, 55, 55, 55], 'dam': [55, 50, 24, 10, 4, 2, 2, 0, 0, 0, -2, -6, -8, -8, -8, -8, -8, -6, 6, 24, 40, 50, 55, 55, 55]}
TRUOT = {'chem': [0] * 25, 'dam': [0, 0, 6, 14, 20, 24, 24, -6, -8, -8, -8, -10, -10, -10, -10, -10, -10, -6, 0, 0, 0, 0, 0, 0, 0]}


@lru_cache(None)
def tay(i):      # giữa hai nắm tay của khung i + mặt nạ nắm tay
    q = than(i % len(BAI)); m = da(q); lb, n = nd.label(nd.binary_dilation(m, K3), K3); dt = nd.sum(m, lb, range(1, n + 1)); c = nd.center_of_mass(m, lb, range(1, n + 1)); L = sorted([(c[j][1], c[j][0], dt[j]) for j in range(n) if dt[j] >= 8]); g = BAI[i % len(BAI)][0]
    nam_ = L[-1] if g[:2] in ('Jd', 'm_') and i % len(BAI) in (0, 1) or g[0] == 'm' or not L else (np.mean([x[0] for x in L]), np.mean([x[1] for x in L]))
    if g[0] == 'T' and BAI[i % len(BAI)][1] >= 1 and g != 'Tc_11' or g == 'Tc_11' and BAI[i % len(BAI)][1] >= 4: nam_ = L[-1]
    return np.array(nam_[:2], float), nd.binary_dilation(m, K3) & (q[..., 3] > 128)


def duong(ten):      # bảng theo nhịp: khung thân, tay, góc, chỗ cầm
    kieu = VU[ten][3]; n = len(BAI); mo = np.cumsum([0] + NHIP); t = np.arange(mo[-1]); giua = [(mo[i] + mo[i + 1] - 1) / 2 for i in range(n + 1)]; T = np.array([tay(i % n)[0] for i in range(n)] + [tay(0)[0]])
    from scipy.interpolate import PchipInterpolator as P
    return np.searchsorted(mo, t, 'right') - 1, np.stack([P(giua, T[:, j])(t.clip(giua[0], giua[-1])) for j in (0, 1)], -1), P(giua, GOC[kieu])(t.clip(giua[0], giua[-1])), VU[ten][1] + P(giua, TRUOT[kieu])(t.clip(giua[0], giua[-1]))


@lru_cache(None)
def vu(ten):      # bỏ các đốm sáng rời quanh lưỡi, chỉ giữ cây vũ khí
    q = np.array(Image.open(VU[ten][0]).convert('RGBA')); lb, n = nd.label(q[..., 3] > 0, K3); dt = np.bincount(lb.ravel()); dt[0] = 0; q[lb != dt.argmax()] = 0; a = Image.fromarray(q); return a.crop(a.getbbox())


_dg = {}
def ve(P, ten, k):
    import gif_chieu_riu_nam as g; from gif_chieu_dao_nam import nam
    if ten not in _dg: _dg[ten] = duong(ten)
    F, T, A, C = _dg[ten]; i = F[k] % len(BAI); z = VU[ten][2]; R = vu(ten); y0 = {'giáo nam': 17, 'kiếm nam': 14, 'đao nam': 14}.get(ten, R.height / 2); OX, OY = 50, 72      # thân ở khung 176, cắt bớt lề
    huong = lambda k_: np.array([np.cos(np.radians(A[k_])), -np.sin(np.radians(A[k_]))]); q = lap(i, ten); x_, y_ = -2 * OX + 104, -2 * OY + 118
    g.giua(P, g._bong(Image.fromarray(q), .26), 2 * 88 + x_, 2 * (np.nonzero(q[..., 3].any(1))[0][-1] + 1) + y_)
    g.dan(P, Image.fromarray(q), x_, y_)
    D_ = huong(k); M = np.stack([D_, [-D_[1], D_[0]]], -1) * z; im, bx, by = nam(R, 2 * T[k][0] + x_, 2 * T[k][1] + y_, 0, 1, 1, (C[k], y0), M=M)
    dau_ = [tuple(2 * (T[u] + huong(u) * z * (R.width - 10 - C[u])) + (x_, y_)) for u in range(max(0, k - 5), k + 1)]
    if VU[ten][3] == 'chem' and 17 <= k <= 23:
        ks = np.linspace(max(16, k - 4), k, 40); Q = []
        for u in ks: a0 = int(u); f = u - a0; a1 = min(a0 + 1, len(A) - 1); th = np.radians(A[a0] * (1 - f) + A[a1] * f); t_ = T[a0] * (1 - f) + T[a1] * f; Q.append(tuple(2 * (t_ + np.array([np.cos(th), -np.sin(th)]) * z * (R.width - 12 - C[k])) + (x_, y_)))
        b = g._dai(P.size, Q, [False] * len(Q), k * .03, .8, max(0., 1 - max(0, k - 21) / 4))
        if b: g.dan(P, b[1], 0, 0)
    g.dan(P, im, bx, by)
    h = q.copy(); h[~tay(i)[1]] = 0; g.dan(P, Image.fromarray(h), x_, y_)      # nắm tay nằm trên cán


CO = (460, 330)
def anh(k):
    W = Image.new('RGB', (2 * CO[0] + 10, 2 * CO[1] + 10), (20, 24, 30)); d = ImageDraw.Draw(W); f = ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf', 24)
    for j, ten in enumerate(DAU):
        P = Image.new('RGBA', CO, (64, 78, 60, 255)); ve(P, ten, k); x, y = j % 2 * (CO[0] + 10), j // 2 * (CO[1] + 10); W.paste(P.convert('RGB'), (x, y)); d.text((x + 12, y + 6), ten.capitalize(), font=f, fill='white')
    return W


def gif(chon=None, ra=None):
    from concurrent.futures import ProcessPoolExecutor
    n = sum(NHIP); I = [int(x) for x in chon.split(',')] if chon else range(n)
    with ProcessPoolExecutor(4) as ex: A = list(ex.map(anh, I, chunksize=max(1, len(I) // 8)))
    if ra: V = Image.new('RGB', (3 * 640, -(-len(A) // 3) * 460)); [V.paste(a.resize((635, 455), Image.LANCZOS), (j % 3 * 640, j // 3 * 460)) for j, a in enumerate(A)]; V.save(ra); print(n); return
    q = [a.quantize(220, dither=0) for a in A]; f = 'gen_ai/trang_bi/minh_hoa/than_chung.gif'; q[0].save(f, save_all=True, append_images=q[1:], duration=40, loop=0); print(f, n)


if __name__ == '__main__': globals()[sys.argv[1]](*sys.argv[2:])
