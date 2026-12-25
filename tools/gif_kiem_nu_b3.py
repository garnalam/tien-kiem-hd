"""Kiếm nữ Yến Sương, 5 chiêu làm lại, hướng ngang (bảng phác user duyệt 25/12, chiêu 2 = 2A Ngũ Hoàn, chiêu 3 = 3C Thoái Bộ Liên Trảm).
NHAN=10 python tools/gif_kiem_nu_b3.py <1..5> [khung,khung ảnh soi]      người: tools/don_kiem_nu.py; hiệu ứng: gen_ai/ket_qua/kim/lam_lai/kiem_nu/gen_sang.py"""
import os, sys, math, json; sys.path.insert(0, 'tools')
import gif_kiem_nam_b3 as b3
from gif_kiem_nam_b3 import *
from gif_kiem_nam_moi import _P, _m, _bong, _nhuom, _khung_dt, _dau
from chieu_kiem_nu_moi import the
GN = 'gen_ai/don_moi/kim_kiem/moi/'; VN = 'gen_ai/ket_qua/kim/lam_lai/kiem_nu/vet/'; FX, FY = 120, 196; X0, Y0 = 625, 552; P_ = lambda: _P[0]
CLIP = {'ve': 'd_vong_ve_1', 'vo': 'd_vong_vo_1', 'luoi': 'd_luoi_song_1', 'tan': 'd_dai_tan_1', 'vao': 'd_lua1_vao_2', 'xoay': 'd_lua1_xoay_2', 'bung': 'd_lua2_bung_2', 'moc': 'd_nu_moc_1', 'no': 'd_nu_no_2', 'nota': 'd_no_tan_2', 'mo': 'd_en_mo_4', 'bay': 'd_en_bay_4'}


# ---- người và kiếm
def nguoi(c, k):
    if ('n', c, k) not in _m:
        if c[0] == 'l': a = Image.open(f'{GN}{c}/sach/{k:02d}.png').convert('RGBA')
        elif c[0] == 'k': a = np.array(Image.open(f'{GN}{c}/east_1/{k:02d}.png').convert('RGBA')); L, n = nd.label(a[..., 3] > 0, np.ones((3, 3))); z = np.bincount(L.ravel(), minlength=n + 1); z[0] = 0; a[L != z.argmax()] = 0; a = Image.fromarray(a)
        else: a = the(f'{c}/{k}')
        _m[('n', c, k)] = a
    return _m[('n', c, k)]
def kiem(c, k):
    if ('kk', c) not in _m: _m[('kk', c)] = json.load(open(f'{GN}{c}/sach/kiem.json'))
    q = _m[('kk', c)][k]; return q[0], q[1], q[3]
_lk0 = b3.lua_kiem
def lua_nu():      # vệt của kiếm nữ: mép trắng nóng, vàng nhạt, chìm dần vào tím (nhuộm lại vệt AI vẽ của kiếm nam)
    if 'ln' not in _m:
        a = _lk0(); l = nd.gaussian_filter(a.mean(-1), (.7, 9)); l = l / l.max(1, keepdims=True).clip(40); v = np.arange(a.shape[0])[:, None] / (a.shape[0] - 1); u = np.arange(a.shape[1])[None] / (a.shape[1] - 1); so = .5 + .5 * np.sin(v * 46 + 5 * np.sin(u * 3)); l = np.clip(1.06 - 1.35 * v ** .72 + .16 * (l - .6) + .15 * (so - .5) * np.minimum(1, v * 5), 0, 1); _m['ln'] = np.stack([np.interp(l, [0, .12, .34, .56, .76, .93, 1], q) for q in ([0, 44, 112, 196, 252, 255, 255], [0, 20, 66, 150, 208, 244, 255], [0, 92, 190, 226, 158, 222, 255])], -1)
    return _m['ln']
b3.lua_kiem = lua_nu


# ---- hiệu ứng AI vẽ
def sang(p):      # ảnh nền đen -> mảng sáng
    if ('a', p) not in _m: a = np.array(Image.open(VN + p).convert('RGB')).astype(float); a[a.max(-1) < 34] = 0; _m[('a', p)] = a
    return _m[('a', p)]
def clip(ten, k): return sang(f'{CLIP[ten]}/{min(20, max(0, int(k))):02d}.png')
def dac(ten, k=None, nguong=46):      # hình đặc có viền: chỗ đen thành trong suốt; bỏ màu cam đỏ lạc tông
    if ('dac', ten, k) not in _m:
        a = sang(f'k_{ten}.png') if k is None else clip(ten, k); q = a.copy(); r, g, b = q[..., 0], q[..., 1], q[..., 2]; m = (r > 120) & (b < r * .42) & (g < r * .62)
        if ten in ('tan', 'dai', 'no', 'nota'): l = q.max(-1) / 255; q[m] = np.stack([235 * l + 20, 178 * l + 30, 120 * l + 50], -1)[m]
        if ten == 'tan' and k: l = q.max(-1) / 255; q = np.stack([np.interp(l, [0, .3, .6, .85, 1], v_) for v_ in ([20, 96, 206, 255, 255], [10, 54, 150, 222, 250], [60, 170, 214, 176, 236])], -1)
        _m[('dac', ten, k)] = Image.fromarray(np.dstack([q, np.clip((a.max(-1) - nguong) * 7, 0, 255)]).clip(0, 255).astype(np.uint8))
    return _m[('dac', ten, k)]
def mem_mep(im, r=34):      # con én bay ra khỏi khung hình gốc: tan dần, không bị cắt thẳng
    a = np.array(im); h, w = a.shape[:2]; yy, xx = np.mgrid[:h, :w]; a[..., 3] = a[..., 3] * np.clip(np.minimum(np.minimum(xx, w - 1 - xx), np.minimum(yy, h - 1 - yy)) / r, 0, 1); return Image.fromarray(a)
def mo_(s, mo): s = s.copy(); s.putalpha(s.split()[3].point(lambda v: int(v * max(0, min(1, mo))))); return s
def so_(im): q = np.array(im).astype(float); return q[..., :3] * (q[..., 3:] / 255)
def nua(im, truoc, x=128): a = np.array(im); a[:, x:] = 0 if truoc else a[:, x:]; a[:, :x] = a[:, :x] if truoc else 0; return Image.fromarray(a)
def vong_sang(t, pha=0., nong=0.):      # vòng vàng: vệt sáng chạy quanh vòng
    a = np.array(dac('vong')).astype(float); yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]; g = np.arctan2((yy - 86) / 63, (xx - 128) / 28); d = np.abs((g - t * 5 - pha + math.pi) % (2 * math.pi) - math.pi); w = np.exp(-(d / .42) ** 2)[..., None] * .75 + nong; a[..., :3] = a[..., :3] * (1 - np.clip(w, 0, 1) * .8) + np.array([255, 246, 222]) * np.clip(w, 0, 1) * .8; return Image.fromarray(a.clip(0, 255).astype(np.uint8))
def manh_vong(ds, w, x, y, lon=1.):      # vòng vỡ: chính vòng vàng tách thành các cung bay xoay ra
    if not 0 <= w < .62: return
    a = np.array(dac('vong')); yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]; g = np.arctan2((yy - 86) / 63, (xx - 128) / 28); n = 5; rg = np.random.default_rng(int(x) + 7); G = rg.uniform(-.38, .38, n); V = rg.uniform(.7, 1.3, n); Q = rg.uniform(60, 230, n) * rg.choice([-1, 1], n)
    for i in range(n):
        g0 = -math.pi + 2 * math.pi * i / n; m = (g >= g0) & (g < g0 + 2 * math.pi / n); b = a.copy(); b[~m] = 0; gi = g0 + math.pi / n; go = gi + G[i]; cx, cy = 128 + 26 * math.cos(gi), 86 + 60 * math.sin(gi); c = Image.fromarray(b).crop((round(cx) - 48, round(cy) - 48, round(cx) + 48, round(cy) + 48)); q = 1 - (1 - w / .62) ** 2.4; c = c.rotate(Q[i] * q, Image.NEAREST); v = 74 * lon * V[i]; px, py = x + 2 * (cx - 128) + math.cos(go) * 2 * v * q, y + 2 * (cy - 86) + math.sin(go) * 1.5 * v * q + 90 * w * w
        ds.append(lambda c=c, px=px, py=py: giua(P_(), c, px, py, 1 - em((w - .34) / .26)))
def bang_theo(D, x_, y_, day=11, dam=1.):      # dải sáng theo đường bay: D = [(x, y)] từ đuôi tới đầu, tọa độ màn; trả (mảng, x, y)
    T = lua_nu(); D = np.array(D, float); x0, y0 = D.min(0) - 30; x1, y1 = D.max(0) + 30; o = np.zeros((int((y1 - y0) / 2) + 2, int((x1 - x0) / 2) + 2, 3)); s = np.r_[0, np.cumsum(np.hypot(*np.diff(D, axis=0).T))]
    if s[-1] < 6: return None
    u = np.linspace(0, 1, int(s[-1] / 1.2) + 2); X, Y = np.interp(u * s[-1], s, D[:, 0]), np.interp(u * s[-1], s, D[:, 1]); gx, gy = np.gradient(X), np.gradient(Y); l = np.hypot(gx, gy) + 1e-6; nx, ny = -gy / l, gx / l
    for v in np.linspace(-1, 1, day * 4 + 1):
        be = day * np.minimum(1, u / .75) ** .8 * np.minimum(1, (1 - u) / .06 + .3); px = ((X + nx * v * be * 2 - x0) / 2).astype(int).clip(0, o.shape[1] - 1); py = ((Y + ny * v * be * 2 - y0) / 2).astype(int).clip(0, o.shape[0] - 1); o[py, px] = np.maximum(o[py, px], T[min(55, int(abs(v + .25) / 1.25 * 44)), (30 + u * 165).astype(int)] * dam)
    return o, x0, y0


# ---- bài: (đoạn, khung, giây, {x mét, y điểm lên cao, tên}); chém: (tên đầu, tên cuối, chiều, dẹt, dày, dài); trúng: (tên, kiểu, khựng, lớn, cao)
def B(c, *v): return [(c, q[0], q[1], q[2] if len(q) > 2 else {}) for q in v]
SK = {
 1: dict(bai=B('l1', (0, .06, {'x': -5.9}), (1, .05), (2, .05), (3, .035, {'t': 'a0'}), (4, .035), (5, .035), (6, .05, {'t': 'a1', 'x': -5.5}), (8, .07), (10, .07, {'x': -5.6})) + B('l2', (1, .05), (2, .04, {'x': -5.3}), (3, .04), (4, .035, {'x': -4.2, 't': 'bay'}), (5, .035), (6, .035), (7, .035), (8, .035), (9, .04, {'x': -.55, 't': 'dam'}), (10, .05))
      + B('l3', (1, .035, {'x': -.1, 't': 'b0', 'y': 0}), (2, .035), (3, .035, {'t': 'b1', 'x': .25}), (4, .04), (5, .05, {'y': 44}), (7, .05, {'x': .45}), (9, .05)) + B('l9', (0, .045, {'t': 'c0', 'y': 72}), (1, .035), (2, .035, {'t': 'c1', 'x': .8}), (3, .035), (4, .04), (6, .05, {'y': 66}), (8, .05)) + B('l10', (1, .04, {'t': 'd0'}), (2, .035, {'x': .9}), (3, .04, {'t': 'd1', 'y': 70}), (5, .05)) + B('l25', (4, .05, {'x': .3, 'y': 120}), (5, .05), (6, .05, {'y': 150}), (7, .05, {'x': .1, 't': 'len'}), (8, .05), (9, .05, {'y': 164}), (10, .05, {'x': 0, 'y': 162}))
      + B('l23', (0, .05, {'t': 'e0', 'y': 160}), (1, .04), (2, .04, {'t': 'e1'}), (3, .035), (4, .035, {'x': 1.1, 'y': 60}), (5, .035, {'x': 1.65, 'y': 6, 't': 'cham'})) + B('l5', (1, .04, {'y': 0, 'x': 2.1}), (2, .04), (3, .04, {'x': 3.2}), (4, .04, {'t': 'f0'}), (5, .04, {'x': 4.2}), (6, .05, {'t': 'f1'}), (7, .07, {'x': 5.0}), *[(k, .07) for k in range(8, 19)]) + [('l5', 19, .1, {'x': 5.1})],
      chem=[('a0', 'a1', 1, .5, .55, 1.05), ('b0', 'b1', -1, 1, .8, 1.3), ('c0', 'c1', 1, 1, .8, 1.35), ('d0', 'd1', 1, .5, .8, 1.35), ('e0', 'e1', 1, 1, .9, 1.7), ('f0', 'f1', 1, .4, .7, 1.25)], dam=[('dam', 1.5)],
      trung=[('dam', 'nhe', .06, 0, 82), ('b1', 'hat', .08, 1, 70), ('c1', 'tren', .07, 0, 50), ('d1', 'tren', .08, 0, 50), ('cham', 'dap', .15, 1, 46)],
      doi=[(0, 3.6, 0), ('dam', 1.35, 0), ('b1', 2.0, 0), ('b1+.16', 2.35, 92), ('c1', 2.7, 96), ('d1', 2.9, 104), ('len', 3.0, 96), ('cham-.04', 2.75, 62), ('cham+.1', 2.5, 0), ('cham+.26', 1.9, 34), ('cham+.42', 1.5, 0)]),
 2: dict(bai=B('l1', (0, .05, {'x': -6.1}), (1, .045), (2, .045), (3, .035, {'t': 'a0'}), (4, .035), (5, .035), (6, .045, {'t': 'a1', 'x': -5.6}), (8, .05)) + B('l8', (1, .045, {'t': 'b0'}), (2, .035), (3, .035, {'x': -5.1}), (4, .035, {'t': 'b1'}), (5, .04), (7, .045), (9, .045, {'x': -4.6})) + B('l9', (1, .045, {'t': 'c0'}), (2, .035, {'x': -3.4, 't': 'c1'}), (3, .035), (4, .035), (6, .045), (8, .045, {'x': -3.1})) + B('l10', (1, .04, {'t': 'd0'}), (2, .035, {'x': -1.8}), (3, .04, {'t': 'd1'}), (5, .045), (7, .045, {'x': -1.25}))
      + B('l11', (1, .04, {'t': 'e0'}), (2, .04, {'x': -.75}), (3, .035), (4, .04, {'t': 'e1', 'x': .1}), (5, .045), (6, .05), (8, .05, {'x': .25})) + B('l7', (1, .035), (2, .04, {'t': 'f0', 'x': .2}), (3, .035), (4, .035, {'x': -.55}), (5, .035, {'t': 'f1', 'x': -1.7}), (6, .035), (7, .04, {'x': -4.6}), (8, .05), (9, .05, {'x': -5.7})) + B('l1', *[(k, .06) for k in range(10, 13)], (13, .06, {'t': 'ngam'}), (14, .06), (15, .06), (16, .06, {'x': -5.85}))
      + B('l2', (1, .045), (2, .04, {'x': -5.6}), (3, .035, {'t': 'bay'}), *[(k, .03) for k in range(4, 13)], (13, .03, {'x': 4.6, 't': 'den'})) + B('l6', (1, .05), (2, .05, {'t': 'chan', 'x': 5.2}), (3, .05), (4, .06), (5, .06, {'x': 5.5}), *[(k, .065) for k in range(6, 21)]) + [('l6', 20, .1, {'x': 5.55})],
      chem=[('a0', 'a1', 1, .5, .55, 1.05), ('b0', 'b1', -1, 1, .8, 1.3), ('c0', 'c1', 1, 1, .8, 1.3), ('d0', 'd1', 1, .5, .8, 1.3), ('e0', 'e1', -1, .5, .85, 1.45), ('f0', 'f1', 1, .4, .8, 1.4)], dam=[],
      trung=[('d1', 'nhe', .05, 0, 78), ('e1', 'nhe', .08, 1, 60), ('f1', 'nhe', .05, 0, 70), ('xuyen', 'nhe', .07, 1, 86), ('no', 'nga', .12, 1, 80)],
      doi=[(0, 4.6, 0), ('d1', .75, 0), ('d1+.12', 1.0, 0), ('e1', 1.8, 0), ('e1+.12', 2.15, 0), ('f1', 2.3, 0), ('f1+.12', 2.6, 0), ('xuyen', 2.65, 0), ('no', 2.6, 0), ('no+.2', 2.2, 96), ('no+.46', 1.5, 0), ('no+.54', 1.35, 12), ('no+.62', 1.3, 0)]),
 3: dict(bai=B('2', (0, .05, {'x': .1})) + B('l12', (0, .06), (1, .05, {'t': 'a0', 'y': 0}), (2, .04, {'x': -.2}), (3, .04, {'t': 'a1', 'y': 26}), (4, .045, {'x': -1.0}), (6, .045, {'y': 30}), (8, .045)) + B('l13', (1, .045, {'x': -1.7, 'y': 20}), (2, .045), (3, .04, {'t': 'b0'}), (4, .035, {'x': -2.2, 'y': 8}), (5, .04, {'t': 'b1'}), (6, .045, {'y': 0}), (8, .05, {'x': -2.7}), (10, .05)) + B('l14', (1, .045, {'x': -2.8, 'y': 0}), (2, .045), (3, .045, {'y': 14}), (4, .045, {'x': -3.5}), (5, .045, {'y': 26}), (7, .05, {'x': -4.0}))
      + B('l15', (2, .045, {'y': 24}), (4, .045, {'t': 'c0'}), (6, .04, {'t': 'c1', 'y': 0, 'x': -4.3}), (7, .04), (8, .05), (10, .06, {'x': -4.5}), (12, .06)) + B('l7', (1, .045), (2, .04, {'t': 'd0'}), (3, .04), (4, .04), (5, .045, {'x': -5.0, 't': 'd1'}), (6, .05, {'t': 'hut'}), (7, .05), (8, .05), (10, .055), (12, .055), (14, .055, {'x': -5.2}), (16, .06))
      + B('l16', (1, .045, {'t': 'e0'}), (2, .04, {'x': -4.2}), (3, .035, {'x': -3.3}), (4, .035, {'t': 'e1', 'x': -2.95}), (5, .045), *[(k, .06) for k in range(6, 21)]) + [('l16', 20, .1, {'x': -2.4})],
      chem=[('a0', 'a1', 1, 1, .7, 1.2), ('b0', 'b1', 1, 1, .8, 1.3), ('c0', 'c1', 1, 1, .85, 1.35), ('d0', 'd1', 1, .4, .6, 1.1), ('e0', 'e1', -1, 1, .6, 1.3)], dam=[],
      trung=[('v1', 'nhe', .06, 0, 84), ('v2', 'nhe', .06, 0, 84), ('v3', 'nhe', .08, 1, 72), ('e1', 'nga', .18, 1, 80)],
      doi=[(0, 3.4, 0), ('v1', 1.45, 0), ('v1+.13', 1.85, 0), ('v2', -.35, 0), ('v2+.13', .05, 0), ('v3', -1.95, 0), ('v3+.14', -1.5, 0), ('e1', -.4, 0), ('e1+.22', 1.5, 104), ('e1+.5', 2.9, 0), ('e1+.59', 3.2, 14), ('e1+.67', 3.4, 0)])}
SK[4] = dict(bai=B('4', (0, .05, {'x': -4.4}), (1, .05), (0, .04), (1, .04), (2, .05, {'t': 'nem', 'x': -4.2}), (3, .05), (4, .045), (5, .045), (6, .05), (7, .06, {'x': -4.0}), (8, .06)) + B('k1', (1, .05), (2, .05), (3, .05), *[(k, .05) for k in (11, 13, 15, 17, 19)]) + B('k2', (1, .05, {'x': -3.7, 'h': 0, 't': 'chay'}), (3, .05), (5, .05), (6, .05), (7, .05), (8, .05, {'h': 34}), (9, .05), (10, .05, {'x': .9, 'h': 40}), (11, .05, {'lat': 1}), (12, .05), (13, .05), (14, .05, {'h': 26}), (15, .05), (16, .05, {'x': 4.1, 'h': 0}))
      + B('k3', (1, .045), (3, .045), (5, .045), (6, .045, {'t': 'goi', 'x': 4.4}), (7, .05), (9, .05), (12, .05)) + B('l18', (1, .05, {'t': 'bat'}), (2, .04, {'t': 'a0'}), (3, .04, {'t': 'a1'}), (4, .05), (5, .055), (7, .055), (9, .055), (11, .055, {'x': 4.5})) + B('l11', (1, .045), (2, .04, {'t': 'b0', 'x': 4.1}), (3, .035), (4, .04, {'t': 'b1', 'x': 3.45}), (5, .05), *[(k, .06) for k in range(6, 21)]) + [('l11', 20, .1, {'x': 3.35})],
      chem=[('a0', 'a1', -1, .55, .5, 1.05), ('b0', 'b1', -1, .5, .6, 1.4)], dam=[], y0=548,
      trung=[('q1', 'nhe', .05, 0, 84), ('q2', 'nhe', .05, 0, 62), ('q3', 'nhe', .05, 0, 90), ('q4', 'nhe', .05, 0, 70), ('b1', 'nga', .17, 1, 78)],
      doi=[(0, 4.2, 0), ('q1', 1.0, 0), ('q2', 1.1, 0), ('q3', .95, 0), ('q4', 1.05, 0), ('bat', 1.0, 0), ('b1', 1.15, 0), ('b1+.22', -1.2, 100), ('b1+.5', -3.0, 0), ('b1+.59', -3.3, 14), ('b1+.67', -3.5, 0)])
SK[5] = dict(bai=B('5', (0, .05, {'x': -4.4}), (1, .05), (2, .05), (3, .06, {'t': 'moc'}), (4, .06), (5, .06), (6, .06), (5, .06), (4, .06), (3, .06), (5, .06), (6, .05)) + B('l22', (1, .06, {'x': -4.4, 'y': 0, 't': 'nhun'}), (2, .04, {'y': 40}), (3, .04), (5, .04, {'x': -3.2, 'y': 130}), (7, .04), (9, .04, {'x': -2.2, 'y': 178}))
      + B('l23', (0, .04, {'t': 'a0'}), (1, .04), (2, .04, {'t': 'a1', 'x': -.1, 'y': 150}), (3, .04), (4, .04, {'x': 1.8}), (6, .04)) + B('l24', (0, .035), (2, .04, {'t': 'cham1', 'x': 3.3, 'y': 142}), (3, .04), (4, .04, {'x': 3.7, 'y': 158}), (5, .04, {'lat': 1})) + B('l25', (2, .04), (4, .04, {'y': 196, 'x': 3.5}), (5, .04), (7, .04, {'y': 200}))
      + B('l23', (0, .04, {'t': 'b0', 'x': 2.6}), (1, .04), (2, .04, {'t': 'b1', 'x': .5, 'y': 156}), (3, .04), (4, .04, {'x': -1.2}), (6, .04)) + B('l24', (0, .035), (2, .04, {'t': 'cham2', 'x': -2.7, 'y': 142}), (3, .04), (4, .04, {'x': -3.1, 'y': 158}), (5, .04, {'lat': 0})) + B('l25', (2, .04), (4, .04, {'y': 196, 'x': -2.9}), (5, .04), (7, .04, {'y': 204}), (8, .04))
      + B('l23', (0, .05, {'t': 'c0', 'x': -2.0, 'y': 204}), (1, .04), (2, .04, {'t': 'c1', 'x': .2, 'y': 150}), (3, .04), (4, .04, {'x': 2.0}), (6, .04)) + B('l5', (0, .035, {'y': 90, 'x': 3.2}), (1, .04), (2, .04, {'y': 0, 'x': 4.2}), (3, .04), (4, .04, {'t': 'd0'}), (5, .04, {'x': 4.9}), (6, .05, {'t': 'd1'}), (7, .06), (8, .06, {'x': 5.3}), (9, .06), (10, .06, {'t': 'nophat'}), *[(k, .065) for k in range(11, 21)], *[(k, .065) for k in range(12, 18)]) + [('l5', 18, .1, {'x': 5.4})],
      chem=[('a0', 'a1', 1, 1, .7, 1.5), ('b0', 'b1', 1, 1, .7, 1.5), ('c0', 'c1', 1, 1, .8, 1.7), ('d0', 'd1', 1, .4, .5, 1.1)], dam=[], y0=570,
      trung=[('m1', 'nhe', .05, 0, 84), ('hoa', 'hat', .1, 1, 40), ('a1', 'tren', .07, 0, 50), ('b1', 'tren', .07, 0, 50), ('c1', 'tren', .1, 1, 50), ('nophat', 'nga', .2, 1, 60)],
      doi=[(0, 4.4, 0), ('m1', .55, 0), ('hoa', .5, 0), ('hoa+.2', .5, 104), ('a1', .65, 104), ('b1', .35, 108), ('c1', .55, 112), ('nophat', .5, 78), ('nophat+.2', -.8, 120), ('nophat+.5', -2.4, 0), ('nophat+.59', -2.7, 14), ('nophat+.67', -2.9, 0)])
MOC = {4: {'q1': ('nem', .4), 'q2': ('nem', .72), 'q3': ('nem', 1.04), 'q4': ('nem', 1.36)}, 5: {'m1': ('moc', .36), 'hoa': ('nhun', .06)}, 2: {'xuyen': ('bay', .19), 'no': ('chan', .22)}, 3: {'v1': ('a1', .16), 'v2': ('v1', .5), 'v3': ('v2', .52)}}      # mốc tính thêm


class Bai:
    def __init__(z, so):
        z.so = so; z.__dict__.update(SK[so]); z.S = S = np.r_[0, np.cumsum([b[2] for b in z.bai])]; z.M = {b[3]['t']: S[i] for i, b in enumerate(z.bai) if 't' in b[3]}; z.I = {b[3]['t']: i for i, b in enumerate(z.bai) if 't' in b[3]}
        for k, (g, th) in MOC.get(so, {}).items(): z.M[k] = z.M[g] + th
        duong = lambda n, d: PchipInterpolator(*zip(*([(S[i], b[3][n]) for i, b in enumerate(z.bai) if n in b[3]] + [(97, [b[3][n] for b in z.bai if n in b[3]][-1]), (98, [b[3][n] for b in z.bai if n in b[3]][-1])]))) if any(n in b[3] for b in z.bai) else (lambda v: d)
        z.X, z.Y = duong('x', 0), duong('y', 0); z.Y0_ = min([S[i] for i, b in enumerate(z.bai) if 'y' in b[3]] or [0]); z.H = [(z.g(t), k, p, l, cao) for t, k, p, l, cao in z.trung]; z.T = [h[0] for h in z.H]; z.PA = [(h[0], h[2]) for h in z.H]; z.het = S[-1] + sum(p for _, p in z.PA)
        d = [(z.g(t), x, y) for t, x, y in z.doi]; d += [(97, *d[-1][1:]), (98, *d[-1][1:])]; z.y0 = z.__dict__.get('y0', 552); z.HH = duong('h', 0); z.LAT = [(S[i], b[3]['lat']) for i, b in enumerate(z.bai) if 'lat' in b[3]]; z.DX, z.DY = (PchipInterpolator([v[0] for v in d], [v[j] for v in d]) for j in (1, 2))
    def g(z, t):
        if not isinstance(t, str): return t
        for s in '+-':
            if s in t: a, b = t.split(s); return z.M[a] + float(s + b)
        return z.M[t]
    def that(z, u): return u + sum(p for th, p in z.PA if th < u - 1e-6)
    def w(z, t, m): return t - z.that(z.g(m) - 1e-5)      # giây đã qua (giờ thật) kể từ mốc m
    def lat(z, u): return ([0] + [v for t0, v in z.LAT if u >= t0])[-1]
    def cho(z, u): return X0 + float(z.X(u)) * MX, z.y0 + (max(0, float(z.HH(u))) if z.so == 4 and u > z.M['chay'] else 0) - (max(0, float(z.Y(u))) if u > z.Y0_ else 0)
    def dcho(z, u): return X0 + float(z.DX(u)) * MX, max(0, float(z.DY(u))) + (7 * math.sin((u - z.M['hoa']) * 7) * em((u - z.M['hoa'] - .1) / .3) * em((z.M['nophat'] - u) / .2) if z.so == 5 else 0)
def doi_thu(z, tau, hh='west'):
    j = max([i for i, v in enumerate(z.T) if tau >= v], default=-1); nx = z.T[j + 1] - tau if j + 1 < len(z.T) else 99; danh = lambda: _khung_dt('j1', max(0, min(4, int(4 - nx / .055))), hh) if nx < .27 else (_khung_dt('j1', [0, 1, 2, 3, 2, 1][int(tau * 14) % 6], hh) if z.so == 4 and tau > z.M['q1'] or z.so == 5 and tau > z.M['moc'] + .3 else _khung_dt('chay', int(tau * 26), hh))
    if j < 0: return danh()
    w, k = tau - z.T[j], z.H[j][1]
    if k == 'hat': return _dau('nga2', 3 if w < .06 else 4 if w < .3 else 5, hh)
    if k == 'tren': return _dau('nga2', [4, 3, 4, 5][min(3, int(w / .05))] if j % 2 else [3, 4, 4, 5][min(3, int(w / .05))], hh)
    if k in ('nga', 'dap'): return _dau('nga2', [3, 4, 5, 6, 7, 8, 9][min(6, int(w / .075))], hh)
    if k == 'khuyu' and w < .26: return _dau('nga2', 6 if w < .07 else 8 if w < .14 else 7, hh)
    if k == 'khuyu': return danh()
    n = len(rn.TRUNG); return _dau('trung2', rn.TRUNG[min(n - 1, int(w / .03))], hh) if w < .03 * n else danh()


def canh(so, k):      # một nhịp: các lớp theo thứ tự vẽ ('hinh', [hàm vẽ]) / ('sang', [mảng sáng]) + chỗ người, đối thủ, độ tối, độ rung (khung vẽ ra ảnh, tools/ghep_kiem_nu.py ghi vào game)
    global Y0
    z = _m.get(('z', so)) or _m.setdefault(('z', so), Bai(so)); t = k * DT; Y0 = z.y0; tau, dung = rn._warp(t, z.PA); S = z.S; la = z.lat(tau); i = min(len(z.bai) - 1, int(np.searchsorted(S, tau, 'right')) - 1); c, f = z.bai[i][:2]; im = nguoi(c, f); x, yh = z.cho(tau); ox, oc = z.dcho(tau); r_ = 3 * (-1) ** k if dung else 0; rung = 0; im = im.transpose(Image.FLIP_LEFT_RIGHT) if la else im; hero = lambda: dan(P_(), im, x - 2 * (256 - FX if la else FX), yh - 2 * FY)
    d, q = doi_thu(z, tau, 'east' if so == 4 and la else 'west'); d = d.copy(); w = lambda m: z.w(t, m); wC = t - z.that(z.T[-1] - 1e-5)
    toi = (.36 * em(tau / .3) + .26 * em((tau - z.T[-1] + .6) / .4)) * (1 - em((wC - .3) / .5)); tam = (x * .45 + ox * .55, Y0 - 80)
    quang, nen, sau, giu, mat, truoc, tren = [], [], [], [], [], [], []      # quầng, hình đặc phía sau, sáng sau lưng, (đối thủ), hình đặc trước mặt, sáng trước, tia
    H = globals()[f'hinh{so}'](z, t, tau, w, x, yh, ox, oc, dict(quang=quang, nen=nen, sau=sau, mat=mat, truoc=truoc, tren=tren, giu=giu))
    if H: rung = H
    # ---- vệt chém theo lưỡi, đầu vệt đi cùng lưỡi kiếm
    for m, (t0, t1, ch, det, day, dai) in enumerate(z.chem):
        i0, i1 = z.I[t0], z.I[t1]; v = w(S[i0 + 1]) if i1 > i0 + 1 else w(S[i1]); qua = max(.03, S[i1] - S[i0 + 1] + .03); cuoi = m == len(z.chem) - 1; dd = em((v - qua - (.05 if cuoi else .02)) / (.26 if cuoi else .2)); ke = S[z.I[z.chem[m + 1][1]]] if m + 1 < len(z.chem) else 99
        if v < 0 or dd >= .97 or tau >= ke: continue
        n1, n2 = kiem(*z.bai[i0][:2]), kiem(*z.bai[i1][:2]); xa, ya = z.cho(min(tau, S[i1])); e, of = b3.vetb(n1, n2, ch, min(1, .4 + .6 * v / qua), dd * .96, det, day * (1 - .8 * dd), dai); lt = z.lat(S[i1]); e = e[:, ::-1] if lt else e; sau.append((e, xa - 2 * (e.shape[1] - 1 - FX - of if lt else FX + of), ya - 2 * (FY + of), 1.1 * (1 - em((dd - .45) / .4)), .55))
    for m, dai in z.dam:
        v = w(m)
        if 0 <= v < .28: e, of = b3.dam_sang(kiem(*z.bai[z.I[m]][:2]), v / .28, dai); xa, ya = z.cho(z.M[m]); truoc.append((e, xa - 2 * (FX + of), ya - 2 * (FY + of), 1.05, .5))
    for j, (t0, kieu, p, lon, hy_) in enumerate(z.H):
        v = t - z.that(t0 - 1e-5); hx, hc = z.dcho(t0); hy = Y0 - hy_ - hc; cuoi = j == len(z.H) - 1
        if 0 <= v < .055: d = _nhuom(d, (250, 236, 255), .22)
        if 0 <= v < .15: s = co(sao(lon), (.75 if lon else .5) * (.7 + .3 * min(1, v / .05))); tren.append(lambda s=s, hx=hx, hy=hy, v=v: giua(P_(), s, hx, hy, 1 - em((v - .06) / .09)))
        tia(tren, z.that(t0 - 1e-5), t, hx, hy, 60 if cuoi else 32 if lon else 18, 21 + j, 1.7 if cuoi else 1.3 if lon else 1., .55 if cuoi else .32)
        if v >= 0: rung = max(rung, (18 if cuoi else 10 if lon else 5) * math.exp(-v / (.1 if cuoi else .07)))
    dat = Y0 + (max(0, float(z.HH(tau))) if so == 4 and tau > z.M['chay'] else 0); cao = dat - yh; bong = [lambda: giua(P_(), _bong(im, .34 * (1 - .5 * min(1, cao / 150))), x + 2 * (128 - FX) * (-1 if la else 1), dat + 4), lambda: giua(P_(), _bong(d, .32 - .12 * min(1, oc / 90)), ox, Y0 + 5)]
    lop = [('bong', bong), ('sang', quang), ('hinh', nen), ('sang', sau), ('dich', [lambda: dan(P_(), d, ox + r_ - 2 * q[0], Y0 - oc - 2 * q[1])]), ('hinh', giu), ('nguoi', [hero]), ('hinh', mat), ('sang', truoc), ('hinh', tren)]
    return dict(lop=lop, toi=toi, tam=tam, rung=rung, nguoi=((c, f, bool(la)), im, x, yh, dat), dich=(ox + r_, Y0, oc, z, tau))
def khung(a):
    so, k = a; c = canh(so, k); return in_ra(c, k)
def in_ra(c, k):
    P = nen_map().copy(); C = np.array(P.crop(CAT).convert('RGB')).astype(float); yy, xx = np.mgrid[:H_, :W_]; gx, gy = c['tam'][0] - CAT[0], c['tam'][1] - CAT[1]; mk = np.exp(-(((xx - gx) / 370) ** 2 + ((yy - gy) / 210) ** 2) ** 1.6); C *= 1 - (c['toi'] * mk)[..., None] * (1 - np.array([.66, .6, .9]) * .35)
    for loai, ds in c['lop']:
        if not ds: continue
        if loai == 'sang':
            for v in ds: phu(C, *v)
            continue
        L_ = Image.new('RGBA', P.size); _P[0] = L_
        for g in ds: g()
        a_ = np.array(L_.crop(CAT)).astype(float); al = a_[..., 3:] / 255; C[:] = C.clip(0, 255) * (1 - al) + a_[..., :3] * al
    rung = c['rung']; A = Image.fromarray(C.clip(0, 255).astype(np.uint8)); ax, ay = round(rung * (-1) ** k), round(rung * .5 * (-1) ** (k // 2)); m = 24; return Image.fromarray(np.pad(np.array(A), ((m, m), (m, m), (0, 0)), mode='edge')[m - ay:m - ay + H_, m - ax:m - ax + W_]) if rung >= 1 else A      # rung màn: mép kéo dài, không cuộn hình sang mép kia


def duong_bay(z, tau, m0, m1, dai=.26, len_=48):      # các điểm người đã bay qua
    a, b = z.M[m0], z.M[m1]; u1 = min(tau, b); u0 = max(a, u1 - dai); return [(lambda v: (v[0], v[1] - len_))(z.cho(u)) for u in np.linspace(u0, u1, 26)]
# ---------------------------------------------------------------- 1. Kim Quang Nhất Thiểm: én liệng bốn nhát, bổ nhào cùng con én khổng lồ
def hinh1(z, t, tau, w, x, yh, ox, oc, L):
    r = 0; v = w('bay')
    if v >= 0 and w('dam') < .3:
        D = duong_bay(z, tau, 'bay', 'dam', .34, 96); e = bang_theo([(p[0], p[1] - 78 * (1 - q_ / 25) ** 2 + 16 * math.sin(q_ / 25 * 6.2)) for q_, p in enumerate(D)], 0, 0, 10); mo = 1 - em((w('dam') - .06) / .22)
        if e: L['sau'].append((e[0], e[1], e[2], 1.05 * mo, .7))
    v = w('len')
    if v >= 0:      # én xòe cánh sau lưng cô, bổ xuống cùng cô, chạm đất rồi vút lên
        ax, ay = x + 8, yh - 62; wc = w('cham')
        if tau < z.M['cham']: k = 9 + v / .038; k = min(20, k); im = dac('mo', int(k)); mo = em(v / .1); bx, by = ax - 2 * 140, ay - 2 * 116
        else: xc, yc = z.dcho(z.M['cham'] + .002)[0], Y0 - 62; k = [0, 1, 2, 3, 4, 11, 12, 13, 14, 15, 16, 17, 18, 19][min(13, int(wc / .045))]; im = mem_mep(dac('bay', k)) if wc > .1 else dac('en'); mo = 1 - em((wc - .4) / .2); bx, by = xc - 2 * 145, yc - 2 * 128 - 60 * em((wc - .2) / .4)
        if mo > .02:
            im = im if mo > .98 else mo_(im, mo); L['nen'].append(lambda: dan(P_(), im, bx, by)); L['quang'].append((so_(im) * np.array([.8, .7, 1]), bx, by, (.35 + .7 * (math.exp(-wc / .12) if wc >= 0 else 0)) * mo, 1.7))
    return r
# ---------------------------------------------------------------- 2. Ngũ Hoàn Kiếm Vũ: năm nhát vẽ năm vòng vàng, bay xuyên cả năm, vòng vỡ lần lượt
VONG = [('b0', -4.5), ('c0', -2.7), ('d0', -.9), ('e0', .9), ('f0', 2.7)]
def hinh2(z, t, tau, w, x, yh, ox, oc, L):
    r = 0; YV = Y0 - 96; wn = w('no')
    for j, (m, xm) in enumerate(VONG):
        v = w(m) - .03; xv = X0 + xm * MX; wv = wn - .055 * (j - 4) - (.0 if j == 4 else 0); y = YV + 2 * math.sin(t * 4 + j)
        if v < 0: continue
        if wv < 0:
            qua = tau >= z.M['bay'] and x > xv; tq = w('bay'); nong = .55 * em((tau - z.M['ngam'] + .1) / .25) * (.5 + .5 * math.sin(t * 22 - j * 1.1)) * (tau < z.M['bay'])
            if qua: u = next((u for u in np.linspace(z.M['bay'], z.M['den'], 60) if z.cho(u)[0] > xv), z.M['den']); nong = .95 * math.exp(-(t - z.that(u)) / .16) + .25
            if v < .15: im = dac('ve', (5, 6, 7, 8, 10)[min(4, int(v / .03))])
            else: im = vong_sang(t, j, max(nong, .9 * math.exp(-(v - .17) / .07)))
            L['nen'].append(lambda im=nua(im, 0), xv=xv, y=y: dan(P_(), im, xv - 256, y - 172)); L['mat'].append(lambda im=nua(im, 1), xv=xv, y=y: dan(P_(), im, xv - 256, y - 172)); L['quang'].append((so_(im) * np.array([1, .8, .7]), xv - 256, y - 172, .22 + .6 * nong, 1.4))
        else:
            manh_vong(L['nen'], wv, xv, y, 1.25 if j == 4 else 1.); r = max(r, 4 * math.exp(-wv / .06))
            if wv < .1: L['quang'].append((so_(vong_sang(t, j, 1.)), xv - 256, y - 172, 1.3 * (1 - wv / .1), 2.6))
    v = w('bay')
    if v >= 0 and wn < .34:      # đường kiếm xuyên năm vòng: vệt bay rồi thành ngọn giáo sáng
        D = duong_bay(z, tau, 'bay', 'den', .5, 98); e = bang_theo([(p[0], YV + 2) for p in D], 0, 0, 9 if wn < 0 else 9 * (1 - .7 * em(wn / .3)) + 1 and max(2, int(9 - 7 * em(wn / .3)))); mo = 1 - em((wn - .08) / .24)
        if e: L['sau'].append((e[0], e[1], e[2], 1.1 * mo, .9))
    if tau >= z.M['ngam'] and v < 0: g = em((tau - z.M['ngam']) / .2); e = bang_theo([(X0 - 5.2 * MX + u * (7.2 * MX) * g, YV + 2) for u in np.linspace(0, 1, 20)], 0, 0, 2); L['sau'].append((e[0], e[1], e[2], .7 * g, .6)) if e else None
    return r
# ---------------------------------------------------------------- 3. Thoái Bộ Liên Trảm: lùi ba bước treo ba lưỡi trăng, hút về hợp thành một nhát chéo khổng lồ
LUOI = [('a1', 1.0, 1., 'v1'), ('b1', -.8, .86, 'v2'), ('c1', -2.45, .74, 'v3')]
def hinh3(z, t, tau, w, x, yh, ox, oc, L):
    r = 0; wh = w('hut')
    for j, (m, xm, s, vm) in enumerate(LUOI):
        v = w(m)
        if v < 0: continue
        h = em((wh - .04 * (2 - j)) / .36); xv = X0 + xm * MX + 40 * (1 - em(v / .12)) * -1; yv = Y0 - 141 * s + 6
        if h >= .99: continue
        kn = kiem('l7', 12); bx, by = x + 2 * (kn[0] - 30 - FX), yh + 2 * (kn[1] - FY); im = dac('luoi', 1 + int(t / .045 + 6 * j) % 19); s_ = s * (1 - .72 * h); im = co(im, s_) if s_ < .99 else im; px, py = xv + (bx - xv) * h ** 1.4, yv + (by - yv) * h - 60 * math.sin(math.pi * h); im = im.rotate(-62 * h, Image.NEAREST) if h > .02 else im
        if v < .13:      # lưỡi hiện từ trên xuống theo nhát chém
            A = np.array(im); A[int(A.shape[0] * (.1 + .85 * v / .13)):] = 0; im = Image.fromarray(A)
        wv = w(vm); nong = .9 * math.exp(-wv / .12) if wv >= 0 else 0; nong = max(nong, math.exp(-v / .1)); lac = 5 * math.sin(wv * 60) * math.exp(-wv / .09) if wv >= 0 else 0
        L['nen'].append(lambda im=im, px=px, py=py, lac=lac: giua(P_(), im, px + lac, py)); L['quang'].append((so_(im) * np.array([.85, .75, 1]), px + lac - im.width, py - im.height, .28 + .7 * nong, 1.5))
    v = w('e1') + .035
    if v >= 0:      # nhát chéo khổng lồ, bốn lưỡi lồng nhau
        A = z.cho(z.M['e1']); bx, by = A[0] - 2 * 34, Y0 + 14 - 2 * 164; mo = 1 - em((v - .68) / .16)
        if v < .4: im = dac('dai'); n = v / .085
        else: im = dac('tan', [3, 5, 6, 7, 8, 9, 10, 11, 12, 13][min(9, int((v - .4) / .045))]); n = 5
        if n < 1: a = np.array(im); yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]; a[((xx - 13) / 220 + (162 - yy) / 158) / 2 > .1 + .95 * n] = 0; im = Image.fromarray(a)
        dx = 84 * em((v - .06) / .7)
        if mo > .02: im = im if mo > .98 else mo_(im, mo); L['nen'].append(lambda: dan(P_(), im, bx + dx, by - .45 * dx)); L['quang'].append((so_(im) * np.array([1, .8, .95]), bx + dx, by - .45 * dx, (.3 + .8 * math.exp(-v / .12)) * mo, 2.))
    return r

# ---------------------------------------------------------------- 4. Ngự Kiếm Phi Tiên: phóng kiếm buộc lụa, chạy vòng lái kiếm quấn địch, bắt chuôi, giật lụa xòe như quạt
def kiem_roi(g):      # thanh kiếm thật của cô, góc bất kỳ (0 = mũi lên), tâm ảnh = chắn tay
    g = round(g / 4) * 4 % 360
    if ('kr', g) not in _m: a = Image.open('gen_ai/don_moi/kim_kiem/kn1_nhat_thiem/sach/east/09.png').convert('RGBA').crop((154, 114, 199, 140)); b = Image.new('RGBA', (110, 110)); b.paste(a, (52, 43)); _m[('kr', g)] = b.resize((880, 880), 0).rotate(90 - g, Image.NEAREST).resize((110, 110), 0)
    return _m[('kr', g)]
def hinh4(z, t, tau, w, x, yh, ox, oc, L):
    v = w('nem') - .03; wb = w('b1') + .04
    if v < 0: return 0
    cx = X0 + 1.0 * MX; cy = Y0 - 78; h0 = z.cho(z.M['nem']); hx, hy = h0[0] + 2 * 42, h0[1] - 2 * 38; vg = w('goi'); NEM = .15
    def cho_kiem(u):      # đường thanh kiếm: bay thẳng, lượn vòng quanh địch, về tay
        if u < NEM: q = u / NEM; return hx + (cx - 116 - hx) * q, hy + (cy + 8 - hy) * q - 26 * math.sin(math.pi * q), 1
        ph = math.pi + (u - NEM) * 2 * math.pi / .36; px, py = cx + 118 * math.cos(ph), cy - 34 * math.sin(ph) + 26 * math.sin((u - NEM) * 5.2 + 1.2); return px, py, 0 if math.sin(ph) > 0 else 1
    ug = v - vg if vg > 0 else v
    if wb < 0:
        k_ = 1 + v / .5 * 19; im = dac('vao', int(k_)) if k_ < 20 else dac('xoay', 1 + int((v - .5) / .034) % 10 * 1); mo = 1.; siet = em((tau - z.M['bat']) / .4) if tau > z.M['bat'] else 0
        im = co(im, 1 - .16 * siet, 1.) if siet > .02 else im; bx, by = cx - im.width, cy - 172 + 4; a = np.array(im); tr = a.copy(); hh = a.shape[0]; l = a[..., :3].astype(int); tim = l[..., 2] > l[..., 0] * .95; sau_ = a.copy(); sau_[~tim] = 0; tr[tim] = 0
        A, B_ = (Image.fromarray(a), None) if k_ < 6 else (Image.fromarray(sau_), Image.fromarray(tr)); L['nen'].append(lambda: dan(P_(), A, bx, by)); L['quang'].append((so_(im) * np.array([1, .8, .7]), bx, by, .22, 1.3))
        if B_: L['giu'].append(lambda: dan(P_(), B_, bx, by))
        if tau < z.M['bat']:
            p1, p0 = cho_kiem(v), cho_kiem(max(0, v - .012)); g = math.degrees(math.atan2(p1[0] - p0[0], -(p1[1] - p0[1]))) if v > .012 else 90; px, py, tr_ = p1
            if vg > 0: q = min(1, vg / .15); s0 = cho_kiem(v - vg); tx, ty = x - 2 * 40, yh - 2 * 40; px, py = s0[0] + (tx - s0[0]) * q, s0[1] + (ty - s0[1]) * q - 50 * math.sin(math.pi * q); g = 270 + 360 * q; tr_ = 1
            else:
                D = [cho_kiem(max(0, v - .1 + .1 * j / 12))[:2] for j in range(13)]; e = bang_theo(D, 0, 0, 5)
                if e: L['truoc' if tr_ else 'sau'].append((e[0], e[1], e[2], .95, .7))
            s = kiem_roi(g); u_ = math.radians(g); L['giu' if tr_ else 'nen'].append(lambda: dan(P_(), s, px - 110 - 40 * math.sin(u_), py - 110 + 40 * math.cos(u_)))
    else:
        im = dac('lua2') if wb < .14 else mem_mep(dac('bung', 1 + (wb - .14) / .055), 22); mo = 1 - em((wb - .85) / .14); n = wb / .1; im = im.transpose(Image.FLIP_LEFT_RIGHT); a = np.array(im)
        if n < 1: yy, xx = np.mgrid[:172, :256]; a[np.hypot(xx - 217, yy - 118) > 40 + 210 * n] = 0
        im = Image.fromarray(a); xa, ya = z.cho(z.M['b1']); bx, by = xa - 2 * 217 + 26 - 70 * em((wb - .1) / .6), ya - 70 - 2 * 118
        if mo > .02: im = im if mo > .98 else mo_(im, mo); L['nen'].append(lambda: dan(P_(), im, bx, by)); L['quang'].append((so_(im) * np.array([1, .8, .6]), bx, by, (.16 + .8 * math.exp(-wb / .1)) * mo, 1.8))
    return 0
# ---------------------------------------------------------------- 5. Vạn Kiếm Quy Tông: nụ sen kiếm khép quanh địch, nở ra, cô nhún trên mũi kiếm chém ba lượt, sen nổ thành vạn kiếm
def hinh5(z, t, tau, w, x, yh, ox, oc, L):
    v = w('moc'); wh = w('hoa'); wn = w('nophat'); cx = X0 + .5 * MX; bx, by = cx - 2 * 136, Y0 + 12 - 2 * 164; r = 0
    if v < 0: return 0
    if wn < 0:
        if wh < 0: im = dac('moc', 3 + int(v / .036)); cat = 112
        else: k = int(wh / .05); im = dac('no', [0, 1, 2, 3][k]) if k < 4 else dac('sen'); cat = 128
        if wh > .2:      # ánh sáng chạy từ gốc lên mũi các cánh kiếm
            a = np.array(im).astype(float); yy, xx = np.mgrid[:172, :256]; d_ = np.hypot(xx - 136, yy - 168); b = np.exp(-((d_ - (wh * 190) % 260) / 16) ** 2)[..., None] * .7; a[..., :3] = a[..., :3] * (1 - b) + np.array([255, 250, 240]) * b; im = Image.fromarray(a.astype(np.uint8))
        a = np.array(im); a[:cat] = 0; tr = Image.fromarray(a); L['nen'].append(lambda: dan(P_(), im, bx, by)); L['giu'].append(lambda: dan(P_(), tr, bx, by)); L['quang'].append((so_(im) * np.array([.9, .8, 1]), bx, by, .16 + .6 * (math.exp(-wh / .1) if wh >= 0 else 0) + .25 * em((tau - z.M['nophat'] + .3) / .3), 1.8))
        if wh < 0: r = 3 * (1 - em((v - .5) / .1))
        for m in ('cham1', 'cham2'):
            c = w(m)
            if 0 <= c < .2: xa, ya = z.cho(z.M[m]); s = co(sao(0), .6); L['tren'].append(lambda s=s, xa=xa, ya=ya, c=c: giua(P_(), s, xa + 6, ya + 2, 1 - em((c - .06) / .13))); tia(L['tren'], t - c, t, xa, ya, 16, 5, 1., .3, -math.pi / 2)
    elif wn < .75:
        im = dac('no') if wn < .13 else dac('nota', int((wn - .13) / .075) + 1); mo = 1 - em((wn - .58) / .16); im = im if mo > .98 else mo_(im, mo); a = np.array(im); yy, xx = np.mgrid[:172, :256]; a[..., 3] = a[..., 3] * np.clip((1.02 - np.hypot((xx - 136) / 122, np.minimum(0, yy - 150) / 150)) / .22, 0, 1) * np.clip((170 - yy - 5 * np.abs(np.sin(xx * .35))) / 14, 0, 1); im = Image.fromarray(a); L['nen'].append(lambda: dan(P_(), im, bx, by)); L['quang'].append((so_(im) * np.array([.9, .8, 1]), bx, by, (.2 + .9 * math.exp(-wn / .12)) * mo, 2.2)); r = 16 * math.exp(-wn / .12)
    for j in range(26):      # kiếm nhỏ bay xa hơn khung hình nổ
        rg = np.random.default_rng(300 + j); g = rg.uniform(-math.pi * 1.0, -.5); q = wn / rg.uniform(.5, .8)
        if not 0 <= q < 1: continue
        d_ = 40 + 130 * rg.random() + 420 * rg.uniform(.6, 1) * (1 - (1 - q) ** 2); s = kiem_roi(math.degrees(g) + 90); L['tren'].append(lambda s=s, g=g, d_=d_, q=q: giua(P_(), s, cx + math.cos(g) * d_, Y0 - 40 + math.sin(g) * d_ * .8, em(q / .16) * (1 - em((q - .6) / .4))))
    return r


if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    so = int(sys.argv[1]); z = Bai(so); n = int(z.het / DT); soi = len(sys.argv) > 2; I = (list(range(*[int(v) for v in sys.argv[2].split(':')])) if ':' in sys.argv[2] else [int(v) for v in sys.argv[2].split(',')]) if soi else range(n); print(so, n, 'khung', round(z.het, 2), 'giây;', {m: round(z.that(v) / DT) for m, v in z.M.items()})
    with ProcessPoolExecutor(int(os.environ.get('NHAN', 5))) as ex: A = list(ex.map(khung, [(so, min(v, n - 1)) for v in I], chunksize=2))
    if soi and len(I) <= 6: Z = Image.new('RGB', (2 * W_, -(-len(I) // 2) * H_)); [Z.paste(a, (j % 2 * W_, j // 2 * H_)) for j, a in enumerate(A)]; Z.save(sys.argv[3])
    elif soi:
        W = Image.new('RGB', (4 * 480, -(-len(I) // 4) * 252))
        for j, a in enumerate(A): W.paste(a.resize((480, 252), Image.LANCZOS), (j % 4 * 480, j // 4 * 252)); ImageDraw.Draw(W).text((j % 4 * 480 + 4, j // 4 * 252 + 4), str(I[j]), fill='red')
        W.save(sys.argv[3])
    else:
        rg = np.random.default_rng(1); q = np.concatenate([np.array(a).reshape(-1, 3)[rg.integers(W_ * H_, size=1800)] for a in A[::2]]); s = np.concatenate([(lambda v: v[v[:, 3] > 0][:, :3])(np.array(v).reshape(-1, 4)) for v in (nguoi('l1', 0), nguoi('l1', 10), nguoi('l16', 10), nguoi('l9', 10), _khung_dt('j1', 3, 'west')[0], _khung_dt('chay', 3, 'west')[0])]); s = s[rg.integers(len(s), size=70000)]
        bm = Image.fromarray(np.concatenate([q, s]).astype(np.uint8)[None]).quantize(255, kmeans=3); B_ = [a.quantize(palette=bm, dither=0) for a in A]
        for ten, ms in (('', 30), ('_cham', 80)): rn.luu((B_, f'gen_ai/tong_hop/kiem_nu_b3_chieu{so}{ten}.gif', ms))
