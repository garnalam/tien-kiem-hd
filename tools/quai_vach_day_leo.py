"""Mộc Tích, quái Vách Dây Leo: thằn lằn vỏ cây bờm lá, leo từ vực lên (mặt bằng duyệt 29/12/2026).   py -X utf8 tools/quai_vach_day_leo.py [ảnh xem thử]
   Hình PixelLab gen_ai/ban_do/moc/vach_day_leo/quai/tich_<dung|di|danh|nga>_<khung>.png (176x128, chân ở hàng 116), quay mặt sang phải; leo_leo_<khung>.png (112x160, nhìn từ sau lưng).
   -> chien_dau/moc_tich.png (+_khoi): ô 112x80, chân ở hàng 75. 29 cột: đứng 0-3, đi 4-11, giơ vuốt 12-15, chém 16-19, trúng đòn 20, gục 21-28.
   -> canh/moc/vach_day_leo/tich_leo.png: 8 khung leo vách, ô 80x112, dùng cho canh/leo_vach.gd."""
import sys, os
import numpy as np
from PIL import Image
from scipy import ndimage as nd
sys.path.insert(0, 'tools')
from nhan_vat_kho import luu, khoi
Q = 'gen_ai/ban_do/moc/vach_day_leo/quai/'; OUT = 'canh/moc/vach_day_leo/'; os.makedirs(OUT, exist_ok=True)
def mo(t):
    a = np.array(Image.open(f'{Q}{t}.png').convert('RGBA')); a[a[..., 3] < 128] = 0; a[a[..., 3] > 0, 3] = 255
    lb, n = nd.label(a[..., 3] > 0, np.ones((3, 3))); d = nd.sum(a[..., 3] > 0, lb, range(n + 1)); a[(lb > 0) & (d[lb] < 60)] = 0; return a
def thu(a, k, CW, CH, tu, toi):                                                              # thu nhỏ còn k lần, giữ nét, kẻ lại viền sẫm; điểm tu -> toi
    S = 4
    def lay(ch): return np.array(Image.fromarray(ch.astype(np.float32)).transform((CW * S, CH * S), Image.AFFINE, (1 / k / S, 0, tu[0] - toi[0] / k, 0, 1 / k / S, tu[1] - toi[1] / k), Image.NEAREST)).reshape(CH, S, CW, S).mean((1, 3))
    A = lay(a[..., 3] / 255.); o = np.stack([lay(a[..., i] * (a[..., 3] / 255.)) for i in range(3)], -1) / np.maximum(A, .05)[..., None]; m = A >= .46; lb, n = nd.label(m, np.ones((3, 3))); d = nd.sum(m, lb, range(n + 1)); m &= d[lb] > 14
    o += (o - nd.gaussian_filter(o, (.8, .8, 0))) * .5; v = m & ~nd.binary_erosion(m); o[v & (o.max(-1) < 215)] *= .62; return Image.fromarray(np.dstack([o, m * 255.]).clip(0, 255).astype(np.uint8))
def bang(ds, w, h): W = Image.new('RGBA', (w * len(ds), h)); [W.paste(k, (i * w, 0)) for i, k in enumerate(ds)]; return W
def khung(t):
    a = mo(t); y = np.nonzero(a[..., 3].any(1))[0].max(); return thu(np.roll(a, 116 - y, 0), .66, 112, 80, (84, 116), (54, 75))
if __name__ == '__main__':
    DS = ['tich_dung_1', 'tich_dung_2', 'tich_dung_3', 'tich_dung_2'] + [f'tich_di_{i}' for i in range(1, 9)] + [f'tich_danh_{i}' for i in range(1, 9)] + ['tich_nga_1'] + [f'tich_nga_{i}' for i in (2, 3, 4, 5, 6, 7, 8, 8)]
    W = bang([khung(t) for t in DS], 112, 80); luu(W, 'chien_dau/moc_tich.png'); khoi(W, 'chien_dau/moc_tich_khoi.png')
    L = bang([thu(mo(f'leo_leo_{i}'), .66, 80, 112, (56, 84), (40, 56)) for i in range(1, 9)], 80, 112); L.save(OUT + 'tich_leo.png'); print(W.size, L.size)
    if len(sys.argv) > 1:
        T = Image.new('RGB', (112 * 10, 80 * 3 + 112), (98, 132, 78))
        for i in range(29): q = W.crop((i * 112, 0, i * 112 + 112, 80)); T.paste(q, (i % 10 * 112, i // 10 * 80), q)
        T.paste(L, (0, 240), L); T.resize((T.width * 3 // 2, T.height * 3 // 2), 0).save(sys.argv[1])
