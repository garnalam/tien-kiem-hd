"""Ảnh động chiêu phi tiêu nam (Dạ Ảnh, Hỏa), 3 hướng + đấu 1 người, số đo theo máy quay thật. python tools/gif_chieu_tieu_nam.py 1 [soi khung,khung... ảnh soi]
Hiệu ứng từ gen_ai/ket_qua/hoa/<bộ>/ (PixelLab), tiêu bay = chien_dau/tieu4_nam_tran.png; ở đây chỉ co giãn, xoay, lật, đặt chỗ, mờ dần.
1. Dội Đá (user chọn A 21/12): ném tiêu thật thấp, tiêu dội từ con này sang con kia (mỗi lần nhanh hơn), để lại sợi sắt nung đỏ nối các con; lần cuối bay vòng về đúng tay anh.
   Bắt được thì sợi sắt nguội đi, mọi vết cứa cùng bùng lửa, cả bầy khuỵu một lượt. Đấu 1 người: tiêu vào địch, xuống đất, lại vào địch, ba lần mới về tay.
2. Ghim Bóng (user chọn B 21/12): ném chúc tiêu cắm đất giữa bầy, rãnh lửa chạy tới bóng từng con, bóng cháy (có đinh lửa) giữ chân, quái gồng run;
   anh đứng chỉ hai ngón tay; nắm tay giật về: sợi chỉ lửa căng, tiêu bật lên bay về tay, bóng rách toạc, cả bầy khuỵu. Đấu 1 người: đối thủ đang lao tới bị ghim giữa đường.
3. Thằng Tiêu (user chọn B 21/12, "phi tiêu cần động tác mãn nhãn"): tiêu buộc dây lửa, múa như dây phi tiêu: đá tiêu trúng con gần (bật ngửa),
   đấm thẳng bắn tiêu xa (trúng rồi giật con đó lại một bước), vắt dây qua vai cho tiêu vòng sau lưng nện xuống con thứ ba (khuỵu),
   hạ tấn quất một số tám lửa lớn qua cả bầy (con nào bị quét thì xoay tròn), số tám bừng cháy rồi tan, cả bầy khuỵu, tiêu về tay. Đấu 1 người: mỗi nhát giữ đối thủ ở ngoài tầm.
Chiêu 1-3 trên bị user chê (21/12) -> BỘ NINJA, phím n1..n5 (ra gen_ai/tong_hop/tieu_nam_ninja_chieu<k>.gif):
n1. Ảnh Bộ Liên Trảm: lao chữ Z (tàn ảnh bóng đỏ), cầm tiêu cắt con 1 (choáng), đá xoay con 2 (bật ngửa), lộn trên không ném tiêu ghim con 3 (gồng run),
   đáp quỳ; rãnh lửa chạy theo đúng đường chữ Z tới chỗ tiêu ghim, cột lửa bùng ở mỗi con (con bị ghim: cột lớn), cả bầy khuỵu, tiêu bật lên rơi về tay.
n2. Yên Ẩn: bom khói biến mất, quái quay quanh tìm; chớp hiện sau lưng 3 con đâm (dấu lửa đen đỏ cắm lại), lộn ngược tan vào khói,
   hiện lại chỗ cũ búng tay: dấu nào cũng bùng lửa đen đỏ; con đứng ngoài chỉ giật mình. Đấu 1 người: đối thủ quay tìm, bị đâm ba lần từ sau lưng.
n5. Khẩu Ký Triệu Hồi: xem đầu bảng T6.
n4. Phân Thân: xem đầu bảng T5.
n3. Tam Ba Hỏa Ấn: xem đầu hàm mo4. (nhoadon. Hỏa Độn, user bỏ 21/12: lùi kết ấn, thổi cầu lửa lớn lăn qua bầy (vệt cháy), bật nhảy ném 2 tiêu gốc xuyên cầu lửa ghim 2 con xa, cầu lửa tới thì bùng lớn; đáp quỳ.)"""
import sys; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image, ImageDraw, ImageOps
import gif_chieu_dao_nam as dn
from gif_chieu_dao_nam import quai, _tan, doc, dan, giua, co, em, day, F, NG, SA, HG, CH
from gif_chieu_dao_nu import nguoi, nghieng, trang as dn_trang
import gif_chieu_dao_nu as gdu
nguoi('dung', 0); NGA_K = [0, 1, 2, 2] + list(range(7, len(gdu._ng['nga'])))      # khung 3-6 của bộ ngã có vệt chém AI vẽ thêm
from chieu_tieu_nam import BO as BO_
DT = .02; C = 45.7; K1 = 'gen_ai/ket_qua/hoa/'; B = {}; RUNG = {}; GAME = False; XUAT = {}; _m = {}
HUONG = ('east', 'south', 'north')


def hu(ten, bo='doi_da'):
    if (bo, ten) not in _m: _m[(bo, ten)] = doc(f'{K1}{bo}/{ten}/*.png')
    return _m[(bo, ten)]


def xoay():      # tiêu bay: 16 khung xoay
    if 'xoay' not in _m: a = Image.open('chien_dau/tieu4_nam_tran.png').convert('RGBA'); _m['xoay'] = [a.crop((i * 72, 0, i * 72 + 72, 72)) for i in range(16)]
    return _m['xoay']


DON = ['kn1_doi_da']


def moc(h):      # chỗ bắt đầu từng đoạn trong lan30 (0 là thế gốc)
    i = 1; M = {}
    for d, _, ks in BO_[DON[0]][h]:
        d = d.split('~')[-1]
        while d in M: d += '2'      # đoạn lặp lại (Thằng Tiêu: e, f, e) -> e, f, e2
        M[d] = i; M['#' + d] = len(ks); i += len(ks)
    M['het'] = i; return M


NEM = {'east': 1, 'south': 1, 'north': 3}; BAT = {'east': 2, 'south': 2, 'north': 2}      # khung buông tiêu (trong đoạn b), khung tiêu vào tay (trong đoạn e)
TAY_NEM = {'east': (74, -92), 'south': (-58, -74), 'north': (44, -70)}      # chỗ tiêu rời tay (điểm màn so với chân)
QUAI1 = {'east': [(0, 2.8, .8), (1, 4.0, -.9), (2, 5.0, 1.0), (0, 6.2, -.7), (1, 7.3, .6)], 'doc': [(0, 3.4, 1.0), (1, 4.4, -1.2), (2, 5.4, 1.3), (0, 6.4, -1.0), (1, 7.4, .9)]}
DAU = [('n', 4.6, 0.), ('d', 6.3, 1.0), ('n', 4.6, 0.), ('d', 3.1, -1.1), ('n', 4.6, 0.)]      # đấu 1 người: n = trúng người, d = dội đất
Z_TRUNG = 1.15; TOC0 = 820.; TANG = 1.22; TOC_VE = 1050.


def cho(h, X, Y, d, l, z=0.):
    hx, hy = HG['east' if h == 'dau' else h]; x, y = (X + d * NG, Y + l * SA) if hx else (X + l * NG, Y + hy * d * SA); return x, y - z * C, y


def tam_tieu(a):      # tâm phi tiêu trong một khung người: trung bình các điểm viền đỏ cam rực
    b = np.array(a).astype(int); m = (b[..., 3] > 200) & (b[..., 0] > 215) & (b[..., 1] > 70) & (b[..., 1] < 175) & (b[..., 2] < 90); y, x = np.nonzero(m)
    return (2 * (x.mean() - CH[0]), 2 * (y.mean() - CH[1])) if len(x) > 8 else (30, -80)


HS = .07      # khựng lại ở mỗi cú dội (tiêu cắm vào rồi bật ra)


def duong(h, X, Y):      # đường bay: P = [(x, y màn, y đất, loại điểm, số)], T = giờ chạm từng điểm (thật, đã cộng khựng), BT chỗ bắt, tC giờ bắt
    hh = 'east' if h == 'dau' else h; f, gg, s0 = B[hh]; M = moc(hh); tR = s0[M['b'] + NEM[hh]]
    tx, ty = TAY_NEM[hh]; P = [(X + tx, Y + ty, Y + 1, 'tay', -1)]
    if h == 'dau': L = [(*cho(h, X, Y, d, l, Z_TRUNG if k == 'n' else .05), k, 0) for k, d, l in DAU]
    else: L = [(*cho(h, X, Y, d, l, Z_TRUNG), 'q', j) for j, (_, d, l) in enumerate(QUAI1['east' if h == 'east' else 'doc'])]
    P += L; T = [tR]; v = TOC0
    for i, (a, b) in enumerate(zip(P[:-1], P[1:])): T.append(T[-1] + (HS if i else 0) + np.hypot(b[0] - a[0], b[1] - a[1]) / v); v *= TANG
    bx, by = tam_tieu(f[M['e'] + BAT[hh]]); q = P[-1]; tC = T[-1] + HS + (np.hypot(X + bx - q[0], Y + by - q[1]) * 1.25) / TOC_VE
    if h == 'dau' and 'east' in XUAT: k = (XUAT['east'] - tR) / (tC - tR); T = [tR + (x - tR) * k for x in T]; tC = XUAT['east']      # đấu 1 người: khớp giờ bắt với khung người
    return P, T, (X + bx, Y + by), tC


def vi_tri(P, T, BT, tC, t, Q=None):      # tiêu ở đâu lúc t: (x, y, y đất, chặng, hướng bay (dx, dy) hoặc None lúc đang cắm). Q: điểm đã dời theo quái bị đẩy
    Q = Q or P
    if t < T[0] or t >= tC: return None
    n = len(T)
    for i in range(n):
        st = T[i] + (HS if i else 0); a = Q[i]
        if t < st: return a[0], a[1], a[2], i, None
        b = Q[i + 1][:3] if i + 1 < n else (BT[0], BT[1], P[0][2]); e = T[i + 1] if i + 1 < n else tC
        if t < e:
            u = (t - st) / (e - st)
            if i + 1 < n: x, y = a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u
            else:      # chặng cuối bay vòng về tay
                dx, dy = b[0] - a[0], b[1] - a[1]; cx, cy = (a[0] + b[0]) / 2 - dy * .28, (a[1] + b[1]) / 2 + dx * .28 - 30
                x = (1 - u) ** 2 * a[0] + 2 * u * (1 - u) * cx + u * u * b[0]; y = (1 - u) ** 2 * a[1] + 2 * u * (1 - u) * cy + u * u * b[1]
            u2 = min(1, u + .04)
            if i + 1 < n: x2, y2 = a[0] + (b[0] - a[0]) * u2, a[1] + (b[1] - a[1]) * u2
            else: x2 = (1 - u2) ** 2 * a[0] + 2 * u2 * (1 - u2) * cx + u2 * u2 * b[0]; y2 = (1 - u2) ** 2 * a[1] + 2 * u2 * (1 - u2) * cy + u2 * u2 * b[1]
            return x, y, a[2] + (b[2] - a[2]) * u, i, (x2 - x, y2 - y)
    return None


def soi(P, p0, p1, a, mo):      # một đoạn sợi sắt nung giữa hai điểm màn
    L = np.hypot(p1[0] - p0[0], p1[1] - p0[1]) / 2
    if L < 2: return
    b = a.crop(a.getbbox()); b = b.resize((max(2, round(L)), b.height), Image.NEAREST).rotate(-np.degrees(np.arctan2(p1[1] - p0[1], p1[0] - p0[0])), resample=Image.NEAREST, expand=True)
    giua(P, b, (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2, mo)


def xoay_ve(a, goc, z):      # xoay hình quanh tâm theo góc màn (độ, y xuống)
    return co(a, z).rotate(-goc, resample=Image.NEAREST, expand=True)


def vet_bay(P, x, y, d, t, toc):      # vệt lửa sau tiêu: đầu vệt ở tiêu, đuôi kéo ngược hướng bay, dài theo tốc độ
    a = hu('vet')[1 + int(t * 20) % 8]; a = a.crop(a.getbbox()); a = a.crop((int(a.width * .45), 0, a.width, a.height)); L = float(np.clip(toc / 1000, .7, 1.15)) * 46; a = a.resize((max(4, round(L)), a.height), Image.NEAREST)      # chỉ lấy khúc sáng gần đầu, ngắn
    g = np.degrees(np.arctan2(d[1], d[0])); b = a.rotate(-g, resample=Image.NEAREST, expand=True); n = np.hypot(*d) + 1e-6; giua(P, b, x - d[0] / n * L, y - d[1] / n * L, .95)


NO = .09      # lửa chạy dọc sợi sắt: mỗi chặng bao lâu


def doi_da(P, h, X, Y, t):
    hh = 'east' if h == 'dau' else h; f, gg, s0 = B[hh]; cur = max([i for i in range(len(gg)) if s0[i] <= t + 1e-6], default=0); RUNG[h] = 0; vat = []
    Pt, T, BT, tC = duong(h, X, Y); n = len(Pt)
    # quái bị tiêu cắm vào thì bị đẩy lùi theo hướng bay; mọi thứ bám theo chỗ đã dời
    tno = [tC + .1 + NO * i for i in range(n)]      # lúc lửa chạy tới điểm i
    def doi_cho(i):
        if Pt[i][3] in ('tay', 'd'): return 0., 0.
        a, b = Pt[i - 1], Pt[i]; ux, uy = b[0] - a[0], b[1] - a[1]; m = np.hypot(ux, uy) + 1e-6; s = 30 * em((t - T[i]) / .09) + 10 * em((t - tno[i]) / .08)
        if h == 'dau': s = sum(24 * em((t - T[k]) / .09) for k in range(1, n) if Pt[k][3] == 'n') + 14 * em((t - tno[n - 1]) / .08); ux, uy, m = 1, 0, 1
        return ux / m * s, uy / m * s * (.45 if h == 'east' or h == 'dau' else 1)
    D = [doi_cho(i) for i in range(n)]; Q = [(p[0] + d[0], p[1] + d[1], p[2] + d[1] * .3) + tuple(p[3:]) for p, d in zip(Pt, D)]
    vt = vi_tri(Pt, T, BT, tC, t, Q)
    # sợi sắt nung: nối các điểm đã dội; bắt được thì chớp trắng, lửa chạy dọc sợi từ con đầu tới con cuối, đoạn lửa đi qua thì nguội rồi tan
    if t >= T[1] + HS * 0:
        k = (vt[3] if vt else n - 1); dau_ = [p[:2] for p in Q[1:k + 1]]
        if vt and vt[3] < n - 1 and vt[4] is not None: dau_.append(vt[:2])
        key = max(p[2] for p in Q[1:k + 1]) + .5
        for i, (p0, p1) in enumerate(zip(dau_[:-1], dau_[1:]), 1):
            if t < tC: a, mo = hu('soi')[int(t * 14) % 6], 1.
            elif t < tno[i]: a, mo = dn_trang(hu('soi')[int(t * 14) % 6], .85 if t - tC < .1 else .35), 1.
            else: v = t - tno[i]; a = hu('soi_nguoi')[min(8, int(v * 16))]; mo = 1 - em((v - .4) / .3); a = _tan(a, em((v - .35) / .35)) if v > .35 else a
            if mo > .02: vat.append((key, lambda p0=p0, p1=p1, a=a, mo=mo: soi(P, p0, p1, a, mo)))
            v = t - tno[i - 1]
            if 0 <= v < NO:      # đốm lửa đang chạy trên đoạn này
                u = v / NO; x, y = p0[0] + (p1[0] - p0[0]) * u, p0[1] + (p1[1] - p0[1]) * u; b = co(hu('dap_c')[1 + int(t * 30) % 2], .34); vat.append((key + .1, lambda b=b, x=x, y=y: giua(P, b, x, y)))
    # cú dội: chớp lóa + tia lửa phun theo hướng tiêu bật ra, khựng, rung
    for i in range(1, n):
        p = Q[i]; v = t - T[i]; q = Q[i + 1] if i + 1 < n else (BT[0], BT[1]); g = np.degrees(np.arctan2(q[1] - p[1], q[0] - p[0]))
        if 0 <= v < .27: b = xoay_ve(hu('dap_a')[min(8, 1 + int(v * 30))], g, .62 if Pt[i][3] != 'd' else .7); vat.append((p[2] + 1, lambda b=b, p=p, v=v: giua(P, b, p[0], p[1], 1 - em((v - .2) / .07))))
        if 0 <= v < HS: RUNG[h] = 5
    # tiêu bay (kèm vệt lửa), lúc cắm vào thì phóng to một nhịp
    if vt:
        z = .78 * (1.18 if vt[4] is None else 1.); b = co(xoay()[int(t * 50) % 16], z); key = vt[2] + 2
        if vt[4] is not None: i = vt[3]; toc = TOC0 * TANG ** i if i < n - 1 else TOC_VE; vat.append((key - .05, lambda x=vt[0], y=vt[1], d=vt[4], toc=toc: vet_bay(P, x, y, d, t, toc)))
        vat.append((key, lambda b=b, x=vt[0], y=vt[1]: giua(P, b, x, y)))
    # bắt tiêu: chớp sáng ở tay; lửa chạy tới con nào thì con đó nổ tung lửa
    v = t - tC
    if 0 <= v < .22: b = co(hu('bat')[min(3, int(v * 18))], .5); vat.append((Y + 3, lambda b=b, v=v: giua(P, b, BT[0], BT[1], 1 - em((v - .14) / .08))))
    if 0 <= v < .08: RUNG[h] = 3
    da = set()
    for i in range(1, n):
        if Pt[i][3] == 'd' or (Pt[i][0], Pt[i][1]) in da: continue
        da.add((Pt[i][0], Pt[i][1])); p = Q[i]; j = max(k for k in range(1, n) if (Pt[k][0], Pt[k][1]) == (Pt[i][0], Pt[i][1])); v = t - tno[j]
        if 0 <= v < .44: b = co(hu('bung')[min(6, int(v * 16))], .72); vat.append((p[2] + 1.5, lambda b=b, p=p, v=v: giua(P, b, p[0], p[1] - 6, 1 - em((v - .3) / .14))))      # khung 7+ của bộ nổ thành cục đỏ sẫm: bỏ
        if 0 <= v < .12: RUNG[h] = 7
    # quái / đối thủ
    def chop(c, tt):      # chớp trắng khi bị tiêu cắm vào / lúc nổ
        return dn_trang(c, .75) if any(0 <= t - q < .06 for q in tt) else c
    if h == 'dau':
        ts = [T[i] for i in range(n) if Pt[i][3] == 'n']; x = cho(h, X, Y, 4.6, 0.)[0] + D[n - 1][0]; yg = cho(h, X, Y, 4.6, 0.)[2]
        trung = [q for q in ts if 0 <= t - q < .3]; vc = t - tno[n - 1]
        if vc >= 0: c, (fx, fy) = nguoi('nga', NGA_K[min(len(NGA_K) - 1, int(vc * 14))]); c = c.transpose(Image.FLIP_LEFT_RIGHT); fx = c.width - fx
        elif trung: c, (fx, fy) = nguoi('trung', int((t - trung[-1]) * 22)); c = c.transpose(Image.FLIP_LEFT_RIGHT); fx = c.width - fx
        elif ts and t > ts[0]: c, (fx, fy) = nguoi('trung', 2 + int(t * 6) % 2); c = c.transpose(Image.FLIP_LEFT_RIGHT); fx = c.width - fx
        else: c, (fx, fy) = nguoi('dung', int(t * 10))
        c = chop(c, ts + [tno[n - 1]]); vat.append((yg, lambda c=c, x=x, yg=yg, fx=fx, fy=fy: dan(P, c, x - 2 * fx, yg - 2 * fy)))
    else:
        for j, (loai, d, l) in enumerate(QUAI1['east' if h == 'east' else 'doc']):
            i = j + 1; x, _, y = cho(h, X, Y, d, l); x += D[i][0]; y += D[i][1]; th = T[i]; tk = tno[i]; ux = Pt[i][0] - Pt[i - 1][0]; trai = x > X if h == 'east' else j % 2 == 0; lac = 0; ng_ = 0
            if t < th: c = quai(loai, int(t * 6 + j) % 3)
            elif t < th + .26: v = t - th; c = quai(loai, 0 if v < .1 else 1, True); trai = ux < 0; ng_ = (16 if ux > 0 else -16) * (1 - em((v - .08) / .18))      # bị cắm: giật ngửa theo hướng tiêu
            elif t < tk: c = quai(loai, 2 + int(t * 8 + j) % 3, True); trai = ux < 0; lac = 3 * np.sin(t * 9 + j * 2)
            else: v = t - tk; c = quai(loai, 5 + min(4, int(v * 18)), True); trai = ux < 0; lac = 5 * np.sin(v * 70) * (v < .14)      # nổ: rạp xuống ngay
            c = chop(c.transpose(Image.FLIP_LEFT_RIGHT) if trai else c, [th, tk])
            if ng_: c, (fx, fy) = nghieng(c, ng_); vat.append((y, lambda c=c, x=x, y=y, fx=fx, fy=fy: dan(P, c, x - 2 * fx + 96 - 96, y - 2 * fy + 2 * 64 - 2 * 64)))
            else: vat.append((y, lambda c=c, x=x, y=y, lac=lac: dan(P, c, x + lac - 96, y - 2 * 64)))
    vat.append((Y, lambda: day(P, f[cur], X, Y, 1, (CH[0], 0, CH[0], CH[1]))))
    for _, v in sorted(vat, key=lambda z: z[0]): v()


# 2. Ghim Bóng (user chọn B 21/12)
QUAI2 = {'east': [(0, 3.3, .9), (1, 4.0, -1.3), (2, 6.3, -1.0), (0, 6.9, 1.0), (1, 5.2, 1.75)], 'doc': [(0, 4.3, 1.4), (1, 5.0, -1.7), (2, 7.4, -1.3), (0, 8.0, 1.25), (1, 6.3, 2.15)]}
CAM2 = {'east': (5.0, -.15), 'doc': (6.0, -.15)}; CAM_DAU = (3.95, .35); GIAT = {'east': 2, 'south': 1, 'north': 4}; BAT2 = {'east': 2, 'south': 3, 'north': 5}      # khung nắm tay giật (trong e), khung tiêu vào tay (trong f)
TAY_GIAT = {'east': (40, -80), 'south': (-34, -74), 'north': (34, -70)}; BAY2 = .17; LAN = .2      # giờ tiêu bay xuống; lửa chạy từ tiêu tới chân mỗi con


def gio2(h, X, Y):      # các mốc giờ của Ghim Bóng: buông tiêu, cắm đất, giật, bắt
    hh = 'east' if h == 'dau' else h; f, gg, s0 = B[hh]; M = moc(hh)
    tR = s0[M['b'] + (2 if hh == 'north' else 0)]; tL = tR + BAY2; tY = s0[M['e'] + GIAT[hh]]; tC = s0[M['f'] + BAT2[hh]]
    a, b_ = (CAM_DAU if h == 'dau' else CAM2['east' if h == 'east' else 'doc']); cx, cyz, cy = cho(h, X, Y, a, b_)
    sx, sy = tam_tieu(f[M['b'] - 1]); bx, by = tam_tieu(f[M['f'] + BAT2[hh]])
    return tR, tL, tY, tC, (X + sx, Y + sy), (cx, cy), (X + bx, Y + by)


def tieu_cam(P, x, y, t):      # tiêu cắm nghiêng xuống đất: xoay, cắt phần ngập đất
    a = co(xoay()[0], .78).rotate(-32, resample=Image.NEAREST, expand=True); a = a.crop(a.getbbox()); a = a.crop((0, 0, a.width, int(a.height * .72)))
    rg = .6 * np.sin(t * 60) if t < .25 else 0; P.alpha_composite(a, (round(x - a.width / 2 + rg), round(y - a.height + 6)))


def ghim_bong(P, h, X, Y, t):
    hh = 'east' if h == 'dau' else h; f, gg, s0 = B[hh]; cur = max([i for i in range(len(gg)) if s0[i] <= t + 1e-6], default=0); RUNG[h] = 0; vat = []
    tR, tL, tY, tC, S0, CC, BT = gio2(h, X, Y); NEN = Y - 999
    if h == 'dau':
        u = em(min(1, t / (tL + LAN * .6))); dd = 6.3 + (4.75 - 6.3) * u; ds = [(None, dd, 0.)]
    else: ds = QUAI2['east' if h == 'east' else 'doc']
    CH_ = [cho(h, X, Y, d, l) for _, d, l in ds]; tG = [tL + .06 + LAN * min(1, np.hypot(c[0] - CC[0], c[2] - CC[1]) / 150) for c in CH_]
    tT = tY + .05      # bóng rách
    # tiêu bay xuống, cắm đất
    if tR <= t < tL:
        u = (t - tR) / BAY2; x = S0[0] + (CC[0] - S0[0]) * u; y = S0[1] + (CC[1] - 14 - S0[1]) * u; d = (CC[0] - S0[0], CC[1] - S0[1])
        vat.append((CC[1] + 2, lambda x=x, y=y, d=d: (vet_bay(P, x, y, d, t, 1000), giua(P, co(xoay()[int(t * 50) % 16], .78), x, y))))
    v = t - tL
    if 0 <= v < .45: b = co(hu('cam_no', 'ghim_bong')[min(5, int(v * 16))], .62); vat.append((CC[1] + 3, lambda b=b, v=v: giua(P, b, CC[0], CC[1] - 18, 1 - em((v - .3) / .15))))
    if 0 <= v < .1: RUNG[h] = 5
    if tL <= t < tY + .03:
        k = [0, 1, 2, 5, 6, 7, 8][int(t * 14) % 7]; b = co(hu('lua_cam', 'ghim_bong')[k], .55); vat.append((CC[1] - .5, lambda b=b: giua(P, b, CC[0], CC[1] - 4)))
        vat.append((CC[1], lambda: tieu_cam(P, CC[0], CC[1], t - tL)))
    # sợi chỉ lửa căng từ tay tới tiêu lúc giật; tiêu bật lên bay về tay
    if tY - .1 <= t < tY + .06: a = hu('cang', 'ghim_bong')[int(t * 20) % 9]; hx, hy = TAY_GIAT[hh]; vat.append((Y + 5, lambda a=a: soi(P, (X + hx, Y + hy), (CC[0], CC[1] - 12), a, 1.)))
    v = t - tY
    if 0 <= v < .3: b = co(hu('cam_no', 'ghim_bong')[min(5, 1 + int(v * 18))], .45); vat.append((CC[1] + 3, lambda b=b, v=v: giua(P, b, CC[0], CC[1] - 14, 1 - em((v - .18) / .12))))
    if tY + .03 <= t < tC:
        u = em((t - tY - .03) / (tC - tY - .03)); x = CC[0] + (BT[0] - CC[0]) * u; y = CC[1] - 14 + (BT[1] - CC[1] + 14) * u - 40 * np.sin(np.pi * u); d = (BT[0] - CC[0], BT[1] - CC[1] - 40 * np.pi * np.cos(np.pi * u))
        vat.append((Y + 4, lambda x=x, y=y, d=d: (vet_bay(P, x, y, d, t, 1100), giua(P, co(xoay()[int(t * 50) % 16], .78), x, y))))
    v = t - tC
    if 0 <= v < .2: b = co(hu('bat')[min(3, int(v * 18))], .45); vat.append((Y + 5, lambda b=b, v=v: giua(P, b, BT[0], BT[1], 1 - em((v - .12) / .08))))
    # rãnh lửa chạy từ tiêu tới bóng từng con; bóng cháy giữ chân; giật thì bóng rách
    for j, c in enumerate(CH_):
        x, _, y = c; g = tG[j]
        if tL + .04 <= t < tT + .15:
            u = min(1, (t - tL - .04) / (g - tL - .04)); mo = 1 - em((t - tT) / .15) if t > tT else 1.; a = hu('duong', 'ghim_bong')[int(t * 14 + j) % 9]
            p1 = (CC[0] + (x - CC[0]) * u, CC[1] + (y - CC[1]) * u); vat.append((NEN, lambda p1=p1, a=a, mo=mo: soi(P, (CC[0], CC[1]), p1, a, mo)))
        if g <= t < tT:
            v = t - g; z = .4 + .1 * em(v / .1); b = co(hu('bong', 'ghim_bong')[int(t * 12 + j * 3) % 9], z); vat.append((NEN + 1, lambda b=b, x=x, y=y: giua(P, b, x, y - 6)))
            if v < .06: RUNG[h] = max(RUNG[h], 2)
        v = t - tT - .03 * j
        if 0 <= v < .6: b = co(hu('rach', 'ghim_bong')[[0, 3, 4, 5, 6, 7, 8, 9, 10][min(8, int(v * 16))]], .55)      # khung 1-2 trắng bệch: bỏ; vat.append((y + .5, lambda b=b, x=x, y=y, v=v: giua(P, b, x, y - 10, 1 - em((v - .45) / .15))))
    if 0 <= t - tT < .12: RUNG[h] = 6
    # quái / đối thủ
    if h == 'dau':
        x, _, yg = CH_[0]; g = tG[0]
        if t >= tT: c, (fx, fy) = nguoi('nga', NGA_K[min(len(NGA_K) - 1, int((t - tT) * 14))]); c = c.transpose(Image.FLIP_LEFT_RIGHT); fx = c.width - fx
        elif t >= g: c, (fx, fy) = nguoi('trung', 2 + int(t * 7) % 2); c = c.transpose(Image.FLIP_LEFT_RIGHT); fx = c.width - fx; x += 1.5 * np.sin(t * 40)
        else: c, (fx, fy) = nguoi('chay', int(t * 12))
        c = dn_trang(c, .5) if (0 <= t - g < .04 or 0 <= t - tT < .04) else c
        vat.append((yg, lambda c=c, x=x, yg=yg, fx=fx, fy=fy: dan(P, c, x - 2 * fx, yg - 2 * fy)))
    else:
        for j, (loai, d, l) in enumerate(ds):
            x, _, y = CH_[j]; g = tG[j]; trai = x > X if h == 'east' else j % 2 == 0; lac = 0; tk = tT + .03 * j
            if t < g: c = quai(loai, int(t * 6 + j) % 3)
            elif t < tk: c = quai(loai, (int((t - g) * 7) + j) % 2, True); lac = 1.6 * np.sin(t * 45 + j * 2)      # chôn chân: gồng, run, cố nhấc chân
            else: v = t - tk; c = quai(loai, 5 + min(4, int(v * 16)), True); lac = 4 * np.sin(v * 70) * (v < .12)
            c = c.transpose(Image.FLIP_LEFT_RIGHT) if trai else c
            c = dn_trang(c, .5) if (0 <= t - g < .04 or 0 <= t - tk < .04) else c
            vat.append((y, lambda c=c, x=x, y=y, lac=lac: dan(P, c, x + lac - 96, y - 2 * 64)))
    vat.append((Y, lambda: day(P, f[cur], X, Y, 1, (CH[0], 0, CH[0], CH[1]))))
    for _, v in sorted(vat, key=lambda z: z[0]): v()



# ===== 3. Thằng Tiêu =====
QUAI3 = {'east': [(1, 2.5, .6), (0, 6.0, -.5), (2, 4.1, -1.3), (0, 4.7, 1.25), (2, 5.5, .55)], 'doc': [(1, 3.2, .8), (0, 7.0, -.6), (2, 5.0, -1.4), (0, 5.6, 1.4), (2, 6.4, .5)]}
BAT3 = {'east': 2, 'south': 0, 'north': 6}      # khung tiêu đã nằm trong tay (trong đoạn g)
TAY3 = {'daN': (30, -88, 1), 'banN': (68, -76, 1), 'vaiN': (-22, -112, 1), 'quatN': (-8, -58, -1), 'quat2N': (18, -88, 1)}      # tay cầm dây (điểm màn nhìn ngang, bên: 1 phải -1 trái)
DOAN3 = [('a', 'daN'), ('b', 'banN'), ('c', 'vaiN'), ('d', 'quatN'), ('e', 'quat2N'), ('f', 'quatN'), ('e2', 'quat2N'), ('g', 'batN'), ('h', 'the')]
BAY3 = .09; BAY3B = .1      # giờ tiêu bay tới con 1 (đá), con 2 (đấm)


def tg3(hh, d, u=0.):      # giờ ở phần u của đoạn d
    f, gg, s0 = B[hh]; M = moc(hh); i = M[d] + u * M['#' + d]; k = min(int(i), len(s0) - 2); return s0[k] + (i - k) * gg[k]


def tay3(h, X, Y, t):      # tay cầm dây (điểm màn) lúc t: nội suy giữa các thế
    hh = 'east' if h == 'dau' else h; f = B[hh][0]; M = moc(hh)
    def diem(p):
        if p == 'the': dx, dy = tam_tieu(f[0]); return X + dx, Y + dy
        if p == 'batN': dx, dy = tam_tieu(f[M['g'] + BAT3[hh]]); return X + dx, Y + dy
        sx, sy, b = TAY3[p]
        if hh == 'east': return X + sx, Y + sy
        x, ys, _ = cho(h, X, Y, sx / NG, (-.35 if hh == 'south' else .35) * b, -sy / C); return x, ys
    tr = 'the'
    for d, p in DOAN3:
        t0, t1 = tg3(hh, d), tg3(hh, d, 1)
        if t < t1:
            u = em(max(0, (t - t0) / (t1 - t0))); a, b = diem(tr), diem(p); return a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u
        tr = p
    return diem('the')


def tam8(h, X, Y, th, dc):      # một điểm trên số tám: ngang thì nằm trong mặt (xa, cao), dọc thì nằm trên mặt đất
    if h in ('east', 'dau'): A, Bz = (2.3, 1.0) if h == 'east' else (1.5, .9); return cho(h, X, Y, dc + A * np.cos(th), 0., 1.1 + Bz * np.sin(2 * th))
    return cho(h, X, Y, dc + 2.2 * np.cos(th), 1.5 * np.sin(2 * th), .9)


def mo3(h, X, Y):      # mốc giờ + chỗ quái / đối thủ
    hh = 'east' if h == 'dau' else h
    T = dict(a1=tg3(hh, 'a', 1 / 7), k=tg3(hh, 'a', 2 / 7), b=tg3(hh, 'b', 0 if hh == 'east' else 1 / 6), c=tg3(hh, 'c', .1), d=tg3(hh, 'd'), E=tg3(hh, 'g'), C=tg3(hh, 'g', BAT3[hh] / 8))
    T['h1'] = T['k'] + BAY3; T['h2'] = T['b'] + BAY3B; T['y'] = T['h2'] + .06; T['h3'] = T['d'] + .03; T['s8'] = T['h3'] + .07
    if h == 'dau':
        def dop(t):      # đối thủ: chạy tới, bị đá lùi, bị giật lại, đứng chịu đòn
            if t < T['h1']: return 6.8 - 5 * t
            d1 = 6.8 - 5 * T['h1']
            if t < T['y']: return d1 + .45 * em((t - T['h1']) / .15)
            return d1 + .45 - 1.0 * em((t - T['y']) / .12)
        T['dop'] = dop; T['dc'] = dop(T['h3'])
    else: T['dc'] = {'east': 3.9, 'south': 5.4, 'north': 6.4}[h]      # dọc: đẩy số tám xa ra cho khỏi đè người (nhìn lên người cao che phía trước)
    return T


def tieu3(h, X, Y, t, T, Q):      # tiêu ở đâu: (x, y màn, y đất, hướng bay, độ chùng dây)
    H = tay3(h, X, Y, t); hh = 'east' if h == 'dau' else h
    def W(j, z):      # chỗ trúng trên con j
        if h == 'dau': return cho(h, X, Y, T['dop'](t), 0., z)
        _, d, l = Q[j]; return cho(h, X, Y, d, l, z)
    if t < T['a1']: return None
    if t < T['k']: x, ys, yg = cho(h, X, Y, .55, 0., .15); return x, ys, yg, None, 1.
    if t < T['h1']: u = (t - T['k']) / BAY3; a = cho(h, X, Y, .55, 0., .15); b = W(0, 1.1); return a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u - 30 * np.sin(np.pi * u), a[2] + (b[2] - a[2]) * u, (b[0] - a[0], b[1] - a[1] - 30 * np.pi * np.cos(np.pi * u)), 0.
    if t < T['h1'] + .04: b = W(0, 1.1); return b[0], b[1], b[2], None, 0.
    if t < T['b']:      # thu dây về tay
        u = em((t - T['h1'] - .04) / (T['b'] - T['h1'] - .04)); b = W(0, 1.1); return b[0] + (H[0] - b[0]) * u, b[1] + (H[1] - b[1]) * u, b[2] + (Y - b[2]) * u, (H[0] - b[0], H[1] - b[1]), .8
    if t < T['h2']: u = (t - T['b']) / BAY3B; b = W(1, 1.5); return H[0] + (b[0] - H[0]) * u, H[1] + (b[1] - H[1]) * u, Y + (b[2] - Y) * u, (b[0] - H[0], b[1] - H[1]), 0.
    if t < T['y']: b = W(1, 1.5); return b[0], b[1], b[2], None, 0.
    if t < T['c']:
        u = em((t - T['y']) / (T['c'] - T['y'])); b = W(1, 1.5); return b[0] + (H[0] - b[0]) * u, b[1] + (H[1] - b[1]) * u, b[2] + (Y - b[2]) * u, (H[0] - b[0], H[1] - b[1]), .6
    if t < T['h3']:      # vòng qua vai, sau lưng, vút qua đầu nện xuống con 3
        u = (t - T['c']) / (T['h3'] - T['c']); p0 = (H[0], H[1], Y); p1 = cho(h, X, Y, -1.3, 0., 2.4); dd = T['dc'] if h == 'dau' else Q[2][1]; p2 = cho(h, X, Y, dd * .45, 0., 4.2); p3 = W(2, .45)
        k = [(1 - u) ** 3, 3 * u * (1 - u) ** 2, 3 * u * u * (1 - u), u ** 3]; x = sum(k[i] * q[0] for i, q in enumerate((p0, p1, p2, p3))); ys = sum(k[i] * q[1] for i, q in enumerate((p0, p1, p2, p3))); yg = Y + (p3[2] - Y) * u
        u2 = min(1, u + .03); k = [(1 - u2) ** 3, 3 * u2 * (1 - u2) ** 2, 3 * u2 * u2 * (1 - u2), u2 ** 3]; x2 = sum(k[i] * q[0] for i, q in enumerate((p0, p1, p2, p3))); y2 = sum(k[i] * q[1] for i, q in enumerate((p0, p1, p2, p3)))
        return x, ys, yg, (x2 - x + 1e-3, y2 - ys), .15
    if t < T['h3'] + .04: b = W(2, .45); return b[0], b[1], b[2], None, 0.
    if t < T['s8']: u = em((t - T['h3'] - .04) / (T['s8'] - T['h3'] - .04)); a = W(2, .45); b = tam8(h, X, Y, -np.pi / 2, T['dc']); return a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u, a[2] + (b[2] - a[2]) * u, (b[0] - a[0], b[1] - a[1]), .3
    if t < T['E']:
        th = -np.pi / 2 + 2 * np.pi * (t - T['s8']) / (T['E'] - T['s8']); a = tam8(h, X, Y, th, T['dc']); b = tam8(h, X, Y, th + .05, T['dc']); return a[0], a[1], a[2], (b[0] - a[0], b[1] - a[1]), 0.
    if t < T['C']: u = em((t - T['E']) / (T['C'] - T['E'])); a = tam8(h, X, Y, -np.pi / 2, T['dc']); return a[0] + (H[0] - a[0]) * u, a[1] + (H[1] - a[1]) * u, a[2] + (Y - a[2]) * u, (H[0] - a[0], H[1] - a[1]), .4
    return None


def soi2(P, p0, p1, a, mo, o=0.):      # như soi nhưng trải hình dây theo chiều dài (cắt khúc, không nén) -> dây liền, không lốm đốm
    L = np.hypot(p1[0] - p0[0], p1[1] - p0[1]) / 2
    if L < 1: return
    k = ('tr', id(a))
    if k not in _m: b = a.crop(a.getbbox()); w = Image.new('RGBA', (b.width * 3, b.height)); [w.paste(b, (i * b.width, 0)) for i in range(3)]; _m[k] = (w, b.width)
    w, bw = _m[k]; x0 = int(o) % bw; b = w.crop((x0, 0, x0 + min(round(L) + 1, 2 * bw), w.height))
    if b.width < round(L) + 1: b = b.resize((round(L) + 1, b.height), Image.NEAREST)
    giua(P, b.rotate(-np.degrees(np.arctan2(p1[1] - p0[1], p1[0] - p0[0])), resample=Image.NEAREST, expand=True), (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2, mo)


def day3(P, H, D, t, mo, chung):      # dây lửa từ tay tới tiêu, võng xuống theo độ chùng
    a = hu('day', 'thang_tieu')[int(t * 20) % 9]; L = np.hypot(D[0] - H[0], D[1] - H[1]); cx, cy = (H[0] + D[0]) / 2, (H[1] + D[1]) / 2 + chung * min(40, .25 * L)
    q = [((1 - u) ** 2 * H[0] + 2 * u * (1 - u) * cx + u * u * D[0], (1 - u) ** 2 * H[1] + 2 * u * (1 - u) * cy + u * u * D[1]) for u in np.linspace(0, 1, 9)]
    o = 0.
    for p0, p1 in zip(q, q[1:]): soi2(P, p0, p1, a, mo, o); o += np.hypot(p1[0] - p0[0], p1[1] - p0[1]) / 2


def hinh8(h):      # số tám lửa đã xoay nằm ngang (nhìn ngang) / dọc (nhìn trước, sau), cắt theo khung 0
    k = 'tam8' + ('n' if h in ('east', 'dau') else 'd')
    if k not in _m:
        L = [a.rotate(-40 + (0 if k.endswith('n') else 90), resample=Image.NEAREST, expand=True) for a in hu('tam', 'thang_tieu')]; bb = L[0].getbbox(); _m[k] = [a.crop(bb) for a in L]
    return _m[k]


def thang_tieu(P, h, X, Y, t):
    hh = 'east' if h == 'dau' else h; f, gg, s0 = B[hh]; cur = max([i for i in range(len(gg)) if s0[i] <= t + 1e-6], default=0); RUNG[h] = 0; vat = []
    T = mo3(h, X, Y); ds = [(None, 0, 0.)] * 5 if h == 'dau' else [(a, d + (1. if h == 'north' else 0), l) for a, d, l in QUAI3['east' if h == 'east' else 'doc']]
    Q = [list(q) for q in ds]
    if h != 'dau':      # con 1 bị đá lùi, con 2 bị giật lại một bước
        Q[0][1] += .5 * em((t - T['h1']) / .15) if t > T['h1'] else 0; Q[1][1] -= .8 * em((t - T['y']) / .12) if t > T['y'] else 0
    D = tieu3(h, X, Y, t, T, Q); H = tay3(h, X, Y, t)
    # giờ số tám quét qua từng con
    th = np.linspace(-np.pi / 2, 1.5 * np.pi, 200); C8 = [tam8(h, X, Y, a, T['dc']) for a in th]
    def qua(j):
        x, _, y = (cho(h, X, Y, T['dop'](T['s8']), 0.) if h == 'dau' else cho(h, X, Y, Q[j][1], Q[j][2]))
        k = int(np.argmin([abs(c[0] - x) + (0 if h in ('east', 'dau') else abs(c[2] - y)) for c in C8])); return T['s8'] + (T['E'] - T['s8']) * k / 199, C8[k]
    PQ = [qua(j) for j in range(1 if h == 'dau' else 5)]
    # dây + tiêu
    if D:
        x, ys, yg, d, ch = D; vat.append((Y + .5, lambda: day3(P, H, (x, ys), t, 1., ch)))
        def ve_tieu(x=x, ys=ys, d=d):
            if d is not None and np.hypot(*d) > 1: vet_bay(P, x, ys, d, t, 1100)
            giua(P, co(xoay()[int(t * 55) % 16], .78), x, ys)
        vat.append((yg + 2, ve_tieu))
    v = t - T['C']
    if 0 <= v < .12: vat.append((Y + .5, lambda v=v: day3(P, H, H, t, 1 - v / .12, 0)))
    if 0 <= v < .2: b = co(hu('bat')[min(3, int(v * 18))], .45); B_ = tam_tieu(f[moc(hh)['g'] + BAT3[hh]]); vat.append((Y + 5, lambda b=b, v=v: giua(P, b, X + B_[0], Y + B_[1], 1 - em((v - .12) / .08))))
    # vệt số tám: đuôi lửa theo đường tiêu vừa quét, mờ dần
    if T['s8'] <= t < T['E'] + .1:
        L = []
        for t_ in np.arange(max(T['s8'], t - .42), min(t, T['E']), .01):
            th_ = -np.pi / 2 + 2 * np.pi * (t_ - T['s8']) / (T['E'] - T['s8']); L.append((tam8(h, X, Y, th_, T['dc']), 1 - (t - t_) / .42))
        a = hu('day', 'thang_tieu')[int(t * 20) % 9]
        def ve_vet(L=L, a=a):
            o = 0.
            for (p0, m0), (p1, _) in zip(L, L[1:]): soi2(P, p0, p1, a, max(0, m0) * .9, o); o += np.hypot(p1[0] - p0[0], p1[1] - p0[1]) / 2
        vat.append((Y + .6, ve_vet))
    # số tám bừng cháy rồi tan
    v = t - T['E']
    if 0 <= v < .85:
        b = hinh8(h)[min(10, int(v * 13))]
        if h in ('east', 'dau'): A, Bz = (2.3, 1.0) if h == 'east' else (1.5, .9); w, hg = 2 * A * NG + 40, 2 * Bz * C + 40
        else: w, hg = 2 * 1.5 * NG + 40, 2 * 2.2 * SA + 40
        b = b.resize((round(w / 2), round(hg / 2)), Image.NEAREST); cx, cy, cg = (tam8(h, X, Y, -np.pi / 2, T['dc']) if h in ('east', 'dau') else cho(h, X, Y, T['dc'], 0., .9))
        vat.append((cg + 1, lambda b=b, v=v, cx=cx, cy=cy: giua(P, b, cx, cy, min(1, v / .05))))
        if v < .14: RUNG[h] = 6
    # chỗ trúng
    def tr(t0, p, g, z=.5):
        v = t - t0
        if 0 <= v < .18: b = co(hu('trung', 'thang_tieu')[min(2, int(v * 30))], z).rotate(-g, resample=Image.NEAREST, expand=True); vat.append((p[2] + 3, lambda b=b, v=v: giua(P, b, p[0], p[1], 1 - em((v - .08) / .1))))      # khung 3+ chỉ còn vòng tròn rỗng: bỏ
    W = lambda j, z: cho(h, X, Y, T['dop'](t) if h == 'dau' else Q[j][1], 0. if h == 'dau' else Q[j][2], z)
    tr(T['h1'], W(0, 1.1), -30); tr(T['h2'], W(1, 1.5), 0 if hh == 'east' else 90 * HG[hh][1]); tr(T['h3'], W(2, .45), 60, .6)
    for j, (tp, c) in enumerate(PQ):
        v = t - tp
        if 0 <= v < .2: b = co(hu('vet8', 'thang_tieu')[int(t * 30) % 9], .5); vat.append((c[2] + 3, lambda b=b, c=c, v=v: giua(P, b, c[0], c[1], 1 - em((v - .12) / .08))))
    for t0, r in ((T['h1'], 3), (T['h2'], 3), (T['h3'], 5)):
        if 0 <= t - t0 < .07: RUNG[h] = max(RUNG[h], r)
    # quái / đối thủ
    if h == 'dau':
        x, _, yg = cho(h, X, Y, T['dop'](t), 0.); tp = PQ[0][0]
        if t >= T['E']: c, (fx, fy) = nguoi('nga', NGA_K[min(len(NGA_K) - 1, int((t - T['E']) * 14))]); c = c.transpose(Image.FLIP_LEFT_RIGHT); fx = c.width - fx
        elif t >= T['h1']:
            c, (fx, fy) = nguoi('trung', 2 + int(t * 7) % 2)
            if not (0 <= t - tp < .3 and int((t - tp) / .045) % 2): c = c.transpose(Image.FLIP_LEFT_RIGHT); fx = c.width - fx      # bị số tám quét: xoay
        else: c, (fx, fy) = nguoi('chay', int(t * 12))
        c = dn_trang(c, .5) if any(0 <= t - g < .04 for g in (T['h1'], T['h2'], T['h3'], tp, T['E'])) else c
        vat.append((yg, lambda c=c, x=x, yg=yg, fx=fx, fy=fy: dan(P, c, x - 2 * fx, yg - 2 * fy)))
    else:
        for j, (loai, d, l) in enumerate(Q):
            x, _, y = cho(h, X, Y, d, l); trai = x > X if h == 'east' else j % 2 == 0; tp = PQ[j][0]; tk = T['E'] + .03 * j; g_ = 0; lat = trai
            hit = {0: T['h1'], 1: T['h2'], 2: T['h3']}.get(j, 9)
            if t >= tk or (j == 2 and t >= T['h3']): v = t - (T['h3'] if j == 2 else tk); c = quai(loai, 5 + min(4, int(v * 16)), True)
            elif 0 <= t - tp < .32: c = quai(loai, 2 + int((t - tp) * 12) % 3, True); lat = trai ^ (int((t - tp) / .045) % 2 == 1)      # bị số tám quét: xoay tròn
            elif t >= hit:
                v = t - hit
                if j == 0: c = quai(loai, 2 + min(2, int(v * 12)), True) if v < .4 else quai(loai, int(t * 6 + j) % 3); g_ = -16 * (1 - em((v - .08) / .25)) if v < .33 else 0      # bật ngửa
                else: c = quai(loai, int(v * 10) % 2, True) if v < .1 else quai(loai, 2 + int(v * 9) % 3, True)      # trúng, bị giật chúi tới
            else: c = quai(loai, int(t * 6 + j) % 3)
            c = c.transpose(Image.FLIP_LEFT_RIGHT) if lat else c
            c = dn_trang(c, .5) if any(0 <= t - g < .04 for g in (hit, tp, tk)) else c
            if g_: c, (fx, fy) = nghieng(c, g_ if trai else -g_); vat.append((y, lambda c=c, x=x, y=y, fx=fx, fy=fy: dan(P, c, x - 2 * fx, y - 2 * fy)))
            else: vat.append((y, lambda c=c, x=x, y=y: dan(P, c, x - 96, y - 2 * 64)))
    vat.append((Y, lambda: day(P, f[cur], X, Y, 1, (CH[0], 0, CH[0], CH[1]))))
    for _, v in sorted(vat, key=lambda z: z[0]): v()


# ===== BỘ NINJA (user chốt 21/12, thay bộ cũ) =====
# 1. Ảnh Bộ Liên Trảm (kn1_lien_tram): lao chữ Z giữa bầy, cầm phi tiêu (hình gốc) cắt như dao, đá xoay, lộn nghiêng trên không ném tiêu ghim con xa,
#    đáp quỳ; con đường chữ Z vừa đi bốc thành rãnh lửa chạy tới chỗ tiêu ghim, cột lửa bùng ở từng con, tiêu bật lên rơi về tay. Thân tay không, tiêu dán.
MOC1 = {'east': dict(d=(3, 8), j=(14, 17), c=(20, 30), S=9, K=17, T=24, L=30, B=47,
                     tay={2: (30, -25), 7: (30, -25), 8: (27, -33), 13: (25, -33), 14: (25, -33), 15: (0, -35), 16: (-18, -30), 20: (-18, -30), 22: (15, -30), 24: (25, -30)}),
        'south': dict(d=(2, 6), j=(10, 12), c=(14, 24), S=7, K=12, T=19, L=24, B=42,
                      tay={2: (30, -40), 6: (30, -40), 7: (0, -15), 9: (30, -38), 10: (30, -38), 11: (-15, -30), 13: (-15, -25), 15: (-30, -40), 17: (30, -40), 19: (30, -25)}),
        'north': dict(d=(2, 6), j=(10, 12), c=(15, 23), S=8, K=12, T=18, L=23, B=41,
                      tay={2: (25, -25), 7: (25, -25), 9: (-30, -37), 11: (-22, -35), 14: (-22, -25), 16: (-30, -45), 18: (-35, -35)})}
DUONG1 = {'nhom': [(0., 0.), (2.4, -.8), (4.4, .8), (6.6, -.6)], 'dau': [(0., 0.), (1.6, -.3), (2.0, .3), (3.6, -.2)]}      # các góc chữ Z (xa, ngang)
QUAI1N = [(1, 3.35, -.8), (0, 5.35, .8), (2, 8.5, -.6), (0, 3.6, .15), (1, 5.8, -.1)]      # 0 bị cắt, 1 bị đá, 2 bị ghim tiêu, 3-4 đứng sát đường chữ Z
ZT = .72      # một cỡ phi tiêu cho mọi lúc: cầm, bay, cắm
LUA = .45      # giờ rãnh lửa chạy hết đường
GIAN1 = {'east': (1., 1.), 'dau': (1., 1.), 'south': (1.4, 1.6), 'north': (1.25, 1.6)}      # nhìn dọc chiều sâu bị nén: giãn xa, giãn ngang cho thấy chữ Z


def ts(hh, i):      # giờ ở khung (lẻ) i
    f, gg, s0 = B[hh]; i = min(max(i, 0), len(s0) - 1); k = int(i); return s0[k] + (i - k) * gg[min(k, len(gg) - 1)]


def ki(hh, t):      # khung (lẻ) ở giờ t
    f, gg, s0 = B[hh]; k = max([i for i in range(len(gg)) if s0[i] <= t + 1e-6], default=0); return k + min(1, (t - s0[k]) / gg[k])


def ng1(h, t):      # chỗ anh: (xa, ngang, cao)
    hh = 'east' if h == 'dau' else h; m = MOC1[hh]; kd, kl = GIAN1[h]; P = [(d * kd, l * kl) for d, l in DUONG1['dau' if h == 'dau' else 'nhom']]
    for (i0, i1), a, b, zz in ((m['d'], P[0], P[1], 0.), (m['j'], P[1], P[2], .55), (m['c'], P[2], P[3], 1.15)):
        t0, t1 = ts(hh, i0), ts(hh, i1)
        if t < t0: return a[0], a[1], 0.
        if t < t1: u = (t - t0) / (t1 - t0); v = 1 - (1 - u) ** 2 if zz == 0 else u; return a[0] + (b[0] - a[0]) * v, a[1] + (b[1] - a[1]) * v, zz * 4 * u * (1 - u)
    return P[3][0], P[3][1], 0.


def tay1(hh, t):      # tay cầm tiêu, điểm GIF so với chân
    ks = sorted(MOC1[hh]['tay']); i = ki(hh, t); T_ = MOC1[hh]['tay']
    if i <= ks[0]: x, y = T_[ks[0]]
    elif i >= ks[-1]: x, y = T_[ks[-1]]
    else:
        a = max(k for k in ks if k <= i); b = min(k for k in ks if k > i); u = (i - a) / (b - a); x, y = T_[a][0] + (T_[b][0] - T_[a][0]) * u, T_[a][1] + (T_[b][1] - T_[a][1]) * u
    return 2 * x, 2 * y


def dop1(t, T):      # đấu 1 người: đối thủ chạy tới, bị cắt lùi nửa bước, bị đá văng
    if t < T['S']: return 2.5 + 4 * (T['S'] - t)
    if t < T['K']: return 2.5 + .3 * em((t - T['S']) / .15)
    return 2.8 + 2.2 * em((t - T['K']) / .25)


def mo1(h):
    hh = 'east' if h == 'dau' else h; m = MOC1[hh]; T = {k: ts(hh, m[k]) for k in ('S', 'K', 'T', 'L', 'B')}; T['P'] = T['T'] + .12; T['F'] = T['L'] + .06; T['H'] = ts(hh, 2); return T


def vi1(h, t, T):      # chỗ từng con lúc t (xa, ngang)
    if h == 'dau': return [(dop1(t, T), 0.)]
    kd, kl = GIAN1[h]; Q = [[d * kd, l * kl] for _, d, l in QUAI1N]
    if kd > 1: Q[2][0] += 1.6 * kd; Q[2][1] = .55 * kl      # nhìn dọc: con bị ghim đứng xa hơn, lệch ngang cho khỏi bị anh che
    if t > T['S']: Q[0][0] += .3 * em((t - T['S']) / .15)
    if t > T['K']: Q[1][0] += .7 * em((t - T['K']) / .2); Q[1][1] += .2 * em((t - T['K']) / .2)
    return Q


def duong_lua(h, T):      # đường rãnh lửa: các góc chữ Z rồi tới chỗ tiêu ghim; trả mẫu (xa, ngang, giờ lửa tới)
    kd, kl = GIAN1[h]; P = [[d * kd, l * kl] for d, l in DUONG1['dau' if h == 'dau' else 'nhom']]; e = vi1(h, T['P'], T)[0 if h == 'dau' else 2]; P.append([e[0] - .15, e[1]])
    S = [(P[0][0], P[0][1], 0.)]
    for a, b in zip(P, P[1:]):
        L = np.hypot(b[0] - a[0], b[1] - a[1]); n = max(1, int(L / .17))
        for k in range(1, n + 1): u = k / n; q = S[-1]; S.append((a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u, q[2] + L / n))
    tong = S[-1][2]; return [(d, l, T['F'] + LUA * s / tong) for d, l, s in S]


def bong1(a, mo):      # tàn ảnh bóng: nhuộm đỏ sẫm, trong suốt dần
    b = np.array(a).astype(float); b[..., :3] = b[..., :3] * .15 + np.array([92, 10, 22]) * .85; b[..., 3] *= mo; return Image.fromarray(b.astype(np.uint8))


def lien_tram(P, h, X, Y, t):
    hh = 'east' if h == 'dau' else h; f, gg, s0 = B[hh]; cur = max([i for i in range(len(gg)) if s0[i] <= t + 1e-6], default=0); RUNG[h] = 0; vat = []
    T = mo1(h); Q = vi1(h, t, T); DL = duong_lua(h, T); W = lambda q, z: cho(h, X, Y, q[0], q[1], z)
    nd, nl, nz = ng1(h, t); hx, hys, hyg = cho(h, X, Y, nd, nl, nz)
    # giờ lửa tới mỗi con: điểm gần nhất trên đường; con bị ghim tiêu bùng ở cuối đường
    def toi(j):
        if (h == 'dau' and j == 0) or (h != 'dau' and j == 2): return DL[-1][2] + .03
        q = vi1(h, T['F'], T)[j]; k = int(np.argmin([np.hypot(d - q[0], l - q[1]) for d, l, _ in DL])); return DL[k][2] + .03
    TB = [toi(j) for j in range(len(Q))]
    # rãnh lửa: cắt từng lát dọc của dải lửa, dựng đứng dọc đường (lửa luôn bốc lên)
    R = hu('ranh', 'lien_tram'); Bu0 = hu('bung', 'lien_tram')
    if R and t >= T['F']:
        bb = R[len(R) // 2].getbbox(); bw = bb[2] - bb[0]
        for j, (d, l, tp) in enumerate(DL):
            v = t - tp
            if v < 0 or v > .95: continue
            k = min(6, 1 + int(v * 12)); a = R[k]; sx = bb[0] + (j * 11) % max(1, bw - 16); sl = a.crop((sx, bb[1], sx + 16, bb[3])); sl = co(sl, 1, 1.6)
            x, _, yg = W((d, l), 0.); vat.append((yg - .5, lambda sl=sl, x=x, yg=yg, v=v: giua(P, sl, x, yg - sl.height + 2, min(1, v / .04) * (1 - em((v - .55) / .25)))))
            if j % 4 == 1 and Bu0:      # lưỡi lửa nhỏ dựng dọc đường: mọc nhanh rồi thấp dần
                a = Bu0[min(len(Bu0) - 1, 4 + int(v * 9))]; a = co(a, .28, .28 * min(1, .3 + v / .07))
                vat.append((yg, lambda a=a, x=x, yg=yg, v=v: giua(P, a, x, yg - a.height + 3, 1 - em((v - .7) / .2))))
    # cột lửa ở từng con (con bị ghim: cột lớn, điểm nhấn cuối)
    Bu = hu('bung', 'lien_tram')
    for j, tb in enumerate(TB):
        v = t - tb
        if Bu and 0 <= v < .75:
            lon = (h == 'dau' and j == 0) or (h != 'dau' and j == 2); z = (.7 if h == 'north' else 1.0) if lon else .62; a = co(Bu[min(len(Bu) - 1, int(v * 15))], z, z * min(1, .25 + v / .08)); x, _, yg = W(Q[j], 0.)      # cột lửa vọt lên
            vat.append((yg + 1, lambda a=a, x=x, yg=yg, v=v: giua(P, a, x, yg - a.height + 6, 1 - em((v - .6) / .15))))
            if v < .1: RUNG[h] = max(RUNG[h], 6 if lon else 3)
    # vệt cắt + tia va
    Cv, Va = hu('cat', 'lien_tram'), hu('va', 'lien_tram')
    for t0, q, z, n in ((T['S'] - .02, Q[0], .8, 'cat'), (T['S'], Q[0], .8, 'va'), (T['K'], Q[1 if h != 'dau' else 0], 1.0, 'va'), (T['P'], Q[2 if h != 'dau' else 0], .9, 'va')):
        v = t - t0; A = Cv if n == 'cat' else Va
        if A and 0 <= v < .22:
            a = co(A[min(len(A) - 1, int(v * 40))], .62 if n == 'cat' else .5); x, ys, yg = W(q, z)
            if n == 'cat' and hh != 'east': a = a.rotate(90 * HG[hh][1], resample=Image.NEAREST, expand=True)
            vat.append((yg + 4, lambda a=a, x=x, ys=ys: giua(P, a, x, ys)))
    for t0, r in ((T['S'], 3), (T['K'], 4), (T['P'], 3)):
        if 0 <= t - t0 < .07: RUNG[h] = max(RUNG[h], r)
    # phi tiêu (hình gốc): cầm như dao -> ném ghim con xa -> cắm rung -> bật lên theo cột lửa, rơi về tay
    jg = 0 if h == 'dau' else 2; tB2 = TB[jg]; H = tay1(hh, t)
    if T['H'] <= t < T['T']: vat.append((hyg + 3, lambda: giua(P, co(xoay()[0], ZT), hx + H[0], hys + H[1])))
    elif T['T'] <= t < T['P']:
        H0 = tay1(hh, T['T']); a0 = cho(h, X, Y, *ng1(h, T['T'])); p0 = (a0[0] + H0[0], a0[1] + H0[1]); p1 = W(vi1(h, T['P'], T)[jg], .9); u = (t - T['T']) / (T['P'] - T['T'])
        x, ys = p0[0] + (p1[0] - p0[0]) * u, p0[1] + (p1[1] - p0[1]) * u
        vat.append((p1[2] + 3, lambda x=x, ys=ys: (vet_bay(P, x, ys, (p1[0] - p0[0], p1[1] - p0[1]), t, 1100), giua(P, co(xoay()[int(t * 55) % 16], ZT), x, ys))))
    elif T['P'] <= t < tB2:
        x, ys, yg = W(Q[jg], .9); r = 2 * (int(t * 40) % 2) - 1; vat.append((yg + 3, lambda x=x, ys=ys, r=r: giua(P, co(xoay()[3], ZT), x - 10 + r, ys)))
    elif tB2 <= t < T['B']:
        u = (t - tB2) / (T['B'] - tB2); a = W(Q[jg], .9); c_ = cho(h, X, Y, *ng1(h, T['B'])); Hc = tam_tieu(f[MOC1[hh]['B']]); b = (c_[0] + Hc[0], c_[1] + Hc[1])
        x = a[0] + (b[0] - a[0]) * u; ys = a[1] + (b[1] - a[1]) * u - 150 * 4 * u * (1 - u)
        vat.append((max(a[2], c_[2]) + 3, lambda x=x, ys=ys: giua(P, co(xoay()[int(t * 50) % 16], ZT), x, ys)))
    # quái / đối thủ
    if h == 'dau':
        x, _, yg = W(Q[0], 0.)
        if t >= TB[0]: c, (fx, fy) = nguoi('nga', NGA_K[min(len(NGA_K) - 1, int((t - TB[0]) * 14))]); c = c.transpose(Image.FLIP_LEFT_RIGHT); fx = c.width - fx
        elif t >= T['S']:
            c, (fx, fy) = nguoi('trung', 2 + int(t * 7) % 2) if t < T['P'] else nguoi('trung', int(t * 25) % 2)
            if x > hx: c = c.transpose(Image.FLIP_LEFT_RIGHT); fx = c.width - fx
        else: c, (fx, fy) = nguoi('chay', int(t * 12))
        c = dn_trang(c, .5) if any(0 <= t - g < .04 for g in (T['S'], T['K'], T['P'], TB[0])) else c
        vat.append((yg, lambda c=c, x=x, yg=yg, fx=fx, fy=fy: dan(P, c, x - 2 * fx, yg - 2 * fy)))
    else:
        for j, ((loai, _, _), q) in enumerate(zip(QUAI1N, Q)):
            x, _, y = W(q, 0.); lat = x > hx; g_ = 0; dx = 0; v = t - TB[j]
            if v >= 0: c = quai(loai, 5 + min(4, int(v * 16)), True)
            elif j == 2 and t >= T['P']: c = quai(loai, int(t * 25) % 2, True); dx = 2 * (int(t * 40) % 2) - 1      # bị ghim: gồng run
            elif j == 0 and t >= T['S']: c = quai(loai, 2 + int((t - T['S']) * 9) % 3, True)      # bị cắt: choáng
            elif j == 1 and t >= T['K']:
                w = t - T['K']; c = quai(loai, 2 + min(2, int(w * 12)), True); g_ = 18 * (1 - em((w - .06) / .3)) if w < .36 else 0      # bị đá: bật ngửa
            else: c = quai(loai, int(t * 6 + j) % 3)
            c = c.transpose(Image.FLIP_LEFT_RIGHT) if lat else c
            c = dn_trang(c, .5) if any(0 <= t - g < .04 for g in (T['S'] if j == 0 else 9, T['K'] if j == 1 else 9, T['P'] if j == 2 else 9, TB[j])) else c
            if g_: c, (fx, fy) = nghieng(c, g_ if lat else -g_); vat.append((y, lambda c=c, x=x, y=y, fx=fx, fy=fy: dan(P, c, x - 2 * fx, y - 2 * fy)))
            else: vat.append((y, lambda c=c, x=x, y=y, dx=dx: dan(P, c, x - 96 + dx, y - 2 * 64)))
    # tàn ảnh khi lao, bật, lộn
    for k in (2, 1):
        t_ = t - .045 * k; d_, l_, z_ = ng1(h, t_)
        if t_ > 0 and np.hypot(d_ - nd, l_ - nl) + abs(z_ - nz) > .18:
            c_ = max([i for i in range(len(gg)) if s0[i] <= t_ + 1e-6], default=0); gx, gys, gyg = cho(h, X, Y, d_, l_, z_)
            vat.append((gyg - .2, lambda c_=c_, gx=gx, gys=gys, k=k: day(P, bong1(f[c_], .42 - .17 * k), gx, gys, 1, (CH[0], 0, CH[0], CH[1]))))
    vat.append((hyg, lambda: day(P, f[cur], hx, hys, 1, (CH[0], 0, CH[0], CH[1]))))
    for _, v in sorted(vat, key=lambda z: z[0]): v()



# 2. Yên Ẩn (kn2_yen_an): đập bom khói biến mất (quái quay quanh tìm), chớp hiện sau lưng 3 con đâm mỗi con một nhát (cắm dấu lửa đen đỏ),
#    lộn ngược tan vào khói, hiện lại chỗ cũ, búng tay: dấu nào cũng bùng lửa đen đỏ (con nào bị đâm mới cháy, con đứng ngoài chỉ giật mình).
#    Đoạn đâm: nhìn ngang lật khung (quay mặt sang trái), nhìn xuống dùng khung hướng lên (đứng sau con quái), nhìn lên dùng khung hướng xuống.
QUAI2N = [(0, 2.8, -.4), (1, 4.3, .6), (2, 5.9, -.3), (1, 4.7, -1.4)]      # 0-2 bị đâm, 3 đứng ngoài
GIAN2 = {'east': (1., 1.), 'dau': (1., 1.), 'south': (1.4, 1.6), 'north': (1.3, 1.6)}
TAY2 = {'east': {0: (12, -30), 2: (30, -30), 5: (30, -30)}, 'north': {0: (-25, -25), 1: (-27, -25), 2: (-27, -25)}, 'south': {0: (-5, -25), 2: (-15, -22), 5: (-15, -25)}}      # nắm tay trong đoạn b (khung thứ k của đoạn), theo hướng của khung
NGUOC2 = {'east': 'east', 'south': 'north', 'north': 'south'}


def dop2(t, L):      # đấu 1 người: chạy tới rồi đứng lại tìm
    return max(3.0, 5.6 - 4 * t)


def lich2(h):      # lịch: [(giờ đầu, giờ cuối, loại, hướng khung, [khung], (xa, ngang), lật, tham số)], mốc
    hh = 'east' if h == 'dau' else h; kd, kl = GIAN2[h]; M = moc(hh); sb = NGUOC2[hh]; Mb = moc(sb)
    rg = lambda MM, d: list(range(MM[d], MM[d] + MM['#' + d])); L = []; T = {}; t = [0.]
    def them(loai, hg, ks, p, lat, dt, **k): L.append((t[0], t[0] + dt * len(ks), loai, hg, ks, p, lat, dt, k)); t[0] += dt * len(ks)
    def cho_(loai, dt, **k): L.append((t[0], t[0] + dt, loai, None, [], None, False, dt, k)); t[0] += dt
    them('nguoi', hh, rg(M, 'a'), (0., 0.), False, .045); T['bom'] = L[-1][0] + .045 * 3
    cho_('mo', .1); cho_('an', .26)
    T['dam'] = []; T['vi'] = []
    for j in range(3):
        if h == 'dau': q = (3.0 + (1.1 if j != 1 else -1.1), .12 * (j - 1)); lat = j != 1
        else: e = QUAI2N[j]; q = ((e[1] + 1.15) * kd, (e[2] + (.3 if hh != 'east' else 0)) * kl); lat = hh == 'east'
        T['vi'].append(q); kb = rg(Mb if hh != 'east' else M, 'b'); hb = sb if hh != 'east' else hh
        T.setdefault('hien', []).append(t[0]); them('dam', hb, kb, q, lat, .045, j=j); T['dam'].append(L[-1][0] + .045 * (len(kb) - 2))
        cho_('giu', .07, j=j, hg=hb, k=kb[-1], p=q, lat=lat)
        if j < 2: T.setdefault('tan', []).append(t[0]); cho_('an', .12)
    kc = rg(M if hh == 'east' else Mb, 'c'); T['lon'] = t[0]; them('lon', hh if hh == 'east' else sb, kc[:5], T['vi'][2], hh == 'east', .045)      # lộn ngược ra sau, mặt vẫn hướng về con vừa đâm
    T.setdefault('tan', []).append(t[0]); cho_('an', .16)
    T['ve'] = t[0]; them('nguoi', hh, rg(M, 'd'), (0., 0.), False, .05); ke = rg(M, 'e'); them('nguoi', hh, ke[:2], (0., 0.), False, .05)
    T['bung'] = t[0]; them('nguoi', hh, ke[2:], (0., 0.), False, .05); cho_('giu', .42, hg=hh, k=ke[-1], p=(0., 0.), lat=False)
    them('nguoi', hh, rg(M, 'f'), (0., 0.), False, .06); T['het'] = t[0] + .3
    return L, T


def yen_an(P, h, X, Y, t):
    hh = 'east' if h == 'dau' else h; RUNG[h] = 0; vat = []; L, T = lich2(h); kd, kl = GIAN2[h]; W = lambda q, z=0.: cho(h, X, Y, q[0], q[1], z)
    H = lambda n: hu(n, 'yen_an')
    # quái: chỗ đứng, giờ bị đâm, giờ bùng
    if h == 'dau': Q = [(dop2(t, T), 0.)]
    else: Q = [(d * kd, l * kl) for _, d, l in QUAI2N]
    TBU = [T['bung'] + .1 + .09 * j for j in range(3)]
    # người
    st = next((s for s in L if s[0] <= t < s[1]), None) if t < L[-1][1] else (L[-1][1] - 1e-6, L[-1][1], 'nguoi', hh, [L[-1][4][-1]], (0., 0.), False, 1, {})
    if st and st[2] not in ('an',):
        t0, t1, loai, hg, ks, p, lat, dt, k = st; mo = 1.; z = 0.
        if loai in ('mo', 'giu') and loai == 'mo': prev = L[L.index(st) - 1]; hg, ks, p, lat = prev[3], [prev[4][-1]], prev[5], prev[6]; mo = 1 - (t - t0) / (t1 - t0)
        if loai == 'giu': hg, ks, p, lat = k['hg'], [k['k']], k['p'], k['lat']
        i = ks[min(len(ks) - 1, int((t - t0) / dt))] if loai not in ('mo', 'giu') else ks[0]
        if loai == 'lon':      # lộn ngược ra sau, bay lên
            u = (t - t0) / (t1 - t0); p = (p[0] + (.9 if hh != 'north' else .9) * u * (1 if not (h == 'dau' and not lat) else -1), p[1]); z = .9 * u
        a = B[hg][0][i]; a = a.transpose(Image.FLIP_LEFT_RIGHT) if lat else a
        if mo < 1: a = a.copy(); a.putalpha(a.split()[3].point(lambda v, mo=mo: int(v * mo)))
        x, ys, yg = W(p, z); vat.append((yg, lambda a=a, x=x, ys=ys: day(P, a, x, ys, 1, (CH[0], 0, CH[0], CH[1]))))
        if loai in ('dam', 'giu') and 'j' in k:      # phi tiêu gốc cầm như dao găm
            kk = ks.index(i) if loai == 'dam' else len(ks) - 1 if False else 99; Tg = TAY2[hg]; kp = sorted(Tg); kk = min(kk, kp[-1])
            a_ = max(c for c in kp if c <= kk); b_ = min([c for c in kp if c >= kk] or [kp[-1]]); u = 0 if b_ == a_ else (kk - a_) / (b_ - a_)
            hx_, hy_ = Tg[a_][0] + (Tg[b_][0] - Tg[a_][0]) * u, Tg[a_][1] + (Tg[b_][1] - Tg[a_][1]) * u
            if lat: hx_ = -hx_
            vat.append((yg + 3, lambda x=x, ys=ys, hx_=hx_, hy_=hy_: giua(P, co(xoay()[0], ZT), x + 2 * hx_, ys + 2 * hy_)))
    # khói bom ở chân, chùm khói mỗi lần hiện / tan
    Ph = H('phut')
    for k_, (dx, dz, zz, tre) in enumerate(((0., .35, 1.0, 0.), (-.45, .2, .8, .03), (.45, .25, .85, .05), (-.2, .8, .75, .07), (.25, .75, .7, .09))):      # bom khói: cụm chùm khói tròn bung quanh người
        v = t - T['bom'] - tre
        if Ph and 0 <= v < .5:
            a = co(Ph[min(len(Ph) - 1, int(v * 18))], zz * min(1, .4 + v / .06)); x, ys, yg = W((dx * (1 if hh == 'east' else .6), dx * (0 if hh == 'east' else 1.)), dz); vat.append((yg + 2 + k_ * .01, lambda a=a, x=x, ys=ys, v=v: giua(P, a, x, ys, 1 - em((v - .32) / .18))))
        if 0 <= v < .06 and k_ == 0: RUNG[h] = 3
    for tp, q in [(T['hien'][j] - .03, T['vi'][j]) for j in range(3)] + [(T['tan'][0], T['vi'][0]), (T['tan'][1], T['vi'][1]), (T['tan'][2], (T['vi'][2][0] + .9 * (1 if h != 'dau' else 1), T['vi'][2][1])), (T['ve'] - .03, (0., 0.))]:
        v = t - tp
        if Ph and 0 <= v < .3:
            a = co(Ph[min(len(Ph) - 1, int(v * 30))], .62); x, ys, yg = W(q, .75); vat.append((yg + 4, lambda a=a, x=x, ys=ys, v=v: giua(P, a, x, ys, 1 - em((v - .18) / .12))))
    # nhát đâm: tia va, dấu lửa cắm lại trên con bị đâm
    Va = hu('va', 'lien_tram'); Dd = H('den')
    for j in range(len(Q) if h == 'dau' else 3):
        for tj in ([T['dam'][0], T['dam'][1], T['dam'][2]] if h == 'dau' else [T['dam'][j]]):
            v = t - tj
            if Va and 0 <= v < .2: a = co(Va[min(len(Va) - 1, int(v * 40))], .45); x, ys, yg = W(Q[j], .85); vat.append((yg + 5, lambda a=a, x=x, ys=ys: giua(P, a, x, ys)))
            if 0 <= v < .06: RUNG[h] = max(RUNG[h], 3)
        t_dau = T['dam'][0] if h == 'dau' else T['dam'][j]
        if Dd and t_dau <= t < TBU[j if h != 'dau' else 2]:
            a = co(Dd[1 + int(t * 14) % 3], .15); x, ys, yg = W(Q[j], .75); vat.append((yg + 4, lambda a=a, x=x, ys=ys: giua(P, a, x, ys)))      # dấu: ngọn lửa đen nhỏ cháy trên lưng
    # búng tay: lửa đen đỏ bùng ở từng dấu
    Dn = H('den')
    for j in range(len(Q) if h == 'dau' else 3):
        tb = TBU[j if h != 'dau' else 2]; v = t - tb
        if Dn and 0 <= v < .8:
            z = .62 if h == 'dau' else .46; a = co(Dn[min(len(Dn) - 1, int(v * 15))], z * .8, z * min(1, .3 + v / .07)); x, _, yg = W(Q[j])      # cột lửa đen mảnh, không nhập thành tường
            vat.append((yg + 1, lambda a=a, x=x, yg=yg, v=v: giua(P, a, x, yg - a.height + 8, 1 - em((v - .45) / .2))))
            if v < .08: RUNG[h] = max(RUNG[h], 5)
    # quái / đối thủ
    hien = [T['hien'][j] for j in range(3)]
    def tim(j):      # đang tìm: quay qua quay lại
        return int((t * 5.5 + .7 * j)) % 2 == 0
    if h == 'dau':
        x, _, yg = W(Q[0]); tb = TBU[2]
        if t >= tb: c, (fx, fy) = nguoi('nga', NGA_K[min(len(NGA_K) - 1, int((t - tb) * 14))]); c = c.transpose(Image.FLIP_LEFT_RIGHT); fx = c.width - fx
        elif t < T['bom']: c, (fx, fy) = nguoi('chay', int(t * 12))
        elif any(0 <= t - d_ < .25 for d_ in T['dam']): c, (fx, fy) = nguoi('trung', 2 + int(t * 7) % 2); c = c.transpose(Image.FLIP_LEFT_RIGHT); fx = c.width - fx
        else:
            c, (fx, fy) = nguoi('dung', int(t * 10))
            if tim(0): c = c.transpose(Image.FLIP_LEFT_RIGHT); fx = c.width - fx
        c = dn_trang(c, .5) if any(0 <= t - g < .04 for g in T['dam'] + [tb]) else c
        vat.append((yg, lambda c=c, x=x, yg=yg, fx=fx, fy=fy: dan(P, c, x - 2 * fx, yg - 2 * fy)))
    else:
        for j, ((loai, _, _), q) in enumerate(zip(QUAI2N, Q)):
            x, _, y = W(q); g_ = 0; lat = True; hit = T['dam'][j] if j < 3 else 99; tb = TBU[j] if j < 3 else 99
            if t >= tb: c = quai(loai, 5 + min(4, int((t - tb) * 16)), True) if j != 1 or t - tb > .3 else quai(loai, 2 + int((t - tb) * 12) % 3, True); lat = (j != 1) or int((t - tb) / .05) % 2 == 0      # con 1 xoay cuống rồi mới khuỵu
            elif 0 <= t - hit < .35:
                w = t - hit
                if j == 0: c = quai(loai, int(w * 25) % 2, True)      # gồng run
                elif j == 1: c = quai(loai, 2 + int(w * 12) % 3, True)      # choáng
                else: c = quai(loai, 2, True); g_ = -14 * (1 - em((w - .05) / .28))      # chúi tới
            elif j == 3 and t >= TBU[0] - .02: c = quai(loai, int((t - TBU[0]) * 25) % 2, True); lat = int(t * 9) % 2 == 0      # đứng ngoài: giật mình
            elif T['bom'] <= t < TBU[0]: c = quai(loai, int(t * 6 + j) % 3); lat = tim(j) if hh == 'east' else tim(j)
            else: c = quai(loai, int(t * 6 + j) % 3)
            c = c.transpose(Image.FLIP_LEFT_RIGHT) if lat else c
            c = dn_trang(c, .5) if any(0 <= t - g < .04 for g in (hit, tb)) else c
            if g_: c, (fx, fy) = nghieng(c, g_ if lat else -g_); vat.append((y, lambda c=c, x=x, y=y, fx=fx, fy=fy: dan(P, c, x - 2 * fx, y - 2 * fy)))
            else: vat.append((y, lambda c=c, x=x, y=y: dan(P, c, x - 96, y - 2 * 64)))
    for _, v in sorted(vat, key=lambda z: z[0]): v()



# 3. Hỏa Độn (kn3_hoa_don): lùi một bước kết ấn (lửa tụ giữa hai tay), kéo khăn thổi luồng lửa thành cầu lửa lớn lăn qua cả bầy (để vệt cháy),
#    bật nhảy cao ném hai phi tiêu gốc xuyên cầu lửa: tiêu bén lửa ghim hai con xa; cầu lửa lăn tới hai con đó thì bùng lớn. Đáp quỳ.
DUR3 = {'a': .3, 'b': .42, 'c': .3, 'd': .36, 'e': .24, 'f': .3, 'g': .4}      # giờ mỗi đoạn, mọi hướng như nhau
QUAI3N = [(1, 6.2, .5), (0, 7.4, -.7), (2, 8.7, .55), (0, 9.6, -.45), (1, 10.6, .2)]      # 2, 3 bị ghim tiêu (đứng xa: cầu lửa lớn cần đường lăn)
GIAN3 = {'east': (1., 1.), 'dau': (1., 1.), 'south': (1.0, 1.6), 'north': (1.0, 1.6)}; LUI3 = {'east': 0., 'dau': 0., 'south': 5.0, 'north': 5.0}      # nhìn dọc: cả bầy lùi xa thêm cho cầu lửa khỏi đè người
AN3 = {'east': (12, -30), 'south': (0, -22), 'north': (-25, -40)}; MIENG3 = {'east': (10, -40), 'south': (0, -28), 'north': (0, -52)}
NEM3 = {'east': [(32, -27), (32, -27)], 'south': [(30, -30), (-25, -25)], 'north': [(-25, -20), (25, -25)]}
CAU3 = .85; DCAU3 = {'east': 4.5, 'dau': 4.5, 'south': 10.5, 'north': 10.5}; HET3 = {'east': 12.2, 'dau': 9.6, 'south': 18., 'north': 18.}; BAY3N = .16      # cỡ cầu lửa, giờ tiêu bay


def mo3n(h):
    hh = 'east' if h == 'dau' else h; M = moc(hh); T = {d: ts(hh, M[d]) for d in 'abcdefg'}
    T['thoi'] = T['c'] + .7 * DUR3['c']; T['sinh'] = T['thoi'] + .08; T['lan'] = T['thoi'] + .3; T['nem'] = T['e'] + .55 * DUR3['e']; T['ghim'] = T['nem'] + BAY3N
    T['dat'] = T['f'] + .6 * DUR3['f']; return T


def ng3(h, t, T):      # chỗ anh (xa, ngang, cao)
    if t < T['a']: return 0., 0., 0.
    if t < T['b']: u = (t - T['a']) / DUR3['a']; return -.7 * (1 - (1 - u) ** 2), 0., .35 * 4 * u * (1 - u)
    if t < T['d']: return -.7, 0., 0.
    if t < T['e']: u = (t - T['d']) / DUR3['d']; return -.7 + .3 * u, 0., 3.0 * (1 - (1 - u) ** 2)
    if t < T['f']: u = (t - T['e']) / DUR3['e']; return -.4 + .2 * u, 0., 3.0 + .15 * np.sin(u * np.pi)
    if t < T['dat']: u = (t - T['f']) / (T['dat'] - T['f']); return -.2 + .5 * u, 0., 3.0 * (1 - u * u)
    return .3, 0., 0.


def cau3(h, t, T):      # tâm cầu lửa (xa) lúc t, cỡ (0-1), độ hiện
    if t < T['sinh']: return None
    w = max(0., t - T['lan']); d = DCAU3[h] + 3.0 * w + 4.0 * w * w; c = min(1., .15 + (t - T['sinh']) / .25)
    if 'no' in T and t > T['no']: return d, c, 0.      # đã nổ
    return d, c, 1 - em((d - HET3[h]) / 1.2)


def gio_cau3(h, T, dq):      # giờ cầu lửa lăn tới xa dq
    for i in range(1, 400):
        t = T['sinh'] + i * .01; r = cau3(h, t, T)
        if r and r[0] >= dq: return t
    return 99


def dop3(t):      # đấu 1 người: chạy tới rồi đứng thủ
    return max(7.0, 9.6 - 3 * t)


def hoa_don(P, h, X, Y, t):
    hh = 'east' if h == 'dau' else h; f, gg, s0 = B[hh]; cur = max([i for i in range(len(gg)) if s0[i] <= t + 1e-6], default=0); RUNG[h] = 0; vat = []
    T = mo3n(h); kd, kl = GIAN3[h]; W = lambda q, z=0.: cho(h, X, Y, q[0], q[1], z)
    nd, nl, nz = ng3(h, t, T); hx, hys, hyg = cho(h, X, Y, nd, nl, nz); sg = -1 if hh == 'north' else 1
    Q = [(dop3(min(t, T['ghim'])), 0.)] if h == 'dau' else [((d + LUI3[h]) * kd, l * kl) for _, d, l in QUAI3N]
    GH = [0, 0] if h == 'dau' else [2, 3]      # tiêu 1, 2 ghim con nào
    TC = [gio_cau3(h, T, q[0] - 1.4) for q in Q]      # giờ cầu lửa lăn tới từng con
    T['no'] = max(TC) + .05      # cầu lửa nổ bung khi chạm con cuối
    Hc = hu('cau', 'hoa_don'); Ph = hu('phun', 'hoa_don'); Du = hu('duoi', 'hoa_don'); No = hu('va', 'lien_tram'); Bu = hu('bung', 'lien_tram'); R = hu('ranh', 'lien_tram')
    # lửa tụ giữa hai tay khi kết ấn
    if Hc and T['b'] - .05 <= t < T['thoi']:
        v = t - T['b']; z = .16 + .12 * min(1, v / .4) + .02 * np.sin(t * 60); a = co(Hc[int(t * 20) % len(Hc)], z); ax, ay = AN3[hh]
        mo = min(1, (v + .05) / .1) * (1 - em((t - T['c'] - .1) / .1)); sau = hh == 'north'
        vat.append((hyg + (-.3 if sau else .3), lambda a=a, mo=mo: giua(P, a, hx + 2 * ax, hys + 2 * ay, mo)))
    # luồng lửa thổi ra từ miệng
    v = t - T['thoi']
    if Ph and 0 <= v < .34:
        a = co(Ph[int(v * 26) % len(Ph)], 1.0 * min(1, .3 + v / .06), 1.25 * min(1, .3 + v / .06)); mx, my = MIENG3[hh]; mx, my = hx + 2 * mx, hys + 2 * my
        if hh == 'east': a = a.rotate(-8, resample=Image.NEAREST, expand=True); cx, cy = mx + a.width, my + 10
        else: a = a.rotate(-90 * sg, resample=Image.NEAREST, expand=True); cx, cy = mx, my + sg * a.height
        mo = 1 - em((v - .24) / .1); vat.append((hyg + (-.6 if hh == 'north' else .6), lambda a=a, cx=cx, cy=cy, mo=mo: giua(P, a, cx, cy, mo)))
        if v < .1: RUNG[h] = 4
    # vệt cháy trên đường cầu lửa lăn
    r = cau3(h, t, T)
    if R and r and kd == 1:      # nhìn dọc bỏ: lát lửa chồng thành sọc
        bb = R[len(R) // 2].getbbox(); bw = bb[2] - bb[0]; d1 = min(r[0], cau3(h, T['no'], T)[0]); d0 = cau3(h, T['lan'], T)[0]
        for j, dd in enumerate(np.arange(d0, d1 - .6 * kd, .2 * kd if kd == 1 else .55 * kd)):
            tp = gio_cau3(h, T, dd + .6 * kd); vv = t - tp
            if vv < 0 or vv > .8: continue
            a = R[min(6, 1 + int(vv * 12))]; sx = bb[0] + (j * 11) % max(1, bw - 16); sl = co(a.crop((sx, bb[1], sx + 16, bb[3])), 1.2, 2.3)
            x, _, yg = W((dd, 0.)); vat.append((yg - .5, lambda sl=sl, x=x, yg=yg, vv=vv: giua(P, sl, x, yg - sl.height + 2, min(1, vv / .04) * (1 - em((vv - .45) / .3)))))
            if j % 3 == 1 and Bu:      # lưỡi lửa cao mọc dọc đường lăn
                a = co(Bu[min(len(Bu) - 1, 3 + int(vv * 10))], .5, .5 * min(1, .3 + vv / .07)); vat.append((yg, lambda a=a, x=x, yg=yg, vv=vv: giua(P, a, x, yg - a.height + 4, 1 - em((vv - .55) / .25))))
    # cầu lửa: sinh ra trước miệng, lớn dần, lăn qua cả bầy (nhìn ngang xoay theo đường lăn)
    if Hc and r:
        d, c, mo = r
        if mo > .02:
            z = CAU3 * c; a = co(Hc[int(t * 22) % len(Hc)], z)
            if h in ('east', 'dau'): a = a.rotate(-np.degrees((d - DCAU3[h]) / (z * 1.7)), resample=Image.NEAREST, expand=False)
            x, _, yg = W((d, 0.)); vat.append((yg + .2, lambda a=a, x=x, yg=yg, mo=mo: giua(P, a, x, yg - a.height + 14, mo)))
    # hai phi tiêu gốc: rời tay trên không, bay xuyên cầu lửa, bén lửa, ghim
    for k in (0, 1):
        tn = T['nem'] + .05 * k; tg = tn + BAY3N; q = Q[GH[k]]; ax, ay = NEM3[hh][k]
        a0 = cho(h, X, Y, *ng3(h, tn, T)); p0 = (a0[0] + 2 * ax, a0[1] + 2 * ay); p1 = W(q, .9 + .25 * k)
        if tn <= t < tg:
            u = (t - tn) / BAY3N; x, ys = p0[0] + (p1[0] - p0[0]) * u, p0[1] + (p1[1] - p0[1]) * u; dx, dy = p1[0] - p0[0], p1[1] - p0[1]; L = np.hypot(dx, dy)
            def ve_t(x=x, ys=ys, u=u, dx=dx, dy=dy, L=L):
                if Du and u > .3:
                    a = co(Du[int(t * 30) % len(Du)], .85 * min(1, (u - .3) / .2)); a = a.rotate(-np.degrees(np.arctan2(dy, dx)), resample=Image.NEAREST, expand=True)
                    giua(P, a, x - dx / L * Du[0].width * .5, ys - dy / L * Du[0].width * .5)
                giua(P, co(xoay()[int(t * 55) % 16], ZT), x, ys)
            vat.append((p1[2] + 3, ve_t))
        elif tg <= t < TC[GH[k]] + .25:
            x, ys, yg = p1; jt = 2 * (int(t * 40) % 2) - 1; mo = 1 - em((t - TC[GH[k]] - .1) / .15)
            def ve_g(x=x, ys=ys, jt=jt, mo=mo):
                if Hc: giua(P, co(Hc[int(t * 20) % len(Hc)], .2), x - 6, ys, mo * .9)
                giua(P, co(xoay()[3], ZT), x - 8 + jt, ys, mo)
            vat.append((yg + 3, ve_g))
        if 0 <= t - tg < .06: RUNG[h] = max(RUNG[h], 3)
        v = t - tg
        if No and 0 <= v < .22: a = co(No[min(len(No) - 1, int(v * 40))], .45); vat.append((p1[2] + 4, lambda a=a, x=p1[0], ys=p1[1]: giua(P, a, x, ys)))
    # lửa bùng khi cầu lửa lăn tới từng con (con bị ghim: bùng lớn)
    for j, tc in enumerate(TC):
        v = t - tc; lon = j in GH
        if Bu and 0 <= v < .75:      # cột lửa vọt lên ở chân (con bị ghim: cột lớn)
            z = 1.55 if lon else .95; a = co(Bu[min(len(Bu) - 1, int(v * 15))], z, z * (.62 if h == 'south' else 1) * min(1, .25 + v / .08)); x, _, yg = W(Q[j])
            vat.append((yg + 1, lambda a=a, x=x, yg=yg, v=v: giua(P, a, x, yg - a.height + 6, 1 - em((v - .6) / .15))))
            if v < .08: RUNG[h] = max(RUNG[h], 6 if lon else 3)
    # đòn chốt: cầu lửa qua con cuối thì nổ bung: cầu phình to rồi tan, lửa trùm cả bầy
    v = t - T['no']
    if Hc and r and 0 <= v < .19:      # phình rồi tắt hẳn trong 3 khung (mờ lâu thì ra màu xám đục)
        a = co(Hc[int(t * 22) % len(Hc)], CAU3 * (1 + .6 * em(v / .18))); x, _, yg = W((cau3(h, T['no'], T)[0], 0.))
        vat.append((yg + .2, lambda a=a, x=x, yg=yg, v=v: giua(P, a, x, yg - a.height * .55, 1 - em((v - .13) / .06))))
        if v < .15: RUNG[h] = max(RUNG[h], 8)
    if Bu:
        dd0 = Q[0][0] if h == 'dau' else 0.; CL = ((.4, -.4, .03, 1.2), (-.6, .4, .08, 1.0)) if h == 'dau' else ((9.0, -.3, .03, 1.3), (10.2, .5, .07, 1.15), (7.8, .6, .11, 1.05), (11.0, -.5, .14, 1.0))
        for k_, (dq, lq, tre, zz) in enumerate(CL):      # cột lửa trùm cả bầy (đấu 1 người: quanh đối thủ) lúc nổ
            v = t - T['no'] - tre
            if 0 <= v < .75: a = co(Bu[min(len(Bu) - 1, int(v * 15))], zz, zz * (.62 if h == 'south' else 1) * min(1, .25 + v / .08)); x, _, yg = W((dd0 + dq, lq) if h == 'dau' else ((dq + LUI3[h]) * kd, lq * kl)); vat.append((yg + 1, lambda a=a, x=x, yg=yg, v=v: giua(P, a, x, yg - a.height + 6, 1 - em((v - .6) / .15))))
    # quái / đối thủ
    if h == 'dau':
        x, _, yg = W(Q[0]); tc = TC[0]
        if t >= tc: c, (fx, fy) = nguoi('nga', NGA_K[min(len(NGA_K) - 1, int((t - tc) * 14))]); c = c.transpose(Image.FLIP_LEFT_RIGHT); fx = c.width - fx; x += 2 * NG * .9 * em((t - tc) / .3)
        elif t >= T['ghim']: c, (fx, fy) = nguoi('trung', 2 + int(t * 9) % 2); c = c.transpose(Image.FLIP_LEFT_RIGHT); fx = c.width - fx
        elif t >= T['ghim'] - .6: c, (fx, fy) = nguoi('dung', int(t * 10)); c = c.transpose(Image.FLIP_LEFT_RIGHT); fx = c.width - fx
        else: c, (fx, fy) = nguoi('chay', int(t * 12)); c = c.transpose(Image.FLIP_LEFT_RIGHT); fx = c.width - fx
        c = dn_trang(c, .5) if any(0 <= t - g < .04 for g in (T['ghim'], T['ghim'] + .05, tc)) else c
        vat.append((yg, lambda c=c, x=x, yg=yg, fx=fx, fy=fy: dan(P, c, x - 2 * fx, yg - 2 * fy)))
    else:
        for j, ((loai, _, _), q) in enumerate(zip(QUAI3N, Q)):
            v = t - TC[j]; dx = 0; g_ = 0; q = list(q)
            if v >= 0:
                if j == 0: q[0] += .9 * kd * em(v / .3); c = quai(loai, 5 + min(4, int(v * 14)), True)      # bị cầu lửa đẩy trôi rồi khuỵu
                elif j == 1: c = quai(loai, 2 + int(v * 12) % 3, True) if v < .4 else quai(loai, 5 + min(4, int((v - .4) * 16)), True)      # choáng xoay rồi khuỵu
                elif j == 4: c = quai(loai, 2, True); g_ = 26 * em(v / .2); q[0] += .5 * kd * em(v / .25)      # bị hất ngửa
                else: c = quai(loai, 5 + min(4, int(v * 18)), True)      # bị ghim: bùng lớn, sụp ngay
            elif j in GH and t >= T['ghim'] + .05 * GH.index(j):
                c = quai(loai, int(t * 25) % 2, True); dx = 2 * (int(t * 40) % 2) - 1
                if j == 3: g_ = -10      # ngả ra sau
            elif r and r[0] > q[0] - 3.5 * kd: c = quai(loai, int(t * 25) % 2, True)      # thấy cầu lửa tới: gồng
            else: c = quai(loai, int(t * 6 + j) % 3)
            x, _, y = W(q); c = c.transpose(Image.FLIP_LEFT_RIGHT) if x > hx else c
            c = dn_trang(c, .5) if any(0 <= t - g < .04 for g in (TC[j], T['ghim'] if j == 2 else 9, T['ghim'] + .05 if j == 3 else 9)) else c
            if g_: c, (fx, fy) = nghieng(c, g_ if x > hx else -g_); vat.append((y, lambda c=c, x=x, y=y, fx=fx, fy=fy: dan(P, c, x - 2 * fx, y - 2 * fy)))
            else: vat.append((y, lambda c=c, x=x, y=y, dx=dx: dan(P, c, x - 96 + dx, y - 2 * 64)))
    # tàn ảnh lúc bật nhảy / rơi
    for k in (2, 1):
        t_ = t - .045 * k; d_, l_, z_ = ng3(h, t_, T)
        if t_ > 0 and abs(z_ - nz) + abs(d_ - nd) > .2:
            c_ = max([i for i in range(len(gg)) if s0[i] <= t_ + 1e-6], default=0); gx, gys, gyg = cho(h, X, Y, d_, l_, z_)
            vat.append((gyg - .2, lambda c_=c_, gx=gx, gys=gys, k=k: day(P, bong1(f[c_], .4 - .16 * k), gx, gys, 1, (CH[0], 0, CH[0], CH[1]))))
    vat.append((hyg, lambda: day(P, f[cur], hx, hys, 1, (CH[0], 0, CH[0], CH[1]))))
    for _, v in sorted(vat, key=lambda z: z[0]): v()


# n3 (lần 3). Tam Ba Hỏa Ấn (kn3_tam_ba, user chọn D 21/12): lao vào bầy cầm tiêu múa như dao: chém hất lên, xoay quét thấp, xoay bướm trên không,
#    mỗi nhát vẽ ra một dấu phẩy lửa treo lại đó; ba dấu phẩy đuổi nhau nhập thành ấn tam ba lửa khổng lồ; anh ném tiêu gốc vào tâm ấn, ấn bừng sáng, quay tít,
#    anh kết ấn một tay, ấn lăn nghiền qua cả bầy (rãnh lửa theo sau) rồi vỡ thành tàn lửa, tiêu bật ra bay về tay.
DUR4 = {'z': .16, 'a': .26, 'b': .32, 'c': .38, 'd': .32, 'e': 1.12, 'f': .5}
QUAI4N = [(1, 2.75, .5), (0, 3.9, -.7), (2, 4.75, .55), (0, 8.6, -.5), (1, 10.2, .45)]      # 0-2 bị ba nhát chém, 3-4 bị ấn nghiền
DOC4 = [(1, 2.4, .95), (0, 3.6, -1.0), (2, 4.6, 1.05), (0, 13.6, -.8), (1, 15.6, .75)]      # nhìn dọc: ấn cần xa anh cho khỏi đè người
EZ4 = {'east': .8, 'dau': .8, 'south': .58, 'north': .58}; DE4 = {'east': (7.7, 12.0), 'dau': (7.7, 11.0), 'south': (13.2, 18.6), 'north': (11.6, 14.9)}      # cỡ ấn, chỗ ấn thành và chỗ ấn vỡ
KL4 = {'east': 1., 'dau': 1., 'south': 1.7, 'north': 1.7}
TAY4 = {'east': {2: (-26, -30), 6: (-25, -30), 7: (-15, -12), 8: (32, -28), 9: (22, -48), 14: (22, -47), 15: (8, -50), 16: (-14, -52), 17: (-26, -55), 18: (15, -45), 19: (24, -50), 20: (38, -25), 21: (-34, -26), 22: (-34, -26),
                 23: (14, -36), 24: (40, -56), 25: (-34, -58), 26: (28, -53), 27: (42, -62), 28: (30, -66), 29: (25, -70), 30: (18, -48), 31: (18, -36), 32: (10, -24), 33: (-22, -18), 34: (-34, -25), 35: (38, -28)},
        'south': {2: (-12, -14), 5: (-12, -14), 6: (-28, -22), 7: (-24, -58), 8: (-14, -48), 13: (-14, -47), 14: (-22, -60), 15: (-20, -28), 16: (-24, -34), 17: (22, -34), 18: (24, -50), 19: (38, -38), 21: (38, -35),
                  22: (12, -38), 23: (-34, -55), 24: (28, -56), 25: (8, -52), 26: (42, -53), 27: (44, -35), 28: (36, -33), 29: (0, -25), 30: (-28, -18), 31: (-32, -34), 32: (-32, -20)},
        'north': {5: (22, -18), 6: (16, -20), 7: (19, -17), 8: (30, -44), 9: (16, -54), 13: (17, -54), 14: (18, -33), 15: (8, -43), 16: (8, -42), 17: (-10, -42), 18: (-12, -38), 19: (-22, -42), 20: (-34, -34), 21: (-36, -33),
                  22: (-28, -40), 23: (22, -36), 24: (10, -40), 25: (28, -46), 26: (38, -48), 27: (36, -46), 28: (22, -33), 29: (20, -28), 30: (18, -16), 31: (16, -15), 32: (18, -30), 33: (44, -27)}}      # tay cầm tiêu theo khung (điểm khung so với chân)
CAM4 = {'east': 2, 'south': 2, 'north': 5}; BAT4 = {'east': 1, 'south': 1, 'north': 0}; SAU4 = {'east': (18,), 'south': (16, 23), 'north': (9, 10, 11, 12, 13)}      # khung bắt đầu dán tiêu, khung bắt trong đoạn f, khung tay ở sau người
MOC4 = {'east': (8, 20, 24, 35), 'south': (7, 19, 24, 32), 'north': (8, 20, 25, 33)}      # khung của ba nhát chém và lúc buông tiêu
NHAT4 = {'east': [(.75, 1.75), (.85, .75), (.5, 1.3)], 'doc': [(.9, 1.7), (1.1, .7), (.2, 1.3)]}      # dấu phẩy: lệch trước mặt, cao


def mo4(h):
    hh = 'east' if h == 'dau' else h; M = moc(hh); T = {d: ts(hh, M[d]) for d in 'zabcdef'}; T['het'] = sum(B[hh][1])
    T['c1'], T['c2'], T['c3'], T['nem'] = [ts(hh, i) for i in MOC4[hh]]
    T['tu'] = T['c3'] + .16; T['thanh'] = T['tu'] + .26; T['cam'] = max(T['nem'] + .1, T['thanh'] + .04)
    T['lan'] = T['cam'] + .16; T['vo'] = T['lan'] + .6; T['bat'] = ts(hh, M['f'] + BAT4[hh]); return T


def ng4(h, t, T):      # chỗ anh (xa, ngang, cao)
    P = [(T['z'], 0., 0.), (T['c1'], 1.9, .5), (T['b'], 2.05, .5), (T['c2'], 2.95, -.35), (T['c'], 3.05, -.35)]
    if t <= T['z']: return 0., 0., 0.
    for (t0, d0, l0), (t1, d1, l1) in zip(P, P[1:]):
        if t < t1: u = (t - t0) / (t1 - t0); u = 1 - (1 - u) ** 2; return d0 + (d1 - d0) * u, (l0 + (l1 - l0) * u) * .5, 0.
    dat = T['d'] + .15 * DUR4['d']      # chạm đất
    if t < dat: u = (t - T['c']) / (dat - T['c']); return 3.05 + .75 * u, -.175 * (1 - u), 1.2 * 4 * u * (1 - u)
    return 3.8, 0., 0.


def an4(h, t, T):      # ấn: (xa, góc đã quay, cỡ so với đủ, độ sáng thêm)
    d0, d1 = DE4[h]; w0 = -150.
    if t < T['lan']: return d0, w0 * (t - T['tu']) - (400 * max(0, t - T['cam']) ** 1.0), (1. if t < T['cam'] else 1 + .1 * np.sin(min(1, (t - T['cam']) / .16) * np.pi))
    u = min(1.15, (t - T['lan']) / (T['vo'] - T['lan'])); d = d0 + (d1 - d0) * u ** 1.35
    return d, w0 * (T['lan'] - T['tu']) - 64 - 620 * (t - T['lan']), 1.


def gio_an4(h, T, dq):
    for i in range(200):
        t = T['lan'] + i * .005
        if an4(h, t, T)[0] >= dq: return t
    return T['vo']


def quet4(a, u):      # dấu phẩy hiện dần theo đường lưỡi tiêu: đuôi trước, đầu sáng sau
    if u >= 1: return a
    k = np.array(a); H_, W_ = k.shape[:2]; y, x = np.mgrid[:H_, :W_]; g = (np.degrees(np.arctan2(y - H_ / 2, x - W_ / 2)) - 20) % 360; k[..., 3] = k[..., 3] * np.clip((400 * u - g) / 60, 0, 1); return Image.fromarray(k)


def tay4(hh, t):
    T_ = TAY4[hh]; ks = sorted(T_); i = int(ki(hh, t) + 1e-6)      # đúng khung người đang vẽ, không nội suy
    if i <= ks[0]: x, y = T_[ks[0]]
    elif i >= ks[-1]: x, y = T_[ks[-1]]
    else: a = max(k for k in ks if k <= i); b = min(k for k in ks if k > i); u = (i - a) / (b - a); x, y = T_[a][0] + (T_[b][0] - T_[a][0]) * u, T_[a][1] + (T_[b][1] - T_[a][1]) * u
    return 2 * x, 2 * y


def dop4(t, T):      # đấu 1 người: lao tới, ăn ba nhát lùi dần, bị ấn nghiền
    if t < T['c1']: return 2.9 + 4.2 * (T['c1'] - t)
    return 2.9 + 1.0 * em((t - T['c1']) / .15) + 1.0 * em((t - T['c2']) / .15) + 1.6 * em((t - T['c3']) / .2)


def tam_ba(P, h, X, Y, t):
    hh = 'east' if h == 'dau' else h; f, gg, s0 = B[hh]; cur = max([i for i in range(len(gg)) if s0[i] <= t + 1e-6], default=0); RUNG[h] = 0; vat = []
    T = mo4(h); kl = KL4[h]; W = lambda q, z=0.: cho(h, X, Y, q[0], q[1], z); doc_ = hh != 'east'
    nd, nl, nz = ng4(h, t, T); hx, hys, hyg = cho(h, X, Y, nd, nl * kl, nz); GC = [T['c1'], T['c2'], T['c3']]
    Q = [(dop4(t, T), 0.)] if h == 'dau' else [(d - (1.5 if hh == 'north' and j_ > 2 else 0), l * kl) for j_, (_, d, l) in enumerate(DOC4 if doc_ else QUAI4N)]
    To, An, Tan = [hu(n_, 'tam_ba') for n_ in ('tomoe', 'tam_ba', 'tan')]; To, An = ([x[i] for i in (0, 1, 2, 3, 2, 1)] for x in (To, An)); Tan = Tan + hu('tan2', 'tam_ba')[1:6]; Bu, R, Va = hu('bung', 'lien_tram'), hu('ranh', 'lien_tram'), hu('va', 'lien_tram')
    d_, goc, zc = an4(h, t, T); ez = EZ4[h]; R_ = An[0].width * ez      # nửa đường kính ấn trên màn (vẽ gấp đôi)
    ax, _, ayg = W((d_, 0.)); ay = ayg - R_ + 26 * ez
    TC = [T['lan'] + .02 + .05 * j for j in range(3)] + [gio_an4(h, T, q[0] - (1.2 if doc_ else 1.6)) for q in Q[3:]] if h != 'dau' else [T['lan'] + .04]
    # ba dấu phẩy lửa: hiện theo nhát chém, treo lại, rồi đuổi nhau bay về quanh tâm ấn
    ax0, _, ayg0 = W((DE4[h][0], 0.)); ay0 = ayg0 - R_ + 26 * ez
    for k, tk in enumerate(GC):
        v = t - tk
        if v < -.03 or t > T['thanh'] + .1: continue
        n0 = ng4(h, tk, T); dx, zz = NHAT4['doc' if doc_ else 'east'][k]; px, py, pyg = cho(h, X, Y, n0[0] + dx, n0[1] * kl + ((.75, -.75, .3)[k] if doc_ else 0), n0[2] + zz)
        a = quet4(To[int(t * 18 + 3 * k) % len(To)], (v + .03) / .12); a = ImageOps.mirror(a) if k == 0 else a; z = .8 if not doc_ else .66; g0 = (0, 60, 15)[k]
        u = min(1, max(0, (t - T['tu'] - .02 * k) / (T['thanh'] - T['tu'] - .04))); u = u * u * (3 - 2 * u)
        gq = goc - 120 * k + 90; rr = R_ * .5; tx, ty = ax0 + rr * np.cos(np.radians(-gq)), ay0 + rr * np.sin(np.radians(-gq))
        x = px + (tx - px) * u; y = py + (ty - py) * u - 90 * np.sin(np.pi * u); z = z + (ez * 1.15 - z) * u
        if u > 0 and k == 0: a = ImageOps.mirror(a)
        a = co(a, z).rotate(g0 + (goc - 120 * k) * u - 40 * max(0, v), resample=Image.NEAREST, expand=True); mo = 1 - em((t - T['thanh']) / .1)
        vat.append((hyg - .4 if u < .5 else ayg0, lambda a=a, x=x, y=y, mo=mo: giua(P, a, x, y, mo)))
    # rãnh lửa sau ấn
    if R and t > T['lan'] and not doc_:
        bb = R[len(R) // 2].getbbox(); bw = bb[2] - bb[0]
        for j, dd in enumerate(np.arange(DE4[h][0] - 2.0, min(d_, DE4[h][1]) , .2)):
            vv = t - gio_an4(h, T, dd)
            if vv < 0 or vv > .45: continue
            a = R[min(6, 1 + int(vv * 12))]; sx = bb[0] + (j * 11) % max(1, bw - 16); sl = co(a.crop((sx, bb[1], sx + 16, bb[3])), 1.2, 2.2); x, _, yg = W((dd, 0.))
            vat.append((yg - .5, lambda sl=sl, x=x, yg=yg, vv=vv: giua(P, sl, x, yg - sl.height + 2, min(1, vv / .04) * (1 - em((vv - .22) / .2)))))
    # ấn tam ba: nhập từ ba dấu phẩy, bừng khi tiêu cắm vào tâm, lăn qua bầy, vỡ thành tàn
    if An and T['thanh'] - .08 <= t < T['vo']:
        a = co(An[int(t * 20) % len(An)], ez * zc).rotate(goc, resample=Image.NEAREST, expand=False); mo = em((t - T['thanh'] + .08) / .1)
        if 0 <= t - T['cam'] < .06: a = dn_trang(a, .45)
        vat.append((ayg + .2, lambda a=a, mo=mo: giua(P, a, ax, ay, mo)))
    v = t - T['vo']
    if Tan and v >= 0 and int(v * 26) + 1 < len(Tan):
        k = 1 + int(v * 26); gx, _, gyg = W((DE4[h][1], 0.)); a = co(Tan[k], ez * (1 + .25 * em(v / .4))).rotate(an4(h, T['vo'], T)[1] - 200 * v, resample=Image.NEAREST, expand=False)
        vat.append((gyg + .2, lambda a=a, gx=gx, gyg=gyg, k=k: giua(P, a, gx, gyg - R_ + 26 * ez, 1 - em((k - len(Tan) + 5) / 4))))
    # phi tiêu gốc: cầm như dao -> ném vào tâm ấn -> quay cùng ấn -> bật ra bay về tay
    M = moc(hh); zt = co(xoay()[int(t * 55) % 16], ZT)
    if ts(hh, CAM4[hh]) <= t < T['nem']:
        H = tay4(hh, t); vat.append((hyg + (-.5 if cur in SAU4[hh] else .5), lambda: giua(P, co(xoay()[0], ZT), hx + H[0], hys + H[1])))
    elif T['nem'] <= t < T['cam']:
        n0 = ng4(h, T['nem'], T); p0 = cho(h, X, Y, n0[0], n0[1] * kl, n0[2]); H = tay4(hh, T['nem']); u = (t - T['nem']) / (T['cam'] - T['nem']); p = (p0[0] + H[0], p0[1] + H[1])
        x, y = p[0] + (ax0 - p[0]) * u, p[1] + (ay0 - p[1]) * u; vat.append((max(hyg, ayg0) + 3, lambda x=x, y=y: (vet_bay(P, x, y, (ax0 - p[0], ay0 - p[1]), t, 1100), giua(P, zt, x, y))))
    elif T['cam'] <= t < T['vo']: vat.append((ayg + .3, lambda: giua(P, zt, ax, ay)))
    elif T['vo'] <= t < T['bat']:
        u = (t - T['vo']) / (T['bat'] - T['vo']); s = W((DE4[h][1], 0.)); s = (s[0], s[2] - R_ + 26 * ez); Hc = tam_tieu(f[M['f'] + BAT4[hh]]); e = (hx + Hc[0], hys + Hc[1])
        x, y = s[0] + (e[0] - s[0]) * u, s[1] + (e[1] - s[1]) * u - (130 if not doc_ else 40) * 4 * u * (1 - u); vat.append((9999, lambda x=x, y=y: giua(P, zt, x, y)))
    # chớp trúng ba nhát, cột lửa khi ấn nghiền
    for k, tk in enumerate(GC):
        v = t - tk
        if Va and 0 <= v < .22: x, y, yg = W(Q[0 if h == 'dau' else k], .9); a = co(Va[min(len(Va) - 1, int(v * 40))], .55); vat.append((yg + 4, lambda a=a, x=x, y=y: giua(P, a, x, y)))
        if 0 <= v < .07: RUNG[h] = max(RUNG[h], 3)
    if 0 <= t - T['cam'] < .1: RUNG[h] = 6
    if T['lan'] <= t < T['vo'] + .1: RUNG[h] = max(RUNG[h], 3 if t < T['vo'] else 7)
    for j, tc in enumerate(TC):
        v = t - tc; z = (1.15 if j >= 3 or h == 'dau' else .8) * (.7 if doc_ else 1)
        if Bu and 0 <= v < .75: a = co(Bu[min(len(Bu) - 1, int(v * 15))], z, z * min(1, .25 + v / .08)); x, _, yg = W(Q[j]); vat.append((yg + 1 if j < 3 and h != 'dau' or t >= T['vo'] else min(yg, ayg) - .1, lambda a=a, x=x, yg=yg, v=v: giua(P, a, x, yg - a.height + 6, 1 - em((v - .38) / .16))))
    # quái / đối thủ
    if h == 'dau':
        tc = TC[0]; x, _, yg = W(Q[0])
        if t >= tc: c, (fx, fy) = nguoi('nga', NGA_K[min(len(NGA_K) - 1, int((t - tc) * 14))]); x += NG * 1.0 * em((t - tc) / .3)
        elif t >= T['c1']: c, (fx, fy) = nguoi('trung', 2 + int(t * 9) % 2)
        else: c, (fx, fy) = nguoi('chay', int(t * 12))
        if x > hx: c = c.transpose(Image.FLIP_LEFT_RIGHT); fx = c.width - fx
        c = dn_trang(c, .5) if any(0 <= t - g < .04 for g in GC + [tc]) else c; vat.append((yg, lambda: dan(P, c, x - 2 * fx, yg - 2 * fy)))
    else:
        for j, ((loai, _, _), q) in enumerate(zip(DOC4 if doc_ else QUAI4N, Q)):
            v = t - TC[j]; w = t - GC[j] if j < 3 else -1; g_ = 0; dx = 0; q = list(q)
            if v >= 0:
                if j == 4: c = quai(loai, 2 + int(v * 14) % 3, True) if v < .3 else quai(loai, 5 + min(4, int((v - .3) * 16)), True); q[0] += .5 * em(v / .25)      # bị ấn xô, choáng rồi gục
                else: c = quai(loai, 5 + min(4, int(v * 16)), True)
            elif w >= 0:
                if j == 0: c = quai(loai, 2 + int(w * 9) % 3, True); g_ = 16 * (1 - em(w / .35))      # bị hất: ngả ra sau rồi choáng
                elif j == 1: c = quai(loai, 5 + min(1, int(w * 12)), True)      # bị quét chân: sụm gối
                else: c = quai(loai, int(t * 25) % 2, True); dx = 2 * (int(t * 40) % 2) - 1; q[0] += .3 * em(w / .15)      # bị chém từ trên không: gồng đỡ, bị đẩy lùi
            elif j >= 3 and t >= T['cam']: c = quai(loai, int(t * 25) % 2, True)
            else: c = quai(loai, int(t * 6 + j) % 3)
            x, _, y = W(q); lat = x > hx; c = c.transpose(Image.FLIP_LEFT_RIGHT) if lat else c
            c = dn_trang(c, .5) if 0 <= v < .04 or 0 <= w < .04 else c
            if g_: c, (fx, fy) = nghieng(c, g_ if lat else -g_); vat.append((y, lambda c=c, x=x, y=y, fx=fx, fy=fy: dan(P, c, x - 2 * fx, y - 2 * fy)))
            else: vat.append((y, lambda c=c, x=x, y=y, dx=dx: dan(P, c, x - 96 + dx, y - 128)))
    # tàn ảnh lúc lao, xoay, bật
    for k in (2, 1):
        t_ = t - .045 * k; a_, b_, z_ = ng4(h, t_, T)
        if t_ > 0 and abs(z_ - nz) + abs(a_ - nd) > .2:
            c_ = max([i for i in range(len(gg)) if s0[i] <= t_ + 1e-6], default=0); gx, gys, gyg = cho(h, X, Y, a_, b_ * kl, z_)
            vat.append((gyg - .2, lambda c_=c_, gx=gx, gys=gys, k=k: day(P, bong1(f[c_], .42 - .17 * k), gx, gys, 1, (CH[0], 0, CH[0], CH[1]))))
    vat.append((hyg, lambda: day(P, f[cur], hx, hys, 1, (CH[0], 0, CH[0], CH[1]))))
    for _, v in sorted(vat, key=lambda z: z[0]): v()


# n4. Phân Thân (kn4_phan_than, 21/12): tung tiêu gốc lên đầu, hai tay kết ấn; khói bung, tiêu tách bốn, ba phân thân bật ra mỗi người bắt một tiêu;
#    bốn người chạy vòng cung vây bầy bốn phía (trái, phải, trên, dưới: mọi hướng ra chiêu đều cùng một thế trận), quái ngó quanh hoang mang;
#    cùng bật xoay lên, ném chéo vào giữa; bốn vệt lửa gặp nhau bện thành nút lửa lớn; tiêu bay tiếp sang tay người đối diện;
#    phân thân tan thành lửa cuộn, người thật quỳ một gối rồi đứng dậy.
T5 = {'a': .04, 'an': .30, 'no': .50, 'b': .50, 'c': .72, 'd': 1.12, 'e': 1.42, 'f': 1.60, 'dap': 1.70, 'g': 2.62, 'het': 3.5}; T5['nem'] = T5['e'] + .04; T5['gap'] = T5['nem'] + .17; T5['bat'] = T5['gap'] + .25
TAN5 = (2.16, 2.27, 2.38); RA5 = 2.42; RX5, RN5, RS5 = 240, 165, 200      # giờ từng phân thân tan; bán kính thế trận (điểm màn): ngang, phía trên, phía dưới
GOC5 = {'W': 180, 'E': 0, 'N': 270, 'S': 90}; MAT5 = {'W': ('east', 0), 'E': ('east', 1), 'N': ('south', 0), 'S': ('north', 0)}; DOI5 = {'W': 'E', 'E': 'W', 'N': 'S', 'S': 'N'}
THAT5 = {'east': 'W', 'south': 'N', 'north': 'S'}      # chỗ của người thật
DI5 = {'east': {'W': (180, 180), 'N': (180, 270), 'S': (180, 90), 'E': (180, 360)}, 'south': {'N': (270, 270), 'W': (270, 180), 'E': (270, 360), 'S': (270, 90)}, 'north': {'S': (90, 90), 'E': (90, 0), 'W': (90, 180), 'N': (90, -90)}}
XA5 = {'east': (350, 0), 'south': (0, 225), 'north': (0, -260)}      # tâm trận so với chỗ đứng đầu
QUAI5 = [(0, -98, -42), (1, 62, -66), (2, -14, 12), (0, 112, 34), (1, -72, 72)]
TAY5 = {'east': {'b': [(28, -28), (-38, -26), (-32, -18), (-22, -36), (-24, -32), (-22, -32), (-22, -38), (-22, -33)], 'c': [(-24, -34), (-24, -34), (-27, -32), (-24, -32), (-24, -34), (-22, -33), (-22, -33), (-22, -33)],
                 'd': [(6, -34), (38, -66), (5, -93), (-18, -90), (-22, -83), (-14, -75), (-12, -58), (-12, -55)], 'e': [(-15, -57), (36, -28)], 'f': [(-32, -30)] * 8},
        'south': {'b': [(-14, -22), (-36, -18), (-36, -16), (-26, -12), (-32, -35), (-32, -34), (-28, -17), (-24, -18)], 'c': [(-26, -22), (-34, -34), (-28, -22), (-24, -14), (-28, -20), (-34, -34), (-28, -20), (-22, -14)],
                  'd': [(-28, -54), (-10, -60), (8, -88), (12, -87), (-2, -85), (-14, -68), (-14, -57), (-22, -53)], 'e': [(-34, -50), (32, -4)], 'f': [(-32, -32)] * 8},
        'north': {'b': [(36, -36), (36, -32), (22, -30), (14, -32), (18, -32), (22, -20), (22, -28), (24, -20)], 'c': [(20, -36), (20, -40), (22, -38), (20, -31), (26, -24), (22, -26), (24, -22), (26, -18)],
                  'd': [(26, -62), (14, -98), (-4, -103), (-16, -98), (-18, -98), (-12, -84), (-4, -60), (14, -44)], 'e': [(16, -82), (-28, -16)], 'f': [(34, -28)] * 8}}      # tay phải theo từng khung của đoạn


def cho5(hh, ai_, t):      # chỗ một người (điểm màn so với tâm trận), góc đi
    a0, a1 = DI5[hh][ai_]; u = min(1, max(0, (t - T5['no'] - .03) / (T5['d'] - T5['no'] - .03))); u = u * u * (3 - 2 * u) * .45 + (1 - (1 - u) ** 1.7) * .55
    a = np.radians(a0 + (a1 - a0) * u); xa = np.hypot(*XA5[hh]) / {'east': RX5, 'south': RN5, 'north': RS5}[hh]
    r = 1 + (xa - 1) * (1 - u) ** 2 + (.16 * np.sin(np.pi * u) if a0 != a1 else 0); s = np.sin(a); return RX5 * r * np.cos(a), (RN5 if s < 0 else RS5) * r * s


def ng5(hh, ai_, t):      # khung người: (hướng, lật, đoạn, số khung trong đoạn, x, y so với tâm, cao điểm màn)
    x, y = cho5(hh, ai_, t); n = lambda h, d: moc(h)['#' + d]
    if t < T5['b']: d, u, (h, lat) = 'a', (t - T5['a']) / (T5['an'] - T5['a']), (hh, 0)
    elif t < T5['c']: d, u, (h, lat) = 'b', (t - T5['b']) / (T5['c'] - T5['b']), (hh, 0)
    elif t < T5['d']:
        x2, y2 = cho5(hh, ai_, t + .02); x1, y1 = cho5(hh, ai_, t - .02); vx, vy = x2 - x1, (y2 - y1) * 1.25; d, u = 'c', ((t - T5['c']) / .3) % 1
        h, lat = ('east', int(vx < 0)) if abs(vx) >= abs(vy) else ('south' if vy > 0 else 'north', 0)
        if abs(vx) + abs(vy) < 1: h, lat = MAT5[ai_]
    else:
        h, lat = MAT5[ai_]; d = 'd' if t < T5['e'] else 'e' if t < T5['f'] else 'f' if t < T5['g'] else 'g'
        u = (t - T5[d]) / {'d': T5['e'] - T5['d'], 'e': T5['f'] - T5['e'], 'f': .34, 'g': .6}[d]
        if d == 'e' and t >= T5['nem']: u = max(u, 1.01 / n(h, 'e'))
        if d == 'e' and t < T5['nem']: u = 0
    k = min(n(h, d) - 1, max(0, int(u * n(h, d)))); z = 0.
    if T5['d'] + .06 < t < T5['dap']: v = (t - T5['d'] - .06) / (T5['dap'] - T5['d'] - .06); z = 62 * 4 * v * (1 - v)
    return h, lat, d, k, x, y, z


def tay5(hh, ai_, t):      # tay phải so với tâm trận (điểm màn), hoặc None
    h, lat, d, k, x, y, z = ng5(hh, ai_, t); L = TAY5[h].get(d)
    if not L: return None
    p = L[min(k, len(L) - 1)]; return x + (-2 if lat else 2) * p[0], y - z + 2 * p[1]


def phan_than(P, h, X, Y, t):
    hh = 'east' if h == 'dau' else h; RUNG[h] = 0; vat = []; T = T5; cx, cy = X + XA5[hh][0], Y + XA5[hh][1]; that = THAT5[hh]; AI = [that] + [a for a in 'WNSE' if a != that]
    Gi, Ra, Ve, Ta = [hu(n_, 'phan_than') for n_ in ('giao', 'ra', 'vet', 'tan')]; Ph = hu('phut', 'yen_an'); Sao = Image.open(K1 + 'phan_than/p_sao_0.png').convert('RGBA') if 'sao5' not in _m else _m['sao5']; _m['sao5'] = Sao
    zt = co(xoay()[int(t * 55) % 16], ZT); z0 = co(xoay()[0], ZT); hoat = lambda i: t < TAN5[i - 1] + .14 if i else True
    # bốn người + tàn ảnh
    for i, a in enumerate(AI):
        if i and (t < T['no'] or not hoat(i)): continue
        hg, lat, d, k, x, y, z = ng5(hh, a, t); f = B[hg][0]; im = f[0] if t < T['a'] else f[moc(hg)[d] + k]; mo = 1.
        if d == 'g' and t >= T['g'] + .66: im = f[-1]
        if lat: im = im.transpose(Image.FLIP_LEFT_RIGHT)
        fx = im.width - CH[0] if lat else CH[0]
        if i: v = t - TAN5[i - 1]; mo = min(1, (t - T['no']) / .06) * (1 - em(v / .14) if v > 0 else 1); im = dn_trang(im, .55 * (1 - em((t - T['no']) / .14)) + (.6 * em(v / .1) if v > 0 else 0))
        if mo < 1: im = bong_mo(im, mo)
        sx, sy = cx + x, cy + y; vat.append((sy, lambda im=im, sx=sx, sy=sy, z=z, fx=fx: day(P, im, sx, sy - z, 1, (fx, 0, fx, CH[1]))))
        if T['b'] + .06 < t < T['nem']:
            for q in (2, 1):
                h2, l2, d2, k2, x2, y2, zz = ng5(hh, a, t - .04 * q)
                if d2 == 'a' or abs(x2 - x) + abs(y2 - y) + abs(zz - z) < 10: continue
                g = bong1(B[h2][0][moc(h2)[d2] + k2], .4 - .15 * q); g = g.transpose(Image.FLIP_LEFT_RIGHT) if l2 else g; gx = g.width - CH[0] if l2 else CH[0]
                vat.append((cy + y2 - 1, lambda g=g, x2=x2, y2=y2, zz=zz, gx=gx: day(P, g, cx + x2, cy + y2 - zz, 1, (gx, 0, gx, CH[1]))))
    # tiêu: tung lên đầu, treo xoay, tách bốn, vào tay, chạy theo tay, ném vào giữa, bay tiếp sang tay người đối diện
    ox, oy = cho5(hh, that, 0); tren = (ox, oy - 205)
    if T['a'] <= t < T['no']:
        u = min(1, (t - T['a']) / .24); u = 1 - (1 - u) ** 2; p = (ox + {'east': 16, 'south': -30, 'north': 34}[hh] * (1 - u), oy - 30 + (tren[1] - oy + 30) * u); vat.append((9999, lambda: giua(P, zt, cx + p[0], cy + p[1])))
    zg = 44      # bốn tiêu gặp nhau ngang ngực bầy
    for i, a in enumerate(AI):
        if i and not hoat(i): continue
        if T['no'] <= t < T['no'] + .16:
            u = (t - T['no']) / .16; q = tay5(hh, a, T['no'] + .16); p = (tren[0] + (q[0] - tren[0]) * u, tren[1] + (q[1] - tren[1]) * u ** 1.5 - 30 * np.sin(np.pi * u)); vat.append((9999, lambda p=p: giua(P, zt, cx + p[0], cy + p[1])))
        elif T['no'] + .16 <= t < T['nem'] or T['bat'] <= t < T['g'] or i == 0 and t >= T['g'] and ng5(hh, a, t)[3] == 0:
            q = tay5(hh, a, min(t, T['g'] - .001)); hg = ng5(hh, a, t)[0]; b = z0 if i == 0 or t < TAN5[i - 1] else bong_mo(z0, max(0, 1 - (t - TAN5[i - 1]) / .14)); vat.append((cy + ng5(hh, a, t)[5] + .5, lambda q=q, b=b: giua(P, b, cx + q[0], cy + q[1])))
        elif T['nem'] <= t < T['bat']:
            p0 = tay5(hh, a, T['nem']); p1 = tay5(hh, DOI5[a], T['bat'])
            if t < T['gap']: u = (t - T['nem']) / (T['gap'] - T['nem']); s, e = p0, (0, -zg)
            else: u = (t - T['gap']) / (T['bat'] - T['gap']); s, e = (0, -zg), p1
            x, y = s[0] + (e[0] - s[0]) * u, s[1] + (e[1] - s[1]) * u - (0 if t < T['gap'] else 46 * 4 * u * (1 - u)); g_ = np.degrees(np.arctan2(e[1] - s[1], e[0] - s[0])); L = np.hypot(e[0] - s[0], e[1] - s[1]); dx, dy = (e[0] - s[0]) / L, (e[1] - s[1]) / L
            zv = .5 * (min(1, u / .35) if t < T['gap'] else 1 - em((u - .1) / .7))
            if zv > .08: v_ = xoay_ve(Ve[int(t * 40 + 3 * i) % len(Ve)], g_, zv); vat.append((9998, lambda v_=v_, x=x, y=y, dx=dx, dy=dy, zv=zv: giua(P, v_, cx + x - dx * 200 * zv, cy + y - dy * 200 * zv)))
            vat.append((9999, lambda x=x, y=y: giua(P, zt, cx + x, cy + y)))
    # khói lúc phân thân hiện, chớp lúc tiêu tách
    v = t - T['no'] + .02
    if Ph and 0 <= v < .4:
        for j, (dx, dy, z, tr) in enumerate(((-52, 6, .62, 0), (50, 8, .62, .03), (0, -26, .7, .02), (4, 18, .5, .05))):
            if v < tr: continue
            a = co(Ph[min(len(Ph) - 1, int((v - tr) * 24))], z); vat.append((cy + oy - 40, lambda a=a, dx=dx, dy=dy, v=v: giua(P, a, cx + ox + dx, cy + oy + dy - a.height * .55, .95 * (1 - em((v - .2) / .2)))))
    if 0 <= t - T['no'] < .08: a = co(Sao, .34); vat.append((9997, lambda a=a: giua(P, a, cx + tren[0], cy + tren[1])))
    # nút lửa bốn luồng
    v = t - T['gap']
    if Gi and v >= 0 and t < RA5 + .32:
        if t < RA5: TT_ = (2, 1, 0, 8, 7, 8, 0, 1, 0, 8, 7, 7, 8, 0, 1); a = Gi[TT_[min(len(TT_) - 1, int(v * 19))]]; mo = 1.
        else: a = Ra[1 + min(3, int((t - RA5) * 13))]; mo = 1 - em((t - RA5 - .12) / .2)
        lon = .35 + .65 * em(v / .1); lon *= 1 + .1 * np.sin(np.pi * min(1, v / .22)); r = xoay_ve(a, 45 + 34 * v, .86 * lon); r = r.resize((r.width, max(1, int(r.height * .74))), 0)
        vat.append((cy - 1.5, lambda r=r, mo=mo: giua(P, r, cx, cy - zg + 8, mo)))
    if 0 <= v < .09: b_ = xoay_ve(Sao, 20 * v / .09, .62 + 4 * v); b_ = b_.resize((b_.width, int(b_.height * .74)), 0); vat.append((9990, lambda: giua(P, b_, cx, cy - zg)))
    if 0 <= v < .16: RUNG[h] = 8 if v < .08 else 4
    # phân thân tan thành lửa cuộn
    for i, a in enumerate(AI[1:]):
        v = t - TAN5[i] + .02
        if 0 <= v < .42:
            x, y = cho5(hh, a, t); im = co(Ta[(8, 0, 1, 2, 3, 4, 5, 5, 4)[min(8, int(v * 21))]], .72, .72 * min(1, .4 + v / .1)); im = chan_mem(im); vat.append((cy + y + .8, lambda im=im, x=x, y=y, v=v: giua(P, im, cx + x, cy + y - im.height + 8 - 60 * max(0, v - .12), 1 - em((v - .16) / .24))))
    # quái / đối thủ
    TH = T['gap'] + .02
    if h == 'dau':
        x, y = cx + 170 * max(0, 1 - t / .5), cy; trai = True
        if t >= TH + .34: c, (fx, fy) = nguoi('nga', NGA_K[min(len(NGA_K) - 1, int((t - TH - .34) * 14))])
        elif t >= TH: c, (fx, fy) = nguoi('trung', 2 + int(t * 12) % 2); x += 3 * (int(t * 40) % 2) - 1
        elif t < T['no']: c, (fx, fy) = nguoi('chay', int(t * 12))
        else: c, (fx, fy) = nguoi('dung', int(t * 6)); trai = int((t - T['no']) / .13) % 2 == 0
        if trai: c = c.transpose(Image.FLIP_LEFT_RIGHT); fx = c.width - fx
        c = dn_trang(c, .5) if 0 <= t - TH < .05 else c; vat.append((y, lambda c=c, x=x, y=y, fx=fx, fy=fy: dan(P, c, x - 2 * fx, y - 2 * fy)))
    else:
        for j, (loai, qx, qy) in enumerate(QUAI5):
            v = t - TH; w = v - (.62, .4, .78, .5, .3)[j]; dx = 0; lat = {'east': True, 'south': j % 2 == 0, 'north': j % 2 == 1}[hh]      # mỗi con gục một lúc
            if w >= 0: c = quai(loai, 5 + min(4, int(w * 15)), True)
            elif v >= 0: c = quai(loai, (int(t * 25) % 2) if j % 2 else 2 + int(v * 12) % 3, True); dx = 2 * (int(t * 40) % 2) - 1      # cháy: con gồng run, con choáng
            elif t >= T['c']: c = quai(loai, int(t * 6 + j) % 3); lat = int((t - T['c']) / .14 + j * .6) % 2 == 0      # ngó trái ngó phải tìm người thật
            else: c = quai(loai, int(t * 6 + j) % 3)
            c = c.transpose(Image.FLIP_LEFT_RIGHT) if lat else c; c = dn_trang(c, .5) if 0 <= v < .05 else c
            vat.append((cy + qy, lambda c=c, qx=qx, qy=qy, dx=dx: dan(P, c, cx + qx - 96 + dx, cy + qy - 128)))
    for _, v in sorted(vat, key=lambda z: z[0]): v()


def chan_mem(a, n=16):      # chân cột lửa bo tròn và tan dần, không để mép phẳng
    b = np.array(a).astype(float); H_, W_ = b.shape[:2]; y, x = np.mgrid[:H_, :W_]; x0 = (np.nonzero(b[..., 3].sum(0))[0].mean() if b[..., 3].any() else W_ / 2)
    day_ = H_ - 1 - n * np.clip(((x - x0) / 24.) ** 2, 0, 1.4); b[..., 3] *= np.clip((day_ - y) / 7., 0, 1); return Image.fromarray(b.astype(np.uint8))


def bong_mo(a, mo): b = np.array(a).astype(float); b[..., 3] *= mo; return Image.fromarray(b.astype(np.uint8))


# n5. Khẩu Ký Triệu Hồi (user tả 21/12): tung tiêu, kết ấn liên tiếp, bóng Hỏa Hồ chín đuôi hiện sau lưng; tiêu rơi xuống xoay tít trên lòng bàn tay giơ cao,
#    cáo há mồm tụ cầu lửa cùng lúc; phóng: tiêu và cầu lửa bay chéo qua nhau, chém vào nhau, hợp thành quả cầu lửa phi tiêu (tiêu gốc xoay ở lõi), nghiền vào bầy rồi nổ; tiêu bật về tay.
T6 = {'a': .04, 'b': .28, 'ho': .40, 'c': .78, 'roi': 1.14, 'mo': .98, 'tu': 1.20, 'w': 1.88, 'd': 2.34, 'va': 2.77, 'bay': 2.89, 'den': 3.13, 'no': 3.57, 'f': 3.69, 'tay': 4.05, 'het': 4.6}; HT6 = 2.84; PH6 = T6['d'] - .14; HG6 = 1.16      # HT6: cáo bắt đầu tan; PH6: cáo gầm; HG6: cáo trồi lên xong
XA6 = {'east': (620, 0), 'south': (0, 272), 'north': (0, -410)}
LONG6 = {'east': (16, -110), 'south': (-22, -114), 'north': (28, -106)}; THA6 = {'east': (40, -29), 'south': (-18, -24), 'north': (48, -42)}      # tiêu trên lòng bàn tay, lúc rời tay
TAY6 = {'east': [(6, -109), (-8, -105), (-10, -106), (-22, -106), (-19, -104), (0, -104), (9, -103), (22, -88), (18, -42), (21, -40), (11, -36)],
        'south': [(-27, -110), (-36, -106), (30, -106), (20, -92), (-4, -86), (-26, -74), (-39, -51)],
        'north': [(12, -108), (-16, -104), (-28, -101), (-38, -95), (-44, -86), (-51, -62), (-47, -25), (-18, -8), (0, -6), (16, -5), (49, -18)]}      # tiêu theo bàn tay từng khung lúc xoay người (đoạn d), hết danh sách là khung thả
HO6 = {'east': ((-20, -262), 1.05, (50, -14), (17, 5)), 'south': ((0, -306), .9, (0, -11), (0, 1)), 'north': ((0, -104), .9, (0, -100), (0, -16))}; LAO6 = {'east': (92, -2), 'south': (0, 0), 'north': (0, 0)}      # cáo: tâm so với chân anh (điểm màn), cỡ, chỗ mồm trong hình, đẩy cầu ra khỏi mồm; LAO6: đầu lao tới lúc gầm, cầu lửa đi theo (điểm màn)
# Hỏa Vực Hồ (user chọn mẫu C 21/12): trồi lên từ lửa, quẫy đuôi trọn một vòng, gầm, chìm lại vào lửa. Khung ở gen_ai/ket_qua/hoa/ho_ly6 (tools/vfx_hoa_vuc_ho.py)
CAO6 = {'east': (('len_e_11', range(17)), ('giu2_e_22', range(1, 17)), ('gam_e_12', range(1, 17))), 'south': (('len_s_12', range(17)), ('giu_s_12', range(1, 17)), ('gam3_s_23', (1, 2, 3, 4, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16))),
        'north': (('len_n_11', range(17)), ('giu_n_12', range(1, 17)), ('gam2_n_22', range(1, 17)))}


def chan_lua(a):      # khung lửa bùng có đáy phẳng: bo đáy thành những lưỡi lửa cong
    b = np.array(a); d = b[..., 3] > 40; ys = np.where(d.any(1))[0]
    if len(ys) == 0: return a
    y1 = ys[-1]; xs = np.where(d[y1 - 2])[0]
    if len(xs) < 56: return a
    c, r = (xs[0] + xs[-1]) / 2, max(60, (xs[-1] - xs[0]) / 2); x = np.arange(b.shape[1]); han = y1 - 15 * np.clip(np.abs(x - c) / r, 0, 1.6) ** 2 - 7 * np.abs(np.sin((x - c) * .19)) - 3 * np.abs(np.sin((x - c) * .43 + 1))
    mo = np.clip((han[None] - np.arange(b.shape[0])[:, None]) / 3 + 1, 0, 1); b[..., 3] = (b[..., 3] * mo).astype(np.uint8); return Image.fromarray(b)


def cao6(h, t):      # khung Hỏa Vực Hồ lúc t, None = không có
    H = lambda n_: _m.setdefault(('cao6', n_), [chan_lua(x) for x in hu(n_, 'ho_ly6')]) if ('cao6', n_) not in _m else _m[('cao6', n_)]; len_, giu, gam = CAO6[h]; T = T6; lay = lambda b, u: H(b[0])[list(b[1])[min(len(b[1]) - 1, max(0, int(u * len(b[1]))))]]; tan = H('tan_e_12')
    if t < T['ho'] or t >= HT6 + .62: return None
    if t < T['ho'] + .18: return tan[16 - int((t - T['ho']) / .0226)]      # tàn lửa tụ lại thành ngọn lửa
    if t < HG6: return lay(len_, (t - T['ho'] - .18) / (HG6 - T['ho'] - .18))
    if t < PH6: return lay(giu, (t - HG6) / (PH6 - HG6))
    if t < HT6: return lay(gam, (t - PH6) / (HT6 - PH6))
    if t < HT6 + .38: return lay((len_[0], range(16, -1, -1)), (t - HT6) / .38)
    return tan[min(16, 9 + int((t - HT6 - .38) / .03))]


VA6 = {'east': (370, -140), 'south': (0, 96), 'north': (0, -318)}      # chỗ hai bên chém vào nhau, so với chân anh


def khung6(h, t):      # khung người (số trong lan30)
    M = moc(h); T = T6; n = lambda d: M['#' + d]
    if t < T['a']: return 0
    if t < T['b']: d, u = 'a', (t - T['a']) / (T['b'] - T['a'])
    elif t < T['c']: d, u = 'b', (t - T['b']) / (T['c'] - T['b'])
    elif t < T['c'] + .4: d, u = 'c', (t - T['c']) / .4
    elif t < T['w']: return M['g'] + int((t - T['c'] - .4) / .045) % 16
    elif t < T['d']: r = len(TAY6[h]); return M['d'] + min(r - 1, int((t - T['w']) / (T['d'] - T['w']) * r))
    elif t < T['f']: r = len(TAY6[h]) + int((t - T['d']) / .045); return M['d'] + r if r < n('d') else M['h'] + (r - n('d')) * 45 // 70 % 16
    elif t < T['tay']: d, u = 'f', (t - T['f']) / (T['tay'] - T['f'])
    else: return M['het']
    return M[d] + min(n(d) - 1, max(0, int(u * n(d))))


def tay6(h, X, Y, t):      # tiêu nằm trên tay lúc xoay người
    x, y = TAY6[h][khung6(h, t) - moc(h)['d']]; return X + 2 * x, Y + 2 * y


def cap6(h, t):      # chỗ tiêu và cầu lửa lúc phóng, so với chân anh. Ngang: chéo qua nhau một lần rồi chém vào nhau. Lên / xuống: vòng ra hai bên người rồi lao vào nhau
    T = T6; u = min(1, max(0, (t - T['d']) / (T['va'] - T['d']))); u = u ** 1.15; a = np.array(THA6[h], float) * 2; (hx, hy), z, (mx, my), (ex, ey) = HO6[h]; b = np.array([hx + 2 * z * mx + 2 * ex + LAO6[h][0], hy + 2 * z * my + 2 * ey + LAO6[h][1]]); M_ = np.array(VA6[h], float)
    if h == 'east': m = (a + b) / 2; k = np.cos(1.5 * np.pi * u) * (1 - .45 * u); return m + (M_ - m) * u + (a - b) / 2 * k, m + (M_ - m) * u - (a - b) / 2 * k
    ca, cb = {'south': ((-250, 60), (270, -90)), 'north': ((230, -240), (-210, -330))}[h]; q = lambda p, c: (1 - u) ** 2 * p + 2 * u * (1 - u) * np.array(c, float) + u * u * M_
    return q(a, ca), q(b, cb)


NHANH6 = 1.25      # user 21/12: 'mượt rồi nhưng nhanh hơn chút' -> cả chiêu nhanh 1,25 lần (giờ thật = giờ trong T6 / NHANH6)


def khau_ky(P, h, X, Y, t):
    t *= NHANH6
    hh = 'east' if h == 'dau' else h; RUNG[h] = 0; vat = []; T = T6; f = B[hh][0]; cx, cy = X + XA6[hh][0], Y + XA6[hh][1]; k = hh[0]
    H = lambda n_: hu(n_, 'ho_ly5'); Hop = _m.setdefault('hop6', Image.open(K1 + 'ho_ly5/p_hop_0.png').convert('RGBA')); Tu = _m.setdefault('tu6', Image.open(K1 + 'ho_ly5/p_tu_0.png').convert('RGBA')); Ve, Ph = hu('vet', 'phan_than'), hu('phut', 'yen_an')
    xo = lambda toc: co(xoay()[int(t * toc) % 16], ZT)
    im = f[khung6(hh, t)]; vat.append((Y, lambda: day(P, im, X, Y, 1, (CH[0], 0, CH[0], CH[1]))))
    # Hỏa Hồ
    (hx, hy), zh, (mx, my), (ex, ey) = HO6[hh]; nh = 0; con = cao6(hh, t)
    if con: mo = .95 * (1 - em((t - HT6 - .46) / .16)); cao_ = co(con, zh); vat.append((-900 if k != 'n' else Y - 1, lambda: giua(P, cao_, X + hx, Y + hy, mo)))
    # tiêu: tung lên, rơi xuống lòng bàn tay, xoay tít càng lúc càng nhanh, bay
    lx, ly = X + 2 * LONG6[hh][0], Y + 2 * LONG6[hh][1]; tren = (X + LONG6[hh][0], Y - (300 if hh == 'north' else 330))
    if T['a'] <= t < T['roi']:
        if t < T['b'] + .1: u = 1 - (1 - (t - T['a']) / (T['b'] + .1 - T['a'])) ** 2; p = (X + {'east': 16, 'south': -30, 'north': 34}[hh] * (1 - u) + LONG6[hh][0] * u, Y - 30 + (tren[1] - Y + 30) * u)
        elif t < T['roi'] - .16: p = (tren[0], tren[1] + 6 * np.sin(t * 9))
        else: u = (t - T['roi'] + .16) / .16; p = (tren[0] + (lx - tren[0]) * u, tren[1] + (ly - tren[1]) * u * u)
        vat.append((9999, lambda: giua(P, xo(50), *p)))
    elif T['roi'] <= t < T['d']:
        q = (lx, ly) if t < T['w'] else tay6(hh, X, Y, t); u = (t - T['roi']) / (T['w'] - T['roi']); lun = 10 * max(0, 1 - (t - T['roi']) / .1)
        if t < T['w']:
            r = xoay_ve(Tu, t * 700, .34 + .3 * em(u)); vat.append((Y + .3, lambda: giua(P, r, q[0], q[1] + lun, min(.9, u * 3))))      # lửa cuốn quanh tiêu
        vat.append((Y + .5, lambda: giua(P, xo(50 + 0 * u), q[0], q[1] + lun)))
    # cầu lửa trong mồm cáo
    lao = em((t - T['d'] + .04) / .04); qm = (X + hx + 2 * zh * mx + 2 * ex + LAO6[hh][0] * lao, Y + hy + 2 * zh * my + 2 * ey + LAO6[hh][1] * lao); Cau = H('cau')
    if T['tu'] <= t < T['d']:
        u = (t - T['tu']) / (T['d'] - T['tu']); zc = .14 + .32 * u ** .8 + .03 * np.sin(t * 40); cq = co(Cau[int(t * 24) % 8], zc); lop = -899 if k != 'n' else Y - 2
        for j in range(2):      # tia lửa từ ngoài cuốn vào cầu
            w = (t * 2.6 + j / 2) % 1; r2 = xoay_ve(Tu, t * 500 + 120 * j, (zc + .5) * (1 - w) + .15); vat.append((lop - .1, lambda r2=r2, w=w: giua(P, r2, qm[0], qm[1] + nh, .75 * np.sin(np.pi * w))))
        vat.append((lop + (.1 if k != 'n' else -.05), lambda: giua(P, cq, qm[0], qm[1] + nh)))
    # phóng: hai bên chéo nhau
    if T['d'] <= t < T['va']:
        a, b = cap6(hh, t); a2, b2 = cap6(hh, t + .015)
        for (p, p2, z, la) in ((b, b2, .8, 0), (a, a2, .56, 1)):
            g = np.degrees(np.arctan2(p2[1] - p[1], p2[0] - p[0])); n = np.hypot(*(p2 - p)) + 1e-6; e = (p2 - p) / n; zv = z * min(1, (t - T['d']) / .2 + .15); w_ = xoay_ve(Ve[int(t * 40 + 3 * la) % len(Ve)], g, zv)
            vat.append((9990 + la, lambda w_=w_, p=p, e=e, zv=zv: giua(P, w_, X + p[0] - e[0] * 200 * zv, Y + p[1] - e[1] * 200 * zv)))
            if la: vat.append((9995, lambda p=p: giua(P, xo(55), X + p[0], Y + p[1])))
            else: c2 = co(Cau[int(t * 24) % 8], .46 + .2 * min(1, (t - T['d']) / .2)); vat.append((9992, lambda p=p, c2=c2: giua(P, c2, X + p[0], Y + p[1])))
        v = t - T['d'] - (T['va'] - T['d']) * (1 / 3) ** (1 / 1.15)
        if hh == 'east' and 0 <= v < .1: z_ = xoay_ve(H('va')[min(3, int(v * 40))], 20, .42); vat.append((9998, lambda: giua(P, z_, X + (a[0] + b[0]) / 2, Y + (a[1] + b[1]) / 2)))      # lướt chém qua nhau lần đầu
    # chém vào nhau, hợp nhất, bay, nghiền
    v = t - T['va']; vx, vy = X + VA6[hh][0], Y + VA6[hh][1]; tx, ty = cx, cy - 56
    if 0 <= v and t < T['no']:
        if t < T['bay']: p = (vx, vy)
        elif t < T['den']: u = (t - T['bay']) / (T['den'] - T['bay']); u = u * u * (3 - 2 * u); p = (vx + (tx - vx) * u, vy + (ty - vy) * u)
        else: p = (tx + 3 * np.sin(t * 90), ty + 2 * np.cos(t * 70))
        z = .3 + .36 * em(v / .16) + (.1 * em((t - T['den']) / (T['no'] - T['den'])) if t >= T['den'] else 0); r = xoay_ve(Hop, t * 900, z)
        if t >= T['den'] - .02: r = r.resize((r.width, int(r.height * .86)), 0); RUNG[h] = 3
        vat.append((9980, lambda: giua(P, r, *p))); vat.append((9985, lambda: giua(P, xo(60), *p)))
    if 0 <= v < .15: z2 = xoay_ve(H('va')[min(3, int(v * 27))], 0 if hh == 'east' else 45, (.62 if hh == 'east' else .46) + (.5 if hh == 'east' else .3) * em(v / .1)); vat.append((9997, lambda: giua(P, z2, vx, vy, 1 - em((v - .09) / .06)))); RUNG[h] = 7
    # nổ
    v = t - T['no']
    if 0 <= v < .52:
        if v < .1: a_ = H('no')[(6, 7, 8)[min(2, int(v * 30))]]; z = .8 + 3.5 * v; mo_ = 1.
        else: a_ = H('tan_no')[1 + min(4, int((v - .1) * 13))]; z = 1.15 + .25 * (v - .1); mo_ = 1 - em((v - .28) / .22)
        a3 = co(a_, z); a3 = a3.resize((a3.width, int(a3.height * .8)), 0); vat.append((9970, lambda: giua(P, a3, tx, ty + 6, mo_))); RUNG[h] = 10 if v < .1 else 5 if v < .24 else 0
    # tiêu bật về tay
    if T['no'] <= t < T['tay']:
        bx, by = tam_tieu(f[-1]); u = max(0, (t - T['no'] - .08) / (T['tay'] - T['no'] - .08)); u = u * (2 - u) if u else 0; x9, y9 = tx + (X + bx - tx) * u, ty + (Y + by - ty) * u - {'east': 120, 'south': 0, 'north': 0}[hh] * 4 * u * (1 - u); x9 += {'east': 0, 'south': -110, 'north': 110}[hh] * 4 * u * (1 - u) * .6
        vat.append((9999, lambda: giua(P, xo(50), x9, y9)))
    # quái / đối thủ
    TD, TN = T['den'] - .04, T['no'] + .03
    if h == 'dau':
        x, y = cx + 150 * max(0, 1 - t / .5), cy; trai = True
        if t >= TN: c, (fx, fy) = nguoi('nga', NGA_K[min(len(NGA_K) - 1, int((t - TN) * 14))]); x += 60 * em((t - TN) / .3)
        elif t >= TD: c, (fx, fy) = nguoi('trung', 2 + int(t * 12) % 2); x += 3 * (int(t * 40) % 2) - 1
        elif t < .5: c, (fx, fy) = nguoi('chay', int(t * 12))
        else: c, (fx, fy) = nguoi('dung', int(t * 6))
        c = c.transpose(Image.FLIP_LEFT_RIGHT); fx = c.width - fx; c = dn_trang(c, .5) if 0 <= t - TD < .05 or 0 <= t - TN < .05 else c; vat.append((y, lambda: dan(P, c, x - 2 * fx, y - 2 * fy)))
    else:
        for j, (loai, qx, qy) in enumerate(QUAI5):
            v = t - TD; w = t - TN - (.0, .03, .05, .02, .08)[j]; lat = {'east': True, 'south': j % 2 == 0, 'north': j % 2 == 1}[hh]; dx = dy = 0
            if w >= 0: c = quai(loai, 5 + min(4, int(w * 13)), True); r_ = np.hypot(qx, qy); dx, dy = qx / r_ * 58 * em(w / .3), qy / r_ * 34 * em(w / .3)      # trượt lê trên đất ra ngoài rồi nằm
            elif v >= 0: c = quai(loai, (int(t * 25) % 2) if j % 2 else 2 + int(v * 12) % 3, True); dx = 2 * (int(t * 40) % 2) - 1
            else: c = quai(loai, int(t * 6 + j) % 3)
            c = c.transpose(Image.FLIP_LEFT_RIGHT) if lat else c; c = dn_trang(c, .5) if 0 <= v < .05 or 0 <= w < .05 else c
            vat.append((cy + qy, lambda c=c, qx=qx, qy=qy, dx=dx, dy=dy: dan(P, c, cx + qx - 96 + dx, cy + qy - 128 + dy)))
    for _, v_ in sorted(vat, key=lambda z: z[0]): v_()


CHIEU = {'1': ('kn1_doi_da', 'Dội Đá', doi_da), '2': ('kn2_ghim_bong', 'Ghim Bóng', ghim_bong), '3': ('kn3_thang_tieu', 'Thằng Tiêu', thang_tieu), 'n1': ('kn1_lien_tram', 'Ảnh Bộ Liên Trảm', lien_tram), 'n2': ('kn2_yen_an', 'Yên Ẩn', yen_an), 'n3': ('kn3_tam_ba', 'Tam Ba Hỏa Ấn', tam_ba), 'n4': ('kn4_phan_than', 'Phân Thân', phan_than), 'n5': ('kn5_ho_ly', 'Khẩu Ký Triệu Hồi', khau_ky), 'nhoadon': ('kn3_hoa_don', 'Hỏa Độn', hoa_don)}
KH = {'1': ([('east', 720, 170, 300, 'ngang'), ('south', 500, 250, 230, 'xuống'), ('north', 500, 250, 540, 'lên'), ('dau', 560, 150, 330, 'đấu 1 người')], 580),
      '2': ([('east', 720, 150, 300, 'ngang'), ('south', 500, 250, 150, 'xuống'), ('north', 500, 250, 560, 'lên'), ('dau', 560, 150, 330, 'đấu 1 người')], 580),
      '3': ([('east', 720, 130, 300, 'ngang'), ('south', 500, 250, 130, 'xuống'), ('north', 500, 250, 570, 'lên'), ('dau', 560, 130, 330, 'đấu 1 người')], 580),
      'n1': ([('east', 700, 90, 420, 'ngang'), ('south', 460, 230, 90, 'xuống'), ('north', 460, 230, 640, 'lên'), ('dau', 560, 100, 420, 'đấu 1 người')], 680),
      'n2': ([('east', 720, 130, 360, 'ngang'), ('south', 440, 220, 190, 'xuống'), ('north', 440, 220, 470, 'lên'), ('dau', 540, 130, 360, 'đấu 1 người')], 600),
      'n3': ([('east', 1040, 120, 600, 'ngang'), ('south', 520, 260, 190, 'xuống'), ('north', 520, 260, 790, 'lên'), ('dau', 960, 120, 600, 'đấu 1 người')], 820),
      'n4': ([('east', 820, 105, 460, 'ngang'), ('south', 730, 365, 285, 'xuống'), ('north', 730, 365, 715, 'lên'), ('dau', 820, 105, 460, 'đấu 1 người')], 780),
      'n5': ([('east', 1210, 325, 620, 'ngang'), ('south', 640, 320, 560, 'xuống'), ('north', 640, 320, 790, 'lên'), ('dau', 1210, 325, 620, 'đấu 1 người')], 1010),
      'nhoadon': ([('east', 1000, 150, 700, 'ngang'), ('south', 520, 260, 360, 'xuống'), ('north', 520, 260, 900, 'lên'), ('dau', 820, 150, 700, 'đấu 1 người')], 960)}


def nhip(h):      # giờ mỗi khung; đoạn chờ (d) kéo dài cho khớp lúc tiêu bay về tay
    M = moc(h); n = M['het'] + 1; g = [.05] * n; g[0] = .06
    if DON[0] == 'kn2_ghim_bong':      # Ghim Bóng: giơ nhanh, ném rất nhanh, giữ 1,3 giây, giật dứt khoát
        for d, z in (('a', .04), ('b', .035), ('c', .05), ('d', .055), ('e', .045), ('f', .045), ('g', .065)):
            for i in range(M[d], M[d] + len(dict((x[0], x[2]) for x in BO_[DON[0]][h])[d])): g[i] = z
        g[-1] = .3; return g
    if DON[0] == 'kn3_hoa_don':      # Hỏa Độn: mỗi đoạn một giờ cố định cho mọi hướng (cầu lửa, tiêu bay theo giờ chung)
        for d, z in DUR3.items(): r = z / M['#' + d]; [g.__setitem__(i, r) for i in range(M[d], M[d] + M['#' + d])]
        g[-1] = .75; return g
    if DON[0] == 'kn3_tam_ba':
        for d, z in DUR4.items(): r = z / M['#' + d]; [g.__setitem__(i, r) for i in range(M[d], M[d] + M['#' + d])]
        n4 = M['#e'] - 4      # kết ấn nhanh rồi giữ thế
        for i in range(M['#e']): g[M['e'] + i] = .06 if i < 4 else (DUR4['e'] - .24) / n4
        g[-1] = .5; return g
    if DON[0] == 'kn4_phan_than': g = [.01] * n; g[-1] = T5['het'] - sum(g[:-1]); return g      # giờ thật ở T5
    if DON[0] == 'kn5_ho_ly': g = [.01] * n; g[-1] = T6['het'] / NHANH6 - sum(g[:-1]); return g      # giờ thật ở T6
    if DON[0] == 'kn2_yen_an':      # Yên Ẩn: giờ thật do lich2 quyết; ở đây chỉ kéo tổng cho bằng lịch dài nhất
        TONG = max(lich2(x)[1]['het'] for x in HUONG); g[-1] = max(.05, TONG - sum(g[:-1])); return g
    if DON[0] == 'kn1_lien_tram':      # Liên Trảm: lao rất nhanh, cắt, đá, lộn liền một hơi; đáp quỳ giữ lâu cho rãnh lửa chạy; về thủ chậm
        for d, z in (('a', .035), ('b', .04), ('c', .045), ('d', .045), ('e', .05), ('f', .06)):
            for i in range(M[d], M[d] + M['#' + d]): g[i] = z
        g[-1] = .3; return g
    if DON[0] == 'kn3_thang_tieu':      # Thằng Tiêu: đá, bắn nhanh; quất số tám liền một hơi; về thủ chậm cho thấy cả bầy khuỵu
        for d, z in (('a', .04), ('b', .035), ('c', .045), ('d', .045), ('e', .04), ('f', .04), ('e2', .04), ('g', .05), ('h', .065)):
            for i in range(M[d], M[d] + M['#' + d]): g[i] = z
        if h == 'north':      # lên: đoạn c, e, f ít khung -> giữ lâu hơn cho bằng giờ hướng ngang
            for d in ('c', 'e', 'f', 'e2'): r = {'c': .3, 'e': .24, 'f': .24, 'e2': .24}[d] / M['#' + d]; [g.__setitem__(i, r) for i in range(M[d], M[d] + M['#' + d])]
        g[-1] = .3; return g
    for i in range(M['a'], M['b']): g[i] = .045
    for i in range(M['b'], M['c']): g[i] = .05
    for i in range(M['c'], M['d']): g[i] = .055
    for i in range(M['e'], M['f']): g[i] = .05
    for i in range(M['f'], M['g']): g[i] = .06
    for i in range(M['g'], M['het']): g[i] = .07
    g[-1] = .3; return g


def nap(so):
    don = CHIEU[so][0]; B.clear(); DON[0] = don
    for h in HUONG:
        f = doc(f'gen_ai/don_moi/hoa_tieu4_nam/{don}/lan30/{h}/*.png'); gg = nhip(h); assert len(gg) == len(f), (h, len(gg), len(f)); B[h] = (f, gg, [sum(gg[:i]) for i in range(len(gg))])
    for h, rg, X, Y, _ in (KH[so][0] if so == '1' else []):      # đoạn chờ: kéo cho tiêu về tay đúng khung bắt
        if h == 'dau': continue
        f, gg, s0 = B[h]; M = moc(h); _, _, _, tC = duong(h, X, Y); du = max(.03, (tC - s0[M['d']] - sum(gg[M['e']:M['e'] + BAT[h]])) / (M['e'] - M['d']))
        for i in range(M['d'], M['e']): gg[i] = du
        B[h] = (f, gg, [sum(gg[:i]) for i in range(len(gg))]); XUAT[h] = tC
    return int((max(sum(b[1]) for b in B.values()) + .1) / DT)


def khung(a):      # một khung GIF
    so, k = a; _, ten, ve = CHIEU[so]; O, cao = KH[so]
    if not B: nap(so)
    W = Image.new('RGBA', (sum(o[1] for o in O), cao), (64, 78, 60, 255)); ox = 0
    for h, rg, X, Y, chu in O:
        P = Image.new('RGBA', (rg, cao)); ve(P, h, X, Y, k * DT); r = RUNG.get(h, 0)
        if r: P = Image.fromarray(np.array(P)[np.clip(np.arange(cao) - round(r * .6 * (-1) ** (k // 3)), 0, cao - 1)][:, np.clip(np.arange(rg) - round(r * (-1) ** (k // 2)), 0, rg - 1)])
        W.alpha_composite(P, (ox, 0)); ImageDraw.Draw(W).text((ox + 12, 8), f'{ten} (phi tiêu nam), {chu}', font=F, fill='white'); ox += rg
    return W.convert('RGB')


def khung_q(a): return khung(a).quantize(230, dither=0)      # giảm màu luôn trong tiến trình phụ


def cham(vao, ra, k=3):      # bản chậm k lần: chỉ đổi thời lượng khung trong tệp, không mã hóa lại ảnh
    d = bytearray(open(vao, 'rb').read()); i = 13 + (3 * 2 ** ((d[10] & 7) + 1) if d[10] & 128 else 0)
    def bo(i):
        while d[i]: i += d[i] + 1
        return i + 1
    while d[i] != 0x3B:
        if d[i] == 0x21:
            if d[i + 1] == 0xF9: d[i + 4:i + 6] = (int.from_bytes(d[i + 4:i + 6], 'little') * k).to_bytes(2, 'little')
            i = bo(i + 2)
        else: i = bo(i + 11 + (3 * 2 ** ((d[i + 9] & 7) + 1) if d[i + 9] & 128 else 0))
    open(ra, 'wb').write(d)


if __name__ == '__main__':      # 1 (dựng GIF) | 1 soi 10,20,30 ảnh.png (chỉ dựng vài khung để soi)
    from concurrent.futures import ProcessPoolExecutor
    so = sys.argv[1]; n = nap(so); I = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else range(n); print(n, n * DT)
    with ProcessPoolExecutor(6) as ex: A = list(ex.map(khung if len(sys.argv) > 3 else khung_q, [(so, min(k, n - 1)) for k in I], chunksize=4))
    if len(sys.argv) > 3:
        r = 1200 / A[0].width; hh = round(A[0].height * r); V = Image.new('RGB', (2400, (len(I) + 1) // 2 * hh))
        for j, a in enumerate(A): V.paste(a.resize((1200, hh)), (j % 2 * 1200, j // 2 * hh))
        V.save(sys.argv[4])
    else:
        P = A
        t = f'gen_ai/tong_hop/tieu_nam_' + (f'ninja_chieu{so[1:]}' if so[0] == 'n' else f'chieu{so}')
        P[0].save(t + '.gif', save_all=True, append_images=P[1:], duration=20, loop=0); cham(t + '.gif', t + '_cham.gif')
