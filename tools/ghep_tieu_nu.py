"""Đưa 5 chiêu phi tiêu nữ (Nhật Sa, phím 1-5) vào game y như ảnh động đã duyệt (tools/gif_chieu_tieu_nu.py), cùng cách làm với trượng nam (tools/ghep_truong_nam.py):
chạy lại ảnh động từng nhịp 0,03 giây nhưng không vẽ, ghi lại mỗi hình hiệu ứng nằm đâu, sâu bao nhiêu, mờ bao nhiêu, chân cô ở đâu, dáng cô từng nhịp, lúc nào quái trúng đòn.
Quái và mọi hình làm từ dáng quái (bóng thật chiêu 5) KHÔNG ghi: trong game là quái thật; chỗ trúng đòn lấy từ lúc quái trong ảnh động chớp trắng / đổi sang dáng trúng đòn.
Ra: chien_dau/kn_tnu<n>_<k>.png (tấm hình), chien_dau/tieu_nu_hu<n>.gd (bảng phát lại + chỗ / lúc trúng đòn + CHAM, MOC),
khung người chien_dau/hoa_tieu4_kn<n>.png (+_khoi) + hoa_tieu4_kn.gd (dáng từng nhịp, xếp bằng lam() của tools/ghep_chieu.py),
chien_dau/kn_tnu_bong.png + tieu_nu_bong.gd (chiêu 5: bóng thật của ma / khỉ / cóc, nhát cắt, chớp), ui/hud/kn_tieu_nu_<n>.png.
python tools/ghep_tieu_nu.py [1,2,3,4,5,b,i]      b: tấm bóng chiêu 5, i: biểu tượng"""
import sys, os, glob, shutil, inspect, types, hashlib; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image
import ghep_dao_nam as gd      # nạp trước: gắn máy ghi vào các tệp ảnh động gốc
import gif_chieu_tieu_nu as n, gif_chieu_tieu_nam as tn, gif_chieu_dao_nam as dn, gif_chieu_dao_nu as gdu, gif_chieu_truong_nam as g
import ghep_con_nu as cn
from nhan_vat_kho import luu

DT = .03; NG, SA, C = n.NG, n.SA, n.C; MAT = cn.MAT; CH = n.CH; GN = n.GN
NEN = [None]; GHI = []; NGUOI = [None]; THAN = [None]; STT = [0]; QUAI = []      # mỗi nhịp: hình hiệu ứng, chân cô, dáng cô, các con quái
HERO = {}; DICH = {}; GIU = []      # id hình -> lật?; id hình quái -> (loại, khung, trúng đòn, chớp); giữ hình sống cho id khỏi trùng


def ghi_dich(im, info): DICH[id(im)] = info; GIU.append(im); return im


# ---- dáng cô: mọi khung đọc từ gen_ai/don_moi/hoa_tieu4/ (nap, kh6_nap ...), lật vẫn là cô
_doc = n.doc
def doc_ghi(p):
    fs = _doc(p)
    for f in fs: HERO[id(f)] = 0; GIU.append(f)
    return fs


n.doc = doc_ghi
# ---- quái: mọi hình làm từ hình quái vẫn là quái (lật, co, mờ, chớp trắng, nhuộm đen làm bóng)
_q, _ng = n.quai, n.nguoi
n.quai = lambda loai, k=0, pu=False: ghi_dich(_q(loai, k, pu), (loai, k, pu, False))
n.nguoi = lambda kieu, i: (lambda r: (ghi_dich(r[0], (-1, kieu, kieu != 'dung' and kieu != 'chay', False)), r[1]))(_ng(kieu, i))
_tp = Image.Image.transpose
def tp_ghi(self, m):
    r = _tp(self, m)
    if id(self) in DICH: ghi_dich(r, DICH[id(self)])
    if id(self) in HERO: HERO[id(r)] = 1 - HERO[id(self)]; GIU.append(r)
    return r


Image.Image.transpose = tp_ghi
for ten_ in ('co', 'hien', '_tan', 'kh6_vang', 'trang', 'nhuom'):
    if not hasattr(n, ten_): continue
    def boc(f, chop=(ten_ == 'trang')):
        def h(a, *x, **k):
            r = f(a, *x, **k)
            if id(a) in DICH: i = DICH[id(a)]; ghi_dich(r, (*i[:3], i[3] or chop))
            return r
        return h
    setattr(n, ten_, boc(getattr(n, ten_)))
_rs = Image.Image.resize
def rs_ghi(self, *a, **k):
    r = _rs(self, *a, **k)
    if id(self) in DICH: ghi_dich(r, DICH[id(self)])
    return r


Image.Image.resize = rs_ghi


def dan_ghi(W, im, x, y, mo=1.):
    if W is not NEN[0]: return
    STT[0] += 1
    if id(im) in DICH: QUAI.append((x + 96, y + 128, gd.KEY[0], DICH[id(im)])); return      # quái: chân ở (48, 64) của ô 96 x 72
    if id(im) in HERO and mo >= .95 and THAN[0] is None:
        THAN[0] = im; NGUOI[0] = (x + 2 * CH[0], y + 2 * CH[1], gd.KEY[0]); return
    GHI.append((im, x + im.width, y + im.height, mo, gd.KEY[0], gd.TAG[0], STT[0]))


for m_ in list(sys.modules.values()):      # mọi tệp ảnh động đã nạp (giua nằm ở gif_chieu_cung_nu ...)
    if getattr(m_, '__name__', '').startswith('gif_chieu') and callable(getattr(m_, 'dan', None)): m_.dan = dan_ghi
n.sorted = gd.sorted_ghi
n.kh6_toi = lambda *a: None      # trời tối của chiêu 5: game tự hạ nắng (_toi_troi)


def don_tu_quai(ds_quai):      # chỗ / lúc trúng đòn: con nào chớp trắng hoặc đổi sang dáng trúng đòn nặng hơn
    R = []; cu = []
    for k, Q in enumerate(ds_quai):
        moi = []
        for x, y, kk, (loai, kh, pu, chop) in Q:
            muc = 0 if not pu else (2 if isinstance(kh, int) and kh >= 5 or kh == 'nga' else 1 if not isinstance(kh, int) or kh >= 2 else 0)      # dáng 0-1: gồng / khựng, chỉ tính khi chớp trắng
            gy = y if kk is None else kk; p = min(cu, key=lambda q: abs(q[0] - x) + abs(q[1] - gy), default=None)
            p = p if p and abs(p[0] - x) + abs(p[1] - gy) < 70 else None
            if (chop and not (p and p[3])) or (p and muc > p[2]) or (p is None and muc > 0 and k > 0): R.append((k * DT, x, gy, muc))
            moi.append((x, gy, muc, chop))
        cu = moi
    G = []      # cùng một con trúng hai lần trong 0,12 giây: gộp
    for e in R:
        if any(abs(e[1] - f[1]) + abs(e[2] - f[2]) < 50 and e[0] - f[0] < .12 for f in G): continue
        G.append(e)
    return G


def ghi(so):
    _, ten, ve = n.CHIEU[so]; n.B.clear(); m = n.nap(so); m = int(m * n.DT / DT) + 2; O, cao = n.KH[so]; R = {}
    for h, rg, X, Y, _ in O:
        if h == 'dau': continue
        P = NEN[0] = gd.NEN[0] = Image.new('RGBA', (rg, cao)); buoc = []; than = []; dq = []; cu = (X, Y, Y)
        for k in range(m):
            GHI.clear(); QUAI.clear(); NGUOI[0] = None; THAN[0] = None; STT[0] = 0
            n.RUNG[h] = 0; ve(P, h, X, Y, k * DT)
            fx, fy, hk = NGUOI[0] or cu; hk = (fy if NGUOI[0] is None or hk is None else cu[2]) if hk is None or not (fy - 10 <= hk <= fy + 160) else hk; cu = (fx, fy, hk); hr = hk - Y      # khóa xếp lớp to (đè lên trước mọi thứ) không phải chỗ đứng
            V = []
            for im, cx, cy, mo, kk, tag, st in GHI:
                if kk is None: dk = 9999
                else:
                    r = kk - Y
                    dk = (hr - 70 if r < -300 else 9996 if r > hr + 200 else int(round(r)))
                V.append((im, cx - X, cy - Y, mo, dk))
            buoc.append(dict(ve=V, nguoi=(fx - X, fy - Y, hr), rung=n.RUNG.get(h, 0), an=int(THAN[0] is None)))
            than.append(THAN[0]); dq.append([(x - X, y - Y, None if kk is None else kk - Y, i) for x, y, kk, i in QUAI])
        D = don_tu_quai(dq)
        if so == '5': M = n.kh6_nap()[2]; D = [(M['khung'] + .02, 0, 0, 1), (M['khung'] + .4, 0, 0, 2)]      # chiêu 5: cả vùng nhật thực cùng trúng
        R[h] = dict(buoc=buoc, than=than, don=[(t, x, y, 3.4 if so == '5' else 2.0, .9 if muc == 2 else .45, 0, 0) for t, x, y, muc in D], ds_don=D)
    return R


def khung_nguoi(so, R):      # dáng cô từng nhịp -> các khung liền (giữ bao nhiêu nhịp), ghi ra để lam() xếp tấm
    gio = {}
    for h in n.HUONG:
        d = f'{GN}game_kn{so}/sach/{h}'; shutil.rmtree(d, ignore_errors=True); os.makedirs(d); T = R[h]['than']; L = []
        for i, a in enumerate(T):
            a = a if a is not None else next((b for b in T[i::-1] if b is not None), None) or next(b for b in T if b is not None)
            if L and L[-1][0] is a: L[-1][1] += 1
            else: L.append([a, 1])
        for i, (a, c) in enumerate(L): a.save(f'{d}/{i:03d}.png')
        gio[h] = [round(c * DT, 4) for a, c in L]
    import json; json.dump(gio, open(f'{GN}game_kn{so}/gio.json', 'w'))
    return gio


def cham_cua(R, gio):      # khung người lúc đòn đầu chạm
    o = {}
    for h in n.HUONG:
        t0 = min([e[0] for e in R[h]['don']] or [1.]); s = 0; i = 0
        for i, gg in enumerate(gio[h]):
            if s + gg > t0: break
            s += gg
        o[MAT[h]] = i
    return o


for _f in (cn.xep, cn.viet):
    s = inspect.getsource(_f)
    for a, b in (('kn_conu', 'kn_tnu'), ('con_nu_hu', 'tieu_nu_hu'), ('ghep_con_nu.py', 'ghep_tieu_nu.py'), ('côn nữ', 'phi tiêu nữ'), ('g.CHIEU[so]', 'n.CHIEU[so]')): s = s.replace(a, b)
    exec(s, globals())


def moc5():      # chiêu 5: mốc giờ cho game (trời tối, bóng lộ, nhát cắt)
    S, L, M = n.kh6_nap(); return [M['vao0'], M['vao1'], M['bong0'], M['khung'], M['het']]


def tam_bong():      # chiêu 5: bóng thật của ma / khỉ / cóc (đen viền vàng, cao gấp 1,4), nhát cắt nhật hoa, chớp loé, đúng như ảnh động
    D = []
    for loai in (0, 1, 2):
        a = _q(loai, 0); a = a.resize((round(a.width * 1.4), round(a.height * 1.4)), Image.NEAREST)
        den = n.kh6_vang(a, 1., (6, 3, 12), .96); vien = n.kh6_vang(a, 1., (255, 205, 96), 1.); w, h_ = round(a.width * 1.08), round(a.height * 1.05)
        T = Image.new('RGBA', (w + 4, h_ + 4)); v2 = vien.resize((w, h_), Image.NEAREST); T.alpha_composite(v2, (2, 2)); T.alpha_composite(den, (2 + (w - a.width) // 2, 2 + h_ - a.height - 1)); D.append(T)
        Tc = Image.new('RGBA', T.size); Tc.alpha_composite(n.kh6_vang(v2, 1., (255, 246, 200), 1.), (2, 2)); Tc.alpha_composite(den, (2 + (w - a.width) // 2, 2 + h_ - a.height - 1)); D.append(Tc)
    cat = [n.co(n.hu('cat', 'nhat_thuc')[k], .42) for k in (1, 2, 3, 4)]; loa = [n.co(n.hu('loa', 'ao_anh')[k], .45) for k in range(1, 9)]
    ds = D + cat + loa; w = max(a.width for a in ds); h_ = max(a.height for a in ds); w += w % 2; h_ += h_ % 2; T = Image.new('RGBA', (w * 6, h_ * 3))
    for i, a in enumerate(ds): T.alpha_composite(a, (i % 6 * w + (w - a.width) // 2, i // 6 * h_ + (h_ - a.height) // 2))
    luu(T, 'chien_dau/kn_tnu_bong.png')
    open('chien_dau/tieu_nu_bong.gd', 'w', encoding='utf8', newline='\n').write(
        'extends RefCounted\n## Do tools/ghep_tieu_nu.py tự tạo: tấm kn_tnu_bong.png 6 cột x 3 hàng, ô %d x %d (điểm ảnh hình). Khung 0-5: bóng ma, bóng ma chớp, bóng khỉ, bóng khỉ chớp, bóng cóc, bóng cóc chớp\n## (chân bóng ở giữa mép dưới ô, cách đáy %d); 6-9 nhát cắt; 10-17 chớp loé.\nconst O := Vector2(%d, %d)\nconst DAY := %d\n'
        % (w, h_, (h_ - D[0].height) // 2 + 2 + 8, w, h_, (h_ - D[0].height) // 2 + 2 + 8))
    print('bóng', T.size, (w, h_))


def bieu_tuong():
    H = n.hu; mo = lambda p: Image.open(p).convert('RGBA')
    ds = [H('cat', 'nhat_thuc')[2], n.tieu(0, True), H('loa', 'ao_anh')[3], H('cung', 'kim_tieu')[2], mo('gen_ai/ket_qua/hoa/nhat_thuc/p_nhat_thuc_0.png')]
    for i, a in enumerate(ds):
        a = a.crop(a.getbbox()); k = min(1, 38 / max(a.size)); a = a.resize((max(1, round(a.width * k)), max(1, round(a.height * k))), Image.LANCZOS); x = np.array(a); x[..., 3] = np.where(x[..., 3] > 100, 255, 0); a = Image.fromarray(x)
        c = Image.new('RGBA', (40, 40), (26, 32, 52, 255)); c.alpha_composite(a, ((40 - a.width) // 2, (40 - a.height) // 2)); c.save(f'ui/hud/kn_tieu_nu_{i + 1}.png')



def nguoi():      # khung người 5 chiêu: tấm chien_dau/hoa_tieu4_kn<n>.png + hoa_tieu4_kn.gd (lam() của tools/ghep_chieu.py)
    import json, ghep_chieu as gc; k = types.SimpleNamespace(CHIEU={}, CH=CH, CH0={h: CH for h in n.HUONG}, doc=_doc)
    for so in '12345': gio = json.load(open(f'{GN}game_kn{so}/gio.json')); k.CHIEU[so] = (f'game_kn{so}', n.CHIEU[so][1], None); setattr(k, 'NHIP' + so, gio)
    gc.BO['hoa_tieu4'] = k; gc.lam('hoa_tieu4')

if __name__ == '__main__':
    Lm = sys.argv[1].split(',') if len(sys.argv) > 1 else list('12345bi')
    GIO = {}
    for so in Lm:
        if so == 'b': tam_bong(); continue
        if so == 'i': bieu_tuong(); continue
        if so == 'n': nguoi(); continue
        R = ghi(so); gio = khung_nguoi(so, R); anh, k = xep(so, R); viet(so, R, anh, k)
        with open(f'chien_dau/tieu_nu_hu{so}.gd', 'a', encoding='utf8', newline='\n') as f:
            f.write(f'## CHAM: khung người lúc đòn đầu chạm. MOC: mốc giờ riêng của chiêu (chiêu 5: trời bắt đầu tối, tối hẳn, bóng lộ, nhát cắt, hết).\nconst CHAM := {{' + ', '.join(f'"{a}": {b}' for a, b in cham_cua(R, gio).items()) + '}\n')
            f.write('const MOC := [' + (', '.join('%.3f' % v for v in moc5()) if so == '5' else '') + ']\n')
        print(so, {h: (len(R[h]['buoc']), max(len(b['ve']) for b in R[h]['buoc']), len(gio[h]), len(R[h]['don'])) for h in n.HUONG}, flush=True)
