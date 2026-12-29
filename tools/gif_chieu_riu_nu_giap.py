"""Rìu nữ chiêu 2 "Kim Ngưu Giáp" (BUFF ~10 giây; user 23/12: "bộ áo giáp sừng trâu vàng, buff trâu bò, đánh chiêu nào đau chiêu đấy, khả năng hồi phục"). python tools/gif_chieu_riu_nu_giap.py [khung,.. ảnh soi] = ngang; thêm 3 ở đầu = ba hướng
bổ rìu xuống đất, ánh vàng bọc người, giáp gắn từng mảnh, đầu trâu vàng phun hơi, hất sừng sau lưng đẩy lùi đối thủ -> cô đi thẳng vào hai nhát chém không lùi, máu đầy lại -> bốn nhát nặng (bổ, hất, bổ, quét), nhát nào cũng chớp cặp sừng và hồi máu.
Người: tools/chieu_riu_nu_giap.py (kn2b, 192x192, giữa chân x=88, đất y=160); hình: gen_ai/ket_qua/tho/rnu2/d_trau2, d_hoi, d_huc."""
import os, sys; sys.path.insert(0, 'tools')
from concurrent.futures import ProcessPoolExecutor
import gif_chieu_riu_nu_bai as g
from gif_chieu_riu_nu_bai import *
from gif_chieu_riu_nam import _bong, _nhuom, _khung_dt, _dau
R = 'gen_ai/ket_qua/tho/rnu2/'; N = G + 'kn2b/'; V1, V2, L2, A1, A2, B1 = [N + x + '/' for x in ('vao/east_1', 'vao/east_2', 'li/east_2', 'd1/east_1', 'd1/east_2', 'd2/east_1')]
W_, H_ = 980, 590; Y = 530; X = 275
# (thư mục, khung, giây)
BO = [(V2, 0, .05), (V2, 1, .08), (V2, 4, .07), (V2, 5, .06), (V2, 7, .055), (V2, 8, .055), (V2, 9, .05), (V2, 10, .05), (V2, 11, .055), (V1, 14, .11), (V1, 15, .1), (V1, 16, .08),
      *[(L2, k, .045) for k in (1, 2, 3, 4, 5, 6, 7)], *[(L2, k, .045) for k in (8, 9, 10, 11, 12, 13, 14)],
      (A1, 2, .06), (A1, 3, .06), (A1, 4, .08), (A1, 5, .06), (A1, 10, .07), (A1, 11, .07), (A1, 13, .1),      # 1 bổ
      (B1, 12, .13), (A2, 5, .05), (A2, 6, .06), (A2, 11, .07), (A2, 12, .07),      # 2 hất, 3 bổ
      (B1, 20, .07), (B1, 21, .05), (B1, 22, .08), (B1, 25, .06), (B1, 26, .07), (B1, 27, .08), (B1, 28, .12), (B1, 29, .1), (B1, 30, .08), (B1, 31, .07), (B1, 35, .5)]      # 4 quét ngang
S1 = np.r_[0, np.cumsum([b[2] for b in BO])]; ST = lambda n, k: S1[next(i for i, b in enumerate(BO) if b[:2] == (n, k))]
NHAP, GAM = ST(V2, 4), ST(V2, 10); D1, D2 = ST(L2, 5), ST(L2, 13); N1, N2, N3, N4 = ST(A1, 10) + .02, ST(B1, 12) + .02, ST(A2, 11) + .02, ST(B1, 25) + .02
PA2 = [(NHAP, .05), (GAM + .05, .06), (D1, .05), (D2, .05), (N1, .1), (N2, .1), (N3, .11), (N4, .2)]; HET3 = S1[-1] + sum(p for _, p in PA2)
g.NHAT_['giap'] = [([(A2, 7)], (90, 122), 1, 24, 0), None, ([(B1, 24)], (88, 118), -1, 24, 0), ([(B1, 11)], (90, 118), -1, 24, 0), ([(A2, 27)], (90, 120), 1, 26, 0)]
g.KIEU['E'] = ('Sừng trâu', 'sung_1_0', (24, 17, 232, 49), 1.)
def _d(t, h, s): return f'{N}{t}/{h}_{s}/'


S_, N_ = 'south', 'north'      # hướng xuống / lên: mỗi khung một dáng tương ứng với bảng BO, dùng đúng nhịp của hướng ngang
_XUONG = [*[(_d('vao', S_, a), k) for a, k in ((2, 0), (2, 1), (1, 7), (2, 5), (2, 6), (2, 7), (2, 8), (2, 9), (2, 10), (2, 13), (2, 14), (2, 16))], *[(_d('li', S_, 1), k) for k in range(1, 15)],
          *[(_d('d1', S_, 1), k) for k in (1, 2, 3, 3, 6, 7, 11)], (_d('d2', S_, 2), 10), *[(_d('d1', S_, 2), k) for k in (26, 27, 30, 31)], *[(_d('d2', S_, 1), k) for k in (20, 21, 22, 25, 26, 27, 28, 29, 30, 31, 35)]]
_LEN = [*[(_d('vao', N_, a), k) for a, k in ((1, 0), (1, 1), (1, 2), (1, 6), (1, 7), (1, 8), (1, 9), (2, 9), (2, 13), (1, 13), (1, 14), (1, 16))], *[(_d('li', N_, 1), k) for k in range(1, 15)],
        *[(_d('d1', N_, 2), k) for k in (3, 4, 5, 6, 9, 10, 11)], (_d('d2', N_, 1), 10), *[(_d('d1', N_, 2), k) for k in (26, 27, 30, 31)], *[(_d('d2', N_, 2), k) for k in (22, 23, 24, 27, 28, 29, 30, 31, 32, 33, 36)]]
BOS = {'east': [b[:2] for b in BO], 'south': _XUONG, 'north': _LEN}; assert len(_XUONG) == len(_LEN) == len(BO)
g.NHAT_['giap_south'] = [((36, 104, 66, 66, -58, 60), (36, 104), 1, 13, 0), None, ([(_d('d2', S_, 1), 24)], (96, 96), -1, 22, 0), ([(_d('d2', S_, 2), 8), (_d('d2', S_, 2), 9)], (94, 98), -1, 22, 0), ([(_d('d1', S_, 2), 28)], (92, 104), 1, 26, 0)]
g.NHAT_['giap_north'] = [((-44, 66, 146, 146, -20, 14), (-44, 66), 1, 13, 0), None, ([(_d('d2', N_, 2), 25)], (96, 122), -1, 22, 0), ([(_d('d2', N_, 1), 8), (_d('d2', N_, 1), 9)], (94, 120), -1, 22, 0), ([(_d('d1', N_, 2), 28)], (96, 126), 1, 26, 0)]
CHAN.update(giap=(88, 160), giap_south=(96, 136), giap_north=(96, 160))
DI2 = PchipInterpolator([0, ST(L2, 1), D1, D2, ST(A1, 2), ST(A1, 5), N1, ST(B1, 12) - .02, N2, N3 - .05, N3, N4 - .06, N4, 99], [0, 0, 26, 74, 88, 96, 122, 122, 134, 136, 158, 160, 206, 206])
DOI2 = PchipInterpolator([0, GAM, GAM + .16, D1 - .03, D1, D1 + .16, D2 - .05, D2, D2 + .16, N1, N1 + .15, N2, N2 + .14, N3, N3 + .2, N4, N4 + .5, 99], [560, 330, 440, 172, 170, 205, 215, 212, 250, 238, 262, 268, 305, 310, 322, 330, 590, 600])
CAO2 = PchipInterpolator([0, N2, N2 + .16, N3 - .02, N3 + .07, N4, N4 + .14, N4 + .34, N4 + .42, N4 + .5, 99], [0, 0, 120, 128, 0, 0, 46, 0, 9, 0, 0])
MAU = [(0, .62), (D1, .62), (D1 + .05, .5), (D1 + .3, .58), (D2, .6), (D2 + .05, .48), (D2 + .3, .56), (N1, .56), (N1 + .25, .7), (N2, .7), (N2 + .2, .8), (N3, .8), (N3 + .2, .89), (N4, .89), (N4 + .3, 1)]; MAUD = [(0, 1), (N1, 1), (N1 + .08, .72), (N2, .72), (N2 + .08, .5), (N3, .5), (N3 + .08, .27), (N4, .27), (N4 + .1, 0)]


def trau(f, H='east'):      # đầu trâu vàng (không nanh, miệng ngậm): cổ mờ dần xuống dưới, hơi thở mờ dần ở mép ảnh
    if ('trau', H, f) not in g._v: a = np.array(anh(f'{R}{dict(east='d_trau2', south='d_trs', north='d_trn')[H]}/{f:02d}.png')).astype(float); h, w = a.shape[:2]; a[..., 3] *= np.clip((h - 4 - np.arange(h)) / 46, 0, 1)[:, None]; mep = np.minimum(w - 1 - np.arange(w), 99 if H == 'east' else np.arange(w)); a[105:, :, 3] *= np.clip(mep / 22, 0, 1)[None]; g._v[('trau', H, f)] = Image.fromarray(a.astype(np.uint8))
    return g._v[('trau', H, f)]


def mau(P, x, y, v, mt):      # thanh máu tạm để dễ hiểu (không phải hình của chiêu)
    d = ImageDraw.Draw(P); d.rectangle((x - 42, y, x + 42, y + 8), fill=(16, 14, 20, 255)); d.rectangle((x - 40, y + 2, x - 40 + 80 * v, y + 6), fill=mt) if v > .01 else 0


def giap(P, t, H='east', X=X, Y0=Y):
    HH[0] = 'giap' if H == 'east' else 'giap_' + H; GX, GY = CHAN[HH[0]]; CHON[0] = os.environ.get('VET', 'C'); RUNG[0] = 0; tau, dung = rn._warp(t, PA2); that = lambda v: rn._that_gio(v, PA2); i = min(len(BO) - 1, int(np.searchsorted(S1, tau, 'right')) - 1); vat = []; ngang = H == 'east'; doc = {'east': 0, 'south': .545, 'north': -.545}[H]; xa = {'east': 1, 'south': 1.3, 'north': 1.15}[H]; NHIN = {'east': 'west', 'south': 'north', 'north': 'south'}[H]
    cx_ = lambda v: X + float(DI2(v)) * ngang; cy_ = lambda v: Y0 + float(DI2(v)) * doc; dx_ = lambda v: X + float(DOI2(v)) if ngang else X + 14; dy_ = lambda v: Y0 + doc * (float(DI2(v)) + (float(DOI2(v)) - float(DI2(v))) * xa); gx, Y, ox, oy = cx_(tau), cy_(tau), dx_(tau), dy_(tau) + (0 if ngang else .5); cao = float(CAO2(tau)) * (.5 if H == 'south' else 1); truoc = max(Y, oy)
    c, _ = khung_nguoi(*BOS[H][i]); toi_ = em((tau - NHAP) / .15) * (1 - em((tau - GAM - .35) / .25)) + em((tau - N4 + .16) / .1) * (1 - em((t - that(N4) - .4) / .3)); P.alpha_composite(Image.new('RGBA', P.size, (24, 12, 10, int(135 * min(1, toi_))))) if toi_ > .01 else 0
    w = t - that(GAM - .12)      # đầu trâu vàng phun hơi, hất sừng sau lưng rồi thu vào bộ giáp
    if 0 <= w < .78:
        f = ((0, 2, 4, 5, 6, 6, 7, 7, 8) if ngang else (0, 1, 2, 3, 4, 5, 6, 7, 8))[min(8, int(w / .06))]; thu = em((w - .52) / .26); z = (.9 + .15 * em(w / .12)) * (1 - .72 * thu); a = _nhuom(co(trau(f, H), z * (1 if ngang else .86)), (255, 236, 160), .7 * (1 - em(w / .12)) + .6 * thu); vat.append((-999, lambda a=a, thu=thu, w=w: giua(P, a, gx + (6 - 6 * thu) * ngang, Y - (250 if ngang else 226) + 170 * thu, em(w / .07) * (1 - em((w - .7) / .08))))); RUNG[0] = max(RUNG[0], 9 * np.exp(-max(0, w - .12) / .22) * (w > .1))
    sang = 0
    for th in (D1, D2): sang = max(sang, .75 * (0 <= t - that(th) < .07))
    if sang: c = _nhuom(c, (255, 226, 130), sang)
    hs = [(D2, .5, 1), (N1, .24, .6), (N2, .24, .6), (N3, .24, .6), (N4, .7, 1)]      # (lúc, dài, đậm)
    for th, dai, mo in hs:      # dải hồi máu xanh ngọc cuộn quanh người
        w = t - that(th) - .06
        if 0 <= w < dai: b = co(anh(f'{R}d_hoi/{int(t / .05) % 8:02d}.png'), .95 + .1 * em(w / .3)); ro = mo * em(w / .08) * (1 - em((w - dai * .55) / (dai * .45))); vat.append((Y - .2, lambda b=b, w=w, ro=ro: giua(P, b, gx, Y - 84 - 26 * w, ro))); b2 = b.copy(); b2.paste((0, 0, 0, 0), (0, 0, b.width, int(b.height * .76))); vat.append((Y + .4, lambda b2=b2, w=w, ro=ro: giua(P, b2, gx, Y - 84 - 26 * w, ro * .85)))
    giua(P, _bong(c, .3), gx + 2 * (c.width / 2 - GX), Y + 4); vat.append((Y, lambda: dan(P, c, gx - 2 * GX, Y - 2 * GY)))
    for m, th in ((0, N1), (3, N2), (4, N3), (2, N4)):      # vệt rìu hình sừng khía
        dau_ = .07 if m == 3 else .045; w = t - that(th); h = min(1, (tau - th + dau_) / dau_); d = 0 if w < .05 else em((w - .05) / (.3 if m == 2 else .22))
        if tau < th - dau_ or h <= .05 or d >= .97: continue
        b = vet_riu(m, h, d); vat.append((Y + 1 if ngang else truoc + 1 if H == 'south' else Y + .5 if m == 2 else Y - .1, lambda b=b, x_=cx_(th), y_=cy_(th): dan(P, b, x_ - 2 * (GX + 24), y_ - 2 * (GY + 24))))
    if tau < GAM: a, q = _khung_dt('chay', int(tau * 26), NHIN)
    elif tau < GAM + .2: a, q = _dau('trung2', 4 if tau < GAM + .1 else 6, 'west')
    elif tau < D1: a, q = _khung_dt('j1', min(6, max(0, int(6 - (D1 - tau) / .045))), NHIN) if tau > D1 - .27 else _khung_dt('chay', int(tau * 26), NHIN)
    elif tau < D2: w = tau - D1; a, q = _dau('trung2', 5, 'west') if w < .12 else _khung_dt('j1', min(6, max(0, int(6 - (D2 - tau) / .04))), NHIN)
    elif tau < N2: w = tau - (N1 if tau >= N1 else D2); a, q = _dau('trung2', rn.TRUNG[min(len(rn.TRUNG) - 1, int(w / .036))] if tau < N1 else min(9, 4 + int(w / .04)), 'west')
    elif tau < N3: a, q = _dau('nga2', 4 if tau < N2 + .08 else 5 if tau < N2 + .18 else 6, 'west')
    elif tau < N4: a, q = _dau('nga2', 7 if tau < N3 + .1 else 8, 'west')
    else: w = tau - N4; a, q = _dau('nga2', 6 if w < .32 else 7 if w < .4 else 9, 'west')
    for th, y_, z in ((D1, 78, .5), (D2, 84, .5), (N1, 62, .95), (N2, 74, 1.), (N3, 40, 1.1), (N4, 60, 1.75)):
        w = t - that(th); lon = th == N4; no = th > D2 + .01
        if 0 <= w < .07 and no: a = _nhuom(a, (255, 244, 214), .75)
        if 0 <= w < .2 and not no: tt = co(rn.hu('tia', 'tu_dien')[min(2, int(w * 15))], 1.05); vat.append((truoc + 3, lambda tt=tt, x_=cx_(th) + (62 if ngang else 14), y_=cy_(th) - (y_ if ngang else 46 if H == 'south' else 104), w=w: giua(P, tt, x_, y_, 1 - em((w - .1) / .1)))); RUNG[0] = max(RUNG[0], 4 * np.exp(-w / .07))
        if no and 0 <= w < .36: f = 0 if w < .1 else 1 if w < .16 else 2 if w < .22 else 3; zz = z * (.62 + .38 * em(w / .07)) * (1 + .5 * em((w - .1) / .26)); b = co(anh(f'{R}d_huc/{f:02d}.png'), zz); vat.append((truoc + 3 if H != 'north' else Y - .05, lambda b=b, x_=dx_(th) - 4, y_=dy_(th) - y_ - 14: giua(P, b, x_, y_))); RUNG[0] = max(RUNG[0], (22 if lon else 12) * np.exp(-w / .09))
    r_ = 3 * (-1) ** int(t * 40) if dung and tau > D2 + .1 else 0; giua(P, _bong(a, .26 - .1 * min(1, cao / 90)), ox, oy + 5); vat.append((Y - .3 if ngang else oy, lambda: dan(P, a, ox + r_ - 2 * q[0], oy - cao - 2 * q[1])))
    for _, x in sorted(vat, key=lambda z: z[0]): x()
    if ngang or H == 'north' or tau > 1.1: mau(P, gx, Y + (18 if H != 'south' else -168), np.interp(tau, *zip(*MAU)), (92, 226, 132, 255))
    mau(P, ox, oy + (18 if H != 'north' else -158), np.interp(tau, *zip(*MAUD)), (226, 74, 60, 255))
    w = t - that(N4)
    if 0 <= w < .1: P.alpha_composite(Image.new('RGBA', P.size, (255, 236, 180, int(140 * np.exp(-w / .035)))))


def khung_g(k):
    W = Image.new('RGBA', (W_, H_), (64, 78, 60, 255)); P = Image.new('RGBA', W.size); giap(P, k * DT); r = RUNG[0]; P = ImageChops.offset(P, round(r * (-1) ** k), round(r * .6 * (-1) ** (k // 2))) if r >= 1 else P; W.alpha_composite(P); ImageDraw.Draw(W).text((12, 8), 'Kim Ngưu Giáp (rìu nữ, chiêu 2)', font=F, fill='white'); return W.convert('RGB')


def khung_3(k):      # ba hướng cạnh nhau
    W = Image.new('RGB', (2260, 860))
    for h, x0, w, x, y, ten in (('east', 0, 940, 270, 660, 'ngang'), ('south', 940, 660, 320, 480, 'xuống'), ('north', 1600, 660, 320, 740, 'lên')):
        B_ = Image.new('RGBA', (w, 860), (64, 78, 60, 255)); P = Image.new('RGBA', B_.size); giap(P, k * DT, h, x, y); r = RUNG[0]; P = ImageChops.offset(P, round(r * (-1) ** k), round(r * .6 * (-1) ** (k // 2))) if r >= 1 else P; B_.alpha_composite(P); ImageDraw.Draw(B_).text((12, 8), 'Kim Ngưu Giáp, ' + ten, font=F, fill='white'); W.paste(B_.convert('RGB').crop((2, 0, w - 2, 860)), (x0 + 2, 0))
    return W


def khung_3q(k): return khung_3(k).quantize(250, dither=0)


def khung_gq(k): return khung_g(k).quantize(250, dither=0)


if __name__ == '__main__':
    ba = '3' == sys.argv[1] if len(sys.argv) > 1 else False; sys.argv = sys.argv[:1] + sys.argv[1 + ba:]; n = int(HET3 / DT); soi = len(sys.argv) > 2; I = [int(x) for x in sys.argv[1].split(',')] if soi else range(n); print(n, 'khung', round(HET3, 2), 'giây; mốc', {a: round(rn._that_gio(v, PA2) / DT) for a, v in dict(nhap=NHAP, gam=GAM, D1=D1, D2=D2, N1=N1, N2=N2, N3=N3, N4=N4).items()})
    with ProcessPoolExecutor(8) as ex: L = list(ex.map((khung_3 if soi else khung_3q) if ba else khung_g if soi else khung_gq, I))
    if soi:
        if ba:
            V = Image.new('RGB', (2 * 2260, -(-len(L) // 2) * 860))
            for j, a in enumerate(L): V.paste(a, (j % 2 * 2260, j // 2 * 860)); ImageDraw.Draw(V).text((j % 2 * 2260 + 420, j // 2 * 860 + 6), str(I[j]), font=F, fill='yellow')
            V.resize((V.width // 3, V.height // 3)).save(sys.argv[2]); sys.exit()
        V = Image.new('RGB', (3 * W_, -(-len(L) // 3) * H_))
        for j, a in enumerate(L): V.paste(a, (j % 3 * W_, j // 3 * H_)); ImageDraw.Draw(V).text((j % 3 * W_ + 420, j // 3 * H_ + 6), str(I[j]), font=F, fill='yellow')
        V.resize((V.width // 2, V.height // 2)).save(sys.argv[2])
    else:
        with ProcessPoolExecutor(2) as ex: list(ex.map(rn.luu, [(L, f'gen_ai/tong_hop/riu_nu_chieu2_{"3huong" if ba else "giap"}{e}.gif', ms) for e, ms in (('', 30), ('_cham', 90))]))
