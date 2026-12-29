"""Quái Liên Hoa Trạch (user chọn Mẫu 2 yêu ngư, 29/12/2026).   py -X utf8 tools/quai_lien_hoa.py   (ở thư mục project)
   Yêu ngư: hình PixelLab gen_ai/ban_do/thuy/lien_hoa_trach/quai/yeu_ngu/<động tác>_<khung>.png, quay mặt sang phải.
   -> chien_dau/yeu_ngu.png (+_khoi): ô 84x84 (thu từ hình gốc 144), đuôi ở hàng 80. 29 cột: đứng 0-3, quẫy 4-11, lấy hơi 12-14, phun 15-19, trúng đòn 20, chết nổi ngang 21-28.
   Cua đồng: chien_dau/cua_da.png bỏ san hô, mai rêu xám đổi sang nâu bùn -> cua_dong.png. Ếch đồng: thiem_yeu.png đổi sang xanh lá, bụng vàng nhạt -> ech_dong.png.
   Tia nước nó phun: chien_dau/nuoc_phun.png (48x16, đầu tia hướng sang phải)."""
import sys
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
sys.path.insert(0, 'tools')
from nhan_vat_kho import luu, khoi
Q = 'gen_ai/ban_do/thuy/lien_hoa_trach/quai/yeu_ngu/'
CO = 84                                                                                       # cỡ ô sau khi thu nhỏ (hình gốc 144)
DS = [f'dung_{i}' for i in range(1, 5)] + [f'boi_{i}' for i in range(1, 9)] + ['phun_1', 'phun_2', 'phun_3'] + [f'phun_{i}' for i in range(4, 9)] + ['dau_3'] + [f'nga_{i}' for i in range(1, 9)]
def khung(t):
    a = np.array(Image.open(Q + t + '.png').convert('RGBA')); a[a[..., 3] < 128] = 0; l = a[..., :3].astype(int).sum(2) / 3
    if t[:4] in ('phun', 'dau_'): x = np.arange(144)[None, :] * np.ones((144, 1)); a[(l > 150) & (x > 96)] = 0                # vệt sáng vẽ thừa trước miệng
    a[a[..., 3] > 0, 3] = 255; lb, n = nd.label(a[..., 3] > 0, np.ones((3, 3))); d = nd.sum(a[..., 3] > 0, lb, range(n + 1)); a[(lb > 0) & (d[lb] < 60)] = 0
    b = a.astype(float); al = b[..., 3:] / 255; k = lambda q: np.array(Image.fromarray(q.astype(np.float32)).resize((CO, CO), Image.LANCZOS)); A = k(al[..., 0]); o = np.stack([k(b[..., i] * al[..., 0]) for i in range(3)], -1) / np.maximum(A, .05)[..., None]      # thu nhỏ (user: con cá to quá), kẻ lại viền sẫm
    m = A > .5; m &= ~nd.binary_hit_or_miss(m, [[0, 0, 0], [0, 1, 0], [0, 0, 0]]); o += (o - nd.gaussian_filter(o, (1, 1, 0))) * .45; v = m & ~nd.binary_erosion(m); o[v] = o[v] * .55; return Image.fromarray(np.dstack([o, m * 255.]).clip(0, 255).astype(np.uint8))
def doc(k): a = np.array(Image.open(f'chien_dau/{k}.png').convert('RGBA')).astype(float); return a, a[..., 3] > 127, a[..., 0], a[..., 1], a[..., 2], a[..., :3] @ np.array([.3, .59, .11])
def bac(l, moc, mau): return np.array(mau, float)[np.digitize(l, moc)]
def anh(o, al): return Image.fromarray(np.dstack([o, np.where(al, 255, 0)]).clip(0, 255).astype(np.uint8))
def cua_dong():
    a, al, r, g, b, l = doc('cua_da'); w = 102; san = al & (r > g * 1.45) & (b > g * 1.05) & (r > 110); o = a[..., :3].copy(); A2 = al.copy()
    sh = al & ~san & (g > r * .86) & (l > 26); MAI = [(48, 32, 18), (78, 52, 28), (108, 76, 40), (140, 102, 56), (170, 132, 78), (198, 164, 108)]
    o[sh] = bac(l, (44, 72, 104, 140, 184), MAI)[sh]
    for c in range(a.shape[1] // w):
        k = slice(c * w, c * w + w); s = san[:, k]; than = al[:, k] & ~nd.binary_dilation(s, np.ones((3, 3)), iterations=2); than = nd.binary_closing(than, np.ones((3, 3)), iterations=3) & al[:, k]; bo = nd.binary_dilation(s, np.ones((3, 3)), iterations=2) & al[:, k] & ~than; A2[:, k] &= ~bo
        con = s & than; o[:, k][con] = MAI[2]
        lb, n = nd.label(A2[:, k], np.ones((3, 3))); d = nd.sum(A2[:, k], lb, range(n + 1)); A2[:, k] &= ~((lb > 0) & (d[lb] < 30))
    cam = al & (r > g * 1.5) & ~san; ma = A2 & ~nd.binary_dilation(cam, iterations=1); gon = nd.binary_opening(ma, np.ones((1, 11))); y_ = np.arange(72)[:, None]                       # gọt cục đế san hô nhô khỏi mai
    for c in range(a.shape[1] // w):
        k = slice(c * w, c * w + w); du = ma[:, k] & ~gon[:, k]; lb, n = nd.label(du); ys = np.nonzero(gon[:, k].any(1))[0]
        for i in range(1, n + 1):
            t = lb == i; yy = np.nonzero(t)[0]
            if t.sum() < 90 and len(ys) and (yy.max() <= ys.min() + 1 and c < 23 or c > 28 and yy.max() <= ys.min() + 1 or 22 < c < 29 and yy.min() >= ys.max() - 1): A2[:, k] &= ~t
    vien = A2 & ~nd.binary_erosion(A2) & nd.binary_dilation(al & ~A2, iterations=1); o[vien] = (34, 22, 14); return anh(o, A2)
def ech_dong():
    a, al, r, g, b, l = doc('thiem_yeu'); o = a[..., :3].copy(); luoi = al & (r > g * 1.7) & (r > 90); bung = al & ~luoi & (l > 138); da = al & ~luoi & ~bung
    o[da] = bac(l, (22, 44, 66, 90, 114), [(14, 24, 14), (28, 54, 22), (48, 86, 28), (76, 122, 36), (112, 158, 52), (150, 190, 82)])[da]; o[bung] = bac(l, (160, 190, 222), [(176, 178, 104), (208, 206, 138), (234, 230, 176), (250, 248, 218)])[bung]
    u = al & (b > g * 1.18) & (l > 70) & (l < 190) & ~luoi; o[u] = bac(l, (100, 140), [(140, 104, 28), (204, 158, 44), (244, 208, 90)])[u]; return anh(o, al)       # mụn tím và mắt -> đốm vàng
def nuoc():
    im = Image.new('RGBA', (48, 16)); D = ImageDraw.Draw(im); V, M, S, T = (22, 60, 110, 255), (58, 134, 196, 255), (128, 204, 232, 255), (236, 250, 255, 255)
    D.polygon([(1, 8), (14, 5), (30, 3), (38, 2), (30, 13), (14, 11)], fill=V); D.ellipse((28, 1, 46, 14), fill=V); D.polygon([(6, 8), (16, 6), (31, 4), (31, 11), (16, 10)], fill=M); D.ellipse((30, 3, 44, 12), fill=M); D.polygon([(14, 7), (32, 5), (40, 5), (32, 8)], fill=S); D.ellipse((34, 4, 41, 8), fill=S); D.rectangle((37, 4, 40, 5), fill=T); D.line([(20, 6), (26, 6)], fill=T)
    for x, y in ((3, 4), (9, 12), (17, 14), (12, 2)): D.rectangle((x, y, x + 1, y + 1), fill=S)
    return im
if __name__ == '__main__':
    K = [khung(t) for t in DS]; W = Image.new('RGBA', (CO * len(K), CO)); [W.paste(k, (i * CO, 0)) for i, k in enumerate(K)]; C, E = cua_dong(), ech_dong()
    for t, im in (('yeu_ngu', W), ('cua_dong', C), ('ech_dong', E)): luu(im, f'chien_dau/{t}.png'); khoi(im, f'chien_dau/{t}_khoi.png')
    nuoc().save('chien_dau/nuoc_phun.png'); print(len(K), W.size, C.size, E.size)
    if len(sys.argv) > 1:
        T = Image.new('RGB', (1500, 1010), (110, 150, 90))
        for i in range(29): q = W.crop((i * CO, 0, i * CO + CO, CO)); T.paste((70, 130, 156), (i % 10 * 150, i // 10 * 145, i % 10 * 150 + 150, i // 10 * 145 + 145)); T.paste(q, (i % 10 * 150, i // 10 * 145), q)
        for j, (im, w, cs) in enumerate(((C, 102, (0, 5, 13, 15, 17, 20, 24, 28, 29, 31)), (E, 80, (0, 5, 7, 12, 13, 15, 16, 20, 24, 28)))):
            for i, c in enumerate(cs): q = im.crop((c * w, 0, c * w + w, im.height)); q = q.resize((q.width * 2, q.height * 2), 0); T.paste(q, (i * (150 if w == 80 else 148) - 20, 440 + j * 150), q)
        q = nuoc().resize((288, 96), 0); T.paste(q, (20, 800), q); T.save(sys.argv[1])
