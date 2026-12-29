"""Đưa 5 chiêu quạt nam (Tạ Lãng, phím 1-5) vào game y như ảnh động đã duyệt (tools/gif_chieu_quat_nam.py), cùng cách làm với trượng nữ (tools/ghep_truong_nu.py).
Ra: chien_dau/kn_qn<n>_<k>.png (tấm hình), chien_dau/quat_nam_hu<n>.gd (bảng phát lại + các mốc giờ MOC), chien_dau/kn_qn_trung.png (chớp / nét sóng / gợn nước ở chỗ quái trúng đòn), ui/hud/kn_quat_nam_<n>.png.
python tools/ghep_quat_nam.py [1,2,3,4,5]      (khung người: python tools/ghep_chieu.py thuy_quat_nam)
Khác ảnh động: cóc và chớp trúng đòn trên mình cóc KHÔNG ghi, vì trong game quái đứng chỗ khác: chieu_quat_nam.gd tự mang quái đi và chớp đúng chỗ con trúng đòn.
Chiêu 5: thuyền, mặt nước, cột nước nằm trên mặt đất (số thứ sáu của mỗi hình = tầng), ai đứng trên boong luôn ở trước."""
import sys, glob, inspect, hashlib; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image
import gif_chieu_quat_nam as n, gif_chieu_truong_nam as g, gif_chieu_cung_nu as gw, ghep_con_nu as cn
from nhan_vat_kho import luu

DT = n.DT; NG, SA, C, CH = n.NG, n.SA, n.C, n.CH; MAT = cn.MAT
GHI = []; KEY = cn.KEY; QUA = [False]; NGUOI = [None]; SO = ['']; HERO = set()
TANG = [(-2e5, 7), (-2e5 + 1, 6), (-1.5e5, 8), (-1e5, 9), (-9e4, 10)]      # chiêu 5: khóa xếp lớp -> tầng trên mặt đất (cm)


class Khong:      # cóc / chớp trên mình cóc: làm gì cũng ra chính nó, vẽ thì bỏ qua
    width = height = 8; size = (8, 8)
    def __getattr__(self, ten): return lambda *a, **k: self
    def getbbox(self): return (0, 0, 8, 8)


KHONG = Khong()
def dan_ghi(W, im, x, y, mo=1.):
    if im is KHONG: return
    if id(im) in HERO: NGUOI[0] = (x + CH[0] * 2, y + CH[1] * 2, KEY[0]); QUA[0] = True; return
    GHI.append((im, x + im.width, y + im.height, mo, KEY[0], QUA[0], im.info.get('dat')))


_co, _chop, _lo = n.co, n.chop, n.lo
n.dan = g.dan = gw.dan = dan_ghi; n._nap4 = lambda: None; n._coc = [KHONG] * 12; n.sorted = cn.sorted_ghi
n.co = lambda a, *z: KHONG if a is KHONG else _co(a, *z)
n.chop = lambda w, z: (_chop(w, z) if SO[0] == '4' and z == .4 else KHONG if 0 <= w and int(w * 26) < 5 else None)      # chỉ giữ chớp ở mặt quạt lúc đập cầu
n.lo = lambda ten, *a: None if ten in ('net', 'gon') else _lo(ten, *a)


def xa(so, h):      # số đo gốc của ảnh động, game dời theo chỗ địch đứng: [anh đứng đâu lúc chạm, địch đứng đâu] (m thật)
    hx, hy = n.HG[h]; s0 = n.B[h][2]
    if so == '3': return [float(np.interp(n.VA, *zip(*n.DI))) * (1 if hx else 1.2), .97 if hx else 1.5]
    if so == '4':
        k_ = 1 if hx else 1.2; them = .75 if hx else (1.9 if hy > 0 else 2.5); di = lambda k: float(np.interp(k, *zip(*n.DI4))) * k_
        return [di(n.DAP1), di(n.DAP2), di(n.DAP3), (6.1 + them) * k_, (5.9 + them) * k_, (7.15 + them) * k_, (7.9 + them) * k_] + [q for i in (1, 2, 3) for q in n.TAY4[h][i]]
    return []


def moc(so, h, s0):
    if so == '1': return [s0[n.QUET], s0[n.XOAY], s0[n.GAP]]
    if so == '2': return [s0[n.KEO1], s0[n.KEO2], s0[n.DA[h]]]
    if so == '3': return [s0[n.VA], s0[n.HICH], s0[n.DA3], s0[n.XOAY3]]
    if so == '4': return [s0[n.DAP1], s0[n.DAP1] + .2, s0[n.DAP2], s0[n.DAP2] + .15, s0[n.DAP3], s0[n.DAP3] + .11]
    return [s0[n.GOI]] + [s0[k] for k in n.DAM5] + [s0[n.CHAN5], s0[n.DA5], s0[n.QUET5]]


def ghi(so):
    don_, ten, ve = n.CHIEU[so]; SO[0] = so; n.B.clear(); NH = getattr(n, 'NHIP' + so); BOONG = {}
    for h in n.HU:
        f = n.doc(f'gen_ai/don_moi/thuy_quat_nam/{don_}/lan30/{h}/*.png'); gg = NH[h][:len(f)]; assert len(NH[h]) == len(f) + 1, (so, h); n.B[h] = (f, gg, [sum(gg[:i]) for i in range(len(gg))])
    O, cao = n.KH[so]; m = int((max(sum(b[1]) for b in n.B.values()) + n.DUOI[so]) / DT); R = {}
    for h, rg, X, Y, _ in O:
        buoc = []; HERO.clear(); HERO.update(id(x) for x in n.B[h][0]); P = Image.new('RGBA', (rg, cao)); bg = []
        for k in range(m):
            GHI.clear(); KEY[0] = None; QUA[0] = False; NGUOI[0] = None; ve(P, h, X, Y, k * DT); V = []
            for im, cx, cy, mo, kk, qua, dat in GHI:
                tang = 0
                if so == '5' and kk is not None and kk <= -8e4: tang = min(TANG, key=lambda z: abs(z[0] - kk))[1]; dk = cy - im.height - Y
                elif so == '5' and kk is not None and kk >= 7e4: dk = 9996
                elif kk is not None: dk = kk - Y + (n.GHI5[h][2] if so == '5' else 0)
                elif dat is not None: dk = dat - Y + (6 if qua else -6)
                else: dk = 9996 if qua else 9999
                V.append((im, cx - X, cy - Y, 1. if mo >= .95 else mo, dk, tang))
            fx, fy, kh = NGUOI[0]; kh = n.GHI5[h][4] if so == '5' else fy if kh is None else kh
            if so == '5': bg.append(n.GHI5[h][:4])
            buoc.append(dict(ve=V, nguoi=(fx - X, fy - Y, kh - Y), rung=n.RUNG.get(h, 0), an=0))
        R[h] = dict(buoc=buoc, don=[]); BOONG[h] = bg
    return R, BOONG


def trung():      # chỗ quái trúng đòn: hàng 0 chớp (no), hàng 1 nét sóng cứa ngang (net), hàng 2 gợn nước (gon)
    H = [[n.hu('no', 'say_song')[k] for k in range(5)], n.hu('net', 'lan_vai')[1:9], n.hu('gon', 'lan_vai')[1:7]]
    H = [[a.crop(a.getbbox()) if a.getbbox() else a for a in [x.convert('RGBA') for x in f]] if i == 9 else [x.convert('RGBA') for x in f] for i, f in enumerate(H)]
    w = max(a.width for f in H for a in f); hh = max(a.height for f in H for a in f); T = Image.new('RGBA', (w * 8, hh * 3))
    for r, f in enumerate(H):
        for i, a in enumerate(f): T.paste(a, (i * w + (w - a.width) // 2, r * hh + (hh - a.height) // 2))
    luu(T, 'chien_dau/kn_qn_trung.png'); print('chớp trúng: ô', (w, hh), 'khung', [len(f) for f in H])


def bieu_tuong():
    q = lambda bo, ten, i: n.hu(ten, bo)[i].convert('RGBA'); len_ = q('thuyen', 'len', 0)
    for i, a in enumerate([q('lan_vai', 'vanhm', 2), q('gio_quat', 'soi4', 3), q('say_song', 'da2', 0), q('cau_gio', 'cau3', 2), len_]):
        a = a.crop(a.getbbox()); k = min(1, 36 / max(a.size)) if i != 4 else 34 / a.width
        a = a.resize((max(1, round(a.width * k)), max(1, round(a.height * k))), Image.LANCZOS)
        if i == 4: a = a.crop((0, 0, a.width, 37))
        if i == 1:      # nét gió mảnh, thu cả sợi thì mất nét: chỉ lấy hai đầu sợi cuộn
            a = Image.new('RGBA', (36, 34))
            for ten, x, y in (('soi1', 60, 0), ('soi2', 66, 15)):
                m = q('gio_quat', ten, 0).crop((x, 0, x + 54, 40)); m = m.crop(m.getbbox()); a.alpha_composite(m.resize((36, round(m.height * 36 / m.width)), Image.BOX), (0, y))
        x = np.array(a); x[..., 3] = np.where(x[..., 3] > 100, 255, 0); a = Image.fromarray(x)
        c = Image.new('RGBA', (40, 40), (26, 32, 52, 255)); c.alpha_composite(a, ((40 - a.width) // 2, (40 - a.height) // 2 if i != 4 else 3)); c.save(f'ui/hud/kn_quat_nam_{i + 1}.png')


# xếp tấm hình và viết bảng: chép mã của côn nữ, đổi tên tệp, thêm số thứ sáu = tầng trên mặt đất
for _f in (cn.xep, cn.viet):
    s = inspect.getsource(_f)
    for a, b in (('kn_conu', 'kn_qn'), ('con_nu_hu', 'quat_nam_hu'), ('ghep_con_nu.py', 'ghep_quat_nam.py'), ('côn nữ', 'quạt nam'), ('g.CHIEU', 'n.CHIEU'), ('mo, dk in b', 'mo, dk, tang in b'), ('cy, dk, mo))', 'cy, dk, mo, tang))'),
                 ('cy, dk, mo in b', 'cy, dk, mo, tang in b'), ('mo * 100, 0)', 'mo * 100, tang)'), ('mờ (%), 0.', 'mờ (%), nằm trên đất thì tầng mấy (cm).')): s = s.replace(a, b)
    exec(s, globals())


if __name__ == '__main__':
    for so in (sys.argv[1].split(',') if len(sys.argv) > 1 else '12345'):
        R, BG = ghi(so); anh, k = xep(so, R); viet(so, R, anh, k); F3 = lambda v: '[' + ', '.join('%.3f' % x for x in v) + ']'; moi = lambda f: '{' + ', '.join(f'"{MAT[h]}": {f(h)}' for h in n.HU) + '}'
        with open(f'chien_dau/quat_nam_hu{so}.gd', 'a', encoding='utf8', newline='\n') as f:
            f.write('## MOC: các mốc giờ riêng của chiêu (giây). XA: số đo gốc của ảnh động để game dời theo chỗ địch.\nconst MOC := ' + moi(lambda h: F3(moc(so, h, n.B[h][2]))) + '\nconst XA := ' + moi(lambda h: F3(xa(so, h))) + '\n')
            if so == '1': f.write('## MEP: góc mép quạt (độ, 0 = trước mặt / phải, 90 = về phía người xem) ở nhịp quét và nhịp xoay: [[giây...], [góc...]].\nconst MEP := ' + moi(lambda h: '[' + ', '.join('[' + F3([n.B[h][2][k0 + i] for i in range(len(ds))]) + ', ' + F3(ds) + ']' for ds, k0 in zip(n.GOC[h], (n.QUET, n.XOAY))) + ']') + '\n')
            if so == '5': f.write('## BOONG: mỗi nhịp 4 số: chỗ neo của boong x, y (điểm duyệt), boong cao bao nhiêu (điểm duyệt), nghiêng (x 1000).\nconst BOONG := ' + moi(lambda h: '[' + ', '.join(str(round(v)) for b in BG[h] for v in (b[0], b[1], b[2], b[3] * 1000)) + ']') + '\n')
        print(so, {h: (len(R[h]['buoc']), max(len(b['ve']) for b in R[h]['buoc'])) for h in R}, flush=True)
    trung(); bieu_tuong()
