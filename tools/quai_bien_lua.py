"""Quái và lửa của Hẻm Xích Nham: Biển Lửa (user chọn thằn lằn mẫu 2, bọ lửa mẫu 2, lửa mẫu 3 + 4, 29/12/2026).   py -X utf8 tools/quai_bien_lua.py [ảnh xem thử]
   Hình PixelLab gen_ai/ban_do/hoa/bien_lua/quai/<than_lan|bo_lua>/<động tác>_<khung>.png (144x128, chân ở hàng 112), quay mặt sang phải.
   -> chien_dau/than_lan_lua.png, bo_lua.png (+_khoi): ô 96x72, chân ở hàng 67. 29 cột: đứng 0-3, đi 4-11, đánh 12-19, trúng đòn 20, gục 21-28.
      Bọ lửa phun từ đuôi như bọ phun nước sôi ngoài đời, nên khung đánh quay lưng lại phía người.
   Bọ cạp đỏ: bo_cap.png đổi vỏ sang đỏ than -> bo_cap_do.png. Tia nóng: tia_nong.png (48x16).
   -> canh/hoa/bien_lua/lua_khi.png: 8 cột x 2 hàng, ô 116x108; hàng 0 lửa cao, hàng 1 lửa thấp; chân lửa sát đáy ô. lua_nho.png: ô 65x60."""
import sys, os
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
sys.path.insert(0, 'tools')
from nhan_vat_kho import luu, khoi
G = 'gen_ai/ban_do/hoa/bien_lua/'; CW, CH = 96, 72
def mo(k, t):
    a = np.array(Image.open(f'{G}quai/{k}/{t}.png').convert('RGBA')); a[a[..., 3] < 128] = 0; a[a[..., 3] > 0, 3] = 255
    lb, n = nd.label(a[..., 3] > 0, np.ones((3, 3))); d = nd.sum(a[..., 3] > 0, lb, range(n + 1)); a[(lb > 0) & (d[lb] < 40)] = 0; return a
def thu(a, k):                                                                                # thu nhỏ còn k lần, giữ nét, kẻ lại viền sẫm; chân (72, 112) -> (48, 67)
    al = Image.fromarray(a[..., 3]); m4 = (1 / k, 0, 72 - 48 / k, 0, 1 / k, 112 - 67 / k); S = 4
    def lay(ch): return np.array(Image.fromarray(ch.astype(np.float32)).transform((CW * S, CH * S), Image.AFFINE, (m4[0] / S, 0, m4[2], 0, m4[4] / S, m4[5]), Image.NEAREST)).reshape(CH, S, CW, S).mean((1, 3))
    A = lay(a[..., 3] / 255.); o = np.stack([lay(a[..., i] * (a[..., 3] / 255.)) for i in range(3)], -1) / np.maximum(A, .05)[..., None]; m = A >= .46; lb, n = nd.label(m, np.ones((3, 3))); d = nd.sum(m, lb, range(n + 1)); m &= d[lb] > 14
    o += (o - nd.gaussian_filter(o, (.8, .8, 0))) * .45; v = m & ~nd.binary_erosion(m); lua = (o[..., 0] > 200) & (o[..., 1] > 120); o[v & ~lua] *= .66; return np.dstack([o, m * 255.]).clip(0, 255).astype(np.uint8)
def ghep(ds): W = Image.new('RGBA', (CW * len(ds), CH)); [W.paste(Image.fromarray(k), (i * CW, 0)) for i, k in enumerate(ds)]; return W
def duoi(than, duoi_, x=36, y=88):                                                             # lấy đuôi (bên trái, trên chân sau) của khung khác để lặp bước không giật
    yy, xx = np.mgrid[0:128, 0:144]; v = (xx < x) & (yy < y); o = than.copy(); o[v] = duoi_[v]; return o
def than_lan():
    k, K = 'than_lan', .60; D = [mo(k, f'dung_{i}') for i in (0, 1, 2, 1)]; di = [mo(k, f'di_{i}') for i in range(1, 9)]
    di = [duoi(q, di[j]) for q, j in zip(di, (0, 1, 2, 3, 3, 2, 1, 0))]
    return ghep([thu(q, K) for q in D + di + [mo(k, f'danh_{i}') for i in range(1, 9)] + [mo(k, 'dau_4')] + [mo(k, f'nga_{i}') for i in (2, 4, 5, 5, 6, 7, 8, 8)]])
def bo_lua():
    k, K = 'bo_lua', .54; D = [mo(k, f'dung_{i}') for i in (1, 2, 3, 2)]
    def ngua(a, nen=1.):                                                                       # lật ngửa: úp hình lại, chân co lên trời, đuôi tắt lửa
        r = np.nonzero(a[..., 3].any(1))[0]; b = a[r[0]:r[-1] + 1][::-1]; r0 = b[:, :, 0].astype(int); g0 = b[:, :, 1].astype(int); s = (r0 > 220) & (g0 > 130); b[s] = b[s] * np.array((.35, .22, .25, 1)); h = round(len(b) * nen); b = np.array(Image.fromarray(b).resize((144, h), 0)); o = np.zeros((128, 144, 4), np.uint8); o[112 - h:112] = b; return o
    g_ = mo(k, 'dung_1'); yy = np.arange(128)[:, None]; rau = (np.arange(144)[None] > 98) & (yy < 66); g_[np.broadcast_to(rau, (128, 144))] = 0      # bỏ râu chĩa xuống đất khi lật
    return ghep([thu(q, K) for q in D + [mo(k, f'di_{i}') for i in range(1, 9)] + [mo(k, f'danh_{i}') for i in range(1, 9)] + [mo(k, 'dau_3')] + [mo(k, 'nga_3'), mo(k, 'nga_4'), mo(k, 'nga_5'), ngua(g_, .8), ngua(g_), ngua(g_, .94), ngua(g_, .9), ngua(g_, .9)]])
def bo_cap_do():
    a = np.array(Image.open('chien_dau/bo_cap.png').convert('RGBA')).astype(float); al = a[..., 3] > 127; l = a[..., :3] @ np.array([.3, .59, .11]); M = np.array([(26, 10, 14), (62, 18, 22), (92, 20, 26), (126, 26, 28), (162, 36, 32), (200, 58, 40), (240, 128, 72)], float)
    o = M[np.digitize(l, (26, 52, 82, 116, 152, 190))]; o = o * .9 + a[..., :3] * .1; return Image.fromarray(np.dstack([o, al * 255.]).clip(0, 255).astype(np.uint8))
def tia():
    im = Image.new('RGBA', (48, 16)); D = ImageDraw.Draw(im); D.polygon([(1, 8), (16, 4), (36, 2), (44, 5), (47, 8), (44, 11), (36, 14), (16, 12)], fill=(222, 70, 24, 255)); D.polygon([(8, 8), (22, 5), (36, 4), (43, 8), (36, 12), (22, 11)], fill=(255, 146, 40, 255)); D.polygon([(20, 8), (32, 6), (41, 8), (32, 10)], fill=(255, 240, 170, 255))
    for x, y in ((3, 4), (9, 13), (13, 2), (0, 11)): D.rectangle((x, y, x + 1, y + 1), fill=(255, 170, 70, 255))
    return im
def lua(k=1.):                                                                                # k < 1: thu nhỏ thật (điểm ảnh vẫn bằng cả map), giữ đúng năm màu lửa
    w, h = round(116 * k), round(108 * k); W = Image.new('RGBA', (w * 8, h * 2)); MAU = np.array([(255, 118, 8), (255, 190, 6), (255, 244, 96), (92, 80, 226), (120, 112, 250)], float)
    for r, t in enumerate(('cao', 'thap')):
        for i in range(8):
            a = np.array(Image.open(f'{G}lua/{t}_{i + 1}.png').convert('RGBA')); a[a[..., 3] < 120] = 0; a[a[..., 3] > 0, 3] = 255; a[(a[..., :3].max(-1) < 100)] = 0; q = Image.fromarray(a[16:124, 6:122])
            if k < 1: q = np.array(q.resize((w, h), Image.BOX)).astype(float); o = MAU[((q[..., None, :3] - MAU) ** 2).sum(-1).argmin(-1)]; q = Image.fromarray(np.dstack([o, (q[..., 3] > 118) * 255.]).astype(np.uint8))
            a = np.array(q); yy, xx = np.mgrid[0:h, 0:w]; u = (xx + .5) / w * 2 - 1; day = h - 1 - np.round(3.2 * k ** .5 + 9 * k * np.abs(u) ** 2.6 + 1.6 * np.sin(xx * .9 + i * 1.7) * k ** .5); a[yy > day] = 0      # chân lửa vốn là một vạch thẳng: gọt cong, răng cưa
            if k == 1: b = a[..., 2].astype(int) > 180; a[b, :3] = (255, 150, 10)                # lửa dưới khe: bỏ viền xanh ở chân, để đáy khe lo
            W.paste(Image.fromarray(a), (i * w, r * h))
    return W
if __name__ == '__main__':
    R = {'than_lan_lua': (than_lan(), CW), 'bo_lua': (bo_lua(), CW), 'bo_cap_do': (bo_cap_do(), None)}
    for t, (im, w) in R.items(): luu(im, f'chien_dau/{t}.png'); khoi(im, f'chien_dau/{t}_khoi.png'); print(t, im.size)
    tia().save('chien_dau/tia_nong.png'); os.makedirs('canh/hoa/bien_lua', exist_ok=True); lua().save('canh/hoa/bien_lua/lua_khi.png'); lua(.56).save('canh/hoa/bien_lua/lua_nho.png')
    if len(sys.argv) > 1:
        T = Image.new('RGB', (15 * 116, 590), (178, 112, 84)); y = 0
        for t in ('than_lan_lua', 'bo_lua'):
            for c in range(29): q = R[t][0].crop((c * CW, 0, c * CW + CW, CH)); T.paste(q, (c % 15 * 116 + 10, y + c // 15 * 100), q)
            y += 210
        b = R['bo_cap_do'][0]; q = b.crop((0, 0, b.width // 29 * 12, b.height)); T.paste(q, (0, y), q); ng = Image.open('chien_dau/cuop.png').convert('RGBA').crop((0, 0, 98, 76)); T.paste(ng, (1600, y), ng); q = tia().resize((96, 32), 0); T.paste(q, (1440, y + 10), q); T.save(sys.argv[1])
