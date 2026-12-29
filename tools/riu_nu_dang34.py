"""Dáng cô rìu nữ chiêu 3 + 4 vẽ lại (24/12, đúng trang phục; tools/chieu_riu_nu_lai.py): tách người khỏi vệt chém / bụi / tia AI vẽ thêm.
   nguoi34('../kn34/<tên>/<hướng>_<số>', khung) -> (người, vệt chém đã nhuộm vàng đồng hoặc None)"""
import hashlib, os, sys; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image, ImageDraw, ImageOps
from scipy import ndimage as nd
G = 'gen_ai/don_moi/tho_riu_nu/kn34/'; K3 = np.ones((3, 3))
# khung có vệt chém (còn lại chỉ dọn bụi, tia rời)
VET = {'m_leoe/east_3': (6, 7, 8, 25, 26, 27), 'm_leoe/east_2': (6, 7, 8, 9, 10, 11, 23, 24), 'm_chot/east_1': (8,), 'm_leo/south_1': (9, 10, 13, 21, 22, 23, 24, 27, 28, 29, 30, 31), 'm_chot/south_1': (10, 11), 'm_chot/north_2': (14, 15),
       'k_lien/east_1': (7, 8, 15, 25, 26), 'k_lien2/east_2': (11, 12, 23, 24), 'k_lien/south_1': (13, 14, 15, 16, 17, 18, 25, 26, 27, 28), 'k_lien2/south_1': (8, 9, 21), 'k_lienn/north_1': (5,)}
DAT = {'m_chot/east_1': (8, 9, 10, 11), 'k_lien/east_1': (8, 9), 'k_lien2/east_2': (23, 24, 25, 26, 27), 'k_lien2/south_1': (21, 22, 23), 'k_lien/south_1': (17,)}
BUI = {('m_leo/south_1', 11): [[(70, 10), (109, 10), (109, 98), (108, 103), (104, 118), (103, 153), (101, 158), (100, 165), (108, 190), (110, 200), (70, 200)]], ('m_leo/south_1', 12): [[(85, 20), (136, 20), (135, 78), (133, 83), (131, 87), (124, 87), (122, 90), (122, 104), (120, 107), (118, 110), (85, 110)]],
       ('k_bung/east_1', 8): [[(120, 158), (123, 158), (122, 162), (120, 163)]], ('k_bung/south_1', 7): [[(142, 148), (152, 148), (162, 162), (162, 174), (157, 174), (156, 160), (148, 155), (142, 153)]], ('k_bung/south_1', 8): [[(154, 169), (163, 169), (163, 178), (150, 178), (153, 173)]],
       ('k_bung/north_1', 9): [[(139, 158), (152, 158), (162, 171), (156, 171), (149, 169), (139, 166)]], ('k_bung/north_1', 13): [[(159, 163), (182, 163), (182, 176), (159, 176)]]}      # vùng xóa tay: (bộ, khung) -> [đa giác]
GIU = {}      # vùng cấm đụng: (bộ, khung) -> [đa giác]
_n = {}


def _dg(L, shape): m = Image.new('L', shape[::-1]); [ImageDraw.Draw(m).polygon(p, fill=1, outline=1) for p in L]; return np.array(m) > 0
def _lop(c, co):      # lớp màu: vàng, đen, thép (sáng, ít màu)
    mx, mn, L = c.max(-1), c.min(-1), c.mean(-1); r, g, b = c[..., 0], c[..., 1], c[..., 2]; return co & (r > 190) & (g > 130) & (b < 110), co & (L < 46), co & (mx - mn < 66) & (L > 62)
_r = {}
def dau_riu_goc():      # đầu rìu gốc xoay sẵn mọi góc: [(góc, lật, mảng 65x65x4)]
    if not _r:
        a = np.array(Image.open('gen_ai/don_moi/tho_riu_nu/tay/cam_east_256.png').convert('RGBA')); c = a[..., :3].astype(float); co = a[..., 3] > 128; va = _lop(c, co)[0]; I, m = nd.label(nd.binary_dilation(va, K3, 2)); z = np.bincount(I[va], minlength=m + 1); z[0] = 0
        L = [i for i in np.argsort(z)[::-1][:3] if z[i] > 40]; t = max((np.argwhere((I == i) & va).mean(0) for i in L), key=lambda q: q[1]); y, x = np.round(t).astype(int); d = a[y - 32:y + 33, x - 32:x + 33].copy(); yy, xx = np.mgrid[-32:33, -32:33]
        d[(xx * .72 - yy * .69 < -13) | (np.hypot(xx, yy) > 31)] = 0; lb, n = nd.label(d[..., 3] > 0, K3); d[lb != lb[32, 32]] = 0; g = Image.fromarray(d); to_ = g.resize((195, 195), 0)
        for f in (0, 1):
            h = ImageOps.mirror(to_) if f else to_
            for u in range(0, 360, 5): _r[(u, f)] = np.array(h.rotate(u, Image.NEAREST).resize((65, 65), Image.NEAREST))
    return _r
def do_riu(a):      # dò đầu rìu: (điểm khớp, y, x, mảng 65x65 đã xoay)
    c = a[..., :3].astype(float); co = a[..., 3] > 0; va, den, th = _lop(c, co); I, m = nd.label(nd.binary_dilation(va, K3, 2)); z = np.bincount(I[va], minlength=m + 1); z[0] = 0; than = np.argwhere(co & (c.max(-1) - c.min(-1) > 70) & (c[..., 0] < 180)).mean(0); T = [np.argwhere((I == i) & va).mean(0) for i in np.argsort(z)[::-1][:4] if z[i] > 60]; tot = (-9e9,)
    pad = lambda q: np.pad(q, 48); va, den, co_ = pad(va).astype('int16'), pad(den).astype('int16'), pad(co).astype('int16')
    for t in T:
        y0, x0 = np.round(t).astype(int) + 48
        for (u, f), M in dau_riu_goc().items():
            o = M[..., 3] > 128; q = M[..., :3].astype(float); mv, md, _ = _lop(q, o); ys, xs = np.nonzero(mv); yd, xd = np.nonzero(md); yo, xo = np.nonzero(o)
            for buoc, R in ((3, range(-6, 7, 3)),):
                for dy in R:
                    for dx in R:
                        y, x = y0 + dy - 32, x0 + dx - 32
                        if y < 0 or x < 0 or y + 65 > va.shape[0] or x + 65 > va.shape[1]: continue
                        s = 2 * va[ys + y, xs + x].sum() + 1.2 * den[yd + y, xd + x].sum() - 1.5 * (1 - co_[yo + y, xo + x]).sum()
                        if s > tot[0]: tot = (s, y, x, u, f)
    if len(tot) < 5: return 0., np.zeros((256, 256, 4), 'uint8')
    s, y, x, u, f = tot; y0, x0 = y, x
    for u2 in (u - 5, u, u + 5):
        M = dau_riu_goc()[(u2 % 360, f)]; o = M[..., 3] > 128; mv, md, _ = _lop(M[..., :3].astype(float), o); ys, xs = np.nonzero(mv); yd, xd = np.nonzero(md); yo, xo = np.nonzero(o)
        for dy in range(-3, 4):
            for dx in range(-3, 4):
                y, x = y0 + dy, x0 + dx
                if y < 0 or x < 0 or y + 65 > va.shape[0] or x + 65 > va.shape[1]: continue
                s = 2 * va[ys + y, xs + x].sum() + 1.2 * den[yd + y, xd + x].sum() - 1.5 * (1 - co_[yo + y, xo + x]).sum()
                if s > tot[0]: tot = (s, y, x, u2 % 360, f)
    s, y, x, u, f = tot; W = np.zeros((352, 352, 4), 'uint8'); W[y:y + 65, x:x + 65] = dau_riu_goc()[(u, f)]; W = W[48:304, 48:304]; mv = _lop(W[..., :3].astype(float), W[..., 3] > 128)[0]; return s / (2 * mv.sum() + 1.2 * _lop(W[..., :3].astype(float), W[..., 3] > 128)[1].sum()), W
DIEM = {}
def _tach(b, k):
    a = np.array(Image.open(f'{G}{b}/{k:02d}.png').convert('RGBA')); a[a[..., 3] < 128] = 0; a[a[..., 3] > 0, 3] = 255; vet = None
    if (b, k) in BUI: a[_dg(BUI[(b, k)], a.shape[:2])] = 0
    if k in VET.get(b, ()):
        c = a[..., :3].astype(float); co = a[..., 3] > 0; mx, mn, L = c.max(-1), c.min(-1), c.mean(-1); r, g, bl = c[..., 0], c[..., 1], c[..., 2]
        d, W = do_riu(a); DIEM[(b, k)] = d; M = (W[..., 3] > 128) & (d > .35); M1 = nd.binary_dilation(M, K3)
        th = co & (mx - mn < 66) & (L > 62) | co & (r > 195) & (r - g > 30) & (r - g < 74) & (np.abs(g - bl) < 26); nau = co & (mx - mn < 70) & (L > 40) & (r > g + 14) & (np.abs(g - bl) < 14) & ~th; nau = nd.binary_opening(nau, K3); s = th | nau
        if (b, k) in GIU: s &= ~_dg(GIU[(b, k)], co.shape)
        J, m = nd.label(s & ~M); z = np.bincount(J.ravel(), minlength=m + 1); z[0] = 0; v = z[J] > 230; J2, m2 = nd.label(s & ~M & ~v & nd.binary_dilation(v, K3, 3)); z2 = np.bincount(J2.ravel(), minlength=m2 + 1); v |= (J2 > 0) & (z2[J2] < 70)
        yy, xx = np.mgrid[:256, :256]; than = np.argwhere(co & (mx - mn > 70) & (r < 180)).mean(0); xa = np.hypot(yy - than[0], xx - than[1]) > 21; J2, m2 = nd.label(s & ~M & ~v & xa); v |= np.isin(J2, np.setdiff1d(np.unique(J2[nd.binary_dilation(M | v, K3, 3)]), [0]))      # mảnh sót quanh đầu rìu
        if v.sum() > 60:
            vien = co & (L < 90) & (mx < 100) & nd.binary_dilation(v, K3, 2) & nd.binary_dilation(~co, K3, 1) & ~M1
            Js, ms = nd.label(s); lan = np.isin(Js, np.unique(Js[v])) & M; thay = lan & ~(_lop(W[..., :3].astype(float), M)[2] & th & (np.abs(c - W[..., :3]).sum(-1) < 60)); a[thay] = W[thay]      # chỗ vệt lấn lên đầu rìu: lấy lại điểm ảnh của rìu gốc
            thieu = M & (a[..., 3] == 0); a[thieu] = W[thieu]
            x = np.interp(L, [55, 130, 185, 245], [0, .33, .66, 1.]); do, vg, ng = np.array((196, 62, 26)), np.array((255, 190, 62)), np.array((255, 250, 222)); q = x[..., None]; mau = np.where(q < .5, do * (1 - 2 * q) + vg * 2 * q, vg * (2 - 2 * q) + ng * (2 * q - 1))
            o = np.zeros(a.shape, 'uint8'); o[v, :3] = mau[v].astype('uint8'); al = nd.gaussian_filter(v * np.interp(x, [0, .33, .66, 1], [0, 60, 160, 245]), .6); o[..., 3] = np.where(v, al, 0).astype('uint8'); vet = Image.fromarray(o); a[v | vien] = 0
    if k in DAT.get(b, ()):      # bụi mặt đất dính vào rìu: bỏ mọi mảng sáng hồng kem ngoài đầu rìu, dưới tầm cán
        c = a[..., :3].astype(float); co = a[..., 3] > 0; d, W = do_riu(a); M = W[..., 3] > 128; ty, tx = np.argwhere(M).mean(0); yy, xx = np.mgrid[:256, :256]; than = np.argwhere(co & (c.max(-1) - c.min(-1) > 70) & (c[..., 0] < 180)).mean(0); vung = (np.hypot(yy - than[0], (xx - than[1]) * .9) > 19) & (yy > ty - 4) & ~M
        x = vung & co & (c[..., 0] > 165) & (c[..., 2] > 100) & (c.mean(-1) > 130); x |= vung & co & nd.binary_dilation(x, K3, 2) & ~nd.binary_dilation(M, K3) & ((c.mean(-1) < 60) | (c[..., 0] - c[..., 2] < 70)); a[x] = 0; J, m = nd.label(x); th = M & ((a[..., 3] == 0) | nd.binary_dilation(x, K3) & (yy > ty + 8) & (c[..., :3].min(-1) > 150)); a[th] = W[th]
    I, m = nd.label(a[..., 3] > 0, K3); z = np.bincount(I.ravel(), minlength=m + 1); z[0] = 0; a[z[I] < z.max() * .5] = 0      # bụi, tia rời
    return Image.fromarray(a), vet
SACH = G + 'sach/'      # kết quả tách, lưu ra đĩa (khóa theo khung, đa giác xóa tay và số phiên bản)
BAN = 3
def nguoi34(b, k):
    b = b.replace('../kn34/', '')
    if (b, k) not in _n:
        f = f"{SACH}{b.replace('/', '_')}_{k:02d}_{hashlib.md5(repr((BAN, BUI.get((b, k)), GIU.get((b, k)), k in VET.get(b, ()), k in DAT.get(b, ()))).encode()).hexdigest()[:8]}"
        if not os.path.exists(f + '.png'):
            os.makedirs(SACH, exist_ok=True); a, v = _tach(b, k); t = f'{f}.{os.getpid()}'
            if v is not None: v.save(t, 'PNG'); os.replace(t, f + '_v.png')
            a.save(t, 'PNG'); os.replace(t, f + '.png')
        _n[(b, k)] = (Image.open(f + '.png').convert('RGBA'), Image.open(f + '_v.png').convert('RGBA') if os.path.exists(f + '_v.png') else None)
    return _n[(b, k)]


if __name__ == '__main__':      # python tools/riu_nu_dang34.py ra.png bộ khung,.. : trên = gốc, giữa = người, dưới = vệt
    o, b = sys.argv[1:3]; K = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else VET[b]; n = len(K); V = Image.new('RGB', (n * 200, 3 * 190), (110, 120, 100)); D = ImageDraw.Draw(V)
    for i, k in enumerate(K):
        g = Image.open(f'{G}{b}/{k:02d}.png').convert('RGBA'); p, v = nguoi34(b, k)
        for j, q in enumerate((g, p, v)): q is not None and V.paste(q.crop((28, 36, 228, 226)), (i * 200, j * 190), q.crop((28, 36, 228, 226)))
        D.text((i * 200 + 4, 4), f'{k} {DIEM.get((b, k), 0):.2f}', fill='yellow')
    V.save(o)
