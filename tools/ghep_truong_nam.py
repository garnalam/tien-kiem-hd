"""Đưa 5 chiêu trượng nam (Giang Trạm, phím 1-5) vào game y như ảnh động đã duyệt (tools/gif_chieu_truong_nam.py), cùng cách làm với côn nữ (tools/ghep_con_nu.py).
Chạy lại ảnh động từng nhịp 0,03 giây nhưng không vẽ: ghi lại mỗi hình hiệu ứng nằm đâu, sâu bao nhiêu, mờ bao nhiêu (cóc và bạn trong ảnh động thì bỏ: trong game là quái thật).
Ra: chien_dau/kn_trnam<n>_<k>.png (tấm hình), chien_dau/truong_nam_hu<n>.gd (bảng phát lại + chỗ / lúc trúng đòn), ui/hud/kn_truong_nam_<n>.png (ô chiêu).
python tools/ghep_truong_nam.py [1,2,3,4,5]      (khung người: python tools/ghep_chieu.py thuy_truong)
Chiêu 4 Che Cho Bạn: trong game chưa có đồng đội nên khiên bọc chính người ra chiêu (BAN4 = 0)."""
import sys, glob, builtins, hashlib; sys.path.insert(0, "tools")
import numpy as np
from PIL import Image
import gif_chieu_truong_nam as g, gif_chieu_cung_nu as gw, ghep_con_nu as cn

DT = g.DT; NG, SA, C = g.NG, g.SA, g.C; MAT = cn.MAT
GHI = []; KEY = [None]; QUA = [False]; NGUOI = [None]; HERO = set(); BO_QUA = set()
COC = ((24, 31, 69, 66), (27, 31, 72, 66))


def dan_ghi(W, im, x, y, mo=1.):
    if id(im) in BO_QUA: return
    if id(im) in HERO: NGUOI[0] = (x + g.CH[0] * 2, y + g.CH[1] * 2, KEY[0]); QUA[0] = True; return
    GHI.append((im, x + im.width, y + im.height, mo, KEY[0], QUA[0]))


_day = g.day
def day_ghi(P, a, x, y, mo=1., bb=None):      # cóc: quái thật trong game, không ghi
    if bb in COC: return
    _day(P, a, x, y, mo, bb)


g.dan = gw.dan = dan_ghi; g.day = day_ghi; g.sorted = cn.sorted_ghi; g.BAN4[0] = 0.
cn.KEY = KEY      # sorted_ghi của côn nữ ghi khóa vào KEY của nó: dùng chung


# chỗ / lúc trúng đòn: (giây, x, y điểm duyệt tính từ chân, bán kính m (kiểu 1: nửa bề rộng), nhân sát thương, hất tung, kiểu 0 vòng / 1 dọc đường)
def don(so, h, s0):
    hx, hy = g.HG[h]; k_ = 1 if hx else g.DOC
    p = lambda d, l=0.: ((d * NG, l * SA) if hx else (l * NG * (hy or 1), hy * d * SA))
    if so == '1':
        tp, tt = s0[g.PHONG], s0[g.THU]; o = p(g.XA[h])
        return [(tp + .18, *o, .9, .45, 0, 1), (tp + .45, *o, 1.0, .3, 0, 1), (tp + .7, *o, 1.0, .3, 0, 1), (tp + .95, *o, 1.0, .3, 0, 1),      # dòng kim: trúng cả dọc đường
                (tt + .05, *o, 1.8, 1.0, 1.5, 0), (tt + .5, *o, 2.2, .25, 0, 0), (tt + .85, *o, 2.2, .25, 0, 0)]
    if so == '2':
        ta, tv = s0[g.HA], s0[g.VO]; o = p(g.DAI * k_)
        return [(ta + .25, *o, 1.4, .5, 0, 1), (ta + .7, *o, 1.4, .3, 0, 1), (ta + 1.1, *o, 1.4, .3, 0, 1), (tv + .05, *o, 1.6, 1.4, 1.8, 1)]
    if so == '3':
        tp, tn, tv = s0[g.PHUN], s0[g.NHAC], s0[g.VO3]; R = []
        for d, l, tre in g.DICH3:
            o = p(d * k_, l); R += [(tp + tre + .42, *o, 1.6, .3, 0, 0), (tn + .1, *o, 1.6, .3, 1.0, 0), (tv + tre * .4, *o, 2.0, 1.4, 2.0, 0)]
        return R
    if so == '4':
        return [(s0[g.GO4] + .05, 0., 0., 1.5, .2, 0, 0), (s0[g.BUNG4] + .05, 0., 0., 3.2, 1.3, 2.0, 0)]
    D, te, ta = g._nap5(h, s0); tv = ta + .08; R = []
    for V, sl, sd, t0, v, z, hit, cao in D:
        R += [(ti, *p(g.DICH5[j][0] * k_, g.DICH5[j][1]), 1.3, .35, 0, 0) for ti, j in hit]
    t3, v3 = D[2][3], D[2][4]
    R += [(t3 + 300 / v3 + .1, *p(df * k_, dl), 1.4, .3, 1.2, 0) for df, dl in g.DICH5]
    R.append((tv + .12, *p(8.5 * k_), 2.6, 2.0, 3.0, 1))
    return sorted(R)


def ghi(so):
    don_, ten, ve = g.CHIEU[so]; g.B.clear(); g._ht.clear(); NH = getattr(g, 'NHIP' + so)
    for h in g.HU:
        f = g.doc(f'gen_ai/don_moi/thuy_truong/{don_}/lan30/{h}/*.png'); gg = NH[h]; assert len(gg) == len(f), (so, h); g.B[h] = (f, gg, [sum(gg[:i]) for i in range(len(gg))])
    g._nap4(); BO_QUA.clear(); BO_QUA.update(id(v[0]) for v in g._ban.values())
    O, cao = g.KH[so]; n = int((max(sum(b[1]) for b in g.B.values()) + g.DUOI[so]) / DT); R = {}
    for h, rg, X, Y, _ in O:
        P = Image.new('RGBA', (rg, cao)); buoc = []; HERO.clear(); HERO.update(id(x) for x in g.B[h][0])
        for k in range(n):
            GHI.clear(); KEY[0] = None; QUA[0] = False; NGUOI[0] = None; ve(P, h, X, Y, k * DT)
            fx, fy, kh = NGUOI[0]; kh = fy if kh is None else kh
            V = [(im, cx - X, cy - Y, mo, (9996 if qua else 9999) if kk is None else kk - Y) for im, cx, cy, mo, kk, qua in GHI]
            buoc.append(dict(ve=V, nguoi=(fx - X, fy - Y, kh - Y), rung=g.RUNG.get(h, 0), an=0))
        R[h] = dict(buoc=buoc, don=don(so, h, g.B[h][2]))
    return R


def bieu_tuong():
    K = g.KQ; mo = lambda p: Image.open(K + p).convert('RGBA'); khung = lambda p, i: Image.open(sorted(glob.glob(K + p + '/*.png'))[i]).convert('RGBA')
    def hop(a, m=36): a = a.crop(a.getbbox()); k = min(1, m / max(a.size)); return a.resize((max(1, round(a.width * k)), max(1, round(a.height * k))), Image.LANCZOS if k < 1 else 0)
    for i, a in enumerate([khung('mua_nguoc/trung', 3), khung('hoi_tho/sang', 2), khung('bot_khi/cum', 2), khung('che_ban/vom4', 3), mo('hai_trieu/lon_east.png')]):
        a = hop(a, 38); x = np.array(a); x[..., 3] = np.where(x[..., 3] > 110, 255, 0); a = Image.fromarray(x)
        c = Image.new('RGBA', (40, 40), (26, 32, 52, 255)); c.alpha_composite(a, ((40 - a.width) // 2, (40 - a.height) // 2)); c.save(f'ui/hud/kn_truong_nam_{i + 1}.png')


# xếp tấm hình và viết bảng: chép mã của côn nữ, chỉ đổi tên tệp (không đụng tệp của côn nữ)
import inspect
for _f in (cn.xep, cn.viet):
    exec(inspect.getsource(_f).replace('kn_conu', 'kn_trnam').replace('con_nu_hu', 'truong_nam_hu').replace('ghep_con_nu.py', 'ghep_truong_nam.py').replace('côn nữ', 'trượng nam'), globals())
from nhan_vat_kho import luu


if __name__ == '__main__':
    for so in (sys.argv[1].split(',') if len(sys.argv) > 1 else '12345'):
        R = ghi(so); anh, n = xep(so, R); viet(so, R, anh, n)
        print(so, {h: (len(R[h]['buoc']), max(len(b['ve']) for b in R[h]['buoc'])) for h in R})
    bieu_tuong()
