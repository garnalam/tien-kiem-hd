"""Đồ nghề chung: ghi các chiêu dựng theo kiểu "cảnh" (mỗi nhịp một bảng lớp vẽ, xem canh() trong tools/gif_kiem_nu_b3.py) vào game, y như ảnh động đã duyệt.
Mỗi nhịp 0,03 giây gộp thành tối đa ba hình: sau lưng hai người / kẹp giữa / trước mặt; ghi thêm chân người, dáng người, đường đi của quái, lúc trúng đòn.
Người gọi (vd tools/ghep_kiem_nu.py) đưa vào một lớp Bo: ten (kim_kiem), tam (kn_knu), bang (kiem_nu_hu), TEN, HE_SO, và hàm canh(so, hướng, nhịp), so_nhip, tach_nguoi, bai.
Ra: chien_dau/<tam><n>_<k>.png, <bang><n>.gd, <ten>_kn<n>.png (+_khoi), <ten>_kn.gd
Bảng VE: mỗi hình 6 số: hình, tâm x, tâm y, chỗ đứng trên đất y, mờ (%), 0. Điểm duyệt: x về phía trước (ngang) / sang phải (xuống, lên), y xuống màn hình; 1 m = 54,5 ngang, 29,7 sâu, 45,7 cao."""
import sys, os, json, hashlib, re; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image, ImageOps
from scipy import ndimage as nd
from nhan_vat_kho import luu, khoi
import gif_chieu_riu_nam as rn
DT = .03; MAT = {'east': 'trai', 'south': 'xuong', 'north': 'len'}; HU = ('east', 'south', 'north'); OX, OY = 200, 320; CO = (840, 640)      # vải vẽ ở cỡ điểm ảnh nhân vật (nửa cỡ màn), chừa lề mỗi bên
O_, AX, AY = 320, 160, 240      # khung người chuẩn: ô 320, chân (160, 240)
KEM = {'east': [(0, 0), (30, 17), (28, -17), (62, 2)], 'south': [(0, 0), (44, 12), (-44, 12), (4, 32)], 'north': [(0, 0), (44, -12), (-44, -12), (4, -32)]}      # ảnh động một đối thủ, trong game thêm ba vai đi kèm


class Vai(Image.Image): pass
def dan_nho(W, im, x, y, mo=1.):
    if not isinstance(W, Vai): return _dan(W, im, x, y, mo)
    bb = im.getbbox()
    if bb is None or mo <= .01: return
    im = im.crop(bb); im = im if im.mode == 'RGBA' else im.convert('RGBA'); x, y = round((x + OX) / 2) + bb[0], round((y + OY) / 2) + bb[1]
    if mo < 1: im = im.copy(); im.putalpha(im.split()[3].point(lambda v: int(v * mo)))
    x0, y0, x1, y1 = max(0, x), max(0, y), min(W.width, x + im.width), min(W.height, y + im.height)
    if x1 > x0 and y1 > y0: W.alpha_composite(im.crop((x0 - x, y0 - y, x1 - x, y1 - y)), (x0, y0))
_dan = rn.dan
def thay(ten, cu, moi):
    for m in list(sys.modules.values()):
        if getattr(m, '__file__', None) and 'tools' in m.__file__ and m.__name__ != 'ghep_canh' and getattr(m, ten, None) is cu: setattr(m, ten, moi)


def chong(D, c, a):      # chồng lớp (màu đã nhân độ đặc, độ đặc) lên D = [màu, độ đặc]
    D[0][:] = D[0] * (1 - a) + c; D[1][:] = 1 - (1 - D[1]) * (1 - a)
def rong(D, x0, y0, x1, y1): b = D[2]; b[:] = [min(b[0], x0), min(b[1], y0), max(b[2], x1), max(b[3], y1)]
def sang(D, e, x, y, k=1., quang=.5):      # như phu() của ảnh động, đổi sang màu + độ đặc
    if k <= .01: return
    m = 12; e = np.pad(np.clip(e * k, 0, 255), ((m, m), (m, m), (0, 0))); x, y = round((x + OX) / 2) - m, round((y + OY) / 2) - m; x0, y0, x1, y1 = max(0, x), max(0, y), min(CO[0], x + e.shape[1]), min(CO[1], y + e.shape[0])
    if x1 <= x0 or y1 <= y0: return
    b = nd.gaussian_filter(e[::2, ::2], (3, 3, 0)); b = np.repeat(np.repeat(b, 2, 0), 2, 1)[:e.shape[0], :e.shape[1]]; s = (slice(y0 - y, y1 - y), slice(x0 - x, x1 - x)); e, b = e[s], b[s]; n = [v[y0:y1, x0:x1] for v in D[:2]]; rong(D, x0, y0, x1, y1)
    l = e.max(-1, keepdims=True); a = np.maximum(.92 * np.clip(l / 200, 0, 1) ** .8, l / 255); chong(n, e, a); g = np.clip(b * quang, 0, 255) / 255; a = g.max(-1, keepdims=True) * .75 + g.mean(-1, keepdims=True) * .25; n[0][:] = np.minimum(n[0] * (1 - g) + 255 * g, 255 * (1 - (1 - n[1]) * (1 - a))); n[1][:] = 1 - (1 - n[1]) * (1 - a)


def mot_lop(P, ds):      # ds: các ('hinh'|'sang', [...]) liền nhau -> một hình
    D = [np.zeros((CO[1], CO[0], 3)), np.zeros((CO[1], CO[0], 1)), [9999, 9999, 0, 0]]; co_ = False
    for loai, v in ds:
        if not v: continue
        co_ = True
        if loai == 'sang': [sang(D, *q) for q in v]; continue
        W = Image.new('RGBA', CO); W.__class__ = Vai; P[0] = W; [f() for f in v]; bb = W.getbbox()
        if bb: a = np.array(W.crop(bb)).astype(float); al = a[..., 3:] / 255; chong([q[bb[1]:bb[3], bb[0]:bb[2]] for q in D[:2]], a[..., :3] * al, al); rong(D, *bb)
    if not co_ or D[2][2] <= D[2][0]: return None
    X_, Y_, x1, y1 = D[2]; a = D[1][Y_:y1, X_:x1]; o = np.dstack([D[0][Y_:y1, X_:x1] / np.maximum(a, 1e-4), a * 255]).clip(0, 255).round().astype(np.uint8); o[o[..., 3] < 7] = 0; im = Image.fromarray(o); bb = im.getbbox(); return (im.crop(bb), (X_ + bb[0]) * 2 - OX, (Y_ + bb[1]) * 2 - OY) if bb else None


def tach(ds):      # hình có gắn .rieng (cây mai...) và mảng SangRieng ghi thành hình riêng để nhiều nhịp dùng chung một hình -> [(các lớp, mờ)]
    o = [([], 1.)]
    for loai, v in ds:
        for q in v:
            if hasattr(q, 'rieng'): o += [([(loai, [q.rieng[0]])], q.rieng[1]), ([], 1.)]
            elif type(q).__name__ == 'SangRieng': o += [([(loai, [(*q[:3], .5, q[4])])], min(1., q[3] / .5)), ([], 1.)]
            elif o[-1][0] and o[-1][0][-1][0] == loai: o[-1][0][-1][1].append(q)
            else: o[-1][0].append((loai, [q]))
    return o
def ghi_nhip(v):
    bo, so, h, tu, den = v; thay('dan', _dan, dan_nho); n = bo.so_nhip(so, h); c0 = bo.canh(so, h, 0); X0, Y0 = c0['nguoi'][2], c0['nguoi'][4]; B, T, CON, R = [], [], {}, []; H = bo.trung(so, h)      # H: [(giây thật, kiểu, giờ người)]
    for i in range(tu, min(n, den)):
        c = bo.canh(so, h, i); key, im, x, yh, dn = c['nguoi'][:5]; ax, ay = bo.neo(c, h); ten = str(key); ox, od, oc = c['dich'][:3]
        if ten not in CON: o = Image.new('RGBA', (O_, O_)); o.paste(im, (AX - round(ax), AY - round(ay))); CON[ten] = o
        T.append(ten); nhom = [[]]; ai = []
        for loai, ds in c['lop']:
            if loai == 'bong': continue
            if loai in ('dich', 'nguoi'): nhom.append([]); ai.append(loai)
            else: nhom[-1].append((loai, ds))
        d_ = od - (6 if h == 'east' else 0); G = {'dich': d_, 'nguoi': dn}; V = []
        for j, ds in enumerate(nhom):
            for ds_, mo in tach(ds):
                r = mot_lop(bo.P, ds_) if ds_ and mo > .02 else None
                if r: V.append((r[0], r[1] + r[0].width - X0, r[2] + r[0].height - Y0, (min(G.values()) - 12 if j == 0 else G[ai[0]] + 3 if j == 1 else max(G.values()) + 14) - Y0, round(mo * 100)))
        B.append(dict(ve=V, nguoi=(x - X0, yh - Y0, dn - Y0), rung=min(10, c['rung'] * .5), toi=c['toi'] * .4)); t = i * DT; g_ = [(t - a, k) for a, k in H if t >= a]; pu = -1
        if g_:      # dáng quái: 0-1 gồng, 2-4 choáng, 5-9 ngã
            w, k = g_[-1]; pu = (0 if w < .06 else 1) if w < .13 else -1 if k == 'nhe' and w > .34 else 2 + int(w / .09) % 3
            if k in ('nga', 'dap') and w >= .07: pu = min(9, 5 + int(w / .13))
        R.append((round(ox - X0), round(d_ - Y0), round(oc) if oc > 3 else 0, 0, pu))
    return B, T, CON, R, n, H
def noi(bo, so, h, K):
    B, T, R = ([x for k in K for x in k[i]] for i in (0, 1, 3)); CON = {a: b for k in K for a, b in k[2].items()}; n, H = K[0][4:]; assert len(B) == n
    duong = [[(p[0] + x, p[1] + y, *p[2:]) for p in [R[max(0, k - j)] for k in range(n)]] for j, (x, y) in enumerate(KEM[h])]; D = sorted((t + .01 + .03 * j, j, m, int(e == len(H) - 1)) for e, ((t, _), m) in enumerate(zip(H, bo.HE_SO[so])) for j in range(4)); assert len(H) == len(bo.HE_SO[so]), (so, len(H))
    print(bo.ten, so, h, 'nhịp', n, 'trúng', [round(a, 2) for a, _ in H], flush=True); return dict(buoc=B, than=T, con=CON, duong=duong, don=D, moc=[max(.1, H[0][0] - .22), H[0][0] + .02, H[-1][0], n * DT])


def xep(bo, so, R):
    anh, ds = {}, []
    for h in HU:
        for b in R[h]['buoc']:
            V = []
            for im, cx, cy, dk, mo in b['ve']:
                k = hashlib.md5(im.tobytes() + str(im.size).encode()).hexdigest()
                if k not in anh: anh[k] = len(ds); ds.append(im)
                V.append((anh[k], cx, cy, dk, mo, 0))
            b['ve'] = V
    cho = [None] * len(ds); W = 4096; x = y = hang = tam = 0; TAM = []
    for i in sorted(range(len(ds)), key=lambda i: (-ds[i].height, -ds[i].width)):
        w, hh = ds[i].size
        if x + w + 2 > W: x = 0; y += hang + 2; hang = 0
        if y + hh + 2 > 4096: TAM.append(y + hang); tam += 1; x = y = hang = 0
        cho[i] = (tam, x, y); x += w + 2; hang = max(hang, hh)
    TAM.append(y + hang)
    for t in range(len(TAM)): T = Image.new('RGBA', (max(cho[i][1] + ds[i].width for i in range(len(ds)) if cho[i][0] == t) + 2, TAM[t] + 2)); [T.paste(ds[i], cho[i][1:]) for i in range(len(ds)) if cho[i][0] == t]; luu(T, f'chien_dau/{bo.tam}{so}_{t}.png')
    print(so, 'hình', len(ds), 'tấm', TAM, flush=True); return [(*cho[i], *ds[i].size) for i in range(len(ds))], len(TAM)


def khung(bo, so, R):      # dáng người từng nhịp -> các khung liền
    g_ = {}; os.makedirs(bo.kho, exist_ok=True)
    for h in HU:
        L = []
        for a in R[h]['than']:
            if L and L[-1][0] == a: L[-1][1] += 1
            else: L.append([a, 1])
        L[-1][1] = min(L[-1][1], 7); T = Image.new('RGBA', (O_ * len(L), O_)); [T.paste(R[h]['con'][a], (i * O_, 0)) for i, (a, c) in enumerate(L)]; T.save(f'{bo.kho}/{so}_{h}.png'); g_[h] = R[h]['gio'] = [round(c * DT, 4) for a, c in L]
    json.dump(g_, open(f'{bo.kho}/{so}.json', 'w'))


def viet(bo, so, R, anh, nt):
    L = lambda a: ', '.join(str(int(round(v))) for v in a); F = lambda a: ', '.join('%.3f' % v for v in a); O = {k: {} for k in ('BUOC', 'VE', 'NGUOI', 'AN', 'RUNG', 'TOI', 'QUAI', 'DANH', 'MOC', 'CHAM')}
    for h in HU:
        r = R[h]; bs = r['buoc']; m = MAT[h]; s = np.r_[0, np.cumsum([len(b['ve']) for b in bs])]; O['BUOC'][m] = f'[{L(s)}]'; O['VE'][m] = f'[{L(x for b in bs for v in b["ve"] for x in v)}]'; O['NGUOI'][m] = f'[{L(x for b in bs for x in b["nguoi"])}]'; O['AN'][m] = f'[{L(0 for b in bs)}]'; O['RUNG'][m] = f'[{", ".join("%.1f" % b["rung"] for b in bs)}]'
        O['TOI'][m] = f'[{L(b["toi"] * 100 for b in bs)}]'; O['QUAI'][m] = '[' + ', '.join('[' + L(x for p in q for x in p) + ']' for q in r['duong']) + ']'; O['DANH'][m] = '[' + ', '.join(f'[{F(e)}]' for e in r['don']) + ']'; O['MOC'][m] = f'[{F(r["moc"])}]'; s = v = 0
        for v, g in enumerate(r['gio']):
            if s + g > r['don'][0][0]: break
            s += g
        O['CHAM'][m] = str(v)
    o = ['extends RefCounted', f'## Do {bo.tep} tự tạo từ ảnh động duyệt chiêu {so} ({bo.TEN[so]}). Điểm duyệt: x về phía trước (ngang) / sang phải (xuống, lên), y xuống màn hình; 1 m = 54.5 ngang, 29.7 sâu, 45.7 cao.',
         '## ANH: tấm, x, y, rộng, cao. VE: mỗi nhịp 0,03 giây từ BUOC[i] tới BUOC[i + 1], mỗi hình 6 số: hình, tâm x, tâm y, chỗ đứng trên đất y, mờ (%), 0. NGUOI: chân người x, y, chỗ đứng y mỗi nhịp.',
         '## QUAI: mỗi vai quái một mảng, mỗi nhịp 5 số: x, chỗ đứng y, cao, góc, dáng (-1 thường, 0-9 trúng đòn). DANH: giây, vai, nhân sát thương, nặng. TOI: trời tối (%). MOC: bắt đầu giữ quái, vào vai xong, đòn kết, hết.', '', f'const SO_TAM := {nt}', f'const ANH := [{L(v for a in anh for v in a)}]']
    o += [f'const {k} := {{' + ', '.join(f'"{m}": {x}' for m, x in v.items()) + '}' for k, v in O.items()] + ['const DON := {"trai": [], "xuong": [], "len": []}      # chieu_vai_chung.gd tự đánh theo DANH']
    open(f'chien_dau/{bo.bang}{so}.gd', 'w', encoding='utf8', newline='\n').write('\n'.join(o) + '\n')


def mot_tam(v):      # xếp tấm người một chiêu, cùng dạng với tools/ghep_chieu.py lam()
        bo, so = v
        gio = json.load(open(f'{bo.kho}/{so}.json')); A = [Image.open(f'{bo.kho}/{so}_{h}.png') for h in HU]; R = [[ImageOps.mirror(f) if h == 'east' else f for f in (a.crop((i * O_, 0, i * O_ + O_, O_)) for i in range(len(gio[h])))] for h, a in zip(HU, A)]; cx = [O_ - 1 - AX, AX, AX]; bb = [(f.getbbox(), cx[r]) for r, fs in enumerate(R) for f in fs]
        nua = max(max(x - b[0], b[2] - x) for b, x in bb) + 2; tr = max(AY - b[1] for b, x in bb) + 2; du = max(b[3] - AY for b, x in bb) + 2; W, H = 2 * nua, tr + du; H += H % 2; cot = 12; mot = -(-max(map(len, R)) // cot); T = Image.new('RGBA', (W * cot, H * 3 * mot))
        for r, fs in enumerate(R):
            for i, f in enumerate(fs): T.paste(f.crop((cx[r] - nua, AY - tr, cx[r] - nua + W, AY - tr + H)), (i % cot * W, (r * mot + i // cot) * H))
        luu(T, f'chien_dau/{bo.ten}_kn{so}.png'); khoi(T, f'chien_dau/{bo.ten}_kn{so}_khoi.png'); print(so, 'ô', (W, H), 'chân', tr, 'tấm', T.size, 'khung', [len(r) for r in R]); return ('\t{cot = %d, mot = %d, cao = %d, chan = %d, gio = {trai = %s, xuong = %s, len = %s}, lech = {trai = Vector2(0, 0), xuong = Vector2(0, 0), len = Vector2(0, 0)}},' % (cot, mot, H, tr, *[gio[h] for h in HU]))
def nguoi(bo):
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(5) as ex: D = list(ex.map(mot_tam, [(bo, so) for so in range(1, 6)]))
    dau = open('chien_dau/tho_riu_kn.gd', encoding='utf8').read().split('\n\t{')[0].replace('tools/ghep_chieu.py', bo.tep); open(f'chien_dau/{bo.ten}_kn.gd', 'w', encoding='utf8', newline='\n').write(dau + '\n' + '\n'.join(D) + '\n]\n')


def bieu_tuong(bo, ten, ds):      # ô chiêu 40 x 40
    for i, a in enumerate(ds):
        a = a.crop(a.getbbox()); k = min(1, 36 / max(a.size)); a = a.resize((max(1, round(a.width * k)), max(1, round(a.height * k))), Image.LANCZOS); x = np.array(a); x[..., 3] = np.where(x[..., 3] > 90, 255, 0); a = Image.fromarray(x); c = Image.new('RGBA', (40, 40), (26, 32, 52, 255)); c.alpha_composite(a, ((40 - a.width) // 2, (40 - a.height) // 2)); c.save(f'ui/hud/{ten}_{i + 1}.png')


def soi(bo, so, h, ks, ra):      # dán lại từ đúng số liệu game sẽ đọc, để so với ảnh động
    z = open(f'chien_dau/{bo.bang}{so}.gd', encoding='utf8').read(); D = {m[1]: json.loads(m[2]) for m in re.finditer(r'const (\w+) := ([\[{].*?[\]}])(?:      #.*)?$', z, re.M)}; m = MAT[h]; n = int(re.search(r'SO_TAM := (\d+)', z)[1]); T = [Image.open(f'chien_dau/{bo.tam}{so}_{i}.png').convert('RGBA') for i in range(n)]; A = np.array(D['ANH']).reshape(-1, 5); gio = np.cumsum(json.load(open(f'{bo.kho}/{so}.json'))[h]); TN = Image.open(f'{bo.kho}/{so}_{h}.png'); cot = -(-len(ks) // 2); V = Image.new('RGB', (cot * 620, 1000))
    from PIL import ImageDraw
    for i, k in enumerate(ks):
        W = Image.new('RGBA', (1100, 860), (120, 128, 118, 255)); X, Y = (330, 620) if h == 'east' else (520, 380 if h == 'south' else 700); b = D['BUOC'][m]; ng = D['NGUOI'][m][3 * k:3 * k + 3]; L = [(v[3], j, v) for j, v in enumerate(np.array(D['VE'][m]).reshape(-1, 6)[b[k]:b[k + 1]])]; L.append((ng[2], 99, None)); L += [(q[5 * k + 1], -1, q[5 * k:5 * k + 5]) for q in D['QUAI'][m]]
        for dk, j, v in sorted(L, key=lambda q: (q[0], q[1])):
            if v is None: f = min(len(gio) - 1, int(np.searchsorted(gio, k * DT + 1e-6, "right"))); _dan(W, TN.crop((f * O_, 0, f * O_ + O_, O_)), X + ng[0] - 2 * AX, Y + ng[1] - 2 * AY)
            elif j == -1: x, y = X + v[0], Y + v[1] - v[2]; ImageDraw.Draw(W).ellipse((x - 18, y - 60, x + 18, y), fill=(90, 60, 120, 255), outline='white' if v[4] >= 0 else 'black')
            else: t, x, y, w, hh = A[v[0]]; _dan(W, T[t].crop((x, y, x + w, y + hh)), X + v[1] - w, Y + v[2] - hh, v[4] / 100)
        V.paste(W.resize((620, 484)).convert('RGB'), (i % cot * 620, i // cot * 500))
    V.save(ra)


def chay(bo, a):
    from concurrent.futures import ProcessPoolExecutor
    if a[0] == 'soi': soi(bo, int(a[1]), a[2], [int(x) for x in a[3].split(',')], a[4]); return
    for so in a[0].split(','):
        if so == 'n': nguoi(bo); continue
        if so == 'i': bo.bieu_tuong(); continue
        so = int(so)
        V = [(bo, so, h, a, a + 24) for h in HU for a in range(0, 240, 24)]
        with ProcessPoolExecutor(int(os.environ.get('NHAN', 9))) as ex: K = list(ex.map(ghi_nhip, V))
        R = {h: noi(bo, so, h, [k for v, k in zip(V, K) if v[2] == h and k[0]]) for h in HU}
        khung(bo, so, R); anh, k = xep(bo, so, R); viet(bo, so, R, anh, k)
