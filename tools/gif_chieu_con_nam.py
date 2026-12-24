"""Ảnh động 5 chiêu Mộc côn nam, 3 hướng, số đo theo máy quay thật. python tools/gif_chieu_con_nam.py 1 [khung soi, cách nhau dấu phẩy] [ảnh soi]"""
import glob, sys; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image, ImageChops, ImageDraw
import cung_nhin as cn
from gif_chieu_kiem_nam import doc, dan, F, DT, NG, SA, HU, HG
from gif_chieu_cung_nu import nho, giua, dep
KQ = 'gen_ai/ket_qua/moc/'; CH = (88, 144); DET = SA / NG      # chân trong khung 176; độ dẹt của mặt đất
B = {}; RUNG = {}


def mat_na(a, m): x = np.array(a); x[~m] = 0; return Image.fromarray(x)


def ngoc(a):      # lá về sắc ngọc dịu như trong tranh sóng gỗ
    x = np.array(a).astype(float); l = np.clip(x[..., :3] @ [.3, .59, .11] / 190, 0, 1)[..., None]; x[..., :3] = np.array([44, 104, 84]) * (1 - l) + np.array([196, 232, 190]) * l; return Image.fromarray(x.astype(np.uint8))


# chiêu 1: khung 7 bắt đầu vòng quét 1, 19 vòng quét 2, 29 đứng dậy, 33 chưởng đẩy ra
Q1, Q2, DAY, CHUONG = 7, 19, 29, 33; BAN = 4.6      # bán kính sóng gỗ (m)
_td = {}


def tao_dia(P, h, X, Y, t):
    if not _td:
        K = KQ + 'van_go/'; v = Image.open(K + 'vong.png').convert('RGBA'); w = np.array(v); w[(w[..., 2] < 130) & (np.arange(w.shape[1])[None] > 168) & (w[..., 0] > 150)] = 0; v = dep(Image.fromarray(w), 1.14, 1.14 * .86); yy, xx = np.mgrid[:v.height, :v.width]; cx, cy = 123.5 * 1.14, 75.5 * 1.14 * .86; r = 119 * 1.14
        _td.update(v=v, vc=(cx, cy), ro=np.hypot(xx - cx, (yy - cy) / DET) / r, moc=doc(K + 'song_thu0/*.png')[11::-1], tan=doc(K + 'song_tan0/*.png'), la=[[ngoc(nho(x, z)) for x in doc(K + 'la2_bay/*.png')[:8]] for z in (.36, .5)], so=np.random.default_rng(4).random((42, 6)), net={})
        q = Image.open(K + 'quet.png').convert('RGBA'); o = Image.new('RGBA', (256, 256), (0,) * 4); q = q.resize((256, round(148 / .61)), 0); o.paste(q, (128 - 118, 128 - round(75 / .61))); _td['q'] = o
    f, g, s0 = B[h]; cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0); a, b, c, d = s0[Q1], s0[Q2], s0[DAY], s0[CHUONG]; u = t - d + 1e-6; lop = _td
    RUNG[h] = 5 * (1 - u / .2) if 0 <= u < .2 else 0
    vong = 0 if t < a else (t - a) / (b - a) if t < b else 1 + (t - b) / (c - b)      # số vòng côn đã quét
    def van():      # vân gỗ loang từ chân ra, quét tới đâu vòng mọc tới đó, chưởng ra thì loang hết rồi tan từ trong
        if t < a: return
        R = .52 * vong if vong < 1 else .52 + .22 * min(1, vong - 1); R = R if u < 0 else min(.94, .74 + u / .13 * .2); r0 = 0 if u < .42 else (u - .42) / .5 * 1.12
        if r0 < R: m = (lop['ro'] < R) & (lop['ro'] >= r0); dan(P, mat_na(lop['v'], m), X - 2 * lop['vc'][0], Y - 8 - 2 * lop['vc'][1], .92)
    def net(truoc):      # nét cọ chạy theo đầu côn: vòng 1 hẹp, vòng 2 rộng; nửa sau lưng vẽ trước, nửa trước vẽ sau
        for n, (p, q, r) in enumerate(((a, b, 66), (b, c + .04, 108))):
            v = t - p
            if not 0 <= v < q - p + .10: continue
            goc = (180 if h == 'north' else 0) + 360 * min(1.15, v / (q - p)); k = (n, round(goc / 5) * 5 % 360)
            if k not in lop['net']:
                o = lop['q'].rotate(-(k[1] - 318), Image.NEAREST); z = r / 112; o = dep(o, z, z * DET); w = np.array(o); m = np.arange(o.height)[:, None] >= o.height // 2; lop['net'][k] = [Image.fromarray(np.where(s[..., None], w, 0).astype(np.uint8)) for s in (~m, m)]
            giua(P, lop['net'][k][truoc], X, Y - 14, min(1, v / .08, (q - p + .10 - v) / .10))
    def song(truoc):
        if u < 0: return
        k = int(u * 60); im = lop['moc'][k] if k < 12 else lop['tan'][int((u - .2) * 20)] if (u - .2) * 20 < 16 else None
        if im is None: return
        z = BAN * NG / 2 / 117 * (.55 + .45 * min(1, u / .2) ** .6 + .05 * max(0, u - .2)); cy = 118; w = np.array(im); m = np.arange(im.height)[:, None] >= cy; w = np.where((m if truoc else ~m)[..., None], w, 0).astype(np.uint8); im = nho(Image.fromarray(w), z); dan(P, im, X - 2 * 130 * z, Y - 2 * cy * z)
    def la(truoc):      # lá bồ đề: ít lá cuốn theo vòng quét, nhiều lá tung ra khi sóng bung
        for i, (k, r, e, s, q, j) in enumerate(lop['so']):
            if i < 10:
                v = t - a - .25 * k; T = d - a - .25 * k + .05
                if not 0 <= v < T: continue
                goc = 2 * np.pi * (i * .382 + v * 1.5); R = (55 + 95 * r) * (.6 + .4 * vong / 2); x, y = R * np.cos(goc), R * np.sin(goc) * DET; y0 = y; y -= 16 + 70 * e * v / T; mo = min(1, v / .1)
            else:
                v = u - .04 - .08 * k; T = .7 + .6 * s
                if not 0 <= v < T: continue
                goc = 2 * np.pi * (i * .618); p = 1 - np.exp(-v * 3.4); R = 50 + (120 + 130 * r) * p; goc += .7 * p; x, y = R * np.cos(goc), R * np.sin(goc) * DET; y0 = y; y -= (60 + 150 * e) * p * np.exp(-v * .9) - 70 * v * v; mo = min(1, (T - v) / .2)
            if (y0 >= 0) == bool(truoc): giua(P, lop['la'][i % 3 == 0][int(v * 13 + i) % 8], X + x, Y + y, mo)
    van(); net(0); song(0); la(0); dan(P, f[cur], X - CH[0] * 2, Y - CH[1] * 2); net(1); song(1); la(1)


def thu(a, z):      # thu nhỏ mà vẫn giữ nét mảnh
    x = np.array(a).astype(float); x[..., :3] *= x[..., 3:] / 255; w, h = max(1, round(a.width * z)), max(1, round(a.height * z)); k = np.stack([np.array(Image.fromarray(x[..., i].astype(np.float32)).resize((w, h), Image.BOX)) for i in range(4)], 2)
    k[..., :3] /= np.maximum(k[..., 3:], 1) / 255; k[..., 3] = np.where(k[..., 3] > 90, 255, 0); return Image.fromarray(k.clip(0, 255).astype(np.uint8))


# chiêu 2: khung bắt đầu 3 nhịp vung và lúc gác côn; nhịp: (góc đầu, góc cuối trên mặt đất, cỡ cành); 0 = phải, 90 = về phía người xem
PB = (5, 11, 17, 23); VUNG = {'east': [(200, -15, .40), (-30, 200, .54), (205, 0, .74)], 'south': [(200, -15, .40), (-20, 195, .54), (215, 90, .74)], 'north': [(-20, -195, .40), (-200, 15, .54), (-325, -90, .74)]}
_pb = {}


def phong_ba(P, h, X, Y, t):
    if not _pb:
        from scipy import ndimage
        K = KQ + 'canh_tung/'; b = np.array(Image.open(K + 'bao.png').convert('RGBA')); l, n = ndimage.label(b[..., 3] > 0, structure=np.ones((3, 3))); kim = []
        for i, o in enumerate(ndimage.find_objects(l)):      # lá kim lẻ lấy từ chính tranh dòng lá
            c = b[o].copy(); m = l[o] == i + 1
            if 6 <= max(m.shape) <= 12 and m.sum() <= 14 and c[m][:, :3].mean() > 120: c[~m] = 0; g = np.argwhere(m); kim.append((Image.fromarray(c), np.degrees(np.arctan2(np.ptp(g[:, 0]), np.ptp(g[:, 1])) * (1 if np.polyfit(g[:, 1], g[:, 0], 1)[0] > 0 else -1)) if np.ptp(g[:, 1]) else 90.))
        _pb.update(kim=kim, goc={'r': (0, 94), 'd': (58, 0), 'u': (54, 126)}, bo={'r': doc(K + 'canh_tan1/*.png'), 'd': doc(K + 'xuong_tan1/*.png'), 'u': doc(K + 'len_tan1/*.png')}, chay=doc(K + 'bao_chay2/*.png')[1:13], tan=doc(K + 'bao_tan1/*.png')[:15], so=np.random.default_rng(6).random((260, 6)), nho={}); q = Image.open(K + 'quet.png').convert('RGBA').resize((256, round(148 / .63)), 0); _pb['q'] = Image.new('RGBA', (270, 270)); _pb['q'].paste(q, (135 - 128, 135 - round(74 / .63))); assert len(kim) > 5
    f, g, s0 = B[h]; hx, hy = HG[h]; G_ = NG if hx else SA; cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0); T = [s0[i] for i in PB]; em = lambda v: min(1, max(0, v)) ** 2 * (3 - 2 * min(1, max(0, v)))
    di = lambda t: .35 * em((t - T[0]) / .2) + .35 * em((t - T[1]) / .2) + .5 * em((t - T[2]) / .25); x0, y0 = X + hx * di(t) * G_, Y + hy * di(t) * G_; sau, truoc = [], []; DAI = [.21, .22, .27]
    RUNG[h] = max([k * (1 - (t - T[i] - DAI[i] * .6) / d) for i, k, d in ((0, 1.5, .1), (1, 2.5, .12), (2, 6, .2)) if 0 <= t - T[i] - DAI[i] * .6 < d], default=0)
    def canh(goc, z, k, mo, Q):      # một cành tùng gốc ở ngang hông, chĩa theo góc trên mặt đất
        a = np.radians(goc); dx, dy = np.cos(a), np.sin(a) * DET; m = np.degrees(np.arctan2(dy, dx)); c, s = np.cos(a), np.sin(a); e = 'r' if abs(c) > .62 else 'd' if s > 0 else 'u'
        lat = e == 'r' and c < 0; q = (m if not lat else (180 - m if m > 0 else -180 - m)) if e == 'r' else (m - 90 if e == 'd' else m + 90); q = round(q * (.8 if e == 'r' else .9) / 5) * 5; key = (e, k, z, q, lat)
        if key not in _pb['nho']:
            z = z * (1.3 if e == 'u' else 1); im = thu(_pb['bo'][e][k], z); gx, gy = _pb['goc'][e][0] * z, _pb['goc'][e][1] * z; R = int(np.hypot(im.width, im.height)) + 4; o = Image.new('RGBA', (2 * R, 2 * R)); o.paste(im, (round(R - gx), round(R - gy))); o = o.rotate(-q, Image.NEAREST); _pb['nho'][key] = o.transpose(0) if lat else o
        o = _pb['nho'][key]; x, y = x0 + dx * 14, y0 - 46 + dy * 14; (truoc if s > .2 else sau).append(lambda: giua(P, o, x, y, mo))
    for i, (a, b, z) in enumerate(VUNG[h]):
        v = t - T[i] + .02; p = v / DAI[i]
        if v < 0: continue
        if p < 1: canh(a + (b - a) * (1 - (1 - p) ** 1.6), z, 0, min(1, v / .05), 0)
        else:
            w = v - DAI[i] - (.10 if i == 2 else 0); k = max(0, int(w * (26 if i == 2 else 42)))
            if k < 13: canh(b, z, k, 1, 0)
    for i, (a, b, z) in enumerate(VUNG[h]):      # nét cọ lá kim chạy theo cành
        v = t - T[i] + .02; p = v / DAI[i]
        if not 0 <= v < DAI[i] + .14: continue
        q = round((a + (b - a) * (1 - (1 - min(p, 1)) ** 1.6) + np.sign(b - a) * 40 * max(0, p - 1)) / 5) * 5; key = ('q', i, q % 360)
        if key not in _pb['nho']:
            o = _pb['q'] if b > a else _pb['q'].transpose(1); o = o.rotate(-(q - (322 if b > a else 38)), Image.NEAREST); zz = 256 * z * .80 / 104; o = np.array(dep(o, zz, zz * DET)); m = np.arange(o.shape[0])[:, None] >= o.shape[0] // 2; _pb['nho'][key] = [Image.fromarray(np.where(k[..., None], o, 0).astype(np.uint8)) for k in (~m, m)]
        mo = min(1, v / .06, (DAI[i] + .14 - v) / .14) * .9; o = _pb['nho'][key]; sau.insert(0, lambda o=o, mo=mo: giua(P, o[0], x0, y0 - 30, mo)); truoc.insert(0, lambda o=o, mo=mo: giua(P, o[1], x0, y0 - 30, mo))
    def kim(x, y, vx, vy, i, mo, Q):
        im, a = _pb['kim'][i % len(_pb['kim'])]; q = round((np.degrees(np.arctan2(vy, vx)) - a) / 10) * 10; k = ('k', i % len(_pb['kim']), q % 360)
        if k not in _pb['nho']: _pb['nho'][k] = im.rotate(-q, Image.NEAREST, expand=True)
        Q.append(lambda: giua(P, _pb['nho'][k], x, y, mo))
    for j, (k, r, e, s, q, o) in enumerate(_pb['so']):
        i = 0 if j < 36 else 1 if j < 86 else 2 if j < 150 else 3
        if i < 3:      # lá kim văng theo đường quét
            a, b, z = VUNG[h][i]; v = t - T[i] - DAI[i] * k; L = .28 + .3 * s
            if not 0 <= v < L: continue
            g0 = np.radians(a + (b - a) * (1 - (1 - k) ** 1.6)); R = 512 * z * (.45 + .55 * r); d = np.sign(b - a); u = 1 - np.exp(-v * 5); th = lambda u: (R * (1 + .12 * u) * np.cos(g0 + d * .7 * u), (R * (1 + .12 * u) * np.sin(g0 + d * .7 * u)) * DET)
            (x, y), (x2, y2) = th(u), th(u + .05); kim(x0 + x, y0 - 40 + y + 30 * v * e, x2 - x, y2 - y, j, min(1, (L - v) / .12), truoc if y > 0 else sau)
        else:      # bão lá kim cuốn về phía địch
            v = t - T[2] - DAI[2] - .04 - .45 * k; L = .5 + .35 * s
            if not 0 <= v < L: continue
            D = lambda v: (60 + 380 * (1 - np.exp(-v * 2.6)) * (.7 + .5 * r), (e - .5) * (90 + 190 * (1 - np.exp(-v * 2.6))) + 22 * np.sin(v * 9 + j)); n = lambda v: (hx * D(v)[0] + (hx == 0) * D(v)[1], hy * D(v)[0] * .74 + (hx != 0) * D(v)[1] * .75)
            (x, y), (x2, y2) = n(v), n(v + .02); kim(x0 + x, y0 - 46 + y, x2 - x, y2 - y, j, min(1, v / .06, (L - v) / .15), sau if hy < 0 else truoc)
    w = t - T[2] - DAI[2] - .02      # dòng lá lớn tuột khỏi cành, cuộn tới trước rồi rã
    if w > 0:
        k = int((w - .34) * 20); im = _pb['chay'][int(w * 26) % 12] if k < 0 else _pb['tan'][k] if k < 15 else None
        if im:
            key = ('b', k if k >= 0 else -1 - int(w * 26) % 12)
            if key not in _pb['nho']: _pb['nho'][key] = thu(im, .86)
            o = _pb['nho'][key]; hien = min(1, w / .16)
            if hien < 1: m = np.zeros((o.height, o.width), bool); m[:, :round(o.width * hien)] = True; o = mat_na(o, m)
            q = 1 - np.exp(-w * 2.2); d = (190 + 190 * q) if hx else (112 + 125 * q); (sau if hy < 0 else truoc).append(lambda: giua(P, o, x0 + hx * d, y0 - 46 + hy * d))
    [c() for c in sau]; dan(P, f[cur], x0 - CH[0] * 2, y0 - CH[1] * 2); [c() for c in truoc]


# chiêu 3: cọc dưới chân (m phía trước, cao m); khung: 4 bật lên, 13 / 22 / 31 đáp cọc 2-3-4, 38 hất côn, 47 bắt đầu hạ
CC = [(.45, 1.1), (1.65, 2.0), (2.85, 3.0), (4.05, 4.0)]; CAO = 45.7
QUANH = [(-2.5, .3, 2.6), (-1.5, -2.1, 3.2), (-1.4, 2.3, 2.3), (.2, -3.0, 2.7), (.3, 2.9, 2.2), (1.7, -1.8, 3.5), (1.8, 2.0, 2.8), (2.9, .2, 3.1)]      # trận cọc quanh cọc cao (ngang, sâu, cao) theo mét
_dm = {}; _chan = {}; _ngang = {}


def dap_moc(P, h, X, Y, t):
    if not _dm:
        K = KQ + 'coc_go/'; V = KQ + 'van_go/'; z = .64
        _dm.update(coc=[thu(Image.open(K + f'coc{i}.png').convert('RGBA'), z) for i in range(4)], tru=thu(Image.open(K + 'tru1.png').convert('RGBA'), .80), tan1=[thu(x, z) for x in doc(K + 'coc1_tan/*.png')[:10]], chan=[[thu(x, q) for x in doc(K + 'chan_tan/*.png')[:10]] for q in (.62, 1.5)],
                   thu=[thu(x, .88) for x in doc(K + 'xoan_thu/*.png')[10::-1]], bay=[thu(x, .88) for x in doc(K + 'xoan_bay/*.png')[1:13]], tan=[thu(x, .88) for x in doc(K + 'xoan_tan/*.png')[8:14]], la=[[ngoc(nho(x, q)) for x in doc(V + 'la2_bay/*.png')[:8]] for q in (.36, .5)], so=np.random.default_rng(9).random((46, 6)))
        for k in ('coc', 'tan1'): _dm[k] = [x.crop((0, next(i for i in range(x.height) if np.array(_dm[k][0 if k == 'tan1' else j])[i, :, 3].any()), x.width, x.height)) for j, x in enumerate(_dm[k])]
        a = _dm['tru']; b = a.getbbox(); _dm['tru'] = a.crop((0, b[1], a.width, a.height))
    f, g, s0 = B[h]; hx, hy = HG[h]; G_ = NG if hx else SA; cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0); L = [s0[4] + .10, s0[13], s0[22], s0[31]]; BUNG, HA, HET = s0[38], s0[47], s0[51]; BAY_ = .20; em = lambda p: (lambda q: q * q * (3 - 2 * q))(min(1, max(0, p)))
    u = t - BUNG + 1e-6; ha = em((t - HA) / (HET - HA)); ve = []
    nay = lambda v, T=.13: 0 if v <= 0 else min(1, v / T) ** .6 * (1 + .12 * np.sin(min(1, max(0, (v - T) / .14)) * np.pi))      # vọt lên, quá đà rồi về
    len_ = lambda v: min(1, max(0, v) / .13) ** .6      # cọc dưới chân: lên thẳng, không quá đà, chân luôn chạm mặt cọc
    # người: trượt theo cọc / bay cung giữa hai cọc
    m, c = 0., 0.
    if t >= s0[4]:
        m, c = CC[0][0] * em((t - s0[4]) / .1), CC[0][1] * len_(t - s0[4] + .02)
        for i in range(3):
            p = (t - L[i + 1] + BAY_) / BAY_
            if p > 0: q = min(1, p); a, b = CC[i], CC[i + 1]; m = a[0] + (b[0] - a[0]) * q; c = a[1] + (b[1] - a[1]) * q + 1.15 * 4 * q * (1 - q) * .6
            w = t - L[i + 1]
            if 0 < w < .16: c -= .14 * np.sin(w / .16 * np.pi)
    bay = max([np.sin(np.pi * (t - L[i + 1] + BAY_) / BAY_) for i in range(3) if 0 < t - L[i + 1] + BAY_ < BAY_], default=0)
    if h not in _chan: _chan[h] = [int(np.where((np.array(q)[..., 3] > 0)[:, 70 * np.array(q).shape[1] // 176:106 * np.array(q).shape[1] // 176].sum(1) >= 3 * np.array(q).shape[1] // 176)[0][-1]) * 176 / np.array(q).shape[0] for q in f]
    ban = _chan[h][cur] * (1 - bay) + 137 * bay
    if h not in _ngang:      # bàn chân lệch khỏi tâm bao nhiêu (làm mượt) để chân luôn đặt giữa mặt cọc
        w = []
        for q in f:
            a = np.array(q)[..., 3] > 0; k = a.shape[1] // 176; a[:, :66 * k] = 0; a[:, 110 * k:] = 0; b = np.where(a.sum(1) >= 3 * k)[0][-1]; w.append(np.where(a[b - 4 * k:b + 1].any(0))[0].mean() / k - 88)
        for _ in range(2): w = [(w[max(0, i - 1)] + 2 * w[i] + w[min(len(w) - 1, i + 1)]) / 4 for i in range(len(w))]
        _ngang[h] = w
    c *= 1 - ha; lech = -2 * _ngang[h][cur] * (1 - bay) * min(1, c / .5) if cur >= 4 else 0; ha_chan = (14 + (CH[1] - ban) * 2) * min(1, c / .5) if cur >= 4 else 0; x0, y0 = X + hx * m * G_, Y + hy * m * G_
    RUNG[h] = max([k * (1 - (t - q) / d) for q, k, d in [(s0[4], 2, .1)] + [(L[i], 1.8, .1) for i in (1, 2, 3)] + [(BUNG + .05, 6, .22)] if 0 <= t - q < d], default=0)
    def coc(x, y, cao, im, H, lech=0):      # cọc ló khỏi đất tới độ cao H (m); gốc bị đất che
        n = min(im.height, int((H * CAO + 8 * min(1, H / .25)) / 2))
        if n <= 3: return
        o = np.array(im.crop((0, 0, im.width, n))); q = np.where(o[..., 3].any(0))[0]; g0, r0 = (q[0] + q[-1]) / 2, (q[-1] - q[0]) / 2 + .6; e = np.sqrt(np.clip(1 - ((np.arange(im.width) - g0) / r0) ** 2, 0, 1)); o[np.arange(n)[:, None] > n - 1 - r0 * .5 * (1 - e)[None]] = 0; o = Image.fromarray(o)      # gốc cong theo mặt đất
        ve.append((y, lambda: dan(P, o, x - im.width, y - 2 * n + 4 + r0 * .5)))
    def chan_(x, y, v, to=0):
        k = int(v * 22)
        if v < 0 or k >= 10: return
        im = _dm['chan'][to][k]; w = np.array(im); r = np.arange(im.height)[:, None] >= im.height // 2; A = [Image.fromarray(np.where(q[..., None], w, 0).astype(np.uint8)) for q in (~r, r)]
        ve.append((y - 2, lambda: giua(P, A[0], x, y))); ve.append((y + 2, lambda: giua(P, A[1], x, y)))
    for i, (d, cao) in enumerate(CC):
        x, y = X + hx * d * G_, Y + hy * d * G_; moc = (s0[4] - .02) if i == 0 else L[i] - .13; v = t - moc
        if v <= 0: continue
        H = cao * len_(v) * (1 - (em((t - L[i + 1] - .28) / .22) if i < 3 else ha))
        dip = .14 * np.sin(min(1, max(0, (t - L[i]) / .16)) * np.pi) if i else 0
        coc(x, y, cao, _dm['tru'] if i == 3 else _dm['coc'][(0, 2, 3)[i]], max(0, H - dip)); chan_(x, y, v)
    cx, cy = X + hx * CC[3][0] * G_, Y + hy * CC[3][0] * G_
    for i, (dx, dy, cao) in enumerate(QUANH):      # trận cọc phóng lên
        v = u - .03 - .018 * i; x, y = cx + dx * NG, cy + dy * SA
        if v <= 0: continue
        j = i % 4; w = v - .62
        if j == 1 and w > 0: k = int(w * 24); (k < 10) and coc(x, y, cao, _dm['tan1'][k], cao)
        else: coc(x, y, cao, _dm['coc'][j], cao * nay(v, .11) * (1 - em(w / .28)))
        chan_(x, y, v)
    chan_(cx, cy, u, 1)
    if u > 0:      # gió xoắn vân gỗ bốc quanh cọc cao: nửa dưới ôm trước cọc, nửa trên sau lưng
        k = int(u * 40); im = None if k < 2 else _dm['thu'][k] if k < 11 else _dm['bay'][int((u - .275) * 24) % 12] if u < .70 else _dm['tan'][int((u - .70) * 20)] if (u - .70) * 20 < 6 else None
        if im: G0 = round(im.height * .60); ve.append((cy - 1, lambda: dan(P, im.crop((0, 0, im.width, G0)), cx - .86 * im.width, cy - 2 * im.height + 8))); ve.append((cy + 1, lambda: dan(P, im.crop((0, G0, im.width, im.height)), cx - .86 * im.width, cy - 2 * im.height + 8 + 2 * G0)))
    for i, (k, r, e, s, q, o) in enumerate(_dm['so']):      # lá cuốn lên theo gió rồi rơi
        v = u - .03 - .22 * k; T = .7 + .55 * s
        if not 0 <= v < T: continue
        goc = 2 * np.pi * (i * .618) + 3.2 * (1 - np.exp(-v * 2)); R = 40 + (60 + 120 * r) * (1 - np.exp(-v * 2.5)); x, y = cx + R * np.cos(goc), cy + R * np.sin(goc) * DET; z = (120 + 260 * e) * (1 - np.exp(-v * 3.2)) - 90 * v * v
        if abs(x - x0) < 64 and -30 < y0 - c * CAO - (y - max(0, z)) < 190: y = min(y, y0 - 1); z = z - (cy + R * np.sin(goc) * DET - y)      # lá ngang người thì bay sau lưng, không che mặt
        ve.append((y, lambda x=x, y=y, z=z, i=i, mo=min(1, (T - v) / .2, v / .05): giua(P, _dm['la'][i % 3 == 0][int(v * 13 + i) % 8], x, y - max(0, z), mo)))
    ve.append((y0 + .5, lambda: dan(P, f[cur], x0 + lech - CH[0] * 2, y0 - c * CAO + ha_chan - CH[1] * 2)))
    for _, w in sorted(ve, key=lambda q: q[0]): w()


# đòn Hầu Vương cũ (4cu), chất liệu cho chiêu 5: khung 5 bật khỏi đất, 9 bung chân, 21 đá trúng, 23 chạm đất
_bv = {}; XA4 = 5.0
# Bạch Viên Hầu Vương (gen_ai/ket_qua/moc/hau_vuong): hien = nét cọ gom lại thành người; cho = giơ bổng bắt ấn; da = chuyển sang phi cước; giu = giữ dáng đá; tan = vỡ thành nét cọ
VUONG = {'hien': {'east': ('tA13', [12, 11, 10, 9, 8, 7, 6]), 'south': ('tA2', [14, 13, 12, 11, 10, 9, 8, 7, 6]), 'north': ('tA14', [12, 11, 10, 9, 5, 4, 3, 2])},
         'cho': {h: ('bA1', list(range(8))) for h in HU}, 'da': {'east': ('dc2', [1, 2, 3, 4, 5, 6, 7]), 'south': ('dc1', [1, 2, 3, 4, 5, 6, 7]), 'north': ('dc2', [1, 2, 3, 4, 5, 6, 8])}, 'giu': {h: ('bB1', list(range(8))) for h in HU},
         'tan': {'east': ('tB3', [8, 9, 10, 11, 12]), 'south': ('tB3', [6, 7, 8, 9, 10, 11]), 'north': ('tB14', [8, 9, 10, 11, 12])}}


def hau_vuong(h): return {k: [(lambda a: a if k in ('hien', 'tan') else cn.khoi_lon(a))(Image.open(f'{KQ}hau_vuong/{v[h][0]}_{h}/{i:02d}.png').convert('RGBA')) for i in v[h][1]] for k, v in VUONG.items()}


def bach_vien(P, h, X, Y, t):
    if not _bv:
        K = KQ + 'bach_vien/'; la = lambda x: [Image.open(q).convert('RGBA') for q in sorted(glob.glob(K + x + '/*.png'))]
        _bv.update(vuong={h: hau_vuong(h) for h in HU}, no=[[thu(la('to1_tan')[i], z * q) for i, q in ((6, .80), (5, .86), (4, .92), (3, .96), (3, 1.), (3, 1.03), (4, 1.05), (5, 1.07), (6, 1.08), (7, 1.09))] for z in (.36, .70)],
                   chan=[thu(x, .5) for x in doc(KQ + 'coc_go/chan_tan/*.png')[:10]], la=[[ngoc(nho(x, q)) for x in doc(KQ + 'van_go/la2_bay/*.png')[:8]] for q in (.36, .5)], so=np.random.default_rng(4).random((26, 5)))
    f, g, s0 = B[h]; hx, hy = HG[h]; G_ = NG if hx else SA; cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0); C = 45.7; em = lambda p: (lambda q: q * q * (3 - 2 * q))(min(1, max(0, p))); ve = []
    BAT, TRUNG, DAT = s0[5], s0[21], s0[23]; TV = TRUNG + .15      # TV: vượn đá trúng
    p = min(1, max(0, (t - BAT) / (DAT - BAT))); m = XA4 * (.75 * p + .25 * p * p); c = 2.0 * 4 * p * (1 - p); x0, y0 = X + hx * m * G_, Y + hy * m * G_
    RUNG[h] = max([k * (1 - (t - q) / d) for q, k, d in ((TRUNG, 3, .12), (TV, 6, .2)) if 0 <= t - q < d], default=0)
    k = int((t - s0[3]) * 24)
    if 0 <= k < 10: ve.append((Y - 1, lambda bui=_bv['chan'][k]: giua(P, bui, X + (hx * 26 if hx else (44 if h == 'south' else -44)), Y - 14)))      # côn chống xuống đất
    def no(m1, v, to):      # nét cọ bung trên đất
        i = int(v * 33.4) if v < .12 else 4 + int((v - .12) * 16)      # khung 0-2 của hình bị cắt ở mép nên chỉ dùng từ khung 3
        if v >= 0 and i < 10: ve.append((-1, lambda: giua(P, _bv['no'][to][i], X + hx * m1 * G_, Y + hy * m1 * G_)))
    no(XA4 + 1.0, t - TRUNG, 0); no(XA4 + (3.4 if hx else 1.9), t - TV, 1)
    # Hầu Vương: nét cọ gom lại hiện ra sau lưng, bay theo cung cao hơn, đá tiếp một nhịp rồi vỡ thành nét cọ tan đi
    d0, h0, d1, h1 = {'east': (-1.2, 4.2, XA4 + 1.0, 4.5), 'south': (-1.2, 4.3, XA4 - .4, 4.8), 'north': (.9, 3.8, XA4 + 1.6, 4.0)}[h]; HIEN = s0[2]; v = t - HIEN
    if v >= 0:
        q = em((t - s0[5] + .05) / (TV - s0[5] + .05)); q = .5 * q + .5 * min(1, max(0, (t - s0[5] + .05) / (TV - s0[5] + .05))); u = t - TV; mv = d0 + (d1 - d0) * q + (.7 * (1 - np.exp(-u * 3)) if u > 0 else 0); hv = h0 + (h1 - h0) * q + 1.3 * 4 * q * (1 - q) + (.5 * max(0, u - .25) if u > 0 else 0)
        V = _bv['vuong'][h]; n = len(V['hien']); i = int(v * 20); w = t - (TV - len(V['da']) * .045)
        im = V['hien'][i] if i < n else V['cho'][int((v - n / 20) * 16) % 8] if w < 0 else V['da'][int(w / .045)] if w / .045 < len(V['da']) else V['giu'][int(u * 16) % 8] if u < .42 else V['tan'][int((u - .42) * 15)] if (u - .42) * 15 < len(V['tan']) else None
        ro = min(1, .35 + .3 * i) if i < n else 1 if u < .42 else min(1, max(.15, (len(V['tan']) - (u - .42) * 15) / 2.5))      # mờ dần ở hai đầu, không để lông trĩ lơ lửng một mình
        if im: ve.append((y0 - 1, lambda: giua(P, im, X + hx * mv * G_, Y + hy * mv * G_ - hv * C, ro)))
    cx, cy = X + hx * (XA4 + 3.0) * G_, Y + hy * (XA4 + 1.9) * G_
    for i, (a, r, e, s, q) in enumerate(_bv['so']):      # lá ngọc bị gió cước hất lên
        v = t - TV - .04 * s; T = .65 + .5 * s
        if not 0 <= v < T: continue
        goc = 2 * np.pi * a + 1.6 * v; R = 55 + 70 * r + (30 + 70 * r) * (1 - np.exp(-v * 3.5)); x, y = cx + R * np.cos(goc), cy + R * np.sin(goc) * DET; z = (70 + 170 * e) * (1 - np.exp(-v * 3.5)) - 110 * v * v
        ve.append((min(y, y0 - 1) if abs(x - x0) < 60 else y, lambda x=x, y=y, z=z, i=i, mo=min(1, (T - v) / .2, v / .05): giua(P, _bv['la'][i % 3 == 0][int(v * 13 + i) % 8], x, y - max(0, z), mo)))
    ve.append((y0 + .5, lambda: dan(P, f[cur], x0 - CH[0] * 2, y0 - c * C - CH[1] * 2)))
    for _, w in sorted(ve, key=lambda q: q[0]): w()


# chiêu 4 Thiên Ảnh Phách Sơn: 5 quạt bóng côn xòe, 16 / 25 / 37 côn chạm đất, 30 nhảy vọt
_ta = {}
DON4 = [(16, .6, 2.1, .50), (25, 1.5, 3.4, .68), (37, 3.3, 5.6, 1.0)]      # (khung trúng, người tiến tới đâu, chỗ trúng, cỡ vầng trăng), mét


def thien_anh(P, h, X, Y, t):
    if not _ta:
        K = KQ + 'thien_anh/'; la = lambda x: [Image.open(q).convert('RGBA') for q in sorted(glob.glob(K + x + '/*.png'))]
        _ta.update(mo=la('quat_mo1')[10::-1], tho=[la('quat_mo1')[i] for i in (0, 0, 1, 1, 2, 2, 1, 1)], bo=la('quat_bo1')[2:12], khep=la('quat_mo1')[1:12], nt=la('nguyet_tan2')[:12], thu={'L': la('nuiL_thu1')[11::-1], 'M': la('nuiM_thu2')[11::-1]}, tan={'L': la('nuiL_tan2')[:16], 'M': la('nuiM_tan2')[:13]},
                   day={'L': 239, 'M': 147}, gx={'L': 132, 'M': 78}, nho={}, bui=doc(KQ + 'coc_go/chan_tan/*.png')[:10])
    f, g, s0 = B[h]; hx, hy = HG[h]; G_ = NG if hx else SA; C = 45.7; cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0); em = lambda p: (lambda q: q * q * (3 - 2 * q))(min(1, max(0, p))); ve = []; nhot = lambda k, z, im: _ta['nho'].setdefault((k, round(z, 2)), thu(im, z) if z != 1 else im)
    T = [s0[d[0]] for d in DON4]; m = .6 * em((t - s0[13]) / (T[0] - s0[13])) + .9 * em((t - s0[18]) / (T[1] - s0[18])); p = min(1, max(0, (t - s0[30]) / (T[2] - s0[30]))); m += 1.8 * p; c = 2.3 * 4 * p * (1 - p) * (1 + .35 * (p - .5)); x0, y0 = X + hx * m * G_, Y + hy * m * G_
    RUNG[h] = max([k * (1 - (t - q) / d) for q, k, d in zip(T, (2, 3.5, 8), (.12, .15, .28)) if 0 <= t - q < d], default=0)
    # quạt bóng côn sau lưng: xòe ra, khép mở nhè nhẹ như đuôi công, cú ba thì gập theo côn
    v = t - s0[5]; w = t - s0[34]; k = None
    if v >= 0:
        if v < .40: k = ('mo', int(v / .40 * 11))
        elif w < 0: k = ('tho', int((v - .40) * 11) % 8)
        elif hx: k = ('bo', int(w / .022)) if w / .022 < 10 else None
        else: k = ('khep', int(w / .020)) if w / .020 < 11 else None
    if k: z = .80; im = nhot(k, z, _ta[k[0]][k[1]]); ve.append((y0 - 3, lambda im=im, z=z, mo=1 if k[0] != 'mo' else min(1, .4 + v * 4): dan(P, im, x0 - 2 * 128 * z, y0 - c * C - 84 - 2 * 180 * z, mo)))
    # vầng trăng nét cọ theo đầu côn: hiện dần theo góc rồi khô đi
    for i, (kh, _, _, z) in enumerate(DON4):
        bat = T[i] - (.10 if i < 2 else .13); v = t - bat; D_ = T[i] + .02 - bat; HO = .06 if i < 2 else .14
        if v < 0: continue
        j = 0 if v < D_ + HO else 2 + int((v - D_ - HO) * (28 if i < 2 else 20))
        if j > 11: continue
        key = ('ng', i, j, round(min(1, v / D_), 1), h)
        if key not in _ta['nho']:
            a = np.array(_ta['nt'][j]); yy, xx = np.mgrid[:256, :256]; goc = (np.degrees(np.arctan2(yy - 128, xx - 128)) + 180) % 360      # 0 = trái, tăng theo chiều kim đồng hồ: trên, phải, dưới
            a[(goc > 20 + 330 * min(1, v / D_)) | ((h == 'south') & (goc < 36))] = 0; o = Image.fromarray(a)
            if hx: o = thu(o.rotate(64, Image.NEAREST), z)
            else: o = thu(o.rotate(82, Image.NEAREST) if h == 'north' else o, z); o = o.resize((round(o.width * .46), o.height), Image.NEAREST); o = o.transpose(0) if h == 'north' else o
            if hx: b = np.array(o); b[round(o.height / 2 + 38 + 4):] = 0; o = Image.fromarray(b)      # không chui xuống đất
            _ta['nho'][key] = o
        o = _ta['nho'][key]; xm = X + hx * DON4[i][1] * G_; ym = Y + hy * DON4[i][1] * G_; cy = ym - 76 - (0 if hx else (z * 92 if h == 'north' else -z * 30)); ve.append((ym - 1.5, lambda o=o, xm=xm, cy=cy, mo=1 if j < 8 else .8: giua(P, o, xm, cy, mo)))
    # núi mực: trồi lên, đứng một nhịp, tan thành sương mực
    def nui(x, y, loai, z, v, giu):
        if v < 0: return
        n = len(_ta['thu'][loai]); i = int(v * 46); q = v - n / 46 - giu; k = ('thu', i) if i < n else ('tan', 0) if q < 0 else ('tan', int(q * 17))
        if k[1] >= len(_ta[k[0]][loai]): return
        im = nhot((loai,) + k, z, _ta[k[0]][loai][k[1]]); ve.append((y, lambda: dan(P, im, x - 2 * _ta['gx'][loai] * z, y - 2 * _ta['day'][loai] * z + 6)))
    def bui(x, y, v):
        i = int(v * 22)
        if 0 <= v and i < 10: ve.append((y - 4, lambda: giua(P, nhot(('bui', i), .9, _ta['bui'][i]), x, y)))
    # (ngang so với hướng đánh, dọc) theo mét quanh chỗ trúng; hướng xuống: núi cao dựng hai bên, giữa để thấp cho khỏi che mặt
    BAY = {'east': [[('M', .62, 0, -.3, 0)], [('M', .62, -1.6, -1.1, .03), ('M', .92, .1, -.4, 0), ('M', .5, 1.5, .9, .05)],
                    [('M', .5, -.5, 1.8, .02), ('M', .95, -1.6, -2.2, .04), ('L', 1., .7, -.7, 0), ('M', 1., 3.4, -1.8, .07), ('M', .62, 1.6, 1.9, .05), ('M', .8, 3.9, .7, .10)]],
           'south': [[('M', .34, 0, .4, 0), ('M', .5, -1.7, -.9, .03), ('M', .5, 1.7, -.9, .03)], [('M', .40, 0, .8, 0), ('M', .85, -2.6, -1.2, .03), ('M', .85, 2.6, -1.2, .03)],
                     [('M', .52, 0, 1.1, 0), ('M', .66, -1.75, .5, .02), ('M', .66, 1.75, .5, .02), ('L', .9, -4.1, -1.9, .05), ('L', .9, 4.1, -1.9, .05), ('M', .8, -5.6, .4, .09), ('M', .8, 5.6, .4, .09)]],
           'north': [[('M', .62, 0, -.3, 0)], [('M', .95, 0, -.6, 0), ('M', .62, -1.7, .2, .04), ('M', .62, 1.7, .2, .04)],
                     [('L', 1., 0, -1.2, 0), ('M', 1., -2.9, -.6, .05), ('M', 1., 2.9, -.6, .05), ('M', .62, -1.5, .7, .03), ('M', .62, 1.5, .7, .03), ('M', .7, -4.6, .5, .09), ('M', .7, 4.6, .5, .09)]]}[h]
    for i, (kh, _, xa, _) in enumerate(DON4):
        cx, cy = X + hx * xa * G_, Y + hy * xa * G_; v = t - T[i]; bui(cx, cy, v)
        for loai, z, dx, dy, tre in BAY[i]: nui(cx + dx * NG, cy + dy * SA, loai, z, v - tre, (.02, .06, .34)[i])
    ve.append((y0 + .5, lambda: dan(P, f[cur], x0 - CH[0] * 2, y0 - c * C - CH[1] * 2)))
    for _, w in sorted(ve, key=lambda q: q[0]): w()


# chiêu 4 Nhất Tự Thành Sơn: khung 6-9 nét sổ giữa, 13-19 nét gập, 23-26 nét sổ phải, 27 nhảy vọt, 36 đóng ấn
_cs = {}; BUT = (-84, 2)      # đầu côn so với bàn chân khi rê bút
NET = [[(135, 12), (135, 118)], [(36, 80), (52, 96), (48, 148), (70, 152), (212, 122)], [(250, 66), (252, 100), (236, 168)]]      # đường bút trong ảnh chữ 288x176


def chu_son(P, h, X, Y, t):
    if not _cs:
        K = KQ + 'chu_son/'; la = lambda x: [Image.open(q).convert('RGBA') for q in sorted(glob.glob(K + x + '/*.png'))]; a = np.array(Image.open(K + 'chu_nho.png').convert('RGBA'))
        net = [[((x * .66 + 11), (y * .66 + 34)) for x, y in n] for n in NET]; mau = []
        for i, n in enumerate(net):
            d = np.r_[0, np.cumsum([np.hypot(n[k + 1][0] - n[k][0], n[k + 1][1] - n[k][1]) for k in range(len(n) - 1)])]; u = np.linspace(0, 1, 90); mau.append((np.interp(u * d[-1], d, [p[0] for p in n]), np.interp(u * d[-1], d, [p[1] for p in n]), u))
        yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]; D2 = np.stack([np.min((xx[..., None] - m[0]) ** 2 + (yy[..., None] - m[1]) ** 2, 2) for m in mau]); thuoc = D2.argmin(0); U = np.zeros(thuoc.shape)
        thuoc[(thuoc == 0) & (yy > net[0][-1][1] + 1)] = 1; so = np.random.default_rng(7).random(400) * .16
        for i, m in enumerate(mau): k = ((xx[..., None] - m[0]) ** 2 + (yy[..., None] - m[1]) ** 2).argmin(2); ngang = (i == 1) & (m[2][k] > .45); U = np.where(thuoc == i, np.minimum(1, m[2][k] + so[np.where(ngang, yy, xx) // 2 + 100 * i]), U)      # cộng lệch từng sợi lông bút: đầu nét đang viết xơ ra chứ không cắt phẳng
        _cs.update(chu=a, thuoc=thuoc, U=U, mau=mau, muc=[thu(x, .62) for x in la('muc3_bay1')[:8]], toe=[thu(x, .9) for x in la('muc2_bay1')[:5]], no=la('muc0_bay1')[1:8], an=la('an_tan1')[:11], nho={})
        _cs.update(nui={'L': la('dinhL3_0_tan1')[:14], 'A': la('dinhM1_0_tan2')[:13], 'B': la('dinhM1_2_tan2')[:13]}, bui=[thu(x, .8) for x in la('muc0_bay1')[:8]], be=[thu(x, .6) for x in la('muc2_bay1')[:5]])
        _cs['day'] = {k: _cs[k][0].getbbox()[3] for k in ('muc', 'toe', 'bui', 'be')}
    f, g, s0 = B[h]; C = 45.7; cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0); em = lambda p: (lambda q: q * q * (3 - 2 * q))(min(1, max(0, p))); ve = []; nhot = lambda k, z, im: _cs['nho'].setdefault((k, round(z, 2)), thu(im, z) if z != 1 else im)
    cx, cy = {'east': (X + 345, Y), 'south': (X, Y + 150), 'north': (X, Y - 190)}[h]      # tâm chữ
    but = lambda i, u: (cx + 2 * (np.interp(u, _cs['mau'][i][2], _cs['mau'][i][0]) - 106), cy + 2 * (np.interp(u, _cs['mau'][i][2], _cs['mau'][i][1]) - 92))
    ng = lambda i, u: (but(i, u)[0] - BUT[0], but(i, u)[1] - BUT[1]); VIET = [(s0[6], s0[10]), (s0[13], s0[20]), (s0[23], s0[27])]; AN = s0[36]
    cuoi = {'east': (X + 14, Y + 84), 'south': (X, cy + 166), 'north': (X, Y)}[h]; an = {'east': (cuoi[0] + 100, cuoi[1] - 4), 'south': (X, cuoi[1] + 34), 'north': (X, Y - 44)}[h]
    chang = [((X, Y), ng(0, 0), s0[2], s0[6], 1.0), (ng(0, 1), ng(1, 0), s0[10], s0[13], .8), (ng(1, 1), ng(2, 0), s0[20], s0[23], .8), (ng(2, 1), cuoi, s0[27], AN, 3.0)]
    x0, y0, c = X, Y, 0.
    for a, b, t0, t1, cao in chang:
        if t >= t0: p = min(1, (t - t0) / (t1 - t0)); q = .5 * p + .5 * em(p); x0, y0, c = a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q, cao * 4 * p * (1 - p)
    u = []
    for i, (t0, t1) in enumerate(VIET):
        p = min(1, max(0, (t - t0) / (t1 - t0))); u.append(p if t >= t0 else -1)
        if t0 <= t < t1: x0, y0 = ng(i, p); c = 0
    RUNG[h] = max([k * (1 - (t - q) / d) for q, k, d in [(v[0], 1.5, .08) for v in VIET] + [(AN, 8, .26), (AN + .30, 5, .22)] if 0 <= t - q < d], default=0); w = t - AN
    mo = 1 if w < .16 else max(0, 1 - (w - .16) / .30)      # chữ: hiện theo đường bút, đóng ấn xong thì mực dâng hết lên thành núi
    if t >= VIET[0][0] and mo > 0:
        k = tuple(round(x, 2) for x in u)
        if k not in _cs['nho']: a = _cs['chu'].copy(); a[~np.any([(_cs['thuoc'] == i) & (_cs['U'] <= u[i]) & (u[i] >= 0) for i in range(3)], axis=0)] = 0; _cs['nho'][k] = Image.fromarray(a)
        ve.append((-9, lambda a=_cs['nho'][k], mo=mo: dan(P, a, cx - 212, cy - 184, mo)))
    for i, (t0, t1) in enumerate(VIET):      # mực bắn theo đầu bút
        n = 3 if i == 1 else 1
        for j in range(n + 1):
            v = t - (t0 + (t1 - t0) * j / n); L = _cs['toe'] if j == 0 else _cs['muc']; k = int(v * 22)
            if v >= 0 and k < len(L): a = L[k]; a = a.transpose(0) if i == 1 and j else a; bx, by = but(i, j / n); ve.append((by - 1, lambda a=a, bx=bx, by=by, D=_cs['day']['toe' if j == 0 else 'muc']: dan(P, a, bx - a.width, by - 2 * D + 12)))
    if w >= 0:      # ấn son và mực tóe
        k = int(w * 24); v = w - .95
        if k < 7: ve.append((an[1] - 2, lambda a=_cs['no'][k]: dan(P, a, an[0] - 96, an[1] - 150)))
        i = 0 if v < 0 else int(v * 18)
        if i < 11: ve.append((-8, lambda a=_cs['an'][i]: dan(P, a, an[0] - 96, an[1] - 88)))
    for loai, z, i, u_, dx, tre, giu in (('L', .80, 0, .94, 0, .10, .62), ('A', .92, 1, .30, 8, .18, .56), ('B', .92, 2, .90, 10, .24, .52)):      # ba nét đội đất thành ba ngọn núi
        v = w - tre; LEN = .20
        if v < 0: continue
        L = _cs['nui'][loai]; q = int(max(0, v - LEN - giu) * 17); bx, by = but(i, u_); bx += dx; gx, day = {'L': (114, 249), 'A': (64, 144), 'B': (64, 145)}[loai]
        if q < len(L):
            p = min(1, v / LEN); p = 1 - (1 - p) ** 3; im = nhot((loai, q), z, L[q]); cao = int(round(day * z * p)); im = im if p >= 1 else im.crop((0, 0, im.width, max(1, cao)))      # trồi từ đất: chỉ hiện phần đã lên khỏi mặt đất
            ve.append((by, lambda im=im, bx=bx, by=by, z=z, gx=gx, cao=cao: dan(P, im, bx - 2 * gx * z, by - 2 * cao + 10)))
        for j, (d, l) in enumerate((('bui', -84), ('bui', 84), ('be', 0)) if loai == 'L' else (('be', -46), ('be', 40))):      # mực bắn lên quanh chân núi lúc trồi
            vv = v - .03 * j; k = int(vv * 22)
            if 0 <= vv and k < len(_cs[d]): a = _cs[d][k]; ve.append((by + 1, lambda a=a, bx=bx, by=by, l=l, D=_cs['day'][d]: dan(P, a, bx + l - a.width, by + 14 - 2 * D)))
    ve.append((y0 + .5, lambda: dan(P, f[cur], x0 - CH[0] * 2, y0 - c * C - CH[1] * 2)))
    for _, q in sorted(ve, key=lambda q: q[0]): q()



# chiêu 4 Thái Sơn Áp Đỉnh: các đoạn khung theo từng hướng (tên, số khung)
DOAN4 = {'east': [('a', 2), ('b', 6), ('c', 5), ('kh', 2), ('d', 7), ('lo', 2), ('bo', 5), ('cham', 3), ('e', 6), ('g', 2), ('f', 6)],
         'south': [('a', 2), ('b', 6), ('c', 7), ('kh', 1), ('d', 7), ('lo', 2), ('bo', 4), ('cham', 3), ('e', 6), ('g', 1), ('f', 7)],
         'north': [('a', 2), ('b', 6), ('c', 5), ('kh', 2), ('d', 6), ('lo', 2), ('bo', 4), ('cham', 3), ('e', 6), ('g', 4), ('f', 4)]}
NHIPD = {'a': .06, 'b': .045, 'c': .045, 'kh': .07, 'd': .05, 'lo': .10, 'bo': .04, 'cham': .05, 'e': .13, 'g': .08, 'f': .07}
NUI4 = {'east': [('L', 0, 0, .80, 0), ('B', 2.7, -.9, .95, .06), ('A', -1.1, -1.4, .85, .10)], 'south': [('L', -4.3, 0, .72, 0), ('B', 4.1, 0, 1.0, .06)], 'north': [('L', 0, 0, .80, 0), ('A', -3.7, .5, .85, .06), ('B', 3.7, .5, .85, .10)]}
_ts = {}


def thai_son(P, h, X, Y, t):
    if not _ts:
        K = KQ + 'thai_son/'; S = KQ + 'chu_son/'; la = lambda x: [Image.open(q).convert('RGBA') for q in sorted(glob.glob(x + '/*.png'))]; mo = lambda x: Image.open(x).convert('RGBA')
        _ts.update(nui={'L': mo(S + 'dinhL3_0.png'), 'A': mo(S + 'dinhM1_0.png'), 'B': mo(S + 'dinhM1_2.png')}, tan={'L': la(S + 'dinhL3_0_tan1')[:14], 'A': la(S + 'dinhM1_0_tan2')[:13], 'B': la(S + 'dinhM1_2_tan2')[:13]},
                   goc={'L': (114, 249), 'A': (64, 144), 'B': (64, 145)}, cot=la(K + 'cot1_thu')[11::-1][::2] + la(K + 'cot1_tan')[1:12], bong=mo(K + 'bong1_0.png'), song=mo(K + 'song1_0.png'), song2=mo(K + 'song2_0.png'), vet=mo(K + 'vet2_0.png'), vet_tan=la(K + 'vet2_tan')[1:7],
                   bui=la(S + 'muc0_bay1')[:8], toe=[thu(x, .8) for x in la(S + 'muc2_bay1')[:5]], chan=[thu(x, .7) for x in la(KQ + 'coc_go/chan_tan')[:10]], nho={})
        for k in ('bui', 'chan'): _ts['d_' + k] = _ts[k][0].getbbox()[3]
    nho = lambda k, im, z: _ts['nho'].setdefault(k, im.resize((max(1, round(im.width * z)), max(1, round(im.height * z))), Image.NEAREST)) if z > 1 else _ts['nho'].setdefault(k, thu(im, z))
    f, g, s0 = B[h]; C = 45.7; cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0); ve = []
    mo_ = {}; k = 0
    for ten, n in DOAN4[h]: mo_[ten] = k; k += n
    T = lambda ten, d=0: s0[mo_[ten] + d]; HIT, NHAY, LO, BO, CHAM = T('c', 2), T('d'), T('lo'), T('bo'), T('cham')
    hx, hy = {'east': (NG, 0), 'south': (0, SA), 'north': (0, -SA)}[h]; diem = lambda m, dx=0, dy=0: (X + hx * m + dx * NG + (0 if h == 'east' else 0), Y + hy * m + dy * SA)
    em = lambda p: (lambda q: q * q * (3 - 2 * q))(min(1, max(0, p))); ra = lambda p: 1 - (1 - min(1, max(0, p))) ** 2; vao = lambda p: min(1, max(0, p)) ** 2
    m = 3.6 * ra((t - T('b')) / (T('c') - T('b'))) + .4 * em((t - T('c')) / (T('kh') - T('c'))) + 1.1 * em((t - NHAY) / (CHAM - NHAY))
    c = 2.4 * ra((t - NHAY) / (LO + .2 - NHAY)) if t < LO + .2 else 2.4 * (1 - vao((t - LO - .2) / (CHAM - LO - .2)))
    x0, y0 = diem(m); c = max(0, c) if t < CHAM else 0
    tam = diem(5.5 + 3.3) if h != 'south' else diem(5.5 + 3.0)      # chỗ núi giáng
    RUNG[h] = max([kk * (1 - (t - q) / d) for q, kk, d in ((HIT, 3, .10), (CHAM, 11, .30), (CHAM + .32, 4, .2)) if 0 <= t - q < d], default=0)
    # bụi chân lúc lướt
    for j in range(3):
        v = t - T('b') - .09 * j; kk = int(v * 26)
        if 0 <= v and kk < len(_ts['chan']): bx, by = diem(4.0 * ra((T('b') + .09 * j - T('b')) / (T('c') - T('b'))) - .5); a = _ts['toe'][min(4, kk // 2)]; ve.append((by - 1, lambda a=a, bx=bx, by=by: dan(P, a, bx - a.width - (30 if h == 'east' else 0), by + 10 - 2 * a.getbbox()[3])))
    # cột mực hất địch tung lên
    v = t - HIT; kk = int(v * 20) if v < .2 else 3 + int((v - .2) * 24)
    if 0 <= v and kk < len(_ts['cot']):
        a = nho(('cot', kk), _ts['cot'][kk], .95); bx, by = diem(*{'east': (7.7,), 'south': (7.0, 2.4), 'north': (7.4,)}[h]); ve.append((by, lambda a=a, bx=bx, by=by: dan(P, a, bx - a.width, by - 2 * a.height + 18)))
        if v < .3: b = _ts['toe'][min(4, int(v * 16))]; ve.append((by + 1, lambda b=b, bx=bx, by=by: dan(P, b, bx - b.width, by - b.height * 1.6 + 10)))
    # núi: hiện cao trên trời lúc nhảy, lơ lửng, giáng xuống lúc bổ, đứng khoảng 1 giây rồi tan
    for loai, dx, dy, z, tre in NUI4[h]:
        v0 = NHAY + .10 + tre; v = t - v0
        if v < 0: continue
        bx, by = tam[0] + dx * NG, tam[1] + dy * SA; gx, day = _ts['goc'][loai]; roi = CHAM + tre * .5
        tren = by - 60      # lơ lửng: đáy núi vừa ló ở mép trên khung
        if t < roi: cao = (tren + 220 - 220 * ra(v / (BO - v0 + .05))) if t < BO else tren * (1 - vao((t - BO) / (roi - BO)))
        else: cao = 0
        q = int(max(0, t - roi - 1.05) * 15); L = _ts['tan'][loai]
        if q >= len(L): continue
        im = nho((loai, q, z), L[q] if t >= roi + 1.05 else _ts['nui'][loai], z); W2 = gx * z * 2; H2 = day * z * 2
        p = min(1, v / (roi - v0)); bb = nho(('bong', round(p, 1), z), _ts['bong'], z * (.35 + .45 * p))      # bóng núi lớn dần
        if t < roi + 1.05: ve.append((-50, lambda bb=bb, bx=bx, by=by, p=p: dan(P, bb, bx - bb.width, by - bb.height + 4, .25 + .4 * p)))
        if BO <= t < roi + .02: a = nho(('vet', z), _ts['vet'], z * .75); ve.append((by - .5, lambda a=a, bx=bx, by=by, cao=cao: dan(P, a, bx - a.width, by - cao - H2 - 2 * a.height + 60, .75)))
        w = t - roi; kk = int(w * 18)
        if 0 <= w and kk < len(_ts['vet_tan']): a = nho(('vt', kk, z), _ts['vet_tan'][kk], z * .75); ve.append((by - .5, lambda a=a, bx=bx, by=by: dan(P, a, bx - a.width, by - H2 - 2 * a.height + 80, .75)))
        ve.append((by, lambda im=im, bx=bx, by=by, W2=W2, H2=H2, cao=cao: dan(P, im, bx - W2, by - H2 - cao + 10)))
        if 0 <= w:      # chạm đất: sóng chấn, mực tóe, bụi
            for j, (ten, tr) in enumerate(((('song', 0), ('song2', .08)) if h != 'south' else (('song', 0),)) if loai == 'L' or h == 'south' else ()):
                ww = w - tr
                DU = .34 if ten == 'song' else .26
                if 0 <= ww < DU: zz = z * (.5 + (1.0 if ten == 'song' else .45) * ra(ww / DU)); a = nho((ten, round(zz, 2)), _ts[ten], zz); ve.append((-40, lambda a=a, bx=bx, by=by, ww=ww, DU=DU, ten=ten: dan(P, a, bx - a.width, by - a.height, (1 if ten == 'song' else .7) * (1 - (ww / DU) ** 2))))
            for j, d in enumerate((-1, 1)):
                kk = int(w * 20)
                if kk < len(_ts['bui']): a = _ts['bui'][kk]; ve.append((by + 2, lambda a=a, bx=bx, by=by, d=d: dan(P, a, bx + d * W2 * .75 - a.width, by + 14 - 2 * _ts['d_bui'])))
                kk = int((w - .06) * 22)
                if 0 <= kk < len(_ts['toe']): a = _ts['toe'][kk]; ve.append((by + 2, lambda a=a, bx=bx, by=by, d=d: dan(P, a, bx + d * W2 * .4 - a.width, by + 12 - 2 * a.getbbox()[3])))
    ve.append((y0 + .5, lambda: dan(P, f[cur], x0 - CH[0] * 2, y0 - c * C - CH[1] * 2)))
    for _, q in sorted(ve, key=lambda q: q[0]): q()



# chiêu 5 Đại Thánh Náo Thiên
DOAN5 = {'east': [('a', 5), ('b', 32), ('c', 7), ('h', 4), ('lo', 1), ('bo', 5), ('cham', 3), ('e', 6), ('g', 2), ('f', 6)],
         'south': [('a', 5), ('b', 32), ('c', 7), ('h', 4), ('lo', 1), ('bo', 4), ('cham', 3), ('e', 6), ('g', 1), ('f', 7)],
         'north': [('a', 5), ('b', 32), ('c', 6), ('h', 4), ('lo', 1), ('bo', 4), ('cham', 3), ('e', 6), ('g', 2), ('f', 4)]}
NHIPE = {'a': .07, 'b': .09, 'c': .06, 'h': .05, 'lo': .10, 'bo': .04, 'cham': .05, 'e': .12, 'g': .08, 'f': .07}
HV5 = {'east': dict(keo=('keo1', [0, 1, 5, 6, 7, 8]), giat=('giat', list(range(9))), dua=('dua5', [0, 1, 2, 3, 7, 8]), thoi=('thoiB', [0, 1, 2, 7, 8, 8]), gio=('gio', [0, 2, 4, 5, 8]), giang=('giang4', [0, 1, 4, 5, 6, 7, 8])),
       'south': dict(keo=('keo2', [0, 5, 6, 7, 8]), giat=('giat', list(range(9))), dua=('dua5', list(range(9))), thoi=('thoiB', [0, 1, 7, 8, 8]), gio=('gio', [0, 2, 4, 5, 8]), giang=('giang5', [0, 1, 5, 6, 7, 8])),
       'north': dict(keo=('keo2', [0, 2, 3, 4, 5, 6, 7, 8]), giat=('giat', [0, 1, 6, 7, 8]), dua=('dua4', list(range(9))), thoi=('dua4', [8] * 5), gio=('gio', [0, 2, 4, 5, 6]), giang=('giang4', [0, 4, 5, 6, 7, 8]))}
TAY5 = {'east': ((142, 62), (145, 100)), 'south': ((140, 62), (125, 100)), 'north': ((95, 60), (116, 95))}      # tay Hầu Vương trong hình 232: lúc véo lông trên đỉnh đầu, lúc cầm lông trước miệng
_dt = {}


def dai_thanh(P, h, X, Y, t):
    if not _dt:
        R = KQ + 'hau_vuong/'; E = KQ + 'dai_thanh/'; la = lambda x: [Image.open(q).convert('RGBA') for q in sorted(glob.glob(x + '/*.png'))]
        for k in HU:
            v = {a: [la(f'{R}{n}_{k}')[i] for i in ii] for a, (n, ii) in HV5[k].items()}; v['hien'] = la(f'{R}hien1_{k}')[15::-1]; v['tan'] = la(f'{R}tanV_{k}')[:5]
            _dt[k] = {a: [cn.khoi_lon(x) if a not in ('hien', 'tan') else x for x in L] for a, L in v.items()}
        nho_ = [la(R + 'da5_east')[i] for i in (0, 1, 4, 5, 6, 7, 8)]; _dt.update(may=la(E + 'may2_troi')[:8], khoi=la(E + 'khoi1_tan')[:9], khoi2=la(E + 'khoi2_tan')[:9], long=Image.open(E + 'long1_0.png').convert('RGBA'), no=la(E + 'no2_tan'),
                   phan=[thu(cn.khoi_lon(x), .62) for x in nho_], phan_t=[thu(cn.khoi_lon(x), .62).transpose(0) for x in nho_], dung=thu(Image.open(R + 'dungA/east.png').convert('RGBA'), .62), long_=thu(Image.open(E + 'long1_0.png').convert('RGBA'), .7), long_tay=thu(Image.open(E + 'long1_0.png').convert('RGBA'), .45), so=np.random.default_rng(9).random((8, 3)), c={})
        _dt['dung_t'] = _dt['dung'].transpose(0)
    c_ = _dt['c']; nho2 = lambda k, im, z: c_.setdefault(k, im.resize((max(1, round(im.width * z)), max(1, round(im.height * z))), Image.NEAREST) if z > 1 else thu(im, z))
    f, g, s0 = B[h]; C = 45.7; cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0); ve = []; V = _dt[h]
    mo_ = {}; k = 0
    for ten, n in DOAN5[h]: mo_[ten] = k; k += n
    T = lambda ten, d=0: s0[mo_[ten] + d]; NHAY, LO, BO, CHAM = T('h'), T('lo'), T('bo'), T('cham')
    em = lambda p: (lambda q: q * q * (3 - 2 * q))(min(1, max(0, p))); ra = lambda p: 1 - (1 - min(1, max(0, p))) ** 2; vao = lambda p: min(1, max(0, p)) ** 2
    hx, hy = {'east': (NG, 0), 'south': (0, SA), 'north': (0, -SA)}[h]; diem = lambda m, a=0, b=0: (X + hx * m + a * NG, Y + hy * m + b * SA)
    m = 1.0 * em((t - NHAY) / (CHAM - NHAY)); x0, y0 = diem(m); c = 2.2 * ra((t - NHAY) / (LO + .1 - NHAY)) if t < LO + .1 else 2.2 * (1 - vao((t - LO - .1) / (CHAM - LO - .1)))
    c = c if NHAY <= t < CHAM else 0
    tam = diem({'east': 6.2, 'south': 8.0, 'north': 6.8}[h])
    # mốc của Hầu Vương
    HIEN = T('a', 2); KEO = HIEN + .75; GIAT = KEO + .35; DUA = GIAT + .32; THOI = DUA + .36; BAY = THOI + .20; GIO = T('c'); TAN = CHAM + .55
    RUNG[h] = max([kk * (1 - (t - q) / d) for q, kk, d in [(CHAM, 14, .40), (CHAM + .40, 4, .2)] + [(BAY + .30 + .36 * (j // 4) + .07 * (j % 4) + .50, 3, .08) for j in range(8)] if 0 <= t - q < d], default=0)
    # Hầu Vương: đứng trên cân đẩu vân sau lưng (hướng lên: phía trước, vẽ sau người)
    mx, my, cao = {'east': (X - 2.9 * NG, Y - 1.2 * SA, 1.6), 'south': (X - 2.9 * NG, Y - 1.6 * SA, 1.4), 'north': (X + 5.0 * NG, Y - 2.4 * SA, 1.3)}[h]
    v = t - HIEN
    if v >= 0:
        lun = {'east': 2.4, 'south': 1.0, 'north': 1.2}[h] * em((t - BO) / (CHAM - BO)) if t >= BO else 0; ax, ay = mx + hx * lun, my + hy * lun      # lao tới một chút khi giáng
        nb = len(V['hien']); w = t - TAN
        if v * 22 < nb: im, ro = V['hien'][int(v * 22)], 1
        elif t < KEO: im, ro = V['keo'][0], 1
        elif t < GIO:
            for ten, a0, a1 in (('keo', KEO, GIAT), ('giat', GIAT, DUA), ('dua', DUA, THOI), ('thoi', THOI, THOI + .45)):
                L = V[ten]
                if t < a1 or ten == 'thoi': im, ro = L[min(len(L) - 1, int((t - a0) / (a1 - a0) * len(L)))], 1; break
        elif t < BO: L = V['gio']; im, ro = L[min(len(L) - 1, int((t - GIO) / (BO - GIO) * len(L) * 1.3))], 1
        elif w < 0: L = V['giang']; im, ro = L[min(len(L) - 1, int((t - BO) / (CHAM - BO) * (len(L) - 1)) if t < CHAM else len(L) - 1)], 1
        else: q = int(w * 16); im, ro = (V['tan'][q], max(0, 1 - w / .34)) if q < len(V['tan']) else (None, 0)
        bob = 6 * np.sin(t * 5)
        if im is not None and ro > 0: ve.append((my - 1, lambda im=im, ro=ro, ax=ax, ay=ay, bob=bob: dan(P, im, ax - 232, ay - cao * C - 400 + bob, ro)))
        mo = min(1, v / .3) * (1 if w < 0 else max(0, 1 - w / .4)); a = nho2(('may',), _dt['may'][int(t * 10) % 8], 1.15)
        if mo > 0: ve.append((my - 1.2, lambda a=a, ax=ax, ay=ay, mo=mo, bob=bob: dan(P, a, ax - a.width, ay - cao * C - a.height * 2 + 52 + bob, mo)))
        if 0 <= w:      # tan trong mây vàng
            for j, (dx, dy, z) in enumerate(((-60, -260, 1.1), (50, -170, 1.25), (-20, -90, 1.0))):
                kk = int((w - .04 * j) * 18)
                if 0 <= kk < 9: a = nho2(('kh', kk, z), _dt['khoi'][kk], z); ve.append((my - .5, lambda a=a, ax=ax, ay=ay, dx=dx, dy=dy: dan(P, a, ax + dx - a.width, ay - cao * C + dy - a.height)))
    if v >= 0 and GIAT + .12 <= t < BAY:
        (u0, v0), (u1, v1) = TAY5[h]; p = em((t - DUA) / (THOI - DUA)); u, w_ = u0 + (u1 - u0) * p, v0 + (v1 - v0) * p; a = _dt['long_tay']
        ve.append((my - .9, lambda a=a, ax=ax, ay=ay, u=u, w_=w_, bob=bob: dan(P, a, ax - 232 + 2 * u - a.width, ay - cao * C - 400 + bob + 2 * w_ - a.height * 1.6)))
    # lông bay ra, rơi xuống từng chỗ, nổ mây thành phân thân lao vào giữa đá
    mieng = (mx - 232 + 2 * TAY5[h][1][0], my - cao * C - 400 + 2 * TAY5[h][1][1])
    for j in range(8):
        a_ = 2 * np.pi * (j / 4 + (.125 if j >= 4 else 0)) + .3; rr = 2.7 if h == 'north' else 3.4; dx, dy = rr * np.cos(a_), rr * np.sin(a_) * 1.3; sx, sy = tam[0] + dx * NG, tam[1] + dy * SA
        t1 = BAY + .07 * (j % 4) + .36 * (j // 4); t2 = t1 + .30; v = t - t1
        if 0 <= v < .30:      # sợi lông bay theo đường vòng
            p = v / .30; lx = mieng[0] + (sx - mieng[0]) * p; ly = mieng[1] + (sy - 60 - mieng[1]) * p - 120 * 4 * p * (1 - p); goc = np.degrees(np.arctan2(sy - mieng[1], sx - mieng[0]))
            a = c_.setdefault(('long', round(goc)), _dt['long_'].rotate(-goc - 45, expand=True, resample=Image.NEAREST)); ve.append((ly + 80, lambda a=a, lx=lx, ly=ly: dan(P, a, lx - a.width, ly - a.height)))
        v = t - t2
        if v < 0: continue
        kk = int(v * 22)
        if kk < 9: a = nho2(('kh', kk, 1.0), _dt['khoi2'][kk], 1.0); ve.append((sy + 1, lambda a=a, sx=sx, sy=sy: dan(P, a, sx - a.width, sy - 90 - a.height)))
        trai = sx > tam[0]; L = _dt['phan_t'] if trai else _dt['phan']; d0 = _dt['dung_t'] if trai else _dt['dung']
        if v < .16: im, px, py = d0, sx, sy
        elif v < .50: p = (v - .16) / .34; im = L[min(len(L) - 1, int(p * len(L)))]; q = em(p); px, py = sx + (tam[0] + (50 if trai else -50) - sx) * q, sy + (tam[1] - sy) * q
        else: im = None
        if v >= .50:
            kk = int((v - .50) * 22)
            if kk < 9: a = nho2(('kh', kk, .9), _dt['khoi'][kk], .9); ve.append((tam[1] + 2, lambda a=a, j=j, trai=trai: dan(P, a, tam[0] + (50 if trai else -50) - a.width, tam[1] - 100 - a.height)))
        if im is not None: ve.append((py, lambda im=im, px=px, py=py: dan(P, im, px - im.width, py - 2 * im.height * .86 - 26)))
    # đòn giáng: mây vàng nổ tung ở giữa
    w = t - CHAM; kk = 4 + int(w * 20)
    if 0 <= w and kk < len(_dt['no']): a = nho2(('no', kk), _dt['no'][kk], .9); ve.append((-30, lambda a=a: dan(P, a, tam[0] - a.width, tam[1] - a.height)))
    for j in range(6):
        a_ = 2 * np.pi * j / 6 + .5; kk = int((w - .03 * j) * 22); sx, sy = tam[0] + 3.0 * np.cos(a_) * NG, tam[1] + 3.0 * np.sin(a_) * SA * 1.3
        if 0 <= kk < 9: a = nho2(('kh', kk, .75), _dt['khoi2'][kk], .75); ve.append((sy, lambda a=a, sx=sx, sy=sy: dan(P, a, sx - a.width, sy - 2 * a.height + 40)))
    ve.append((y0 + .5, lambda: dan(P, f[cur], x0 - CH[0] * 2, y0 - c * C - CH[1] * 2)))
    for _, q in sorted(ve, key=lambda q: q[0]): q()


CHIEU = {'5': ('kn5_dai_thanh', 'Đại Thánh Náo Thiên', dai_thanh), '4': ('kn4_thai_son', 'Thái Sơn Áp Đỉnh', thai_son), '4c': ('kn4_chu_son', 'Nhất Tự Thành Sơn', chu_son), '4b': ('kn4_thien_anh', 'Thiên Ảnh Phách Sơn', thien_anh), '4cu': ('kn4_bach_vien', 'Bạch Viên Phi Cước', bach_vien), '3': ('kn3_dap_moc', 'Đạp Mộc Thăng Thiên', dap_moc), '2': ('kn2_phong_ba', 'Phong Ba Loạn Côn', phong_ba), '1': ('kn1_tao_dia', 'Bàn Căn Tảo Địa', tao_dia)}
NHIP1 = {h: [.06, .06, .07, .11, .06, .06, .08] + [.046] * 12 + [.04] * 10 + [.05, .05, .06, .10, .05, .05, .07, .09] + [.10, .10, .10, .10, .07, .06, .06, .08] for h in HU}
NHIP2 = {h: [.05, .05, .06, .06, .10] + [.05, .045, .045, .045, .05, .06] + [.05, .045, .045, .045, .05, .09] + [.07, .055, .055, .06, .07, .08] + [.07, .07, .07, .08, .08, .08] + [.09] * 8 + [.07, .06, .06, .08] for h in HU}
NHIP3 = {h: [.05, .06, .07, .09] + [.04] * 6 + [.037] * 27 + [.05, .05, .06] + [.10] * 7 + [.08, .07, .06, .06, .08] for h in HU}
NHIP5 = {h: [NHIPE[a] for a, n in DOAN5[h] for _ in range(n)] for h in HU}
NHIP4 = {h: [NHIPD[a] for a, n in DOAN4[h] for _ in range(n)] for h in HU}
NHIP4c = {h: [.06, .06, .07] + [.06] * 3 + [.055] * 4 + [.05] * 3 + [.065] * 2 + [.055] * 5 + [.05] * 3 + [.05] * 4 + [.055] * 9 + [.05, .10] + [.10] * 9 + [.06] * 7 + [.08] for h in HU}
NHIP4b = {h: [.06] * 5 + [.065] * 8 + [.05, .04, .035, .05, .07] + [.05] * 4 + [.05, .04, .035, .05, .07] + [.05] * 7 + [.07, .045, .04, .04, .08] + [.09] * 9 + [.07, .06, .06, .06, .06, .06, .06, .08] for h in HU}
NHIP4cu = {h: [.06, .06, .06, .06, .10] + [.05] * 4 + [.045] * 6 + [.05] * 6 + [.05] * 8 + [.09] * 7 + [.07, .06, .06, .08] for h in HU}
KH = {'5': ([('east', 1180, 420, 580, 'ngang'), ('south', 960, 540, 430, 'xuống'), ('north', 1000, 360, 660, 'lên')], 900), '4': ([('east', 1000, 140, 640, 'ngang'), ('south', 940, 470, 150, 'xuống'), ('north', 820, 410, 760, 'lên')], 800), '4c': ([('east', 900, 190, 520, 'ngang'), ('south', 720, 320, 300, 'xuống'), ('north', 720, 320, 660, 'lên')], 740), '4b': ([('east', 900, 200, 500, 'ngang'), ('south', 940, 470, 400, 'xuống'), ('north', 760, 380, 700, 'lên')], 830), '4cu': ([('east', 990, 310, 620, 'ngang'), ('south', 500, 250, 500, 'xuống'), ('north', 500, 250, 700, 'lên')], 830), '3': ([('east', 760, 200, 560, 'ngang'), ('south', 560, 280, 440, 'xuống'), ('north', 560, 280, 660, 'lên')], 740), '2': ([('east', 940, 300, 360, 'ngang'), ('south', 680, 340, 240, 'xuống'), ('north', 680, 340, 430, 'lên')], 600), '1': ([('east', 600, 300, 330, 'ngang'), ('south', 600, 300, 330, 'xuống'), ('north', 600, 300, 330, 'lên')], 540)}
DUOI = {'5': .40, '4': .30, '4c': .45, '4b': .15, '4cu': .15, '3': .15, '2': .15, '1': .15}


def dung(so):
    don, ten, ve = CHIEU[so]; B.clear(); NH = globals()['NHIP' + so]
    for h in HU: f = doc(f'gen_ai/don_moi/moc_gay_nam/{don}/lan30/{h}/*.png'); g = NH[h]; assert len(g) == len(f), (h, len(g), len(f)); B[h] = (f, g, [sum(g[:i]) for i in range(len(g))])
    O, cao = KH[so]; A = []
    for k in range(int((max(sum(b[1]) for b in B.values()) + DUOI[so]) / DT)):
        W = Image.new('RGBA', (sum(o[1] for o in O), cao), (64, 78, 60, 255)); ox = 0
        for h, rg, X, Y, chu in O:
            P = Image.new('RGBA', (rg, cao)); ve(P, h, X, Y, k * DT); r = RUNG.get(h, 0); P = ImageChops.offset(P, round(r * (-1) ** k), round(r * .6 * (-1) ** (k // 2))) if r else P; W.alpha_composite(P, (ox, 0)); ImageDraw.Draw(W).text((ox + 12, 8), f'{ten} (côn nam), {chu}', font=F, fill='white'); ox += rg
        A.append(W.convert('RGB'))
    return A


if __name__ == '__main__':
    so = sys.argv[1]; A = dung(so); P = [a.quantize(220, dither=0) for a in A]; print(len(A))
    for e, ms in (('', 30), ('_cham', 90)): P[0].save(f'gen_ai/tong_hop/con_nam_chieu{so}{e}.gif', save_all=True, append_images=P[1:], duration=ms, loop=0)
    if len(sys.argv) > 3:
        I = [int(x) for x in sys.argv[2].split(',')]; r = 1200 / A[0].width; hh = round(A[0].height * r); V = Image.new('RGB', (2400, (len(I) + 1) // 2 * hh))
        for j, a in enumerate(I): V.paste(A[min(a, len(A) - 1)].resize((1200, hh)), (j % 2 * 1200, j // 2 * hh))
        V.save(sys.argv[3])
