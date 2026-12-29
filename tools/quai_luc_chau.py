"""Quái Ốc đảo Lục Châu (user chọn linh cẩu mẫu 3, cướp cung mẫu 1, 29/12/2026).   py -X utf8 tools/quai_luc_chau.py [ảnh xem thử]   (ở thư mục project)
   Hình PixelLab gen_ai/ban_do/hoa/luc_chau/quai/<linh_cau|cung>/<động tác>_<khung>.png (144x128, chân ở hàng 112), quay mặt sang phải.
   -> chien_dau/linh_cau.png (+_khoi): ô 96x72, chân ở hàng 67. 37 cột: đứng 0-3, đi 4-11, chạy 12-19, lấy đà 20-21, cắn 21-27, trúng đòn 28, gục 29-36.
   -> chien_dau/cuop_cung.png (+_khoi): ô 96x72, chân ở hàng 67. 29 cột: đứng 0-3, đi 4-11, giương cung 12, bắn 13-19, trúng đòn 20, ngã 21-28.
   Đổi màu: cuop.png áo đỏ gạch -> cuop_nuoc.png; ran_nuoc.png vảy nâu cát, khoang sẫm -> ran_ho.png."""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
sys.path.insert(0, 'tools')
from nhan_vat_kho import luu, khoi
G = 'gen_ai/ban_do/hoa/luc_chau/quai/'; CW, CH = 96, 72
def mo(k, t):
    a = np.array(Image.open(f'{G}{k}/{t}.png').convert('RGBA')); a[a[..., 3] < 128] = 0; a[a[..., 3] > 0, 3] = 255
    if k == 'cung' and t.startswith('di_'): yy, xx = np.mgrid[0:128, 0:144]; a[(xx < 51) & (yy > 34) & (yy < 70)] = 0      # bỏ sợi dây thừa vung sau lưng lúc đi
    lb, n = nd.label(a[..., 3] > 0, np.ones((3, 3))); d = nd.sum(a[..., 3] > 0, lb, range(n + 1)); a[(lb > 0) & (d[lb] < 60)] = 0; return a
def thu(a, k, dx=0):                                                                          # thu nhỏ còn k lần, giữ nét, kẻ lại viền sẫm; chân (72, 112) -> (48 + dx, 67)
    al = a[..., 3] / 255.; S = 4; m4 = (1 / k, 72 - (48 + dx) / k, 112 - 67 / k)
    def lay(ch): return np.array(Image.fromarray(ch.astype(np.float32)).transform((CW * S, CH * S), Image.AFFINE, (m4[0] / S, 0, m4[1], 0, m4[0] / S, m4[2]), Image.NEAREST)).reshape(CH, S, CW, S).mean((1, 3))
    A = lay(al); o = np.stack([lay(a[..., i] * al) for i in range(3)], -1) / np.maximum(A, .05)[..., None]; m = A >= .44; lb, n = nd.label(m, np.ones((3, 3))); d = nd.sum(m, lb, range(n + 1)); m &= d[lb] > 14
    o += (o - nd.gaussian_filter(o, (.8, .8, 0))) * .45; v = m & ~nd.binary_erosion(m); o[v] *= .66; return np.dstack([o, m * 255.]).clip(0, 255).astype(np.uint8)
def ghep(ds): W = Image.new('RGBA', (CW * len(ds), CH)); [W.paste(Image.fromarray(k), (i * CW, 0)) for i, k in enumerate(ds)]; return W
def linh_cau():
    k, K = 'linh_cau', .53; sang = lambda a: np.dstack([(a[..., :3] * np.array((1.16, 1.06, .92))).clip(0, 255), a[..., 3]]).astype(np.uint8)      # lông ấm lên một chút cho hợp cát
    D = [('dung_0', 0), ('dung_1', 0), ('dung_2', 0), ('dung_1', 0)] + [(f'di_{i}', 0) for i in range(1, 9)] + [(f'chay_{i}', 0) for i in (3, 4, 5, 6, 7, 8, 8, 2)]
    D += [('danh_1', -3), ('danh_2', -2), ('danh_4', 5), ('danh_5', 9), ('danh_6', 8), ('danh_7', 5), ('danh_8', 2), ('danh_1', 0)] + [('dau_4', -2)] + [(f'nga_{i}', 0) for i in (2, 3, 4, 5, 6, 7, 8, 8)]
    return ghep([thu(sang(mo(k, t)), K, dx) for t, dx in D])
def cung():
    k, K = 'cung', .68; return ghep([thu(mo(k, t), K) for t in ['dung_0', 'dung_1', 'dung_2', 'dung_1'] + [f'di_{i}' for i in range(1, 9)] + [f'danh_{i}' for i in (1, 2, 3, 4, 5, 6, 7, 7)] + ['dau_3'] + [f'nga_{i}' for i in (2, 3, 4, 5, 6, 6, 6, 6)]])
def doc(k): a = np.array(Image.open(f'chien_dau/{k}.png').convert('RGBA')).astype(float); return a, a[..., 3] > 127, a[..., 0], a[..., 1], a[..., 2], a[..., :3] @ np.array([.3, .59, .11])
def bac(l, moc, mau): return np.array(mau, float)[np.digitize(l, moc)]
def anh(o, al): return Image.fromarray(np.dstack([o, np.where(al, 255, 0)]).clip(0, 255).astype(np.uint8))
def cuop_nuoc():
    a, al, r, g, b, l = doc('cuop'); o = a[..., :3].copy(); da = (r > 118) & (r > g * 1.32); vai = al & ~da & (r > b * 1.12) & (l > 16) & (l < 150)
    o[vai] = bac(l, (28, 44, 62, 84, 110), [(34, 14, 14), (66, 24, 20), (100, 36, 26), (138, 52, 34), (172, 76, 48), (206, 128, 84)])[vai]; return anh(o, al)
def ran_ho():
    a, al, r, g, b, l = doc('ran_nuoc'); o = a[..., :3].copy(); luoi = (r > 120) & (r > b * 1.25); v = al & ~luoi & (l > 14); dom = v & (b > 150) & (b > g * 1.35) & (r < b * .82)      # đốm tím thành khoang nâu sẫm
    o[v] = bac(l, (34, 52, 76, 110, 160), [(56, 32, 20), (96, 58, 32), (138, 88, 46), (170, 114, 62), (206, 156, 96), (240, 208, 148)])[v]; o[dom] = (74, 40, 24); return anh(o, al)
if __name__ == '__main__':
    R = {'linh_cau': (linh_cau(), CW), 'cuop_cung': (cung(), CW), 'cuop_nuoc': (cuop_nuoc(), 98), 'ran_ho': (ran_ho(), 129)}
    for t, (im, w) in R.items(): luu(im, f'chien_dau/{t}.png'); khoi(im, f'chien_dau/{t}_khoi.png'); print(t, im.size, im.width // w)
    if len(sys.argv) > 1:
        T = Image.new('RGB', (13 * 130, 6 * 100 + 180), (228, 178, 112)); y = 0
        for t in ('linh_cau', 'cuop_cung'):
            im, w = R[t]
            for c in range(im.width // w): q = im.crop((c * w, 0, c * w + w, im.height)); T.paste(q, (c % 13 * 130, y + c // 13 * 100), q)
            y += 300
        x = 0
        for t, cs in (('cuop_nuoc', (0, 6, 14, 24, 30)), ('ran_ho', (0, 5, 14, 17, 27))):
            im, w = R[t]
            for c in cs: q = im.crop((c * w, 0, c * w + w, im.height)); T.paste(q, (x, 620), q); x += w + 10
        q = Image.open('chien_dau/cuop.png').convert('RGBA').crop((0, 0, 98, 76)); T.paste(q, (1500, 620), q); q = R['linh_cau'][0].crop((0, 0, 96, 72)); T.paste(q, (1570, 619), q); T.resize((T.width, T.height)).save(sys.argv[1])
