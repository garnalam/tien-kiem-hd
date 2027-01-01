"""Ảnh động phi tiêu nam và nữ đeo tiêu, đủ 8 hướng: đứng, đi, chạy. python tools/xem_tieu.py <ra.gif>"""
import sys; sys.path.insert(0, 'tools')
from chot_phoi import *
from PIL import ImageDraw, ImageFont
T = ('hoa_tieu4_nam', 'hoa_tieu4'); TENV = ('Phi tiêu nam', 'Phi tiêu nữ'); K = 2; w, h = 104, 112
O8 = [('Trước', 'south', 0), ('Chéo trước', 'south-west', 0), ('Ngang', 'west', 0), ('Chéo sau', 'north-west', 0), ('Sau', 'north', 0), ('Chéo sau', 'north-west', 1), ('Ngang', 'west', 1), ('Chéo trước', 'south-west', 1)]


def mot(ra):
    B = {t: nap(t) for t in T}; f = lambda n: ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf', n); R = []; F1, F2 = f(18), f(14)
    for ten, bo, cs, ms, lap in (('Đứng', 'dung', range(0, 16, 2), 110, 2), ('Đi', 'di', range(16), 60, 2), ('Chạy', 'chay', range(16), 45, 3)):
        G = []
        for c in cs:
            W = Image.new('RGB', (8 * w * K, 2 * h * K + 62), NEN); d = ImageDraw.Draw(W); d.text((10, 6), f'{ten}, đeo phi tiêu', font=F1, fill=(255, 214, 120))
            for i, (n, hg, lat) in enumerate(O8):
                d.text((i * w * K + 8, 34), n, font=F2, fill='white')
                for j, t in enumerate(T): im = hien(B, t, bo, hg, lat, c, True, w, h, K); W.paste(im, (i * w * K, 58 + j * h * K), im)
            for j, n in enumerate(TENV): d.text((8, 62 + j * h * K), n, font=F2, fill=(255, 214, 120))
            G.append((W.quantize(255, method=Image.MAXCOVERAGE, kmeans=1, dither=0), ms))
        R += G * lap
    R[0][0].save(ra, save_all=True, append_images=[x for x, _ in R[1:]], duration=[m for _, m in R], loop=0); print(len(R), sum(m for _, m in R) / 1000, 'giây')


if __name__ == '__main__': mot(sys.argv[1])
