"""Đưa 5 chiêu đao nữ (Đan Hà, phím 1-5) vào game y như ảnh động đã duyệt (tools/gif_chieu_dao_nu.py); máy ghi hình dùng chung với đao nam (tools/ghep_dao_nam.py).
Ra: chien_dau/kn_dnu<n>_<k>.png (tấm hình), chien_dau/dao_nu_hu<n>.gd (bảng phát lại + mốc giờ MOC), thêm: 2v lá cờ đứng (vòng lặp), 2t cờ tàn, 3h gục rồi tái sinh, j lưỡi lửa của đòn J lúc có cờ / có áo;
tấm lẻ chien_dau/kn_dnu_*.png; áo choàng kn_dnu_ao.png + chỗ cổ áo trên từng khung người dao_nu_ao.gd + tóc đè lên áo <tấm>_toc.png; ui/hud/kn_dao_nu_<n>.png.
python tools/ghep_dao_nu.py [1,2,3,4,5,r,a]      r: tấm lẻ + biểu tượng, a: áo choàng      (khung người: python tools/ghep_chieu.py hoa_dai_dao_nu)
Số thứ 6 của mỗi hình trong VE: như đầu tệp tools/ghep_dao_nam.py. Không ghi quái và mọi thứ trên mình quái."""
import sys, inspect, hashlib; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image
import ghep_dao_nam as gd, gif_chieu_dao_nu as n, ghep_con_nu as cn
from ghep_dao_nam import g, gw, mot_nhip, sorted_ghi, luu, F3, MAT, NG, SA, C, CH

DT = .03; n.GAME = True; GHI = gd.GHI; n.QUAI1 = {'east': [], 'doc': []}; n.QUAI2 = {'east': [], 'doc': [], 'bac': []}; n.QUAI3 = dict(n.QUAI2); n.QUAI4 = dict(n.QUAI1); n.QUAI5 = dict(n.QUAI1)
NAC = {'toi': [.98 - .065 * i for i in range(9)], 'nang': [1.42 - .1 * i for i in range(9)]}      # chín hình lồng nhau cho êm, không lộ bậc
_d = {}


def ng(cx, cy, cao): gd.STT[0] += 1; gd.NGUOI[0] = (cx, cy - cao, gd.KEY[0], gd.STT[0])


def dia(rx, ry, mau, mo, loai='nang'):      # bầu dục mờ dần ra rìa: chín hình lồng nhau, mỗi hình mờ một phần chín
    im = Image.new('RGBA', (1, 1)); im.dia = (round(rx), round(ry), mau, float(mo), loai); return im


def hinh_dia(rx, ry, mau, k):
    if (rx, ry, mau, k) not in _d: a, b = round(rx * k / 2), round(ry * k / 2); y, x = np.mgrid[-b:b, -a:a] + .5; o = np.zeros((2 * b, 2 * a, 4), np.uint8); o[np.hypot(x / a, y / b) < 1] = (*mau, 255); _d[(rx, ry, mau, k)] = Image.fromarray(o)
    return _d[(rx, ry, mau, k)]


def dan_ghi(W, im, x, y, mo=1.):
    if hasattr(im, 'dia'):
        rx, ry, mau, m, loai = im.dia
        for k in NAC[loai]: b = hinh_dia(rx, ry, mau, k); gd.dan_ghi(W, b, x + 1 - b.width, y + 1 - b.height, mo * m / 9)
    else: gd.dan_ghi(W, im, x, y, mo)


gd.MO_IT[0] = .006; n.XUAT.update(ng=ng, dia=dia); n.toi = lambda rx, ry, mo: dia(2 * rx, 2 * ry, (14, 10, 22), mo, 'toi'); g.dan = gw.dan = n.dan = dan_ghi; n.sorted = sorted_ghi


def ghi(so, t0, t1):      # ghi từ giây t0 tới t1 (hàm của mốc giờ S)
    _, ten, ve = n.CHIEU[so]; n.nap(so); n._m = {k: v for k, v in n._m.items() if not (isinstance(k, tuple) and k[0] == 'mui')}; O, cao = n.KH[so]; R = {}
    for h, rg, X, Y, _ in O:
        buoc = []; s0 = n.B[h][2]; P = gd.NEN[0] = Image.new('RGBA', (rg, cao)); hx, hy = n.HG[h]; a, b = t0(s0), t1(s0); dat = lambda nd: Y if hx else Y + hy * nd * SA
        for k in range(int(np.ceil((b - a) / DT - 1e-6))):
            GHI.clear(); gd.NGUOI[0] = None; gd.STT[0] = 0; n.XUAT['an'] = 0; ve(P, h, X, Y, a + k * DT); fx, fy, hk, hs = gd.NGUOI[0]
            for i, (im, cx, cy, mo, kk, tag, st) in enumerate(GHI):      # lớp trước cùng / sau cùng của ảnh động: đặt ở chỗ đứng thật gần đó
                if kk > 5000: kk = max(cy + im.height, hk) + 14
                elif -5000 < kk < -300: kk = min(dat(tag.get('nd', 0)), hk) - (75 if kk < -850 else 62)
                GHI[i] = (im, cx, cy, mo, kk, tag, st)
            q = mot_nhip(X, Y, hk, (fx - X, fy - Y, hk - Y), hs); q.update(rung=n.RUNG.get(h, 0), an=n.XUAT['an']); buoc.append(q)
        R[h] = dict(buoc=buoc, don=[])
    return R


def luoi_j():      # lưỡi lửa của hai nhát J lúc đứng trong vòng cờ hoặc khoác áo: 11 nhịp hất lên, 11 nhịp bổ xuống
    R = {}
    for h in n.HU:
        buoc = []; P = gd.NEN[0] = Image.new('RGBA', (700, 560)); X, Y = 350, 330
        for ten in ('len', 'bo'):
            for k in range(11):
                w = k * DT; GHI.clear(); gd.STT[0] = 0; q = 1 - (1 - min(1, (w + .02) / .08)) ** 1.8; tan = max(0, (w - .12) / .2); ox, oy, rx, ry, a0, a1 = n.CUNG[ten][h]; b = n.luoi_chem(P.size, (X + ox, Y + oy), rx * 1.08, ry * 1.08, a0 + (a1 - a0) * q, abs(a1 - a0) * q * (1 - .5 * tan), 1 if a1 > a0 else -1, .5, tan)
                lop = -.6 if h == 'north' else .6
                for _, f in sorted_ghi([(Y + lop, lambda b=x: dan_ghi(P, b, 0, 0)) for x in b], key=lambda z: z[0]): f()
                buoc.append(mot_nhip(X, Y, Y, (0, 0, 0), 99 if h == 'north' else 0))
        R[h] = dict(buoc=buoc, don=[])
    return R


# xếp tấm hình và viết bảng: chép mã của côn nữ, đổi tên tệp, thêm số thứ 6
for _f in (cn.xep, cn.viet):
    s = inspect.getsource(_f)
    for a, b in (('kn_conu', 'kn_dnu'), ('con_nu_hu', 'dao_nu_hu'), ('ghep_con_nu.py', 'ghep_dao_nu.py'), ('côn nữ', 'đao nữ'), ('g.CHIEU[so]', "n.CHIEU[so[0] if so[0] in '12345' else '1']"), ('for im, cx, cy, mo, dk in', 'for im, cx, cy, mo, dk, v5 in'), ('cx, cy, dk, mo))', 'cx, cy, dk, mo, v5))'),
                 ('for i, cx, cy, dk, mo in b["ve"] for x in (i, cx, cy, dk, mo * 100, 0)', 'for i, cx, cy, dk, mo, v5 in b["ve"] for x in (i, cx, cy, dk, mo * 100, v5)'), ('mờ (%), 0.', 'mờ (%), nhãn (xem đầu tệp tools/ghep_dao_nam.py).')): s = s.replace(a, b)
    exec(s, globals())


def moc(so, h):      # mốc giờ (giây)
    s0 = n.B[h][2]; S = lambda k: s0[M[k]]; M = getattr(n, 'M' + so[0])
    if so == '1': return [S('giu1') - .03, S('giu2') - .05, S('xoay'), s0[67], S('dung'), S('no'), S('no2'), S('hat2'), S('ve')]
    if so[0] == '2': return [S('ghim'), S('van'), S('quet1'), S('k1'), S('quet2'), S('k2'), S('nhac'), S('cam') + .05, S('rut'), S('xong') + .1, n.LAP2]
    if so == '3': return [S('xuong') + .07, S('danh')]
    if so == '3h': a = S('guc'); return [S('tro') + .26 - a, S('bay') - .42 - a, S('bay') - .12 - a, S('lo') + .12 - a, S('dap') - a, S('xong') - a]
    if so == '4':
        L = [S('l1'), S('l2'), S('l3'), S('l4')]; di = lambda v: .35 * n.em((v - S('bo')) / .12) + .3 * n.em((v - S('hat')) / .12) + .45 * n.em((v - S('xoay')) / .3) - 1.0 * n.em((v - S('gio2')) / .26) + .9 * n.em((v - S('chem')) / .13)
        return L + [di(L[0]) + .9, di(L[1]) + .9, di(L[2]) + .9, di(L[3]) + .7, S('gio') + .2]
    return [S('chem'), S('no')]


def viet_moc(ten, so):
    with open(f'chien_dau/dao_nu_hu{ten}.gd', 'a', encoding='utf8', newline='\n') as f: f.write('## MOC: mốc giờ (giây), xem moc() trong tools/ghep_dao_nu.py.\nconst MOC := {' + ', '.join(f'"{MAT[h]}": {F3(moc(so, h))}' for h in n.HU) + '}\n')


def lam(so):
    z = lambda s0: 0.; M2, M3 = n.M2, n.M3; TJ = lambda s0: s0[M2['xong']] + .1
    if so == '1': V = [('1', '1', z, lambda s0: s0[n.M1['ve']] + .5, 0)]
    elif so == '2': V = [('2', '2', z, TJ, 1e3), ('2v', '2', TJ, lambda s0: TJ(s0) + n.LAP2, 1e3), ('2t', '2', lambda s0: TJ(s0) + 2 * n.LAP2, lambda s0: TJ(s0) + 2 * n.LAP2 + .45, 2 * n.LAP2 + .3)]
    elif so == '3': V = [('3', '3', z, lambda s0: s0[M3['danh']], 0), ('3h', '3', lambda s0: s0[M3['guc']], lambda s0: s0[M3['xong']] + .5, 0)]
    elif so == '4': V = [('4', '4', z, lambda s0: s0[n.M4['xong']] + .6, 0)]
    elif so == '5': V = [('5', '5_ao', z, lambda s0: s0[n.M5['no']] + .84, 0)]
    for ten, k, a, b, giu in V: n.XUAT['giu'] = giu; R = ghi(k, a, b); A, c = xep(ten, R); viet(ten, R, A, c); viet_moc(ten, ten); print(ten, {h: (len(R[h]['buoc']), max(len(b['ve']) for b in R[h]['buoc'])) for h in R}, flush=True)
    if so == '1': R = luoi_j(); A, c = xep('j', R); viet('j', R, A, c)


def bang(ten, khung, cot):
    import builtins; luu_ = gd.luu; gd.bang(ten, khung, cot)


def rieng():
    H = lambda a, b: n.hu(a, b); P = Image.new('RGBA', (8, 8)); K = [.02, .06, .1, .14, .18, .22, .26, .3, .33]
    bang('kn_dnu_quat', H('quat', 'co_lua')[1:4], 3); bang('kn_dnu_hoa', [n.hoa('hoa_sat/p_nho_1_3.png', (64, 60), v + .05, .1, .36 + .05, 18) or P for v in K], 5); bang('kn_dnu_tia', [n.tia(v, 0, 1.) for v in (.02, .05, .08, .11, .14, .17)], 3)
    bang('kn_dnu_no', [n.vang(H('no', 'rang_do')[i]) for i in range(4)], 4); bang('kn_dnu_xe', H('xe', 'rang_do')[:10], 5)
    hb = []
    for a in H('hao', 'co_lua')[1:11]: b = np.array(a).astype(float); l = b[..., :3].min(-1); b[..., 1] = np.where(l > 200, 214, b[..., 1]); b[..., 2] = np.where(l > 200, 120, b[..., 2]); b[..., 3] = np.where(b[..., 3] > 90, 255, 0); hb.append(Image.fromarray(b.astype(np.uint8)))
    bang('kn_dnu_hao', hb, 5)


def bieu_tuong():
    ds = [n.anh('hoa_sat/p_nho_1_3.png'), n.hu('co', 'co_lua')[3], n.hu('trung', 'niet_ban')[6], n.hu('luoi', 'rang_do')[3], n.mat_troi()]
    for i, a in enumerate(ds):
        a = a.convert('RGBA'); a = a.crop(a.getbbox())
        if i == 4: W = Image.new('RGBA', (a.width, a.height)); W.paste(a); y = a.height // 2; b = np.array(a); b[y + 2:] = (b[y + 2:] * [.75, .55, .7, 1]).astype(np.uint8); b[y - 1:y + 2, :, :3] = (255, 250, 220); a = Image.fromarray(b)
        k = min(1, 37 / max(a.size)); a = a.resize((max(1, round(a.width * k)), max(1, round(a.height * k))), Image.LANCZOS); x = np.array(a); x[..., 3] = np.where(x[..., 3] > (150 if i == 0 else 90), 255, 0); a = Image.fromarray(x); c = Image.new('RGBA', (40, 40), (26, 32, 52, 255)); c.alpha_composite(a, ((40 - a.width) // 2, (40 - a.height) // 2)); c.save(f'ui/hud/kn_dao_nu_{i + 1}.png')


# ---------------------------------------------------------------- áo choàng: bám cổ áo trên mọi khung người của Đan Hà
O_AO = (170, 150); GIO_AO = (.16, .5, .95); SO_AO = 30


def ao_choang():      # tấm áo: mỗi hướng 3 hàng x ... ; khung = hướng * 102 + (mức gió * 30 + nhịp | 90 + cháy dần), cổ áo ở tâm ô; nhìn ngang quay trái
    K = []
    for h in n.HU:
        for gio in GIO_AO:
            for i in range(SO_AO): K.append(n.ao(h, i / 15, gio))
        for i in range(12): K.append(n.ao(h, i / 15, .2, 1., (i + .5) / 12))
    w, hh = O_AO; T = Image.new('RGBA', (w * 18, hh * 17))
    for i, (a, (ox, oy)) in enumerate(K):
        t = Image.new('RGBA', O_AO); t.paste(a, (round(w / 2 - ox), round(hh / 2 - oy))); assert (np.array(t)[..., 3] > 0).sum() == (np.array(a)[..., 3] > 0).sum(), ('áo bị cắt', i)
        if i < 102: t = t.transpose(Image.FLIP_LEFT_RIGHT)
        T.paste(t, (i % 18 * w, i // 18 * hh))
    luu(T, 'chien_dau/kn_dnu_ao.png'); print('áo', T.size, len(K))


def huong_hang(tam, r, c):
    if tam == 'di': return ('north', 'south', 'east')[r % 3]
    if tam == 'combo': return ('east', 'south', 'north')[r // 3 if r < 9 else r % 3 if r < 18 else 0 if r == 18 else min(2, c // 4)]
    return ('east', 'south', 'north')[r // tam]


def bo_vet(a):      # bỏ vệt chém quanh người: chỉ giữ vùng quanh mảng tóc lớn nhất
    from scipy.ndimage import label, binary_opening
    b = np.array(a); c = b.astype(int); r, g_, bl, al = [c[..., i] for i in range(4)]; m = (al > 200) & (r > 70) & (r < 200) & (g_ > 24) & (abs(g_ - bl) < 28) & ~((r > 150) & (g_ < 50)) & (r - g_ > 48); L, k = label(binary_opening(m, np.ones((2, 2))), np.ones((3, 3)))
    if not k: return a
    z = np.bincount(L.ravel())[1:]; H_, W_ = m.shape; yy, xx = np.mgrid[:H_, :W_]; diem = [z[i] / (1 + (np.abs(xx[L == i + 1].mean() - W_ / 2) / 40) ** 2) for i in range(k)]; C_ = L == int(np.argmax(diem)) + 1; x, y = np.median(xx[C_]), yy[C_].min()
    b[(np.abs(xx - x) > 34) | (yy < y - 5) | (yy > y + 75)] = 0; return Image.fromarray(b)


def co_ao():
    import re
    D = {}; kn = open('chien_dau/hoa_dai_dao_nu_kn.gd', encoding='utf8').read(); V = [('di', 'nhan_vat/hoa_dai_dao_nu_di_chuyen.png', 16, 9, 'di'), ('combo', 'chien_dau/hoa_dai_dao_nu_combo.png', 24, 20, 'combo')]
    for i, m in enumerate(re.findall(r'cot = (\d+), mot = (\d+)', kn)): V.append((f'kn{i + 1}', f'chien_dau/hoa_dai_dao_nu_kn{i + 1}.png', int(m[0]), 3 * int(m[1]), int(m[1])))
    for ten, p, cot, hang, kieu in V:
        T = Image.open(p).convert('RGBA'); w, hh = T.width // cot, T.height // hang; Q = []; TOC = Image.new('RGBA', T.size); co_bac = False
        for r in range(hang):
            L = []
            for c in range(cot):
                a = T.crop((c * w, r * hh, c * w + w, r * hh + hh)); h = huong_hang(kieu, r, c)
                if not a.getbbox(): L.append(None); continue
                if h == 'east': a = a.transpose(Image.FLIP_LEFT_RIGHT)      # hình trong game quay trái, hàm tìm cổ áo làm cho hình quay phải
                a = bo_vet(a); toc, q = n.co_vai(a, h); n._m[('giu', ten, r, c)] = a
                if h == 'north' and toc: TOC.paste(toc, (c * w, r * hh)); co_bac = True
                L.append(None if q is None else (w - 1 - q[0] if h == 'east' else q[0], q[1]))
            # khung nào tìm hụt hoặc nhảy chỗ bất thường thì lấy giữa hai khung bên cạnh
            co = [c for c in range(cot) if L[c] is not None]
            for c in range(cot):
                Q.append((c, L[c]))
            for c in range(cot):
                tr = [x for x in co if x < c]; s_ = [x for x in co if x > c]
                if L[c] is None and T.crop((c * w, r * hh, c * w + w, r * hh + hh)).getbbox() and co: x = (tr or s_)[-1 if tr else 0]; y = (s_ or tr)[0 if s_ else -1]; L[c] = ((L[x][0] + L[y][0]) / 2, (L[x][1] + L[y][1]) / 2)
            for c in range(1, cot - 1):
                if L[c] and L[c - 1] and L[c + 1]:
                    g_ = ((L[c - 1][0] + L[c + 1][0]) / 2, (L[c - 1][1] + L[c + 1][1]) / 2)
                    if np.hypot(L[c][0] - g_[0], L[c][1] - g_[1]) > 7 and np.hypot(L[c - 1][0] - L[c + 1][0], L[c - 1][1] - L[c + 1][1]) < 9: L[c] = g_
            Q = Q[:-cot] + [L[c] for c in range(cot)]
        D[ten] = [v for q in Q for v in ((round(q[0] - w / 2), round(q[1] - hh / 2)) if q else (0, 999))]
        if co_bac: luu(TOC, p[:-4] + '_toc.png')
        print(ten, (w, hh), 'hụt', sum(1 for q in Q if q is None))
    open('chien_dau/dao_nu_ao.gd', 'w', encoding='utf8', newline='\n').write('extends RefCounted\n## Do tools/ghep_dao_nu.py tự tạo: chỗ cổ áo trên từng khung người của Đan Hà (điểm ảnh, tính từ tâm ô, y xuống; y = 999: ô trống). Áo choàng Niết Bàn bám vào đó.\n\nconst CO := {' + ',\n\t'.join(f'"{k}": {v}' for k, v in D.items()) + '}\n')


if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    L = sys.argv[1].split(',') if len(sys.argv) > 1 else list('12345ra')
    if len(L) == 1:
        if L[0] == 'r': rieng(); bieu_tuong()
        elif L[0] == 'a': ao_choang(); co_ao()
        else: lam(L[0])
    else:      # mỗi chiêu một tiến trình
        import subprocess; P = [(x, subprocess.Popen([sys.executable, __file__, x])) for x in L]; print({x: p.wait() for x, p in P})
