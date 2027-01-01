"""Quái Thiên Niên Lâm (user chọn Mẫu 2 hươu, 29/12/2026).   py -X utf8 tools/quai_thien_nien.py   (ở thư mục project)
   Hươu trắng: hình PixelLab gen_ai/ban_do/moc/thien_nien_lam/quai/huou/<động tác>_<khung>.png, quay mặt sang phải.
   -> chien_dau/huou_trang.png (+_khoi): ô 144x144, chân ở hàng 138. 43 cột: đứng 0-3, đi 4-11, chạy 12-19, cúi đầu 20-22, húc 23-27, trúng đòn 28, ngã 29-36, uống nước 37-42.
   Yêu mộc rừng: chien_dau/yeu_moc.png đổi sang vỏ nâu, đầu mọc lá, mắt xanh -> chien_dau/yeu_moc_rung.png (+_khoi), xếp cột y như yêu mộc.
   Gai gỗ nó phóng: chien_dau/gai_moc.png (48x16, mũi hướng sang phải)."""
import sys
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
sys.path.insert(0, 'tools')
from nhan_vat_kho import luu, khoi
Q = 'gen_ai/ban_do/moc/thien_nien_lam/quai/huou/'
DS = [f'dung_{i}' for i in (1, 2, 3, 2)] + [f'di_{i}' for i in range(1, 9)] + [f'chay_{i}' for i in range(1, 9)] + ['huc_2', 'huc_3', 'huc_4'] + [f'huc_{i}' for i in range(4, 9)] + ['dau_4'] + [f'nga_{i}' for i in range(1, 9)] + [f'uong_{i}' for i in range(3, 9)]
def khung(t):
    a = np.array(Image.open(Q + t + '.png').convert('RGBA')); a[a[..., 3] < 128] = 0; a[a[..., 3] > 0, 3] = 255; lb, n = nd.label(a[..., 3] > 0, np.ones((3, 3))); d = nd.sum(a[..., 3] > 0, lb, range(n + 1)); a[(lb > 0) & (d[lb] < 60)] = 0
    if t.startswith('chay'): return Image.fromarray(a)                                         # đang phi thì chân được rời đất
    y = np.nonzero(a[..., 3].any(1))[0].max(); return Image.fromarray(np.roll(a, 137 - y, 0))
def yeu_moc_rung():
    a = np.array(Image.open('chien_dau/yeu_moc.png').convert('RGBA')).astype(float); h, w = a.shape[:2]; al = a[..., 3] > 127; r, g, b = a[..., 0], a[..., 1], a[..., 2]; l = a[..., :3] @ np.array([.3, .59, .11]); cao = a[..., :3].max(2) - a[..., :3].min(2)
    tim = al & (np.minimum(r, b) > g * 1.35) & (b > 60); trang = al & (l > 236); xam = al & (cao < 26) & (l > 74) & ~trang; o = np.zeros((h, w, 3)); rg = np.random.default_rng(3); n = np.tile(nd.gaussian_filter(rg.standard_normal((h, 184)), 1.1, mode='wrap'), (1, w // 184)); n /= n.std()
    VO = np.array([(20, 14, 12), (44, 30, 20), (72, 50, 30), (102, 74, 42), (136, 102, 58), (172, 136, 84)], float); LA = np.array([(24, 44, 18), (44, 78, 26), (74, 114, 34), (112, 152, 48), (156, 190, 72)], float)
    o[:] = VO[np.digitize(l, (20, 40, 64, 96, 134))]; m = np.array(a[..., :3]); s = al & (cao >= 26) & (l > 64); o[s] = m[s] * .5 + o[s] * .5 * np.array((1., .98, .92))
    tren = np.zeros((h, w), bool); tr = ~al; tr[1:] |= ~al[:-1]; tr[2:] |= ~al[:-2]; tren = al & tr & (n > .1); o[tren] = LA[np.digitize(l + n * 14, (24, 50, 90, 140))][tren]                       # rêu trên các mặt ngửa lên
    A2 = al.copy(); y = np.arange(h)[:, None] * np.ones((1, w)); dinh = np.zeros((h, w), bool)
    for c in range(w // 184):                                                                   # tán lá mọc trên đám cành ở đầu
        k = slice(c * 184, c * 184 + 184); X = xam[:, k]; ys, xs = np.nonzero(X)
        if len(ys) < 40: continue
        y0 = np.percentile(ys, 2); s = X & (y[:, k] < y0 + 34); e = nd.binary_dilation(nd.binary_opening(s | nd.binary_dilation(s), np.ones((2, 2))), iterations=2); e &= (n[:, k] + .35 * nd.gaussian_filter(s.astype(float), 2) * 6) > -.15; e |= s; dinh[:, k] = e & ~tim[:, k]
    mat = nd.binary_dilation(tim, iterations=2); d = dinh & ~mat & ~(al & ~xam & (y > 0) & (cao > 40) & (l > 60)); sg = nd.gaussian_filter(d.astype(float), (2.4, 2)); do = np.zeros((h, w)); do[2:-2] = sg[4:] - sg[:-4]; o[d] = LA[np.digitize(do * 3.2 + n * .34 + .1, (-.5, -.05, .42, .86))][d]; A2 |= d
    vien = d & ~nd.binary_erosion(A2, np.ones((3, 3))); o[vien] = (20, 32, 14); o[xam & ~d] = (np.stack([l * .80, l * .72, l * .46], -1))[xam & ~d]; o[tim] = np.array([(60, 110, 24), (150, 214, 50), (226, 255, 130)], float)[np.digitize(l, (44, 88))][tim]; o[trang] = (226, 246, 190); return Image.fromarray(np.dstack([o, np.where(A2, 255, 0)]).clip(0, 255).astype(np.uint8))
def gai():
    im = Image.new('RGBA', (48, 16)); D = ImageDraw.Draw(im); V = (28, 18, 12, 255); D.polygon([(4, 5), (30, 4), (47, 8), (30, 12), (4, 11), (8, 8)], fill=V); D.polygon([(7, 6), (30, 5), (44, 8), (30, 11), (7, 10), (10, 8)], fill=(120, 84, 46, 255)); D.polygon([(8, 6), (30, 5), (42, 7), (12, 7)], fill=(190, 148, 90, 255)); D.line([(12, 10), (32, 10)], fill=(78, 52, 30, 255)); D.polygon([(36, 7), (45, 8), (36, 9)], fill=(236, 214, 160, 255))
    for x, y, u in ((14, 5, -3), (20, 11, 3), (25, 4, -2)): D.line([(x, y), (x - 4, y + u)], fill=V); D.line([(x + 1, y), (x - 3, y + u)], fill=(110, 160, 50, 255))
    return im
if __name__ == '__main__':
    K = [khung(t) for t in DS]; W = Image.new('RGBA', (144 * len(K), 144)); [W.paste(k, (i * 144, 0)) for i, k in enumerate(K)]
    Y = yeu_moc_rung(); N = Y
    for t, im in (('huou_trang', W), ('yeu_moc_rung', N)): luu(im, f'chien_dau/{t}.png'); khoi(im, f'chien_dau/{t}_khoi.png')
    gai().save('chien_dau/gai_moc.png'); print(len(K), W.size, Y.size)
    if len(sys.argv) > 1:
        T = Image.new('RGB', (184 * 9, 136 * 4 + 60), (98, 132, 78))
        for i, c in enumerate((0, 6, 12, 14, 15, 16, 19, 20, 24, 28, 29, 30, 31, 32)): q = Y.crop((c * 184, 0, c * 184 + 184, 136)); T.paste(q, (i % 9 * 184, i // 9 * 136), q); q = Image.open('chien_dau/yeu_moc.png').convert('RGBA').crop((c * 184, 0, c * 184 + 184, 136)); T.paste(q, (i % 9 * 184, i // 9 * 136 + 272), q)
        q = gai().resize((144, 48), 0); T.paste(q, (10, 550), q); T.save(sys.argv[1])
