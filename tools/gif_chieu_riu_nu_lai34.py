"""Chiêu 3 "Lên Mây" + chiêu 4 "Búng Rìu" rìu nữ, GIỮ NGUYÊN hiệu ứng / nhịp đã duyệt, thay dáng cô vẽ lại đúng trang phục (kn34) và đối thủ = đúng hình trong game (24/12).
   python tools/gif_chieu_riu_nu_lai34.py 3|4 [khung,.. ảnh soi east|south|north]   -> gen_ai/tong_hop/riu_nu_chieu3_moi_*.gif, riu_nu_chieu4_moi_*.gif
   python tools/gif_chieu_riu_nu_lai34.py dang ảnh 3|4 hướng   (bảng các khung đang dùng)"""
import sys; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image, ImageDraw, ImageOps
import phac_riu_nu_map3 as m3, phac_riu_nu_bung as pb, gif_chieu_riu_nu_may as g3, gif_chieu_riu_nu_bung as g6, gif_chieu_riu_nu_bung_chot as gc, phac_riu_nu_den as pd
from phac_riu_nu_map3 import _k, lich, anh
from phac_riu_nu_map3 import *
from riu_nu_dang34 import nguoi34
G_ = '../kn34/'; XS, XN_, GCE = '../kn5/k_xung/south_1', '../kn5/k_xung/north_1', pd.GC; DOI = {XS: -5, XN_: 18}      # AI vẽ trôi khỏi đất: dời cho chân chạm bóng
_goc = m3.tach


def _lon(v): q = np.array(v); I, m = nd.label(q[..., 3] > 0, np.ones((3, 3))); z = np.bincount(I.ravel(), minlength=m + 1); z[0] = 0; q[I != z.argmax()] = 0; return Image.fromarray(q)      # vệt chính, bỏ vụn bụi
def _doi(a, dx, dy): o = Image.new('RGBA', a.size); o.paste(a, (dx, dy)); return o
def tach2(b, k):      # mọi nơi vẽ người đều qua đây: dáng mới, dáng chạy đã khóa đầu của chiêu 5, đối thủ trong game
    if ('t2', b, k) in _k: return _k[('t2', b, k)]
    if b.endswith('~'): a, v = tach2(b[:-1], k); r = (ImageOps.mirror(a), v and ImageOps.mirror(v))
    elif b.endswith('^'):      # vệt của hướng xuống lật dọc quanh thân cô: dùng cho hướng lên, vệt nằm phía trước mặt (trên màn)
        a, v = tach2(b[:-1], k); q = np.array(v)[::-1]; o = np.zeros_like(q); d = (191 + 159) - 255; h = q.shape[0]; o[max(0, d):h + min(0, d)] = q[max(0, -d):h - max(0, d)]; r = (a, Image.fromarray(o))
    elif b in ('DTw', 'DTd'):      # khung = 100000 + hàng * 100 + cột của bảng đòn đại đao nam
        h, c = divmod(k - 100000, 100); r = []
        for a in pd.dt_(h, c):
            if a is None: r.append(None); continue
            o = Image.new('RGBA', (300, 300)); a = ImageOps.mirror(a) if b == 'DTw' else a; o.paste(a, (104 - 131, 6) if b == 'DTw' else (128 - 132, 6)); r.append(o)
        r = tuple(r)
    elif b.startswith(G_): r = nguoi34(b, k % 1000); r = (r[0], _lon(r[1])) if r[1] and (b.split('/')[-2], k % 1000) in (('k_lien2', 21), ('k_lien2', 23)) else r; r = (_doi(r[0], 0, LECH[b]), r[1] and _doi(r[1], 0, LECH[b])) if b in LECH else r
    elif 'kn5/' in b: r = (_doi(pd.cam(b, k), 0, DOI.get(b, 0)), None)
    else: return _goc(b, k)
    _k[('t2', b, k)] = r; return r
LECH = {}
for _m in (m3, pb, g3, g6, gc): _m.tach = tach2
def khuc(b, ks, t0, t1): ks = list(ks); d = (t1 - t0) / len(ks); return [(round(t0 + i * d, 4), b, k) for i, k in enumerate(ks)]
def dt(h, ks, t0, t1, b): return khuc(b, [100000 + h * 100 + k for k in ks], t0, t1)
def soat_lich(L): assert all(a[0] < b[0] + 1e-9 for a, b in zip(L, L[1:])), [x[0] for x in L]; return L


# ================= chiêu 3 (mốc giờ giữ nguyên)
C1, C2, C3, DAP, DAT = m3.C1, m3.C2, m3.C3, m3.DAP, m3.DAT; A, B, C = G_ + 'm_leoe/east_3', G_ + 'm_leoe/east_2', G_ + 'm_chot/east_1'; g1000 = lambda ks: [1000 + k for k in ks]
S, D = G_ + 'm_leo/south_1', G_ + 'm_chot/south_1'; E, F = G_ + 'm_leon/north_1', G_ + 'm_chot/north_2'; P1 = G_ + 'k_lienn/north_3'
m3.NU[:] = soat_lich(khuc(GCE, range(4, 12), 0, .32) + khuc(A, g1000((2, 3, 4, 5)), .32, C1) + khuc(A, g1000((7, 8, 9, 10, 11)), C1, C1 + .22) + khuc(B, g1000((21, 22, 23)), C1 + .22, C2) + khuc(B, (1024, 1008), C2, C2 + .08)
    + khuc(B, g1000((25, 27, 29)), C2 + .08, C2 + .2) + khuc(A, g1000((22, 23, 24)), C2 + .2, C3) + khuc(A, g1000((25, 26, 27, 28, 29)), C3, C3 + .19) + khuc(C, g1000(range(1, 8)), C3 + .19, DAP - .03) + khuc(C, g1000((8, 8, 11)), DAP - .03, DAP + .13) + khuc(C, g1000(range(12, 22)), DAP + .13, DAP + .67) + khuc(C, g1000(range(22, 31)), DAP + .67, 3.2) + [(3.2, C, 1032)])
def _ma3(b, j, jj, n): return soat_lich([(0, 'chay', 0)] + dt(j, range(1, 6), C1 - .22, C1 + .01, b) + dt(18, (0, 1), C1 + .01, C1 + .14, b) + dt(j, range(0, 5), C1 + .14, C2 + .01, b) + dt(18, (0, 1), C2 + .01, C2 + .13, b) + dt(n, (0, 0, 1, 1), C2 + .13, C3 + .01, b)
    + dt(18, (0, 1), C3 + .01, C3 + .17, b) + dt(jj, range(0, 7), C3 + .17, DAP, b) + dt(18, (0,), DAP, DAP + .07, b) + dt(18, (2,), DAP + .07, DAT, b) + dt(18, (3,), DAT, 9, b))
m3.DICH[:] = _ma3('DTw', 0, 1, 12)
_4 = lambda L: [(*q, q[2]) if q[1][:2] == 'DT' else (*q, None) for q in L]
g3.DI3['south'][:] = _4(_ma3('DTd', 6, 7, 14)); g3.DI3['north'][:] = _4(_ma3('DTd', 3, 4, 13))
g3.NU3['south'][:] = _4(soat_lich(khuc(XS, (5, 6, 7, 8, 5, 6, 7, 8), 0, .34) + khuc(S, (4, 5, 6, 7, 8), .34, C1 - .03) + khuc(S, (11, 12), C1 - .03, C1 + .06) + khuc(S, (14, 15, 16, 17, 18, 19), C1 + .06, C2 - .07) + khuc(S, (20, 21), C2 - .07, C2) + khuc(S, (22, 23, 24, 25, 26), C2, C2 + .24)
    + khuc(S, (7, 8), C2 + .24, C3 - .02) + khuc(S, (11, 12), C3 - .02, C3 + .06) + khuc(S, (14, 15, 16), C3 + .06, C3 + .18) + khuc(D, range(2, 10), C3 + .18, DAP - .02) + khuc(D, range(12, 22), DAP - .02, DAP + .62) + khuc(D, range(22, 34), DAP + .62, 3.25) + [(3.25, D, 36)]))
g3.NU3['north'][:] = _4(soat_lich(khuc(XN_, (4, 5, 6, 7, 8, 5, 6, 7), 0, .34) + khuc(E, (7, 8, 9, 10, 11), .34, C1 - .02) + khuc(E, (12, 13), C1 - .02, C1 + .07) + khuc(E, (14, 15, 16, 17, 18), C1 + .07, C2) + khuc(E, (20, 21, 21), C2, C2 + .14)
    + khuc(E, (8, 9, 10, 11), C2 + .14, C3 - .02) + khuc(E, (12, 13), C3 - .02, C3 + .07) + khuc(E, (14, 15), C3 + .07, C3 + .16) + khuc(F, (3, 4, 5, 5, 8, 9, 10, 11, 12), C3 + .16, DAP - .02) + khuc(P1, (14, 14, 14, 15, 15, 16, 16, 16, 17, 17), DAP - .02, DAP + .78) + khuc(P1, (6, 5, 4), DAP + .78, DAP + .96) + khuc(F, range(33, 37), DAP + .96, 3.2) + [(3.2, F, 38)]))

# ================= chiêu 4
MO, H, KG = pb.MO, pb.H5, pb.KENG; L, M, K = G_ + 'k_lien/east_1', G_ + 'k_lien2/east_2', G_ + 'k_bung/east_1'
pb.NU5[:] = soat_lich(khuc(GCE, range(4, 12), 0, .32) + khuc(L, (3, 4, 5, 6), .32, MO) + khuc(L, (7, 15), MO, H[0] - .02) + khuc(L, (8, 9), H[0] - .02, H[0] + .1) + khuc(L, (10, 11, 12, 13, 14), H[0] + .1, H[1] - .08) + khuc(L, (15,), H[1] - .08, H[1] - .02) + khuc(L, (25,), H[1] - .02, H[2] - .01)
    + khuc(L, (27,), H[2] - .01, H[2] + .05) + khuc(L, (27, 28, 29, 30), H[2] + .05, H[2] + .2) + khuc(M, (6, 7, 8, 9, 10), H[2] + .2, H[3] - .01) + khuc(M, (12, 12, 13, 14, 15, 16), H[3] - .01, H[4] - .3) + khuc(M, range(17, 23), H[4] - .3, H[4] - .02) + khuc(M, (23,), H[4] - .02, H[4] + .08) + khuc(M, range(28, 32), H[4] + .08, H[4] + .44)
    + khuc(K, (2, 3, 4, 5, 6, 7, 8, 8, 8), H[4] + .44, KG - .02) + khuc(K, (14,), KG - .02, KG + .08) + khuc(K, range(15, 33), KG + .08, KG + 1.45) + khuc(K, range(33, 40), KG + 1.45, 5.0) + [(5.0, K, 40)])
pb.VET5[:] = [(MO, L, 7, None), (H[0], L, 8, 'do'), (H[1], L, 25, 'lam'), (H[2], L, 26, 'trang'), (H[3], M, 11, 'luc'), (H[4], M, 23, 'vang'), (H[4] + .05, M, 24, 'vang')]; pb.L2 = M; pb.DA = 'DTw'
g6.VET6['east'][:] = [(*v, 0, 0, 0) for v in pb.VET5]
def _ma4(b, j, jj, n): return soat_lich([(0, 'chay', 0)] + dt(j, range(1, 6), H[0] - .26, H[0] + .01, b) + dt(18, (0, 1), H[0] + .01, H[0] + .16, b) + dt(jj, range(0, 6), H[0] + .16, H[1] + .01, b) + dt(18, (0,), H[1] + .01, H[2] + .01, b) + dt(18, (0, 1), H[2] + .01, H[2] + .14, b) + dt(n, (0, 0, 1, 1), H[2] + .14, H[3] + .01, b)
    + dt(18, (0, 1), H[3] + .01, H[3] + .18, b) + dt(j, range(1, 9), H[3] + .18, H[4] + .01, b) + dt(18, (0,), H[4] + .01, H[4] + .16, b) + dt(18, (1,), H[4] + .16, H[4] + .54, b)) + [(H[4] + .54, 'chay', 0)] + dt(jj, range(0, 6), KG - .26, KG + .03, b) + dt(18, (0,), KG + .03, KG + .3, b) + dt(18, (1,), KG + .3, 9, b)
pb.DI5[:] = _ma4('DTw', 0, 1, 12); g6.DI6['south'][:] = _ma4('DTd', 6, 7, 14); g6.DI6['north'][:] = _ma4('DTd', 3, 4, 13)
S4, T4, KS = G_ + 'k_lien/south_1', G_ + 'k_lien2/south_1', G_ + 'k_bung/south_1'; L3, KN = G_ + 'k_lien2n/north_3', G_ + 'k_bung/north_1'; PL = P1 + '~'
g6.NU6['south'][:] = soat_lich(khuc(XS, (5, 6, 7, 8, 5, 6, 7, 8), 0, .32) + khuc(S4, (4, 5, 7, 9), .32, MO) + khuc(S4, (13, 14, 15, 15), MO, H[0] - .02) + khuc(S4, (16,), H[0] - .02, H[0] + .07) + khuc(S4, (18, 19, 20, 21, 22, 24), H[0] + .07, H[1] - .07) + khuc(S4, (25,), H[1] - .07, H[1] - .02) + khuc(S4, (26,), H[1] - .02, H[2] - .01)
    + khuc(S4, (28, 29, 30, 31, 32), H[2] - .01, H[2] + .18) + khuc(T4, (3, 4, 5, 6, 7), H[2] + .18, H[3] - .04) + khuc(T4, (8,), H[3] - .04, H[3] + .01) + khuc(T4, range(10, 17), H[3] + .01, H[4] - .3) + khuc(T4, (17, 18, 19, 20), H[4] - .3, H[4] - .02) + khuc(T4, range(24, 30), H[4] - .02, H[4] + .44)
    + khuc(KS, range(2, 7), H[4] + .44, KG - .02) + khuc(KS, range(7, 33), KG - .02, KG + 1.45) + khuc(KS, range(33, 40), KG + 1.45, 5.0) + [(5.0, KS, 40)])
g6.NU6['north'][:] = soat_lich(khuc(XN_, (4, 5, 6, 7, 8, 5, 6, 7), 0, .32) + khuc(P1, (3, 4, 5, 6), .32, MO - .01) + khuc(E, (12, 13), MO - .01, MO + .05) + khuc(P1, (8, 9, 10), MO + .05, H[0] - .02) + khuc(P1, (14, 15, 16, 17), H[0] - .02, H[0] + .24) + khuc(P1, (4, 5, 6), H[0] + .24, H[1] - .03) + khuc(P1, (22,), H[1] - .03, H[1] + .04) + khuc(P1, (6,), H[1] + .04, H[2] - .02)
    + khuc(P1, (29,), H[2] - .02, H[2] + .05) + khuc(PL, (6, 5, 4, 5, 6), H[2] + .05, H[3] - .06) + khuc(PL, (22,), H[3] - .06, H[3] - .01) + khuc(P1, (22,), H[3] - .01, H[3] + .05) + khuc(P1, (6, 5, 4, 5, 6), H[3] + .05, H[4] - .3) + khuc(L3, (16, 17, 18, 19, 20), H[4] - .3, H[4] - .02) + khuc(P1, (14, 15, 15, 16, 16), H[4] - .02, H[4] + .44)
    + khuc(KN, range(2, 9), H[4] + .44, KG - .02) + khuc(KN, (9, 13), KG - .02, KG + .08) + khuc(KN, range(14, 35), KG + .08, KG + 1.45) + khuc(KN, range(35, 40), KG + 1.45, 5.0) + [(5.0, KN, 40)])
g6.VET6['south'][:] = [(MO, S4, 13, None, 0, 0, 0), (H[0], S4, 16, 'do', 0, 0, 0), (H[1], S4, 26, 'lam', 0, 0, 0), (H[2], S4, 27, 'trang', 0, 0, 0), (H[3], T4, 9, 'luc', 0, 0, 0), (H[4], T4, 21, 'vang', 0, 0, 0)]
g6.VET6['north'][:] = [g6.VET6['north'][0], g6.VET6['north'][1], (H[1], T4 + '^~', 9, 'lam', 0, 0, 0), (H[2], S4 + '^', 27, 'trang', 0, 0, 0), (H[3], T4 + '^', 9, 'luc', 0, 0, 0), (H[4], T4, 21, 'vang', 0, 0, 0)]
gc.S2, gc.M1 = T4, L3
# đá khảm trên đầu rìu: khung rìu khuất sau lưng cô (chém tới trước, nhìn từ sau) thì ẩn đá
AN = {(P1, k) for k in (12, 13, 14, 15, 16, 17)}; _dr0 = pb.dau_riu; DR = {}
TREN = {(P1, k) for k in (8, 9, 10)} | {(L3, k) for k in range(16, 21)}      # rìu dựng thẳng trên đầu: lấy phần vàng ở đỉnh hình
def _dinh(b, k):
    a = np.array(tach2(b, k)[0]).astype(int); y0 = np.nonzero(a[..., 3].any(1))[0][0]; v = (a[..., 3] > 0) & (a[..., 0] > 190) & (a[..., 1] > 130) & (a[..., 2] < 110); v[y0 + 30:] = False; return np.argwhere(v).mean(0)
for _q in TREN: DR[_q] = _dinh(*_q)
def dau_riu2(b, k): return np.array((-900., 128.)) if (b, k) in AN else np.array(DR[(b, k)], float) if (b, k) in DR else _dr0(b, k)
pb.dau_riu = g6.dau_riu = gc.dau_riu = dau_riu2


def ds(chieu, hh):      # các khung đang dùng, theo thứ tự xuất hiện
    L_ = {'3east': m3.NU, '3south': g3.NU3['south'], '3north': g3.NU3['north'], '4east': pb.NU5, '4south': g6.NU6['south'], '4north': g6.NU6['north']}[chieu + hh]; o = []
    for q in L_: (q[1], q[2]) not in o and o.append((q[1], q[2]))
    return L_, o
def bang_dang(ra, chieu, hh):
    o = ds(chieu, hh)[1]; c = 14; V = Image.new('RGB', (c * 150, -(-len(o) // c) * 160), (104, 122, 100)); D_ = ImageDraw.Draw(V); ax, ay = {'east': (104, 208), 'south': (128, 184), 'north': (128, 216)}[hh]
    for i, (b, k) in enumerate(o):
        a = tach2(b, k)[0]; x, y = i % c * 150, i // c * 160; w = a.crop((ax - 75, ay - 125, ax + 75, ay + 35)); V.paste(w, (x, y), w); D_.line((x + 55, y + 125, x + 95, y + 125), fill=(200, 60, 60)); D_.text((x + 3, y + 2), b.split('/')[-2] + ' ' + str(k % 1000), fill='yellow')
        if chieu == '4' and G_ in b: q = dau_riu2(b, k); z = (x + q[1] - ax + 75, y + q[0] - ay + 125); D_.ellipse((z[0] - 2, z[1] - 2, z[0] + 2, z[1] + 2), outline=(0, 255, 255))
    V.save(ra)


BM = 'gen_ai/don_moi/tho_riu_nu/kn34/bang_mau_%s.png'
def khung_q3(k): return g3.khung_ba(k).quantize(palette=_k.setdefault('b3', Image.open(BM % 3)) if 'b3' not in _k else _k['b3'], dither=0)
def khung_q4(k): return gc.khung_bac(k).quantize(palette=_k.setdefault('b4', Image.open(BM % 4)) if 'b4' not in _k else _k['b4'], dither=0)
def soi3(v): return g3.khung_h(*v)
def soi4(v): return gc.khung_c(*v)


if __name__ == '__main__':
    ch = sys.argv[1]
    if ch == 'dang': bang_dang(*sys.argv[2:5])
    elif len(sys.argv) > 3:
        I = [int(x) for x in sys.argv[2].split(',')]; hh = sys.argv[4]; a_, b_ = (g3.O if ch == '3' else gc.O6)[hh]; w_ = (b_ - a_) * 2 // 3
        with ProcessPoolExecutor(4) as ex: R_ = list(ex.map(soi3 if ch == '3' else soi4, [(k, hh) for k in I]))
        c = 5 if hh == 'east' else 7; V = Image.new('RGB', (c * (w_ + 6), -(-len(R_) // c) * 418))
        for j, a in enumerate(R_): V.paste(a.crop((a_, 14, b_, 634)).resize((w_, 413), Image.LANCZOS), (j % c * (w_ + 6), j // c * 418)); ImageDraw.Draw(V).text((j % c * (w_ + 6) + 4, j // c * 418 + 2), str(I[j]), font=F2, fill='yellow')
        V.save(sys.argv[3])
    else:
        N_ = int((m3.T1 if ch == '3' else pb.T5) / D3 + .5); C_ = [30, 52, 72, 98, 114, 135, 31, 50, 85, 119] if ch == '3' else [30, 40, 59, 64, 82, 111, 118, 146, 151, 158, 166, 176]; f0, fq = (g3.khung_ba, khung_q3) if ch == '3' else (gc.khung_bac, khung_q4); g3.BM4 = m3.BM3 = gc.BMC = BM % ch
        with ProcessPoolExecutor(int(sys.argv[2]) if len(sys.argv) > 2 else 6) as ex:
            M_ = list(ex.map(f0, C_[:10] + [N_ + c for c in C_[1::2]])); V = Image.new('RGB', (M_[0].width, 620 * len(M_))); [V.paste(a, (0, 620 * j)) for j, a in enumerate(M_)]; (m3.luu_bang if ch == '3' else gc.bang_chot)(V); R_ = list(ex.map(fq, range(2 * N_), chunksize=3))
        b = f'gen_ai/tong_hop/riu_nu_chieu{ch}_moi'
        with ProcessPoolExecutor(3) as ex: list(ex.map(rn.luu, [(R_[:N_], b + '_nguoi.gif', 20), (R_[N_:], b + '_quai.gif', 20), (R_[:N_], b + '_nguoi_cham.gif', 60)]))
