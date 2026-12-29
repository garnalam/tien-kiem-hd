"""Đưa 5 chiêu côn nữ (phím 1-5) vào game y như ảnh động đã duyệt (tools/gif_chieu_con_nu.py), cùng cách làm với côn nam (tools/ghep_con_nam.py).
Chạy lại ảnh động từng nhịp 0,03 giây nhưng không vẽ: ghi lại mỗi hình hiệu ứng nằm đâu, sâu bao nhiêu, mờ bao nhiêu, người đứng đâu.
Ra: chien_dau/kn_conu<n>_<k>.png (tấm hình), chien_dau/con_nu_hu<n>.gd (bảng phát lại + chỗ / lúc trúng đòn), ui/hud/kn_con_nu_<n>.png (ô chiêu).
python tools/ghep_con_nu.py [1,2,3,4,5]      (khung người: python tools/ghep_chieu.py moc_gay)
Độ sâu mỗi hình: chỗ đứng trên đất y (điểm duyệt), hoặc 9999 = sát sau lưng người, 9996 = nổi trước mọi thứ (đè lên cả quái đứng trước)."""
import sys, glob, hashlib, builtins; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image
import gif_chieu_con_nu as g, gif_chieu_cung_nu as gw
from nhan_vat_kho import luu

DT = g.DT; NG, SA, C = g.NG, g.SA, g.C; MAT = {'east': 'trai', 'south': 'xuong', 'north': 'len'}
GHI = []; KEY = [None]; QUA = [False]; NGUOI = [None]; AN = [False]; HERO = set(); MOI = set()


def _nguoi(im):      # hình người: dáng của hướng này, hoặc (chiêu 5) dáng hướng khác cô quay sang khi lướt quanh địch
    if id(im) in HERO: return 1
    if id(im) in MOI or any(id(v[0]) == id(im) for k, v in g._hh.items() if isinstance(k, tuple)): return 2
    return 0


def dan_ghi(W, im, x, y, mo=1.):
    n = _nguoi(im)
    if n: NGUOI[0] = (x + g.CH[0] * 2, y + g.CH[1] * 2, KEY[0]); QUA[0] = True
    if n == 1: return
    if n == 2: AN[0] = True      # dáng quay hướng khác: hiện bằng lớp hiệu ứng, giấu người trong game
    GHI.append((im, x + im.width, y + im.height, mo, KEY[0], QUA[0]))


def dan1_ghi(W, im, x, y, mo=1.):      # hình vẽ không nhân đôi: thu nửa cho đúng cỡ điểm ảnh trong game
    h = im.resize((max(1, im.width // 2), max(1, im.height // 2)), Image.BOX)
    GHI.append((h, x + im.width / 2, y + im.height / 2, mo, KEY[0], QUA[0]))


def sorted_ghi(v, key=None, **k):
    if v and isinstance(v[0], tuple) and len(v[0]) == 2 and callable(v[0][1]):
        def boc(kk, q):
            def f(): KEY[0] = kk; q(); KEY[0] = None
            return f
        return [(kk, boc(kk, q)) for kk, q in builtins.sorted(v, key=key, **k)]
    return builtins.sorted(v, key=key, **k)


g.dan = gw.dan = dan_ghi; g.dan1 = dan1_ghi; g.sorted = sorted_ghi
g.CHEO1[0] = 0.; g.NGHIENG4[0] = 1.5 / 3.6      # trong game quái đứng đúng đường nhắm (ảnh động duyệt đặt địch lệch phải cho khỏi che mặt cô)


# ---------------------------------------------------------------- chỗ / lúc trúng đòn: (giây, x, y điểm duyệt tính từ chân lúc ra chiêu, bán kính m, nhân sát thương, hất tung, kiểu 0 vòng / 1 dọc đường)
def don(so, h, s0):
    hx, hy = g.HG[h]; lx, ly = (0, 1) if hx else (1, 0)
    p = lambda m, l=0.: (hx * m * NG + lx * l * NG, hy * m * SA + ly * l * SA)
    if so == '1':
        BAN = s0[32]; DEN = BAN + .42; VO = DEN + .5; XA = 4.2 if hx else 6.0; o = p(XA)
        return [(BAN + .21, *o, 1.3, .4, 0, 1)] + [(DEN + .12 * k, *o, 1.9, .22, 0, 0) for k in range(4)] + [(VO + .02, *o, 2.7, 1.3, 3.0, 0)]
    if so == '2':
        F = 2.3 if hx else 1.8; DAP = F + (3.2 if hx else 2.6)
        return [(s0[3], *p(F), 1.3, .3, 0, 0), (s0[14], *p(F), 2.0, .5, 2.0, 0), (s0[32], *p(DAP + .6), 2.8, 1.4, 3.0, 0)]
    if so == '3':
        LAO = 1.4 if hx else 1.0; ED = LAO + (2.4 if hx else 4.6)
        return [(s0[k] + .08, *p(ED), 1.7, .25, 0, 0) for k in (3, 5, 7, 9, 11, 13)] + [(s0[15] + .08, *p(ED), 1.9, .45, 0, 0), (s0[24] + .3, *p(ED), 2.6, 1.6, 2.5, 0)]
    if so == '4':
        ED, EL = (4.0, 0) if hx else (3.6, 1.5)
        return [(s0[3], *p(ED), 1.9, .5, 0, 0), (s0[9], *p(ED), 2.0, .6, 0, 0), (s0[18], *p(ED), 2.7, 1.4, 3.0, 0)]
    TS, TB = s0[6], s0[7]; BUOC = (TB - TS - .06) / 7; CU = [s0[4]] + [TS + .05 + j * BUOC for j in range(7)]
    return [(c, *p(g.D5), 1.6, .22, 0, 0) for c in CU] + [(s0[16] + .12, *p(g.D5), 2.9, 2.0, 3.0, 0)]


def ghi(so):
    don_, ten, ve = g.CHIEU[so]; g.B.clear(); NH = getattr(g, 'NHIP' + so)
    for h in g.HU:
        f = g.doc(f'gen_ai/don_moi/moc_gay/{don_}/lan30/{h}/*.png'); gg = NH[h]; assert len(gg) == len(f), (so, h); g.B[h] = (f, gg, [sum(gg[:i]) for i in range(len(gg))])
    O, cao = g.KH[so]; n = int((max(sum(b[1]) for b in g.B.values()) + g.DUOI[so]) / DT); R = {}
    for h, rg, X, Y, _ in O:
        P = Image.new('RGBA', (rg, cao)); buoc = []; HERO.clear(); HERO.update(id(x) for x in g.B[h][0]); MOI.clear(); MOI.update(id(x) for e in g.HU if e != h for x in g.B[e][0])
        for k in range(n):
            GHI.clear(); KEY[0] = None; QUA[0] = False; NGUOI[0] = None; AN[0] = False; g.NEN[0] = None; ve(P, h, X, Y, k * DT)
            fx, fy, kh = NGUOI[0]
            if so == '3': kh = fy      # chiêu 3 xếp theo độ lệch so với chân cô
            elif so != '5' or kh is None: kh = g.NEN[0] if g.NEN[0] is not None else fy
            V = []
            for im, cx, cy, mo, kk, qua in GHI:
                if kk is None: dk = 9996 if qua else 9999
                elif so == '3': dk = kk + fy - Y
                elif kk >= 1e8: dk = 9996
                else: dk = kk - Y
                V.append((im, cx - X, cy - Y, mo, dk))
            buoc.append(dict(ve=V, nguoi=(fx - X, fy - Y, kh - Y), rung=g.RUNG.get(h, 0), an=int(AN[0])))
        R[h] = dict(buoc=buoc, don=don(so, h, g.B[h][2]))
    return R


def xep(so, R):
    """Hình trùng nhau gộp lại, cắt sát, xếp kệ vào các tấm ≤ 4096 x 4096."""
    anh = {}; ds = []
    for h in R:
        for b in R[h]['buoc']:
            V = []
            for im, cx, cy, mo, dk in b['ve']:
                if mo <= .02: continue
                a = np.array(im.convert('RGBA')); a[a[..., 3] < 128] = 0; a[..., 3] = np.where(a[..., 3] > 0, 255, 0); bb = Image.fromarray(a).getbbox()
                if not bb: continue
                c = Image.fromarray(a).crop(bb); k = hashlib.md5(c.tobytes() + bytes(str(c.size), 'ascii')).hexdigest()
                if k not in anh: anh[k] = len(ds); ds.append(c)
                cx += (bb[0] + bb[2] - im.width); cy += (bb[1] + bb[3] - im.height)      # tâm sau khi cắt (điểm duyệt = 2 điểm hình)
                V.append((anh[k], cx, cy, dk, mo))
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
        luu(T, f'chien_dau/kn_conu{so}_{t_}.png')
    print(so, 'hình', len(ds), 'tấm', [(W, h_ + 2) for h_ in TAM])
    return [(cho[i][0], cho[i][1], cho[i][2], ds[i].width, ds[i].height) for i in range(len(ds))], len(TAM)


def viet(so, R, anh, n_tam):
    L = lambda a: ', '.join(str(int(round(v))) for v in a)
    o = ['extends RefCounted', f'## Do tools/ghep_con_nu.py tự tạo từ ảnh động duyệt chiêu {so} côn nữ ({g.CHIEU[so][1]}). Điểm duyệt: x về phía trước (ngang) / sang phải (xuống, lên), y xuống màn hình; 1 m = {NG} ngang, {SA} sâu, {C} cao.',
         '## ANH: tấm, x, y, rộng, cao của từng hình. VE[hướng]: mỗi nhịp 0,03 giây từ BUOC[i] tới BUOC[i + 1], mỗi hình 6 số: hình, tâm x, tâm y (điểm duyệt), chỗ đứng trên đất y (9999: sát người phía sau, 9996: nổi trước mọi thứ), mờ (%), 0.',
         '## NGUOI[hướng]: chân người x, y, chỗ đứng trên đất y mỗi nhịp. AN[hướng]: 1 = giấu người (dáng đang hiện bằng lớp hình). DON[hướng]: giây, x, y, bán kính m, nhân sát thương, hất tung, kiểu (0 vòng, 1 dọc đường).', '',
         f'const SO_TAM := {n_tam}', f'const ANH := [{L(v for a in anh for v in a)}]']
    for ten in ('BUOC', 'VE', 'NGUOI', 'AN', 'RUNG', 'DON'):
        d = []
        for h in ('east', 'south', 'north'):
            r = R[h]; bs = r['buoc']
            if ten == 'BUOC': s = [0]; [s.append(s[-1] + len(b['ve'])) for b in bs]; v = f'[{L(s)}]'
            elif ten == 'VE': v = f'[{L(x for b in bs for i, cx, cy, dk, mo in b["ve"] for x in (i, cx, cy, dk, mo * 100, 0))}]'
            elif ten == 'NGUOI': v = f'[{L(x for b in bs for x in b["nguoi"])}]'
            elif ten == 'AN': v = f'[{L(b["an"] for b in bs)}]'
            elif ten == 'RUNG': v = f'[{", ".join("%.1f" % b["rung"] for b in bs)}]'
            else: v = '[' + ', '.join('[' + ', '.join('%.3f' % x for x in e) + ']' for e in r['don']) + ']'
            d.append(f'"{MAT[h]}": {v}')
        o.append(f'const {ten} := {{' + ', '.join(d) + '}')
    open(f'chien_dau/con_nu_hu{so}.gd', 'w', encoding='utf8', newline='\n').write('\n'.join(o) + '\n')


def bieu_tuong():
    K = g.KQ; mo = lambda p: Image.open(K + p).convert('RGBA'); khung = lambda p, i: Image.open(sorted(glob.glob(K + p + '/*.png'))[i]).convert('RGBA')
    def hop(a, m=36): a = a.crop(a.getbbox()); k = min(1, m / max(a.size)); return a.resize((max(1, round(a.width * k)), max(1, round(a.height * k))), Image.LANCZOS if k < 1 else 0)
    for i, a in enumerate([khung('phong_diep/xoay', 3), mo('mau_don/hoa.png'), mo('thien_cham/kim.png').rotate(-45, Image.NEAREST, expand=True), khung('loan_con/re_bung', 6), khung('huyet_hoa/no', 1)]):
        a = hop(a, 38 if i == 2 else 36); x = np.array(a); x[..., 3] = np.where(x[..., 3] > 110, 255, 0); a = Image.fromarray(x)
        c = Image.new('RGBA', (40, 40), (26, 32, 52, 255)); c.alpha_composite(a, ((40 - a.width) // 2, (40 - a.height) // 2)); c.save(f'ui/hud/kn_con_nu_{i + 1}.png')


if __name__ == '__main__':
    for so in (sys.argv[1].split(',') if len(sys.argv) > 1 else '12345'):
        R = ghi(so); anh, n = xep(so, R); viet(so, R, anh, n)
        print(so, {h: (len(R[h]['buoc']), max(len(b['ve']) for b in R[h]['buoc']), sum(b['an'] for b in R[h]['buoc'])) for h in R})
    bieu_tuong()
