"""Kiếm nam bản 3, chiêu 2-5 (user duyệt chiêu 1 ngày 25/12: "Đạt, làm chiêu 2–5"): múa kiếm nhiều nhát, hiệu ứng rực như bảng phác, mỗi chiêu một bài múa và một hình riêng.
python tools/gif_kiem_nam_b3b.py <2..5> [khung,khung ảnh soi]"""
import os, sys, math; sys.path.insert(0, 'tools')
import gif_kiem_nam_b3 as b3
from gif_kiem_nam_b3 import *
from gif_kiem_nam_moi import _P, _m, _bong, _nhuom, _khung_dt, _dau, _vang
NK = 'nk/east_1'; MAI = 'gen_ai/ket_qua/kim/lam_lai/kiem_nam/mai/'
P2, M12, P42, C52, C31, C22, CB = 'p2/east_1', 'm1/east_2', 'p4/east_2', 'c5/east_2', 'c3/east_1', 'c2/east_2', 'c4b/east_2'
TM = {1: 't1/east_1', 2: 't2/east_2', 3: 't3/east_1', 4: 't4/east_2', 5: 't5/east_1'}
NHAY = {(P2, k): 10 for k in (11, 12, 13, 14)} | {(P2, k): 23 for k in (24, 25, 26)} | {(M12, k): 29 for k in (30, 31, 32, 33, 34)} | {(NK, k): 42 for k in range(43, 58)}      # khung nhảy: lấy độ dời của khung chạm đất liền trước
LAT = {(P2, k) for k in (8, 21, 22, 29)} | {(M12, k) for k in (3, 4, 13, 14)} | {(C52, k) for k in (9, 10, 11, 16, 17)} | {('t4/east_2', k) for k in range(8, 15)}      # dò ngược đầu kiếm
_ha0, _kiem0 = b3.ha, g2.kiem
def ha(c, k):
    if ('h', c, k) not in _m:
        if (c, k) in NHAY: _m[('h', c, k)] = ha(c, NHAY[(c, k)])
        elif c == P42: _m[('h', c, k)] = 0
        elif c in (P2, M12, C52, NK) or c in TM.values():
            x, y, g = kiem(c, k, 0); u = math.radians(g); a = np.array(anh(f'{G}{c}/{k:02d}.png'))[..., 3] > 0; yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]; dx, dy = math.sin(u), -math.cos(u); s_ = (xx - x) * dx + (yy - y) * dy; t_ = abs((xx - x) * dy - (yy - y) * dx); a &= ~((s_ > -6) & (s_ < (82 if c == NK else 64)) & (t_ < 12)); h = np.nonzero(a.sum(1) > 4)[0]; _m[('h', c, k)] = FY - 1 - int(h[-1])
    return _m[('h', c, k)] if ('h', c, k) in _m else _ha0(c, k)
def kiem(c, k, doi=1):
    if (c, k) not in LAT: return _kiem0(c, k, doi)
    _kiem0(c, 0, 0); q = _m[('k', c)][k]; return q[2], q[3] + (ha(c, k) if doi else 0), (q[5] + 180) % 360
b3.ha = g2.ha = ha; b3.kiem = g2.kiem = kiem
def nguoi(c, k):
    if (c, k) in ((P2, 10), (P2, 24)) and ('sach', c, k) not in _m:      # chỉ giữ thân người và thanh kiếm
        a = np.array(b3.nguoi(c, k)); x, y, g = kiem(c, k); u = math.radians(g); yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]; dx, dy = math.sin(u), -math.cos(u); s_ = (xx - x) * dx + (yy - y) * dy; t_ = abs((xx - x) * dy - (yy - y) * dx); a[~(((s_ > -10) & (s_ < 66) & (t_ < 9)) | (xx < x + 8))] = 0; _m[('sach', c, k)] = Image.fromarray(a)
    return _m.get(('sach', c, k)) or b3.nguoi(c, k)
def thay(j, k):      # người thầy: nhuộm vàng sáng nhưng còn rõ mặt mũi
    if ('t', j, k) not in _m: a = np.array(anh(f'{G}{TM[j]}/{k:02d}.png')); L_, n = nd.label(a[..., 3] > 0, np.ones((3, 3))); z = np.bincount(L_.ravel(), minlength=n + 1); z[0] = 0; a[z[L_] < 60] = 0; A = np.roll(a, ha(TM[j], k), 0).astype(float); l = np.clip(A[..., :3].mean(-1, keepdims=True) / 215, 0, 1); A[..., :3] = A[..., :3] * .12 + .88 * np.stack([np.interp(l[..., 0], [0, .3, .6, .85, 1], v) for v in ([70, 176, 246, 255, 255], [22, 84, 172, 226, 250], [0, 6, 36, 110, 205])], -1); _m[('t', j, k)] = Image.fromarray(A.clip(0, 255).astype(np.uint8))
    return _m[('t', j, k)]
def clip(ten, k): return den(f'd_{ten}/{k:02d}.png')
def dac(p):      # hiệu ứng đặc (cành mai, cự kiếm): giữ độ đục riêng, bỏ phần đen
    if ('dac', p) not in _m: a = np.array(Image.open(V + p).convert('RGBA')); a[a[..., :3].max(-1) < 34] = 0; q = a.astype(float); l = q[..., :3].mean(-1, keepdims=True) / 255; q[..., :3] = np.array([120, 62, 10]) * (1 - l) + np.array([255, 236, 160]) * l if 'd_moc_1' in p and int(p[-6:-4]) < 9 else q[..., :3]; q[..., :3] = (q[..., :3] * 1.18 + 10).clip(0, 255); _m[('dac', p)] = Image.fromarray(q.astype(np.uint8))
    return _m[('dac', p)]
def L(c, *ks): return [(c, k, g) for k, g in ks]


# bai: khung; di: (thứ tự khung, mét); chem: (khung trước, khung chạm, chiều, dẹt, dày, dài); dam: (khung, dài); trung: (khung, kiểu, khựng, lớn, tầm m, đẩy m, cao điểm chạm)
LUON = [8, 9, 10, 11, 12, 13, 14, 15, 17]
SK = {
 2: dict(Y0=556, X0=520, bai=L(NK, (0, .05), (1, .05), (2, .05), (3, .05), (5, .06), (6, .09), (7, .05), (8, .03), (9, .03), (10, .04), (11, .04), (12, .05), (13, .05), (14, .04), (16, .04), (17, .04), (18, .05), (19, .06), (21, .06), (22, .04), (23, .03), (24, .04), (25, .06), (26, .06), (27, .06), (28, .03), (29, .04), (30, .04), (31, .04), (32, .04), (33, .05), (35, .07), (37, .05), (38, .03), (39, .05), (40, .06), (41, .05), (42, .05), (43, .045), (44, .045), (45, .045), (46, .05), (49, .05), (50, .05), (51, .06), (52, .06), (53, .08), (55, .05), (56, .035), (57, .03), (58, .05), (59, .06), (60, .06), (61, .06), (62, .05), (63, .045), (64, .045), (65, .045), (66, .05), (67, .07), (68, .14), (71, .05), (72, .035), (73, .1), (74, .1), (75, .11), (76, .12), (77, .09), (78, .09), (79, .07), (80, .06), (81, .06), (83, .3)),
      di=[(0, -4.4), (4, -2.6), (6, -2.3), (8, -1.7), (10, -1.45), (14, -1.4), (19, -1.3), (20, -1.1), (21, -.45), (25, -.35), (30, -.45), (33, -.4), (34, .5), (36, .6), (38, .55), (42, .6), (47, .85), (50, 1.35), (53, 1.4), (60, 1.1), (62, 1.3), (63, 2.7), (66, 2.95), (72, 2.95)],
      chem=[(6, 8, -1, 1, .9, 1.42), (18, 21, 1, 1, 1., 1.5), (32, 34, -1, .45, .95, 1.5), (48, 50, 1, 1, 1., 1.75), (61, 63, -1, .3, .7, 1.45)], dam=[(63, 3.2)],
      trung=[(8, 'hat', .1, 1, 2.35, .3, 70), (21, 'dap', .13, 1, 2.6, .35, 60), (34, 'nhe', .1, 1, 2.75, .5, 78), (50, 'khuyu', .16, 1, 2.6, .3, 50), (63, 'nga', .2, 1, 2.9, 1.3, 80)]),
 3: dict(Y0=556, X0=446, bai=L(M12, (1, .07), (3, .05), (4, .06), (6, .06), (7, .05), (9, .045), (10, .05), (11, .06), (13, .06), (14, .06), (15, .05), (17, .07), (21, .05), (23, .06), (28, .05), (29, .04), (31, .06), (33, .1), (34, .05), (36, .05), (38, .06)) + L(C31, (4, .05), (6, .05), (8, .05), (9, .05), (11, .05), (12, .05), (14, .05), (15, .05), (16, .06), (18, .07), (19, .09), (20, .07), (21, .05), (22, .06), (24, .1), (25, .13), (28, .07), (29, .2), (30, .24), (31, .1), (32, .08), (34, .5)),
      di=[(0, -2.2), (2, -2.0), (3, -1.3), (7, -.9), (8, -.3), (11, -.2), (12, .5), (15, .6), (16, .9), (20, .7), (21, .75), (29, 1.9), (30, 2.4), (32, 2.6), (36, 2.8), (37, 4.0), (40, 4.1)], chem=[(2, 3, -1, .5, .9, 1.4), (7, 8, 1, 1, .95, 1.55), (11, 12, -1, .34, .9, 1.5), (15, 16, -1, 1, .9, 1.4), (29, 30, -1, 1, .95, 1.7), (36, 37, 1, .9, 1., 1.95)], dam=[],
      trung=[(3, 'nhe', .06, 0, 2.5, .15, 76), (8, 'khuyu', .08, 1, 2.3, .15, 50), (12, 'nhe', .06, 0, 2.5, .2, 60), (16, 'day', .08, 1, 2.2, 1.6, 62), (30, 'hat', .12, 1, 2.1, 1.7, 80), (37, 'dap', .16, 1, 2.3, 1.1, 56)]),
 4: dict(Y0=530, X0=560, bai=L(CB, (0, .06), (3, .05), (4, .05), (5, .05), (6, .06), *[(LUON[i % 9], .05) for i in range(26)], (20, .05), (22, .06)) + L(P42, (1, .05), (2, .045), (6, .06), (7, .05), (9, .04), (10, .04), (12, .06), (15, .05), (16, .04), (19, .06), (20, .045), (22, .06), (24, .06), (26, .07), (27, .14), (30, .06), (32, .24), (34, .2), (36, .14), (37, .08), (38, .07), (39, .4)),
      di=[(0, -4.6)], chem=[(31, 32, -1, 1, .85, 1.45), (34, 35, 1, 1, .9, 1.5), (38, 39, 1, .5, .85, 1.4), (41, 42, -1, .5, .85, 1.45), (43, 44, -1, 1, .85, 1.4), (47, 48, 1, 1, 1., 1.95)], dam=[],
      trung=[(20, 'nhe', .03, 0, None, 0, 60), (32, 'hat', .08, 1, 2.0, .1, 58), (35, 'tren', .05, 0, 2.0, .1, 46), (39, 'tren', .05, 0, 2.2, .1, 46), (42, 'tren', .05, 0, 2.4, .1, 46), (44, 'tren', .06, 0, 2.2, .1, 50), (48, 'dap', .16, 1, 2.3, 1.4, 40)]),
 5: dict(Y0=540, X0=540, bai=L(C52, (0, .1), (1, .06), (2, .06), (3, .26), (4, .06), (7, .07), (9, .05), (11, .06), (13, .07), (15, .05), (16, .05), (17, .06), (19, .07), (20, .1), (21, .06), (22, .07), (23, .08), (24, .1), (25, .82), (30, .07), (29, .34), (30, .26), (31, .1), (32, .08), (34, .5)),
      di=[(0, -3.0), (3, -2.9), (4, -1.9), (5, -1.75), (7, -1.7), (8, -1.0), (11, -.95), (12, -.55), (13, -.6), (16, -1.3), (18, -1.6), (19, -.95), (22, -.9)], chem=[(7, 8, -1, .4, .85, 1.35), (11, 12, -1, .5, .85, 1.4), (18, 19, 1, 1, 1., 2.)], dam=[],
      trung=[(4, 'nhe', .06, 0, 2.2, .3, 80), (8, 'nhe', .06, 0, 2.4, .15, 50), (12, 'nhe', .06, 0, 2.4, .2, 86), (19, 'nga', .2, 1, 2.9, 1.3, 70)])}
# chiêu 5: chỗ đứng của năm thầy quanh địch (mét, điểm ảnh, lật), giờ ra đòn tính từ khung 13, khung lấy đà / chạm, vệt
THAY = {3: (-1.5, -118, 0, 0, 4, 7, (-1, .7, 'dam')), 2: (3.4, -64, 1, .16, 6, 8, (-1, .42, 0)), 4: (1.5, -122, 1, .32, 6, 8, (-1, 1, 0)), 5: (3.0, 26, 1, .48, 5, 11, (1, 1, 0)), 1: (-3.3, -70, 0, .64, 5, 11, (1, 1, 0))}
class Chieu:
    def __init__(z, so):
        z.so = so; z.__dict__.update(SK[so]); z.S = S = np.r_[0, np.cumsum([b[2] for b in z.bai])]; z.H = [(S[i], kieu, p, lon, kc, day, hy) for i, kieu, p, lon, kc, day, hy in z.trung]
        if so == 4: z.di = [(0, -4.6), (4, -4.4), (30, -3.2), (32, -1.75), (35, -1.55), (39, -1.6), (42, -1.7), (44, -1.5), (47, -1.4), (48, -1.0), (51, -1.0)]
        z.DI = PchipInterpolator([S[i] for i, _ in z.di] + [99], [x for _, x in z.di] + [z.di[-1][1]])
        if so == 5: z.TT = {j: S[13] + .06 + v[3] for j, v in THAY.items()}; z.H = sorted(z.H + [(t, 'nhe', .035, 0, None, 0, 76) for t in z.TT.values()])
        z.PA = [(h[0], h[2]) for h in z.H]; z.T = [h[0] for h in z.H]; z.het = S[-1] + sum(p for _, p in z.PA)
        pt = [(0, {2: 1.6, 3: 3.2, 4: 1.4, 5: 3.}[so])]
        for j, (t0, kieu, p, lon, kc, day, hy) in enumerate(z.H):
            x = pt[-1][1]
            if kc: x = float(z.DI(t0)) + kc; x = max(x, pt[-1][1]) if j else x; pt += [(t0 - .02, x)] if pt[-1][0] < t0 - .03 else []
            t1 = min(z.T[j + 1] - .04 if j + 1 < len(z.T) else 99, t0 + {'nga': .5, 'dap': .5, 'day': .4, 'hat': .4}.get(kieu, .14)); pt += [(max(t1, pt[-1][0] + .01), x + day)]
        if so == 5: pt = [q for q in pt if q[0] < z.TT[3] or q[0] >= S[19] - .03]; i = [q[0] >= S[19] - .03 for q in pt].index(True); pt[i] = (pt[i][0], pt[i - 1][1]); pt[i + 1:] = [(q[0], pt[i][1] + 1.6) for q in pt[i + 1:]]
        pt += [(98, pt[-1][1])]; a = np.array(pt); z.DOI = PchipInterpolator(a[:, 0], a[:, 1]); c = [(0, 0)]; T = z.T
        for j, h in enumerate(z.H):
            if h[1] == 'hat': c += [(h[0], 0), (h[0] + .2, {2: 104, 3: 118, 4: 118}[so]), (h[0] + .3, {2: 116, 3: 126, 4: 122}[so])] + ([(T[j + 1], 70)] if so == 3 else [(T[j + 1], 66)] if so == 2 else [])
            if h[1] == 'dap': c += ([(h[0], 128)] if so == 4 else []) + [(h[0] + .12, 0), (h[0] + .24, 26), (h[0] + .36, 0)]
            if h[1] == 'nga': c += [(h[0], 0), (h[0] + .16, 66), (h[0] + .4, 0), (h[0] + .48, 12), (h[0] + .56, 0)]
            if h[1] == 'tren': c += [(h[0], 118 + 3 * j)]
        c = sorted({round(a_, 4): b_ for a_, b_ in c + [(98, 0)]}.items()); z.CAO = PchipInterpolator([v[0] for v in c], [v[1] for v in c]); z.xe = float(z.DOI(S[10])) if so == 4 else 0
    def that(z, u): return u + sum(p for th, p in z.PA if th < u - 1e-6)
    def cho(z, tau):      # chỗ của người: (x m, lên px, lật)
        if z.so == 4:
            a0, a1 = z.S[7], z.S[31]
            if tau < z.S[32] and tau > z.S[5]:
                q = (tau - a0) / (a1 - a0); xl, yl = z.xe - 3.5, 0
                if q < 0: w = em((tau - z.S[4]) / (a0 - z.S[4])); return float(z.DI(tau)) * (1 - w) + xl * w, 70 * w, 0
                q = min(1, q); g = math.pi - 2 * math.pi * (q * .85 + .15 * em(q)); x, y = z.xe + 3.5 * math.cos(g), 70 + 95 * math.sin(g); w = em((q - .9) / .1); return x * (1 - w) + (float(z.DI(z.S[32])) - .4) * w, y * (1 - w), int(math.sin(g) < -.02 and q < .93)
        if z.so == 2 and z.S[38] < tau < z.S[50]: q = (tau - z.S[38]) / (z.S[50] - z.S[38]); return float(z.DI(tau)), 46 * em(q / .45) * (1 - em((q - .86) / .14)), 0
        return float(z.DI(tau)), 0, 0


def dt(z, tau, hh='west'):
    j = max([i for i, v in enumerate(z.T) if tau >= v], default=-1); nx = z.T[j + 1] - tau if j + 1 < len(z.T) else 99
    if z.so == 4 and tau < z.S[31]:      # quay theo người cưỡi kiếm, vung đao đánh trả
        xh = z.cho(tau)[0]; huong = ('west' if xh < z.xe else 'east') if hh == 'west' else hh
        if j >= 0 and tau - z.T[j] < .3: return _dau('trung2', rn.TRUNG[min(10, int((tau - z.T[j]) / .03))], hh)
        w = (tau - z.S[8]) % .5; return _khung_dt('j1', min(4, int(w / .07)), huong) if tau > z.S[8] and w < .4 else _khung_dt('chay', int(tau * 26), huong)
    if j < 0: return _khung_dt('j1', max(0, min(4, int(4 - nx / .055))), hh) if nx < .27 else _khung_dt('chay', int(tau * 26), hh)
    w, k = tau - z.T[j], z.H[j][1]
    if k == 'hat': return _dau('nga2', 3 if w < .06 else 4 if w < .3 else 5, hh)
    if k == 'tren': return _dau('nga2', [4, 3, 4, 5][min(3, int(w / .05))] if j % 2 else [3, 4, 4, 5][min(3, int(w / .05))], hh)
    if z.so == 2 and k == 'dap' and w > .3: return _dau('nga2', 7, hh) if w < .4 else _khung_dt('j1', max(0, min(4, int(4 - nx / .055))), hh) if nx < .27 else _khung_dt('chay', int(tau * 26), hh)
    if k in ('nga', 'dap'): return _dau('nga2', [3, 4, 5, 6, 7, 8, 9][min(6, int(w / .075))], hh)
    if k == 'khuyu': return _dau('nga2', 6 if w < .07 else 8 if w < .14 else 7, hh) if w < .24 else _khung_dt('j1', 0, hh) if z.so != 2 or w < .34 else _khung_dt('j1', max(0, min(4, int(4 - nx / .055))), hh) if nx < .27 else _khung_dt('chay', int(tau * 26), hh)
    n = len(rn.TRUNG)
    if w > .034 * n + .06: return _khung_dt('j1', max(0, min(4, int(4 - nx / .055))), hh) if nx < .27 else _khung_dt('chay', int(tau * 26), hh)
    return _dau('trung2', rn.TRUNG[min(n - 1, int(w / .034))], hh)
def mai(ten, k):      # hình cây mai, hoa mai đặc, rõ nét
    if ('mai', ten, k) not in _m:
        a = np.array(Image.open(f'{MAI}{ten}/{k:02d}.png' if k is not None else f'{MAI}{ten}.png').convert('RGBA'))
        a[..., 3] = np.where(a[..., 3] > 110, 255, 0)
        if ten[:3] in ('moc', 'no_') or ten[:3] == 'run' and k < 14: a[:, 239:] = 0      # nụ chạm mép tranh: bỏ
        if ten[:3] == 'run': g_ = np.array(mai('no_1', 20)); a[88:, :88] = g_[88:, :88]      # thân cây giữ nguyên, chỉ hoa bay
        if ten[:3] in ('bon', 'tan'): d = (a[..., :3].max(-1) < 95) & (a[..., 3] > 0); a[d, :3] = (a[d, :3] * .4 + np.array([176, 112, 38]) * .75).clip(0, 255)      # viền đen đổi thành viền vàng
        _m[('mai', ten, k)] = Image.fromarray(a)
    return _m[('mai', ten, k)]
CANH = [1, 10, 12, 13, 14, 17, 18, 19, 21, 22, 25, 29, 30, 31, 33, 34, 35, 36, 37, 38, 39, 4, 40, 46, 47, 48, 49, 5, 50, 52, 53]      # chỉ cánh thon, cong; bỏ cánh giống trái tim
def dat_canh(c, nho, mo, px, py):      # một cánh: ảnh động vẽ thẳng ở cỡ màn; ghi vào game thì vải vẽ nửa cỡ màn (tools/ghep_canh.py)
    if type(_P[0]).__name__ == 'Vai': giua(_P[0], c.resize((max(2, round(c.width / 2)), max(2, round(c.height / 2))), Image.BOX) if nho else c, px, py, mo); return
    c = c if nho else c.resize((c.width * 2, c.height * 2), 0); _P[0].alpha_composite(rn_mo(c, mo), (max(0, round(px - c.width / 2)), max(0, round(py - c.height / 2))))
def canh_to(ds, t, t0, x, y, n, sd, bk, dai=1.2, gio=0., len_=0.):      # cánh mai rõ hình, lật xoay khi bay; gio: thổi sang phải
    w = t - t0
    if not 0 <= w < dai: return
    rg = np.random.default_rng(sd)
    for i in range(n):
        g = rg.uniform(0, 6.283); v = rg.uniform(.25, 1) * bk; q = w / dai / rg.uniform(.65, 1); pha = rg.integers(99); nho = rg.random() < .45
        if q >= 1: continue
        d = 1 - (1 - q) ** 2; px = x + math.cos(g) * v * d + gio * q * rg.uniform(.6, 1.2) + 10 * math.sin(pha + 6 * w); py = y + math.sin(g) * v * .62 * d - len_ * d + 100 * w * w * rg.uniform(.5, 1); c = mai(f'canh_{CANH[(pha + int(w * 13)) % len(CANH)]}', None); ds.append(lambda c=c, px=px, py=py, q=q, nho=nho: dat_canh(c, nho, 1 - em((q - .72) / .28), px, py))
def canh_bay(ds, t, t0, x, y, n, sd, bk, dai=1.1):      # cánh mai nhỏ rơi, xoay
    w = t - t0
    if not 0 <= w < dai: return
    rg = np.random.default_rng(sd); mau = [(255, 236, 238), (255, 196, 204), (255, 250, 240), (246, 158, 172)]
    for i in range(n):
        g = rg.uniform(0, 6.283); v = rg.uniform(.3, 1) * bk; q = w / dai / rg.uniform(.7, 1); pha = rg.uniform(0, 6.28); m = mau[rg.integers(4)]
        if q >= 1: continue
        px, py = x + math.cos(g) * v * (1 - (1 - q) ** 2) + 9 * math.sin(pha + 7 * w), y + math.sin(g) * v * .7 * (1 - (1 - q) ** 2) + 90 * w * w; c = Image.new('RGBA', (4, 2) if math.sin(pha + 11 * w) > 0 else (2, 3), m + (255,)); ds.append(lambda c=c, px=px, py=py, q=q: giua(_P[0], c, px, py, 1 - em((q - .7) / .3)))


def khung(a): return in_ra(canh(*a), a[1])
def canh(so, k):
    z = _m.get(('z', so)) or _m.setdefault(('z', so), Chieu(so)); S, X0, Y0 = z.S, z.X0, z.Y0; t = k * DT; tau, dung = rn._warp(t, z.PA); i = min(len(z.bai) - 1, int(np.searchsorted(S, tau, 'right')) - 1); c, f, _ = z.bai[i]; im = nguoi(c, f); xm = lambda v: X0 + z.cho(v)[0] * MX
    mx_, len_h, lat = z.cho(tau); x = X0 + mx_ * MX; yh = Y0 - len_h; ox, oc = X0 + float(z.DOI(tau)) * MX, float(z.CAO(tau)); d, q = dt(z, tau); d = d.copy(); rung = 0; r_ = 3 * (-1) ** k if dung else 0;
    if lat: im = im.transpose(Image.FLIP_LEFT_RIGHT)
    fx = im.width - FX if lat else FX; TC = z.T[-1]; TCt = z.that(TC - 1e-5); wC = t - TCt
    # tối nhẹ quanh trận, sâu dần trước đòn chốt
    toi = .34 * em(tau / .3) + .26 * em((tau - TC + .55) / .4); toi *= 1 - em((wC - .25) / .5); tam = (x * .5 + ox * .5, Y0 - 70)
    hoa_, quang_, sau, truoc, nen_, tren, bong = [], [], [], [], [], [], [lambda: giua(P_(), _bong(im, .34 * (1 - .5 * min(1, len_h / 120))), x + (2 * (128 - FX) if not lat else -2 * (128 - FX)), Y0 + 4 - ((len_h - 70) * .5 if so == 4 and S[7] < tau < S[31] else 0)), lambda: giua(P_(), _bong(d, .32 - .12 * min(1, oc / 90)), ox, Y0 + 5)]
    # ---- hình riêng từng chiêu
    if so == 2:      # gốc mai mọc theo nhát hất, trổ hoa theo từng nhát, nhát cuối gió cuốn hết hoa về phía địch nở thành một đóa khổng lồ
        T = z.T; ax, ay = X0 - 304, Y0 - 6 - 2 * 189
        if tau >= T[0] - .09 and wC < .75:
            if tau < T[1] - .1: cay = mai('moc_2', [1, 6, 7, 8, 9, 10, 11, 12, 13][min(8, int((tau - T[0] + .09) / .05))])
            elif wC < 0: cay = mai('no_1', int(round(np.interp(tau, [T[1], T[1] + .3, T[2], T[2] + .3, T[3], T[3] + .3], [2, 8, 8, 14, 14, 20]))))
            else: cay = mai('rung_1', [1, 6, 14, 15, 16, 17, 18][min(6, int(wC / .05))])
            mo = 1 - em((wC - .4) / .35); nen_.append(ve_rieng(cay, mo, ax, ay)); w_ = min([t - z.that(v - 1e-5) for v in T if t >= z.that(v - 1e-5)] or [9]); hq = np.array(cay).astype(float); quang_.append(SangRieng((hq[..., :3] * (hq[..., 3:] > 0) * np.array([1, .72, .4]), ax, ay, (.1 + .3 * math.exp(-w_ / .12)) * mo, 1.5)))
        for j, h in enumerate(z.H):
            hx = X0 + float(z.DOI(h[0] + .003)) * MX; hy = Y0 - h[6] - float(z.CAO(h[0])); tj = z.that(h[0] - 1e-5)
            if j < 4: canh_to(hoa_, t, tj, hx, hy, (10, 16, 16, 34)[j], 31 + j, (120, 150, 160, 250)[j], (.9, .9, .9, 1.1)[j], (30, 40, 150, 0)[j], (40, 0, 20, 70)[j])
        for m, (u_, v_) in enumerate(((52, 50), (92, 22), (104, 36), (140, 22), (152, 38), (98, 78), (160, 64), (190, 52), (166, 100), (196, 92), (222, 104), (206, 122))): canh_to(hoa_, t, TCt + .02 * (m % 5), ax + 2 * u_, ay + 2 * v_, 5, 91 + m, 46, .95, 430 - 1.2 * u_, -40)      # hoa trên cây bị gió cuốn
        if 0 <= wC < 1.15:
            hx = X0 + float(z.DOI(TC + .003)) * MX + 26; hy = Y0 - 128; hoa = mai('bong_2', int(np.interp(wC, [0, .18], [9, 16]))) if wC < .5 else mai('tan_1', int(np.interp(wC, [.5, .85], [14, 20]))); mo = 1 - em((wC - .9) / .25); nen_.append(ve_rieng(hoa, mo, hx - 160, hy - 160)); hq = np.array(hoa).astype(float); quang_.append(SangRieng((hq[..., :3] * (hq[..., 3:] > 0) * np.array([1, .75, .55]), hx - 160, hy - 160, (.2 + .5 * math.exp(-wC / .12)) * mo, 2.)))
        canh_to(hoa_, t, TCt + .5, X0 + float(z.DOI(TC + .003)) * MX + 26, Y0 - 128, 46, 77, 330, 1.2)
        w = t - z.that(T[3] - 1e-5)      # cú bổ: vòng sáng lan trên đất
        if 0 <= w < .55: sau.append((clip('an_1', min(14, 1 + int(w / .038))), xm(T[3]) + 120 - 2 * 130, Y0 - 2 * 128, .95, .6))
    if so == 3:      # kéo lê kiếm tóe lửa, hất lên ba lớp trăng khuyết; nhát chốt nứt sáng mặt sân
        if 21 <= i <= 29:
            n = kiem(c, f); u = math.radians(n[2]); hx, hy = x + 2 * (n[0] + math.sin(u) * 54 - FX), Y0 + 2 * (n[1] - math.cos(u) * 54 - FY); e = den(['tc1_1_0.png', 'tc1_2_0.png'][k // 2 % 2]); sg = em((tau - S[21]) / .15); truoc.append((vien(e[60:168, :112], 24, 0, 20, 0), hx - 2 * 98, hy + 6 - 2 * 92, .95 * sg, .8))
            for j in range(6): tia(tren, t - .03 - .04 * j, t, hx - 14 * j, hy, 16, (k - j) * 7, 2.1, .4, math.pi + .5)
        w = t - z.that(z.T[4] - 1e-5)
        for j, (tre, s, lui) in enumerate(((.13, .62, 1.7), (.07, .8, .85), (0, 1., 0))):
            v = w - tre
            if 0 <= v < .85: kf = 0 if v < .12 else min(20, 1 + int((v - .12) / .042)); e = clip('trang_1', max(1, kf)); e = nd.zoom(e[:156], (s, s, 1), order=0) if s < 1 else e[:156]; cx = xm(S[30]) + 40 + (250 * em(v / .5) - lui * 60); sau.append((vien(e, 30, 0, 10, 0), cx - 2 * 90 * s, Y0 + 8 - 2 * 151 * s, 1.1 if s == 1 else .8, .6))
        if 0 <= wC < 1.: e = den('nut_2_0.png')[5:43]; n_ = int(256 * em(wC / .1 + .3)); mo = 1 - em((wC - .4) / .5); truoc_dat = (vien(e[:, :max(8, n_)], 30, 30, 0, 0), xm(TC) + 60, Y0 - 34, 1.05 * mo, .9); sau.append(truoc_dat)
    if so == 4:      # dòng sáng: vòng quanh địch lúc cưỡi kiếm, đỡ chân lúc múa trên không, vỡ sóng khi bổ xuống
        w0 = tau - S[6]; mo = em(w0 / .35) * (1 - em((tau - S[32]) / .3))
        if mo > .02: e = clip('vong_1', (int(t / .035) % 20) + 1); sau.append((e, X0 + z.xe * MX - 256, Y0 - 88 - 172, .95 * mo, .5))
        if i >= 32 and wC < .1:
            mo = em((tau - S[32]) / .2) * (1 - em(wC / .1)); e = clip('song_1', (int(t / .04) % 20) + 1); sau.append((vien(e, 40, 50, 10, 14), (x + ox) / 2 - 2 * 130, Y0 - 104 - 2 * 74, .9 * mo, .45))
        elif S[4] <= tau < S[13]: mo = em((tau - S[4]) / .12) * (1 - em((tau - S[9]) / .18)); e = clip('song_1', (int(t / .04) % 20) + 1); sau.append((vien(e, 60, 50, 10, 14), x - 2 * 190, yh - 20 - 2 * 74, .9 * mo, .45))
        if 0 <= wC < .75: kf = 1 if wC < .1 else min(20, 1 + int((wC - .1) / .042)); e = clip('vo_1', kf); sau.append((vien(e, 22, 22, 8, 0), X0 + float(z.DOI(TC + .003)) * MX - 2 * 104, Y0 + 16 - 2 * 158, 1.1, .6))
    if so == 5:
        hop, roi = S[18] + .42, TC; hien = em((tau - S[2]) / .3)
        for j, (dx, dy, lt, _t, k0, k1, (chv, det, loai)) in THAY.items():
            tm = z.TT[j]; w = tau - tm; xe = float(z.DOI(z.TT[3])); sx_, sy_ = xe + dx, dy; hx_ = xe + (2.45 if lt else -2.45) * (1.12 if loai else 1); hy_ = dy * .42; vao = em((w + .15) / .13); gx_, gy_ = X0 + (sx_ + (hx_ - sx_) * vao) * MX, Y0 + sy_ + (hy_ - sy_) * vao; tan = em((w - .17) / .16)
            if hien <= .02 or tan >= .98: continue
            g = thay(j, 0 if w < -.15 else k0 if w < 0 else k1); mo = .97 * hien * (1 - tan); g = rn_mo(g.transpose(Image.FLIP_LEFT_RIGHT) if lt else g, mo); hq = np.array(g).astype(float); quang_.append((hq[..., :3] * (hq[..., 3:] > 0) * np.array([1, .8, .4]), gx_ - 2 * (256 - FX if lt else FX), gy_ - 60 * tan - 2 * FY, .16 * mo, 1.8)); nen_ += [(gy_, lambda g=g, gx_=gx_, gy_=gy_ - 60 * tan, l_=256 - FX if lt else FX: dan(P_(), g, gx_ - 2 * l_, gy_ - 2 * FY))]
            wt = t - z.that(tm - 1e-5)
            if 0 <= wt < .3:
                n1, n2 = kiem(TM[j], k0), kiem(TM[j], k1)
                if loai == 'dam': e, of = dam_sang(n2, wt / .3, 1.6)
                else: dd = em((wt - .06) / .2); e, of = vetb(n1, n2, chv, min(1, .6 + wt / .05), dd * .96, det, .85 * (1 - .8 * dd), 1.4)
                if lt: e = e[:, ::-1]
                sau.append((e, gx_ - 2 * (e.shape[1] - FX - of if lt else FX + of), gy_ - 2 * (FY + of), .95, .5))
            if w > .24:      # thầy hóa thành vệt sáng bay lên nhập vào cự kiếm
                v = em((w - .24) / .3); tx, ty = ox + 6, Y0 - 330
                for m in range(16): vv = max(0, v - m * .025); px, py = gx_ + (tx - gx_) * vv, gy_ - 90 + (ty - gy_ + 90) * vv - 60 * math.sin(vv * math.pi); s = Image.new('RGBA', (max(1, 5 - m // 3), max(1, 5 - m // 3)), ((255, 250, 220) if m < 3 else (255, 214, 110)) + (255,)); tren.append(lambda s=s, px=px, py=py: giua(P_(), s, px, py)) if .04 < vv < 1 else None
        nen_ = [g for _, g in sorted(nen_, key=lambda v_: v_[0])]
        gom = em((tau - z.TT[3] - .3) / .6); xk = X0 + float(z.DOI(z.TT[3])) * MX + 10
        if gom > .02 and wC < .75:
            K = dac('cukiem_2_0.png').crop((0, 0, 112, 216)); cao = Y0 + 8 if wC >= 0 else Y0 - 330 + 130 * em(gom) if tau < TC - .07 else Y0 - 200 + 208 * ((tau - TC + .07) / .07) ** 2; mo = gom * .98 * (1 - em((wC - .35) / .35)); s2 = rn_mo(K, mo); nen_.append(lambda: dan(P_(), s2, xk - 112, cao - 2 * 211)); qg = np.array(K)[..., :3].astype(float) * (np.array(K)[..., 3:] > 0) * np.array([1, .85, .5]); quang_.append((qg, xk - 112, cao - 422, .22 * mo, 1.6 + (1.4 * math.exp(-wC / .1) if wC >= 0 else 0)))
        if 0 <= wC < .6:
            kf = min(11, 1 + int(wC / .05)); e = clip('an_1', kf); sau.append((e, xk - 2 * 130, Y0 - 2 * 128, 1.05, .6))
            e = b3.den('ta3_1_0.png') if wC < .08 else clip('bung_2', min(20, 2 + int((wC - .08) / .045))); sau.append((vien(e[:168], 24, 24, 46, 0), xk - 2 * 113, Y0 + 10 - 2 * 164, .55, .4)) if wC < .3 else None
    # ---- vệt chém, đâm
    for m, (i0, i1, ch, det, day, dai) in enumerate(z.chem):
        T0 = S[i1]; w = t - z.that(T0 - 1e-5); lon = i1 == z.chem[-1][1]; dd = em((w - (.1 if lon else .07)) / (.3 if lon else .2)); sau_ = z.chem[m + 1][1] if m + 1 < len(z.chem) else None
        if w < 0 or dd >= .97 or (sau_ and tau >= S[sau_]): continue
        n1, n2 = kiem(*z.bai[i0][:2]), kiem(*z.bai[i1][:2]); e, of = vetb(n1, n2, ch, min(1, .55 + w / .05), dd * .96, det, day * (1 - .85 * dd), dai); hh = z.cho(T0)[1]; sau.append((e, xm(T0) - 2 * (FX + of), Y0 - hh - 2 * (FY + of), 1.12 * (1 - em((dd - .45) / .4)), .55))
    for i1, dai in z.dam:
        w = t - z.that(S[i1] - 1e-5); lon = dai > 2; e_ = .42 if lon else .24
        if 0 <= w < e_: e, of = dam_sang(kiem(*z.bai[i1][:2]), w / e_, dai); truoc.append((e, xm(S[i1]) - 2 * (FX + of), Y0 - 2 * (FY + of), 1.1, .6))
    for j, (t0, kieu, p, lon, kc, day, hy) in enumerate(z.H):
        w = t - z.that(t0 - 1e-5); hx = X0 + float(z.DOI(t0 + .003)) * MX + (0 if kc is None else 4); hy = Y0 - hy - float(z.CAO(t0))
        if 0 <= w < .055: d = _nhuom(d, (255, 236, 170), .2)
        if 0 <= w < .15: s = co(sao(lon), (.8 if lon else .5) * (.7 + .3 * min(1, w / .05))); tren.append(lambda s=s, hx=hx, hy=hy, w=w: giua(P_(), s, hx, hy, 1 - em((w - .06) / .09)))
        cuoi = j == len(z.H) - 1; tia(tren, z.that(t0 - 1e-5), t, hx, hy, 60 if cuoi else 34 if lon else 18, 21 + j, 1.7 if cuoi else 1.3 if lon else 1., .55 if cuoi else .32)
        if w >= 0: rung = max(rung, (20 if cuoi else 12 if lon else 5) * math.exp(-w / (.1 if cuoi else .07)))
    truoc_hero = so == 4 and len_h > 80      # đang lượn phía sau địch
    H = ('nguoi', [lambda: dan(P_(), im, x - 2 * fx, yh - 2 * FY)]); D = ('dich', [lambda: dan(P_(), d, ox + r_ - 2 * q[0], Y0 - oc - 2 * q[1])]); hai = [H, D, ('sang', truoc)] if truoc_hero else [D, ('hinh', hoa_), ('sang', truoc), H]
    return dict(lop=[('bong', bong), ('sang', quang_), ('hinh', nen_), ('sang', sau)] + hai + [('hinh', tren)], toi=toi, tam=tam, mk=(340, 200), rung=rung, nguoi=((c, f, lat), im, x, yh, Y0 - (1 if truoc_hero else 0), (fx, FY)), dich=(ox + r_, Y0, oc))
class SangRieng(tuple): pass      # mảng sáng ghi vào game thành hình riêng (dùng chung nhiều nhịp), k gốc = .5
def ve_rieng(im, mo, x, y):      # hình đặc ghi vào game thành hình riêng
    f = lambda: dan(P_(), im if mo > .98 else rn_mo(im, mo), x, y); f.rieng = (lambda: dan(P_(), im, x, y), 1. if mo > .98 else mo); return f
def rn_mo(s, mo): s = s.copy(); s.putalpha(s.split()[3].point(lambda v: int(v * max(0, min(1, mo))))); return s


if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    so = int(sys.argv[1]); z = Chieu(so); n = int(z.het / DT); soi = len(sys.argv) > 2; I = [int(v) for v in sys.argv[2].split(',')] if soi and ':' not in sys.argv[2] else list(range(*[int(v) for v in sys.argv[2].split(':')])) if soi else range(n); print(so, n, 'khung', round(z.het, 2), 'giây; trúng', [round(z.that(v) / DT) for v in z.T])
    with ProcessPoolExecutor(int(os.environ.get('NHAN', 5))) as ex: A = list(ex.map(khung, [(so, min(v, n - 1)) for v in I]))
    if soi and len(I) <= 6: Z = Image.new('RGB', (2 * W_, -(-len(I) // 2) * H_)); [Z.paste(a, (j % 2 * W_, j // 2 * H_)) for j, a in enumerate(A)]; Z.save(sys.argv[3])
    elif soi:
        W = Image.new('RGB', (4 * 480, -(-len(I) // 4) * 252))
        for j, a in enumerate(A): W.paste(a.resize((480, 252), Image.LANCZOS), (j % 4 * 480, j // 4 * 252)); ImageDraw.Draw(W).text((j % 4 * 480 + 4, j // 4 * 252 + 4), str(I[j]), fill='red')
        W.save(sys.argv[3])
    else:
        bm = mau_chung(A[::2]); B = [a.quantize(palette=bm, dither=0) for a in A]
        for ten, ms in (('', 30), ('_cham', 80)): rn.luu((B, f'gen_ai/tong_hop/kiem_nam_b3_chieu{so}{ten}.gif', ms))
