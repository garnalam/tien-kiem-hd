"""Đưa 5 chiêu côn nam (phím 1-5) vào game y như ảnh động đã duyệt (tools/gif_chieu_con_nam.py).
Chạy lại ảnh động từng nhịp 0,03 giây nhưng không vẽ: ghi lại mỗi hình hiệu ứng nằm đâu, sâu bao nhiêu, mờ bao nhiêu, người đứng đâu.
Ra: chien_dau/kn_con<n>_<k>.png (tấm hình), chien_dau/con_nam_hu<n>.gd (bảng phát lại + chỗ / lúc trúng đòn), ui/hud/kn_con_nam_<n>.png (ô chiêu).
python tools/ghep_con_nam.py [1,2,3,4,5]      (khung người: python tools/ghep_chieu.py moc_gay_nam)"""
import sys, glob, hashlib, builtins; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image
import gif_chieu_con_nam as g, gif_chieu_cung_nu as gw
from nhan_vat_kho import luu

DT = g.DT; NG, SA, C = g.NG, g.SA, 45.7; MAT = {'east': 'trai', 'south': 'xuong', 'north': 'len'}
GHI = []; KEY = [None]; QUA = [False]; NGUOI = [None]; HERO = set()


def dan_ghi(W, im, x, y, mo=1.):
    if id(im) in HERO: NGUOI[0] = (x + g.CH[0] * 2, y + g.CH[1] * 2, KEY[0]); QUA[0] = True; return
    GHI.append((im, x + im.width, y + im.height, mo, KEY[0], QUA[0]))


def sorted_ghi(v, key=None, **k):
    if v and isinstance(v[0], tuple) and len(v[0]) == 2 and callable(v[0][1]):
        def boc(kk, q):
            def f(): KEY[0] = kk; q(); KEY[0] = None
            return f
        return [(kk, boc(kk, q)) for kk, q in builtins.sorted(v, key=key, **k)]
    return builtins.sorted(v, key=key, **k)


g.dan = gw.dan = dan_ghi; g.sorted = sorted_ghi


# ---------------------------------------------------------------- chỗ / lúc trúng đòn: (giây, x, y điểm duyệt tính từ chân lúc ra chiêu, bán kính m, nhân sát thương, hất tung, kiểu 0 vòng / 1 dọc đường)
def don(so, h, s0, X, Y):
    hx, hy = {'east': (NG, 0), 'south': (0, SA), 'north': (0, -SA)}[h]; p = lambda m, a=0, b=0: (hx * m + a * NG, hy * m + b * SA)
    if so == '1':
        return [(s0[g.Q1] + .25, 0, 0, 2.3, .45, 0, 0), (s0[g.Q2] + .25, 0, 0, 2.6, .55, 0, 0), (s0[g.CHUONG] + .03, 0, 0, g.BAN, 1.3, 2.5, 0)]
    if so == '2':
        T = [s0[i] for i in g.PB]; DAI = [.21, .22, .27]; em = lambda v: min(1, max(0, v)) ** 2 * (3 - 2 * min(1, max(0, v)))
        di = lambda t: .35 * em((t - T[0]) / .2) + .35 * em((t - T[1]) / .2) + .5 * em((t - T[2]) / .25)
        R = [(T[i] + DAI[i] * .6, *p(di(T[i] + DAI[i] * .6) + 1.2), 2.4, (.45, .55, .8)[i], (0, 0, 2.5)[i], 0) for i in range(3)]
        return R + [(T[2] + DAI[2] + .12 + .15 * k, *p(1.2 + 4.0), 2.8, .3, 0, 0) for k in range(4)]
    if so == '3':
        L = [s0[4] + .10, s0[13], s0[22], s0[31]]
        return [(L[i], *p(g.CC[i][0]), 1.4, .4, 2.0 + .5 * (i > 0), 0) for i in range(4)] + [(s0[38] + .05, *p(g.CC[3][0]), 3.8, 1.4, 6.0, 0)]
    mo_ = {}; k = 0
    for ten, n in (g.DOAN4 if so == '4' else g.DOAN5)[h]: mo_[ten] = k; k += n
    T = lambda ten, d=0: s0[mo_[ten] + d]
    if so == '4':
        tam = p(5.5 + (3.0 if h == 'south' else 3.3)); R = [(T('c'), *p(5.2), 1.5, .5, 0, 1), (T('cham'), *tam, 3.6, 1.0, 1.5, 0), (T('c', 2), *p(*{'east': (7.7,), 'south': (7.0, 2.4), 'north': (7.4,)}[h]), 2.2, .8, 5.0, 0)]
        for loai, dx, dy, z, tre in g.NUI4[h]: R.append((T('cham') + tre * .5, tam[0] + dx * NG, tam[1] + dy * SA, 2.6 if loai == 'L' else 2.2, .8 if loai == 'L' else .6, 1.5, 0))
        return R
    tam = p({'east': 6.2, 'south': 8.0, 'north': 6.8}[h]); HIEN = T('a', 2); BAY = HIEN + .75 + .35 + .32 + .36 + .20
    return [(BAY + .07 * (j % 4) + .36 * (j // 4) + .30 + .48, *tam, 3.4, .32, 0, 0) for j in range(8)] + [(T('cham'), *tam, 4.2, 2.2, 4.0, 0)]


def ghi(so):
    don_, ten, ve = g.CHIEU[so]; g.B.clear(); NH = getattr(g, 'NHIP' + so); HERO.clear()
    for h in g.HU:
        f = g.doc(f'gen_ai/don_moi/moc_gay_nam/{don_}/lan30/{h}/*.png'); gg = NH[h]; g.B[h] = (f, gg, [sum(gg[:i]) for i in range(len(gg))]); HERO.update(id(x) for x in f)
    O, cao = g.KH[so]; n = int((max(sum(b[1]) for b in g.B.values()) + g.DUOI[so]) / DT); R = {}
    for h, rg, X, Y, _ in O:
        P = Image.new('RGBA', (rg, cao)); buoc = []
        for k in range(n):
            GHI.clear(); KEY[0] = None; QUA[0] = False; NGUOI[0] = None; ve(P, h, X, Y, k * DT)
            fx, fy, kh = NGUOI[0]; kh = fy if kh is None else kh
            buoc.append(dict(ve=[(im, cx - X, cy - Y, mo, None if kk is None else kk - Y if kk > -10 else 'dat', qua) for im, cx, cy, mo, kk, qua in GHI], nguoi=(fx - X, fy - Y, kh - Y), rung=g.RUNG.get(h, 0)))
        R[h] = dict(buoc=buoc, don=don(so, h, g.B[h][2], X, Y), s0=g.B[h][2])
    return R


def xep(so, R):
    """Hình trùng nhau gộp lại, cắt sát, xếp kệ vào các tấm ≤ 4096 x 4096."""
    anh = {}; ds = []
    for h in R:
        for b in R[h]['buoc']:
            V = []
            for im, cx, cy, mo, kk, qua in b['ve']:
                if mo <= .02: continue
                a = np.array(im.convert('RGBA')); a[a[..., 3] < 128] = 0; a[..., 3] = np.where(a[..., 3] > 0, 255, 0); bb = Image.fromarray(a).getbbox()
                if not bb: continue
                c = Image.fromarray(a).crop(bb); k = hashlib.md5(c.tobytes() + bytes(str(c.size), 'ascii')).hexdigest()
                if k not in anh: anh[k] = len(ds); ds.append(c)
                cx += (bb[0] + bb[2] - im.width); cy += (bb[1] + bb[3] - im.height)      # tâm sau khi cắt (điểm duyệt = 2 điểm hình)
                V.append((anh[k], cx, cy, mo, kk, qua))
            b['ve'] = V
    thu_tu = sorted(range(len(ds)), key=lambda i: -ds[i].height); TAM = []; cho = [None] * len(ds); W = 4096; x = y = hang = 0; tam = 0
    for i in thu_tu:
        w, hh = ds[i].size
        if x + w + 2 > W: x = 0; y += hang + 2; hang = 0
        if y + hh + 2 > 4096: TAM.append(y + hang); tam += 1; x = y = hang = 0
        cho[i] = (tam, x, y); x += w + 2; hang = max(hang, hh)
    TAM.append(y + hang)
    for t_ in range(len(TAM)):
        T = Image.new('RGBA', (max(cho[i][1] + ds[i].width for i in range(len(ds)) if cho[i][0] == t_) + 2, TAM[t_] + 2))
        for i in range(len(ds)):
            if cho[i][0] == t_: T.paste(ds[i], cho[i][1:])
        luu(T, f'chien_dau/kn_con{so}_{t_}.png')
    print(so, 'hình', len(ds), 'tấm', [(W, h_ + 2) for h_ in TAM])
    return [(cho[i][0], cho[i][1], cho[i][2], ds[i].width, ds[i].height) for i in range(len(ds))], len(TAM)


def viet(so, R, anh, n_tam):
    if '--don' in sys.argv:      # chỉ sửa chỗ / lúc trúng đòn
        o = open(f'chien_dau/con_nam_hu{so}.gd', encoding='utf8').read().splitlines(); o = [l for l in o if not l.startswith('const DON')]
        o.append('const DON := {' + ', '.join(f'"{MAT[h]}": [' + ', '.join('[' + ', '.join('%.3f' % x for x in e) + ']' for e in R[h]['don']) + ']' for h in ('east', 'south', 'north')) + '}'); open(f'chien_dau/con_nam_hu{so}.gd', 'w', encoding='utf8', newline='\n').write('\n'.join(o) + '\n'); return
    L = lambda a: ', '.join(str(int(round(v))) for v in a)
    o = ['extends RefCounted', f'## Do tools/ghep_con_nam.py tự tạo từ ảnh động duyệt chiêu {so} côn nam ({g.CHIEU[so][1]}). Điểm duyệt: x về phía trước (ngang) / sang phải (xuống, lên), y xuống màn hình; 1 m = {NG} ngang, {SA} sâu, {C} cao.',
         '## ANH: tấm, x, y, rộng, cao của từng hình. VE[hướng]: mỗi nhịp 0,03 giây từ BUOC[i] tới BUOC[i + 1], mỗi hình 6 số: hình, tâm x, tâm y (điểm duyệt), chỗ đứng trên đất y (9999: sát người phía sau, 9998: phía trước, 9997: nằm đất), mờ (%), ',
         '## NGUOI[hướng]: chân người x, y, chỗ đứng trên đất y mỗi nhịp. DON[hướng]: giây, x, y, bán kính m, nhân sát thương, hất tung, kiểu (0 vòng, 1 dọc đường).', '',
         f'const SO_TAM := {n_tam}', f'const ANH := [{L(v for a in anh for v in a)}]']
    for ten in ('BUOC', 'VE', 'NGUOI', 'RUNG', 'DON'):
        d = []
        for h in ('east', 'south', 'north'):
            r = R[h]; bs = r['buoc']
            if ten == 'BUOC': s = [0]; [s.append(s[-1] + len(b['ve'])) for b in bs]; v = f'[{L(s)}]'
            elif ten == 'VE': v = f'[{L(x for b in bs for i, cx, cy, mo, kk, qua in b["ve"] for x in (i, cx, cy, (9998 if qua else 9999) if kk is None else 9997 if kk == "dat" else kk, mo * 100, 0))}]'
            elif ten == 'NGUOI': v = f'[{L(x for b in bs for x in b["nguoi"])}]'
            elif ten == 'RUNG': v = f'[{", ".join("%.1f" % b["rung"] for b in bs)}]'
            else: v = '[' + ', '.join('[' + ', '.join('%.3f' % x for x in e) + ']' for e in r['don']) + ']'
            d.append(f'"{MAT[h]}": {v}')
        o.append(f'const {ten} := {{' + ', '.join(d) + '}')
    open(f'chien_dau/con_nam_hu{so}.gd', 'w', encoding='utf8', newline='\n').write('\n'.join(o) + '\n')


def bieu_tuong():
    K = g.KQ; mo = lambda p: Image.open(K + p).convert('RGBA'); dau = lambda p: Image.open(sorted(glob.glob(K + p + '/*.png'))[0]).convert('RGBA')
    def hop(a, m=36): a = a.crop(a.getbbox()); k = min(1, m / max(a.size)); return a.resize((max(1, round(a.width * k)), max(1, round(a.height * k))), Image.LANCZOS if k < 1 else 0)
    for i, a in enumerate([dau('van_go/song_thu0'), dau('canh_tung/canh_tan1'), mo('coc_go/tru1.png'), mo('chu_son/dinhL3_0.png'), mo('hau_vuong/dungA/south.png')]):
        a = hop(a, 37 if i == 4 else 36); x = np.array(a); x[..., 3] = np.where(x[..., 3] > 110, 255, 0); a = Image.fromarray(x)
        c = Image.new('RGBA', (40, 40), (26, 32, 52, 255)); c.alpha_composite(a, ((40 - a.width) // 2, (40 - a.height) // 2)); c.save(f'ui/hud/kn_con_nam_{i + 1}.png')


if __name__ == '__main__':
    for so in (sys.argv[1].split(',') if len(sys.argv) > 1 else '12345'):
        R = ghi(so); anh, n = xep(so, R); viet(so, R, anh, n)
        print(so, {h: (len(R[h]['buoc']), max(len(b['ve']) for b in R[h]['buoc'])) for h in R})
    bieu_tuong()
