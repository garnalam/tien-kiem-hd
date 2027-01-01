"""Hình bụi chạy, nhiễu cho lửa và khói (31/12/2026).   py -X utf8 tools/bui_khoi_lua.py [ảnh xem thử]   (ở thư mục project)
   -> canh/khong_khi/bui_chay.png: 8 khung x 6 hàng, ô 32: hàng 0-2 cụm nhỏ (chân người), 3-5 cụm to (vó ngựa). Xám ba bậc sáng tối, màu lấy theo mặt đất lúc chạy.
   -> canh/khong_khi/nhieu_lua.png: 256x256, ba lớp nhiễu mây lặp kín, cho ngon_lua, khoi_lua, than_lua.gdshader."""
import sys, math
import numpy as np
from PIL import Image
from scipy import ndimage as nd
RA = 'canh/khong_khi/'
def nhieu(g, h, w, s): a = nd.gaussian_filter(g.standard_normal((h, w)), s, mode='wrap'); return a / a.std()
def cum(o, so, r0, r1, xoe, cao, seed, det=1.):                                              # một hàng 8 khung: các cục tròn nở ra, bay xoè, khung cuối rách lỗ rồi tan
    g = np.random.default_rng(seed); y, x = np.mgrid[0:o, 0:o] + .5; ds = [(g.uniform(-1, 1), g.uniform(0, 1), g.uniform(.65, 1.15), g.uniform(-.06, .10)) for _ in range(so)]; n = nhieu(g, o, o, 1.15); ra = []
    for f in range(8):
        t = f / 7; e = 1 - (1 - t) ** 2.2; cao_ = np.full((o, o), -9.); sang = np.zeros((o, o))
        for dx, dy, k, tr in ds:
            r = (r0 + (r1 - r0) * e) * k; cx = o / 2 + dx * xoe * (.35 + .65 * e); cy = o - 2 - r * .82 - dy * cao * (.25 + .75 * e); d2 = ((x - cx) ** 2 + (y - cy) ** 2) / r ** 2; z = np.sqrt(np.clip(1 - d2, 0, 1)); m = (d2 < 1) & (z * r + dy * 2 > cao_)
            cao_[m] = (z * r + dy * 2)[m]; sang[m] = (.55 * z + .42 * (x - cx) / r * .6 - .55 * (y - cy) / r + tr)[m]
        co = cao_ > -9; ria = nd.distance_transform_edt(np.pad(co, 1))[1:-1, 1:-1]; tan = max(0, (t - .42) / .58); co &= (n * .42 + np.clip(ria / (r1 * .8), 0, 1) * 1.1 - .2) > tan * 1.75 * det - .62
        lv = np.digitize(sang + n * .07, (.12, .52, .86)); gia = np.array((148., 196, 232, 255))[lv]; a = np.zeros((o, o, 4)); a[..., :3] = gia[..., None]; a[..., 3] = np.where(co, np.array((235., 235, 235, 235, 215, 180, 140, 95))[f], 0); ra.append(a)
    return np.concatenate(ra, 1)
def may(g, n=256):                                                                           # nhiễu mây nhiều lớp, lặp kín bốn mép
    f = np.hypot(np.fft.fftfreq(n)[:, None], np.fft.fftfreq(n)[None]) * n; f[0, 0] = 1; F = np.fft.fft2(g.standard_normal((n, n))) * np.where((f >= 3) & (f < 70), f ** -1.75, 0); a = np.fft.ifft2(F).real; r = np.argsort(np.argsort(a.ravel())).reshape(n, n) / n ** 2; return r
im = lambda a: Image.fromarray(a.clip(0, 255).astype(np.uint8))
B = im(np.concatenate([cum(32, 4, 1.8, 4.2, 5.5, 4, 10 + i) for i in range(3)] + [cum(32, 7, 2.6, 7.0, 8.2, 8, 20 + i) for i in range(3)])); B.save(RA + 'bui_chay.png')
g = np.random.default_rng(12); N = im(np.dstack([may(g) * 255 for _ in range(3)])); N.save(RA + 'nhieu_lua.png')
if len(sys.argv) > 1:
    T = Image.new('RGB', (1280, 1010), (232, 178, 108)); y = 0
    for q, k in ((B, 3), (N, 1)): q = q.resize((q.width * k, q.height * k), 0); T.paste(q, (0, y), q if q.mode == 'RGBA' else None); y += q.height + 6
    T.save(sys.argv[1])
