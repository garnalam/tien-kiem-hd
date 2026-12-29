"""Quái Rừng Ngập Mặn (user chọn cá sấu mẫu 3, nỏ mẫu 2, 29/12/2026).   py -X utf8 tools/quai_ngap_man.py [ảnh xem thử]   (ở thư mục project)
   Hình PixelLab gen_ai/ban_do/thuy/rung_ngap_man/quai/<ca_sau|lau_no>/<động tác>_<khung>.png, quay mặt sang phải.
   -> chien_dau/ca_sau.png (+_khoi): ô 140x64, chân ở hàng 60. 29 cột: đứng 0-3, bò 4-11, há mồm đớp 12-19, trúng đòn 20, lật ngửa 21-28.
   -> chien_dau/lau_no.png (+_khoi): ô 90x64 (thu một nửa từ hình gốc), chân ở hàng 62. 29 cột: đứng 0-3, đi 4-11, bắn nỏ 12-19, trúng đòn 20, ngã 21-28.
   Kẻ buôn lậu cầm đao: cuop.png đổi áo xanh chàm -> lau_dao.png. Cua bùn: cua_dong.png đổi mai xanh rêu, càng cam -> cua_bun.png. Mũi tên nỏ: ten_no.png (48x16, mũi hướng sang phải)."""
import sys
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
sys.path.insert(0, 'tools')
from nhan_vat_kho import luu, khoi
Q = 'gen_ai/ban_do/thuy/rung_ngap_man/quai/'
DS = [f'dung_{i}' for i in range(1, 5)] + [f'di_{i}' for i in range(1, 9)] + [f'danh_{i}' for i in range(1, 9)] + ['dau_3'] + [f'nga_{i}' for i in range(1, 9)]
def mo(k, t):
    a = np.array(Image.open(Q + k + '/' + t + '.png').convert('RGBA')); a[a[..., 3] < 128] = 0; a[a[..., 3] > 0, 3] = 255
    lb, n = nd.label(a[..., 3] > 0, np.ones((3, 3))); d = nd.sum(a[..., 3] > 0, lb, range(n + 1)); a[(lb > 0) & (d[lb] < 40)] = 0; return a
def nua(a):                                                                                   # thu một nửa, giữ nét, kẻ lại viền sẫm
    h, w = a.shape[0] // 2, a.shape[1] // 2; b = a[:h * 2, :w * 2].astype(float); al = (b[..., 3] / 255); q = lambda v: v.reshape(h, 2, w, 2).mean((1, 3)); A = q(al); o = np.stack([q(b[..., i] * al) for i in range(3)], -1) / np.maximum(A, .05)[..., None]
    m = A >= .5; o += (o - nd.gaussian_filter(o, (.8, .8, 0))) * .35; v = m & ~nd.binary_erosion(m); o[v] *= .62; return np.dstack([o, m * 255.]).clip(0, 255).astype(np.uint8)
def ghep(ds): h, w = ds[0].shape[:2]; W = Image.new('RGBA', (w * len(ds), h)); [W.paste(Image.fromarray(k), (i * w, 0)) for i, k in enumerate(ds)]; return W
def ca_sau(): return ghep([mo('ca_sau', t)[20:84, 5:145] for t in DS])
def lau_no():
    K = []
    for t in DS: b = nua(mo('lau_no', t)); o = np.zeros((64, 90, 4), np.uint8); o[:, 14:90] = b[:, :76]; K.append(o)
    return ghep(K)
def doc(k): a = np.array(Image.open(f'chien_dau/{k}.png').convert('RGBA')).astype(float); return a, a[..., 3] > 127, a[..., 0], a[..., 1], a[..., 2], a[..., :3] @ np.array([.3, .59, .11])
def bac(l, moc, mau): return np.array(mau, float)[np.digitize(l, moc)]
def anh(o, al): return Image.fromarray(np.dstack([o, np.where(al, 255, 0)]).clip(0, 255).astype(np.uint8))
def lau_dao():
    a, al, r, g, b, l = doc('cuop'); o = a[..., :3].copy(); da = (r > 118) & (r > g * 1.32); vai = al & ~da & (r > b * 1.12) & (l > 16) & (l < 150)
    o[vai] = bac(l, (28, 44, 62, 84, 110), [(12, 24, 30), (20, 42, 50), (30, 62, 70), (44, 86, 92), (66, 114, 116), (104, 150, 146)])[vai]
    return anh(o, al)
def cua_bun():
    a, al, r, g, b, l = doc('cua_dong'); o = a[..., :3].copy(); cam = al & (r > g * 1.5); mai = al & ~cam & (l > 26)
    o[mai] = bac(l, (48, 76, 104, 134, 162), [(20, 34, 26), (34, 58, 42), (54, 86, 58), (82, 116, 74), (118, 150, 96), (164, 188, 130)])[mai]; o[cam] = o[cam] * (1.08, 1.02, .8); return anh(o, al)
def ten():
    im = Image.new('RGBA', (48, 16)); D = ImageDraw.Draw(im); V = (34, 22, 18, 255); D.rectangle((6, 6, 38, 9), fill=V); D.rectangle((7, 7, 38, 8), fill=(170, 112, 62, 255)); D.line([(7, 7), (38, 7)], fill=(214, 156, 92, 255))
    D.polygon([(37, 3), (47, 7), (47, 8), (37, 12)], fill=V); D.polygon([(38, 5), (45, 7), (45, 8), (38, 10)], fill=(188, 200, 214, 255)); D.line([(38, 6), (43, 7)], fill=(244, 250, 255, 255))
    for e in (-1, 1): D.polygon([(2, 7.5 + e * 5), (10, 7.5 + e * 5), (15, 7.5 + e), (6, 7.5 + e)], fill=V); D.polygon([(4, 7.5 + e * 4), (9, 7.5 + e * 4), (12, 7.5 + e * 2), (7, 7.5 + e * 2)], fill=(214, 92, 70, 255))
    return im
if __name__ == '__main__':
    R = {'ca_sau': (ca_sau(), 140), 'lau_no': (lau_no(), 90), 'lau_dao': (lau_dao(), 98), 'cua_bun': (cua_bun(), 102)}
    for t, (im, w) in R.items(): luu(im, f'chien_dau/{t}.png'); khoi(im, f'chien_dau/{t}_khoi.png'); print(t, im.size, im.width // w)
    ten().save('chien_dau/ten_no.png')
    if len(sys.argv) > 1:
        T = Image.new('RGB', (1500, 900), (118, 98, 80)); y = 0
        for t, cs in (('ca_sau', (0, 6, 14, 15, 16, 18, 20, 28)), ('lau_no', (0, 5, 8, 12, 14, 16, 18, 20, 25, 28)), ('lau_dao', (0, 3, 6, 14, 16, 21, 23, 24, 28, 32)), ('cua_bun', (0, 5, 13, 15, 17, 20, 28, 29))):
            im, w = R[t]; x = 0
            for c in cs: q = im.crop((c * w, 0, c * w + w, im.height)).resize((w * 2, im.height * 2), 0); T.paste(q, (x, y), q); x += min(w * 2, 186) if t != 'ca_sau' else 186
            y += 190 if t != 'ca_sau' else 150
        q = ten().resize((288, 96), 0); T.paste(q, (20, 790), q); T.save(sys.argv[1])
