"""Ảnh động chiêu trượng nữ (Nguyệt Triều, Thủy), 3 hướng, số đo theo máy quay thật. python tools/gif_chieu_truong_nu.py 1 [khung soi, cách nhau dấu phẩy] [ảnh soi]
Trượng = phái đánh xa: cô đứng yên một chỗ, nước làm việc ở xa. Dùng chung máy dựng với trượng nam (tools/gif_chieu_truong_nam.py).
Hiệu ứng từ gen_ai/ket_qua/thuy/<bộ>/ (PixelLab, tools/vfx_trang_tron.py ...), ở đây chỉ co giãn, xoay, cắt, đặt chỗ, mờ dần."""
import sys; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image, ImageChops, ImageDraw
import gif_chieu_truong_nam as g
from gif_chieu_truong_nam import doc, dan, giua, co, em, hu, lo, day, F, DT, NG, SA, HU, HG, C, DOC, CH, _coc, _nap4
B = {}; RUNG = {}; _m = {}


def mem(a):      # mờ dần về mép (xoáy nước hình vuông -> đám tròn)
    if id(a) not in _m:
        x = np.array(a); h, w = x.shape[:2]; yy, xx = np.mgrid[:h, :w]; r = np.hypot((xx - w / 2) / (w / 2), (yy - h / 2) / (h / 2))
        x[..., 3] = (x[..., 3] * np.clip((1 - r) / .45, 0, 1)).astype(np.uint8); _m[id(a)] = Image.fromarray(x)
    return _m[id(a)]


# chiêu 1 Trăng Tròn Dần (duyệt phác 19/12): 0-9 múa vòng 1 (trăng non hiện ở trước người), 10-20 múa vòng 2 (nước gom về, trăng non -> nửa vầng),
# 21-29 giơ trượng (nửa vầng -> trăng tròn, bay lên trên đầu, to gấp đôi người), 30-38 giữ (trăng xoáy, nước còn gom), 39-48 đẩy tới (trăng bay vào bầy địch, vỡ ở 46),
# 49-57 giữ (trăm lưỡi trăng bay tỏa, địch văng), 58-67 về thủ
HIEN, VONG2, GIO, DAY, VO = 2, 10, 21, 40, 46
DICH1 = [(6.0, -1.0), (7.0, .7), (7.7, -.3)]      # ba con cóc (tới m, ngang m)
TAM1 = {'east': ((80, -165), (10, -290)), 'south': ((60, -180), (0, -250)), 'north': ((-110, -150), (-180, -230))}      # lên: trăng ở bên trái người, không che bầy địch phía trước      # tâm trăng so với chân (điểm ảnh GIF): lúc lớn dần / lúc trên đầu
LUOI = 14      # số lưỡi trăng tỏa ra khi vỡ


def trang_tron(P, h, X, Y, t):
    _nap4(); f, gg, s0 = B[h]; cur = max([i for i in range(len(gg)) if s0[i] <= t + 1e-6], default=0); hx, hy = HG[h]; k_ = 1 if hx else DOC
    def cho(d, l=0., c=0.):
        return (X + d * NG, Y + l * SA - c * C) if hx else (X + l * NG * (hy or 1), Y + hy * d * SA - c * C)
    H = lambda ten: hu(ten, 'trang_tron'); sau, tr, vat = [], [], []; RUNG[h] = 0
    th, tv2, tg, td, tvo = s0[HIEN], s0[VONG2], s0[GIO], s0[DAY], s0[VO]; (p1, p2) = TAM1[h]
    giua_bay = cho(sum(d for d, _ in DICH1) / 3 * k_, sum(l for _, l in DICH1) / 3, 1.1)
    # 1. trăng: non (hiện dần) -> nửa vầng (vòng múa 2) -> tròn (giơ trượng, bay lên đầu) -> xoáy -> bay vào bầy địch
    if th <= t < tvo:
        if t < tv2: a = H('non_nua')[0]
        elif t < s0[20]: a = H('non_nua')[min(12, int(12 * (t - tv2) / (s0[20] - tv2)))]
        elif t < s0[28]: a = H('nua_tron')[min(12, int(12 * (t - s0[20]) / (s0[28] - s0[20])))]
        else: a = H('tron')[1 + int((t - s0[28]) * 14) % 12]
        z = .42 + .38 * em((t - tg) / (s0[28] - tg)); q = em((t - tg) / (s0[27] - tg)); c = (X + p1[0] + (p2[0] - p1[0]) * q, Y + p1[1] + (p2[1] - p1[1]) * q)
        mo = min(1, (t - th) / .25)
        if t >= td:      # đẩy tới: bay vào giữa bầy, xoay lăn, xa thì nhỏ lại (hướng lên)
            w = em((t - td) / (tvo - td)) ** 1.6; c = (c[0] + (giua_bay[0] - c[0]) * w, c[1] + (giua_bay[1] - c[1]) * w); z *= 1 - (.3 if hy < 0 else .1) * w
            a = a.rotate(-(t - td) * 540, Image.NEAREST)
        a = co(a, z)
        if th <= t < s0[38] + .2:      # nước gom về trăng: xoáy sau lưng trăng
            b = mem(H('gom')[1 + int((t - th) * 16) % 12]); b = co(b, z * 1.0); mb = .55 * min(1, (t - th) / .3) * (1 - em((t - s0[36]) / .3))
            sau.append(lambda b=b, c=c, mb=mb: giua(P, b, c[0], c[1], mb))
        (sau if t < td or hy < 0 else tr).append(lambda a=a, c=c, mo=mo: giua(P, a, c[0], c[1], mo))
    # 2. trăng vỡ giữa bầy: nổ sáng, trăm lưỡi trăng tỏa ra
    w = t - tvo
    if 0 <= w < 1.4:
        a = H('vo')[min(2, int(w * 18))]      # chỉ 3 khung đầu (lúc nổ); các khung sau co lại thành vòng tối, không dùng
        if w < .4: tr.append(lambda a=co(a, .7 + .35 * em(w / .2)), mo=1 - em((w - .15) / .22): giua(P, a, giua_bay[0], giua_bay[1], mo))
        if w < .12: RUNG[h] = 9
        elif w < .4: RUNG[h] = 4
        for i in range(LUOI):
            goc = i * 360 / LUOI + 13 * (i % 3); r = (60 + 300 * em(w / .6)) * (1 + .15 * (i % 2)); ra = np.radians(goc)
            p = (giua_bay[0] + np.cos(ra) * r, giua_bay[1] + np.sin(ra) * r * .55); mo = min(1, w / .05) * (1 - em((w - .35) / .3))
            if mo <= 0: continue
            b = co(g_luoi(), .55 + .15 * (i % 3)).rotate(-goc - 90, expand=True, resample=Image.NEAREST)
            (tr if np.sin(ra) > -.2 else sau).append(lambda b=b, p=p, mo=mo: giua(P, b, p[0], p[1], mo))
    # 3. cóc: chờ, trúng vỡ thì tóe nước, văng ra xa khỏi tâm vỡ rồi mờ
    for j, (df, dl) in enumerate(DICH1):
        df *= k_; p = cho(df, dl); nay = 0; lui = (0, 0); dau_ = False; w = t - tvo - .04 * j
        if w > 0:
            v = np.array(p) - np.array(cho(sum(d for d, _ in DICH1) / 3 * k_, sum(l for _, l in DICH1) / 3)); v = v / (np.hypot(*v) + 1e-6)
            d_ = 110 * em(w / .45); lui = (v[0] * d_ + (40 if hx else 0) * em(w / .45), v[1] * d_ * .6 + (0 if hx else hy * 60 * em(w / .45))); nay = 60 * np.sin(np.pi * min(1, w / .5)); dau_ = w < 1.
            b = lo('trung', w, 22, 'trang_tron') if w < .26 else None      # các khung cuối của trung sẫm màu: bỏ
            if b is not None: vat.append((p[1] + 2, lambda b=co(b, .6), p=p, mo=1 - em((w - .3) / .2): giua(P, b, p[0], p[1] - 20, mo)))
        c = _coc[3 if dau_ else [0, 1, 2][int(t * 5 + j) % 3]]
        if hx or p[0] > X: c = c.transpose(Image.FLIP_LEFT_RIGHT)
        cp = (p[0] + lui[0], p[1] + lui[1])
        vat.append((p[1], lambda c=c, cp=cp, nay=nay, mo=1 - em((w - .9) / .35) if w > 0 else 1: day(P, c, cp[0], cp[1] - nay, mo, (24, 31, 69, 66))))
    nguoi = (Y, lambda: dan(P, f[cur], X - CH[0] * 2, Y - CH[1] * 2))
    [q() for q in sau]; [q() for _, q in sorted(vat + [nguoi], key=lambda x: x[0])]; [q() for q in tr]


# chiêu 2 Sóng Đóng Băng (duyệt phác 19/12): 0-9 quét trượng sát đất (sóng hình trăng cuộn lên trước mặt ở 4), 10-18 giữ thế: sóng lớn dần cuốn tới trùm bầy địch,
# 19-28 đứng dậy gõ trượng (25: sóng đông cứng thành băng ngay lúc đang đổ, địch kẹt), 29-37 giữ, 38-47 chỉ tay (41: sóng băng vỡ tung, địch văng), 48-66 giữ rồi về thủ.
# Sóng riêng mỗi hướng (gen_ai/ket_qua/thuy/song_bang/: ngang = nhìn ngang, truoc = sóng ập về phía máy quay, sau = lưng sóng chạy ra xa), tools/vfx_song_bang.py + song_huong.py
SINH, DONG2, VO2 = 4, 25, 41
DICH2 = [(5.7, -.8), (6.4, .7), (7.0, -.2)]
# 19/12 lần 2: user chê sóng bé, không đẹp -> chọn kiểu 3 (sóng lớn + sóng nhỏ phía trước, nhiều bọt), cao ~2,5 lần cô. Ảnh k3_<h>_cuon/_dong/_vo (vfx_song_bang.py, thu nhỏ vừa 256 nên phóng lại ~1x).
SONG2 = {'east': ('k3_ngang', 2.2, 7.5, .35, 1.2), 'south': ('k3_truoc', 2.6, 8.2, .26, .98), 'north': ('k3_sau', 2.3, 5.2, .26, .9)}      # (ảnh, m sinh ra, m dừng lại, cỡ đầu, cỡ cuối)
LUI2 = {'east': 0, 'south': 1.8, 'north': .3}      # bầy đứng xa thêm (m) cho nằm trong lòng sóng
VO_K = {'k3_ngang': 6, 'k3_truoc': 7, 'k3_sau': 8}      # khung vỡ dùng được: sau đó ảnh vỡ ngang/xuống liền lại, ảnh lên thành vũng nước


def song_bang(P, h, X, Y, t):
    _nap4(); f, gg, s0 = B[h]; cur = max([i for i in range(len(gg)) if s0[i] <= t + 1e-6], default=0); hx, hy = HG[h]; k_ = 1 if hx else DOC
    def cho(d, l=0., c=0.):
        return (X + d * NG, Y + l * SA - c * C) if hx else (X + l * NG * (hy or 1), Y + hy * d * SA - c * C)
    H = lambda ten: hu(ten, 'song_bang'); sau, tr, vat = [], [], []; RUNG[h] = 0
    ten, d0, d1, z0, z1 = SONG2[h]; ts, ta, td, tv = s0[SINH], s0[19], s0[DONG2], s0[VO2]
    # 1. sóng: cuộn lên ở mũi trượng, lớn dần, cuốn tới bầy; gõ trượng thì đông băng; chỉ tay thì vỡ
    q = em((t - ts) / (ta - ts)); d = (d0 + (d1 - d0) * q) * k_; z = z0 + (z1 - z0) * q; p = cho(d, 0)
    a = None; mo = 1.
    if ts <= t < td: a = H(ten + '_cuon')[1 + int((t - ts) * 14) % 8]
    elif td <= t < tv: a = H(ten + '_dong')[min(10, int((t - td) * 26))]
    elif tv <= t < tv + .6:
        w = t - tv; a = H(ten + '_vo')[min(VO_K[ten], int(w * 18))]; mo = 1 - em((w - .2) / .14)      # mờ nhanh: băng nhạt mờ dần trên nền trông xám
        b = H('ngang_vo2')[min(10, 4 + int(w * 14))]; mb = 1 - em((w - .2) / .16)      # mảnh băng văng (ảnh vỡ lần 1), hai bên đối xứng
        for lat in (-1, 1):
            bb = co(b if lat > 0 else b.transpose(Image.FLIP_LEFT_RIGHT), z * 1.1); x_ = p[0] + lat * 70 * z
            tr.append(lambda bb=bb, x_=x_, mb=mb: day(P, bb, x_, p[1] + 10, mb))
    if a is not None:
        a = co(a, z)
        if t < ts + .25: a = a.crop((0, min(a.height - 1, round(a.height * (1 - em((t - ts) / .25)))), a.width, a.height))      # trồi lên từ mặt đất
        vy = p[1] + (6 if h == 'north' else -6)      # ngang/xuống: sóng ở sau lưng bầy (bầy kẹt dưới ngọn sóng); lên: sóng ở giữa người và bầy, che bầy
        vat.append((vy, lambda a=a, p=p, mo=mo: day(P, a, p[0], p[1] + 8, mo)))
    tung = lo('trung', t - ts, 24, 'trang_tron')
    if tung is not None and t - ts < .3:
        p0 = cho(d0 * k_, 0); tr.append(lambda b=co(tung, .5), p0=p0: giua(P, b, p0[0], p0[1] - 12))
    tg = lo('trung', t - td + .12, 24, 'trang_tron')      # trượng gõ đất: nước tóe ở chân
    if tg is not None and t - td + .12 < .3:
        p0 = cho(.5, 0); tr.append(lambda b=co(tg, .4), p0=p0: giua(P, b, p0[0], p0[1] - 8))
    if 0 <= t - ta < .1: RUNG[h] = 3
    if 0 <= t - td < .12: RUNG[h] = 5
    if 0 <= t - tv < .15: RUNG[h] = 9
    elif 0 <= t - tv < .4: RUNG[h] = 4
    # 2. cóc: sóng trùm thì bị nhấc và đẩy lùi nhẹ, đông băng thì đứng im, sóng vỡ thì văng xa rồi mờ
    for j, (df, dl) in enumerate(DICH2):
        df = (df + LUI2[h]) * k_; p = cho(df, dl); ux, uy = (1, 0) if hx else (0, hy); lui = 0; nay = 0; dau_ = False; w = t - tv - .03 * j
        if t >= ta - .1:
            u = min(t, td) - ta + .1; lui = 26 * em(u / .3); nay = 16 * em(u / .3); dau_ = True
        if w > 0: lui += 140 * em(w / .45) * (1 + .2 * j); nay = max(nay, 70 * np.sin(np.pi * min(1, w / .5)))
        c = _coc[3 if dau_ else [0, 1, 2][int(t * 5 + j) % 3]]
        if t >= td and w <= 0: c = _coc[3]
        if hx or p[0] > X: c = c.transpose(Image.FLIP_LEFT_RIGHT)
        cp = (p[0] + ux * lui, p[1] + uy * lui * .6)
        vat.append((p[1], lambda c=c, cp=cp, nay=nay, mo=1 - em((w - .9) / .35) if w > 0 else 1: day(P, c, cp[0], cp[1] - nay, mo, (24, 31, 69, 66))))
    nguoi = (Y, lambda: dan(P, f[cur], X - CH[0] * 2, Y - CH[1] * 2))
    [q_() for q_ in sau]; [q_() for _, q_ in sorted(vat + [nguoi], key=lambda x: x[0])]; [q_() for q_ in tr]


# chiêu 3 Lặn Triều (user chọn phác lần 3, 19/12; "làm cái tượng nữ thật đẹp, to một chút"): 0-9 bầy áp sát, cô gõ trượng xuống vũng nước dưới chân (5),
# 10-18 cô chìm xuống vũng, tượng nước của cô trồi lên đúng chỗ cũ; 19-27 cô ẩn, bầy xông vào đánh tượng; 28-36 cô trồi lên ở vũng nước xa phía sau;
# 37-46 chỉ tay: tượng nổ tung (41) hất bầy ra; 47-65 giữ rồi về thủ. Ảnh: gen_ai/ket_qua/thuy/lan_trieu/ (tools/tuong_nuoc.py)
GO3, CHIM3, TUONG3, AN3, LEN3, VO3 = 5, 10, 12, 19, 28, 41
DICH3 = [(3.0, -.7), (3.6, .6), (4.2, -.1)]; DANH3 = [(1.3, -.55), (1.7, .5), (2.1, -.05)]      # chỗ đứng đầu / chỗ đứng đánh tượng (m)
LUI3, ZT3, ZV3 = {'east': (4.6, 0), 'south': (2.6, -3.2), 'north': (2.6, -3.2)}, .92, .62      # chỗ trồi lên (m lùi sau, m lệch bên: xuống/lên phải lệch bên kẻo đè lên tượng); cỡ tượng (cao ~1,5 lần cô); cỡ vũng


def chim(a, s):      # cắt phần dưới mặt nước: s = số điểm ảnh (khung gốc) đã chìm
    s = max(0, min(CH[1], round(s))); return a.crop((0, 0, a.width, CH[1] - s)) if CH[1] - s > 0 else None


def lan_trieu(P, h, X, Y, t):
    _nap4(); f, gg, s0 = B[h]; cur = max([i for i in range(len(gg)) if s0[i] <= t + 1e-6], default=0); hx, hy = HG[h]; k_ = 1 if hx else DOC
    def cho(d, l=0., c=0.):
        return (X + d * NG, Y + l * SA - c * C) if hx else (X + l * NG * (hy or 1), Y + hy * d * SA - c * C)
    H = lambda ten: hu(ten, 'lan_trieu'); sau, tr, vat = [], [], []; RUNG[h] = 0
    tg, tc, tt, ta, tl, tv = s0[GO3], s0[CHIM3], s0[TUONG3], s0[AN3], s0[LEN3], s0[VO3]
    p0 = cho(0); p1 = cho(-LUI3[h][0] * k_, LUI3[h][1]); cao = 73      # cao người (điểm ảnh khung gốc)
    # 1. hai vũng nước: chỗ đứng (hiện khi gõ trượng, tan sau khi tượng nổ), chỗ trồi lên (hiện khi cô chìm, tan khi về thủ)
    def vung(p, t0, t1):
        if t0 <= t < t1 + .4:
            v = H('vung_gon')[1 + int(t * 12) % 8]; z = ZV3 * em(min(1, (t - t0) / .2)); mo = 1 - em((t - t1) / .4) if t > t1 else 1
            if z > .02: sau.append(lambda v=co(v, z), p=p, mo=mo: giua(P, v, p[0], p[1] + 2, mo))
    vung(p0, tg - .05, tv + .3); vung(p1, tc + .2, s0[-1])
    for t0, p, z in ((tg, p0, .45), (tc + .3, p0, .5), (tl, p1, .55)):      # nước tóe: gõ trượng, chìm hẳn, trồi lên
        b = lo('trung', t - t0, 24, 'trang_tron')
        if b is not None and t - t0 < .3: tr.append(lambda b=co(b, z), p=p: giua(P, b, p[0], p[1] - 10))
    # 2. người: chìm ở chỗ cũ, ẩn, trồi lên ở vũng xa
    if t < tc: vat.append((Y, lambda: dan(P, f[cur], X - CH[0] * 2, Y - CH[1] * 2)))
    elif t < tc + .45:
        a = chim(f[cur], cao * em((t - tc) / .45)); s_ = cao * em((t - tc) / .45)
        if a: vat.append((Y, lambda a=a, s_=s_: dan(P, a, X - CH[0] * 2, Y - CH[1] * 2 + round(s_) * 2)))
    elif t >= tl:
        s_ = cao * (1 - em((t - tl) / .45)) if t < tl + .45 else 0; a = chim(f[cur], s_)
        if a: vat.append((p1[1], lambda a=a, s_=s_: dan(P, a, p1[0] - CH[0] * 2, p1[1] - CH[1] * 2 + round(s_) * 2)))
    # 3. tượng nước: trồi lên từ vũng (lộ dần từ dưới lên), nước chảy trên tượng, chỉ tay thì nổ tung rồi tan
    a = None; mo = 1.
    if tt <= t < tv:
        a = H(f't_{h}_song')[1 + int((t - tt) * 12) % 8]; w = (t - tt) / .5
        if w < 1: k = round(a.height * (1 - em(w))); a = a.crop((0, k, a.width, a.height)) if k < a.height else None
    elif tv <= t < tv + .2: a = H(f't_{h}_hoa')[min(8, 3 + int((t - tv) * 28))]
    elif tv + .2 <= t < tv + .9: a = H('no_tan')[min(10, 1 + int((t - tv - .2) * 14))]; mo = 1 - em((t - tv - .55) / .35)
    if a is not None and a.getbbox():
        a = co(a, ZT3); vat.append((p0[1] + 1, lambda a=a, mo=mo: day(P, a, p0[0], p0[1] + 3, mo)))
    if 0 <= t - tg < .08: RUNG[h] = 2
    if 0 <= t - tv < .15: RUNG[h] = 8
    elif 0 <= t - tv < .35: RUNG[h] = 3
    # 4. cóc: áp sát, rồi nhảy xổ vào tượng (đánh liên hồi), tượng nổ thì văng xa rồi mờ
    for j, ((d0, l0), (d1, l1)) in enumerate(zip(DICH3, DANH3)):
        u = em((t - ta + .15 - .08 * j) / .5); d = (d0 + (d1 - d0) * u) * k_; l = l0 + (l1 - l0) * u; p = cho(d, l); ux, uy = (1, 0) if hx else (0, hy)
        nay = 22 * abs(np.sin((t - ta) * 9 + j)) if ta < t < tv else 0; lui = 0; w = t - tv - .03 * j
        if 0 < u < 1: nay = max(nay, 30 * np.sin(np.pi * u))
        if w > 0: lui = 150 * em(w / .45) * (1 + .2 * j); nay = 70 * np.sin(np.pi * min(1, w / .5))
        c = _coc[3 if w > 0 else [0, 1, 2][int(t * 5 + j) % 3]]
        if hx or p[0] > X: c = c.transpose(Image.FLIP_LEFT_RIGHT)
        cp = (p[0] + ux * lui, p[1] + uy * lui * .6)
        vat.append((p[1], lambda c=c, cp=cp, nay=nay, mo=1 - em((w - .9) / .35) if w > 0 else 1: day(P, c, cp[0], cp[1] - nay, mo, (24, 31, 69, 66))))
    [q_() for q_ in sau]; [q_() for _, q_ in sorted(vat, key=lambda x: x[0])]; [q_() for q_ in tr]


# chiêu 4 Đèn Lồng Trăng (user chọn 19/12, "đèn lồng to đẹp 1 chút"): 0-9 xoay người, móc đèn 1 ở đầu trăng (7); 10-19 xoay, đèn 2 (17); 20-29 xoay, đèn 3 (27);
# đèn trôi về chỗ treo thành vòng cung trước mặt; 30-47 giữ thế: cóc phun độc 2 lần, đèn lóe sáng nuốt mất; 48-57 vung trượng (thả ở 53): cả chùm đèn bay vào bầy, nổ sáng; 58-85 giữ, về thủ.
MOC4, PHUN4, THA4 = (7, 17, 27), (31, 38), 53
DEN4 = 'acb'; ZD4 = .5      # đèn thứ j dùng ảnh den_<DEN4[j]>; cỡ (ảnh 144 khung gốc, nhân đôi)
CHO4 = {'east': [(2.0, 0., 2.7), (3.1, .3, 1.6), (2.9, -.4, 3.6)],      # chỗ treo đèn: (m tới, m ngang, m cao)
        'south': [(1.9, -1.9, 2.2), (3.4, .1, 1.1), (1.9, 1.9, 2.4)],
        'north': [(1.2, -1.8, 1.7), (2.4, .1, 2.0), (1.4, 1.8, 1.9)]}      # nhìn lên: cao cũng là lên màn hình, treo thấp để không lẫn vào bầy cóc
DICH4 = [(5.6, -.6), (6.2, .5), (6.8, -.1)]; NUOT4 = (1, 0); XA4 = {'east': 1., 'south': 1., 'north': 1.35}      # cóc; lần phun thứ i trúng đèn NUOT4[i]
MUI4 = (30, -61)      # đầu trăng lúc móc (điểm ảnh khung gốc, từ chân): tới / phải, xuống


def den_long(P, h, X, Y, t):
    _nap4(); f, gg, s0 = B[h]; cur = max([i for i in range(len(gg)) if s0[i] <= t + 1e-6], default=0); hx, hy = HG[h]; k_ = 1 if hx else DOC
    def cho(d, l=0., c=0.):
        return (X + d * NG, Y + l * SA - c * C) if hx else (X + l * NG * (hy or 1), Y + hy * d * SA - c * C)
    H = lambda ten: hu(ten, 'den_long'); sau, tr, vat = [], [], []; RUNG[h] = 0
    tm = [s0[k] for k in MOC4]; tp = [s0[k] for k in PHUN4]; tt = s0[THA4]
    mui = (X + MUI4[0] * 2, Y + MUI4[1] * 2)
    coc = [cho(d * k_ * XA4[h], l) for d, l in DICH4]
    vat.append((Y, lambda: dan(P, f[cur], X - CH[0] * 2, Y - CH[1] * 2)))
    # 1. đèn: hiện ở đầu trăng lúc móc (treo dưới đầu trăng), trôi về chỗ treo; bị độc bắn thì lóe sáng nuốt; vung trượng thì bay vào cóc, nổ
    for j in range(3):
        if t < tm[j]: continue
        d, l, c = CHO4[h][j]; dd = d * k_; q = cho(dd, l, c); nen = cho(dd, l)[1]; w = t - tm[j]; k = DEN4[j]
        z = ZD4 * (.25 + .75 * em(w / .18)); u = em((w - .12) / .45)
        tre = mui[0], mui[1] + 57 * z / ZD4 * .9
        p = (tre[0] + (q[0] - tre[0]) * u, tre[1] + (q[1] - tre[1]) * u - 26 * np.sin(np.pi * u))
        a = H('song_' + k)[1 + int(t * 10 + j * 3) % 8]; mo = 1.
        for i, ti in enumerate(tp):
            wn = t - ti - .3
            if NUOT4[i] == j and 0 <= wn < .45: a = H('nuot_' + ('a' if k == 'b' else k))[1 + min(7, int(wn / .45 * 8))]
        wb = t - tt - .07 * j
        if wb >= 0:
            dich = coc[j]; v = em(min(1, wb / .32)) ** 1.6; dich = (dich[0], dich[1] - .6 * C)
            p = (q[0] + (dich[0] - q[0]) * v, q[1] + (dich[1] - q[1]) * v - 30 * np.sin(np.pi * v)); nen = nen + (coc[j][1] - nen) * v
            if wb >= .32:
                wn = wb - .32; mo = 1.
                if wn < .12: a = H('hoa_' + k)[5 + min(3, int(wn / .12 * 4))]
                elif wn < .8: a = H('no_tan')[1 + min(9, int((wn - .12) / .68 * 10))]; mo = 1 - em((wn - .5) / .3)
                else: continue
                if wn < .1: RUNG[h] = max(RUNG[h], 7 - 2 * j)
                z = ZD4 * 1.25
        vat.append((nen + 2, lambda a=co(a, z), p=p, mo=mo: giua(P, a, p[0], p[1], mo)))
    # 2. độc: cóc phun về phía đèn, viên độc bay 0.3 s
    for i, ti in enumerate(tp):
        w = t - ti; j = NUOT4[i]
        if 0 <= w < .3:
            d, l, c = CHO4[h][j]; q = cho(d * k_, l, c); s_ = (coc[i][0], coc[i][1] - .45 * C); v = w / .3
            p = (s_[0] + (q[0] - s_[0]) * v, s_[1] + (q[1] - s_[1]) * v - 18 * np.sin(np.pi * v))
            gc = np.degrees(np.arctan2(-(q[1] - s_[1]), q[0] - s_[0])); a = co(H('doc_bay')[1 + int(w * 26) % 8], .6).rotate(gc, expand=True, resample=Image.NEAREST)
            tr.append(lambda a=a, p=p: giua(P, a, p[0], p[1]))
    # 3. cóc: áp sát, há miệng phun, trúng đèn nổ thì văng ra rồi mờ
    for j, p0 in enumerate(coc):
        ux, uy = (1, 0) if hx else (0, hy); w = t - tt - .07 * j - .32; lui = 0; nay = 0
        c = _coc[[0, 1, 2][int(t * 5 + j) % 3]]
        for i, ti in enumerate(tp):
            if i == j and -.15 <= t - ti < .15: nay = 16 * np.sin(np.pi * (t - ti + .15) / .3)      # nhổm lên phun
        if w > 0: lui = 130 * em(w / .45) * (1 + .2 * j); nay = 60 * np.sin(np.pi * min(1, w / .5)); c = _coc[3]
        if hx or p0[0] > X: c = c.transpose(Image.FLIP_LEFT_RIGHT)
        cp = (p0[0] + ux * lui, p0[1] + uy * lui * .6)
        vat.append((p0[1], lambda c=c, cp=cp, nay=nay, mo=1 - em((w - .9) / .35) if w > 0 else 1: day(P, c, cp[0], cp[1] - nay, mo, (24, 31, 69, 66))))
    [q_() for q_ in sau]; [q_() for _, q_ in sorted(vat, key=lambda x: x[0])]; [q_() for q_ in tr]


# chiêu 5 Hóa Bóng Nước (user chọn 19/12: kiểu B, nữ thần mẫu B): a 0-9 hạ đầu trượng chạm đất (5), b 10-20 xoay người vẽ vòng, trận tuần trăng tự vẽ ra dưới chân bầy;
# c 21-30 ôm trượng bay lên, d 31-66 (x4) hóa nữ thần nước cao gấp đôi -> mũ trăng sáng, ánh trăng rọi lòng trận, kẻ trong trận hóa nước từ chân lên -> nữ thần nắm tay,
# từng con vỡ tan; nữ thần tan về thành cô; g 67-76 đáp xuống. Quái hóa nước = đổi màu chính hình quái (game: lớp bong của chien_dau/hinh.gdshader), quái nào cũng dùng được.
VE5, BAY5, LO5, DAP5 = 7, 21, 31, 67
LECH5 = {'east': (0, -46), 'south': (0, -46), 'north': (-240, -30)}      # chỗ lơ lửng (điểm ảnh); nhìn lên: né sang trái để không che trận
TAM5 = 4.6; DICH5 = [(-100, -14), (2, 46), (100, -8)]; LOAI5 = (0, 1, 0)      # tâm trận (m); địch quanh tâm; địch quanh tâm: điểm ảnh màn hình; 0 cóc, 1 người cầm rìu (mượn hình để thử quái khác)
ZN5, ZT5 = .75, .75      # cỡ nữ thần, cỡ trận
_ng5 = {}


def nuoc(a, pha):      # đổi chính hình quái thành nước: màu theo độ sáng, trong mờ, viền sáng, dải sáng chạy, hàng điểm ảnh gợn 1 điểm
    x = np.array(a).astype(float) / 255; hh, ww = x.shape[:2]
    for y in range(hh): x[y] = np.roll(x[y], int(round(np.sin(y * .45 + pha * 9))), axis=0)
    al = x[..., 3] > .5; lum = x[..., :3] @ [.3, .6, .1]
    if not al.any(): return a
    lum = np.clip((lum - lum[al].min()) / max(1e-3, np.ptp(lum[al])), 0, 1); c = np.array([0., .3, .68]) + np.array([.58, .68, .32]) * lum[..., None] ** .6
    yy, xx = np.arange(hh)[:, None] / hh, np.arange(ww)[None, :] / ww; d = np.clip(1 - abs(((yy * .6 + xx * .4 + pha) % 1) - .5) / .1, 0, 1); c = c + .5 * d[..., None]
    p = np.pad(al, 1); v = al & ~(p[:-2, 1:-1] & p[2:, 1:-1] & p[1:-1, :-2] & p[1:-1, 2:]); c[v] = [.86, 1., 1.]
    o = np.zeros((hh, ww, 4)); o[..., :3] = np.clip(c, 0, 1); o[..., 3] = np.where(v, 1, np.where(al, .86, 0)); return Image.fromarray((o * 255).astype(np.uint8))


def nhuom_trang(a):      # ánh trăng xám -> xanh bạc
    r_, g_, b_, a_ = a.split(); return Image.merge('RGBA', (r_.point(lambda v: int(v * .55)), g_.point(lambda v: int(v * .88)), b_, a_))


def quet(a, u):      # lộ hình theo góc quay quanh tâm (u: 0..1 vòng), bắt đầu từ phía trước
    b = np.array(a); hh, ww = b.shape[:2]; yy, xx = np.mgrid[0:hh, 0:ww]; g_ = (np.arctan2((yy - hh / 2) * ww / hh, xx - ww / 2) / (2 * np.pi)) % 1
    b[..., 3] = np.where(g_ <= u, b[..., 3], 0); return Image.fromarray(b)


def hoa_nuoc(P, h, X, Y, t):
    _nap4(); f, gg, s0 = B[h]; cur = max([i for i in range(len(gg)) if s0[i] <= t + 1e-6], default=0); hx, hy = HG[h]; k_ = 1 if hx else DOC
    if not _ng5:
        for q_ in HU: a = Image.open(f'gen_ai/don_moi/tho_riu/goc_{q_}.png').convert('RGBA'); _ng5[q_] = a.crop(a.getbbox())
    def cho(d, l=0., c=0.):
        return (X + d * NG, Y + l * SA - c * C) if hx else (X + l * NG * (hy or 1), Y + hy * d * SA - c * C)
    H = lambda ten: hu(ten, 'nu_than'); sau, tr, vat = [], [], []; RUNG[h] = 0
    tv, tb, tl, td = s0[VE5], s0[BAY5], s0[LO5], s0[DAP5]
    th = tl + .2; tr_ = th + .65; tn = tr_ + 1.1; tx = tn + .36; tt = tx + .85      # hóa thân, rọi trăng, nắm tay, vỡ, tan về
    bay = em((t - tb - .1) / .7) * (1 - em((t - td) / .35)); lx, ly = LECH5[h][0] * bay, LECH5[h][1] * bay + (3 * np.sin(t * 4) if tl < t < td else 0)
    toi = .5 * em((t - tl) / .5) * (1 - em((t - td) / .5))      # trời tối lại lúc nữ thần hiện
    if toi > .01: P.alpha_composite(Image.new('RGBA', P.size, (8, 14, 40, round(255 * toi))))
    # 1. trận pháp: tự vẽ ra, sáng nhấp nháy, tắt sau khi bầy vỡ tan
    tam = cho(TAM5 * k_)
    if tv <= t < tt + .45:
        w = t - tv; a = H('tran_sang')[1 + int(w * 10) % 8] if t < tr_ else H('tran_tat')[1 + int(w * 10) % 12]      # vẽ ra: lộ dần theo vòng xoay của đầu trượng; lúc rọi trăng: tuần trăng đổi
        if w < .75: a = quet(a, w / .75)
        mo = (.95 - .6 * em((t - tr_ - .3) / .3)) * (1 - em((t - tt) / .45))      # mờ bớt lúc bầy hóa nước cho rõ từng con
        sau.append(lambda a=co(a, ZT5), mo=mo: giua(P, a, tam[0], tam[1], mo))
    # 2. người bay lên, hóa nữ thần, rọi trăng, nắm tay, tan về thành người
    a = None
    if th <= t < th + .65: a = H('hoa_' + h)[min(12, int((t - th) / .65 * 13))]
    elif th + .65 <= t < tr_ + .15: a = H('song_' + h)[1 + int(t * 10) % 8]
    elif tr_ + .15 <= t < tn: a = H('roi_' + h)[min(8, 1 + int((t - tr_ - .15) * 10))]
    elif tn <= t < tt: a = H('nam_' + h)[min(6, 1 + int((t - tn) / .42 * 7)) if t < tt - .2 else (7 if hx else 4) if t < tt - .1 else (8 if hx else 2)]
    elif tt <= t < td - .05: k = min(12, int((t - tt) / max(.1, td - .05 - tt) * 13)); a = H('tan_' + h)[k] if hx else H('hoa_' + h)[12 - k]      # xuống, lên: chạy ngược lúc hóa thân (tan_south còn quả cầu, tan_north lộ lưng)
    if a is not None: vat.append((Y + (1 if hy >= 0 else 400), lambda a=co(a, ZN5): dan(P, a, X + lx - a.width, Y + ly - 185 * ZN5 * 2)))
    else: vat.append((Y, lambda: dan(P, f[cur], X + lx - CH[0] * 2, Y + ly - CH[1] * 2)))
    # 3. ánh trăng rọi xuống lòng trận
    if tr_ + .2 <= t < tx + .3:
        a = nhuom_trang(H('trang_roi')[1 + int(t * 10) % 8]); mo = .42 * em((t - tr_ - .2) / .25) * (1 - em((t - tx) / .3)); b = a.getbbox() or (0, 0, a.width, a.height)
        sau.append(lambda a=co(a.crop(b), 300 / (2 * (b[2] - b[0])), 330 / (2 * (b[3] - b[1]))), mo=mo: giua(P, a, tam[0], tam[1] + 44 - a.height, mo))
    # 4. địch: đứng trong trận, hóa nước từ chân lên, rồi từng con vỡ tan (cỡ theo con đó)
    for j, (dx, dy) in enumerate(DICH5):
        p = (tam[0] + dx, tam[1] + dy); w = t - tx - .17 * j; nuo = em((t - tr_ - .35 - .1 * j) / .45)
        if LOAI5[j]: c = _ng5[{'east': 'east', 'south': 'north', 'north': 'south'}[h]]; bb = None
        else: c = _coc[[0, 1, 2][int(min(t, tr_ + .35 + .1 * j) * 5 + j) % 3]]; c = c.crop((8, 0, 88, 72)); bb = None
        if hx or (not LOAI5[j] and p[0] > X): c = c.transpose(Image.FLIP_LEFT_RIGHT)
        c = c.crop(c.getbbox())
        if w < 0:
            if nuo > 0:
                n = nuoc(c, t * .8 + j * .3); y = round(c.height * (1 - nuo)); m_ = Image.new('RGBA', c.size); m_.paste(c.crop((0, 0, c.width, y)), (0, 0)); m_.paste(n.crop((0, y, c.width, c.height)), (0, y)); c = m_
            vat.append((p[1], lambda c=c, p=p: day(P, c, p[0], p[1], 1., (0, 0, c.width, c.height))))
        elif w < .75:
            a = H_lt('no_tan')[min(10, 1 + int(w * 15))]; z = .35 + max(c.width, c.height) * 1.3 / 128; vat.append((p[1] + 1, lambda a=co(a, z), p=p, k=c.height, mo=1 - em((w - .45) / .3): giua(P, a, p[0], p[1] - k, mo)))
            b = lo('trung', w, 24, 'trang_tron')
            if b is not None: vat.append((p[1] + 2, lambda b=co(b, c.width / 110), p=p: giua(P, b, p[0], p[1] - 14)))
            if w < .1: RUNG[h] = 5
    [q_() for q_ in sau]; [q_() for _, q_ in sorted(vat, key=lambda x: x[0])]; [q_() for q_ in tr]


def H_lt(ten): return hu(ten, 'lan_trieu')


def g_luoi():
    if 'luoi' not in _m: _m['luoi'] = Image.open(g.KQ + 'trang_tron/luoi_52.png').convert('RGBA').crop(Image.open(g.KQ + 'trang_tron/luoi_52.png').getbbox())
    return _m['luoi']


CHIEU = {'1': ('kn1_trang_tron', 'Trăng Tròn Dần', trang_tron), '2': ('kn2_song_bang', 'Sóng Đóng Băng', song_bang), '3': ('kn3_lan_trieu', 'Lặn Triều', lan_trieu), '4': ('kn4_den_long', 'Đèn Lồng Trăng', den_long), '5': ('kn5_hoa_nuoc', 'Hóa Bóng Nước', hoa_nuoc)}
NHIP1 = {h: [.05] * 10 + [.05] * 11 + [.06] * 9 + [.05] * 9 + [.05] * 10 + [.07] * 9 + [.07] * 9 + [.6] for h in HU}
KH = {'1': ([('east', 900, 230, 500, 'ngang'), ('south', 620, 310, 400, 'xuống'), ('north', 620, 360, 640, 'lên')], 780)}
NHIP2 = {h: [.05] * 10 + [.06] * 9 + [.05] * 10 + [.06] * 9 + [.05] * 10 + [.07] * 9 + [.07] * 9 + [.6] for h in HU}
KH['2'] = ([('east', 1000, 160, 440, 'ngang'), ('south', 720, 360, 160, 'xuống'), ('north', 720, 360, 640, 'lên')], 700)
NHIP3 = {h: [.05] * 10 + [.06] * 27 + [.05] * 10 + [.07] * 9 + [.07] * 9 + [.6] for h in HU}
KH['3'] = ([('east', 950, 440, 430, 'ngang'), ('south', 720, 360, 300, 'xuống'), ('north', 720, 360, 400, 'lên')], 680)
NHIP4 = {h: [.06] * 30 + [.06] * 18 + [.05] * 10 + [.07] * 18 + [.06] * 9 + [.6] for h in HU}
KH['4'] = ([('east', 950, 180, 430, 'ngang'), ('south', 720, 360, 180, 'xuống'), ('north', 720, 360, 520, 'lên')], 620)
DUOI = {'1': .3, '2': .3, '3': .3, '4': .3, '5': .3}
NHIP5 = {h: [.05] * 10 + [.06] * 11 + [.05] * 10 + [.1] * 36 + [.06] * 9 + [.6] for h in HU}
KH['5'] = ([('east', 800, 190, 460, 'ngang'), ('south', 600, 300, 370, 'xuống'), ('north', 760, 430, 600, 'lên')], 700)


def dung(so):
    don, ten, ve = CHIEU[so]; B.clear(); NH = globals()['NHIP' + so]
    for h in HU: f = doc(f'gen_ai/don_moi/thuy_truong_nu/{don}/lan30/{h}/*.png'); gg = NH[h]; assert len(gg) == len(f), (h, len(gg), len(f)); B[h] = (f, gg, [sum(gg[:i]) for i in range(len(gg))])
    O, cao = KH[so]; A = []
    for k in range(int((max(sum(b[1]) for b in B.values()) + DUOI[so]) / DT)):
        W = Image.new('RGBA', (sum(o[1] for o in O), cao), (64, 78, 60, 255)); ox = 0
        for h, rg, X, Y, chu in O:
            P = Image.new('RGBA', (rg, cao)); ve(P, h, X, Y, k * DT); r = RUNG.get(h, 0); P = ImageChops.offset(P, round(r * (-1) ** k), round(r * .6 * (-1) ** (k // 2))) if r else P; W.alpha_composite(P, (ox, 0)); ImageDraw.Draw(W).text((ox + 12, 8), f'{ten} (trượng nữ), {chu}', font=F, fill='white'); ox += rg
        A.append(W.convert('RGB'))
    return A


if __name__ == '__main__':
    so = sys.argv[1]; A = dung(so); P = [a.quantize(230, dither=0) for a in A]; print(len(A))
    for e, ms in (('', 30), ('_cham', 90)): P[0].save(f'gen_ai/tong_hop/truong_nu_chieu{so}{e}.gif', save_all=True, append_images=P[1:], duration=ms, loop=0)
    if len(sys.argv) > 3:
        I = [int(x) for x in sys.argv[2].split(',')]; r = 1200 / A[0].width; hh = round(A[0].height * r); V = Image.new('RGB', (2400, (len(I) + 1) // 2 * hh))
        for j, a in enumerate(I): V.paste(A[min(a, len(A) - 1)].resize((1200, hh)), (j % 2 * 1200, j // 2 * hh))
        V.save(sys.argv[3])
