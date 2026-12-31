"""Quái và người Kiếm Trủng: Đảo Đá Cao Nhất (31/12/2026).   py -X utf8 tools/quai_kiem_trung_dinh.py [ảnh xem thử]   (ở thư mục project)
   Hình PixelLab gen_ai/ban_do/kim/kiem_trung_dinh/quai/<ai>_<động tác>_<khung>.png, quay mặt sang phải; màu vàng, máu quỷ nhuộm ở đây, cung kiếm vẽ thêm ở đây.
   -> chien_dau/thay_<gay|manh|song|lua>.png (+_khoi): bốn người thầy cũ, ô 176x124, chân ở hàng 118.
   -> chien_dau/trum_bong.png (+_khoi): cái bóng trên đảo cao nhất, ô 250x180, chân ở hàng 172.
   33 cột: đứng 0-3, đi 4-11, lấy đà 12-14, đánh 15-19, trúng đòn 20, quỳ rồi tan thành bụi vàng 21-28, quỳ -> đứng dậy 29-32.
   -> canh/nguoi/{co_thanh_loan_ngoi,tham_tung}.png (+_khoi): ô 160, chân ở (80, 140), 7 hàng 8 khung như canh/nguoi_cho.gd."""
import sys, math
import numpy as np
from PIL import Image
from scipy import ndimage as nd
sys.path.insert(0, 'tools')
from nhan_vat_kho import luu, khoi
from quai_vach_day_leo import thu, bang
Q = 'gen_ai/ban_do/kim/kiem_trung_dinh/quai/'; lum = lambda a: a[..., :3] @ np.array([.3, .59, .11])
VANG = np.array([(112, 52, 10), (170, 92, 14), (220, 144, 34), (250, 196, 72), (255, 238, 156)], float); BONG = np.array([(40, 14, 22), (86, 30, 24), (150, 78, 22), (232, 164, 48), (255, 240, 170)], float); XANH = np.array([(22, 60, 130), (40, 112, 200), (96, 184, 250), (200, 238, 255)], float)
def doc(t):
    a = np.array(Image.open(Q + t + '.png').convert('RGBA')).astype(float); a[a[..., 3] < 128] = 0; r, g, b = a[..., 0], a[..., 1], a[..., 2]
    a[(g > 190) & (b > 170) & (r < 150)] = 0; lb, n = nd.label(a[..., 3] > 0, np.ones((3, 3))); d = nd.sum(a[..., 3] > 0, lb, range(n + 1)); k = int(np.argmax(d[1:])) + 1; a[(lb != k) & (d[lb] < 60)] = 0; return a      # bỏ vệt xanh ngọc máy vẽ thêm, bỏ mảng vụn
def day(a): return int(np.flatnonzero((a[..., 3] > 0).sum(1) > 4)[-1])
def nhuom(a, B, chan, gamma=.8, lua=False, cao_do=26):                                        # a: ô đã thu; nhuộm theo sáng tối, chân ngả đỏ máu, viền sáng
    al = a[..., 3] > 0; r, g, b = a[..., 0], a[..., 1], a[..., 2]; l = lum(a); c = B[np.digitize(np.clip((l - 8) / 190, 0, 1) ** gamma, (.18, .40, .62, .84))]
    y = np.mgrid[:a.shape[0], :a.shape[1]][0]; q = np.round(np.clip((y - (chan - cao_do)) / cao_do, 0, 1) * 5) / 5 * .8; c = c * (1 - q[..., None]) + np.array((112, 8, 40.)) * q[..., None]
    v = al & ~nd.binary_erosion(np.pad(al, 1))[1:-1, 1:-1]; c[v] = np.where((q[v] > .3)[:, None], (150, 26, 44), (232, 158, 40))
    if lua: x = al & (b > r * 1.35) & (b > 90); x = nd.binary_dilation(x, iterations=1) & al & (b > r * 1.1); c[x] = XANH[np.digitize(l, (60, 100, 150))][x]
    return np.dstack([c, al * 255.])
def cung(a, cx, cy, rx, ry, a0, a1, day_, mau, dam=1.):                                       # vệt kiếm hình lưỡi liềm từ góc a0 (đuôi mảnh) tới a1 (đầu dày); độ, 0 = phải, dương = xuống; chỉ vẽ sau lưng hình
    y, x = np.mgrid[:a.shape[0], :a.shape[1]] + .5; X, Y = (x - cx) / rx, (y - cy) / ry; ro = np.hypot(X, Y); g = np.degrees(np.arctan2(Y, X)); u = ((g - a0) * np.sign(a1 - a0)) % 360 / abs(a1 - a0); d = day_ * np.sqrt(np.clip(u, 0, 1)) * np.clip((1.04 - u) / .12, 0, 1); w = (1 - ro) / np.maximum(d, 1e-3)
    ok = (u > 0) & (u < 1) & (w >= 0) & (w < 1) & (a[..., 3] == 0) & (((x.astype(int) // 2 * 7 + y.astype(int) // 2 * 3) % 11) / 11 < dam * (.35 + u)); k = np.clip((w * 3.2).astype(int), 0, 2); a[ok, :3] = np.array(mau, float)[k][ok]; a[ok, 3] = 255; return a
def tan(a, k, chan, hat=5):                                                                  # k 0..1: rã từ trên xuống thành bụi vàng bay lên
    g = np.random.default_rng(hat); H, W = a.shape[:2]; n = np.kron(g.random((H // 2 + 1, W // 2 + 1)), np.ones((2, 2)))[:H, :W]; al = a[..., 3] > 0; ys = np.flatnonzero(al.any(1)); y = (np.mgrid[:H, :W][0] - ys[0]) / max(1, ys[-1] - ys[0]); mat = al & (n * .55 + y * .45 < k); o = a.copy(); o[mat] = 0
    for yy, xx in zip(*np.nonzero(mat)):
        if g.random() < .13 * (1.15 - k): p, x = int(yy - 5 - 36 * k * g.random()), int(xx + g.integers(-6, 7)); (0 <= p < H - 1 and 0 <= x < W - 1) and o.__setitem__((slice(p, p + 2), x), (255, int(g.integers(170, 235)), 90, 255))
    return o
TRANG = [(255, 252, 226), (255, 226, 130), (240, 166, 50)]; LAM = [(240, 252, 255), (130, 208, 255), (52, 122, 214)]; DO_ = [(255, 246, 200), (255, 190, 70), (214, 60, 40)]
def lam(ai, K, CW, CH, CHAN, TAM, B, tam, da, danh, ve, lua=False, gamma=.8, cao_do=26):
    # tam: cột tâm người trong hình gốc; da, danh: khung lấy đà, đánh; ve: {thứ tự trong danh: [cung...]}; mỗi khung (số, lệch x)
    def f(t, dx=0): a = doc(t); return nhuom(np.array(thu(a, K, CW, CH, (tam, day(a)), (TAM + dx, CHAN))).astype(float), B, CHAN, gamma, lua, cao_do)
    lun = lambda a, n: np.concatenate([np.zeros((n, *a.shape[1:])), a[:CHAN - 14 - n], a[CHAN - 14:]]) if n else a      # thở: thân hạ xuống n điểm, bàn chân đứng yên
    g0 = f(f'{ai}_di_0'); dung = [g0, lun(g0, 1), lun(g0, 2), lun(g0, 1)]; di = [f(f'{ai}_di_{i}') for i in range(1, 9)]; D = lambda p: f(f'{ai}_danh_{p[0]}', p[1]) if isinstance(p, tuple) else f(f'{ai}_danh_{p}')
    A = [D(p) for p in da]; E = [D(p) for p in danh]
    for i, ds in ve.items(): [cung(E[i], *c) for c in ds]
    ng = {i: f(f'{ai}_nga_{i}') for i in range(2, 9)}; tr = f(f'{ai}_nga_3', -4); nga = [ng[5], ng[6], ng[8]] + [tan(ng[8], k, CHAN) for k in (.2, .42, .62, .8, .94)]
    F = dung + di + A + E + [tr] + nga + [ng[8], ng[7], ng[5], ng[4]]; assert len(F) == 33, len(F); return [Image.fromarray(x.clip(0, 255).astype(np.uint8)) for x in F]
CO = dict(K=.86, CW=176, CH=124, CHAN=118, TAM=80)
AI = {'thay_gay': lambda: lam('gay', **CO, B=VANG, tam=78, da=(2, 3, 4), danh=((5, 4), (6, 8), (7, 6), 8, 1), ve={0: [(88, 62, 78, 30, 205, 350, .42, TRANG)], 1: [(92, 64, 78, 30, 250, 372, .30, TRANG, .7)]}),
      'thay_manh': lambda: lam('manh', **CO, B=VANG, tam=76, da=(2, 3, 5), danh=((6, 12), (6, 16), (7, 8), 8, 0), ve={0: [(96, 52, 74, 7, 180, 358, .9, TRANG)], 1: [(100, 52, 74, 5, 200, 358, .8, TRANG, .6)]}),
      'thay_song': lambda: lam('song', **CO, B=VANG, tam=78, da=(2, 4, 5), danh=((7, 6), (3, 10), (3, 8), 8, 0), ve={0: [(88, 78, 62, 34, 190, 20, .5, TRANG)], 1: [(94, 72, 62, 50, 70, -62, .42, TRANG)], 2: [(94, 72, 62, 50, 20, -62, .22, TRANG, .5)]}),
      'thay_lua': lambda: lam('lua', **CO, B=VANG, tam=78, lua=True, da=(2, 3, 4), danh=((6, 4), (7, 6), (7, 4), 8, 0), ve={0: [(86, 74, 80, 34, 215, 372, .40, LAM)], 1: [(88, 78, 80, 32, 290, 395, .30, LAM, .8)]}),
      'trum_bong': lambda: lam('trum', K=.92, CW=250, CH=180, CHAN=172, TAM=112, B=BONG, gamma=.72, cao_do=34, tam=106, da=(1, 2, 3), danh=((6, 10), (6, 14), (7, 8), 8, 0), ve={0: [(124, 100, 104, 84, 230, 398, .40, DO_)], 1: [(126, 102, 106, 84, 300, 402, .28, DO_, .8)]})}
def nguoi():
    O = 160; ANH = lambda t: np.array(Image.open(Q + t + '.png').convert('RGBA'))
    def o(t, k, tam=None):
        a = ANH(t).astype(float); a[a[..., 3] < 128] = 0; xs = np.flatnonzero((a[..., 3] > 0).any(0)); return thu(a, k, O, O, ((xs[0] + xs[-1]) / 2 if tam is None else tam, day(a)), (80, 140))
    def ghi(ten, H): W = Image.new('RGBA', (O * 8, O * len(H))); [W.paste(im, (i * O, j * O)) for j, h in enumerate(H) for i, im in enumerate(h)]; luu(W, f'canh/nguoi/{ten}.png'); khoi(W, f'canh/nguoi/{ten}_khoi.png'); return W
    def ao_trang(im):                                                                       # áo xanh của máy vẽ nhuộm lại thành áo trắng viền vàng như Cố Thanh Loan ở Kim Điện
        a = np.array(im).astype(float); r, g, b = a[..., 0], a[..., 1], a[..., 2]; l = r * .3 + g * .59 + b * .11; k = (b > r + 14) & (l > 40); t = (l[k] / 255).clip(0, 1) ** .50; a[k, :3] = np.stack([t * 222, t * 236, 12 + t * 246], -1); return Image.fromarray(a.clip(0, 255).astype(np.uint8))
    L = [ao_trang(o(f'loan_dung_{i}', .86, 68)) for i in range(1, 9)]; A = ghi('co_thanh_loan_ngoi', [L] * 7)
    T = {h: [o(f'tung_{h}', 1.04)] * 8 for h in ('north', 'south', 'west')}; q = [o(f'tung_quet_{i}', 1.04, 64) for i in range(1, 9)]; return A, ghi('tham_tung', [T['north'], T['south'], T['west']] * 2 + [q])
if __name__ == '__main__':
    R = {t: h() for t, h in AI.items()}
    for t, F in R.items(): W = bang(F, *F[0].size); luu(W, f'chien_dau/{t}.png'); khoi(W, f'chien_dau/{t}_khoi.png'); print(t, W.size)
    N = nguoi()
    if len(sys.argv) > 1:
        T = Image.new('RGB', (11 * 176, 4 * 372 + 3 * 180), (72, 78, 120)); y = 0
        for t, F in R.items():
            w, h = F[0].size; c = 1936 // w
            for i, q_ in enumerate(F if t != 'trum_bong' else [F[j] for j in (0, 4, 6, 8, 12, 13, 14, 15, 16, 17, 18, 20, 21, 22, 23, 24, 25, 26, 27, 29, 31)]): T.paste(q_, (i % c * w, y + i // c * h), q_)
            y += math.ceil((33 if t != 'trum_bong' else 21) / c) * h
        T.save(sys.argv[1]); [n.save(sys.argv[1].replace('.png', f'_nguoi{i}.png')) for i, n in enumerate(N)]
