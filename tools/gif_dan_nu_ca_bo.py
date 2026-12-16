"""Ảnh động cả bộ Thổ đàn nữ, dựng từ đúng tấm hình + nhịp khung + hằng số trong game (song_dan.gd, thien_am.gd). python tools/gif_dan_nu_ca_bo.py"""
import re
from PIL import Image, ImageDraw, ImageFont
F = ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf', 20); n = 'tho_dan_nu'; C = Image.open(f'chien_dau/{n}_combo.png').convert('RGBA'); O, CY = 172, 140; K = 2; DT = .03
s_ = open(f'chien_dau/{n}_combo.gd', encoding='utf8').read(); G = [eval(x) for x in re.findall(r'gio = (\[.*?\])', s_)]; TR = [int(x) for x in re.findall(r'trung = (\d+)', s_)]
W0, H0 = 1130, 620; M = 54.5; X, Y = 900, 500


def tam(ten, cot, w, h, so): a = Image.open(f'chien_dau/{ten}.png').convert('RGBA'); return [a.crop((i % cot * w, i // cot * h, i % cot * w + w, i // cot * h + h)) for i in range(so)]


# loại: (khung, số khung tan tới, mũi, lui, xa, đầu, nở, hạ)   hướng ngang, lấy từ LOAI trong song_dan.gd
src = open('chien_dau/song_dan.gd', encoding='utf8').read(); SG = {}
for ten, w, h in (('hoa', 96, 64), ('hoa_lon', 144, 96), ('buom', 160, 112)):
    b = re.search(r'\t"%s": \{(.*?)\},\n\t?(?="|\})' % ten, src, re.S)[1]; so = int(re.search(r'"so": (\d+)', b)[1]); v = lambda k: tuple(map(int, re.search(r'"%s": \{"trai": Vector2\((-?\d+), (-?\d+)\)' % k, b).groups()))
    ha = re.search(r'"ha": \{"trai": ([\d.]+)', b)
    SG[ten] = (tam('song_dan_' + ten, 8, w, h, so + 3), so, float(re.search(r'"mui": ([\d.]+)', b)[1]), float(re.search(r'"lui": ([\d.]+)', b)[1]), float(re.search(r'"xa": \{"trai": ([\d.]+)', b)[1]), v('dau'), v('no'), float(ha[1]) if ha else 0)
DA = tam('thien_am_dan', 6, 208, 128, 30); TI = tam('thien_am_tia', 11, 64, 160, 11); NO = tam('thien_am_no', 4, 208, 176, 12)
src = open('chien_dau/thien_am.gd', encoding='utf8').read(); GAY = eval(re.search(r'const GAY := (\[.*?\]\])', src, re.S)[1]); CUOI = eval(re.search(r'const CUOI := (\[.*?\]\])', src, re.S)[1])
dn = lambda h, a, b, t: [(h, i, G[h][i], t) for i in range(a, b)]
S = [(0, 0, .4, 'Đứng')] + dn(0, 0, TR[0] + 2, 'J') + dn(1, 1, TR[1] + 2, 'JJ') + dn(2, 1, len(G[2]), 'JJJ') + [(0, 0, .5, 'Đứng')] + dn(9, 0, len(G[9]), 'K') + [(0, 0, .6, 'Đứng')]
a_ = len(S); S += dn(0, 0, TR[0] + 2, 'J') + dn(1, 1, TR[1] + 2, 'JJ') + dn(12, 0, len(G[12]), 'J-J-K (hất tung)')
S += [(0, 0, .4, 'Đứng'), (18, 0, .1, 'Trúng đòn'), (18, 1, .22, 'Trúng đòn'), (0, 0, .45, 'Đứng'), (18, 0, .12, 'Gục ngã'), (18, 2, .16, 'Gục ngã'), (18, 3, 1.0, 'Gục ngã')]
moc = lambda h, k, tu=0: sum(x[2] for x in S[:next(i for i, x in enumerate(S) if i >= tu and x[0] == h and x[1] == k)])
BAN = [(moc(0, TR[0]), 'hoa'), (moc(1, TR[1]), 'hoa_lon'), (moc(2, TR[2]), 'buom'), (moc(0, TR[0], a_), 'hoa'), (moc(1, TR[1], a_), 'hoa_lon'), (moc(12, TR[12]), 'buom')]
k0, kt = moc(9, 0), moc(9, TR[9]); GT = kt - k0; gx, gy = X - 5.6 * M, Y; CAO = 102.5


def dat(W, im, x, y, ax, ay):
    q = im.resize((im.width * K, im.height * K), 0); t = Image.new('RGBA', W.size); t.paste(q, (round(x - ax * K), round(y - ay * K))); W.alpha_composite(t)


A = []; T = sum(x[2] for x in S)
for j in range(int(T / DT)):
    t = j * DT; u = 0; W = Image.new('RGBA', (W0, H0), (64, 78, 60, 255))
    for x in S:
        if u <= t < u + x[2]: break
        u += x[2]
    f = int((t - kt - .07) * 17)
    if t >= kt + .07 and f < 12: dat(W, NO[f], gx, gy, 104, 101)
    dat(W, C.crop((x[1] * O, x[0] * O, x[1] * O + O, x[0] * O + O)), X, Y, O / 2, CY)
    for t0, px, pz in sorted([(k0 + a * GT, b, c) for a, b, c in GAY] + [(kt + .02 + i * .012, b, c) for i, (b, c) in enumerate(CUOI)], key=lambda v: v[2]):
        v = t - t0; e = int((v - .06) * 22) if v >= .06 else 0
        if v < 0 or e >= 11: continue
        im = TI[e].copy(); tren = CAO - px * 9.6 + pz * 14.85
        im.paste((0, 0, 0, 0), (0, 0, 64, max(0, round(139 - tren))))
        if v < .06: im.paste((0, 0, 0, 0), (0, round(140 * (.45 if v < .03 else .8)), 64, 160))
        dat(W, im, gx + px * M, gy + pz * 14.85 * K, 32, 139)
    if t >= k0:
        v = t - k0; h = 13 - int(v * 34); e = int((t - kt - .4) * 18)
        im = DA[h] if h > 0 else DA[14 + int(v * 26) % 16] if t < kt + .4 else DA[e] if e < 14 else None
        if im: dat(W, im, gx, gy - CAO * K, 104, 64)
    for t0, ten in BAN:
        v = t - t0; FR, so, mui, lui, xa, d, no, ha = SG[ten]; di = max(0, min(v * 17, xa)); tan = v - xa / 17; le = mui - lui / 2
        if v < -.09: continue
        if v < 0:
            k = min(int((v + .09) / .03), 2); im = FR[so + k].transpose(Image.FLIP_LEFT_RIGHT); r = .5 if k == 2 else 0; w = im.width
            cx = (no[0] - le) * (1 - r) + (d[0] - mui) * r; cy = no[1] * (1 - r) + d[1] * r; im.paste((0, 0, 0, 0), (min(w, round(w / 2 - (le - lui / 2 - 6))), 0, w, im.height))
            dat(W, im, X - cx * K, Y - cy * K, w / 2, im.height / 2); continue
        k = 16 + int(tan * 26) if tan >= 0 else int(v * 24) % 16
        if k >= so: continue
        im = FR[k].transpose(Image.FLIP_LEFT_RIGHT); w = im.width; cx = X - (d[0] - mui) * K - di * M
        thua = (cx + w) - (X - (d[0] - lui) * K)      # phần còn nằm sau tay thì chưa hiện
        if thua > 0: im.paste((0, 0, 0, 0), (max(0, w - round(thua / K)), 0, w, im.height))
        dat(W, im, cx, Y - (d[1] - ha * di / xa) * K, w / 2, im.height / 2)
    ImageDraw.Draw(W).text((20, 16), 'Thổ đàn nữ: ' + x[3], font=F, fill='white'); A.append(W.convert('RGB'))
P = [a.quantize(200, dither=0) for a in A]
P[0].save('gen_ai/tong_hop/dan_nu_ca_bo.gif', save_all=True, append_images=P[1:], duration=30, loop=0)
ts = [BAN[0][0] - .04, BAN[0][0] + .06, BAN[1][0] - .02, BAN[1][0] + .12, BAN[2][0] - .02, BAN[2][0] + .03, BAN[2][0] + .3, BAN[2][0] + .5, k0 + .35, kt + .15, BAN[5][0] - .03, BAN[5][0] + .1, moc(18, 0), T - 1.1, T - .5]
V = Image.new('RGB', (2260, 4 * 310), 'black'); [V.paste(A[int(a / DT) + 1].resize((565, 310)), (i % 4 * 565, i // 4 * 310)) for i, a in enumerate(ts)]
V.save('C:/Users/itadori-tran/AppData/Local/Temp/claude/s/sk/a.png'); print(len(A), round(T, 2))
