"""Ảnh động các đòn đàn nữ nối liền (3 hướng) và nữ cạnh nam. Số đo theo máy quay thật (33 độ): 1 m ngang = 27,3 điểm ảnh, 1 m sâu = 14,8.
python tools/gif_dan_nu.py J | J_JJ   (tên = số đòn nối)"""
import sys, glob; sys.path.insert(0, 'tools')
from PIL import Image, ImageDraw, ImageFont
from don_ghep import gio, chan
F = ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf', 18); DT = .03; V = 17.; NG, SA = 54.5, 29.7; HU = ('east', 'south', 'north')
doc = lambda p: [Image.open(q).convert('RGBA') for q in sorted(glob.glob(p))]
H = 'gen_ai/ket_qua/tho/hoa_am/'; A_ = 'gen_ai/ket_qua/tho/am_nhan/'; HG = {'east': (1, 0), 'south': (0, 1), 'north': (0, -1)}
lay = lambda k, ks: [(L := doc(f'{H}{k}/*.png'))[i] for i in ks]
# hoa: nở (trước nhịp trúng), bay lặp, tan; tam = tâm hoa trong ảnh; bk = bán kính; nở ở chỗ 'no' rồi bay từ chỗ 'dau' (điểm ảnh tính từ chân); xa (m)
HOA = {'J': dict(no=lay('be_khep', (8, 5, 3)), bay=lay('be_bay', range(16)), tan=lay('be_tan', range(1, 12)), nhip=.02, tam=(62, 31), bk=18,
                 cho={'east': (26, -55), 'south': (18, -46), 'north': (25, -52)}, dau={'east': (38, -46), 'south': (20, -6), 'north': (30, -66)}, xa={'east': 6.6, 'south': 7., 'north': 7.}),
       'JJ': dict(no=lay('hoa_tan2', (4, 3, 2)), bay=lay('hoa_bay', range(16)), tan=lay('hoa_tan2', range(2, 12)), nhip=.03, tam=(95, 46), bk=25,
                  cho={'east': (60, -28), 'south': (0, 14), 'north': (0, -70)}, dau={'east': (66, -28), 'south': (0, 20), 'north': (0, -76)}, xa={'east': 6.8, 'south': 7.2, 'north': 7.2}),
       'JJJ': dict(no=lay('../buom_am/khep', (9, 7, 5)), bay=lay('../buom_am/bay3', range(16)), tan=lay('../buom_am/tan', range(3, 13)), nhip=.03, tam=(85, 56), bk=32,
                   cho={'east': (90, -71), 'south': (0, 12), 'north': (0, -114)}, dau={'east': (102, -70), 'south': (0, 24), 'north': (0, -118)}, xa={'east': 6.8, 'south': 7.6, 'north': 7.6}, ha={'east': 28, 'south': 0, 'north': 46})}   # ha: hạ thấp dần trong lúc bay
NU = [('J', 'j_phan_dan', (7, 7, 7)), ('JJ', 'jj_xoay_quy', (9, 8, 8)), ('JJJ', 'jjj_phi_thien', (8, 7, 7))]
NAM = [('J', 'j_quet_day', (7, 6, 6)), ('JJ', 'jj_dung_dan', (6, 7, 7)), ('JJJ', 'jjj_nhay_dap', (7, 7, 7))]
SN = {'J': (doc(A_ + 'nho_bay/*.png')[:16], doc(A_ + 'nho_tan/*.png')[1:], 18, (46, -30), 6.6), 'JJ': (doc(A_ + 'bay/*.png')[:16], doc(A_ + 'tan/*.png')[1:], 13, (46, -34), 6.8),
      'JJJ': (doc(A_ + 'loc_vang_bay/*.png'), doc(A_ + 'loc_vang_tan/*.png'), 18, (72, -30), 7.)}


def dan(W, im, x, y): im = im.resize((im.width * 2, im.height * 2), 0); t = Image.new('RGBA', W.size); t.paste(im, (round(x), round(y))); W.alpha_composite(t)


def hoa(W, ten, h, X, Y, u):
    """u: giây từ nhịp trúng. Dây đuôi kéo dài dần ra từ chỗ hoa nở."""
    d = HOA[ten]; tx, ty = d['dau'][h]; hx, hy = HG[h]; xa = d['xa'][h]; di = max(0, min(u * V, xa)); pt = di * (NG if hx else SA); T = d['tam']; ty += d.get('ha', {}).get(h, 0) * di / xa
    if u < 0:
        k = int((u + 3 * d['nhip']) // d['nhip'])
        if not 0 <= k < 3: return
        a = d['cho'][h]; r = (0, 0, .55)[k]; tx, ty = a[0] + (tx - a[0]) * r, a[1] + (ty - a[1]) * r
        im = d['no'][k].copy(); im.paste((0, 0, 0, 0), (0, 0, T[0] - d['bk'] - (18 if ten == 'JJ' else 0), im.height))
    elif u * V < xa:
        im = d['bay'][int(u * 24) % 16].copy(); s = T[0] - d['bk'] - pt / 2
        if s > 0: im.paste((0, 0, 0, 0), (0, 0, int(s), im.height))
    else:
        e = int((u - xa / V) * 24)
        if e >= len(d['tan']): return
        im = d['tan'][e]
    cx, cy = T; w, h_ = im.size
    if hy > 0: cx, cy = h_ - T[1], T[0]
    if hy < 0: cx, cy = T[1], w - T[0]
    im = im.rotate({0: 0, 1: -90, -1: 90}[hy], expand=True); dan(W, im, X + tx * 2 + hx * pt - cx * 2, Y + ty * 2 + hy * pt - cy * 2)


def luoi(W, ten, h, X, Y, u):      # sóng của nam, chỉ dùng hướng ngang để so
    B, T, trong, (x0, y0), xa = SN[ten]
    if u < 0: return
    pt = min(u * V, xa) * NG; ba = u * V < xa; e = int((u - xa / V) * 26)
    im = (T[3] if u < .03 and ten != 'JJJ' else T[1] if u < .06 and ten != 'JJJ' else B[int(u * 24) % 16]) if ba else T[e] if e < len(T) else None
    if im is None: return
    im = im.copy(); s = im.width - trong - pt / 2
    if ba and s > 0: im.paste((0, 0, 0, 0), (0, 0, int(s), im.height))
    dan(W, im, X + x0 * 2 + pt - im.width * 2 + trong * 2, Y + y0 * 2 - im.height)


def chuoi(nv, DON, i, so):
    """Dòng thời gian như trong game: đòn trước bị cắt ở khung trúng + 2, đòn sau vào từ khung 1."""
    h = HU[i]; tl = []; su = []; t = .15
    for n, (ten, don, tr) in enumerate(DON[:so]):
        f = doc(f'gen_ai/don_moi/{nv}/{don}/sach/{h}/*.png'); g = gio(len(f), tr[i]); c = chan(f[0])
        if n == 0: tl.append((t, f[0], c))
        for j in range(0 if n == 0 else 1, tr[i] + 3 if n < so - 1 else len(f)):
            if j == tr[i]: su.append((t, ten))
            t += g[j]; tl.append((t, f[j], c))
    return tl, su, t


def lam(ten, O, CH, soi):
    """O: [(chuỗi, hàm sóng, hướng, rộng, X, Y, chữ)]"""
    N = int((max(o[0][2] for o in O) + .45) / DT); A = []
    for k in range(N):
        W = Image.new('RGBA', (sum(o[3] for o in O), CH), (64, 78, 60, 255)); ox = 0; t = k * DT
        for (tl, su, _), song, h, rg, X, Y, chu in O:
            P = Image.new('RGBA', (rg, CH)); im, c = next(((a, b) for e, a, b in tl if t < e), tl[-1][1:])
            if h == 'north': [song(P, n, h, X, Y, t - t0) for t0, n in su]
            dan(P, im, X - c[0] * 2, Y - c[1] * 2)
            if h != 'north': [song(P, n, h, X, Y, t - t0) for t0, n in su]
            W.alpha_composite(P, (ox, 0)); ImageDraw.Draw(W).text((ox + 12, 8), chu, font=F, fill='white'); ox += rg
        A.append(W.convert('RGB'))
    P = [a.quantize(200, dither=0) for a in A]
    for e, ms in (('', 30), ('_cham', 90)): P[0].save(f'gen_ai/tong_hop/{ten}{e}.gif', save_all=True, append_images=P[1:], duration=ms, loop=0)
    w, h = A[0].size; r = 1000 / w; V_ = Image.new('RGB', (2000, (len(soi) + 1) // 2 * round(h * r)))
    for j, a in enumerate(soi): V_.paste(A[min(a, N - 1)].resize((1000, round(h * r))), (j % 2 * 1000, j // 2 * round(h * r)))
    V_.save(f'C:/Users/itadori-tran/AppData/Local/Temp/claude/s/sk/{ten}.png'); print(ten, N, A[0].size, [[round(x[0] / DT, 1) for x in o[0][1]] for o in O])


if __name__ == '__main__':
    ten = (sys.argv + ['J'])[1]; so = ten.count('_') + 1; chu = ten.replace('_', ', '); C = [chuoi('tho_dan_nu', NU, i, so) for i in range(3)]
    RG = 820 if so > 2 else 720
    soi = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else [16]
    lam('dan_nu_' + ten, [(C[0], hoa, 'east', RG, 130, 420, f'Đàn nữ {chu}, ngang'), (C[1], hoa, 'south', 340, 170, 250, f'Đàn nữ {chu}, xuống'), (C[2], hoa, 'north', 340, 160, 630, f'Đàn nữ {chu}, lên')], 670, soi)
    lam(f'dan_nu_{ten}_canh_nam', [(chuoi('tho_dan_nam', NAM, 0, so), luoi, 'east', RG, 130, 280, f'Nam: {chu}'), (C[0], hoa, 'east', RG, 130, 280, f'Nữ: {chu}')], 340, soi)
