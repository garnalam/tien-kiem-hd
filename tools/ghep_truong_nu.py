"""Đưa 5 chiêu trượng nữ (Nguyệt Triều, phím 1-5) vào game y như ảnh động đã duyệt (tools/gif_chieu_truong_nu.py), cùng cách làm với trượng nam (tools/ghep_truong_nam.py).
Ra: chien_dau/kn_trnu<n>_<k>.png (tấm hình), chien_dau/truong_nu_hu<n>.gd (bảng phát lại + chỗ / lúc trúng đòn + các mốc giờ MOC), chien_dau/kn_trnu_vo.png (quái hóa nước vỡ tan, chiêu 5), ui/hud/kn_truong_nu_<n>.png.
python tools/ghep_truong_nu.py [1,2,3,4,5]      (khung người: python tools/ghep_chieu.py thuy_truong_nu)
Khác ảnh động: cóc là quái thật nên không ghi; chiêu 4 bỏ viên độc cóc phun; chiêu 5 phần quái hóa nước rồi vỡ do chieu_truong_nu.gd làm trên chính con quái đứng trong trận.
Độ sâu thêm một kiểu: hình nằm trên mặt đất (vũng nước, trận pháp) ghi chỗ đứng = mép trên của hình, cả hình nằm dưới mặt đất nên shader kéo về đúng mặt đất, quái đứng trên nó luôn ở trước."""
import sys, glob, inspect, hashlib; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image
import gif_chieu_truong_nu as n, gif_chieu_truong_nam as g, gif_chieu_cung_nu as gw, ghep_con_nu as cn
from nhan_vat_kho import luu

DT = n.DT; NG, SA, C, CH = n.NG, n.SA, n.C, n.CH; MAT = cn.MAT
GHI = []; KEY = [None]; QUA = [False]; NGUOI = [None]; AN = [0]; SO = ['']; HERO = set(); MOI = {}; TAM = [None]


def dan_ghi(W, im, x, y, mo=1.):
    if id(im) in HERO: NGUOI[0] = (x + CH[0] * 2, y + CH[1] * 2, KEY[0]); QUA[0] = True; return
    if id(im) in MOI:      # chiêu 3: cô đang chìm / trồi lên, hình cắt ngang mặt nước
        s = MOI[id(im)][1]; NGUOI[0] = (x + CH[0] * 2, y + CH[1] * 2 - 2 * s, KEY[0]); QUA[0] = True; AN[0] = 1
    elif SO[0] == '5' and KEY[0] is not None:      # chiêu 5: nữ thần, ảnh 160 x 192 chân ở hàng 185
        NGUOI[0] = (x + im.width, y + 185 * n.ZN5 * 2, None); QUA[0] = True; AN[0] = 1
    GHI.append((im, x + im.width, y + im.height, mo, KEY[0], QUA[0]))


_day, _hu, _chim = g.day, n.hu, n.chim
def day_ghi(P, a, x, y, mo=1., bb=None):      # có bb = quái trong ảnh động: không ghi
    if bb is None: _day(P, a, x, y, mo)


def hu_ghi(ten, bo='mua_nguoc'): return [Image.new('RGBA', (4, 4))] * 12 if ten == 'doc_bay' else _hu(ten, bo)


def chim_ghi(a, s):
    if round(s) <= 0: return a
    b = _chim(a, s)
    if b is not None: MOI[id(b)] = (b, max(0, min(CH[1], round(s))))      # giữ ảnh lại cho id không bị dùng lại
    return b


n.dan = gw.dan = g.dan = dan_ghi; n.day = day_ghi; n.hu = hu_ghi; n.chim = chim_ghi; n.sorted = cn.sorted_ghi
cn.KEY = KEY      # sorted_ghi của côn nữ ghi khóa vào KEY của nó: dùng chung


# chỗ / lúc trúng đòn: (giây, x, y điểm duyệt tính từ chân, bán kính m (kiểu 1: nửa bề rộng), nhân sát thương, hất tung, kiểu 0 vòng / 1 dọc đường)
def don(so, h, s0):
    hx, hy = n.HG[h]; k_ = 1 if hx else n.DOC
    p = lambda d, l=0.: ((d * NG, l * SA) if hx else (l * NG * (hy or 1), hy * d * SA))
    if so == '1':
        tv = s0[n.VO]; o = p(6.9 * k_, -.2)
        return [(tv - .12, *o, 1.2, .5, 0, 1), (tv + .02, *o, 2.6, 1.6, 2.5, 0), (tv + .28, *o, 4.2, .6, 0, 0)]
    if so == '2':
        ta, td, tv = s0[19], s0[n.DONG2], s0[n.VO2]; o = p((6.4 + n.LUI2[h]) * k_, -.1)
        return [(ta - .3, *o, 1.6, .4, 0, 1), (ta, *o, 2.4, .5, 0, 0), (td + .03, *o, 2.6, .3, 0, 0), (tv + .02, *o, 2.8, 1.6, 2.8, 0)]
    if so == '3':
        return [(s0[n.GO3] + .03, 0., 0., 1.5, .2, 0, 0), (s0[n.TUONG3] + .2, 0., 0., 1.8, .3, 0, 0), (s0[n.VO3] + .03, 0., 0., 3.6, 2.2, 3.0, 0)]
    if so == '4':
        return [(s0[n.THA4] + .07 * j + .34, *p(d * k_ * n.XA4[h], l), 2.0, .85, 2.0, 0) for j, (d, l) in enumerate(n.DICH4)]
    th = s0[n.LO5] + .2; return [(th + .9, *p(n.TAM5 * k_), 3.3, .3, 0, 0)]      # ánh trăng chạm; cú vỡ tan do chieu_truong_nu.gd


def moc(so, s0):      # các mốc giờ game cần thêm
    if so == '1': return [s0[n.DAY], s0[n.VO]]                        # trăng bắt đầu bay, trăng vỡ
    if so == '2': return [s0[19], s0[n.VO2]]                          # sóng trùm, sóng vỡ: kẹt giữa hai mốc này
    if so == '3': return [s0[n.CHIM3], s0[n.TUONG3], s0[n.LEN3], s0[n.VO3]]
    if so == '4': return [s0[n.MOC4[0]], s0[n.THA4]]
    if so == '5': th = s0[n.LO5] + .2; tr = th + .65; tx = tr + 1.1 + .36; return [tr + .35, tx, tx + .85, s0[n.VE5]]      # bắt đầu hóa nước, bắt đầu vỡ, nữ thần tan, bắt đầu vẽ trận
    return []


def xa(so, h):      # chỗ rơi của chiêu cách cô bao nhiêu m (theo hướng chính): trong game dời theo chỗ địch đứng
    k_ = 1 if n.HG[h][0] else n.DOC; return {'1': 6.9, '2': 6.4 + n.LUI2[h], '3': 0, '4': 6.2 * n.XA4[h], '5': n.TAM5}[so] * k_


def ghi(so):
    don_, ten, ve = n.CHIEU[so]; SO[0] = so; n.B.clear(); MOI.clear(); NH = getattr(n, 'NHIP' + so); D5 = n.DICH5; n.DICH5 = []
    for h in n.HU:
        f = n.doc(f'gen_ai/don_moi/thuy_truong_nu/{don_}/lan30/{h}/*.png'); gg = NH[h]; assert len(gg) == len(f), (so, h); n.B[h] = (f, gg, [sum(gg[:i]) for i in range(len(gg))])
    n._nap4(); O, cao = n.KH[so]; m = int((max(sum(b[1]) for b in n.B.values()) + n.DUOI[so]) / DT); R = {}
    for h, rg, X, Y, _ in O:
        buoc = []; HERO.clear(); HERO.update(id(x) for x in n.B[h][0]); hx, hy = n.HG[h]; k_ = 1 if hx else n.DOC
        tam_y = Y if hx else Y + hy * n.TAM5 * k_ * SA
        for k in range(m):
            P = Image.new('RGBA', (rg, cao)); GHI.clear(); KEY[0] = None; QUA[0] = False; NGUOI[0] = None; AN[0] = 0; ve(P, h, X, Y, k * DT)
            V = []
            for im, cx, cy, mo, kk, qua in GHI:
                if kk is not None: dk = 9996 if kk - Y >= 399 else kk - Y
                elif qua: dk = 9996
                elif so == '3' or (so == '5' and im.width > im.height * 1.3): dk = cy - im.height - Y      # nằm trên mặt đất
                elif so == '5': dk = tam_y - 100 - Y      # ánh trăng: sau lưng cả trận
                else: dk = 9999
                V.append((im, cx - X, cy - Y, mo, dk))
            ng = None
            if NGUOI[0]: fx, fy, kh = NGUOI[0]; kh = fy if kh is None and so != '5' else Y if kh is None else kh; ng = (fx - X, fy - Y, kh - Y)
            buoc.append(dict(ve=V, nguoi=ng, rung=n.RUNG.get(h, 0), an=AN[0] if ng else 1, toi=P.getpixel((1, 1))[3] / 255))
        co = [i for i, b in enumerate(buoc) if b['nguoi']]
        for i, b in enumerate(buoc):      # cô ẩn hẳn dưới nước (chiêu 3): đi thẳng từ vũng này sang vũng kia
            if not b['nguoi']: b['nguoi'] = tuple(float(np.interp(i, co, [buoc[j]['nguoi'][q] for j in co])) for q in range(3))
        R[h] = dict(buoc=buoc, don=don(so, h, n.B[h][2]))
    n.DICH5 = D5; return R, moc(so, n.B['east'][2])


def vo():      # chiêu 5: con quái nước vỡ tan (no_tan) + chớp trúng (trung), xếp chung một tấm 5 cột
    A = [im.convert('RGBA') for im in _hu('no_tan', 'lan_trieu')[1:11]]; B_ = [im.convert('RGBA') for im in _hu('trung', 'trang_tron')]; w = max(a.width for a in A + B_); hh = max(a.height for a in A + B_); L = A + B_
    T = Image.new('RGBA', (w * 5, hh * -(-len(L) // 5)))
    for i, a in enumerate(L): T.paste(a, (i % 5 * w + (w - a.width) // 2, i // 5 * hh + (hh - a.height) // 2))
    luu(T, 'chien_dau/kn_trnu_vo.png'); print('vỡ tan: ô', (w, hh), 'hàng', T.height // hh, 'khung nổ', len(A), 'khung chớp', len(B_))


def bieu_tuong():
    K = g.KQ; mo = lambda p: Image.open(K + p).convert('RGBA'); khung = lambda p, i: Image.open(sorted(glob.glob(K + p + '/*.png'))[i]).convert('RGBA')
    nt = mo('nu_than/nt_south.png'); nt = nt.crop((46, 0, 114, 68))      # đầu và vai nữ thần
    for i, a in enumerate([khung('trang_tron/tron', 1), khung('song_bang/k3_ngang_cuon', 4), khung('lan_trieu/t_south_song', 1), khung('den_long/song_a', 1), nt]):
        a = a.crop(a.getbbox())
        if i == 2: a = a.crop((0, 0, a.width, min(a.height, round(a.width * 1.05)))); a = a.crop(a.getbbox())
        k = min(1, 38 / max(a.size)); a = a.resize((max(1, round(a.width * k)), max(1, round(a.height * k))), Image.LANCZOS if k < 1 else 0)
        x = np.array(a); x[..., 3] = np.where(x[..., 3] > 110, 255, 0); a = Image.fromarray(x)
        c = Image.new('RGBA', (40, 40), (26, 32, 52, 255)); c.alpha_composite(a, ((40 - a.width) // 2, (40 - a.height) // 2)); c.save(f'ui/hud/kn_truong_nu_{i + 1}.png')


# xếp tấm hình và viết bảng: chép mã của côn nữ, chỉ đổi tên tệp
for _f in (cn.xep, cn.viet):
    exec(inspect.getsource(_f).replace('kn_conu', 'kn_trnu').replace('con_nu_hu', 'truong_nu_hu').replace('ghep_con_nu.py', 'ghep_truong_nu.py').replace('côn nữ', 'trượng nữ').replace('g.CHIEU', 'n.CHIEU'), globals())


if __name__ == '__main__':
    for so in (sys.argv[1].split(',') if len(sys.argv) > 1 else '12345'):
        R, M = ghi(so); anh, k = xep(so, R); viet(so, R, anh, k)
        with open(f'chien_dau/truong_nu_hu{so}.gd', 'a', encoding='utf8', newline='\n') as f:
            f.write('## MOC: các mốc giờ riêng của chiêu (giây). XA: chỗ rơi cách cô bao nhiêu m. TOI: trời tối bớt bao nhiêu mỗi nhịp.\nconst MOC := [' + ', '.join('%.3f' % x for x in M) + ']\nconst XA := {' + ', '.join(f'"{MAT[h]}": {xa(so, h):.2f}' for h in n.HU) + '}\nconst TOI := [' + ', '.join('%.2f' % b['toi'] for b in R['east']['buoc']) + ']\n')
        print(so, {h: (len(R[h]['buoc']), max(len(b['ve']) for b in R[h]['buoc']), sum(b['an'] for b in R[h]['buoc'])) for h in R}, M, flush=True)
    vo(); bieu_tuong()
