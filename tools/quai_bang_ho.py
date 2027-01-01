"""Quái Băng Hồ (user chọn gấu mẫu 3, tinh linh băng mẫu 3, 29/12/2026).   python -X utf8 tools/quai_bang_ho.py [ảnh xem thử]   (ở thư mục project)
   Hình PixelLab gen_ai/ban_do/kim/bang_ho/quai/<gau|tinh_linh>/<động tác>_<khung>.png (144x128, chân gấu ở hàng 112), quay mặt sang phải.
   -> chien_dau/gau_tuyet.png (+_khoi): ô 128x104, chân ở hàng 96. 37 cột: đứng 0-3, đi 4-11, chạy 12-19, giơ vuốt 20-22, tát 23-27, trúng đòn 28, gục 29-36.
   -> chien_dau/trum_gau.png (+_khoi): như trên, ô 180x144, chân ở hàng 134; to hơn, lông tím đen, mắt đỏ (gấu bị quỷ nhập).
   -> chien_dau/tinh_linh_bang.png (+_khoi): ô 112x88, đất ở hàng 82. 29 cột: đứng 0-3, bay 4-11, vung tay 12-14, ném 15-19, trúng đòn 20, vỡ tan 21-28 (hai động tác cuối dựng bằng code).
   -> chien_dau/manh_bang.png: mảnh băng nhọn tinh linh ném ra, 48x16."""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
sys.path.insert(0, 'tools')
from nhan_vat_kho import luu, khoi
G = 'gen_ai/ban_do/kim/bang_ho/quai/'
def mo(k, t):
    a = np.array(Image.open(f'{G}{k}/{t}.png').convert('RGBA')); a[a[..., 3] < 128] = 0; a[a[..., 3] > 0, 3] = 255; lb, n = nd.label(a[..., 3] > 0, np.ones((3, 3))); d = nd.sum(a[..., 3] > 0, lb, range(n + 1)); a[(lb > 0) & (d[lb] < (60 if k == 'gau' else 5))] = 0; return a
def thu(a, k, o, dx=0, dy=0, goc=(72, 112)):                                                   # đổi cỡ k lần, giữ nét, kẻ lại viền sẫm; o = (rộng, cao, hàng chân)
    CW, CH, CF = o; al = a[..., 3] / 255.; S = 4; bx, by = goc[0] - (CW / 2 + dx) / k, goc[1] - (CF + dy) / k
    def lay(ch): return np.array(Image.fromarray(ch.astype(np.float32)).transform((CW * S, CH * S), Image.AFFINE, (1 / k / S, 0, bx, 0, 1 / k / S, by), Image.NEAREST)).reshape(CH, S, CW, S).mean((1, 3))
    A = lay(al); c = np.stack([lay(a[..., i] * al) for i in range(3)], -1) / np.maximum(A, .05)[..., None]; m = A >= .46; lb, n = nd.label(m, np.ones((3, 3))); d = nd.sum(m, lb, range(n + 1)); m &= d[lb] > 3
    c += (c - nd.gaussian_filter(c, (.8, .8, 0))) * .40; v = m & ~nd.binary_erosion(m); c[v] *= .70; return np.dstack([c, m * 255.]).clip(0, 255).astype(np.uint8)
def ghep(ds): h, w = ds[0].shape[:2]; W = Image.new('RGBA', (w * len(ds), h)); [W.paste(Image.fromarray(k), (i * w, 0)) for i, k in enumerate(ds)]; return W
D_GAU = [('dung_0', 0), ('dung_1', 0), ('dung_2', 0), ('dung_1', 0)] + [(f'di_{i}', 0) for i in range(1, 9)] + [(f'chay_{i}', 0) for i in range(1, 9)] + [('danh_2', -2), ('danh_3', -2), ('danh_4', 0), ('danh_5', 4), ('danh_6', 8), ('danh_6', 7), ('danh_7', 4), ('danh_8', 0), ('dau_2', -3)] + [(f'nga_{i}', 0) for i in range(1, 9)]
O_GAU, O_TRUM, O_TL = (128, 104, 96), (180, 144, 134), (112, 88, 82)
def gau(): return ghep([thu(mo('gau', t), .80, O_GAU, dx) for t, dx in D_GAU])
# ---- trùm: mắt tìm bằng cách dò mẫu mắt của khung đứng trong từng khung ----
def do_mat(a, mau, yx):
    L = a[..., :3].astype(float) @ np.array((.3, .59, .11)) * (a[..., 3] > 0); h, w = mau.shape; tot = (1e18, yx)
    for y in range(max(4, yx[0] - 26), min(L.shape[0] - h, yx[0] + 50)):
        for x in range(max(4, yx[1] - 26), min(L.shape[1] - w, yx[1] + 26)):
            q = L[y - h // 2:y - h // 2 + h, x - w // 2:x - w // 2 + w]
            if q.shape == mau.shape: s = ((q - mau) ** 2).mean() + .6 * np.hypot(y - yx[0], x - yx[1]); tot = min(tot, (s, (y, x)))
    return tot
def trum(MAT, k=1.14):
    R = []
    for t, dx in D_GAU:
        a = mo('gau', t); o = thu(a, k, O_TRUM, dx * 1.4); v = o[..., 3] > 0; l = o[..., :3].astype(float) @ np.array((.3, .59, .11)); y_, x_ = np.mgrid[0:o.shape[0], 0:o.shape[1]]; c = np.stack([np.interp(l, (0, 60, 130, 200, 255), q) for q in ((8, 17, 33, 58, 102), (6, 13, 25, 45, 88), (13, 24, 42, 69, 116))], -1)
        c += np.array((26, 0, 10)) * np.clip((y_ - 96) / 40, 0, 1)[..., None] * (l > 60)[..., None]                       # bụng và chân ngả đỏ thẫm
        han = (np.abs(np.sin(x_ * .17 + 1.9 * np.sin(y_ * .11)) - .02) < .05) & (y_ > 52) & (y_ < 112) & (x_ > 34) & (x_ < 122) & (l > 90) & (np.sin(x_ * .09 + y_ * .13) > .1); c[han] = (176, 44, 62)      # vết nứt đỏ âm ỉ trên lông
        if t in MAT and MAT[t]: ey, ex = MAT[t]; px, py = (ex - 72) * k + O_TRUM[0] / 2 + dx * 1.4, (ey - 112) * k + O_TRUM[2]; r = np.hypot(x_ - px, (y_ - py) * 1.2); q = (r < 5) & v; c[q] = c[q] * .6 + np.array((86, 8, 14)); c[(r < 2.6) & v] = (240, 40, 34); c[(r < 1.3) & v] = (255, 214, 120)
        R.append(np.dstack([c, v * 255.]).clip(0, 255).astype(np.uint8))
    return ghep(R)
def mat_gau():
    g = mo('gau', 'dung_0'); L = g[..., :3].astype(float) @ np.array((.3, .59, .11)) * (g[..., 3] > 0); y, x = MAT0; mau = L[y - 4:y + 5, x - 5:x + 6]; R = {'dung_0': MAT0}
    for t in dict.fromkeys(t for t, _ in D_GAU):
        truoc = R.get(t[:-1] + str(int(t[-1]) - 1), MAT0); s, p = do_mat(mo('gau', t), mau, truoc); R[t] = p
    R.update(CHINH); return R
MAT0 = (64, 113); CHINH = {'nga_7': None, 'nga_8': None}      # gục hẳn thì mắt tắt
# ---- tinh linh: bay nhấp nhô; trúng đòn ngả ra sau, sáng bạc; chết thì vỡ thành mảnh rơi xuống ----
def tinh_linh():
    k, K, g = 'tinh_linh', .60, (66, 126); N = [0, -1, -2, -1]; D = [thu(mo(k, f'di_{i}'), K, O_TL, 0, N[j], g) for j, i in enumerate((8, 2, 4, 6))] + [thu(mo(k, f'di_{i}'), K, O_TL, 0, N[(i - 1) // 2 % 4], g) for i in range(1, 9)]
    D += [thu(mo(k, f'danh_{i}'), K, O_TL, dx, 0, g) for i, dx in ((1, -1), (3, -3), (5, -3), (6, 3), (7, 4), (8, 3), (8, 1), (1, 0))]
    a = np.array(Image.fromarray(mo(k, 'dung_0')).rotate(17, Image.NEAREST, center=(66, 90), translate=(-5, 0))); v = a[..., 3] > 0; a[v, :3] = (a[v, :3] * .72 + np.array((226, 242, 255)) * .28).astype(np.uint8); D.append(thu(a, K, O_TL, 0, 0, g))
    b = thu(mo(k, 'dung_0'), K, O_TL, 0, 0, g); r = np.random.default_rng(8); ys, xs = np.nonzero(b[..., 3]); n = 26; ch = r.choice(len(ys), n, replace=False); cy, cx = ys[ch].astype(float), xs[ch].astype(float); o = np.argmin((ys[:, None] - cy) ** 2 + (xs[:, None] - cx) ** 2, 1); vx, vy, xoay, tre = r.uniform(-16, 16, n) + (cx - 56) * .5, r.uniform(-34, -4, n), r.uniform(-5, 5, n), (cy - cy.min()) / 90
    dat = r.uniform(79, 83, n)
    for f in range(8):
        W = np.zeros_like(b); t_ = f * .085 + (.03 if f else .0)
        for i in np.argsort(cy):
            tt = max(0, t_ - tre[i] * .12); q = o == i; y0 = cy[i] + vy[i] * tt + 260 * tt * tt; cham = y0 > dat[i] - 2; y0 = min(y0, dat[i] - 2); go = xoay[i] * min(tt, .34); x0 = cx[i] + vx[i] * min(tt, .42); dy, dx = ys[q] - cy[i], xs[q] - cx[i]
            for s in (0, .5): Y = np.round(y0 + (dx * np.sin(go) + (dy + s) * np.cos(go)) * (.62 if cham else 1)).astype(int); X = np.round(x0 + dx * np.cos(go) - (dy + s) * np.sin(go)).astype(int); z = (Y >= 0) & (Y < 88) & (X >= 0) & (X < 112); W[Y[z], X[z]] = b[ys[q][z], xs[q][z]]
        m = 1 - .05 * f; W[..., :3] = (W[..., :3] * np.array((m * .96, m * .98, 1))).astype(np.uint8); D.append(W)
    return ghep(D)
def manh_bang():
    a = np.zeros((16, 48, 4), np.uint8); y, x = np.mgrid[0:16, 0:48]; t = (x - 8) / 38; w = np.where(t < .62, 1.2 + 3.6 * t / .62, 4.8 * (1 - t) / .38); d = y - 7.5; v = (x >= 8) & (x < 46) & (np.abs(d) <= w); a[v] = (92, 164, 224, 255); a[v & (d < -.2 * w)] = (190, 232, 252, 255); a[v & (np.abs(d) < .8)] = (240, 252, 255, 255); a[v & (d > .45 * w)] = (52, 108, 180, 255)
    for x0, y0, r in ((4, 5, 1), (6, 11, 1), (1, 9, 1)): a[y0:y0 + r + 1, x0:x0 + r + 1] = (206, 238, 252, 255)
    e = nd.binary_dilation(a[..., 3] > 0) & (a[..., 3] == 0) & (x > 7); a[e] = (22, 44, 92, 255); return Image.fromarray(a)
if __name__ == '__main__':
    M = mat_gau(); print({k: tuple(int(i) for i in v) if v else v for k, v in M.items()}); R = {'gau_tuyet': (gau(), 128), 'trum_gau': (trum(M), 180), 'tinh_linh_bang': (tinh_linh(), 112)}
    for t, (im, w) in R.items(): luu(im, f'chien_dau/{t}.png'); khoi(im, f'chien_dau/{t}_khoi.png'); print(t, im.size, im.width // w)
    manh_bang().save('chien_dau/manh_bang.png')
    if len(sys.argv) > 1:
        T = Image.new('RGB', (13 * 130, 1420), (120, 152, 200)); y = 0
        for t, c_, h in (('gau_tuyet', 13, 104), ('trum_gau', 9, 144), ('tinh_linh_bang', 15, 88)):
            im, w = R[t]
            for c in range(im.width // w): q = im.crop((c * w, 0, c * w + w, im.height)); T.paste(q, (c % c_ * w, y + c // c_ * h), q)
            y += (im.width // w + c_ - 1) // c_ * h
        x = 10
        for f, w, h in (('cuop', 98, 76), ('quai_tuyet', 112, 80)): q = Image.open(f'chien_dau/{f}.png').convert('RGBA').crop((0, 0, w, h)); T.paste(q, (x, y + 60), q); x += 120
        for t in R: im, w = R[t]; q = im.crop((0, 0, w, im.height)); T.paste(q, (x, y + 136 - im.height + 6), q); x += w
        q = manh_bang(); T.paste(q, (x, y + 90), q); T.crop((0, 0, T.width, y + 150)).save(sys.argv[1]); print(T.width, y + 150)
