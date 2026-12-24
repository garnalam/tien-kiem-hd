"""Đưa 5 chiêu đao nam (Chu Dã, phím 1-5) vào game y như ảnh động đã duyệt (tools/gif_chieu_dao_nam.py), cùng cách làm với quạt nữ (tools/ghep_quat_nu.py).
Ra: chien_dau/kn_dn<n>_<k>.png (tấm hình), chien_dau/dao_nam_hu<n>.gd (bảng phát lại + mốc giờ MOC), dao_nam_hu3r.gd (đao trong tay lúc chạy bốc lửa), dao_nam_hu3w.gd (đất nứt của nhát ba), các tấm lẻ chien_dau/kn_dn_*.png, ui/hud/kn_dao_nam_<n>.png.
python tools/ghep_dao_nam.py [1,2,3,4,5]      (khung người: python tools/ghep_chieu.py hoa_dai_dao)
Không ghi quái và mọi thứ trên mình quái (chieu_dao_nam.gd tự làm theo quái thật).
Số thứ 6 của mỗi hình trong VE: > 0 nằm sát đất (tầng, cm); < 0 là nhãn: -(1 + a + 2b + 4c), a = bắt sáng như người, b = dính vào người (người rời chiêu thì tắt), c = neo ở chỗ người đi được (c - 1) / 10 - 10 m (0: theo người)."""
import sys, inspect, builtins, hashlib; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image
import gif_chieu_dao_nam as n, gif_chieu_truong_nam as g, gif_chieu_cung_nu as gw, ghep_con_nu as cn
from nhan_vat_kho import luu, khoi

DT = n.DT; NG, SA, C, CH = n.NG, n.SA, n.C, n.CH; MAT = cn.MAT; n.GAME = True
GHI = []; KEY = [None]; TAG = [{}]; NGUOI = [None]; HERO = set(); NEN = [None]; STT = [0]
n.QUAI1 = {'east': [], 'doc': []}; n.QUAI2 = {'east': [], 'doc': []}; n.QUAI3 = []; n.QUAI4 = []; n.QUAI5 = []; n.TRUNG5 = []


MO_IT = [.02]      # mờ hơn thế thì bỏ


def dan_ghi(W, im, x, y, mo=1.):
    if W is not NEN[0]: return
    STT[0] += 1
    if id(im) in HERO:
        if mo >= 1: NGUOI[0] = (x + CH[0] * 2, y + CH[1] * 2, KEY[0], STT[0])      # mờ hơn = bóng lướt: game tự để bóng
        return
    if mo > MO_IT[0]: GHI.append((im, x + im.width, y + im.height, mo, KEY[0], TAG[0], STT[0]))


def sorted_ghi(v, key=None, **k):
    if isinstance(v, list) and v and isinstance(v[0], tuple) and len(v[0]) == 2 and callable(v[0][1]):
        def boc(kk, q):
            c = q.__code__; ten = c.co_varnames[:c.co_argcount]; tag = dict(zip(ten[len(ten) - len(q.__defaults__ or ()):], q.__defaults__ or ()))
            def f(): KEY[0] = kk; TAG[0] = tag; q(); KEY[0] = None; TAG[0] = {}
            return f
        return [(kk, boc(kk, q)) for kk, q in builtins.sorted(v, key=key, **k)]
    return builtins.sorted(v, key=key, **k)


n.dan = g.dan = gw.dan = dan_ghi; n.sorted = sorted_ghi


def ma(tag):
    lit = bool(tag.get('lit', False)); than = 'lit' in tag; nd = tag.get('nd'); c = 0 if nd is None else int(round((float(nd) + 10) * 10)) + 1
    return -(1 + lit + 2 * than + 4 * max(0, c))


def xep_sau(ds, hk, hs, Y):      # chỗ đứng (số nguyên) của từng hình, giữ đúng thứ tự trước sau như ảnh động: ds theo thứ tự vẽ; hk chỗ đứng của người, hs thứ tự vẽ người (None: người ẩn)
    R = [int(round(kk - Y)) if kk > -5000 else None for im, cx, cy, mo, kk, tag, st in ds]; bb = [(cx - im.width, cy - im.height, cx + im.width, cy + im.height) for im, cx, cy, *_ in ds]; de = lambda a, b: a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]
    I = [i for i in range(len(ds)) if R[i] is not None]; HK = int(round(hk - Y)); truoc = [i for i in I if hs is not None and ds[i][6] < hs]; sau = [i for i in I if i not in truoc]
    for a, i in reversed(list(enumerate(truoc))): R[i] = min([R[i], HK - 2] + [R[j] - 1 for j in truoc[a + 1:] if de(bb[i], bb[j])])
    for a, i in enumerate(sau): R[i] = max([R[i]] + ([HK + 2] if hs is not None else []) + [R[j] + 1 for j in sau[:a] if de(bb[i], bb[j])])
    return R


def mot_nhip(X, Y, hk, nguoi, hs, loc=lambda tag: True, goc=None):
    ds = [e for e in GHI if loc(e[5])]; R = xep_sau(ds, hk, hs, Y); V = []; tang = 3; ox, oy = goc or (X, Y)
    for (im, cx, cy, mo, kk, tag, st), dk in zip(ds, R):
        if dk is None: v5 = tang; tang += 2; dk = cy - im.height - Y - 4      # nằm sát đất: đứng ở mép trên, shader kéo xuống mặt đất
        else: v5 = ma(tag)
        V.append((im, cx - ox, cy - oy, 1. if mo >= .95 else mo, dk - (oy - Y), v5))
    return dict(ve=V, nguoi=nguoi, rung=0, an=0)


def ghi(so):
    _, ten, ve = n.CHIEU[so]; m = n.nap(so); O, cao = n.KH[so]; R = {}; n._bay.clear(); n.XUAT['nut'] = False
    for h, rg, X, Y, _ in O:
        buoc = []; HERO.clear(); HERO.update(id(x) for x in n.B[h][0]); P = NEN[0] = Image.new('RGBA', (rg, cao)); hx, hy = n.HG[h]; cho = lambda d, l=0.: (X + d * NG, Y + l * SA) if hx else (X + l * NG, Y + hy * d * SA); s0 = n.B[h][2]
        for k in range(m):
            GHI.clear(); NGUOI[0] = None; STT[0] = 0; t = k * DT; ve(P, h, X, Y, t); an = 0
            if so == '5' and t >= n.T_NGOI: d = min(t, n.T_XUONG); fx, fy = cho(float(n.D5(d)), n.ben5(h, d)); hk, hs, an = fy, None, 1
            else:
                fx, fy, hk, hs = NGUOI[0]
                if so == '5': u = np.clip((t - s0[20]) / (n.T_NGOI - s0[20]), 0, 1); hk = Y if h == 'east' else cho(1.2 * u)[1]
            b = mot_nhip(X, Y, hk, (fx - X, fy - Y, hk - Y), hs, lambda tag: 'bo' not in tag); b.update(rung=n.RUNG.get(h, 0), an=an); buoc.append(b)
        R[h] = dict(buoc=buoc, don=[])
    return R


# đao trong nắm tay lúc chạy bốc lửa (8 khung): x, y nắm tay phải tính từ chân; chỗ cầm, góc mặt đất, góc ngẩng, mặt lưỡi như KD3
TAY_R = {'east': ([(-14, -20), (1, -19), (12, -22), (15, -23), (11, -20), (0, -19), (-17, -22), (-22, -23)], 48, 0, (-10, -8, -5, -4, -5, -8, -11, -12), 1),
         'south': ([(-23, -29), (-23, -24), (-24, -23), (-23, -29), (-23, -25), (-23, -23), (-23, -29), (-23, -24)], 48, 172, (-5, -2, 0, -5, -2, 0, -5, -2), -1),
         'north': ([(22, -25), (24, -27), (18, -27), (18, -25), (18, -28), (16, -31), (18, -28), (22, -22)], 48, 20, (-10, -8, -8, -10, -8, -6, -8, -12), 1)}
BAN_R = {'east': 11, 'south': 12, 'north': 12}; GIO_R = .06


def khung_chay(h): return g.doc(f'gen_ai/don_moi/hoa_dai_dao/kn3_dot_mau/doan/r/{h}_{BAN_R[h]}/*.png')[1:9]


def chay_lua():
    R = {}
    for h in n.HU:
        buoc = []; P = NEN[0] = Image.new('RGBA', (500, 400)); X, Y = 250, 260; Q, G_, az, EL, s_ = TAY_R[h]; HERO.clear()
        for k in range(int(round(8 * GIO_R / DT))):
            t = k * DT; i = int(t / GIO_R + 1e-6); GHI.clear(); STT[0] = 0; c = Q[i]; a, e = np.radians(az), np.radians(EL[i]); d = np.array([np.cos(e) * np.cos(a), np.cos(e) * np.sin(a), np.sin(e)]); D = n._chieu(d); dd = np.hypot(*D); p = np.array([-D[1], D[0]]) / dd; vat = []
            M = np.stack([D * n.ZD, p * n.ZD * .86 * s_], -1); b = n.dao_nong(); qx, qy = X + 2 * c[0] + 2 * D[0] * (112 - G_) * n.ZD, Y + 2 * c[1] + 2 * D[1] * (112 - G_) * n.ZD; e_ = D / dd * (1 if D[0] >= 0 else -1); v = n.hu('vien', 'dot_mau')[1 + k % 8 if len(n.hu('vien', 'dot_mau')) > 8 else k % 8]
            im, bx, by = n.nam(v, qx, qy, 0, 1, 1, (v.width / 2, 44), M=np.array([[e_[0] * .56, -e_[1] * .56], [e_[1] * .56, e_[0] * .56]])); vat.append((Y + 1, lambda im=im, bx=bx, by=by, lit=False: dan_ghi(P, im, bx, by, .95)))
            im, bx, by = n.nam(b, X + 2 * c[0], Y + 2 * c[1], 0, 1, 1, (G_, 29.5), M=M); vat.append((Y + 2, lambda im=im, bx=bx, by=by, lit=False: dan_ghi(P, im, bx, by)))
            for _, f in sorted_ghi(vat, key=lambda z: z[0]): f()
            buoc.append(mot_nhip(X, Y, Y, (0, 0, 0), 0))
        R[h] = dict(buoc=buoc, don=[])
    return R


def nut_dat():      # vết nứt cháy của nhát thứ ba: gốc = chân anh lúc nhát chạm đất
    n.nap('3'); n.XUAT['nut'] = True; R = {}
    for h, rg, X, Y, _ in n.KH['3'][0]:
        s0 = n.B[h][2]; HERO.clear(); HERO.update(id(x) for x in n.B[h][0]); P = NEN[0] = Image.new('RGBA', (rg, n.KH['3'][1])); hx, hy = n.HG[h]; gx, gy = (X + 2.7 * NG, Y) if hx else (X, Y + hy * 2.7 * SA); buoc = []
        a = [None] * 0
        for k in range(int(1.5 / DT)):
            GHI.clear(); STT[0] = 0; n.dot_mau(P, h, X, Y, s0[65] + .02 + k * DT); _, _, hk, hs = NGUOI[0]
            b = mot_nhip(X, Y, hk, (0, 0, 0), hs, lambda tag: 'mo_' in tag and ('z' in tag or 'xx' in tag), (gx, gy)); buoc.append(b)
        R[h] = dict(buoc=buoc, don=[])
    n.XUAT['nut'] = False; return R


# xếp tấm hình và viết bảng: chép mã của côn nữ, đổi tên tệp, thêm số thứ 6
for _f in (cn.xep, cn.viet):
    s = inspect.getsource(_f)
    for a, b in (('kn_conu', 'kn_dn'), ('con_nu_hu', 'dao_nam_hu'), ('ghep_con_nu.py', 'ghep_dao_nam.py'), ('côn nữ', 'đao nam'), ('g.CHIEU[so]', 'n.CHIEU[so[0]]'), ('for im, cx, cy, mo, dk in', 'for im, cx, cy, mo, dk, v5 in'), ('cx, cy, dk, mo))', 'cx, cy, dk, mo, v5))'),
                 ('for i, cx, cy, dk, mo in b["ve"] for x in (i, cx, cy, dk, mo * 100, 0)', 'for i, cx, cy, dk, mo, v5 in b["ve"] for x in (i, cx, cy, dk, mo * 100, v5)'), ('mờ (%), 0.', 'mờ (%), nhãn (xem đầu tệp tools/ghep_dao_nam.py).')): s = s.replace(a, b)
    exec(s, globals())


def bang(ten, khung, cot):      # các khung cùng cỡ ô, tâm ô giữ nguyên, cắt bớt viền trống đều hai bên
    fs = [x.convert('RGBA') for x in khung]; w, h = max(f.width for f in fs), max(f.height for f in fs); w += w % 2; h += h % 2; K = []
    for f in fs: a = np.array(f); a[..., 3] = np.where(a[..., 3] > 127, 255, 0); t = Image.new('RGBA', (w, h)); t.paste(Image.fromarray(a), ((w - f.width) // 2, (h - f.height) // 2)); K.append(t)
    b = [f.getbbox() for f in K if f.getbbox()]; x = max(0, min(min(q[0] for q in b), w - max(q[2] for q in b)) - 1); y = max(0, min(min(q[1] for q in b), h - max(q[3] for q in b)) - 1); K = [f.crop((x, y, w - x, h - y)) for f in K]
    w, h = K[0].size; T = Image.new('RGBA', (w * cot, h * -(-len(K) // cot)))
    for i, f in enumerate(K): T.paste(f, (i % cot * w, i // cot * h))
    luu(T, f'chien_dau/{ten}.png'); print(ten, 'ô', (w, h), 'cột', cot, 'hàng', -(-len(K) // cot), 'khung', len(K))


def rieng():
    H = n.hu; V = (0, 1, 1, 0, 5, 6, 7, 8, 8)
    def nhat(a): q = np.array(a); q[np.abs(q[..., :3].astype(int)[..., None, :] - np.array([[179, 108, 67], [195, 91, 58], [160, 121, 82]])).max(-1).min(-1) < 14] = 0; return Image.fromarray(q)
    bang('kn_dn_trung', H('trung', 'xich_lua')[1:9], 8); bang('kn_dn_no', [H('no', 'dot_mau')[k] for k in (0, 1, 1, 2, 5, 6, 7, 8)], 8)
    bang('kn_dn_nhat', [nhat(H('nhat', 'mua_dao')[k]) for k in (0, 1, 2, 5, 6, 7, 8)], 7); bang('kn_dn_chay', [H('chay', 'dot_mau')[k] for k in (0, 1, 8)], 3); bang('kn_dn_chan', H('chan', 'mua_dao')[:9], 5)


def bieu_tuong():
    H = n.hu; mat_ = g.doc('gen_ai/don_moi/hoa_dai_dao/kn3_dot_mau/lan30/south/*.png')[40].crop((62, 58, 114, 110)); ds = [n.dao_lua(2).rotate(38, expand=True, resample=Image.BICUBIC), H('nhat', 'mua_dao')[1], mat_, Image.open('gen_ai/ket_qua/hoa/rong_dep/c_dau.png').convert('RGBA').crop((90, 0, 180, 90)), n.ngua('east', 'z', 2)]
    for i, a in enumerate(ds):
        a = a.convert('RGBA'); a = a.crop(a.getbbox()); k = min(1, 37 / max(a.size)); a = a.resize((max(1, round(a.width * k)), max(1, round(a.height * k))), Image.LANCZOS); x = np.array(a); x[..., 3] = np.where(x[..., 3] > 100, 255, 0); a = Image.fromarray(x)
        c = Image.new('RGBA', (40, 40), (26, 32, 52, 255)); c.alpha_composite(a, ((40 - a.width) // 2, (40 - a.height) // 2)); c.save(f'ui/hud/kn_dao_nam_{i + 1}.png')


F3 = lambda v: '[' + ', '.join('%.3f' % x for x in v) + ']'


def moc(so, h):      # mốc giờ và số liệu riêng của chiêu
    s0 = n.B[h][2]; S = lambda k: s0[min(int(k), len(s0) - 1)] + (k - int(k)) * .04
    if so == '1': return [S(n.XO1), S(n.XO2), S(n.GIAT), S(n.DONG), S(n.GIU1)] + [float(n.XUAT['goc'](k * DT)) for k in range(int(S(n.DONG) / DT))]      # 5 mốc, rồi góc đao từng nhịp
    if so == '2': ts, PHI, *_ = n._bien(h, s0); td = S(n.M2['dung']) + .06; return [S(3), td, S(n.M2['ve'])] + [float(PHI[min(len(PHI) - 1, int(k * DT / .005))]) for k in range(int(td / DT) + 2)]
    if so == '3': return [S(15), S(17), S(50), S(56.4), S(65), S(65) + .02]
    if so == '5': return [n.T_NGUA, n.T_NGOI, n.T_GIAM, n.T_XUONG, n.MOC5['y']] + list(n.NHAT5)
    return [S(6), S(67)] + [S(k) for a in n.LUOT4 for k in a[:2]]


def duong_rong(h):      # chiêu 4: đầu ba con rồng ở đâu từng nhịp: (nhịp đầu, rồi x, y đất, cao điểm duyệt)
    O = {o[0]: o for o in n.KH['4'][0]}; _, _, X, Y, _ = O[h]; ve = []; NEN[0] = None; n.rong_thuc(Image.new('RGBA', (O[h][1], n.KH['4'][1])), h, X, Y, 1.5); dau_ = n.XUAT['dau_']
    for i, (V, La, v0, v1, song) in enumerate(n.XUAT['DS']):
        k0 = int(v0 / DT) + 1; q = [k0]
        for k in range(k0, int((v1 + song) / DT)): p = V[min(len(V) - 1, int(dau_(i, k * DT)))]; q += [round(2 * p[0] - X), round(2 * p[2] - Y), round(2 * (p[2] - p[1]))]
        ve.append(q)
    return ve


if __name__ == '__main__':
    if len(sys.argv) < 2 or "0" in sys.argv[1]: rieng(); bieu_tuong()
    for so in (sys.argv[1].split(',') if len(sys.argv) > 1 else '12345'):
        if so == '0': continue
        R = ghi(so); anh, k = xep(so, R); viet(so, R, anh, k)
        for j in range(k):
            if so == '5': khoi(Image.open(f'chien_dau/kn_dn5_{j}.png'), f'chien_dau/kn_dn5_{j}_khoi.png')
        with open(f'chien_dau/dao_nam_hu{so}.gd', 'a', encoding='utf8', newline='\n') as f:
            M = {}
            for h in n.HU:
                if so == '1': n.xich_lua(Image.new('RGBA', (8, 8)), h, 0, 0, .0)
                M[h] = moc(so, h)
            f.write('## MOC: mốc giờ (giây) và số liệu riêng của chiêu, xem moc() trong tools/ghep_dao_nam.py.\nconst MOC := {' + ', '.join(f'"{MAT[h]}": {F3(M[h])}' for h in n.HU) + '}\n')
            if so == '4': f.write('## RONG: đầu từng con rồng: nhịp đầu, rồi x, y trên đất, cao (điểm duyệt) mỗi nhịp.\nconst RONG := {' + ', '.join(f'"{MAT[h]}": {duong_rong(h)}' for h in n.HU) + '}\n')
        print(so, {h: (len(R[h]['buoc']), max(len(b['ve']) for b in R[h]['buoc'])) for h in R}, flush=True)
        if so == '3':
            for ten, ham in (('3r', chay_lua), ('3w', nut_dat)): R = ham(); anh, k = xep(ten, R); viet(ten, R, anh, k); print(ten, {h: [len(b['ve']) for b in R[h]['buoc']][:20] for h in R})
