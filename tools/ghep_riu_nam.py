"""Đưa 5 chiêu rìu nam (Nghiêm Thạch, phím 1-5) vào game y như ảnh động đã duyệt (tools/gif_chieu_riu_nam.py): chạy lại ảnh động từng nhịp 0,03 giây nhưng không vẽ,
ghi lại mỗi hình hiệu ứng nằm đâu, sâu bao nhiêu, mờ bao nhiêu, chân anh ở đâu, dáng anh từng nhịp, và ĐƯỜNG ĐI của từng con quái trong ảnh động (chỗ đứng, độ cao, góc xoay, dáng) để quái thật trong game bay, ngã đúng như vậy.
Quái không ghi thành hình. Trời tối ghi thành số (game tự hạ nắng). Chiêu 2 là chiêu bổ trợ: chỉ ghi đoạn hút khí và thức tỉnh, phần còn lại (né, chí mạng) game tự làm bằng các tấm ở phần b.
Ra: chien_dau/kn_rn<n>_<k>.png, chien_dau/riu_nam_hu<n>.gd, khung người chien_dau/tho_riu_kn<n>.png + tho_riu_kn.gd, tấm tóc bạc chien_dau/tho_riu_combo_bac.png, nhan_vat/tho_riu_di_chuyen_bac.png, hào quang kn_rn_hao.png, vệt chí mạng kn_rn_chem.png, ui/hud/kn_riu_nam_<n>.png.
python tools/ghep_riu_nam.py 1|2|3|4|5 (mỗi chiêu chạy riêng, chạy cùng lúc được), rồi n (khung người), b (tấm bạc, hào quang, vệt chém), i (biểu tượng)
Số thứ 6 của mỗi hình trong VE: lit + 2 * dính người + 4 * neo + 1000 * tầng. lit: bắt sáng như người; dính người: người rời chiêu thì tắt; neo: 0 theo người, 1 theo chỗ đánh, 2 đứng yên chỗ ra chiêu, 10 + j theo con quái giữ vai j; tầng > 0: nằm sát đất, tầng thứ mấy."""
import sys, os, re, json, shutil, inspect, builtins, hashlib, types; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image
import gif_chieu_riu_nam as r
from nhan_vat_kho import luu, khoi

DT = .03; NG, SA, C, CH = r.NG, r.SA, r.C, r.CH; MAT = {'east': 'trai', 'south': 'xuong', 'north': 'len'}; HU = ('east', 'south', 'north'); GN = 'gen_ai/don_moi/tho_riu/'
GHI = []; KEY = [None]; TAG = [{}]; STT = [0]; NEN = [None]; HERO = {}; THAN = [None]; QUAI = {}; DICH = {}; GIU = []; TOI = [0.]; LOC = {}; RIU = set()
GOC_LAN = [0]


def dich(im, i): DICH[id(im)] = i; GIU.append(im); return im


# ---- theo dấu hình quái: mọi hình làm từ hình quái vẫn là con quái vai j ấy, nhớ luôn góc xoay và lề
_quai = r.quai
def quai_ghi(loai, k=0, pu=False): return dich(_quai(loai, k, pu).copy(), dict(j=sys._getframe(1).f_locals.get('j'), k=k, pu=pu, goc=0., le=0, ep=False, bong=False))
r.quai = quai_ghi
def noi(cls, ten, doi=None):
    f = getattr(cls, ten)
    def h(a, *x, **k):
        o = f(a, *x, **k)
        if id(a) in DICH: i = dict(DICH[id(a)]); doi and doi(i, a, *x, **k); dich(o, i)
        return o
    setattr(cls, ten, h)
noi(Image.Image, 'transpose'); noi(Image.Image, 'rotate', lambda i, a, g, *x, **k: i.update(goc=i['goc'] + g)); noi(Image.Image, 'resize', lambda i, a, *x, **k: i.update(ep=True))
_bong0 = r._bong
def bong_ghi(c, k=.55):
    o = _bong0(c, k)
    if id(c) in DICH: dich(o, {**DICH[id(c)], 'bong': True})
    elif id(c) in HERO: HERO[id(o)] = 'bong'; GIU.append(o)
    return o
r._bong = bong_ghi
for t_ in ('_nhuom', '_tan'): noi(r, t_)
noi(r, '_lon', lambda i, c, g: i.update(goc=i['goc'] + g, le=40))
for t_ in ('_toc_bac', '_vien_sang'):      # tóc hóa bạc vẫn là anh
    def boc_nguoi(f):
        def h(a, *x, **k):
            o = f(a, *x, **k)
            if HERO.get(id(a)) in (1, 2) and o is not a: HERO[id(o)] = 2; GIU.append(o)
            return o
        return h
    setattr(r, t_, boc_nguoi(getattr(r, t_)))
_nam = r.nam
def nam_ghi(*a, **k): o = _nam(*a, **k); RIU.add(id(o[0])); GIU.append(o[0]); return o
r.nam = nam_ghi


def dan_ghi(W, im, x, y, mo=1.):
    if W is not NEN[0]: return
    STT[0] += 1; i = DICH.get(id(im))
    if i is not None:
        if i['bong'] or i['j'] is None: return
        if i['ep']: QUAI[i['j']] = (x + im.width, y + 2 * im.height, 0., 5, KEY[0])      # bị ép bẹp: chân ở đáy hình
        else:      # ảnh động xoay quanh điểm (48, 44) của ô, game xoay quanh tâm ô (48, 36)
            g = np.radians(i['goc']); cx, cy = x + 2 * (48 + i['le']) - 16 * np.sin(g), y + 2 * (44 + i['le']) - 16 * np.cos(g); QUAI[i['j']] = (cx, cy + 56, i['goc'], i['k'] if i['pu'] else -1, KEY[0])
        return
    if HERO.get(id(im)) == 'bong' and SO[0] != '4': return
    if id(im) in HERO and HERO[id(im)] != 'bong':
        if mo >= .95: THAN[0] = (im, x + 2 * CH[0], y + 2 * CH[1], KEY[0], STT[0])
        return
    if mo <= .3 and im.size == FR[0]: return      # bóng lướt: game tự để
    a = np.array(im.convert('RGBA')); m = int(a[..., 3].max())
    if m == 0: return
    if m < 250: mo *= m / 255; a[..., 3] = np.minimum(255, a[..., 3].astype(int) * 255 // m)
    if mo < .12: return
    co_ = a[..., 3] > 8; mem = ((a[..., 3] > 30) & (a[..., 3] < 215)).sum() > .15 * max(1, co_.sum())
    GHI.append(dict(a=a, mem=mem, cx=x + im.width, cy=y + im.height, w=im.width, h=im.height, mo=min(mo, .96) if mem else 1. if mo >= .95 else mo, k=KEY[0], tag=TAG[0], st=STT[0], riu=id(im) in RIU))


def boc(kk, q):
    c = q.__code__; ten = c.co_varnames[:c.co_argcount]; tag = dict(zip(ten[len(ten) - len(q.__defaults__ or ()):], q.__defaults__ or ()))
    def f(): KEY[0] = kk; TAG[0] = tag; q(); KEY[0] = None; TAG[0] = {}
    return f


def sorted_ghi(v, key=None, **k):
    if isinstance(v, list) and v and isinstance(v[0], tuple) and len(v[0]) == 2 and callable(v[0][1]): return [(kk, boc(kk, q)) for kk, q in builtins.sorted(v, key=key, **k)]
    return builtins.sorted(v, key=key, **k)


def toi_ghi(x): c = x[2]; TOI[0] = max(TOI[0], c[3] / 255) if c[0] < 100 else TOI[0]
def xuat(l): LOC.clear(); LOC.update({k: v for k, v in l.items() if k not in ('P',)})


r.dan = dan_ghi; r.sorted = sorted_ghi; r._dat = lambda f: boc(None, f)(); r._toi = toi_ghi; r._xuat = xuat
SO = ['1']; FR = [(0, 0)]
QUAI_O = {'1': '5', '3': '5', '4': '4', '5': '6'}      # đoạn nào của hàm vẽ là đoạn bầy quái


def bien(so):      # sửa hàm vẽ: mỗi nét vẽ mang theo nó thuộc đoạn nào, thuộc con quái nào
    f = r.CHIEU[so][2]; ra = []; s = 've'
    for l in inspect.getsource(f).split('\n'):
        m = re.match(r'    # (\w+)\. ', l); s = m.group(1) if m else s
        if '# ' in l and l.strip().startswith('#'): ra.append(l); continue
        them = f'_s="{s}"' + (', _j=j' if QUAI_O.get(so) == s else '')
        l = l.replace('dN = lambda x, y, dx, dy, z, mo, lo=None: dat.append(lambda:', 'dN = lambda x, y, dx, dy, z, mo, lo=None: dat.append(lambda _s="3b", _j=(j if dy == 8 else None):')
        l = re.sub(r'lambda:', f'lambda {them}:', l); l = re.sub(r'lambda (?!_s=)(\w+)=', lambda q: f'lambda {them}, {q.group(1)}=', l)
        l = l.replace('for d_ in dat: d_()', '_xuat(locals()); [_dat(d_) for d_ in dat]').replace("P.alpha_composite(Image.new('RGBA', P.size,", '_toi((0, P.size,')
        if so == '3': l = l.replace('range(80)', 'range(26)')
        if so == '5': l = l.replace('range(70)', 'range(28)').replace("for u, _ in CH_ if tau >= u] + [0.])", "for u, _ in CH_ if tau >= u] + [0.]); rung_ = round(rung_ * 8) / 8").replace("(np.exp(-max(0, wR) / .16) if wR > -.02 else 0)", "(round(12 * np.exp(-max(0, wR) / .16)) / 12 if wR > -.02 else 0)").replace("np.sin(t * 5 - r / 60) * (not dung)", "np.sin(.5 - r / 60) * (not dung) * 0")
        ra.append(l)
    exec('\n'.join(ra), vars(r)); return vars(r)[f.__name__]


def neo(so, e, hd):      # hình này dời theo ai
    s, j = e['tag'].get('_s', 've'), e['tag'].get('_j')
    if j is not None: return 10 + j, 0, 0
    if e['riu']: return 0, 1, 1
    if so == '1': return (1, 0, 0) if s == '4' else ((2, 0, 0) if e['w'] < 60 else (1, 0, 0)) if s == '6' else (0, 1, 0)
    if so == '2': return 0, 1, 0
    if so == '3': return (1, 0, 0) if s in '126' else (0, 1, 0)
    if so == '4': return (1, 0, 0) if s in '1256' else (0, 1, 0)
    return (0, 1, 0) if s == '5' and not e['riu'] else (2, 0, 0)      # chiêu 5: bàn cờ đứng yên


def xep_sau(ds, hk, hs, Y):      # chỗ đứng (số nguyên), giữ đúng thứ tự trước sau như ảnh động
    R = [int(round(e['k'] - Y)) for e in ds]; bb = [(e['cx'] - e['w'], e['cy'] - e['h'], e['cx'] + e['w'], e['cy'] + e['h']) for e in ds]; de = lambda a, b: a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]
    HK = int(round(hk - Y)); truoc = [i for i in range(len(ds)) if ds[i]['st'] < hs]; sau = [i for i in range(len(ds)) if i not in truoc]
    for a, i in reversed(list(enumerate(truoc))): R[i] = min([R[i], HK - 2] + [R[j] - 1 for j in truoc[a + 1:] if de(bb[i], bb[j])])
    for a, i in enumerate(sau): R[i] = max([R[i], HK + 2] + [R[j] + 1 for j in sau[:a] if de(bb[i], bb[j])])
    return R


def gop(ds, W, H):      # các dải từ trường của một nhịp nằm sát nhau về độ sâu: dán chung một hình cho nhẹ
    if len(ds) < 2: return ds
    o = Image.new('RGBA', (W // 2 + 2, H // 2 + 2))
    for e in ds: o.alpha_composite(Image.fromarray(e['a']), (max(0, int(round((e['cx'] - e['w']) / 2))), max(0, int(round((e['cy'] - e['h']) / 2)))))
    e = dict(ds[-1]); e.update(a=np.array(o), cx=o.width, cy=o.height, w=o.width, h=o.height, st=min(x['st'] for x in ds)); return [e]


def ghi(so):      # ba hướng chạy song song
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(3) as ex: return dict(zip(HU, ex.map(ghi_huong, [(so, h) for h in HU])))


def ghi_huong(sh):
    so, hh = sh; SO[0] = so; ve = bien(so); m = r.nap(so); O, cao = r.KH[so]; m = int(m * r.DT / DT) + 1; R = {}
    for h, rg, X, Y, _ in O:
        if h != hh: continue
        P = NEN[0] = types.SimpleNamespace(size=(rg, cao), width=rg, height=cao); HERO.clear(); HERO.update({id(a): 1 for a in r.B[h][0]}); FR[0] = r.B[h][0][0].size; buoc = []; than = []; dq = []; goc = None; m2 = m
        for k in range(m):
            if k >= m2: break
            GHI.clear(); QUAI.clear(); STT[0] = 0; THAN[0] = None; TOI[0] = 0.; DICH.clear(); RIU.clear(); del GIU[:]
            for q in [q for q, v in HERO.items() if v != 1]: del HERO[q]
            r.RUNG[h] = 0; ve(P, h, X, Y, k * DT); im, fx, fy, hk, hs = THAN[0]
            if goc is None: goc = (fx, hk); bang = tinh(so, h, dict(LOC)); m2 = min(m, bang['nhip'] or m)
            X0, Y0 = goc; dung, dat = [], []
            for e in GHI:
                if so == '2' and e['tag'].get('_s') in ('3', '6', '7'): continue
                e['neo'], e['than'], e['lit'] = neo(so, e, h); (dat if e['k'] is None else dung).append(e)
            if so == '3': cg = [e for e in dung if e['tag'].get('_s') == '1' and e['w'] > 150]; dung = gop(cg, rg, cao) + [e for e in dung if not any(e is x for x in cg)]; dung.sort(key=lambda e: e['st'])
            con = [e for e in dung if e['neo'] >= 10]; xa = [e for e in dung if e['neo'] < 10 and abs(e['k'] - hk) > 300]; thuong = [e for e in dung if e['neo'] < 10 and abs(e['k'] - hk) <= 300]; V = []
            for e, dk in zip(thuong, xep_sau(thuong, hk, hs, Y0)): V.append((e, dk, 0))
            for e in xa:      # bóng vàng đứng lại (chiêu 5: ghi y - 2000), vành hoa văn (chiêu 4: nửa xa, nửa gần)
                kk = e['k'] + 2000 if e['k'] < hk - 1200 else Y - r.RT[1] - 20 if e['k'] < hk else Y + r.RT[1] + 20; V.append((e, int(round(kk - Y0)), 0))
            for e in con: V.append((e, ('con', e['neo'] - 10, e['k']), 0))
            for i, e in enumerate(dat): V.append((e, int(np.floor(e['cy'] - e['h'] - Y0 - 4)), i + 1))
            buoc.append(dict(ve=V, nguoi=(fx - X0, fy - Y0, hk - Y0), rung=min(10, r.RUNG.get(h, 0)), an=0, toi=TOI[0])); than.append(im); dq.append(dict(QUAI))
        R[h] = dict(buoc=buoc, than=than, bang=bang, goc=goc, duong=duong(so, dq, goc, len(buoc)))
        for b, tk in zip(buoc, range(len(buoc))):      # hình trên mình quái: ngay trước hoặc ngay sau con quái
            V = []; t_, s_ = 1, -1
            for e, dk, tg in b['ve']:
                if isinstance(dk, tuple):
                    d = R[h]['duong'][dk[1]][tk]; g = d[1]
                    if dk[2] - goc[1] >= dq[tk].get(dk[1], (0, 0, 0, 0, dk[2] + 1))[4] - goc[1] - 1e-6: t_ += 1; dk = g + t_
                    else: s_ -= 1; dk = g + s_ - 1
                V.append((e, int(dk), e['lit'] + 2 * e['than'] + 4 * e['neo'] + 1000 * tg))
            b['ve'] = [(e, e['cx'] - goc[0], e['cy'] - goc[1], dk, e['mo'], v5) for e, dk, v5 in V]
        print(so, h, 'nhịp', len(buoc), 'hình nhiều nhất', max(len(b['ve']) for b in buoc), 'vai quái', len(R[h]['duong']), flush=True)
    return R[hh]


def duong(so, dq, goc, m):      # đường đi từng con: mỗi nhịp x, chỗ đứng trên đất y, cao, góc, dáng (-1 đứng thường, 0-9 dáng trúng đòn, -9 đã tan)
    J = sorted({j for q in dq for j in q}); o = []
    for j in J:
        v = [q.get(j) for q in dq]; d = []; cu = None
        for x in v:
            if x is not None: cu = x
            z = cu or next(y for y in v if y); d.append([z[0] - goc[0], (z[4] if z[4] is not None else z[1]) - goc[1], z[1] - goc[1], z[2], z[3] if x is not None else -9])
        a = np.array(d, float)
        if so == '3':      # ảnh động đổi chỗ đứng đột ngột cho dễ vẽ: ở đây trải ra cho êm, chỗ hiện trên màn vẫn y nguyên
            g = np.pad(a[:, 1], 5, 'edge'); a[:, 1] = np.convolve(g, np.ones(11) / 11, 'valid')
        z = a[:, 1] - a[:, 2]; z[np.abs(z) < 3] = 0; o.append([(int(round(p[0])), int(round(p[1])), int(round(max(0, h_))), int(round(p[3])), int(p[4])) for p, h_ in zip(a, z)])
    return o


def tinh(so, h, L):      # mốc giờ thật của chiêu, và các đòn: (giây, vai quái, nhân sát thương, nặng 0/1)
    PA = L['PA']; T = lambda u: float(r._that_gio(u, PA)); M, S = L['M'], L['S']; D = []; n = 0
    if so == '1':
        for j, (_, _, _, v) in enumerate(r.QUAIS):
            if v: D.append((T(L['W_'][v] + .02 * (j % 2)) + .01, j, .6, 0))
            D.append((T(L['tI'] + .1 + .035 * j), j, 1.6, 1))
        moc = [M['b'][0], M['b'][0] + .3, T(L['tI']), T(M['d'][0]), T(M['l'][1])]
    elif so == '2': moc = [T(L['tT']), T(S('E', 1)), 0, 0, 0]; n = int(np.ceil((T(S('E', 1)) + .02) / DT)) + 2
    elif so == '3':
        for j in range(6): D += [(T(L['tP']) + .06, j, .25, 0), (T(L['t1']) + .04 + .02 * (j % 3), j, .5, 0), (T(L['t2']) + .04 + .02 * (j % 3), j, .55, 0), (T(L['tI']) + .02, j, 1.9, 1)]
        moc = [T(M['x'][0]), T(L['tP']) + .3, T(L['tI']), T(L['tP']), T(L['t1']), T(L['t2'])]
    elif so == '4':
        for j in range(6):
            D += [(T(L[k]) + .02, j, v, 0) for k, v in (('t1', .4), ('t2', .4), ('t3', .4), ('t5', .6))] + [(T(L['GO_'][k]), j, .12, 0) for k in (1, 4, 7)] + [(T(L['tI']) + .02 + .02 * j, j, 2., 1)]
        moc = [T(L['ta']), T(L['tb']), T(L['tI']), T(L['t1']), T(M['a'][0])]
    else:
        tg = {j: u for u, j in L['CH_']}
        for j in range(6): D += [(T(L['tR']) + .06 + .045 * j, j, 2.4, 0), (T(L['tR']) + L['T2'] + .02 * j, j, 4., 1)]
        moc = [T(L['tD']), T(L['tD']) + .3, T(L['tR']) + L['T2'], T(L['tR'])] + [T(tg[j]) for j in range(6)]
    return dict(moc=[float(x) for x in moc], don=sorted(D), nhip=n)


def xep(so, R):      # hình trùng nhau gộp lại, cắt sát, xếp kệ vào các tấm <= 4096
    anh = {}; ds = []
    for h in R:
        for b in R[h]['buoc']:
            V = []
            for e, cx, cy, dk, mo, v5 in b['ve']:
                a = e['a'].copy()
                if not e['mem']: a[..., 3] = np.where(a[..., 3] > 127, 255, 0)
                a[a[..., 3] < 8] = 0; im = Image.fromarray(a); bb = im.getbbox()
                if not bb: continue
                c = im.crop(bb); k = hashlib.md5(c.tobytes() + str(c.size).encode()).hexdigest()
                if k not in anh: anh[k] = len(ds); ds.append(c)
                V.append((anh[k], cx + bb[0] + bb[2] - im.width, cy + bb[1] + bb[3] - im.height, dk, mo, v5))
            b['ve'] = V
    TAM = []; cho = [None] * len(ds); W = 4096; x = y = hang = tam = 0
    for i in sorted(range(len(ds)), key=lambda i: (-ds[i].height, -ds[i].width)):
        w, hh = ds[i].size
        if x + w + 2 > W: x = 0; y += hang + 2; hang = 0
        if y + hh + 2 > 4096: TAM.append(y + hang); tam += 1; x = y = hang = 0
        cho[i] = (tam, x, y); x += w + 2; hang = max(hang, hh)
    TAM.append(y + hang)
    for t_ in range(len(TAM)):
        T = Image.new('RGBA', (max(cho[i][1] + ds[i].width for i in range(len(ds)) if cho[i][0] == t_) + 2, TAM[t_] + 2))
        for i in range(len(ds)):
            if cho[i][0] == t_: T.paste(ds[i], cho[i][1:])
        luu(T, f'chien_dau/kn_rn{so}_{t_}.png')
    print(so, 'hình', len(ds), 'tấm', TAM, flush=True); return [(*cho[i], *ds[i].size) for i in range(len(ds))], len(TAM)


def viet(so, R, anh, n_tam):
    L = lambda a: ', '.join(str(int(round(v))) for v in a); F = lambda a: ', '.join('%.3f' % v for v in a)
    o = ['extends RefCounted', f'## Do tools/ghep_riu_nam.py tự tạo từ ảnh động duyệt chiêu {so} rìu nam ({r.CHIEU[so][1]}). Điểm duyệt: x về phía trước (ngang) / sang phải (xuống, lên), y xuống màn hình; 1 m = {NG} ngang, {SA} sâu, {C} cao.',
         '## ANH: tấm, x, y, rộng, cao. VE: mỗi nhịp 0,03 giây từ BUOC[i] tới BUOC[i + 1], mỗi hình 6 số: hình, tâm x, tâm y, chỗ đứng trên đất y, mờ (%), nhãn (xem đầu tệp tools/ghep_riu_nam.py). NGUOI: chân người x, y, chỗ đứng y mỗi nhịp.',
         '## QUAI: mỗi vai quái một mảng, mỗi nhịp 5 số: x, chỗ đứng y, cao, góc xoay (độ), dáng (-1 thường, 0-9 trúng đòn, -9 đã tan). DANH: giây, vai, nhân sát thương, nặng. TOI: trời tối (%). MOC: xem tinh().', '',
         f'const SO_TAM := {n_tam}', f'const ANH := [{L(v for a in anh for v in a)}]']
    for ten in ('BUOC', 'VE', 'NGUOI', 'AN', 'RUNG', 'TOI', 'QUAI', 'DANH', 'MOC', 'CHAM'):
        d = []
        for h in HU:
            bs = R[h]['buoc']
            if ten == 'BUOC': s = [0]; [s.append(s[-1] + len(b['ve'])) for b in bs]; v = f'[{L(s)}]'
            elif ten == 'VE': v = f'[{L(x for b in bs for i, cx, cy, dk, mo, v5 in b["ve"] for x in (i, cx, cy, dk, mo * 100, v5))}]'
            elif ten == 'NGUOI': v = f'[{L(x for b in bs for x in b["nguoi"])}]'
            elif ten == 'AN': v = f'[{L(b["an"] for b in bs)}]'
            elif ten == 'RUNG': v = f'[{", ".join("%.1f" % b["rung"] for b in bs)}]'
            elif ten == 'TOI': v = f'[{L(b["toi"] * 100 for b in bs)}]'
            elif ten == 'QUAI': v = '[' + ', '.join('[' + L(x for p in q for x in p) + ']' for q in R[h]['duong']) + ']'
            elif ten == 'DANH': v = '[' + ', '.join(f'[{F(e)}]' for e in R[h]['bang']['don']) + ']'
            elif ten == 'MOC': v = f'[{F(R[h]["bang"]["moc"])}]'
            else:
                t0 = min([e[0] for e in R[h]['bang']['don']] or [R[h]['bang']['moc'][0]]); s = 0; v = 0
                for v, g in enumerate(R[h]['gio']):
                    if s + g > t0: break
                    s += g
            d.append(f'"{MAT[h]}": {v}')
        o.append(f'const {ten} := {{' + ', '.join(d) + '}')
    o.append('const DON := {"trai": [], "xuong": [], "len": []}      # máy phát lại chung không tự đánh: chieu_riu_nam.gd đánh theo DANH')
    open(f'chien_dau/riu_nam_hu{so}.gd', 'w', encoding='utf8', newline='\n').write('\n'.join(o) + '\n')


def khung_nguoi(so, R):      # dáng anh từng nhịp -> các khung liền, ghi ra để lam() xếp tấm
    gio = {}
    for h in HU:
        d = f'{GN}game_kn{so}/sach/{h}'; shutil.rmtree(d, ignore_errors=True); os.makedirs(d); L = []
        for a in R[h]['than']:
            if L and L[-1][0] is a: L[-1][1] += 1
            else: L.append([a, 1])
        L[-1][1] = min(L[-1][1], 7)      # dáng đứng cuối: không giữ lâu
        for i, (a, c) in enumerate(L): a.save(f'{d}/{i:03d}.png')
        gio[h] = R[h]['gio'] = [round(c * DT, 4) for a, c in L]
    json.dump(gio, open(f'{GN}game_kn{so}/gio.json', 'w'))


def nguoi():
    import ghep_chieu as gc; k = types.SimpleNamespace(CHIEU={}, CH=CH, CH0={h: CH for h in HU}, doc=r.doc)
    for so in '12345': k.CHIEU[so] = (f'game_kn{so}', r.CHIEU[so][1], None); setattr(k, 'NHIP' + so, json.load(open(f'{GN}game_kn{so}/gio.json')))
    gc.BO['tho_riu'] = k; gc.lam('tho_riu')


def bang_o(ten, fs, cot):      # xếp các khung cùng cỡ ô, tâm ô giữ nguyên
    w, h = max(f.width for f in fs), max(f.height for f in fs); w += w % 2; h += h % 2; T = Image.new('RGBA', (w * cot, h * -(-len(fs) // cot)))
    for i, f in enumerate(fs): a = np.array(f.convert('RGBA')); a[..., 3] = np.where(a[..., 3] > 127, 255, 0); T.paste(Image.fromarray(a), (i % cot * w + (w - f.width) // 2, i // cot * h + (h - f.height) // 2))
    luu(T, f'chien_dau/{ten}.png'); print(ten, 'ô', (w, h), 'cột', cot, 'hàng', -(-len(fs) // cot))


def bac():      # tấm tóc bạc cho lúc chiêu 2 còn hiệu lực; hào quang; vệt chí mạng 3 hướng
    dd = [re.search(r'cot = (\d+), mot = (\d+), cao = (\d+)', l).groups() for l in open('chien_dau/tho_riu_kn.gd', encoding='utf8') if l.startswith('\t{')]
    ds = [('chien_dau/tho_riu_combo', 20, 20, {6, 7, 8, 11, 14, 17}), ('nhan_vat/tho_riu_di_chuyen', 16, 9, {0, 3, 6})] + [(f'chien_dau/tho_riu_kn{i + 1}', int(c), int(m) * 3, set(range(int(m) * 2, int(m) * 3))) for i, (c, m, _) in enumerate(dd) if i != 1]
    for p, cot, hang, hang_len in ds:
        T = Image.open(p + '.png').convert('RGBA'); K = Image.new('RGBA', T.size); w, h = T.width // cot, T.height // hang
        for y in range(hang):
            for x in range(cot):
                c = T.crop((x * w, y * h, x * w + w, y * h + h))
                if c.getbbox(): K.paste(r._vien_sang(r._toc_bac(c, 1., y in hang_len), .45), (x * w, y * h))
        luu(K, p + '_bac.png'); print(p, K.size)
        if p.endswith('combo'): q = p + '_bac.png.import'; z = open(q, encoding='utf8').read().replace('compress/mode=0', 'compress/mode=2\ncompress/high_quality=true'); open(q, 'w', encoding='utf8', newline='\n').write(z)      # tấm 5280 x 5280: nén BC7 cho nhẹ bộ nhớ hình
    bang_o('kn_rn_hao', [r.hu('hao', 'thien_dia')[k] for k in r.HAO], 4)
    fs = []
    for h in HU: fs += [r._chem(w, h) for w in (.03, .06, .1, .16, .22, .28, .34, .4, .46, .5)]
    fs = [r.co(a, .5) for a in fs]; bang_o('kn_rn_chem', fs, 10)


def bieu_tuong():
    H = r.hu; ds = [H('cot', 'trong_son')[3], H('hao', 'thien_dia')[0], H('hoa', 'tu_thach')[3], H('trong', 'trong_dong')[0], r.anh('lan_kha/p_quan_xe_1_0.png')]
    b = ds[0].getbbox(); ds[0] = ds[0].crop((b[0], b[3] - int((b[2] - b[0]) * 1.1), b[2], b[3]))      # cột sáng: lấy khúc chân cho rõ
    for i, a in enumerate(ds):
        a = a.crop(a.getbbox()); k = min(1, 38 / max(a.size)); a = a.resize((max(1, round(a.width * k)), max(1, round(a.height * k))), Image.LANCZOS); x = np.array(a); x[..., 3] = np.where(x[..., 3] > 100, 255, 0); a = Image.fromarray(x)
        c = Image.new('RGBA', (40, 40), (26, 32, 52, 255)); c.alpha_composite(a, ((40 - a.width) // 2, (40 - a.height) // 2)); c.save(f'ui/hud/kn_riu_nam_{i + 1}.png')


if __name__ == '__main__':
    for so in sys.argv[1].split(','):
        if so in 'nbi': {'n': nguoi, 'b': bac, 'i': bieu_tuong}[so](); continue
        R = ghi(so); khung_nguoi(so, R); anh, k = xep(so, R); viet(so, R, anh, k)
        for h in HU: print(so, h, 'khung', len(R[h]['gio']), 'mốc', [round(x, 2) for x in R[h]['bang']['moc']], 'đòn', len(R[h]['bang']['don']))
