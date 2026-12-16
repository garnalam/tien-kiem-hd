"""Ảnh động 5 chiêu Kim kiếm nữ, 3 hướng, số đo theo máy quay thật. python tools/gif_chieu_kiem_nu.py 1 [khung soi]
Thêm 'so' ở cuối: ghép cạnh kiếm nam -> gen_ai/tong_hop/kiem_nam_nu_chieu<n>.gif"""
import sys; sys.path.insert(0, 'tools')
import numpy as np
from scipy import ndimage as nd
from PIL import Image, ImageDraw
from don_ghep import chan
from gif_chieu_kiem_nam import doc, dan, bong, F, DT, NG, SA, HU, HG
import gif_chieu_kiem_nam as gn
L_ = 'gen_ai/ket_qua/kim/lua_kim/'
_lu = {}
# chiêu 1: (khung bật bay, khung đáp, quãng bay m, độ cao dải lụa (điểm ảnh, từ chân))
NT = {'east': (6, 14, 6.5, 47), 'south': (7, 12, 5.6, 0), 'north': (4, 13, 5.8, 34)}
# én: (chỗ dọc theo đường bay 0-1, hướng bay ngang, hướng lên, chậm, lật)
EN = {'east': [(.15, 250, -210, .00), (.32, 300, -120, .05), (.50, 290, -260, .03), (.66, 330, -60, .09), (.82, 300, -180, .06), (.97, 340, -110, .11)],
      'south': [(.10, -190, -130, .00), (.28, 200, -150, .05), (.48, -230, -60, .03), (.64, 230, -70, .08), (.82, -200, 30, .06), (.97, 210, 40, .10)],
      'north': [(.10, 200, -60, .00), (.28, -210, -90, .05), (.48, 220, -150, .03), (.64, -200, -190, .08), (.82, 190, -240, .06), (.97, -170, -260, .10)]}


def nhat_thiem(P, h, X, Y, t):
    if not _lu:
        for k in ('dai', 'ngan'): _lu[k] = (doc(f'{L_}{k}_luon/*.png')[:8], doc(f'{L_}{k}_tan/*.png')[1:13])
        _lu['en'] = doc(L_ + 'en_bay/*.png')[:8]
    f, c, g, s0 = B[h]; hx, hy = HG[h]; G_ = NG if hx else SA; kb, kd, XX, cao = NT[h]; tb, td = s0[kb], s0[kd]
    cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0); u = t - tb; e = lambda v: min(1, max(0, v / (td - tb)))
    di = lambda v: XX * (1 - (1 - e(v)) ** 1.8)
    at = lambda v: (X + hx * di(v) * G_, Y + hy * di(v) * G_); x, y = at(u)
    k = 'dai' if hx else 'ngan'; dau, dl = (17, 204) if hx else (10, 124); T = t - td - .16; goc = -10 if hx else 0 if hy > 0 else -8
    def lua():
        if u < .03: return
        n = int(T * 18)
        im = _lu[k][0][int(u * 18) % 8] if T < 0 else _lu[k][1][n] if n < len(_lu[k][1]) else None
        if im is None: return
        hien = di(u) * G_ / 2 - goc + (14 if hx else 46 if hy > 0 else 12)
        if hien < dl: im = im.copy(); im.paste((0, 0, 0, 0), (round(dau + hien), 0, im.width, im.height))
        if hx: dan(P, im, X + (goc - dau) * 2, Y - cao * 2 - im.height)
        else:
            im = im.rotate(-90 if hy > 0 else 90, expand=True); dan(P, im, X - im.width, (Y - cao * 2 + (goc - dau) * 2) if hy > 0 else (Y - cao * 2 - (goc - dau) * 2 - im.height * 2))
    def en(sau):      # con nào cất cánh sát người thì vẽ sau lưng người, không che mặt
        for i, (p, vx, vy, tre) in enumerate(EN[h]):
            v = T - tre
            if not 0 <= v < .62 or (p > .4) != sau: continue
            im = _lu['en'][(int(v * 22) + i * 3) % 8]
            if vx < 0: im = im.transpose(Image.FLIP_LEFT_RIGHT)
            w = v + v * v * .9; q = (goc + p * dl) * 2; a, b = (X + q, Y - cao * 2) if hx else (X, Y - cao * 2 + hy * q)
            dan(P, im, a + vx * w - im.width, b + vy * w - im.height, min(1, (.62 - v) / .2))
    def ma():
        for i in (2, 1):
            v = u - i * .05
            if v > .03 and t < td + .05: a, b = at(v); dan(P, bong(f[cur]), a - c[0] * 2, b - c[1] * 2, .42 - i * .12)
    nguoi = lambda: dan(P, f[cur], x - c[0] * 2, y - c[1] * 2)
    lua(); ma(); en(True); nguoi(); en(False)


# chiêu 2: (khung bắt đầu quét kiếm, khung đứng yên giơ kiếm, khung vẩy kiếm, góc bắt đầu vòng hoa)
MV = {'east': (3, 12, 20, 90), 'south': (2, 11, 18, 150), 'north': (2, 8, 17, 30)}
_mv = {}


def moc_vong(im, w, g0):      # vòng hoa mới mọc được phần w (0-1), bắt đầu từ góc g0
    a = np.array(im); yy, xx = np.mgrid[:im.height, :im.width]; goc = (np.degrees(np.arctan2((yy - 74) / .77, xx - 116)) - g0) % 360; lb, n = nd.label(a[..., 3] > 0, np.ones((3, 3))); sz = nd.sum(lb > 0, lb, range(n + 1)); gi = np.arange(n + 1); tb_ = nd.mean(goc, lb, gi)      # cánh hoa hiện nguyên cánh, chỉ nét gió mới kéo dài dần
    a[np.where(sz[lb] < 60, tb_[lb], goc + (a[..., 0] % 7) * 2) > w * 360, 3] = 0; return Image.fromarray(a)


def mai_vu(P, h, X, Y, t):
    if not _mv: _mv.update(x=doc('gen_ai/ket_qua/kim/mai_vu/xoay/*.png')[:12], b=[Image.open(f'gen_ai/ket_qua/kim/mai_vu/bung_a/{i:02d}.png').convert('RGBA') for i in (1, 2, 3, 4, 5, 7, 8, 9, 10, 11, 12)])
    f, c, g, s0 = B[h]; hx, hy = HG[h]; k1, k2, k3, g0 = MV[h]; t1, t2, t3 = s0[k1], s0[k2], s0[k3]; cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0)
    u = t - t1; im = None; cao = 8 + 22 * min(1, max(0, (t - t1 - .25) / .45)); dx = dy = 0
    if u >= 0 and t < t3 + .03:      # vòng hoa mọc theo đường kiếm, càng lúc càng nhanh
        im = _mv['x'][int(u * 16 + u * u * 5) % 12]; w = min(1, u / .42)
        if w < 1:
            im = moc_vong(im, w, g0)
        tam = (116, 74)
    elif t >= t3 + .03:
        v = t - t3 - .03; k = int(v * 30) if v < .1 else 3 + int((v - .1) * 13)
        if k < len(_mv['b']): im = _mv['b'][k]; tam = (132, 98); d = 1.1 * (1 - (1 - min(1, v / .35)) ** 3); dx, dy = hx * d * NG, hy * d * SA; cao -= 22 * max(0, v - .15)
    def vong(nua):
        if im is None: return
        q = im.copy(); q.paste((0, 0, 0, 0), (0, tam[1], q.width, q.height) if nua == 0 else (0, 0, q.width, tam[1])); dan(P, q, X + dx - tam[0] * 2, Y + dy - (cao + tam[1]) * 2)
    vong(0); dan(P, f[cur], X - c[0] * 2, Y - c[1] * 2); vong(1)


# chiêu 3: (khung rời đất, khung chạm đất, khung chém 1, khung chém 2, chỗ mũi kiếm lúc chém (điểm ảnh từ chân))
KK = {'east': (3, 10, 6, 10, (56, -44)), 'south': (3, 10, 6, 9, (0, -14)), 'north': (3, 11, 6, 8, (0, -84))}
LUI, XA3, BEN = 1.6, 5.6, 1.9      # m: bật lùi, chỗ hai lưỡi gặp nhau, độ tỏa ngang
_kk = {}


def kiem_khi(P, h, X, Y, t):
    if not _kk: _kk.update(l=[a.resize((144, 88), 0) for a in doc('gen_ai/ket_qua/kim/trang_doi/luoi_bay/*.png')[3:11]], x=doc('gen_ai/ket_qua/kim/trang_doi/x_tan/*.png')[:10])
    f, c, g, s0 = B[h]; hx, hy = HG[h]; G_ = NG if hx else SA; kr, kd, k1, k2, (mx, my) = KK[h]; tr, td = s0[kr], s0[kd]; cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0)
    lui = lambda v: -LUI * (1 - (1 - min(1, max(0, (v - tr) / (td - tr)))) ** 1.7); x, y = X + hx * lui(t) * G_, Y + hy * lui(t) * G_
    tg = s0[k2] + .40; gx, gy = X + hx * XA3 * G_, Y + hy * XA3 * G_ - 26 * 2
    def luoi():
        for ta, ben in ((s0[k1], -1), (s0[k2], 1)):
            if not ta <= t < tg: continue
            ax, ay = X + hx * lui(ta) * G_ + mx * 2, Y + hy * lui(ta) * G_ + my * 2
            def o(w):
                l = ben * BEN * np.sin(np.pi * w ** .9)
                return ax + (gx - ax) * w + (0 if hx else l * NG), ay + (gy - ay) * w + (l * SA if hx else 0)
            w = ((t - ta) / (tg - ta)) ** 1.25; a, b = o(w); a2, b2 = o(min(1.02, w + .03)); a1, b1 = o(max(0, w - .01)); goc = -np.degrees(np.arctan2(b2 - b1, a2 - a1))
            im = _kk['l'][int((t - ta) * 24) % 8]
            if w < .12: im = im.copy(); im.paste((0, 0, 0, 0), (0, 0, 100, 88))
            im = im.rotate(goc, Image.NEAREST, expand=True); r = np.radians(goc); dan(P, im, a - im.width - 46 * 2 * np.cos(r), b - im.height + 46 * 2 * np.sin(r))
    def cheo():
        k = int((t - tg) * 17)
        if t >= tg and k < 10: dan(P, _kk['x'][k], gx - 94 * 2, gy - 71 * 2)
    def ma():
        for i in (2, 1):
            v = t - i * .06
            if tr + .03 < v and t < td + .05: dan(P, bong(f[cur]), X + hx * lui(v) * G_ - c[0] * 2, Y + hy * lui(v) * G_ - c[1] * 2, .4 - i * .12)
    if h == 'north': luoi(); cheo()
    ma(); dan(P, f[cur], x - c[0] * 2, y - c[1] * 2)
    if h != 'north': luoi(); cheo()


# chiêu 4: (khung phóng, khung bắt kiếm, tay lúc phóng, tay lúc bắt (điểm ảnh từ chân), hướng kiếm lúc về tay (độ))
NK = {'east': (2, 19, (41, -33), (27, -25), 33), 'south': (2, 18, (-28, -24), (-28, -24), 205), 'north': (2, 17, (12, -72), (22, -42), 78)}
# đường kiếm: (tới trước m, sang ngang m); dấu True = xuyên qua địch
DK = [(2.6, .2, 0), (5., 0, 1), (7.4, -.5, 0), (8., .7, 0), (6.8, 1.3, 0), (5., 0, 1), (3.7, -1.2, 0), (3., -.3, 0), (3.7, .9, 0), (5., 0, 1), (6.6, -1.5, 0), (5.4, -2.3, 0), (2.8, -1.7, 0)]
VX, VY = (10, 93), (30, 36)      # phần đuôi mảnh của vệt sáng trong ảnh
_nk = {}


def duong(h, X, Y):      # đường cong mượt đi qua các mốc, chia đều theo quãng đường
    hx, hy = HG[h]; k1, k2, p1, p2, _ = NK[h]; q = [(X + p1[0] * 2, Y + p1[1] * 2)]
    q += [(X + a * hx * NG, Y + b * SA * 1.25 - 48) if hx else (X + b * NG * (.95 if hy > 0 else -.95), Y + hy * a * SA - 48) for a, b, _ in DK] + [(X + p2[0] * 2, Y + p2[1] * 2)]
    q = np.array([q[0]] + q + [q[-1]], float); o = []; moc = []
    for i in range(1, len(q) - 2):
        moc.append(len(o)); a, b, c, d = q[i - 1:i + 3]
        for w in np.arange(0, 1, .02): o.append(.5 * (2 * b + (c - a) * w + (2 * a - 5 * b + 4 * c - d) * w * w + (3 * b - a - 3 * c + d) * w ** 3))
    o = np.array(o + [q[-1]]); s = np.r_[0, np.cumsum(np.hypot(*np.diff(o, axis=0).T))]; return o, s, [s[moc[i + 1]] for i, m in enumerate(DK) if m[2]]


def ngu_kiem(P, h, X, Y, t):
    if not _nk:
        b_ = doc('gen_ai/ket_qua/kim/kiem_bay/bay/*.png'); _nk.update(b=[Image.fromarray(np.roll(np.array(b_[i]), 1, 0)).resize((126, 46), 0) for i in (0, 1, 2, 3, 4, 8, 9, 10, 11)],      # thu nhỏ cho bằng kiếm trên tay
            t=doc('gen_ai/ket_qua/kim/kiem_bay/trung_no/*.png')[:6])
        v = np.array(Image.open('gen_ai/ket_qua/kim/trang_doi/bay_3.png').convert('RGBA')); _nk['v'] = v[VY[0]:VY[1], VX[0]:VX[1]]
    f, c, g, s0 = B[h]; k1, k2, p1, p2, gc = NK[h]; t1, t2 = s0[k1], s0[k2]; cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0)
    if h not in _nk: _nk[h] = duong(h, X, Y)
    o, s, hit = _nk[h]; L = s[-1]; ss = lambda v: L * np.clip(v, 0, 1); at = lambda d: np.array([np.interp(d, s, o[:, 0]), np.interp(d, s, o[:, 1])]); w = (t - t1) / (t2 - t1)
    def kiem():
        if not 0 <= w < 1: return
        d = ss(w); p = at(d); q = at(min(L, d + 6)) - at(max(0, d - 6)); goc = np.degrees(np.arctan2(-q[1], q[0]))
        if w > .88: lech = (gc - goc + 180) % 360 - 180; goc += lech * ((w - .88) / .12) ** .7      # xoay chuôi về tay
        T = _nk['v']; n = T.shape[1]; a = np.array(P); xa = min(1, (1 - w) / .1)
        for u in range(n * 2):      # vệt sáng uốn theo đường bay
            e = d - u * 1.5
            if e < 0 or u / 2 > n * xa: break
            m = at(e); z = at(min(L, e + 4)) - at(max(0, e - 4)); z = z / (np.hypot(*z) + 1e-6)
            for k in range(T.shape[0]):
                px = T[k, n - 1 - u // 2]
                if px[3] < 128: continue
                x, y = m + np.array([-z[1], z[0]]) * (k - T.shape[0] / 2) * 2; x, y = int(x // 2 * 2), int(y // 2 * 2)
                if 0 <= x < a.shape[1] - 1 and 0 <= y < a.shape[0] - 1: a[y:y + 2, x:x + 2] = px
        P.paste(Image.fromarray(a))
        im = _nk['b'][int(t * 20) % 9]; im = im.resize((im.width * 2, im.height * 2), 0); r = np.radians(goc); cx, cy = im.width / 2, im.height / 2; dx, dy = 75 * 2 - cx, 21 * 2 - cy
        im = im.rotate(goc, Image.NEAREST, expand=True); qx, qy = dx * np.cos(r) + dy * np.sin(r), -dx * np.sin(r) + dy * np.cos(r); Z = Image.new('RGBA', P.size); Z.paste(im, (round(p[0] - qx - im.width / 2), round(p[1] - qy - im.height / 2))); P.alpha_composite(Z)
    def trung():
        for i, d in enumerate(hit):
            k = int((t - (t1 + d / L * (t2 - t1) - .05)) * 20); p = at(d)
            if 0 <= k < 6: im = _nk['t'][k]; im = im if i != 1 else im.transpose(Image.FLIP_LEFT_RIGHT); dan(P, im, p[0] - 96, p[1] - 96)
    if h == 'north' and w < .9: kiem(); trung()
    dan(P, f[cur], X - c[0] * 2, Y - c[1] * 2)
    if h != 'north' or w >= .9: kiem(); trung()


# chiêu 5: khung hất kiếm, chỗ sen mọc (m trước mặt; nhìn xuống phải xa để sen không che người)
VK = {'east': (12, 5.4), 'south': (15, 8.8), 'north': (10, 6.3)}
_vk = {}


def van_kiem(P, h, X, Y, t):
    K_ = 'gen_ai/ket_qua/kim/sen_kiem/'
    if not _vk: _vk.update(m=doc(K_ + 'khep/*.png')[3:12][::-1], r=doc(K_ + 'rung/*.png')[:8], v=[a for i, a in enumerate(doc(K_ + 'vo/*.png')[2:14]) if i not in (1, 2)], t=doc(K_ + 'tran_mo/*.png')[:12][::-1])
    f, c, g, s0 = B[h]; hx, hy = HG[h]; G_ = NG if hx else SA; kc, xa = VK[h]; tc = s0[kc]; cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0); tm = tc + .03; tv = tm + .30 + .50
    lac = (-1) ** int(t / DT) * 3 * max(0, 1 - (t - tm) / .25) if t >= tm else 0; gx, gy = X + hx * xa * G_, Y + hy * xa * G_ + lac; Y = Y + lac
    def tran():      # vòng sen vẽ dần trên đất báo chỗ, mờ đi lúc sen vỡ
        u = t - (tc - .62)
        if u >= 0 and t < tv + .25: dan(P, _vk['t'][min(11, int(u / .05))], gx - 104 * 2, gy - 58 * 2, min(1, (tv + .25 - t) / .25))
    def sen():
        u = t - tm
        if u < 0: return
        k = int((t - tv) * 17); im = _vk['m'][int(u / .034)] if u < .30 else _vk['r'][int((u - .30) * 18) % 8] if t < tv else _vk['v'][k] if k < len(_vk['v']) else None
        if im: dan(P, im, gx - 120 * 2, gy - 163 * 2)
    nguoi = lambda: dan(P, f[cur], X - c[0] * 2, Y - c[1] * 2)
    tran()
    if h == 'south': nguoi(); sen()
    else: sen(); nguoi()


CHIEU = {'1': ('kn1_nhat_thiem', 'Kim Quang Nhất Thiểm', nhat_thiem), '2': ('kn2_mai_hoa', 'Mai Hoa Kiếm Vũ', mai_vu), '3': ('kn3_kiem_khi', 'Kiếm Khí Trảm', kiem_khi), '4': ('kn4_ngu_kiem', 'Ngự Kiếm Phi Tiên', ngu_kiem), '5': ('kn5_van_kiem', 'Vạn Kiếm Quy Tông', van_kiem)}
NHIP1 = {'east': [.12, .06, .06, .06, .06, .05] + [.045] * 8 + [.10, .10, .10, .09, .08, .08, .08, .1], 'south': [.12, .06, .05, .05, .05, .05, .07] + [.07] * 5 + [.07, .09, .10, .10, .09, .08, .08, .1], 'north': [.12, .08, .08, .07] + [.042] * 9 + [.07, .08, .09, .10, .09, .08, .08, .1]}
NHIP2 = {'east': [.12, .06, .06] + [.06] * 9 + [.07] * 6 + [.06, .05, .05, .09, .11, .11, .1, .08, .1], 'south': [.12, .07] + [.07] * 4 + [.06] * 5 + [.08] * 6 + [.05, .05, .1, .11, .11, .08, .1], 'north': [.12, .07] + [.08] * 6 + [.07] * 8 + [.05, .05, .11, .11, .09, .1]}
NHIP3 = {'east': [.12, .06, .06, .05, .05, .07, .05, .06, .05, .06, .05, .05] + [.07] * 7 + [.08, .1], 'south': [.12, .06, .05, .05, .05, .07, .05, .06, .05, .05, .06, .06] + [.08] * 6 + [.08, .1], 'north': [.12, .06, .05, .05, .05, .07, .06, .07, .05, .05, .05, .05] + [.07] * 8 + [.08, .1]}
NHIP4 = {'east': [.12, .08, .07, .05, .05, .06] + [.095] * 13 + [.1, .09, .1], 'south': [.12, .08, .07, .06, .06, .06, .06, .06] + [.1] * 10 + [.1, .08, .08, .1], 'north': [.12, .08, .07] + [.097] * 14 + [.1, .1]}
NHIP5 = {'east': [.1, .07, .08, .08, .08, .08, .07, .06, .06, .06, .08, .045, .05, .08] + [.1] * 7 + [.09, .1], 'south': [.1] + [.065] * 11 + [.06, .05, .045, .06] + [.12] * 4 + [.1] * 4, 'north': [.1] + [.08] * 7 + [.1, .05, .08] + [.09] * 10 + [.08, .1]}
KH = {'1': ([('east', 860, 230, 420, 'ngang'), ('south', 400, 200, 300, 'xuống'), ('north', 400, 200, 500, 'lên')], 600), '2': ([('east', 560, 280, 400, 'ngang'), ('south', 460, 230, 360, 'xuống'), ('north', 460, 230, 420, 'lên')], 620), '3': ([('east', 760, 230, 400, 'ngang'), ('south', 420, 210, 290, 'xuống'), ('north', 420, 210, 490, 'lên')], 620), '4': ([('east', 760, 130, 330, 'ngang'), ('south', 480, 280, 230, 'xuống'), ('north', 480, 280, 500, 'lên')], 600), '5': ([('east', 680, 160, 480, 'ngang'), ('south', 440, 220, 220, 'xuống'), ('north', 440, 220, 590, 'lên')], 700)}


def dung(so):
    don, ten, ve = CHIEU[so]; B.clear(); NH = {'1': NHIP1, '2': NHIP2, '3': NHIP3, '4': NHIP4, '5': NHIP5}[so]
    for h in HU: f = doc(f'gen_ai/don_moi/kim_kiem/{don}/sach/{h}/*.png'); g = NH[h]; assert len(g) == len(f), (h, len(g), len(f)); B[h] = (f, CH0.get(h) or chan(f[0]), g, [sum(g[:i]) for i in range(len(g))])
    O, CH = KH[so]; A = []
    for k in range(int((max(sum(b[2]) for b in B.values()) + .3) / DT)):
        W = Image.new('RGBA', (sum(o[1] for o in O), CH), (64, 78, 60, 255)); ox = 0
        for h, rg, X, Y, chu in O:
            P = Image.new('RGBA', (rg, CH)); ve(P, h, X, Y, k * DT); W.alpha_composite(P, (ox, 0)); ImageDraw.Draw(W).text((ox + 12, 8), f'{ten} (nữ), {chu}', font=F, fill='white'); ox += rg
        A.append(W.convert('RGB'))
    return A


B = {}
CH0 = {'south': (142, 169)}      # nhìn xuống: tua kiếm thõng thấp hơn chân nên không dò tự động được
if __name__ == '__main__':
    so = sys.argv[1]; A = dung(so); P = [a.quantize(220, dither=0) for a in A]
    for e, ms in (('', 30), ('_cham', 90)): P[0].save(f'gen_ai/tong_hop/kiem_nu_chieu{so}{e}.gif', save_all=True, append_images=P[1:], duration=ms, loop=0)
    I = [int(x) for x in sys.argv[2].split(',')]; r = 1000 / A[0].width; hh = round(A[0].height * r); V = Image.new('RGB', (2000, (len(I) + 1) // 2 * hh))
    for j, a in enumerate(I): V.paste(A[min(a, len(A) - 1)].resize((1000, hh)), (j % 2 * 1000, j // 2 * hh))
    V.save('C:/Users/itadori-tran/AppData/Local/Temp/claude/s/sk/a.png'); print(len(A))
    if 'so' in sys.argv:      # cạnh kiếm nam
        N = Image.open(f'gen_ai/tong_hop/kiem_nam_chieu{so}.gif'); Q = []; M = []
        for k in range(N.n_frames): N.seek(k); n = N.convert('RGB'); M += [n] * max(1, round(N.info['duration'] / 30))      # GIF gộp khung đứng yên, phải trải lại cho đúng nhịp
        for k in range(max(len(M), len(A))):
            n = M[min(k, len(M) - 1)]; a = A[min(k, len(A) - 1)]; W = Image.new('RGB', (max(n.width, a.width), n.height + a.height + 6), (30, 36, 28)); W.paste(n, (0, 0)); W.paste(a, (0, n.height + 6)); Q.append(W.quantize(220, dither=0))
        Q[0].save(f'gen_ai/tong_hop/kiem_nam_nu_chieu{so}.gif', save_all=True, append_images=Q[1:], duration=30, loop=0)
