"""Đưa 5 chiêu quạt nữ (Lam Tuyền, phím 1-5) vào game y như ảnh động đã duyệt (tools/gif_chieu_quat_nu.py), cùng cách làm với quạt nam (tools/ghep_quat_nam.py).
Ra: chien_dau/kn_qu<n>_<k>.png (tấm hình), chien_dau/quat_nu_hu<n>.gd (bảng phát lại + các mốc giờ MOC), chien_dau/quat_nu_hu2w.gd (chưởng chiêu 2), các tấm dùng trực tiếp chien_dau/kn_qu_*.png, ui/hud/kn_quat_nu_<n>.png.
python tools/ghep_quat_nu.py [1,2,3,4,5]      (khung người: python tools/ghep_chieu.py thuy_quat)
Không ghi (chieu_quat_nu.gd tự làm vì phải theo quái thật): cóc và mọi thứ trên mình cóc; 1 mặt gương và bóng dưới nước; 4 trời sao trên đất, trời tối; 5 hai con cá (dải lưới uốn theo vệt bơi) và mặt nước thái cực.
Chiêu 2: hình ghi theo chân cô (cô đi tự do trong lúc mặc vũ y)."""
import sys, inspect, hashlib; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image
import gif_chieu_quat_nu as n, gif_chieu_truong_nam as g, gif_chieu_cung_nu as gw, ghep_con_nu as cn
n._mo_bien = lambda a, r=14: a      # game cắt cứng ở alpha 127: làm mờ rìa sẽ thành mép cắt thẳng, ảnh gốc vốn đã trọn bông
from nhan_vat_kho import luu

DT = n.DT; NG, SA, C, CH = n.NG, n.SA, n.C, n.CH; MAT = cn.MAT
GHI = []; KEY = cn.KEY; QUA = [False]; NGUOI = [None]; HERO = set(); NEN = [None]; GIAU = set()


class Khong:      # cóc: làm gì cũng ra chính nó, vẽ thì bỏ qua
    width = height = 8; size = (8, 8)
    def __getattr__(self, ten): return lambda *a, **k: self
    def getbbox(self): return (0, 0, 8, 8)


KHONG = Khong(); TRONG = [Image.new('RGBA', (4, 4))] * 16
def dan_ghi(W, im, x, y, mo=1.):
    if im is KHONG or W is not NEN[0]: return
    if id(im) in HERO:
        if mo >= 1: NGUOI[0] = (x + CH[0] * 2, y + CH[1] * 2, KEY[0]); QUA[0] = True      # mờ hơn = bóng lướt: game tự để bóng
        return
    if mo > .02: GHI.append((im, x + im.width, y + im.height, mo, KEY[0], QUA[0]))


_co, _hu, _soi = n.co, n.hu, n.soi
n.dan = g.dan = gw.dan = dan_ghi; n._nap4 = lambda: None; n._coc = [KHONG] * 12; n.sorted = cn.sorted_ghi
n.co = lambda a, *z: KHONG if a is KHONG else _co(a, *z)
n.soi = lambda a, mo: KHONG if a is KHONG else _soi(a, mo)
n.lo = lambda *a: None
n.hu = lambda ten, bo='mua_nguoc': TRONG if ten in GIAU else _hu(ten, bo)
n.boi = lambda *a, **k: [None, None]; n._dia = lambda *a: TRONG[0]
GIAU_ = {'1': ('toe_a', 'toe_b'), '2': ('chuong', 'chuong_to', 'no'), '3': ('no',), '4': ('dem', 'cham', 'bui'), '5': ('doc_bay',)}


def moc(so, h, s0):
    if so == '1': return [s0[n.CHAM]] + [s0[k] for k in n.TRUNG[h]] + [s0[n.HAT], s0[11]]
    if so == '2': return [s0[n.BUNG2]]
    if so == '3': return [s0[k] for k in n.VO3[h]] + [s0[n.PHAY], s0[86]]
    if so == '4': return [s0[k] for k in n.VO4] + [s0[n.HA4], s0[n.RU4], s0[n.HET4], s0[14], s0[4], s0[22]]
    return [s0[3], s0[n.DON5], s0[n.TRA5], s0[n.XO5[0]], s0[n.XO5[1]], s0[n.OM5], s0[n.QU5], s0[n.AN5], s0[n.TAN5], s0[22], s0[23]]


def nap(so):
    don_, ten, ve = n.CHIEU[so]; n.B.clear(); NH = getattr(n, 'NHIP' + so)
    for h in n.HU:
        f = n.doc(f'gen_ai/don_moi/thuy_quat/{don_}/lan30/{h}/*.png'); gg = NH[h][:len(f)]; assert len(NH[h]) == len(f) + 1, (so, h); n.B[h] = (f, gg, [sum(gg[:i]) for i in range(len(gg))])
    return ve


def ghi(so):
    ve = nap(so); GIAU.clear(); GIAU.update(GIAU_[so]); n.COC2 = []; n.COC3 = []; n.COC4 = []
    if so == '5': n.COC5 = [n.COC5[0]]
    O, cao = n.KH[so]; m = int((max(sum(b[1]) for b in n.B.values()) + n.DUOI[so]) / DT); R = {}; tam5 = n._coc; n.H_coc = lambda ten: [KHONG] * 14
    for h, rg, X, Y, _ in O:
        buoc = []; HERO.clear(); HERO.update(id(x) for x in n.B[h][0]); P = NEN[0] = Image.new('RGBA', (rg, cao))
        for k in range(m):
            GHI.clear(); KEY[0] = None; QUA[0] = False; NGUOI[0] = None; ve(P, h, X, Y, k * DT); fx, fy, kh = NGUOI[0]; V = []; ox, oy = (fx, kh - .5) if so == '2' else (X, Y)
            for im, cx, cy, mo, kk, qua in GHI:
                if so == '5' and im.width > 100 and kk is not None and abs(kk - kh) > 25: continue      # chớp trên mình con cóc còn lại (game chớp đúng chỗ quái)
                if so == '5' and kk is not None and not qua and cy < oy - 1e9: continue
                dk = (9996 if qua else 9999) if kk is None else kk - oy
                if so == '1': dk = cy - im.height - oy      # nước bật tung: nằm sau cả bầy (chỗ đứng = mép trên, shader kéo về mặt đất)
                V.append((im, cx - ox, cy - oy, 1. if mo >= .95 else mo, dk))
            buoc.append(dict(ve=V, nguoi=(fx - ox, fy - oy, kh - oy), rung=n.RUNG.get(h, 0), an=0))
        R[h] = dict(buoc=buoc, don=[])
    return R


def chuong():      # chiêu 2: hai loại chưởng, chỉ ghi hướng ngang; game xoay theo hướng đánh thật. Gốc = chân cô lúc phóng
    ve = nap('2'); GIAU.clear(); GIAU.add('bung'); GIAU.add('truot'); n.COC2 = []; h = 'east'; s0 = n.B[h][2]; R = {}; HERO.clear(); HERO.update(id(x) for x in n.B[h][0]); O = n.KH['2'][0][0]; CHEM = n.CHEM
    for ten, j in (('nho', 0), ('to', 2)):
        n.CHEM = tuple(k if i == j else 95 for i, k in enumerate(CHEM)); NEN[0] = P = Image.new('RGBA', (O[1], n.KH['2'][1])); buoc = []
        # di() trong ảnh động cộng cú giật lùi của từng chưởng: lấy chỗ cô ngay lúc phóng làm gốc
        for k in range(17):
            GHI.clear(); KEY[0] = None; QUA[0] = False; NGUOI[0] = None; ve(P, h, O[2], O[3], s0[CHEM[j]] + k * DT + 1e-4); fx, fy, kh = NGUOI[0]; goc = fx if k == 0 else goc
            buoc.append(dict(ve=[(im, cx - goc, cy - O[3], mo, 0) for im, cx, cy, mo, kk, qua in GHI], nguoi=(0, 0, 0), rung=n.RUNG.get(h, 0), an=0))
        R[ten] = dict(buoc=buoc, don=[])
    n.CHEM = CHEM; return R


# xếp tấm hình và viết bảng: chép mã của côn nữ, đổi tên tệp
for _f in (cn.xep, cn.viet):
    s = inspect.getsource(_f)
    for a, b in (('kn_conu', 'kn_qu'), ('con_nu_hu', 'quat_nu_hu'), ('ghep_con_nu.py', 'ghep_quat_nu.py'), ('côn nữ', 'quạt nữ'), ('g.CHIEU[so]', 'n.CHIEU[so[0]]'), ("('east', 'south', 'north')", 'R'), ('MAT[h]', 'MAT.get(h, h)')): s = s.replace(a, b)
    exec(s, globals())


def bang(ten, khung, cot, le=0):      # các khung cùng cỡ ô, tâm ô giữ nguyên, cắt bớt viền trống đều hai bên
    fs = [x.convert('RGBA') for x in khung]; w, h = max(f.width for f in fs), max(f.height for f in fs); w += w % 2; h += h % 2; K = []
    for f in fs: t = Image.new('RGBA', (w, h)); t.paste(f, ((w - f.width) // 2, (h - f.height) // 2)); K.append(t)
    b = [f.getbbox() for f in K if f.getbbox()]; x = max(0, min(min(q[0] for q in b), w - max(q[2] for q in b)) - 1); y = max(0, min(min(q[1] for q in b), h - max(q[3] for q in b)) - 1); K = [f.crop((x, y, w - x, h - y)) for f in K]
    w, h = K[0].size; T = Image.new('RGBA', (w * cot, h * -(-len(K) // cot)))
    for i, f in enumerate(K): T.paste(f, (i % cot * w, i // cot * h))
    luu(T, f'chien_dau/{ten}.png'); print(ten, 'ô', (w, h), 'cột', cot, 'hàng', -(-len(K) // cot), 'khung', len(K))


def dep(a): x = np.array(a.convert('RGBA')); x[..., 3] = np.where(x[..., 3] > 127, 255, 0); return Image.fromarray(x)


def rieng():
    H = lambda ten, bo: _hu(ten, bo)
    bang('kn_qu_guong', [dep(a) for a in n.guong()], 4)
    bang('kn_qu_cham', [dep(co_(a, .62)) for a in H('cham_b', 'soi_bong')[1:8]], 7); bang('kn_qu_toe', [dep(co_(a, .8)) for t in 'ab' for a in H('toe_' + t, 'soi_bong')[1:9]], 8)
    bang('kn_qu_no2', [dep(a) for a in H('no', 'vu_y')[1:14]], 7)
    bang('kn_qu_no3', [dep(a) for a in H('no', 'sinh_lien')[:13]], 7); bang('kn_qu_mua', [dep(a) for a in H('mua', 'sinh_lien')[1:9]], 4)
    cs = n._canh(); bang('kn_qu_canh', cs, len(cs)); print('cánh rời', len(cs))
    D = []
    for a in H('dem', 'ngan_ha')[1:]:      # trời sao: rìa tan dần vào đất
        x = np.array(a.convert('RGBA')).astype(float); yy, xx = np.mgrid[:a.height, :a.width]; rr = np.hypot((xx + .5) / a.width * 2 - 1, (yy + .5) / a.height * 2 - 1); x[..., 3] *= np.clip((1.04 - rr) / .22, 0, 1) * .94; D.append(Image.fromarray(x.astype(np.uint8)))
    bang('kn_qu_dem', D, 4); bang('kn_qu_saocham', [dep(a) for a in H('cham', 'ngan_ha')[1:9]], 8); bang('kn_qu_bui', [dep(a) for a in H('bui', 'ngan_ha')[1:15]], 7)
    a = np.array(Image.open('gen_ai/ket_qua/thuy/song_ngu/p_dia_3_0.png').convert('RGBA')); a = np.where((a[..., :1] > 120) & (np.arange(4) < 3), np.clip(a * 1.16 + [4, 8, 14, 0], 0, 255), a).astype(np.uint8); luu(Image.fromarray(a), 'chien_dau/kn_qu_dia.png')
    for ten in ('ct', 'cx'): n._ca.clear(); f = [Image.fromarray(n._thanh(ten, i, 1.)) for i in range(1, len(H(ten, 'song_ngu')))]; T = Image.new('RGBA', (256 * 2, 104 * -(-len(f) // 2))); [T.paste(a, (i % 2 * 256, i // 2 * 104)) for i, a in enumerate(f)]; luu(T, f'chien_dau/kn_qu_{ten}.png'); print(ten, len(f), T.size)
    bang('kn_qu_trung', [dep(a) for a in H('trung', 'song_ngu')[1:10]], 5)


def co_(a, z): return a.resize((round(a.width * z), round(a.height * z)), Image.NEAREST)


def bieu_tuong():
    H = _hu; ds = [H('len', 'soi_bong')[4], H('chuong', 'vu_y')[2], H('no', 'sinh_lien')[2], H('vong', 'ngan_ha')[5]]
    ca = Image.new('RGBA', (256, 256)); d = Image.open('gen_ai/ket_qua/thuy/song_ngu/p_dia_3_0.png').convert('RGBA'); ds.append(d)
    for i, a in enumerate(ds):
        a = a.convert('RGBA'); a = a.crop(a.getbbox()); k = min(1, 36 / max(a.size)); a = a.resize((max(1, round(a.width * k)), max(1, round(a.height * k))), Image.LANCZOS); x = np.array(a); x[..., 3] = np.where(x[..., 3] > 100, 255, 0); a = Image.fromarray(x)
        c = Image.new('RGBA', (40, 40), (26, 32, 52, 255)); c.alpha_composite(a, ((40 - a.width) // 2, (40 - a.height) // 2)); c.save(f'ui/hud/kn_quat_nu_{i + 1}.png')


if __name__ == '__main__':
    rieng(); bieu_tuong()      # trước khi ghi: dùng hình gốc
    for so in (sys.argv[1].split(',') if len(sys.argv) > 1 else '12345'):
        if so == '0': continue
        R = ghi(so); anh, k = xep(so, R); viet(so, R, anh, k); F3 = lambda v: '[' + ', '.join('%.3f' % x for x in v) + ']'
        with open(f'chien_dau/quat_nu_hu{so}.gd', 'a', encoding='utf8', newline='\n') as f: f.write('## MOC: các mốc giờ riêng của chiêu (giây).\nconst MOC := {' + ', '.join(f'"{MAT[h]}": {F3(moc(so, h, n.B[h][2]))}' for h in n.HU) + '}\n')
        print(so, {h: (len(R[h]['buoc']), max(len(b['ve']) for b in R[h]['buoc'])) for h in R}, flush=True)
        if so == '2': R = chuong(); anh, k = xep('2w', R); viet('2w', R, anh, k); print('chưởng', {h: [len(b['ve']) for b in R[h]['buoc']] for h in R})
