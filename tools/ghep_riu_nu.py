"""Đưa 5 chiêu rìu nữ (Kiều Mãn, phím 1-5) vào game y như ảnh động đã duyệt: chạy lại đúng các hàm vẽ của ảnh động từng nhịp 0,03 giây (cảnh đánh quái), không vẽ map, người qua lại, bóng, thanh máu.
Mỗi nhịp tách thành vài lớp hiệu ứng theo thứ tự trước sau so với cô và bầy quái (mỗi lớp một hình), ghi thêm chân cô ở đâu, dáng cô, đường đi của từng con quái, lúc trúng đòn.
1 Múa Rìu (gif_chieu_riu_nu_bai) 2 Kim Ngưu Giáp (gif_chieu_riu_nu_giap, chỉ đoạn mặc giáp) 3 Lên Mây 4 Búng Rìu (gif_chieu_riu_nu_lai34) 5 Đèn Kéo Quân (gif_chieu_riu_nu_den)
Ra: chien_dau/kn_rnu<n>_<k>.png, riu_nu_hu<n>.gd, tho_riu_nu_kn<n>.png (+_khoi), tho_riu_nu_kn.gd, kn_rnu_bui.png (bụi năm màu chiêu 4), kn_rnu_hoi/huc.png (chiêu 2), ui/hud/kn_riu_nu_<n>.png
python tools/ghep_riu_nu.py 1|2|3|4|5 (chạy cùng lúc được), rồi n (khung người), b (tấm lẻ), i (biểu tượng). soi <chiêu> <hướng> <nhịp,..> ảnh: dán lại từ bảng đã ghi để so với ảnh động
Bảng VE: hình, tâm x, tâm y, chỗ đứng trên đất y, mờ (%), 0."""
import sys, os, re, json, shutil, hashlib, builtins; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image, ImageOps
from nhan_vat_kho import luu, khoi
import gif_chieu_riu_nam as rn
DT = .03; NG, SA, C = 54.5, 29.7, 45.7; MAT = {'east': 'trai', 'south': 'xuong', 'north': 'len'}; HU = ('east', 'south', 'north'); GN = 'gen_ai/don_moi/tho_riu_nu/'
TEN = {'1': 'Múa Rìu', '2': 'Kim Ngưu Giáp', '3': 'Lên Mây', '4': 'Búng Rìu', '5': 'Đèn Kéo Quân'}
O_, AX, AY = 320, 160, 240      # khung người chuẩn: ô 320, chân (160, 240)
P = None; CO = {}; DI = {}; GIU = []; KEY = [None]; SK = []; OFF = [0]; TOI = [0.]; NEN_KEY = [None]


class Vai(Image.Image):      # tấm vẽ: phủ cả màn một màu (tối trời, chớp) thì chỉ ghi số
    def alpha_composite(self, im, dest=(0, 0), source=(0, 0)):
        if im.size == self.size:
            e = im.getextrema()
            if all(a == b for a, b in e):
                if e[0][0] < 100: TOI[0] = max(TOI[0], e[3][0] / 255)
                return
        super().alpha_composite(im, dest, source)


def day_lop(tag=''):      # cất những gì vừa vẽ thành một lớp
    b = P.getbbox()
    if b is None: return
    b = (b[0] // 2 * 2, b[1] // 2 * 2, min(P.width, (b[2] + 1) // 2 * 2), min(P.height, (b[3] + 1) // 2 * 2)); c = P.crop(b); c.__class__ = Image.Image; a = c.resize((c.width // 2, c.height // 2), Image.BOX); P.paste((0, 0, 0, 0), (0, 0, P.width, P.height))
    SK.append(('ve', a, b[0], b[1] + OFF[0], tag, 100))
_dan = rn.dan
def dan_ghi(W, im, x, y, mo=1.):
    if W is not P: return _dan(W, im, x, y, mo)
    i = id(im)
    if i in CO: day_lop(); SK.append(('co', CO[i], round(x), round(y) + OFF[0], KEY[0]))
    elif i in DI:
        if DI[i]['j'] is not None: day_lop(); SK.append(('di', DI[i], round(x), round(y) + OFF[0], KEY[0]))
    else: _dan(W, im, 2 * round(x / 2), 2 * round(y / 2), mo)
def la_co(im, ten): CO[id(im)] = ten; GIU.append(im); return im
def la_di(im, **v): im = im.copy(); DI[id(im)] = v; GIU.append(im); return im
def xep_ghi(v, key=None, **k):
    v = builtins.sorted(v, key=key, **k)
    if v and isinstance(v[0], tuple) and len(v[0]) == 2 and callable(v[0][1]):
        def boc(d, f):
            def h(): KEY[0] = d; f(); KEY[0] = None
            return h
        return [(d, boc(d, f)) for d, f in v]
    return v
def thay(ten, cu, moi):      # thay một hàm ở mọi tệp ảnh động đang nạp
    n = 0
    for m in list(sys.modules.values()):
        if getattr(m, '__file__', None) and 'tools' in m.__file__ and m.__name__ != '__main__' and getattr(m, ten, None) is cu: setattr(m, ten, moi); n += 1
    assert n, ten
def boc_nhuom(f):
    def h(a, *x, **k):
        o = f(a, *x, **k); i = id(a)
        if i in CO: la_co(o, CO[i])
        if i in DI: DI[id(o)] = DI[i]; GIU.append(o)
        return o
    return h
khong = lambda *a, **k: None


def nap(so):      # trả hàm vẽ(hướng, giây), số nhịp, gốc chân cô, neo chân trong hình, đòn trúng, mốc giờ, rung
    global P
    if so in '12':
        import gif_chieu_riu_nu_bai as g, gif_chieu_riu_nu_giap as gg
        kn = g.khung_nguoi; thay('khung_nguoi', kn, lambda n, k: (lambda r: (la_co(r[0], (n, k)) if id(r[0]) not in CO else r[0], r[1]))(kn(n, k)))
        kd, da = rn._khung_dt, rn._dau
        thay('_khung_dt', kd, lambda *a: (lambda r: (la_di(r[0], j=0, pu=-1, ax=r[1][0], ay=r[1][1]), r[1]))(kd(*a))); thay('_dau', da, lambda don, k, hh: (lambda r: (la_di(r[0], j=0, pu=(2 + k % 3) if don == 'trung2' else max(5, min(9, k)), ax=r[1][0], ay=r[1][1]), r[1]))(da(don, k, hh)))
        thay('_bong', rn._bong, lambda c, k=.55: Image.new('RGBA', (2, 2))); gg.mau = khong; g.sorted = gg.sorted = xep_ghi; P = Image.new('RGBA', (1400, 1000)); X, Y = 420, 640
        th = lambda v, pa: float(rn._that_gio(v, pa))
        if so == '1': n = round((float(g.HET) - .25) / DT); D = [(th(v, g.PA) + .01, m, nn) for v, m, nn in zip(g.TS, (.55, .5, .55, .7, 1.9), (0, 0, 0, 0, 1))]; M = [th(g.TS[0], g.PA), th(g.TS[0], g.PA) + .1, th(g.TK, g.PA)]; ve = lambda h, t: (g.HH.__setitem__(0, h), g.mua(P, X, Y, t))
        else: n = round((th(gg.GAM, gg.PA2) + .72) / DT); D = []; M = [th(gg.NHAP, gg.PA2), th(gg.GAM, gg.PA2) - .04, th(gg.GAM, gg.PA2) - .04]; ve = lambda h, t: gg.giap(P, t, h, X, Y)
        dn = [(t + .03 * j, j, m, nn) for t, m, nn in D for j in range(4)]; return ve, n, (X, Y), (lambda h, b: g.CHAN[h]), builtins.sorted(dn), M, (lambda t: g.RUNG[0] * .5)
    import gif_chieu_riu_nu_lai34 as g34, gif_chieu_riu_nu_den as gd5; m3, pb, g3, g6, gc, pd = g34.m3, g34.pb, g34.g3, g34.g6, g34.gc, g34.pd; P = Image.new('RGBA', (1280, 720))
    t2 = m3.tach if so in '34' else pd.tach; cam = pd.cam
    def tach_ghi(b, k):
        r = t2(b, k)
        if id(r[0]) not in CO: la_co(r[0], (b, k))
        return r
    if so in '34': thay('tach', t2, tach_ghi)
    def cam_ghi(b, k):
        r = cam(b, k)
        if id(r) not in CO: la_co(r, (b, k))
        return r
    thay('cam', cam, cam_ghi)
    def quai_ghi(loai, k=0, pu=False): v = sys._getframe(1).f_locals; return la_di(_quai(loai, k, pu), j=v.get('j', v.get('i')), pu=k if pu else -1, ax=48, ay=65)
    _quai = m3.quai; thay('quai', _quai, quai_ghi); thay('mau_', pb.mau_, khong); thay('tan_bui', pb.tan_bui, khong); thay('bong_dat', m3.bong_dat, khong); g3.bong3 = khong; thay('bong6', g6.bong6, khong)
    for m in (g3, g6, gc, gd5): m.sorted = xep_ghi
    rung = lambda f: lambda t: abs(f(t)[0]) + abs(f(t)[1]); xa = lambda f: lambda *a: (day_lop(), f(*a), day_lop('xa'))
    GX, GY = m3.GX, m3.GY; neo = lambda h, b: {'east': (104, 208), 'south': (128, 184), 'north': (128, 216)}[h]
    if so == '3':
        cong = xa(m3.cong3); C1, C2, C3, DAP, DAT = m3.C1, m3.C2, m3.C3, m3.DAP, m3.DAT
        def ve(h, t): cong(P, t, C3 - .08, C3 + .24, DAT + .2, GX + 50 if h == 'east' else g3.XD, *([] if h == 'east' else [g3.DAYC[h]])); m3.pve3(P, t) if h == 'east' else g3.doc(P, t, h, True)
        goc = lambda h: (m3.XN(0) - 22, GY) if h == 'east' else (g3.XG, g3.YN[h](0)); D = [(q + .02 + .03 * j, j, v, n) for q, v, n in ((C1, .5, 0), (C2, .5, 0), (C3, .55, 0), (DAP, .8, 0), (DAT, 1.7, 1)) for j in range(3)]
        return ve, round((m3.T1 - .02) / DT), goc, neo, builtins.sorted(D), [C1 - .02, C1 + .12, DAT, C3 + .24, DAP], rung(m3.rung3)
    if so == '4':
        H, KG = pb.H5, pb.KENG; nut = xa(pb.troi5); thay('troi5', pb.troi5, nut)
        def ve(h, t):
            nut(P, t)
            if h == 'east': q = pb.dau_t(max(t, KG) if t > KG - .05 else t); gc.xoay5(P, t, q[0] - 8, q[1]); gc.tu(P, t, q[0] - 8, q[1], 1); pb.pve5(P, t); q = pb.dau_t(t); gc.tu(P, t, q[0] - 8, q[1], 0)
            else: q = g6.dau6(h, KG); gc.xoay5(P, t, *q); gc.tu(P, t, *q, 1); gc.doc2(P, t, h, True); gc.tu(P, t, *g6.dau6(h, t), 0)
        D = [(h + .03 * j + .01, j, v, n) for i, (h, v, n) in enumerate(zip(H, (.4, .4, .5, .6, 1.3), (0, 0, 0, 0, 1))) for j in range(4) if not (j > 2 and i < 3 or j == 2 and i == 0)]
        return ve, round((KG + 1.5) / DT), (lambda h: (pb.XN5(0) - 8, GY) if h == 'east' else g6.cho_nu(h, 0)), neo, builtins.sorted(D), [H[0] - .02, H[0] + .1, KG, H[4]], rung(pb.rung5)
    CAT, S1 = pd.CAT5, pd.S1
    def dich_ghi(_p, dy, f): day_lop(); OFF[0] = dy; f(P); day_lop('xa'); OFF[0] = 0
    gd5.dich = dich_ghi; an0 = pd.anh_den
    def anh_den_ghi(_p, t):      # sân tối: ghi số; vòng sáng hổ phách trên gạch: một hình duy nhất, đổi độ mờ
        m = pd.tron(t, S1 + .05, S1 + .5) * (1 - pd.tron(t, CAT + .1, CAT + .8))
        if m < .04: return
        if 'vong' not in VONG: an0(Image.new('RGBA', (1280, 720)), S1 + .6); va = pd._k['ad'][1]; a = Image.fromarray(np.dstack([np.full((720, 1280), 255), np.full((720, 1280), 178), np.full((720, 1280), 62), 255 * .4 * va]).astype('uint8')); VONG['b'] = b = [v // 2 * 2 for v in a.getchannel('A').point(lambda v: 255 if v > 5 else 0).getbbox()]; c = a.crop(b); VONG['vong'] = c.resize((c.width // 2, c.height // 2), Image.BOX)
        TOI[0] = max(TOI[0], .34 * m); day_lop(); SK.append(('ve', VONG['vong'], VONG['b'][0], VONG['b'][1] + OFF[0], 'dat', round(100 * m / 5) * 5))
    VONG = {}; thay('anh_den', an0, anh_den_ghi); thay('den', pd.den, xa(pd.den)); bai = pd.bai5
    def ve(h, u): t = bai(u); pd.pve5(P, t) if h == 'east' else gd5.pved(P, t, h)
    def neo5(h, b): a = neo(h, b); return a if h == 'east' else (a[0], a[1] - gd5.CHAN[b] / 2)
    D = [(c + .02, i, .75 if c in pd.CS5 else .9, 0) for c, i in pd.HQ5] + [(CAT + .05 + .025 * j, j, 3., 1) for j in range(4)]
    return ve, round(4.3 / DT), (lambda h: (pd.XN5(0) - 8, GY) if h == 'east' else (gd5.XCO, gd5.yco(h, 0))), neo5, builtins.sorted(D), [S1 - .06, S1 + .1, CAT, pd.DA5], rung(lambda u: pd.rung5(bai(u)))


def ghi_huong(v):
    global P
    so, h = v; ve, n, goc, neo, D, M, rung = nap(so); thay('dan', _dan, dan_ghi); thay('_nhuom', rn._nhuom, boc_nhuom(rn._nhuom)); P.__class__ = Vai; X0, Y0 = goc(h) if callable(goc) else goc; B, T, Q, CON = [], [], [], {}
    for i in range(n):
        SK.clear(); TOI[0] = 0.; KEY[0] = None; [DI.pop(k) for k in list(DI)]; giu_ = [a for a in GIU if id(a) in CO]; GIU[:] = giu_; P.paste((0, 0, 0, 0), (0, 0, P.width, P.height)); ve(h, i * DT); day_lop(); nd = lambda e: e[4] if e[4] is not None else Y0 if h == 'east' else e[3]      # ngang: mọi người đứng cùng một hàng đất
        co = [e for e in SK if e[0] == 'co']; assert len(co) == 1, (so, h, i, len(co)); e = co[0]; ax, ay = neo(h, e[1][0]); hk = nd(e) if h != 'east' or so == '1' or so == '2' else Y0; hk = Y0 if h == 'east' else hk; ten = e[1]
        if ten not in CON:
            a = next(x for x in GIU if CO.get(id(x)) == ten); o = Image.new('RGBA', (O_, O_)); o.paste(a, (AX - ax, round(AY - ay))); CON[ten] = (ten, o)
        T.append(ten); nguoi = (e[2] + 2 * ax - X0, e[3] + 2 * ay - Y0, hk - Y0); q = {}; V = []; cu = None; dat = [Y0 if h == 'east' else nd(x) for x in SK if x[0] != 've']; lo, hi = min(dat), max(dat)
        for s in SK:
            if s[0] == 'co': cu = hk
            elif s[0] == 'di': g = Y0 if h == 'east' else nd(s); q[s[1]['j']] = (s[2] + 2 * s[1]['ax'] - X0, g - Y0, g - (s[3] + 2 * s[1]['ay']), s[1]['pu']); cu = g
            else: V.append([s, lo - 74 if s[4] == 'xa' else None if s[4] == 'dat' else lo - 12 if cu is None else cu + 3])
        if SK[-1][0] == 've' and V[-1][1] is not None and V[-1][0][4] == '' and cu is not None: V[-1][1] = hi + 14
        B.append(dict(ve=[(s[1], s[2] + s[1].width - X0, s[3] + s[1].height - Y0, (s[3] + s[1].height - Y0) if d is None else d - Y0, s[5], 1 if s[4] == 'dat' else 0) for s, d in V], nguoi=nguoi, rung=min(10, rung(i * DT)), toi=TOI[0])); Q.append(q)
    J = builtins.sorted({j for q in Q for j in q}); R = []
    for j in J:      # đường đi từng con; con nào chưa hiện thì đứng ở chỗ sẽ hiện
        cu = next(q[j] for q in Q if j in q); d = []
        for q in Q: cu = q.get(j, cu); d.append((round(cu[0]), round(cu[1]), max(0, round(cu[2])) if abs(cu[2]) > 3 else 0, 0, cu[3]))
        R.append(d)
    if so == '1':      # ảnh động có một đối thủ: thêm ba vai đi kèm, lệch chỗ và trễ một nhịp
        L = {'east': [(0, 0), (30, 17), (28, -17), (62, 2)], 'south': [(0, 0), (44, 12), (-44, 12), (4, 32)], 'north': [(0, 0), (44, -12), (-44, -12), (4, -32)]}[h]; R = [[(p[0] + x, p[1] + y, *p[2:]) for p in [R[0][max(0, k - j)] for k in range(n)]] for j, (x, y) in enumerate(L)]
    print(so, h, 'nhịp', n, 'lớp nhiều nhất', max(len(b['ve']) for b in B), 'vai quái', len(R), flush=True); return dict(buoc=B, than=T, con=CON, duong=R, don=D if so != '2' else [], moc=M)


def xep(so, R):
    anh, ds = {}, []
    for h in HU:
        for b in R[h]['buoc']:
            V = []
            for im, cx, cy, dk, mo, dat in b['ve']:
                a = np.array(im); a[a[..., 3] < 6] = 0; im2 = Image.fromarray(a); bb = im2.getbbox()
                if not bb: continue
                c = im2.crop(bb); k = hashlib.md5(c.tobytes() + str(c.size).encode()).hexdigest()
                if k not in anh: anh[k] = len(ds); ds.append(c)
                V.append((anh[k], cx + bb[0] + bb[2] - im2.width, cy + bb[1] + bb[3] - im2.height, dk, mo, dat))
            b['ve'] = V
    cho = [None] * len(ds); W = 4096; x = y = hang = tam = 0; TAM = []
    for i in builtins.sorted(range(len(ds)), key=lambda i: (-ds[i].height, -ds[i].width)):
        w, hh = ds[i].size
        if x + w + 2 > W: x = 0; y += hang + 2; hang = 0
        if y + hh + 2 > 4096: TAM.append(y + hang); tam += 1; x = y = hang = 0
        cho[i] = (tam, x, y); x += w + 2; hang = max(hang, hh)
    TAM.append(y + hang)
    for t in range(len(TAM)):
        T = Image.new('RGBA', (max(cho[i][1] + ds[i].width for i in range(len(ds)) if cho[i][0] == t) + 2, TAM[t] + 2)); [T.paste(ds[i], cho[i][1:]) for i in range(len(ds)) if cho[i][0] == t]; luu(T, f'chien_dau/kn_rnu{so}_{t}.png')
    print(so, 'hình', len(ds), 'tấm', TAM, flush=True); return [(*cho[i], *ds[i].size) for i in range(len(ds))], len(TAM)


def viet(so, R, anh, nt):
    L = lambda a: ', '.join(str(int(round(v))) for v in a); F = lambda a: ', '.join('%.3f' % v for v in a); O = {k: {} for k in ('BUOC', 'VE', 'NGUOI', 'AN', 'RUNG', 'TOI', 'QUAI', 'DANH', 'MOC', 'CHAM')}
    for h in HU:
        r = R[h]; bs = r['buoc']; m = MAT[h]; s = np.r_[0, np.cumsum([len(b['ve']) for b in bs])]; O['BUOC'][m] = f'[{L(s)}]'; O['VE'][m] = f'[{L(x for b in bs for v in b["ve"] for x in v)}]'; O['NGUOI'][m] = f'[{L(x for b in bs for x in b["nguoi"])}]'; O['AN'][m] = f'[{L(0 for b in bs)}]'; O['RUNG'][m] = f'[{", ".join("%.1f" % b["rung"] for b in bs)}]'
        O['TOI'][m] = f'[{L(b["toi"] * 100 for b in bs)}]'; O['QUAI'][m] = '[' + ', '.join('[' + L(x for p in q for x in p) + ']' for q in r['duong']) + ']'; O['DANH'][m] = '[' + ', '.join(f'[{F(e)}]' for e in r['don']) + ']'; O['MOC'][m] = f'[{F(r["moc"])}]'; t0 = r['don'][0][0] if r['don'] else r['moc'][0]; s = v = 0
        for v, g in enumerate(r['gio']):
            if s + g > t0: break
            s += g
        O['CHAM'][m] = str(v)
    o = ['extends RefCounted', f'## Do tools/ghep_riu_nu.py tự tạo từ ảnh động duyệt chiêu {so} rìu nữ ({TEN[so]}). Điểm duyệt: x về phía trước (ngang) / sang phải (xuống, lên), y xuống màn hình; 1 m = {NG} ngang, {SA} sâu, {C} cao.',
         '## ANH: tấm, x, y, rộng, cao. VE: mỗi nhịp 0,03 giây từ BUOC[i] tới BUOC[i + 1], vẽ theo đúng thứ tự, mỗi lớp 6 số: hình, tâm x, tâm y, chỗ đứng trên đất y, mờ (%), nằm sát đất 0/1. NGUOI: chân người x, y, chỗ đứng y mỗi nhịp.',
         '## QUAI: mỗi vai quái một mảng, mỗi nhịp 5 số: x, chỗ đứng y, cao, góc, dáng (-1 thường, 0-9 trúng đòn). DANH: giây, vai, nhân sát thương, nặng. TOI: trời tối (%). MOC: vào thế, bắt đủ quái, đòn kết, ...', '', f'const SO_TAM := {nt}', f'const ANH := [{L(v for a in anh for v in a)}]']
    o += [f'const {k} := {{' + ', '.join(f'"{m}": {x}' for m, x in v.items()) + '}' for k, v in O.items()] + ['const DON := {"trai": [], "xuong": [], "len": []}      # chieu_riu_nu.gd tự đánh theo DANH']
    open(f'chien_dau/riu_nu_hu{so}.gd', 'w', encoding='utf8', newline='\n').write('\n'.join(o) + '\n')


def khung(so, R):      # dáng cô từng nhịp -> các khung liền
    gio = {}
    for h in HU:
        d = f'{GN}game_kn{so}/sach/{h}'; shutil.rmtree(d, ignore_errors=True); os.makedirs(d); L = []
        for a in R[h]['than']:
            if L and L[-1][0] == a: L[-1][1] += 1
            else: L.append([a, 1])
        L[-1][1] = min(L[-1][1], 7); [R[h]['con'][a][1].save(f'{d}/{i:03d}.png') for i, (a, c) in enumerate(L)]; gio[h] = R[h]['gio'] = [round(c * DT, 4) for a, c in L]
    json.dump(gio, open(f'{GN}game_kn{so}/gio.json', 'w'))


def nguoi():      # xếp tấm người 5 chiêu, cùng dạng với tools/ghep_chieu.py lam()
    D = []
    for so in '12345':
        gio = json.load(open(f'{GN}game_kn{so}/gio.json')); R = [[ImageOps.mirror(f) if h == 'east' else f for f in (Image.open(f'{GN}game_kn{so}/sach/{h}/{i:03d}.png').convert('RGBA') for i in range(len(gio[h])))] for h in HU]; cx = [O_ - 1 - AX, AX, AX]; bb = [(f.getbbox(), cx[r]) for r, fs in enumerate(R) for f in fs]
        nua = max(max(x - b[0], b[2] - x) for b, x in bb) + 2; tr = max(AY - b[1] for b, x in bb) + 2; du = max(b[3] - AY for b, x in bb) + 2; W, H = 2 * nua, tr + du; H += H % 2; cot = 10; mot = -(-max(map(len, R)) // cot); T = Image.new('RGBA', (W * cot, H * 3 * mot))
        for r, fs in enumerate(R):
            for i, f in enumerate(fs): T.paste(f.crop((cx[r] - nua, AY - tr, cx[r] - nua + W, AY - tr + H)), (i % cot * W, (r * mot + i // cot) * H))
        luu(T, f'chien_dau/tho_riu_nu_kn{so}.png'); khoi(T, f'chien_dau/tho_riu_nu_kn{so}_khoi.png'); print(so, 'ô', (W, H), 'chân', tr, 'tấm', T.size); D.append('\t{cot = %d, mot = %d, cao = %d, chan = %d, gio = {trai = %s, xuong = %s, len = %s}, lech = {trai = Vector2(0, 0), xuong = Vector2(0, 0), len = Vector2(0, 0)}},' % (cot, mot, H, tr, *[gio[h] for h in HU]))
    dau = open('chien_dau/tho_riu_kn.gd', encoding='utf8').read().split('\n\t{')[0]; open('chien_dau/tho_riu_nu_kn.gd', 'w', encoding='utf8', newline='\n').write(dau + '\n' + '\n'.join(D) + '\n]\n')



def bang_o(ten, fs, cot, day=False):      # xếp các khung cùng cỡ ô, giữ giữa ô (day: giữ đáy)
    w, h = max(f.width for f in fs), max(f.height for f in fs); w += w % 2; h += h % 2; T = Image.new('RGBA', (w * cot, h * -(-len(fs) // cot)))
    for i, f in enumerate(fs): T.paste(f, (i % cot * w + (w - f.width) // 2, i // cot * h + ((h - f.height) if day else (h - f.height) // 2)))
    luu(T, f'chien_dau/{ten}.png'); print(ten, 'ô', (w, h), 'cột', cot, 'hàng', -(-len(fs) // cot))


def le():      # tấm lẻ: bụi năm màu làm từ đúng ba loại quái (chiêu 4), hồi máu + chớp sừng (chiêu 2)
    import gif_chieu_riu_nu_lai34 as g34, gif_chieu_riu_nu_giap as gg; pb, m3 = g34.pb, g34.m3; F_ = []
    for loai in range(3):
        for i in range(24): Q = Image.new('RGBA', (560, 420)); pb.tan_bui(Q, m3.quai(loai, 2, True), 100, 200, .03 + i * .066, lech=16); F_.append(Q.resize((280, 210), Image.BOX))
    x0, y0 = (100 + 96) // 2, (200 + 130) // 2; bb = [f.getbbox() for f in F_ if f.getbbox()]; b = [min(q[0] for q in bb), min(q[1] for q in bb), max(q[2] for q in bb), max(q[3] for q in bb)]; F_ = [f.crop(b) for f in F_]; bang_o('kn_rnu_bui', F_, 12); print('chân quái trong ô bụi', x0 - b[0], y0 - b[1])
    bang_o('kn_rnu_hoi', [gg.anh(f'{gg.R}d_hoi/{i:02d}.png') for i in range(8)], 8); bang_o('kn_rnu_huc', [gg.anh(f'{gg.R}d_huc/{i:02d}.png') for i in range(4)], 4)


def bieu_tuong():
    import gif_chieu_riu_nu_lai34 as g34, gif_chieu_riu_nu_giap as gg, gif_chieu_riu_nu_bai as g; _k = g34._k; r = Image.open(GN + 'tay/cam_east_256.png').convert('RGBA'); a = np.array(r).astype(int); v = np.argwhere((a[..., 3] > 0) & (a[..., 0] > 190) & (a[..., 1] > 130) & (a[..., 2] < 110)); print('vàng', v.mean(0))
    ds = [g.anh(g.K + 'trau/02.png'), gg.trau(6), g34.m3.hu8('bac', 0), g34.pb.NG['do'], _k[('h8', 'ky')][2]]
    for i, a in enumerate(ds):
        a = a.crop(a.getbbox())
        if i == 3: W = Image.new('RGBA', (96, 96)); [W.alpha_composite(g34.pb.NG[c].crop(g34.pb.NG[c].getbbox()), (int(48 + 27 * np.cos(q) - 15), int(48 + 27 * np.sin(q) - 15))) for c, q in zip(g34.pb.MAU5, np.deg2rad([-90, -18, 54, 126, 198]))]; a = W.crop(W.getbbox())
        k = min(1, 38 / max(a.size)); a = a.resize((max(1, round(a.width * k)), max(1, round(a.height * k))), Image.LANCZOS); x = np.array(a); x[..., 3] = np.where(x[..., 3] > 100, 255, 0); a = Image.fromarray(x); c = Image.new('RGBA', (40, 40), (26, 32, 52, 255)); c.alpha_composite(a, ((40 - a.width) // 2, (40 - a.height) // 2)); c.save(f'ui/hud/kn_riu_nu_{i + 1}.png')


def soi(so, h, ks, ra):      # dán lại từ đúng số liệu game sẽ đọc
    z = open(f'chien_dau/riu_nu_hu{so}.gd', encoding='utf8').read(); D = {m[1]: json.loads(m[2]) for m in re.finditer(r'const (\w+) := ([\[{].*?[\]}])(?:      #.*)?$', z, re.M)}; m = MAT[h]; n = int(re.search(r'SO_TAM := (\d+)', z)[1]); T = [Image.open(f'chien_dau/kn_rnu{so}_{i}.png').convert('RGBA') for i in range(n)]; A = np.array(D['ANH']).reshape(-1, 5); gio = np.cumsum(json.load(open(f'{GN}game_kn{so}/gio.json'))[h]); V = Image.new('RGB', (len(ks) // 2 * 620, 2 * 500))
    for i, k in enumerate(ks):
        W = Image.new('RGBA', (900, 700), (120, 128, 118, 255)); X, Y = (240, 480) if h == 'east' else (420, 300 if h == 'south' else 560); b = D['BUOC'][m]; ng = D['NGUOI'][m][3 * k:3 * k + 3]; L = [(v[3], 0 if v[5] else 1, j, v) for j, v in enumerate(np.array(D['VE'][m]).reshape(-1, 6)[b[k]:b[k + 1]])]; L.append((ng[2], 1, 99, None)); toi = D['TOI'][m][k]
        for j, q in enumerate(D['QUAI'][m]): p = q[5 * k:5 * k + 5]; L.append((p[1], 1, -1, p))
        if toi: W.alpha_composite(Image.new('RGBA', W.size, (20, 10, 10, int(2.55 * toi))))
        for dk, d, j, v in builtins.sorted(L, key=lambda q: (q[1], q[0], q[2])):
            if v is None: f = Image.open(f'{GN}game_kn{so}/sach/{h}/{min(len(gio) - 1, int(np.searchsorted(gio, k * DT + 1e-6, "right"))):03d}.png'); _dan(W, f, X + ng[0] - 2 * AX, Y + ng[1] - 2 * AY)
            elif j == -1: from PIL import ImageDraw; x, y = X + v[0], Y + v[1] - v[2]; ImageDraw.Draw(W).ellipse((x - 18, y - 60, x + 18, y), fill=(90, 60, 120, 255), outline='white' if v[4] >= 0 else 'black')
            else: t, x, y, w, hh = A[v[0]]; _dan(W, T[t].crop((x, y, x + w, y + hh)), X + v[1] - w, Y + v[2] - hh, v[4] / 100)
        V.paste(W.crop((40, 60, 860, 700)).resize((620, 484)).convert('RGB'), (i % (len(ks) // 2) * 620, i // (len(ks) // 2) * 500))
    V.save(ra)


if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    if sys.argv[1] == 'soi': soi(sys.argv[2], sys.argv[3], [int(x) for x in sys.argv[4].split(',')], sys.argv[5]); sys.exit()
    for so in sys.argv[1].split(','):
        if so in 'nbi': {'n': nguoi, 'b': le, 'i': bieu_tuong}[so](); continue
        with ProcessPoolExecutor(3) as ex: R = dict(zip(HU, ex.map(ghi_huong, [(so, h) for h in HU])))
        khung(so, R); anh, k = xep(so, R); viet(so, R, anh, k)
        for h in HU: print(so, h, 'khung', len(R[h]['gio']), 'mốc', [round(x, 2) for x in R[h]['moc']], 'đòn', len(R[h]['don']))
