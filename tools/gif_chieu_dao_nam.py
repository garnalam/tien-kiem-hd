"""Ảnh động chiêu đao nam (Chu Dã, Hỏa), 3 hướng, số đo theo máy quay thật. python tools/gif_chieu_dao_nam.py 1 [khung soi, cách nhau dấu phẩy] [ảnh soi]
Dùng chung máy dựng với quạt nữ / trượng nam. Hiệu ứng từ gen_ai/ket_qua/hoa/<bộ>/ (PixelLab), ở đây chỉ co giãn, lật, xoay, uốn, đặt chỗ, mờ dần."""
import sys; sys.path.insert(0, 'tools')
from scipy.interpolate import PchipInterpolator
import numpy as np
from PIL import Image, ImageChops, ImageDraw
import gif_chieu_truong_nam as g, rong_lua as rl
from gif_chieu_truong_nam import doc, dan, giua, co, em, day, F, DT, NG, SA, HU, HG, C, CH
B = {}; RUNG = {}; _h = {}; K1 = 'gen_ai/ket_qua/hoa/'; TAU = 2 * np.pi; KV = SA / NG; GAME = False; XUAT = {}      # GAME: đang ghi hình cho game (tools/ghep_dao_nam.py)


def hu(ten, bo):
    if (bo, ten) not in _h: _h[(bo, ten)] = doc(f'{K1}{bo}/{ten}/*.png')
    return _h[(bo, ten)]


_q = {}


def quai(loai, k, pu=False):      # 0 ma, 1 khỉ, 2 cóc; pu: dáng trúng đòn (0-1 gồng, 2-4 choáng, 5-9 khuỵu rạp)
    if not _q: _q['t'] = Image.open('chien_dau/quai.png').convert('RGBA'); _q['p'] = Image.open('chien_dau/quai_pu.png').convert('RGBA')
    if (loai, k, pu) not in _q: _q[(loai, k, pu)] = _q['p' if pu else 't'].crop((k * 96, loai * 72, k * 96 + 96, loai * 72 + 72))
    return _q[(loai, k, pu)]


def nam(a, x, y, phi, z, kv, goc=(8, 39), size=None, sang=0., M=None):
    """Đặt ảnh nằm theo mặt đất: trục dọc ảnh (sang phải) chỉ theo góc phi, ép dẹt theo máy quay. goc = điểm ảnh neo vào (x, y). kv: bề ngang ép ít hơn để cán đao không mảnh quá. Trả (ảnh nửa cỡ, x, y góc trái trên)."""
    A = np.array(a).astype(float); H_, W_ = A.shape[:2]; c, s = np.cos(phi), np.sin(phi); M = np.array([[c * z, -s * z], [s * z * KV, c * z * kv]]) if M is None else M; Q = np.array([[0, 0], [W_, 0], [0, H_], [W_, H_]], float) - goc; R = Q @ M.T
    x0, y0 = np.floor(R.min(0)).astype(int) - 1; x1, y1 = np.ceil(R.max(0)).astype(int) + 1; I = np.linalg.inv(M); tong = np.zeros((y1 - y0, x1 - x0, 4)); n = 3
    for i in range(n):
        for j in range(n):
            yy, xx = np.mgrid[y0:y1, x0:x1]; p = np.stack([xx + (i + .5) / n, yy + (j + .5) / n], -1) @ I.T; u = np.floor(p[..., 0] + goc[0]).astype(int); v = np.floor(p[..., 1] + goc[1]).astype(int)
            ok = (u >= 0) & (u < W_) & (v >= 0) & (v < H_); t = A[np.clip(v, 0, H_ - 1), np.clip(u, 0, W_ - 1)] * ok[..., None]; t[..., :3] *= t[..., 3:] / 255; tong += t
    al = tong[..., 3:]; o = np.zeros_like(tong); o[..., :3] = np.where(al > 0, tong[..., :3] / np.maximum(al, 1) * 255, 0); o[..., :3] += (255 - o[..., :3]) * sang; o[..., 3] = np.where(al[..., 0] > 255 * n * n * .42, 255, 0)
    return Image.fromarray(np.clip(o, 0, 255).astype(np.uint8)), x + 2 * x0, y + 2 * y0


def xich(size, Q, t, mo=1.):      # sợi xích uốn theo đường cong Q (điểm trên màn)
    a = np.array(hu('xich2', 'xich_lua')[1 + int(t * 14) % 8])[5:35, 8:250]; Z = .56; Q = np.array(Q) / 2; d = np.hypot(*np.diff(Q, axis=0).T); s = np.concatenate([[0], np.cumsum(d)]); L = s[-1]; o = np.zeros((size[1] // 2, size[0] // 2, 4), np.uint8)
    if L < 2: return Image.fromarray(o)
    ss = np.arange(0, L, .4); X = np.interp(ss, s, Q[:, 0]); Y = np.interp(ss, s, Q[:, 1]); tx, ty = np.gradient(X), np.gradient(Y); n = np.hypot(tx, ty) + 1e-6; nx, ny = -ty / n, tx / n; h = a.shape[0] / 2 * Z
    for w in np.arange(-h, h, .4):
        px, py = np.round(X + nx * w).astype(int), np.round(Y + ny * w).astype(int); c = a[np.clip(int(w / Z + a.shape[0] / 2), 0, a.shape[0] - 1), (ss / Z).astype(int) % a.shape[1]]; ok = (c[:, 3] > 120) & (px >= 0) & (px < o.shape[1]) & (py >= 0) & (py < o.shape[0]); o[py[ok], px[ok]] = c[ok]
    o[..., 3] = (o[..., 3] * mo).astype(np.uint8); return Image.fromarray(o)


_dl = []


def dao_lua(k):      # đao lửa bay: cắt bớt 30 điểm ở giữa cán trơn để lưỡi đao to ngang lúc cầm mà cả thanh không quá dài
    if not _dl:
        for a in hu('dao_lua', 'xich_lua')[1:]: b = Image.new('RGBA', (a.width - 30, a.height)); b.paste(a.crop((0, 0, 35, a.height)), (0, 0)); b.paste(a.crop((65, 0, a.width, a.height)), (35, 0)); _dl.append(b)
    return _dl[k % len(_dl)]


# chiêu 1 Xích Lửa (duyệt phác B 20/12): 0-9 vung đao lên đầu; 10-25 đao rời tay, xích lửa móc cán, quay trên đầu; 26-31 quăng ra; 32-47 xoay người vòng một (tiến tới), 48-63 vòng hai (đất cháy thành vòng lửa theo lưỡi đao);
# 64-69 giật xích; 70-74 giơ tay bắt đao; 75-83 dộng cán xuống đất: vòng lửa dựng thành tường lửa, xích vỡ; 84-93 giữ; 94-102 về thủ
VUNG, NEM, XO1, XO2, GIAT, BAT, HA, DONG, GIU1 = 10, 26, 32, 48, 64, 70, 75, 81, 94
TIEN = 1.7; R_LUA = 4.25; DZ = .76      # m tiến tới trong lúc quay; bán kính vòng lửa; cỡ đao bay
QUAI1 = {'east': [(0, 5.6, -.5), (1, 4.4, 2.6), (2, 1.5, -3.3), (0, -1.6, 1.6), (2, 4.5, -2.9)], 'doc': [(0, 4.9, -.7), (1, 2.6, 3.2), (2, 1.3, -3.4), (0, -1.5, 1.5), (2, 4.6, 2.0)]}      # (loại, m tới, m ngang)
TAY8 = np.array([(41, -51), (38, -32), (0, -24), (-38, -32), (-40, -50), (-44, -68), (0, -62), (45, -68)], float)      # chỗ hai nắm tay lúc ghì xích, theo 8 góc
TAY_Q = {'east': (-30, -84), 'south': (-32, -84), 'north': (32, -84)}      # nắm tay giơ trên đầu
DAT1 = 'dat2'
CAN = {'east': (48, 4), 'south': (48, 10), 'north': (47, 0)}      # đuôi cán lúc dộng
G0 = {'east': -.55, 'south': -.55, 'north': -2.6}; GH = {'east': 0., 'south': np.pi / 2, 'north': -np.pi / 2}


def tay8(p): k = (p / (TAU / 8)) % 8; i = int(k); u = k - i; return TAY8[i] * (1 - u) + TAY8[(i + 1) % 8] * u


def _vong_mo(a, p0, p1, ria=.7):      # vòng lửa cháy dần theo lưỡi đao: lửa mọc từ mặt đất lên, từ góc p0 tới p1 theo chiều kim đồng hồ
    x = np.array(a); H_, W_ = x.shape[:2]; yy, xx = np.mgrid[:H_, :W_]; c = np.clip((xx + .5 - 116) / 110.5, -1, 1); s = np.sqrt(1 - c * c); sau = yy <= 106 - 46 * s + 3; th = np.where(sau, -1, 1) * np.arccos(c); day_ = 106 + np.where(sau, -46, 46) * s
    d = (th - p0) % TAU; w = np.clip((p1 - p0 - d) / ria, 0, 1) * np.clip(d / .35 + .05, 0, 1); x[..., 3] = np.where(day_ - yy < w * 75 - 2, x[..., 3], 0); return Image.fromarray(x)


def _tach(a, tam, rx, ry, ft, fs, sau):      # tách vòng lửa thành nửa sau / nửa trước theo chân lửa (không cắt ngang), kéo lửa thấp xuống ft (trước), fs (sau) để không che người
    x = np.array(a); H_, W_ = x.shape[:2]; yy, xx = np.mgrid[:H_, :W_]; s = np.sqrt(np.clip(1 - ((xx + .5 - tam[0]) / rx) ** 2, 0, 1)); dt = tam[1] + ry * s + 3; ds = sau[0] - sau[1] * np.sqrt(np.clip(1 - ((xx + .5 - tam[0]) / sau[2]) ** 2, 0, 1)) + 3 + 7 * np.minimum(1, 3.2 * np.abs(xx + .5 - tam[0]) / sau[2] * .5); s0_ = (1 - (sau[2] / rx) ** 2) ** .5 + .03; o = []
    for ch, f, mk in ((ds, fs, yy <= ds), (dt, ft, yy > ds)):
        z = x.copy(); z[..., 3] = np.where(mk, z[..., 3], 0); g_ = 1 - (1 - f) * np.clip((s - s0_) / (.98 - s0_), 0, 1) ** .7; ny = np.round(ch - np.maximum(ch - yy, 0) / g_ + np.maximum(yy - ch, 0)).astype(int); ok = (ny >= 0) & (ny < H_); o.append(Image.fromarray(z[np.clip(ny, 0, H_ - 1), xx] * ok[..., None].astype(np.uint8)))
    return o


def xich_lua(P, h, X, Y, t):
    f, gg, s0 = B[h]; S = lambda k: s0[min(k, len(s0) - 1)]; cur = max([i for i in range(len(gg)) if s0[i] <= t + 1e-6], default=0); RUNG[h] = 0; hx, hy = HG[h]; H = lambda n: hu(n, 'xich_lua'); vat = []
    cho = lambda d, l=0.: (X + d * NG, Y + l * SA) if hx else (X + l * NG, Y + hy * d * SA)
    tv, tn, t1, t2, tg, tb, ha, td, tu = (S(k) for k in (VUNG, NEM, XO1, XO2, GIAT, BAT, HA, DONG, GIU1)); gh = GH[h]
    di = lambda v: TIEN * (.35 * em((v - tv) / (tn - tv)) + .65 * em((v - tn) / (t2 - tn))); cx, cy = cho(di(t)); tam = cho(TIEN)
    g1 = gh + TAU if gh - G0[h] + TAU > 5.5 else gh + 2 * TAU      # góc đao lúc bắt đầu xoay người
    goc = lambda v: float(G0[h] + (g1 - G0[h]) * np.clip((v - tv) / (t1 - tv), 0, 1) ** 1.35 if v < t1 else g1 + TAU * ((v - t1) / (t2 - t1) if v < t2 else 1 + min(1, (v - t2) / (tg - t2))))
    ra = lambda v: em((v - tn) / (t1 - tn)) * (1 - em((v - tg) / (tb - tg)))      # 0: đao quay sát trên đầu, 1: văng hết sợi xích
    bay = tv <= t < ha; a = f[cur]; XUAT.update(goc=goc)
    # vòng lửa trên đất: cháy dần theo lưỡi đao ở vòng hai
    if t2 <= t < td:
        b = H('vong')[1 + int(t * 13) % 10]; p1 = min(TAU, goc(min(t, tg)) - goc(t2)); b = _vong_mo(b, gh, gh + p1 + .25) if p1 < TAU - .05 else b; zx, zy = R_LUA * NG / 2 / 110.5, R_LUA * SA / 2 / 46; 
        for tr, b_ in enumerate(_tach(b, (116, 106), 110.5, 46, .62, .9, (93, 33, 100))): vat.append((tam[1] + (R_LUA * SA * .8 if tr else -R_LUA * SA * .8), lambda b=co(b_, zx, zy): dan(P, b, tam[0] - 2 * 116 * zx, tam[1] - 2 * 106 * zy)))
    v = t - td
    if 0 <= v < .62:      # tường lửa bùng lên lúc dộng cán
        k = min(8, 1 + int(v * 13)); zx, zy = R_LUA * NG / 2 / 120, R_LUA * SA / 2 / 50; cao_ = .35 + .65 * em(v / .1); mo = 1 - em((v - .48) / .14)
        for tr, b_ in enumerate(_tach(H('bung')[k], (128, 166), 127, 50, .42 * cao_, .85 * cao_, (140, 23, 100))): vat.append((tam[1] + (R_LUA * SA * .8 if tr else -R_LUA * SA * .8), lambda b=co(b_, zx, zy): dan(P, b, tam[0] - 2 * 128 * zx, tam[1] - 2 * 166 * zy, mo)))
        RUNG[h] = 7 if v < .2 else 3 if v < .34 else 0
    # nứt đất chỗ đuôi cán
    if 0 <= v < 1.15:
        p = (cx + CAN[h][0], cy + CAN[h][1]); b = co(H(DAT1)[(1, 2, 3, 2, 3, 3, 4, 4, 4, 4, 4)[min(10, int(v * 10))]], .72); vat.append((cy - 3, lambda b=b, p=p, v=v: giua(P, b, p[0] - 2, p[1] - 2, 1 - em((v - .6) / .4))))
    # vệt lửa theo lưỡi đao, đao và xích
    if bay:
        r = ra(t); p = goc(t); cao = 3.25 - 2.7 * r; r0 = .4 + 1.45 * r; toc = em((t - tv) / .25) * (1 - em((t - tg) / .12))
        if t >= tg: r0 = .4 + 1.45 * r - 1.2 * em((t - tb) / (ha - tb)); p += -.5 * em((t - tb) / (ha - tb)) * (1 if h != 'north' else -1)
        ox, oy = cx, cy - cao * C
        Rv = r0 + 2.55
        if toc > .03:
            b, bx, by = nam(H('duoi')[0], ox, oy, p - .13, Rv * NG / 2 / 108, KV, (128, 128)); mm = round((oy - by) / 2) - round(24 * r)
            for tr in (0, 1): x = np.array(b); x[(slice(None, max(0, mm)) if tr else slice(max(0, mm), None))] = 0; vat.append((cy + (Rv * SA * .75 if tr else -Rv * SA * .75) * (1 if r > .3 else 0) + (.5 if r <= .3 else 0), lambda b=Image.fromarray(x), bx=bx, by=by: dan(P, b, bx, by, .9 * toc)))
        th = TAY_Q[h] if t < tn else None
        tk = tay8(p if t < tg else gh); tq = np.array(TAY_Q[h], float); w = em((t - tn) / (t1 - tn - .06)) if t < tg else 1 - em((t - tg - .16) / (tb - tg)); tay = tq * (1 - w) + tk * w
        lag = .16 * toc; duoi = (ox + r0 * np.cos(p) * NG, oy + r0 * np.sin(p) * SA); z_ = cy + (Rv * SA * .76 if np.sin(p) > -.5 else -Rv * SA * .74) if r > .3 else cy + 2
        for gh_, mo in ((1, .35), (0, 1)):      # một bóng mờ phía sau cho thấy đà
            if gh_ and toc < .5: continue
            q = p - .13 * gh_; e = (ox + r0 * np.cos(q) * NG, oy + r0 * np.sin(q) * SA); b, bx, by = nam(dao_lua(int(t * 15)), *e, q - .05, DZ, .9); vat.append((z_ - .1 * gh_, lambda b=b, bx=bx, by=by, mo=mo: dan(P, b, bx, by, mo)))
        A0 = np.array([cx + tay[0], cy + tay[1]]); A2 = np.array(duoi); gi = (A0 + A2) / 2; R_ = r0 * .62; A1 = gi + np.array([np.sin(p) * NG, -np.cos(p) * SA]) * (.45 * r + .1) * toc + (0, 10 * r); u = np.linspace(0, 1, 24)[:, None]; Q = (1 - u) ** 2 * A0 + 2 * u * (1 - u) * A1 + u ** 2 * A2
        b = xich(P.size, Q, t); vat.append((cy + (2 if np.sin(p) > -.35 else -2) if r > .25 else cy + 2.5, lambda b=b: dan(P, b, 0, 0)))
    # xích vỡ thành tàn lửa lúc bắt được đao
    v = t - ha
    if 0 <= v < .5: k = 1 + int(v * 20); b = co(H('vo')[min(10, k)], .5); q_ = TAY_Q[h]; vat.append((cy + 3, lambda b=b, v=v: giua(P, b, cx + q_[0] * .4, cy + q_[1] - 34, 1 - em((v - .34) / .14))))
    if 0 <= t - tv < .3: b = co(H('trung')[1 + int((t - tv) * 24)], .9); vat.append((cy + 3, lambda b=b: giua(P, b, cx + TAY_Q[h][0] + 20, cy + TAY_Q[h][1] - 34)))
    # quái
    for j, (loai, cd, cl) in enumerate(QUAI1['east' if hx else 'doc']):
        px, py = cho(cd, cl); ts = []
        for v0, v1 in ((t1 - .05, t2), (t2, tg)):
            vs = np.arange(v0, v1, .01); ds = [abs((goc(v) - np.arctan2((py - cho(di(v))[1]) / SA, (px - cho(di(v))[0]) / NG) + np.pi) % TAU - np.pi) for v in vs]; ts.append(float(vs[int(np.argmin(ds))]))
        al = np.arctan2((py - tam[1]) / SA, (px - tam[0]) / NG); tx, ty = -np.sin(al), np.cos(al); s = .55 * em((t - ts[0]) / .28) + .5 * em((t - ts[1]) / .28); x, y = px + tx * s * NG, py + ty * s * SA; trai = x > cx; lac = 0; mo = 1.
        if t < ts[0]: c = quai(loai, int(t * 6 + j) % 3)
        elif t < td + .04 * j:
            v = t - (ts[1] if t >= ts[1] else ts[0])
            if v < .36: c = quai(loai, int(v / .06) % 2, True); trai = (int(v / .075) % 2 == 0) == (j % 2 == 0)      # bị tạt ngang: xoay tròn người
            else: c = quai(loai, 2 + int(t * 8 + j) % 3, True); lac = 5 * np.sin(t * 9 + j * 2)      # loạng choạng
        else: v = t - td - .04 * j; c = quai(loai, 5 + min(4, int(v * 13)), True); lac = 4 * np.sin(v * 60) * (v < .25); mo = 1 - em((t - tu - .25) / .35)
        c = c.transpose(Image.FLIP_LEFT_RIGHT) if trai else c
        for q in ts:
            v = t - q
            if 0 <= v < .3: k = 1 + int(v * 26); ga = np.degrees(np.arctan2(-ty * SA, tx * NG)); b = co(H('trung')[min(8, k)], .85).rotate(ga, resample=0, expand=True); vat.append((y + 2, lambda b=b, x=x, y=y: giua(P, b, x + tx * 22, y - 34 + ty * 10)))
            if 0 <= v < .07: RUNG[h] = 3
        vat.append((max(y, cy + (R_LUA + .3) * SA * .8) if abs(x - cx) > .68 * R_LUA * NG else y, lambda c=c, x=x, y=y, lac=lac, mo=mo: dan(P, c, x + lac - 96, y - 2 * 64, mo)))
    vat.append((cy, lambda: day(P, a, cx, cy, 1, (CH[0], 0, CH[0], CH[1]))))
    for _, v in sorted(vat, key=lambda z: z[0]): v()


# chiêu 2 Múa Hoa Đao (user chọn A 20/12; cận chiến, múa đao điêu luyện): thân người tay không, đao thật xoay theo một góc phi liền mạch từ đầu tới cuối, mặt phẳng xoay đổi dần:
# 0-5 rút đao sau lưng, 6-16 hoa đao trước ngực (bánh xe đứng), 17-19 vặn người, 20-27 xoay trọn vòng, đao quét ngang lưng; 28-32 cúi, 33-44 đao lăn quanh cổ; 45-49 bật nhảy, 50-65 xoay hai vòng, đao quay trên đầu;
# 66-70 đứng phắt lại, 71-80 giữ (vết chém hiện muộn trên từng con, cả bầy khuỵu), 81-86 về thủ
M2 = dict(hoa=6, van=17, lung=20, cui=28, co=33, nhay=45, dau=50, dung=66, giu=71, ve=81)
TIEN2 = 3.1; ZD = .76; TAM_D = 70; FUR = {}
PHI0 = {'east': -1.75, 'south': -.96, 'north': -.92}; PHI1 = {'east': .318, 'south': 2.575, 'north': .40}; AL1 = 1.1      # góc đao lúc đeo sau lưng / lúc đứng phắt lại
CHO2 = {'east': [(-16, -32), (12, -27), (0, -20), (0, -32), (2, -65), (10, -18)], 'south': [(8, -38), (-1, -18), (0, -20), (0, -31), (0, -64), (-12, -21)], 'north': [(8, -36), (0, -24), (0, -20), (0, -32), (0, -67), (10, -16)]}      # tâm xoay: lưng, ngực, eo, cổ, trên đầu, thế kết (điểm ảnh khung, từ chân)
QUAI2 = {'east': [(0, 1.2, 2.3), (1, 2.6, -2.2), (2, 3.4, 2.5), (0, 5.1, -.6), (2, .3, -2.3)], 'doc': [(0, 1.9, 2.0), (1, 2.7, -2.0), (2, 4.3, 1.5), (0, 5.0, -.9), (2, .6, -2.1)]}
_dt = []


def dao_that():      # thanh đao nằm ngang, bỏ đốm sáng rời
    if not _dt:
        import cung_nhin as cn; a = cn.khoi_lon(Image.open(K1 + 'xich_lua/p_dao_1_0.png').convert('RGBA')); _dt.append(a)
    return _dt[0]


def _bien(h, s0):      # phi, alpha, tâm theo thời gian (bảng 5 ms)
    if h in FUR: return FUR[h]
    S = lambda k: s0[min(k, len(s0) - 1)]; ts = np.arange(0, s0[-1] + 1, .005); moc = [0, S(M2['hoa']), S(M2['lung']), S(M2['cui']), S(M2['nhay']), S(M2['dau']), S(M2['dung'])]
    w = np.interp(ts, [0, moc[1], moc[2], moc[3], moc[4], moc[5], moc[6] - .03, moc[6] + .03, moc[6] + .1, ts[-1]], [.12, 1., 1.05, .95, .85, 1.3, 1.45, 1.2, 0, 0]); tong = np.cumsum(w) * .005; can = PHI1[h] - PHI0[h]; n = round((2 * np.pi * 2.35 * tong[-1] - can) / TAU); phi = PHI0[h] + tong / tong[-1] * (can + TAU * n)
    al = np.interp(ts, [0, S(M2['van']), S(M2['lung']) + .05, S(M2['dung']) - .02, S(M2['dung']) + .07, ts[-1]], [0, 0, np.pi / 2, np.pi / 2, AL1, AL1]); q = np.array(CHO2[h], float); tt = [0, .05, S(M2['hoa']), S(M2['van']), S(M2['lung']) + .04, S(M2['cui']), S(M2['co']), S(M2['nhay']), S(M2['nhay'] + 3), S(M2['dung']) - .02, S(M2['dung']) + .07, ts[-1]]; ix = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5]
    c = np.stack([np.interp(ts, tt, q[ix, k]) for k in (0, 1)], -1); e, g_ = S(M2['co']), S(M2['nhay']); m = np.clip((ts - e) / (g_ - e), 0, 1); c[:, 1] += 7 * np.sin(m * np.pi); m = np.clip((ts - S(M2['hoa'])) / (S(M2['van']) - S(M2['hoa'])), 0, 1); c[:, 0] += 5 * np.sin(m * TAU)
    m = np.clip((ts - g_) / (S(M2['dau']) - g_), 0, 1); c[:, 1] -= 14 * np.sin(m * np.pi)
    # về thủ: nhấc đao lên vai
    v0, v1 = S(M2['ve']), S(M2['ve'] + 5); m = np.clip((ts - v0) / (v1 - v0), 0, 1); m = m * m * (3 - 2 * m); ve = PHI0[h] + (TAU if h == 'south' else 0) - PHI1[h]; phi = phi + m * ve; al = al * (1 - m); c = c + m[:, None] * (q[0] - q[5]); FUR[h] = (ts, phi, al, c); return FUR[h]


def _huong(phi, al, be=0.):      # hướng thanh đao trong không gian: x phải, y về phía máy, z lên
    c, s_ = np.cos(phi), np.sin(phi); return np.array([c * np.cos(be), s_ * np.sin(al), -s_ * np.cos(al) + c * np.sin(be)])


_chieu = lambda d: np.array([d[0], d[1] * KV - d[2] * C / NG])


def dai_lua(size, Q, sau, t, z, ten='dai', mo=1., bo='mua_dao'):      # dải lửa uốn theo đường mũi đao Q (cũ -> mới); sau: điểm nào ở phía xa. Trả [lớp xa, lớp gần]
    a = np.array(hu(ten, bo)[(1, 0, 6, 3, 2, 5)[int(t * 16) % 6]]); hc = np.nonzero(a[..., 3].any(1))[0]; cc = np.nonzero(a[..., 3].any(0))[0]; a = a[hc[0]:hc[-1] + 1, cc[0]:cc[-1] + 1]; Q = np.array(Q) / 2; d = np.hypot(*np.diff(Q, axis=0).T); s = np.concatenate([[0], np.cumsum(d)]); L = s[-1]; o = [np.zeros((size[1] // 2, size[0] // 2, 4), np.uint8) for _ in (0, 1)]
    if L < 6: return [Image.fromarray(x) for x in o]
    ss = np.arange(0, L, .4); X = np.interp(ss, s, Q[:, 0]); Y = np.interp(ss, s, Q[:, 1]); g_ = np.interp(ss, s, np.array(sau, float)) > .5; tx, ty = np.gradient(X), np.gradient(Y); n = np.hypot(tx, ty) + 1e-6; nx, ny = -ty / n, tx / n; z = z * min(1, .25 + L / 70); h = a.shape[0] / 2 * z; u = np.clip((ss / L * a.shape[1]).astype(int), 0, a.shape[1] - 1)
    for w in np.arange(-h, h, .4):
        px, py = np.round(X + nx * w).astype(int), np.round(Y + ny * w).astype(int); c = a[np.clip(int(w / z + a.shape[0] / 2), 0, a.shape[0] - 1), u]; ok = (c[:, 3] > 120) & (px >= 0) & (px < o[0].shape[1]) & (py >= 0) & (py < o[0].shape[0])
        for x, mk in ((o[0], ok & g_), (o[1], ok & ~g_)): x[py[mk], px[mk]] = c[mk]
    for x in o: x[..., 3] = (x[..., 3] * mo).astype(np.uint8)
    return [Image.fromarray(x) for x in o]


def mua_dao(P, h, X, Y, t):
    f, gg, s0 = B[h]; S = lambda k: s0[min(k, len(s0) - 1)]; cur = max([i for i in range(len(gg)) if s0[i] <= t + 1e-6], default=0); RUNG[h] = 0; hx, hy = HG[h]; H = lambda n: hu(n, 'mua_dao'); vat = []
    cho = lambda d, l=0.: (X + d * NG, Y + l * SA) if hx else (X + l * NG, Y + hy * d * SA)
    ts, PHI, AL, TM = _bien(h, s0); tr = lambda A, v: A[min(len(ts) - 1, max(0, int(v / .005)))]; td, tb, tv = S(M2['dung']) + .06, S(M2['hoa']), S(M2['ve'])
    di = lambda v: TIEN2 * np.interp(v, [0, tb, S(M2['lung']), S(M2['cui']), S(M2['nhay']), td], [0, .12, .36, .52, .74, 1.]); cx, cy = cho(di(t)); a = f[cur]; that = cur == 0 or cur >= len(f) - 2      # khung đầu / cuối là ảnh gốc có sẵn đao trên lưng
    lop = lambda v, dy: ((-1 if h != 'north' else 1) if v < .06 or v >= td else (1 if h != 'north' else -1)) if tr(AL, v) < .5 or v >= td or v < .06 else (1 if dy > 0 else -1)      # trước (1) hay sau (-1) người
    def diem(v, r): d = _huong(tr(PHI, v), tr(AL, v), .16 * np.sin(v * 5)); q = tr(TM, v) + _chieu(d) * r * ZD; x, y = cho(di(v)); return (x + 2 * q[0], y + 2 * q[1]), d[1] * r
    if not that:
        for r, dai_, z, mo in ((-62, .16, .3, .75), (56, .3, .55, 1.)):      # đuôi cán: dải mảnh; mũi đao: dải lớn
            vs = np.arange(max(.05, t - dai_), t - .004, .005)
            if len(vs) > 3 and t < td + .3:
                Q, dy = zip(*[diem(v, r) for v in vs]); sau = [lop(v, y) < 0 for v, y in zip(vs, dy)]; b0, b1 = dai_lua(P.size, Q, sau, t, z, mo=mo); vat += [(cy - .6, lambda b=b0: dan(P, b, 0, 0)), (cy + .6, lambda b=b1: dan(P, b, 0, 0))]
        d = _huong(tr(PHI, t), tr(AL, t), .16 * np.sin(t * 5)); e = _huong(tr(PHI, t) + np.pi / 2, tr(AL, t)); D = _chieu(d); n = np.hypot(*D) + 1e-6; p = np.array([-D[1], D[0]]) / n; w = max(.74, abs(float(_chieu(e) @ p)))
        if h == 'east': w *= np.interp(t, [0, .06, .2, tv, tv + .25], [-1, -1, 1, 1, -1])
        M = np.stack([D * ZD, p * ZD * (w if abs(w) > .15 else .15)], -1); q = tr(TM, t); b = dao_that(); y0 = 25
        for x0, x1, sg in ((0, TAM_D, -1), (TAM_D, b.width, 1)):
            c = b.copy(); z_ = np.array(c); z_[:, :x0] = 0; z_[:, x1:] = 0; im, bx, by = nam(Image.fromarray(z_), cx + 2 * q[0], cy + 2 * q[1], 0, 1, 1, (TAM_D, y0), M=M); vat.append((cy + .7 * lop(t, sg * d[1]), lambda im=im, bx=bx, by=by, lit=True: dan(P, im, bx, by)))
    v = t - td
    if 0 <= v < .5:      # dải lửa bung ra lúc đứng phắt lại
        k = min(4, 1 + int(v * 14)); z = (.55 + .45 * em(v / .32)) * 1.12; b = np.array(co(H('tan')[k], z, z * .84)); m_ = b.shape[0] // 2
        for tr_ in (0, 1): x = b.copy(); x[(slice(None, m_) if tr_ else slice(m_, None))] = 0; vat.append((cy + (3 * SA if tr_ else -3 * SA) * .5, lambda b=Image.fromarray(x), v=v: dan(P, b, cx - b.width, cy - b.height - 8, 1 - em((v - .16) / .3))))
        RUNG[h] = 5 if v < .12 else 2 if v < .24 else 0
    for w0, z in ((td, 1.15), (S(M2['dau']) + .02, .8)):
        if 0 <= t - w0 < .45: b = co(H('chan')[min(8, int((t - w0) * 20))], z); vat.append((cy - 1, lambda b=b: giua(P, b, cx, cy + 4, .9)))
    for j, (loai, cd, cl) in enumerate(QUAI2['east' if hx else 'doc']):
        px, py = cho(cd, cl); hit = []
        for v in np.arange(S(3), td, .005):
            qx, qy = cho(di(v)); dx, dy = (px - qx) / NG, (py - qy) / SA; g_ = (tr(PHI, v) - np.arctan2(dy, dx) + np.pi) % TAU - np.pi
            if np.hypot(dx, dy) < 2.6 and abs(g_) < .12 and (not hit or v - hit[-1] > .3): hit.append(float(v))
        tn = [q for q in hit if q <= t]; x, y = px, py; trai = x > cx; lac = 0; mo = 1.; tk = td + .16 + .07 * j
        for q in tn: qx, qy = cho(di(q)); g0 = np.arctan2((py - qy) / SA, (px - qx) / NG); s = .2 * em((t - q) / .2); x += (-np.sin(g0) * .8 + np.cos(g0) * .5) * s * NG; y += (np.cos(g0) * .8 + np.sin(g0) * .5) * s * SA
        if not tn: c = quai(loai, int(t * 6 + j) % 3)
        elif t < tk:
            v = t - tn[-1]; trai = (len(tn) + j) % 2 == 0 if v < .3 else trai
            if v < .14: c = quai(loai, int(v / .07), True); lac = 5 * np.sin(v * 70)
            else: c = quai(loai, 2 + int(t * 8 + j) % 3, True); lac = 4 * np.sin(t * 9 + j * 2)
        else: v = t - tk; c = quai(loai, 5 + min(4, int(v * 12)), True); lac = 4 * np.sin(v * 60) * (v < .2); mo = 1 - em((t - tv - .3) / .35)
        c = c.transpose(Image.FLIP_LEFT_RIGHT) if trai else c
        for q in tn:
            v = t - q
            if v < .24: k = 1 + int(v * 30); g0 = tr(PHI, q) + np.pi / 2; b = co(hu('trung', 'xich_lua')[min(8, k)], .5).rotate(-np.degrees(np.arctan2(np.sin(g0) * SA, np.cos(g0) * NG)), resample=0, expand=True); vat.append((y + 2, lambda b=b, x=x, y=y: giua(P, b, x, y - 34)))
        v = t - (tk - .05)
        if 0 <= v < .3 and hit: b = co(H('nhat')[min(2, int(v * 16))], .95); q_ = np.array(b); q_[np.abs(q_[..., :3].astype(int)[..., None, :] - np.array([[179, 108, 67], [195, 91, 58], [160, 121, 82]])).max(-1).min(-1) < 14] = 0; b = Image.fromarray(q_); b = b.transpose(Image.FLIP_LEFT_RIGHT) if j % 2 else b; vat.append((y + 2.2, lambda b=b, x=x, y=y, v=v: giua(P, b, x, y - 34, 1 - em((v - .14) / .14))))      # vết chém hiện muộn
        vat.append((y, lambda c=c, x=x, y=y, lac=lac, mo=mo: dan(P, c, x + lac - 96, y - 2 * 64, mo)))
    vat.append((cy, lambda: day(P, a, cx, cy, 1, (CH[0], 0, CH[0], CH[1]))))
    for _, v in sorted(vat, key=lambda z: z[0]): v()


# chiêu 3 Đốt Máu (user chọn C 20/12; biến thân ~10 giây): 0-6 trúng đòn, quỳ; 7-14 thở nặng, tàn lửa tụ về; 15-20 bùng lửa; 21-32 gầm, sóng nóng ép cả bầy quỳ; 33-43 thế cuồng; 44-53 nhát 1 quét ngang; 54-58 nhát 2 xé ngược lên;
# 59-71 nhát 3 quét lớn, đất nứt cháy; 72-88 thế cuồng, bầy gục; 89-96 lửa tắt (trong game: hết 10 giây mới tắt)
# khóa đao: (khung, x, y nắm tay từ chân, chỗ cầm trên ảnh đao, góc trên mặt đất 0 = phải 90 = về người xem, góc ngẩng, mặt lưỡi ±1, lớp: 1 trước người, -1 sau, 0 tự tính)
KD3 = {'east': [(0, -16, -32, 70, 0, 100, -1, -1), (1, -16, -32, 70, 0, 100, -1, -1), (3, 6, -32, 58, 0, 94, 1, 1), (6, 20, -29, 46, 0, 87, 1, 1), (15, 20, -29, 46, 0, 87, 1, 1), (18, 21, -28, 50, 0, 46, 1, 1), (33, 20, -28, 50, 0, 42, 1, 1), (37, -16, -15, 48, 0, -12, 1, 1), (44, -16, -15, 48, 0, -12, 1, 1), (48, -3, -19, 38, 170, -8, -1, 0),
                (51, 24, -25, 30, -25, 2, -1, 0), (54, 24, -25, 30, -35, 2, -1, 0), (55, 22, -28, 34, 15, -16, -1, 1), (57, 23, -38, 40, 10, 50, -1, 1), (59, 23, -38, 40, 8, 56, -1, 1), (62, -3, -19, 36, -10, 188, -1, 1), (62.02, -3, -19, 36, 170, -8, -1, 0), (63, -3, -19, 34, 172, -8, -1, 0), (66, 24, -25, 24, -32, 1, -1, 0), (72, 24, -25, 24, -38, 0, -1, 0), (76, -16, -15, 48, 0, -12, 1, 1), (89, -16, -15, 48, 0, -12, 1, 1), (94, -16, -32, 70, 0, 98, -1, -1), (96, -16, -32, 70, 0, 100, -1, -1)],
       'south': [(0, 8, -38, 70, 0, 55, 1, -1), (1, 8, -38, 70, 0, 55, 1, -1), (3, 14, -34, 58, 0, 70, 1, 1), (6, 18, -28, 46, 0, 87, 1, 1), (15, 18, -28, 46, 0, 87, 1, 1), (18, 25, -20, 50, 0, 44, 1, 1), (33, 25, -20, 50, 0, 40, 1, 0), (37, -19, -14, 48, -188, -5, -1, 0), (37.02, -19, -14, 48, 172, -5, -1, 1), (44, -19, -14, 48, 172, -5, -1, 1), (48, -4, -19, 38, 258, -8, -1, 0),
                 (51, 0, -21, 30, 66, 2, -1, 0), (54, 0, -21, 30, 56, 2, -1, 0), (55, 8, -26, 34, 120, -14, -1, 1), (57, 23, -36, 40, 24, 46, -1, 1), (59, 23, -36, 40, 20, 50, -1, 1), (62, -4, -19, 36, 80, 188, -1, 1), (62.02, -4, -19, 36, 260, -8, -1, 0), (63, -4, -19, 34, 262, -8, -1, 0), (66, 0, -21, 24, 56, 1, -1, 0), (72, 0, -21, 24, 50, 0, -1, 0), (76, -19, -14, 48, 172, -5, -1, 1), (89, -19, -14, 48, 172, -5, -1, 1), (94, 8, -38, 70, 180, 124, 1, -1), (96, 8, -38, 70, 180, 125, 1, -1)],
       'north': [(0, 8, -36, 70, 0, 53, 1, 1), (1, 8, -36, 70, 0, 53, 1, 1), (3, 15, -34, 58, 0, 70, 1, -1), (6, 20, -31, 48, 0, 87, 1, -1), (15, 20, -31, 48, 0, 87, 1, -1), (18, 26, -26, 50, 0, 44, 1, 1), (33, 26, -26, 50, 0, 40, 1, 1), (37, 21, -19, 48, 20, -10, 1, 1), (44, 21, -19, 48, 20, -10, 1, 1), (48, 17, -24, 38, 80, -8, -1, 0),
                 (51, 16, -21, 30, -115, 2, -1, 0), (54, 16, -21, 30, -125, 2, -1, 0), (55, -6, -28, 34, -50, -10, -1, -1), (57, -22, -41, 40, -158, 44, -1, -1), (59, -22, -41, 40, -162, 48, -1, -1), (62, 17, -24, 36, -100, 188, -1, 1), (62.02, 17, -24, 36, 80, -8, -1, 0), (63, 17, -24, 34, 82, -8, -1, 0), (66, 16, -21, 24, -122, 1, -1, 0), (72, 14, -21, 24, -128, 0, -1, 0), (76, 21, -19, 48, 20, -10, 1, 1), (89, 21, -19, 48, 20, -10, 1, 1), (94, 8, -36, 70, 0, 52, 1, 1), (96, 8, -36, 70, 0, 53, 1, 1)]}
QUAI3 = [(0, 1.7, 1.4), (1, 2.5, -1.5), (2, 3.7, 1.6), (0, 4.6, -.6), (1, -1.2, 1.7)]
_dn = []


def dao_nong(): _dn or _dn.append(__import__('cung_nhin').khoi_lon(Image.open(K1 + 'dot_mau/p_dao_1_0.png').convert('RGBA'))); return _dn[0]


def dot_mau(P, h, X, Y, t):
    f, gg, s0 = B[h]; S = lambda k: s0[min(int(k), len(s0) - 1)] + (k - int(k)) * .04; cur = max([i for i in range(len(gg)) if s0[i] <= t + 1e-6], default=0); RUNG[h] = 0; hx, hy = HG[h]; H = lambda n: hu(n, 'dot_mau'); vat = []
    cho = lambda d, l=0.: (X + d * NG, Y + l * SA) if hx else (X + l * NG, Y + hy * d * SA); f0 = np.arctan2(hy, hx); K = np.array(KD3[h], float); TK = np.array([S(k) for k in K[:, 0]])
    di = lambda v: float(np.interp(v, [S(48), S(51), S(54), S(57), S(63), S(66)], [0, .9, .9, 1.6, 1.6, 2.7])); cx, cy = cho(di(t)); a = f[cur]; that = cur == 0 or cur >= len(f) - 2
    tb, tg = S(15), S(17)      # bùng lửa, gầm
    if 0 <= t - S(2) < .2: cx -= 4 * np.sin((t - S(2)) * 60) * hx; cy += 3 * np.sin((t - S(2)) * 60)
    def dao(v): k = [np.interp(v, TK, K[:, i]) for i in range(1, 6)]; j = max(0, int(np.searchsorted(TK, v + 1e-6)) - 1); return k, K[j, 6], K[j, 7]
    def tia(v): (x, y, G_, az, el), s_, l_ = dao(v); az, el = np.radians(az), np.radians(el); return np.array([x, y]), G_, np.array([np.cos(el) * np.cos(az), np.cos(el) * np.sin(az), np.sin(el)]), s_, l_
    def diem(v, q): c, G_, d, s_, l_ = tia(v); p = c + _chieu(d) * (q - G_) * ZD; x, y = cho(di(v)); return (x + 2 * p[0], y + 2 * p[1]), (l_ or (1 if d[1] >= 0 else -1))
    NHAT = ((S(48.5), S(52), .24, .72), (S(54.6), S(58), .2, .66), (S(63.3), S(67), .3, .95))
    if not that:
        for v0, v1, dai_, z in NHAT:
            if v0 < t < v1 + dai_:
                vs = np.arange(max(v0, t - dai_), min(t, v1) + 1e-6, .004)
                if len(vs) > 3: Q, lp = zip(*[diem(v, 130) for v in vs]); b0, b1 = dai_lua(P.size, Q, [l < 0 for l in lp], t, z, bo='dot_mau', mo=1 - em(((t - v1) / dai_ - .55) / .4)); vat += [(cy - .6, lambda b=b0: dan(P, b, 0, 0)), (cy + .6, lambda b=b1: dan(P, b, 0, 0))]
        c, G_, d, s_, l_ = tia(t); D = _chieu(d); n = np.hypot(*D) + 1e-6; p = np.array([-D[1], D[0]]) / n; M = np.stack([D * ZD, p * ZD * .86 * s_], -1); nong = em((t - tb - .08) / .1) * (1 - em((t - S(88.5)) / .3))
        for b, mo_, y0 in ((dao_that(), 1., 30), (dao_nong(), nong, 29.5)):
            if mo_ <= .02 or GAME and b is dao_that() and nong > .97: continue
            for x0, x1, sg in ((0, int(G_), -1), (int(G_), b.width, 1)):
                z_ = np.array(b); z_[:, :x0] = 0; z_[:, x1:] = 0; im, bx, by = nam(Image.fromarray(z_), cx + 2 * c[0], cy + 2 * c[1], 0, 1, 1, (G_, y0), M=M); vat.append((cy + .7 * (l_ or (1 if sg * d[1] > 0 else -1)) + (.01 if b is not dao_that() else 0), lambda im=im, bx=bx, by=by, mo_=mo_, lit=b is dao_that(): dan(P, im, bx, by, mo_)))
        if nong > .5:
            (qx, qy), l = diem(t, 112); e = D / n * (1 if D[0] >= 0 else -1); b = H('vien')[int(t * 14) % 8]; z = .56 * n / (C / NG if n < C / NG else 1) if n < .84 else .56      # viền lửa chạy dọc sống đao, ngọn bốc lên trên
            im, bx, by = nam(b, qx, qy, 0, 1, 1, (b.width / 2, 44), M=np.array([[e[0] * z, -e[1] * .56], [e[1] * z, e[0] * .56]])); vat.append((cy + .69 * l, lambda: dan(P, im, bx, by, .95)))
    if S(6) < t < tb + .1: b = co(H('tu')[int((t - S(6)) / (tb + .1 - S(6)) * 11.9)], .95); mo_ = em((t - S(6)) / .15); vat.append((cy - .9, lambda b=b, mo_=mo_: dan(P, b, cx - b.width, cy - 2 * b.height + 14, mo_)))
    v = t - tb
    if 0 <= v < .75:      # vòng lửa bùng quanh người: nửa sau, nửa trước
        b = np.array(H('bung')[min(9, int(v * 14))]); ph = int(142); z = .5 + .2 * em(v / .2); m_ = 1 - em((v - .5) / .25)
        for tr_ in (0, 1): x = b.copy(); x[(slice(None, ph) if tr_ else slice(ph, None))] = 0; x = co(Image.fromarray(x), z); vat.append((cy + (1.2 if tr_ else -1.2), lambda x=x, z=z, m_=m_: dan(P, x, cx - x.width, cy - 2 * ph * z, m_)))
    for i in range(3):      # tiếng gầm: ba vòng sóng nóng lan trên đất
        v = t - tg - .17 * i
        if 0 <= v < .5: b = co(H('gam')[min(2, int(v * 8))], .25 + 1.0 * (1 - (1 - v / .5) ** 2)); vat.append((-1e6, lambda b=b, v=v: giua(P, b, cx, cy, .95 * (1 - em((v - .22) / .28)))))
    if 0 <= t - tg < .5: RUNG[h] = 3
    th = [S(50), S(56.4), S(65)]
    for i, w in enumerate(th):
        if 0 <= t - w < .12: RUNG[h] = (3, 3, 6)[i]
    v = t - S(65.5)      # đất nứt cháy theo nhát thứ ba
    if 0 <= v < 1.5:
        fr = H('dap')[min(12, int(v * 10))]; mo_ = 1 - em((v - 1.) / .45); gx, gy = cho(di(S(66)) + .7)
        if GAME and not XUAT.get('nut'): pass      # game: vết nứt ghi riêng, nằm lại chỗ đã chém
        elif hx: z = .86; w = max(2, int(fr.width * min(1, v / .16))); b = co(fr.crop((0, 0, w, fr.height)), z); vat.append((gy - .2, lambda b=b, z=z, mo_=mo_: dan(P, b, gx - 20, gy - 2 * 95 * z, mo_)))
        else:
            for i in range(4):
                u = v - .05 * i
                if u >= 0: b = co(H('dap')[min(12, int(u * 10))], .36 + .05 * i); b = b.transpose(Image.FLIP_LEFT_RIGHT) if i % 2 else b; yy = gy + hy * ((36 if hy > 0 else 4) + 24 * i); xx = cx + (-8, 10, -4, 6)[i]; vat.append((yy, lambda b=b, yy=yy, xx=xx, k=.36 + .05 * i, mo_=mo_: dan(P, b, xx - b.width, yy - 2 * 95 * k, mo_)))
    if 0 <= t - S(51) < .4: b = co(hu('chan', 'mua_dao')[min(8, int((t - S(51)) * 20))], .8); vat.append((cy - 1, lambda b=b, bo=1: giua(P, b, cx, cy + 4, .9)))
    for j, (loai, cd, cl) in enumerate(QUAI3):
        xa = 1.35 - .35 * em(t / S(13)); cl = -cl if h == 'south' and j == 4 else cl; px, py = cho(cd * xa, cl * xa); dd = np.hypot(cd * xa, cl * xa); x, y = px, py; lac = 0; mo = 1.; trai = x > cx; tr_ = tg + .04 * dd; ux, uy = (px - X) / NG / dd, (py - Y) / SA / dd
        for w in ((S(2),) if j == 0 else (S(9),) if j == 1 else ()):      # hai con lao vào đánh lúc anh còn quỳ
            v = t - w + .12
            if 0 <= v < .3: q = np.sin(v / .3 * np.pi) * .8; x -= ux * q * NG; y -= uy * q * SA
        hit = []
        for i, w in enumerate(th):
            ax, ay = cho(di(w)); ex, ey = (px + ux * .7 * NG - ax) / NG, (py + uy * .7 * SA - ay) / SA; r_ = np.hypot(ex, ey); g_ = abs((np.arctan2(ey, ex) - f0 + np.pi) % TAU - np.pi)
            if r_ < (3.7, 3.0, 4.2)[i] and g_ < (2.7, 1.2, 2.4)[i]: hit.append((w + (.05 * g_ if i != 1 else 0) + (.03 * r_ if i == 2 else 0), i))
        tn = [q for q in hit if q[0] <= t]; tk = S(66) + .3 + .09 * j
        if t >= tr_: q = .7 * em((t - tr_) / .3); x += ux * q * NG; y += uy * q * SA
        for q, i in tn: s_ = (.25, .2, .5)[i] * em((t - q) / .22); x += (hx * .8 + ux * .4) * s_ * NG; y += (hy * .8 + uy * .4) * s_ * SA
        if t < tr_: c = quai(loai, int(t * 7 + j) % 3)
        elif not tn and t < tk:      # bị tiếng gầm ép: gồng, quỳ, rồi run rẩy gượng dậy
            v = t - tr_; day_ = S(44) + .05 * j
            if v < .14: c = quai(loai, int(v / .07), True); lac = 5 * np.sin(v * 70)
            elif t < day_: c = quai(loai, 5 if v < .24 or t > day_ - .12 else 6, True); lac = 2.5 * np.sin(t * 40 + j)
            else: c = quai(loai, 2 + int(t * 8 + j) % 3, True)
        elif t < tk: v = t - tn[-1][0]; c = quai(loai, int(v / .07), True) if v < .14 else quai(loai, 2 + int(t * 8 + j) % 3, True); lac = 5 * np.sin(v * 70) if v < .14 else 4 * np.sin(t * 9 + j * 2)
        else: v = t - tk; c = quai(loai, 5 + min(4, int(v * 11)), True); lac = 4 * np.sin(v * 60) * (v < .2); mo = 1 - em((t - S(89) - .15) / .4)
        c = c.transpose(Image.FLIP_LEFT_RIGHT) if trai else c; vat.append((y, lambda c=c, x=x, y=y, lac=lac, mo=mo: dan(P, c, x + lac - 96, y - 2 * 64, mo)))
        for q, i in tn:
            v = t - q
            if v < .3: b = co(H('no')[(0, 1, 1, 2, 5, 6, 7, 8, 8)[min(8, int(v * 30))]], (.62, .62, .85)[i]).rotate(-np.degrees(f0) if hx else (-np.degrees(f0)), resample=0, expand=True); vat.append((y + 2, lambda b=b, x=x, y=y: giua(P, b, x + 10 * hx, y - 34 + 8 * hy)))
        if tn and mo > .05:      # quái bén lửa
            thap = t >= tk + .25; mo_ = min(1, (t - tn[0][0]) / .15) * mo * (1 - em((t - tk - .7) / .6))
            for i, (ox_, oy_, z) in enumerate(((-7, -30, .5), (6, -2, .62))): b = co(H('chay')[(0, 1, 0, 8)[int(t * 12 + i * 2 + j) % 4]], z); b = b.transpose(Image.FLIP_LEFT_RIGHT) if (i + j) % 2 else b; oy2 = oy_ * (.2 if thap else 1); vat.append((y + 1 + i * .01, lambda b=b, x=x, y=y, lac=lac, ox_=ox_, oy2=oy2, mo_=mo_, z=z: dan(P, b, x + lac + ox_ - b.width, y + oy2 - 2 * 71 * z + 4, mo_)))
    vat.append((cy, lambda: day(P, a, cx, cy, 1, (CH[0], 0, CH[0], CH[1]))))
    for _, v in sorted(vat, key=lambda z: z[0]): v()


# chiêu 4 Rồng Thức Giấc (user 20/12: 'lướt đi, mỗi đường lướt vung đao thì con rồng hiện ra trên vệt đao, to đẹp như rồng của nam thương'): ba lần lướt = ba nhát = ba con rồng lửa to nằm trên vệt đao (tools/rong_lua.py): 20-28 lướt quét, 29-37 lướt hất ngược, 42-62 lướt đâm
# khóa đao như KD3: (khung, x, y nắm tay, chỗ cầm, góc mặt đất, góc ngẩng, mặt lưỡi, lớp)
KD4 = {'east': [(0, -16, -32, 70, 0, 100, -1, -1), (1, -16, -32, 70, 0, 100, -1, -1), (2, 10, -30, 60, 0, 60, 1, 1), (5, 18, -26, 56, 0, 10, 1, 1), (15, 18, -26, 56, 0, 10, 1, 1), (19, -8, -17, 38, 170, -8, -1, 0), (20, -8, -17, 38, 174, -8, -1, 0), (23, 22, -25, 28, -22, 2, -1, 0), (28, 22, -25, 28, -32, 2, -1, 0), (29, 19, -17, 30, -10, -14, -1, 1), (30, 14, -42, 34, 10, 2, -1, 1), (32, 14, -41, 36, 8, 34, -1, 1), (37, 14, -41, 36, 6, 38, -1, 1),
                (38, 12, -30, 56, 0, 24, 1, 1), (41, -8, -18, 74, 0, 5, 1, 1), (42, -9, -18, 76, 0, 5, 1, 1), (44, 24, -25, 34, 0, 2, 1, 1), (62, 24, -25, 34, 0, 2, 1, 1), (65, 12, -26, 56, 0, 40, 1, 1), (67, -16, -32, 70, 0, 98, -1, -1), (69, -16, -32, 70, 0, 100, -1, -1)],
       'south': [(0, 8, -38, 70, 0, 55, 1, -1), (1, 8, -38, 70, 0, 55, 1, -1), (5, 11, -23, 56, 0, 18, 1, 1), (15, 11, -23, 56, 0, 18, 1, 1), (19, -10, -15, 38, 258, -8, -1, 0), (20, -10, -15, 38, 260, -8, -1, 0), (23, 0, -12, 30, 24, 3, -1, 0), (28, 0, -12, 30, 16, 3, -1, 0), (30, 6, -24, 40, 40, -10, -1, 1), (32, 11, -35, 56, 0, 22, -1, 1), (37, 11, -35, 56, 0, 25, -1, 1),
                 (38, 4, -26, 60, 40, 14, 1, 1), (39, -2, -22, 66, 60, 10, 1, 0), (41, -8, -17, 74, 84, 6, 1, 0), (42, -8, -17, 76, 88, 6, 1, 0), (44, 0, -19, 34, 90, 0, 1, 0), (62, 0, -19, 34, 90, 0, 1, 0), (65, 6, -28, 56, 30, 40, 1, 1), (65.02, 6, -28, 56, 30, 40, 1, -1), (67, 8, -38, 70, 0, 56, 1, -1), (69, 8, -38, 70, 0, 55, 1, -1)],
       'north': [(0, 8, -36, 70, 0, 53, 1, 1), (1, 8, -36, 70, 0, 53, 1, 1), (2.5, 6, -30, 62, 0, 30, 1, 1), (2.52, 6, -30, 62, 0, 30, 1, -1), (5, 0, -25, 50, 0, 12, 1, -1), (15, 0, -25, 50, 0, 12, 1, -1), (19, 14, -21, 38, 80, -8, -1, 0), (20, 14, -21, 38, 84, -8, -1, 0), (23, 6, -21, 28, -156, 4, -1, 0), (28, 6, -21, 28, -164, 4, -1, 0), (30, 0, -34, 36, -150, 4, -1, -1), (32, 0, -57, 48, -176, 24, -1, 1), (37, 0, -57, 48, -178, 27, -1, 1),
                 (38, 4, -44, 60, -140, 20, -1, -1), (41, 14, -21, 74, -92, 8, 1, 0), (42, 14, -21, 76, -90, 8, 1, 0), (44, 2, -28, 34, -90, 10, 1, -1), (62, 2, -28, 34, -90, 10, 1, -1), (65, 6, -32, 60, -30, 40, 1, -1), (65.02, 6, -32, 60, -30, 40, 1, 1), (67, 8, -36, 70, 0, 52, 1, 1), (69, 8, -36, 70, 0, 53, 1, 1)]}
QUAI4 = [(0, 2.0, 1.5), (1, 3.4, -1.5), (2, 5.0, 1.5), (0, 6.6, -1.4), (1, 8.4, 1.2)]
LUOT4 = ((20, 23.5, 2.5, -.35), (29, 32.5, 4.9, .35), (42, 45, 7.4, 0.))      # ba lần lướt: khung đầu, khung cuối, tới m, lệch ngang m


# đường bay của ba con rồng sau khi rời lưỡi đao: (tới m, ngang m sang phải màn, cao m) tính từ chân người
# cùng một con rồng, ba động tác (user 20/12): nhát 1 trườn chữ S sát đất luồn qua bầy quái, nhát 2 vọt lên lộn một vòng tròn trên không rồi bổ xuống, nhát 3 quấn vòng quanh thân đao rồi duỗi thẳng lao đi (dựng riêng trong rong_thuc)
BAY4 = {'east': ([(3.9, -.2, .4), (4.6, 1.6, .5), (5.7, 1.5, .6), (6.7, -1.5, .6), (7.8, -1.6, .6), (8.8, 1.0, .6), (9.8, 1.2, .6)],
                 [(5.2, -.2, 3.4), (6.3, -.2, 4.7), (5.8, -.2, 6.3), (4.3, -.2, 6.6), (3.2, -.2, 5.2), (3.8, -.2, 3.3), (5.4, 0, 2.2), (7.2, 0, 1.0), (8.8, .2, .8)]),
        'south': ([(1.0, 3.2, .6), (2.4, 3.0, .6), (4.0, 1.4, .6), (5.8, .4, .6), (7.8, .9, .6), (9.6, 2.4, .6)],
                  [(.3, 4.6, 3.4), (.3, 5.6, 4.7), (.3, 5.0, 6.3), (.3, 3.5, 6.6), (.3, 2.4, 5.2), (.5, 3.0, 3.3), (1.2, 4.5, 2.2), (3.2, 5.2, 1.2), (5.6, 4.8, .6), (7.6, 4.0, .5)]),
        'north': ([(1.0, -3.6, .7), (1.6, -5.1, .7), (3.4, -5.5, .7), (5.0, -4.7, .7), (6.8, -5.2, .7), (8.2, -6.2, .7)],
                  [(.3, -4.6, 3.4), (.3, -5.6, 4.7), (.3, -5.0, 6.3), (.3, -3.5, 6.6), (.3, -2.4, 5.2), (.5, -3.0, 3.3), (1.2, -4.5, 2.4), (3.0, -5.4, 1.6), (5.4, -5.2, .9), (7.4, -4.6, .8)])}
_bay = {}; _hl = {}; _nh = np.random.default_rng(9).random((130, 130))


def _tan(a, q, o=2):      # ăn mòn dần theo đốm nhiễu: q 0 còn nguyên, 1 hết
    if q <= 0: return a
    a = np.array(a); n = np.repeat(np.repeat(_nh, o, 0), o, 1)[:a.shape[0], :a.shape[1]]; a[n < q * 1.02, 3] = 0; return Image.fromarray(a)


def lua_cuon(v, z=1.):      # lửa cuộn bung từ mặt đất (bản lửa của mây cuộn giáo nam): v giây từ lúc bung -> ảnh hoặc None
    if not _hl:
        m, t_ = hu('cuon_mo', 'rong_dep'), hu('cuon_tc', 'rong_dep'); _hl['c'] = [m[k] for k in (8, 7, 6, 5, 4, 3, 2, 0)] + [t_[0], t_[1], t_[1], t_[2], t_[2]]
        def am(a): a = np.array(a).astype(int); a[..., 1] = np.minimum(a[..., 1], 238); a[..., 2] = np.minimum(a[..., 2], 178); return Image.fromarray(a.astype(np.uint8))      # nét trắng ngả vàng kem cho ra lửa
        _hl['c'] = [am(a) for a in _hl['c']]; _hl['q'] = [am(a) for a in hu('vong_quay', 'rong_dep')[1:]]
        def bo(a):      # chỉ giữ vảy lửa đang bay (bỏ đống than dưới đất, thưa dần xuống dưới) và bỏ viền tối
            a = np.array(a); y = np.arange(192)[:, None]; a[np.repeat(np.repeat(_nh, 6, 0), 6, 1)[:192, :192] < (y - 92) / 34, 3] = 0; a[a[..., 0] < 150, 3] = 0; a[..., 1] = np.clip(a[..., 1].astype(int) + 45, 0, 235); return Image.fromarray(a)
        _hl['v'] = [bo(a) for a in hu('vay_roi', 'rong_dep')]
    if v < 0 or v > .72: return None
    k = int(v / .028) if v < .224 else 8 + int((v - .224) / .07); a = _hl['c'][min(k, 12)]; return co(_tan(a, (v - .42) / .3), z)


def rong_thuc(P, h, X, Y, t):
    f, gg, s0 = B[h]; S = lambda k: s0[min(int(k), len(s0) - 1)] + (k - int(k)) * .04; cur = max([i for i in range(len(gg)) if s0[i] <= t + 1e-6], default=0); RUNG[h] = 0; hx, hy = HG[h]; H = lambda n: hu(n, 'rong_thuc'); L = lambda n: hu(n, 'dot_mau'); vat = []
    cho = lambda d, l=0.: (X + d * NG, Y + l * SA) if hx else (X + l * NG, Y + hy * d * SA); f0 = np.arctan2(hy, hx); K = np.array(KD4[h], float); TK = np.array([S(k) for k in K[:, 0]])
    def di(v):      # đang đứng ở (tới m, ngang m): mỗi nhát lướt một đoạn, phóng nhanh rồi hãm êm
        a_ = (0., 0.)
        for k0, k1, d_, l_ in LUOT4:
            w = np.clip((v - S(k0)) / (S(k1) - S(k0)), 0, 1); w = 1 - (1 - w) ** 2.2
            if w > 0: a_ = (a_[0] + (d_ - a_[0]) * w, a_[1] + (l_ - a_[1]) * w)
        return a_
    cx, cy = cho(*di(t)); a = f[cur]; that = cur == 0 or cur >= len(f) - 2
    def dao(v): k = [np.interp(v, TK, K[:, i]) for i in range(1, 6)]; j = max(0, int(np.searchsorted(TK, v + 1e-6)) - 1); return k, K[j, 6], K[j, 7]
    def tia(v): (x, y, G_, az, el), s_, l_ = dao(v); az, el = np.radians(az), np.radians(el); return np.array([x, y]), G_, np.array([np.cos(el) * np.cos(az), np.cos(el) * np.sin(az), np.sin(el)]), s_, l_
    def diem(v, q): c, G_, d, s_, l_ = tia(v); p = c + _chieu(d) * (q - G_) * ZD; x, y = cho(*di(v)); return (x + 2 * p[0], y + 2 * p[1]), (l_ or (1 if d[1] >= 0 else -1))
    tt = S(6)      # rồng tỉnh
    if not that:
        for v0, v1, dai_, z in ((S(20.2), S(23.4), .2, .62), (S(29.3), S(32.5), .2, .62), (S(42.6), S(45), .2, .5)):
            if v0 < t < v1 + dai_:
                vs = np.arange(max(v0, t - dai_), min(t, v1) + 1e-6, .004)
                if len(vs) > 3 and v0 < t: Q, lp = zip(*[diem(v, 130) for v in vs]); b0, b1 = dai_lua(P.size, Q, [l < 0 for l in lp], t, z, bo='dot_mau', mo=1 - em(((t - v1) / dai_ - .55) / .4)); vat += [(cy - 26, lambda b=b0: dan(P, b, 0, 0)), (cy + .6, lambda b=b1: dan(P, b, 0, 0))]
        c, G_, d, s_, l_ = tia(t); D = _chieu(d); n = np.hypot(*D) + 1e-6; p = np.array([-D[1], D[0]]) / n; M = np.stack([D * ZD, p * ZD * .86 * s_], -1); nong = em((t - tt) / .2) * (1 - em((t - S(64)) / .25))
        for b, mo_, y0 in ((dao_that(), 1., 30), (dao_nong(), nong, 29.5)):
            if mo_ <= .02 or GAME and b is dao_that() and nong > .97: continue
            for x0, x1, sg in ((0, int(G_), -1), (int(G_), b.width, 1)):
                z_ = np.array(b); z_[:, :x0] = 0; z_[:, x1:] = 0; im, bx, by = nam(Image.fromarray(z_), cx + 2 * c[0], cy + 2 * c[1], 0, 1, 1, (G_, y0), M=M); vat.append((cy + .7 * (l_ or (1 if sg * d[1] > 0 else -1)) + (.01 if b is not dao_that() else 0), lambda im=im, bx=bx, by=by, mo_=mo_, lit=b is dao_that(): dan(P, im, bx, by, mo_)))
        if nong > .5 and abs(D[0]) > .45 * n and not S(43) < t < S(63):
            (qx, qy), l = diem(t, 112); e = D / n * (1 if D[0] >= 0 else -1); b = L('vien')[int(t * 14) % 8]; im, bx, by = nam(b, qx, qy, 0, 1, 1, (b.width / 2, 44), M=np.array([[e[0] * .56, -e[1] * .56], [e[1] * .56, e[0] * .56]])); vat.append((cy + .69 * l, lambda im=im, bx=bx, by=by: dan(P, im, bx, by, .95)))
    if 0 <= t - tt < .4: (qx, qy), l = diem(t, 92); b = co(L('no')[(0, 1, 1, 2, 5, 6, 7, 8, 8)[min(8, int((t - tt) * 22))]], .6); vat.append((cy + .75 * l, lambda b=b, qx=qx, qy=qy: giua(P, b, qx, qy)))
    if (h, X, Y) not in _bay:      # dựng đường bay một lần: khúc đầu là đường mũi đao, rồi bay tiếp
        ds = []
        for i, (v0, v1, song) in enumerate(((S(20.2), S(23.3), .84), (S(29.2), S(32.4), 1.0), (S(38.3), S(44.8), .95))):
            ox, oy = cho(*di(v1)); Q = []
            if i == 2:      # vòng quấn quanh đao lúc thu đao, rồi đường thẳng
                qx, qy = cho(*di(S(41.8))); sg = -1 if h == 'north' else 1
                x0, y0, rx, ry, g0, g1 = (qx / 2 + 46, qy / 2 - 42, 33, 32, -90, -630) if hx else (qx / 2, qy / 2 + 22, 38, 30, 30, -540) if hy > 0 else (qx / 2, qy / 2 - 80, 38, 30, -150, -720)      # góc trên màn, 90 = đáy vòng; quay ngược kim đồng hồ, hướng lên thì lật lại
                for j_, g_ in enumerate(np.radians(np.linspace(g0, g1, 26))): tr_ = np.sin(g_) if not hx else -np.cos(g_); dr = 16 * j_ / 25; Q.append((x0 + sg * rx * np.cos(g_) + dr * hx, y0 + ry * np.sin(g_) + dr * hy, qy / 2 + 9 * tr_ if hx else qy / 2 + 36 + 12 * tr_ if hy > 0 else oy / 2 - 8))
                for d in (3.2, 5.5, 8., 10.5, 12.4) if hx else (4.5, 7.5, 10.5, 13.5, 16.5): Q.append((ox / 2 + d * NG / 2, oy / 2 - 1.25 * C / 2, oy / 2 - 4) if hx else (ox / 2, oy / 2 + hy * d * SA / 2 - .7 * C / 2, oy / 2 + hy * d * SA / 2))
                V = rl.cong(Q); n_ = int(np.argmin(np.hypot(V[:, 0] - Q[25][0], V[:, 1] - Q[25][1]) + (np.arange(len(V)) < 150) * 999)); ds.append((V, n_, v0, v1, song)); continue
            for v in np.linspace(v0, v1, 14): (qx, qy), l = diem(v, 112); Q.append((qx / 2, qy / 2, (oy + (24 if l > 0 else -24)) / 2 if i == 0 else oy / 2 - 4 if i == 2 else oy / 2 + (1 if l > 0 else -1)))
            for d, l_, cao in BAY4[h][i]: qx, qy = (ox + d * NG, oy + l_ * SA) if hx else (ox + l_ * NG, oy + hy * d * SA); Q.append((qx / 2, (qy - cao * C) / 2, qy / 2))
            q = [Q[0]]
            for z in Q[1:]: q.append(z) if np.hypot(z[0] - q[-1][0], z[1] - q[-1][1]) > 7 else None
            V = rl.cong(q); La = int(np.argmin(np.hypot(V[:60 + int(sum(np.hypot(Q[k + 1][0] - Q[k][0], Q[k + 1][1] - Q[k][1]) for k in range(13))), 0] - Q[13][0], V[:60 + int(sum(np.hypot(Q[k + 1][0] - Q[k][0], Q[k + 1][1] - Q[k][1]) for k in range(13))), 1] - Q[13][1]))); ds.append((V, La, v0, v1, song))
        _bay[(h, X, Y)] = ds
    def dau_(i, v):      # đầu rồng ở điểm nào trên đường bay: theo mũi đao rồi lướt tiếp, chậm dần êm
        V, La, v0, v1, song = _bay[(h, X, Y)][i]
        q_ = ((.22, .36, .6, 1.), (.4, .68, .9, 1.)) if i == 0 else ((.2, .42, .72, 1.), (.3, .5, .95, 1.)) if i == 1 else ((.16, .34, .6, 1.), (.42, .74, .94, 1.))      # nhát 2: lượn qua đỉnh rồi bổ nhanh xuống; nhát 3: bật đi như tên bắn
        k0, p0 = ([v0, S(42.2)], [0, La + 12]) if i == 2 else ([v0, v1], [0, La])
        return PchipInterpolator(k0 + ([v1] if i == 2 else []) + [v1 + song * q for q in q_[0]], p0 + ([La + .16 * (len(V) - La)] if i == 2 else []) + [La + q * (len(V) - La - 8) for q in q_[1]])(np.clip(v, v0, v1 + song))
    Hit = []; Vs = np.arange(0, S(69), .01); DS = _bay[(h, X, Y)]
    for j, (loai, cd, cl) in enumerate(QUAI4):      # mỗi con chỉ trúng con rồng bay sát nó; lần cuối thì gục
        px, py = cho(cd, cl); kq = []
        for i, (V, La, v0, v1, song) in enumerate(DS):
            e = np.hypot(V[:, 0] - px / 2, V[:, 2] - py / 2) + .8 * np.maximum(V[:, 2] - V[:, 1] - 45, 0) + (999 * (np.arange(len(V)) < La) if i == 2 else 0); k = int(np.argmin(e)); tk = float(Vs[min(len(Vs) - 1, np.searchsorted(np.maximum.accumulate(dau_(i, Vs)), k))]); kq.append((e[k], max(tk, v0 + .04) + .04))
        gan = [tk for e_, tk in kq if e_ < 52] or [min(kq)[1]]; ht = [gan[0]]
        for tk in gan[1:]: ht.append(tk) if tk > ht[-1] + .3 else None
        Hit.append(ht)
    QV = []
    for j, (loai, cd, cl) in enumerate(QUAI4):
        xa = 1.12 - .12 * em(t / S(5)); dd = np.hypot(cd, cl); x, y = cho(cd * xa, cl * xa); ux, uy = (x - X) / NG / (dd * xa), (y - Y) / SA / (dd * xa); ht = Hit[j]; t1, tg = ht[0], ht[-1]; lac = 0; mo = 1.; trai = x > cx; ben = 1 if cl > 0 else -1
        nx_, ny_ = (0, ben) if hx else (ben, 0); lui = .3 * em((t - tt - .1 - .03 * j) / .25); x += ux * lui * NG; y += uy * lui * SA
        for q in ht: e = em((t - q) / .25); x += (nx_ * .5 + hx * .4) * e * NG; y += (ny_ * .5 + hy * .4) * e * SA      # rồng húc qua: dạt sang bên
        if t < tt + .1 + .03 * j: c = quai(loai, int(t * 7 + j) % 3)
        elif t < t1: v = t - tt - .1; c = quai(loai, int(v / .07) % 2, True) if v < .28 else quai(loai, int(t * 7 + j) % 3)
        elif t < tg + (.35 if len(ht) == 1 else 0):
            v = t - t1; c = quai(loai, 2 + int(t * 8 + j) % 3, True); lac = 3 * np.sin(t * 9 + j * 2)
            if v < .32: trai = trai ^ (int(v / .065) % 2 == 1)      # bị húc: xoay tít một vòng
            if any(0 <= t - q < .14 for q in ht[1:]): c = quai(loai, int(t * 14) % 2, True); lac = 5 * np.sin(t * 70)
        else: v = t - tg - (.35 if len(ht) == 1 else 0); c = quai(loai, 5 + min(4, int(v * 10)), True); lac = 4 * np.sin(v * 60) * (v < .2); mo = 1 - em((t - S(67) - .1) / .4)
        c = c.transpose(Image.FLIP_LEFT_RIGHT) if trai else c; vat.append((y, lambda c=c, x=x, y=y, lac=lac, mo=mo: dan(P, c, x + lac - 96, y - 2 * 64, mo))); QV.append(y)
        for q in ht:
            if 0 <= t - q < .28: b = co(L('no')[(0, 1, 1, 2, 5, 6, 7, 8, 8)[min(8, int((t - q) * 30))]], .6).rotate(-np.degrees(f0), resample=0, expand=True); vat.append((y + 2, lambda b=b, x=x, y=y: giua(P, b, x + 8 * hx, y - 34 + 8 * hy)))
        if t > t1 + .08 and mo > .05:
            thap = t >= tg + .6; mo_ = min(1, (t - t1 - .08) / .15) * mo * (1 - em((t - tg - .9) / .5))
            for i, (ox_, oy_, z) in enumerate(((-7, -30, .5), (6, -2, .62))): b = co(L('chay')[(0, 1, 0, 8)[int(t * 12 + i * 2 + j) % 4]], z); b = b.transpose(Image.FLIP_LEFT_RIGHT) if (i + j) % 2 else b; oy2 = oy_ * (.2 if thap else 1); vat.append((y + 1 + i * .01, lambda b=b, x=x, y=y, lac=lac, ox_=ox_, oy2=oy2, mo_=mo_, z=z: dan(P, b, x + lac + ox_ - b.width, y + oy2 - 2 * 71 * z + 4, mo_)))
    lua_cuon(-1)
    # vòng lửa xoáy dưới chân: lúc rồng tỉnh và lúc rồng quấn quanh đao
    for v0, v1 in ((tt, S(20.5)), (S(37), S(44))):
        if v0 < t < v1 + .22: im = _tan(_hl['q'][int(t * 24) % 16], max(1 - (t - v0) / .25, (t - v1) / .22)); vat.append((cy - 30, lambda im=im: dan(P, im, cx - 2 * 106, cy - 2 * 66)))
    # lửa cuộn: nhát 2 chỗ rồng bổ xuống đất, nhát 3 chỗ rồng lao vào bầy quái; vảy lửa bay theo khúc rồng tan
    for i, (V, La, v0, v1, song) in enumerate(DS):
        kk = np.arange(len(V)); cao_ = V[:, 2] - V[:, 1]; den = lambda k: float(Vs[min(len(Vs) - 1, np.searchsorted(np.maximum.accumulate(dau_(i, Vs)), k))])
        if i == 1: dinh = int(np.argmax(cao_)); no_ = [(dinh + int(np.argmax(cao_[dinh:] < 34)), .8)]
        elif i == 2: ox, oy = cho(*di(v1)); qx, qy = (ox + 4.6 * NG, oy) if hx else (ox, oy + hy * 7.2 * SA); no_ = [(int(np.argmin(np.hypot(V[:, 0] - qx / 2, V[:, 2] - qy / 2) + 999 * (kk < La))), .95)]
        else: no_ = []
        for k, z in no_:
            b = lua_cuon(t - den(k), z)
            if b: x_, y_ = 2 * V[k, 0], 2 * V[k, 2]; vat.append((min(y_ - 46, max(QV + [cy]) + 40), lambda b=b, x_=x_, y_=y_, z=z, nd=di(v1)[0]: dan(P, b, x_ - 2 * 115 * z, y_ - 2 * 131 * z)))
        for j_, q in enumerate((.5, .9)):
            v = t - (v1 + song - (.4 if i < 2 else .5) + .1 * j_)
            if 0 < v < .85: k = int(La + q * (len(V) - La - 1)); im = _tan(_hl['v'][1 + min(13, int(v * 16))], max(1 - v / .12, (v - .55) / .3)); x_, y_ = 2 * V[k, 0], 2 * V[k, 2]; vat.append((y_ + 2, lambda im=im, x_=x_, y_=y_, nd=di(v1)[0]: dan(P, im, x_ - 192, y_ - 2 * 112)))
    # ba con rồng, mỗi nhát chém một con, cùng một cỡ
    moc = sorted(set([cy / 2] + ([y / 2 for y in QV] if not GAME else list(np.arange(Y / 2 - 260, Y / 2 + 260, 13.)))))      # game: cắt rồng thành khúc theo chiều sâu 0,9 m để xen đúng với quái đứng bất kỳ
    XUAT.update(dau_=dau_, DS=_bay[(h, X, Y)])
    for i, (V, La, v0, v1, song) in enumerate(_bay[(h, X, Y)]):
        if v0 < t < v1 + song:
            for l, b, x0, y0 in rl.ve(P.size, V, float(dau_(i, t)), t, moc, chay=max(0., (t - v1 - song + (.36 if i < 2 else .45)) / (.36 if i < 2 else .45)), pha=i * 2.1, nguoi=moc.index(cy / 2), bien=(3.5, 2.5, 1.5)[i], lung=-1 if h == 'north' else 1): vat.append((2 * (moc[l] if l < len(moc) else moc[-1] + 50) - .3 if l < len(moc) else 2 * moc[-1] + 50, lambda b=b, x0=x0, y0=y0, nd=di(min(t, v1))[0]: dan(P, b, 2 * x0, 2 * y0)))
    for k0, k1, *_ in LUOT4:
        if 0 <= t - S(k0 + 1) < .4: bx_, by_ = cho(*di(S(k0))); b_ = co(hu('chan', 'mua_dao')[min(8, int((t - S(k0 + 1)) * 20))], .7); vat.append((by_ - 1, lambda b_=b_, bx_=bx_, by_=by_, nd=di(S(k0))[0]: giua(P, b_, bx_, by_ + 4, .9)))
        for n_, mo_ in ((.03, .42), (.06, .28), (.09, .16)):
            if S(k0) + n_ < t < S(k1) + n_: gx, gy = cho(*di(t - n_)); vat.append((cy - 2 - n_, lambda gx=gx, gy=gy, mo_=mo_: day(P, a, gx, gy, mo_, (CH[0], 0, CH[0], CH[1])))) if np.hypot(gx - cx, gy - cy) > 6 else None
    if 0 <= t - S(44.5) < .1: RUNG[h] = 4
    vat.append((cy, lambda: day(P, a, cx, cy, 1, (CH[0], 0, CH[0], CH[1]))))
    for _, v in sorted(vat, key=lambda z: z[0]): v()


# chiêu 5 Thiết Kỵ Lửa (user chọn A 20/12, dặn: huýt sáo, rồi nhảy lên đúng lúc ngựa lao ra, ngồi trên ngựa chém). Trên ngựa: tools/ngua_lua.py lan (khung 240x280, chân ngựa ở y=240, giữa x=120)
T_NGUA, T_NGOI, SAO = .76, 1.58, (.44, .74)      # ngựa hiện ra, lúc ngồi xuống yên, hai hồi huýt
# chuỗi trên lưng ngựa (user 20/12: "phải chém quái rất nhiều"): bổ, quét ngược, quét xuôi, hất, quay đao trên đầu rồi giáng, vòng ngựa quét theo; phi về bổ, quét, hất; chồm giậm vó
_qk = lambda d, ks: [(d, k) for k in ks]
def _chuoi(h):
    xoay = _qk('g2', range(8)) * 2 if h == 'north' else _qk('g2', [*range(8), 0, 1, 2, 3]) + _qk('g4', (0, 1))
    return [('m', .30, _qk('m', range(8))), ('d', .15, _qk('d', range(4))), ('e', .20, _qk('e', range(1, 8))), ('b', .20, _qk('b', range(1, 8))), ('c', .18, _qk('c', range(8))), ('g1', .10, _qk('g1', range(4))), ('g', .45, xoay), ('t', .54, _qk('t', range(14))),
            ('d2', .15, _qk('d', range(4))), ('e2', .20, _qk('e', range(1, 8))), ('f', .20, _qk('f', range(8))), ('x', .34, _qk('x', range(8))), ('y', .24, _qk('y', range(1, 6))), ('z', .30, _qk('z', range(7))), ('z2', .34, _qk('z', [6])), ('w', .38, _qk('w', range(8))), ('w2', .08, _qk('w', [7])), ('k', .36, _qk('k', range(8)))]
DOAN5 = {h: _chuoi(h) for h in ('east', 'south', 'north')}
MOC5 = {}; _t = T_NGOI
for _d, _l, _ in DOAN5['east']: MOC5[_d] = _t; _t += _l
T_XUONG = _t; T_GIAM = MOC5['z'] + .20; LEN5 = {'east': (94, 18, -4), 'south': (126, 0, 0), 'north': (120, 0, 0)}      # lúc ngựa tan; lúc vó chạm đất; yên cao bao nhiêu điểm màn, lệch ngang lúc lên / lúc xuống
_M = MOC5; DUONG5 = [(T_NGUA, -7., 0.), (1.21, -2.7, 0.), (T_NGOI, 1.2, 0.), (_M['d'], 2.8, 0.), (_M['t'], 9.3, 0.), (_M['t'] + .16, 10.3, .3), (_M['t'] + .32, 10.6, .95), (_M['d2'], 9.8, 1.45), (_M['x'], 7.5, 1.15), (_M['y'], 6.6, .7), (_M['z'], 6.5, .6), (T_GIAM, 5.8, .4), (T_XUONG + 9, 5.8, .4)]
_dt5, _dd5, _dl5 = map(np.array, zip(*DUONG5)); D5 = PchipInterpolator(_dt5, _dd5); L5 = PchipInterpolator(_dt5, _dl5)
QUAI5 = [(0, 3.8, 1.6), (1, 4.6, -1.4), (2, 5.7, 1.75), (0, 6.5, -1.35), (1, 7.5, 1.45), (2, 8.4, -1.3)]      # (loại, m tới, m ngang)
NHAT5 = [_M['d'] + .08, _M['e'] + .09, _M['b'] + .1, _M['c'] + .1, _M['g'] + .05, _M['g'] + .17, _M['g'] + .29, _M['g'] + .42, _M['t'] + .16, _M['t'] + .34, _M['d2'] + .08, _M['e2'] + .09, _M['f'] + .06, _M['x'] + .04]      # lúc mỗi nhát chém tới
TRUNG5 = [[v + .012 * j for v in NHAT5 if abs(float(D5(v)) + (.5 if v < _M['t'] else -.5) - cd) < 2.6] for j, (_, cd, _) in enumerate(QUAI5)]      # quái nào trúng nhát nào: đứng trong tầm đao khi ngựa phi qua
NGUOC = {'east': 'west', 'south': 'north', 'north': 'south'}; _ng = {}


def ben5(h, v):      # nhìn từ trước / từ sau: ngựa phi tới sát bên cạnh (khỏi che người) rồi nhập vào đường chính khi anh đã ngồi lên
    return {'east': 0., 'south': -1.05, 'north': 1.05}[h] * (1 - em((v - 1.12) / .75)) + float(L5(v))


def ngua(h, d, k):
    if (h, d) not in _ng: _ng[(h, d)] = doc(f'gen_ai/don_moi/hoa_dai_dao/ngua/lan/{h}/{d}/*.png')
    return _ng[(h, d)][k]


def _luc5(h, t):      # lúc t đang ở đoạn nào: (tên, thư mục, khung, đã quay ngựa chưa)
    t0 = T_NGOI; ve = False
    for i, (ten, l, ks) in enumerate(DOAN5[h]):
        if t < t0 + l or i == len(DOAN5[h]) - 1: return ten, *ks[min(len(ks) - 1, max(0, int((t - t0) / l * len(ks))))], ve
        t0 += l; ve = ve or ten == 't'


def khung5(h, t):      # ảnh người cưỡi ngựa lúc t (sau khi vòng ngựa thì quay ngược hướng)
    _, d, k, ve = _luc5(h, t); hh = NGUOC[h] if ve else h
    return ngua('east', d, k).transpose(Image.FLIP_LEFT_RIGHT) if hh == 'west' else ngua(hh, d, k)


def _giua5(h, t):      # giờ giữa của khung hình đang hiện lúc t
    t0 = T_NGOI
    for _, l, ks in DOAN5[h]:
        if t < t0 + l: n = len(ks); return t0 + (int((t - t0) / l * n) + .5) * l / n
        t0 += l
    return t


_mui = {}


def mui5(h):      # đường mũi đao thật theo từng khung, nội suy mượt: (mảng giờ, x, y so với chân ngựa tính theo điểm màn, đang ở sau đầu người không)
    if h in _mui: return _mui[h]
    import ngua_lua as nl
    F = []; t0 = T_NGOI; ve = False
    for ten, l, ks in DOAN5[h]:
        for i, (d, k) in enumerate(ks):
            hh = NGUOC[h] if ve else h; q = nl.mui_dao(ngua('east' if hh == 'west' else hh, d, k)); F.append((t0 + (i + .5) * l / len(ks), q and ((240 - q[0]) if hh == 'west' else q[0]), q and q[1], ten in ('g', 'g1')))
        t0 += l; ve = ve or ten == 't'
        if ten == 'x': break
    F = [f for f in F if f[1] is not None]; T = np.array([f[0] for f in F]); X_ = np.array([f[1] for f in F], float) - 120; Y_ = np.array([f[2] for f in F], float) - 160; G_ = np.array([f[3] for f in F]); go = np.unwrap(np.arctan2(Y_, X_)); ra = np.hypot(X_, Y_)
    ts = np.arange(T[0], T[-1], .005); fx, fy = PchipInterpolator(T, X_), PchipInterpolator(T, Y_); fg, fr = PchipInterpolator(T, go), PchipInterpolator(T, ra); g_ = np.interp(ts, T, G_.astype(float)) > .6; yt = Y_[G_].mean()
    x = np.where(g_, fx(ts), np.cos(fg(ts)) * fr(ts)); y = np.where(g_, fy(ts), np.sin(fg(ts)) * fr(ts)); from scipy.ndimage import gaussian_filter1d as gf; y = np.where(g_, yt + (y - yt) * 1.15, y); x, y = gf(x, 4.5), gf(y, 4.5); _mui[h] = (ts, 2 * x, 2 * (y - 80), g_ & (y < yt)); return _mui[h]


def _che(a, u, huong, ria=26):      # hiện dần theo hướng lưỡi đao chạy: phai / trai / xuong
    x = np.array(a); H_, W_ = x.shape[:2]; p = {'phai': np.arange(W_)[None, :], 'trai': W_ - 1 - np.arange(W_)[None, :], 'xuong': np.arange(H_)[:, None]}[huong]; n = H_ if huong == 'xuong' else W_
    x[np.broadcast_to(p > u * (n + ria) - ria * np.repeat(np.repeat(_nh, 4, 0), 4, 1)[:H_, :W_], (H_, W_)), 3] = 0; return Image.fromarray(x)


def thiet_ky(P, h, X, Y, t):
    f, gg, s0 = B[h]; cur = max([i for i in range(len(gg)) if s0[i] <= t + 1e-6], default=0); RUNG[h] = 0; hx, hy = HG[h]; L = lambda n: hu(n, 'dot_mau'); K = lambda n: hu(n, 'thiet_ky'); vat = []; M5 = MOC5; BB = (120, 0, 120, 240)
    cho = lambda d, l=0.: (X + d * NG, Y + l * SA) if hx else (X + l * NG, Y + hy * d * SA); dau = NGUOC[h]
    nx, ny = cho(float(D5(min(max(t, T_NGUA), T_XUONG))), ben5(h, min(max(t, T_NGUA), T_XUONG)))      # chỗ ngựa
    b = lua_cuon(t - T_NGUA + .13, .95)      # ngựa tụ ra từ lửa cuộn phía sau lưng anh
    if b: bx, by = cho(-6.8, ben5(h, T_NGUA)); vat.append((by - 2, lambda b=b, bx=bx, by=by, nd=0.: dan(P, b, bx - 2 * 115 * .95, by - 2 * 131 * .95 + 8)))
    for v in SAO:      # tiếng huýt: ba vòng âm bật ra từ miệng
        if 0 <= t - v < .27:
            q = (t - v) / .27; r = Image.open('gen_ai/ket_qua/hoa/thiet_ky/hs_1.png').convert('RGBA'); r = co(_che(r, min(1, q / .5), 'phai', 4), .34 + .16 * q); r = r.rotate({'east': 18, 'south': -152, 'north': 160}[h], resample=0, expand=True)
            sx, sy = {'east': (38, -78), 'south': (-40, -60), 'north': (-38, -80)}[h]; a_ = np.radians({'east': 18, 'south': 208, 'north': 160}[h]); vat.append((Y + 3, lambda r=r, q=q: giua(P, r, X + sx + 14 * q * np.cos(a_), Y + sy - 14 * q * np.sin(a_), 1 - em((q - .6) / .4))))
    # lửa dưới vó ngựa: cháy dọc đường phi rồi tắt
    for i, v in enumerate(np.arange(T_NGUA + .06, M5['y'], .058)):
        q = t - v
        if 0 < q < .85: lx, ly = cho(float(D5(v)), ben5(h, v) + (.16 if i % 2 else -.16)); z = .34 * min(1, q / .08) * (1 - .55 * em((q - .35) / .5)); fl = co(L('chay')[(0, 1, 0, 8)[int(t * 13 + i) % 4]], z); vat.append((ly - 9, lambda fl=fl, lx=lx, ly=ly, z=z, q=q, nd=float(D5(v)): dan(P, fl, lx - fl.width, ly - 2 * 71 * z + 3, 1 - em((q - .5) / .35))))
    # người
    if t < T_NGOI:
        u = np.clip((t - s0[20]) / (T_NGOI - s0[20]), 0, 1); ax, ay = cho(1.2 * u, ben5(h, T_NGOI) * u); ax += LEN5[h][1] * u; cao = LEN5[h][0] * u + 215 * u * (1 - u); a = f[cur]
        if 0 < u: vat.append((Y - 30, lambda: giua(P, co(hu('chan', 'mua_dao')[min(8, int((t - s0[20]) * 22))], .62), X, Y + 4, .9)))
        vat.append((max(ay, ny) + (1.5 if h != 'south' or u < .7 else -1.5 - abs(ay - ny)) if u else ay, lambda: day(P, a, ax, ay - cao, 1, (CH[0], 0, CH[0], CH[1]))))
    # ngựa
    if T_NGUA <= t < T_NGOI:
        k = (4 - int(np.ceil((T_NGOI - t) / .043))) % 8; im = _tan(ngua(h, 'h', k), 1 - (t - T_NGUA) / .2, 3); vat.append((ny, lambda lit=True, nd=float(D5(t)), truoc=True: day(P, im, nx, ny, 1, BB)))
    elif T_NGOI <= t < T_XUONG:
        im = khung5(h, t)
        for n_, mo_ in ((.045, .16),):      # bóng mờ lúc phi nhanh
            if T_NGOI + n_ < t < M5['y']: gx, gy = cho(float(D5(t - n_)), ben5(h, t - n_)); vat.append((ny - 2 - n_, lambda gx=gx, gy=gy, mo_=mo_, n_=n_: day(P, khung5(h, t - n_), gx, gy, mo_, BB))) if np.hypot(gx - nx, gy - ny) > 5 else None
        vat.append((ny, lambda lit=True: day(P, im, nx, ny, 1, BB)))
    if 0 <= t - T_NGOI < .36: b2 = co(hu('chan', 'mua_dao')[min(8, int((t - T_NGOI) * 24))], .85); gx, gy = cho(1.2 + 3 * (t - T_NGOI), ben5(h, t)); vat.append((gy - 1, lambda gx=gx, gy=gy, nd=1.2 + 3 * (t - T_NGOI): giua(P, b2, gx, gy + 2, .9)))      # ngồi xuống yên: tàn lửa tóe dưới vó
    # dải lửa bám theo đầu lưỡi đao suốt chuỗi chém: đầu dải dừng đúng chỗ lưỡi đao của khung đang hiện, hết chuỗi thì rút ngắn dần
    if M5['d'] - .02 < t < M5['x'] + .22:
        ts, tx, ty, tr = mui5(h); cuoi = min(_giua5(h, t), M5['x'] + .02); tre = min(t, M5['x'] + .05) - cuoi; dai_ = .27 if M5['g'] < t < M5['g'] + .46 else .34 if M5['t'] + .05 < t < M5['d2'] + .1 else .2
        iv = np.nonzero((ts > max(M5['d'] - .06, cuoi - dai_, t - dai_ - .03)) & (ts <= cuoi))[0]
        if len(iv) > 4:
            Q = [(lambda p: (p[0] + tx[i], p[1] + ty[i]))(cho(float(D5(ts[i] + tre)), ben5(h, ts[i] + tre))) for i in iv]; L_ = float(np.hypot(*np.diff(np.array(Q), axis=0).T).sum()); b0, b1 = dai_lua(P.size, Q, tr[iv], t, (.95 - .42 * em((t - M5['g1'] - .06) / .08) * (1 - em((t - M5['t'] + .06) / .08))) * min(1, L_ / 230), bo='dot_mau'); vat += [(ny - .5, lambda: dan(P, b0, 0, 0)), (ny + 3, lambda: dan(P, b1, 0, 0))]
    # hai nhát quét lớn sát đất
    for tb, nguoc in ((M5['b'] + .03, False), (M5['e2'] + .02, True)):
        v = t - tb
        if 0 <= v < .5:
            q = K('quet'); k = 0 if v < .04 else 1 if v < .11 else min(len(q) - 1, 2 + int((v - .11) / .045)); z = .6; qx, qy = cho(float(D5(min(t, tb + .1))) + (.3 if not nguoc else -.3), ben5(h, tb + .1)); b3 = q[k]; hh = NGUOC[h] if nguoc else h
            if hh == 'north': b3 = b3.transpose(Image.FLIP_TOP_BOTTOM)
            b3 = co(_che(b3, v / .14, 'trai' if (hh in ('north', 'west')) != nguoc else 'phai') if v < .14 else b3, z); yy = qy + 42 - 2 * b3.height if hh != 'north' else qy - 150; vat.append((qy - 40 if hh == 'north' else qy + 8, lambda b3=b3, qx=qx, yy=yy, nd=float(D5(min(t, tb + .1))): dan(P, b3, qx - b3.width, yy)))
    # nhát bổ theo cú giậm vó
    v = t - (M5['z'] + .085)
    if 0 <= v < .56:
        q = K('bo'); k = 0 if v < .06 else 1 if v < .13 else min(len(q) - 1, 2 + int((v - .13) / .052)); z = .74; b4 = q[k]; b4 = _che(b4, v / .12, 'xuong') if v < .12 else b4; b4 = b4.transpose(Image.FLIP_LEFT_RIGHT) if h == 'east' else b4
        gx, gy = cho(5.8, .4); b4 = co(b4, z * (1 if hx else .8), z); ox, oy = {'east': (-78, -132), 'south': (52, -128), 'north': (40, -100)}[h]; vat.append((gy + (6 if h != 'south' else -6), lambda: giua(P, b4, gx + ox, gy + oy)))
    # vó chạm đất: nứt đất + sóng lửa lan ra
    v = t - T_GIAM; tx, ty = cho(4.9 if hx else 5.1, .4)
    if 0 <= v < .22: RUNG[h] = 7 * (1 - v / .22)
    if v >= 0:
        if v < 1.3: c_ = hu('dat2', 'xich_lua'); d_ = co(c_[min(len(c_) - 1, int(v / .075))], .95); vat.append((-9999, lambda d_=d_, v=v: giua(P, d_, tx, ty + 4, 1 - em((v - .9) / .4))))
        if v < .70:
            z = .40 + .62 * (1 - (1 - min(1, v / .55)) ** 2.4); q = K('song'); so = co(_tan(q[min(8, int(v / .076))], (v - .5) / .2), z); m_ = int(so.height * .56)
            for x0, x1, yy in ((0, m_, ty - 46 * z), (m_, so.height, ty + 46 * z)):
                z_ = np.array(so); z_[:x0] = 0; z_[x1:] = 0; vat.append((yy, lambda z_=Image.fromarray(z_): dan(P, z_, tx - so.width, ty - 2 * m_)))
    # xuống ngựa: ngựa tan thành lửa, anh đáp đất
    if t >= T_XUONG:
        v = t - T_XUONG; ex, ey = cho(5.8, .4); k = 23 + min(5, int(v / .045)) if v < .24 else min(31 + int((v - .24) / .046), 39); a2 = B['south' if h == 'north' else 'north' if h == 'south' else 'east'][0][k]; a2 = a2.transpose(Image.FLIP_LEFT_RIGHT) if h == 'east' else a2
        lx5 = LEN5['south' if h == 'north' else 'north' if h == 'south' else 'east']; ex2 = ex - lx5[2] * (1 - min(1, v / .24)); cao = lx5[0] * (1 - min(1, v / .24) ** 2) + 46 * np.sin(np.pi * min(1, v / .24)); bb = (176 - CH[0] if h == 'east' else CH[0],) * 2; vat.append((ey + 1, lambda lit=True: day(P, a2, ex2, ey - cao, 1, (bb[0], 0, bb[1], CH[1]))))
        if v < .42: kh_ = Image.open(f'gen_ai/don_moi/hoa_dai_dao/ngua/dang/khong/{dau}.png').convert('RGBA'); kh_ = _tan(kh_, v / .4 + .05, 3); vat.append((ey - 1, lambda lit=True: day(P, kh_, ex, ey, 1, (120, 0, 120, 200))))
        b5 = lua_cuon(v + .05, .95)
        if b5: vat.append((ey - 3, lambda: dan(P, b5, ex - 2 * 115 * .95, ey - 2 * 131 * .95 + 8)))
    # quái: trúng nhát nào giật nhát đó, loạng choạng tại chỗ, tới cú giậm vó mới khuỵu rạp
    for j, (loai, cd, cl) in enumerate(QUAI5):
        x, y = cho(cd, cl); ben = 1 if cl > 0 else -1; t2 = T_GIAM + .03 + .035 * abs(cd - 5.5); lac = 0; nhay = 0; mo = 1.; rx = cho(float(D5(min(max(t, T_NGOI), T_XUONG))))[0]; trai = x > rx; tn = [v for v in TRUNG5[j] if v <= t]
        for n_, v in enumerate(tn):
            e = em((t - v) / .16); a_ = (.34, .0) if n_ == 0 else ((.10, -.12, .12, -.08)[n_ % 4], (.14, -.10, .06, -.14)[(n_ + j) % 4]); u_, l_ = (a_[1] * e, a_[0] * ben * e); x, y = (x + u_ * NG, y + l_ * SA) if hx else (x + l_ * NG, y + hy * u_ * SA)
        if t < 1.15 + .04 * j: c = quai(loai, int(t * 7 + j) % 3)
        elif not tn: c = quai(loai, int(t * 12 + j) % 2, True); lac = 2 * np.sin(t * 50 + j)      # nghe tiếng vó: gồng
        elif t < t2:
            w = t - tn[-1]; trai = (len(tn) + j) % 2 == 0 if w < .45 else trai
            if w < .1: c = quai(loai, len(tn) % 2, True); lac = 7 * np.sin(w * 60) * (1 - w / .1); nhay = 7 * np.sin(np.pi * w / .1)
            elif t > M5['y']: c = quai(loai, int(t * 14 + j) % 2, True); lac = 3 * np.sin(t * 60 + j)      # ngựa chồm lên: co rúm
            else: c = quai(loai, 2 + int(t * 9 + j) % 3, True); lac = 4 * np.sin(t * 10 + j)
        else: w = t - t2; c = quai(loai, 5 + min(4, int(max(0, w - .1) * 11)), True); nhay = 26 * np.sin(np.pi * min(1, w / .2)); mo = 1 - em((t - T_XUONG - .45) / .35)
        c = c.transpose(Image.FLIP_LEFT_RIGHT) if trai else c; vat.append((y, lambda c=c, x=x, y=y, lac=lac, nhay=nhay, mo=mo: dan(P, c, x + lac - 96, y - 128 - nhay, mo)))
        for n_, v in enumerate(tn):
            w = t - v; ga = (-20, 50, 15, -55, 80)[(n_ * 2 + j) % 5]
            if w < .30: b5 = hu('nhat', 'mua_dao'); b5 = co(b5[(0, 1, 1, 0, 5, 6, 7, 8, 8)[min(8, int(w * 30))]], .62).rotate(ga, resample=0, expand=True); vat.append((y + 14, lambda b5=b5, x=x, y=y: giua(P, b5, x, y - 34)))
            if w < .22 and (n_ + j) % 4 == 0: b6 = co(L('no')[min(8, int(w * 38))], .5).rotate(ga + 30, resample=0, expand=True); vat.append((y + 12, lambda b6=b6, x=x, y=y: giua(P, b6, x, y - 34)))
            if w < .05 and not RUNG[h]: RUNG[h] = 2.5
        if len(tn) > 1 and mo > .05:
            w = min(1, (t - tn[1]) / .15) * (1 - em((t - t2 - .8) / .5)) * mo
            if w > .03:
                for i, (ox_, oy_, z) in enumerate(((-7, -26, .42), (6, -2, .5))): fl = co(L('chay')[(0, 1, 0, 8)[int(t * 12 + i * 2 + j) % 4]], z); vat.append((y + 1 + i * .01, lambda fl=fl, x=x, y=y, lac=lac, ox_=ox_, oy_=oy_ * (.2 if t > t2 + .3 else 1), z=z, w=w: dan(P, fl, x + lac + ox_ - fl.width, y + oy_ - 2 * 71 * z + 4, w)))
    for _, ve_ in sorted(vat, key=lambda z: z[0]): ve_()


CHIEU = {'1': ('kn1_xich_lua', 'Xích Lửa', xich_lua), '2': ('kn2_mua_dao', 'Múa Hoa Đao', mua_dao), '3': ('kn3_dot_mau', 'Đốt Máu', dot_mau), '4': ('kn4_rong_thuc', 'Rồng Thức Giấc', rong_thuc), '5': ('kn5_thiet_ky', 'Thiết Kỵ Lửa', thiet_ky)}
NHIP5 = {h: [.05] + [.04] * 8 + [.085] * 8 + [.05, .05, .06] + [.045] * 3 + [.045] * 7 + [T_XUONG + .24 - 1.345 - .045 * 7] + [.046] * 8 + [.1, .45] for h in HU}
NHIP4 = {h: [.05] + [.05] * 4 + [.048] * 10 + [.05, .045, .045, .045, .06] + [.05, .05, .05, .05, .05] + [.1] * 4 + [.05, .05, .05, .05, .05] + [.14] * 4 + [.07] * 3 + [.1] + [.05, .045, .045, .045, .05] + [.05] * 16 + [.06] * 6 + [.1, .4] for h in HU}
NHIP3 = {h: [.05] + [.055] * 6 + [.075] * 8 + [.05, .05, .045, .05, .055, .055] + [.055] * 12 + [.05] * 5 + [.065] * 6 + [.05, .05, .05, .05, .07] + [.035, .035, .035, .045, .05] + [.04, .035, .035, .045, .05] + [.04] * 4 + [.04, .035, .035, .04, .05] + [.065] * 4 + [.055] * 5 + [.07] * 12 + [.07] * 7 + [.1, .4] for h in HU}
NHIP2 = {h: [.05] + [.042] * 5 + [.045] * 11 + [.04] * 3 + [.036] * 8 + [.045] * 5 + [.05] * 12 + [.04] * 5 + [.031] * 16 + [.03, .03, .04, .05, .06] + [.07] * 10 + [.06] * 5 + [.1, .4] for h in HU}
NHIP1 = {h: [.06, .05, .05, .05, .05, .05, .04, .04, .04, .06] + [.036] * 16 + [.042] * 6 + [.04] * 16 + [.034] * 16 + [.05, .04, .04, .04, .045, .05] + [.045] * 5 + [.06, .05, .045, .04, .035, .03, .06, .06, .06, .06, .07, .07, .08] + [.065] * 6 + [.05] * 9 + [.45] for h in HU}
KH = {'1': ([('east', 760, 190, 360, 'ngang'), ('south', 600, 300, 270, 'xuống'), ('north', 600, 300, 400, 'lên')], 560)}
KH['2'] = ([('east', 620, 190, 290, 'ngang'), ('south', 560, 280, 190, 'xuống'), ('north', 560, 280, 330, 'lên')], 470)
KH['3'] = ([('east', 960, 230, 330, 'ngang'), ('south', 560, 280, 250, 'xuống'), ('north', 560, 280, 400, 'lên')], 540)
DUOI = {'1': .1, '2': .1, '3': .1, '4': .1, '5': .1}
KH['4'] = ([('east', 1340, 190, 540, 'ngang'), ('south', 800, 300, 270, 'xuống'), ('north', 800, 500, 850, 'lên')], 1060)

KH['5'] = ([('east', 1360, 590, 480, 'ngang'), ('south', 620, 270, 480, 'xuống'), ('north', 620, 270, 690, 'lên')], 960)

def nap(so):
    don = CHIEU[so][0]; B.clear(); NH = globals()['NHIP' + so]
    for h in HU: f = doc(f'gen_ai/don_moi/hoa_dai_dao/{don}/lan30/{h}/*.png'); f = f + [f[-1]]; gg = NH[h]; assert len(gg) == len(f), (h, len(gg), len(f)); B[h] = (f, gg, [sum(gg[:i]) for i in range(len(gg))])
    return int((max(sum(b[1]) for b in B.values()) + DUOI[so]) / DT)


def khung(a):      # một khung GIF
    so, k = a; _, ten, ve = CHIEU[so]; O, cao = KH[so]
    if not B: nap(so)
    W = Image.new('RGBA', (sum(o[1] for o in O), cao), (64, 78, 60, 255)); ox = 0
    for h, rg, X, Y, chu in O:
        P = Image.new('RGBA', (rg, cao)); ve(P, h, X, Y, k * DT); r = RUNG.get(h, 0); P = ImageChops.offset(P, round(r * (-1) ** k), round(r * .6 * (-1) ** (k // 2))) if r else P; W.alpha_composite(P, (ox, 0)); ImageDraw.Draw(W).text((ox + 12, 8), f'{ten} (đao nam), {chu}', font=F, fill='white'); ox += rg
    return W.convert('RGB')


if __name__ == '__main__':      # 1 (dựng GIF) | 1 soi 10,20,30 ảnh.png (chỉ dựng vài khung để soi)
    from concurrent.futures import ProcessPoolExecutor
    so = sys.argv[1]; n = nap(so); I = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else range(n); print(n, n * DT)
    with ProcessPoolExecutor(6) as ex: A = list(ex.map(khung, [(so, min(k, n - 1)) for k in I], chunksize=4))
    if len(sys.argv) > 3:
        r = 1200 / A[0].width; hh = round(A[0].height * r); V = Image.new('RGB', (2400, (len(I) + 1) // 2 * hh))
        for j, a in enumerate(A): V.paste(a.resize((1200, hh)), (j % 2 * 1200, j // 2 * hh))
        V.save(sys.argv[4])
    else:
        P = [a.quantize(230, dither=0) for a in A]
        for e, ms in (('', 30), ('_cham', 90)): P[0].save(f'gen_ai/tong_hop/dao_nam_chieu{so}{e}.gif', save_all=True, append_images=P[1:], duration=ms, loop=0)
