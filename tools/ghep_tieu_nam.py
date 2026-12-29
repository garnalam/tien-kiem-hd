"""Đưa 5 chiêu phi tiêu nam (Dạ Ảnh, phím 1-5) vào game theo ảnh động đã duyệt (tools/gif_chieu_tieu_nam.py n1..n5).
Khác các nhân vật Hỏa trước: chiêu ninja nhắm từng con quái thật (chớp ra sau lưng, đá, ghim), nên game tự đặt hình từng nhịp (chien_dau/chieu_tieu_nam.gd), ở đây chỉ xếp hình và số liệu:
chien_dau/kn_tn_<k>.png (tấm hình), chien_dau/tieu_nam_bang.gd (chỗ từng hình trong tấm + giờ, chỗ bàn tay, thế trận bốn người, khung cáo);
khung người chien_dau/hoa_tieu4_nam_kn<n>.png + _khoi.png + hoa_tieu4_nam_kn.gd (dùng lam() của tools/ghep_chieu.py); ui/hud/kn_tieu_nam_<n>.png.
python tools/ghep_tieu_nam.py [h,n,i]      h: hình + số liệu, n: khung người, i: biểu tượng. Bỏ trống: cả ba, chạy cùng lúc."""
import sys, types, hashlib; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image
import gif_chieu_tieu_nam as n
from nhan_vat_kho import luu

MAT = {'east': 'trai', 'south': 'xuong', 'north': 'len'}; HG = n.HUONG; B6 = .02      # B6: bước giờ của các bảng (giây)
DON = ('kn1_lien_tram', 'kn2_yen_an', 'kn3_tam_ba', 'kn4_phan_than', 'kn5_ho_ly')


def cung_hop(L):      # cắt một loạt hình theo cùng một khung chung
    b = [a.getbbox() for a in L if a.getbbox()]; x0, y0, x1, y1 = min(q[0] for q in b), min(q[1] for q in b), max(q[2] for q in b), max(q[3] for q in b); return [a.crop((x0, y0, x1, y1)) for a in L]


def bo_hinh():
    H = n.hu; D = {}; mo = lambda p: Image.open(n.K1 + p).convert('RGBA')
    D['tieu'] = n.xoay()
    R = H('ranh', 'lien_tram'); bb = R[len(R) // 2].getbbox(); D['ranh'] = [R[k].crop(bb) for k in range(7)]      # rãnh lửa: mỗi lát 16 điểm cắt trong game
    for t in ('bung', 'cat', 'va'): D[t] = H(t, 'lien_tram')
    V = []
    for a in H('vet')[1:9]: a = a.crop(a.getbbox()); V.append(a.crop((int(a.width * .45), 0, a.width, a.height)))
    D['duoi'] = V
    D['phut'], D['den'] = H('phut', 'yen_an'), H('den', 'yen_an')
    To, An = ([H(x, 'tam_ba')[i] for i in (0, 1, 2, 3, 2, 1)] for x in ('tomoe', 'tam_ba')); D['phay'], D['an'] = To, An
    D['phay_ra'] = [n.quet4(To[i], (i + .5) / 6) for i in range(6)]; D['an_vo'] = H('tan', 'tam_ba') + H('tan2', 'tam_ba')[1:6]
    D['giao'] = [H('giao', 'phan_than')[i] for i in (2, 1, 0, 8, 7, 8, 0, 1, 0, 8, 7, 7, 8, 0, 1)]; D['giao_ra'] = H('ra', 'phan_than')[1:5]; D['vet'] = H('vet', 'phan_than'); D['sao'] = [mo('phan_than/p_sao_0.png')]
    D['cuon'] = [n.chan_mem(n.co(H('tan', 'phan_than')[i], .72, .72)) for i in (8, 0, 1, 2, 3, 4, 5, 5, 4)]
    D['cau'], D['chem'] = H('cau', 'ho_ly5')[:8], H('va', 'ho_ly5')[:4]; D['hop'], D['tu'] = [mo('ho_ly5/p_hop_0.png')], [mo('ho_ly5/p_tu_0.png')]
    D['no'] = [H('no', 'ho_ly5')[i] for i in (6, 7, 8)] + H('tan_no', 'ho_ly5')[1:6]
    return D


F = lambda v: '%d' % v if float(v).is_integer() else ('%.3f' % v).rstrip('0').rstrip('.')
L = lambda a: '[' + ', '.join(F(float(v)) for v in a) + ']'
def TD(d): return '{' + ', '.join(f'"{k}": ' + (TD(v) if isinstance(v, dict) else L(v) if hasattr(v, '__len__') else F(float(v))) for k, v in d.items()) + '}'
theo = lambda ham: {MAT[h]: ham(h) for h in HG}


def hinh():
    D = bo_hinh(); O = []; S = {'len': None}
    # số liệu từng chiêu
    n.nap('n1'); O.append(('T1', 'chiêu 1: giờ các mốc: S cắt, K đá, T ném, P cắm, L đáp, F lửa chạy, B bắt, H cầm tiêu; d, j, c: ba quãng lao', {MAT[h]: {**{k: v for k, v in n.mo1(h).items()}, **{k + str(i): n.ts(h, n.MOC1[h][k][i]) for k in 'djc' for i in (0, 1)}} for h in HG}))
    O.append(('TAY1', 'chiêu 1: tay cầm tiêu mỗi 0,02 giây (điểm ảnh so với chân)', theo(lambda h: [round(v / 2, 1) for k in range(int(n.mo1(h)['T'] / B6) + 2) for v in n.tay1(h, k * B6)])))
    bat = {'BAT1': theo(lambda h: [v / 2 for v in n.tam_tieu(n.B[h][0][n.MOC1[h]['B']])])}; DOAN = {}
    def doan(i): DOAN[str(i)] = theo(lambda h: {k: (v, n.moc(h)['#' + k]) for k, v in n.moc(h).items() if k[0] != '#' and k != 'het'})
    doan(1); n.nap('n2'); doan(2)
    def tay2(h):
        T = n.TAY2[h]; kp = sorted(T); R = []
        for k in range(n.moc(h)['#b']): c = min(k, kp[-1]); a = max(x for x in kp if x <= c); b = min(x for x in kp if x >= c); u = 0 if a == b else (c - a) / (b - a); R += [T[a][i] + (T[b][i] - T[a][i]) * u for i in (0, 1)]
        return R
    O.append(('TAY2', 'chiêu 2: tay cầm tiêu từng khung của đoạn b', theo(tay2)))
    n.nap('n3'); doan(3); O.append(('T3', 'chiêu 3: giờ các mốc: c1 c2 c3 ba nhát, nem, tu ba dấu phẩy đuổi nhau, thanh thành ấn, cam tiêu vào tâm, lan ấn lăn, vo ấn vỡ, bat tiêu về tay', theo(n.mo4)))
    O.append(('TAY3', 'chiêu 3: tay cầm tiêu từng khung người', theo(lambda h: [v / 2 for i in range(len(n.B[h][0])) for v in n.tay4(h, n.B[h][2][i] + 1e-5)])))
    bat['BAT3'] = theo(lambda h: [v / 2 for v in n.tam_tieu(n.B[h][0][n.moc(h)['f'] + n.BAT4[h]])])
    n.nap('n4'); doan(4)
    def tran(h):
        that = n.THAT5[h]; R = []
        for k in range(int(n.T5['het'] / B6)):
            for a in [that] + [x for x in 'WNSE' if x != that]:
                hg, lat, d, kk, x, y, z = n.ng5(h, a, k * B6); q = n.tay5(h, a, k * B6) or (0, 0); f = 0 if k * B6 < n.T5['a'] else n.moc(hg)[d] + kk; f = len(n.B[hg][0]) - 1 if d == 'g' and k * B6 >= n.T5['g'] + .66 else f
                R += [HG.index(hg), lat, f, round(x), round(y), round(z), round((q[0] - x) / 2), round((q[1] - y + z) / 2)]
        return R
    O.append(('T4', 'chiêu 4: giờ các mốc', n.T5)); O.append(('TRAN4', 'chiêu 4: mỗi 0,02 giây, bốn người (người thật trước), mỗi người 8 số: hướng khung (0 ngang 1 xuống 2 lên), lật, khung, x, y so với tâm trận, độ cao (điểm duyệt), tay phải x, y (điểm ảnh so với chân)', theo(tran)))
    O.append(('XA4', 'chiêu 4: tâm trận so với chỗ ra chiêu (điểm duyệt)', theo(lambda h: n.XA5[h]))); O.append(('AI4', 'chiêu 4: ai ném sang ai (số thứ tự trong TRAN4)', theo(lambda h: (lambda A: [A.index(n.DOI5[a]) for a in A])([n.THAT5[h]] + [x for x in 'WNSE' if x != n.THAT5[h]]))))
    n.nap('n5'); doan(5); N6 = int(n.T6['het'] / B6) + 1; CAO = {}
    # Hỏa Vực Hồ: mỗi khung khác nhau xếp một lần
    for h in HG:
        S_ = []; I = []
        for k in range(N6):
            a = n.cao6(h, k * B6 + 1e-6)
            if a is None: I.append(-1); continue
            j = next((j for j, b in enumerate(S_) if b is a), None)
            if j is None: j = len(S_); S_.append(a)
            I.append(j)
        D['cao_' + MAT[h]] = S_; CAO[MAT[h]] = I
    O += [('T5', 'chiêu 5: giờ các mốc (giờ thật = giờ này / NHANH5)', {**n.T6, 'ht': n.HT6}), ('KHUNG5', 'chiêu 5: khung người mỗi 0,02 giây', theo(lambda h: [n.khung6(h, k * B6 + 1e-6) for k in range(N6)])), ('CAO5', 'chiêu 5: khung Hỏa Vực Hồ mỗi 0,02 giây (-1: không có)', CAO),
          ('TAY5', 'chiêu 5: tiêu theo bàn tay lúc xoay người, mỗi 0,02 giây từ mốc w tới mốc d (điểm ảnh so với chân)', theo(lambda h: [v / 2 for k in range(int((n.T6['d'] - n.T6['w']) / B6)) for v in n.tay6(h, 0, 0, n.T6['w'] + k * B6 + 1e-6)])),
          ('HO5', 'chiêu 5: cáo: tâm so với chân (điểm duyệt), cỡ, mồm (điểm ảnh), đẩy cầu ra (điểm ảnh), lao tới lúc gầm (điểm duyệt)', theo(lambda h: [v for q in (*n.HO6[h], n.LAO6[h]) for v in (q if hasattr(q, '__len__') else (q,))]))]
    for ten, B_ in (('LONG5', n.LONG6), ('THA5', n.THA6), ('XA5', n.XA6), ('VA5', n.VA6)): O.append((ten, 'chiêu 5', theo(lambda h: B_[h])))
    bat['BAT5'] = theo(lambda h: [v / 2 for v in n.tam_tieu(n.B[h][0][-1])])
    for k, v in bat.items(): O.append((k, 'chỗ bàn tay lúc bắt tiêu (điểm ảnh so với chân)', v))
    O.append(('DOAN', 'từng đoạn khung người của mỗi chiêu: [khung đầu, số khung]', DOAN))
    # xếp hình vào tấm
    ds = []; khoa = {}; DAY = {}; MUC = []
    for ten, K in D.items():
        DAY[ten] = [len(MUC), len(K)]
        for a in K:
            b = np.array(a.convert('RGBA')); b[b[..., 3] < 128] = 0; b[..., 3] = np.where(b[..., 3] > 0, 255, 0); im = Image.fromarray(b); bb = (0, 0, *im.size) if ten == 'ranh' else im.getbbox() or (0, 0, 1, 1); c = im.crop(bb); k = hashlib.md5(c.tobytes() + str(c.size).encode()).hexdigest()
            if k not in khoa: khoa[k] = len(ds); ds.append(c)
            MUC.append((khoa[k], (bb[0] + bb[2] - im.width) / 2, (bb[1] + bb[3] - im.height) / 2, *im.size))
    cho = [None] * len(ds); x = y = hang = tam = 0; cao = []
    for i in sorted(range(len(ds)), key=lambda i: -ds[i].height):
        w, h_ = ds[i].size
        if x + w + 2 > 4096: x = 0; y += hang + 2; hang = 0
        if y + h_ + 2 > 4096: cao.append(y); tam += 1; x = y = hang = 0
        cho[i] = (tam, x, y); x += w + 2; hang = max(hang, h_)
    cao.append(y + hang + 2)
    for t in range(tam + 1):
        T = Image.new('RGBA', (4096 if tam else max(c[1] + d.width for c, d in zip(cho, ds)) + 2, cao[t]))
        for c, d in zip(cho, ds):
            if c[0] == t: T.paste(d, c[1:])
        luu(T, f'chien_dau/kn_tn_{t}.png'); print('tấm', t, T.size)
    with open('chien_dau/tieu_nam_bang.gd', 'w', encoding='utf8', newline='\n') as f:
        f.write('extends RefCounted\n## Do tools/ghep_tieu_nam.py tự tạo từ ảnh động duyệt 5 chiêu phi tiêu nam (Dạ Ảnh). Điểm duyệt: 1 m = 54,5 ngang, 29,7 sâu, 45,7 cao; điểm ảnh = 2 điểm duyệt.\n## DAY: tên loạt hình -> [hình đầu, số hình]. ANH: mỗi hình 9 số: tấm, x, y, rộng, cao, tâm lệch x, y so với tâm hình gốc, rộng, cao của hình gốc.\n\n')
        f.write(f'const SO_TAM := {tam + 1}\nconst DAY := {TD(DAY)}\nconst ANH := {L(v for i, ox, oy, w, h_ in MUC for v in (*cho[i], *ds[i].size, ox, oy, w, h_))}\n')
        for ten, chu, v in O: f.write(f'## {chu}\nconst {ten} := {TD(v)}\n')
    print('hình', len(ds), DAY)


def nguoi():
    import ghep_chieu as gc; k = types.SimpleNamespace(CHIEU={}, CH=n.CH, doc=n.doc)
    for i, d in enumerate(DON): n.nap(f'n{i + 1}'); setattr(k, f'NHIP{i + 1}', {h: [round(v, 4) for v in n.B[h][1]] for h in HG}); k.CHIEU[str(i + 1)] = (d, n.CHIEU[f'n{i + 1}'][1], None)
    gc.BO['hoa_tieu4_nam'] = k; gc.lam('hoa_tieu4_nam')


def bieu_tuong():
    H = n.hu; tieu = n.xoay()[0]; cao = H('giu2_e_22', 'ho_ly6')[4]
    def ghep(nen, tren=None, z=.5):
        nen = nen.crop(nen.getbbox()); k = 37 / max(nen.size); a = nen.resize((max(1, round(nen.width * k)), max(1, round(nen.height * k))), Image.LANCZOS); c = Image.new('RGBA', (40, 40)); c.alpha_composite(a, ((40 - a.width) // 2, (40 - a.height) // 2))
        if tren: b = tren.crop(tren.getbbox()); b = b.resize((round(b.width * z), round(b.height * z)), Image.LANCZOS); c.alpha_composite(b, ((40 - b.width) // 2, (40 - b.height) // 2))
        return c
    bb = cao.getbbox(); ds = [ghep(H('cat', 'lien_tram')[3], tieu, .42), ghep(H('den', 'yen_an')[4]), ghep(H('tam_ba', 'tam_ba')[1]), ghep(H('giao', 'phan_than')[1], tieu, .36), ghep(cao.crop((bb[0] + int((bb[2] - bb[0]) * .42), bb[1], bb[2], bb[1] + int((bb[3] - bb[1]) * .6))))]
    for i, a in enumerate(ds): x = np.array(a); x[..., 3] = np.where(x[..., 3] > 100, 255, 0); c = Image.new('RGBA', (40, 40), (26, 32, 52, 255)); c.alpha_composite(Image.fromarray(x)); c.save(f'ui/hud/kn_tieu_nam_{i + 1}.png')


if __name__ == '__main__':
    V = {'h': hinh, 'n': nguoi, 'i': bieu_tuong}; Lm = sys.argv[1].split(',') if len(sys.argv) > 1 else list(V)
    if len(Lm) == 1: V[Lm[0]]()
    else: import subprocess; P = [(x, subprocess.Popen([sys.executable, __file__, x])) for x in Lm]; print({x: p.wait() for x, p in P})
