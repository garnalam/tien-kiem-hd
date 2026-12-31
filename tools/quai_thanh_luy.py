"""Yêu thú leo tường và lính Hắc Vực, quái Thành Lũy Hắc Biên (user chọn yêu thú mẫu 3, lính mẫu 1 ngày 31/12/2026).   py -X utf8 tools/quai_thanh_luy.py [ảnh xem thử]
   Hình PixelLab gen_ai/ban_do/kim/thanh_luy_hac_bien/quai/<yt|lh>_<cử động>_<khung>.png (yêu thú 168x120 chân hàng 113, lính 152x136 chân hàng 129), quay mặt sang phải.
   -> chien_dau/yeu_thu_leo.png (+_khoi): ô 128x96, chân ở hàng 91. 41 cột: đứng 0-3, đi 4-11, chạy 12-19, thu mình 20-23, bay vồ 24-27, đáp xuống 28-31, trúng đòn 32, ngã 33-40.
   -> chien_dau/linh_hac_vuc.png (+_khoi): ô 128x96, chân ở hàng 91. 29 cột: đứng 0-3, đi 4-11, giơ lao 12-14, ném 15-19, trúng đòn 20, ngã 21-28.
   -> chien_dau/lao_hac.png: cây lao đang bay 64x16, mũi sang phải; chien_dau/vach_lao.png: vạch báo trước 128x16 nằm trên đất."""
import sys
import numpy as np
from PIL import Image
sys.path.insert(0, 'tools')
from nhan_vat_kho import luu, khoi
from quai_vach_day_leo import thu, bang
import quai_rung_thong as R
R.Q = 'gen_ai/ban_do/kim/thanh_luy_hac_bien/quai/'; mo, day, bo = R.mo, R.day, R.bo; L8 = tuple(range(1, 9))
KY, KL = .62, .5
def dang(t, k, tam, goc=0, dat=None):
    a = Image.fromarray(mo(t)); w, h = a.size; a = np.array(a.rotate(goc, Image.NEAREST, center=(w // 2, h // 2))); return thu(a, k, 128, 96, (tam, dat or day(a)), (64, 91))
def yeu():
    f = lambda cd, *ds: bo('yt', cd, ds, KY, 128, 96, 84, 91); b = lambda g: dang('yt_dang_2', KY, 84, g)
    return f('dung', 1, 2, 3, 2) + f('di', *L8) + f('chay', *L8) + f('nga', 2, 3, 4, 4) + [b(16), b(6), b(-6), b(-14)] + [dang('yt_dang_3', KY, 84)] * 2 + f('nga', 3) + f('dung', 1) + f('nga', 2) + f('nga', 2, 3, 4, 5, 6, 7, 8, 8)
def linh():
    f = lambda cd, *ds: bo('lh', cd, ds, KL, 128, 96, 76, 91); g = lambda q: dang('lh_dang_1', KL, 76, q, 129); n = dang('lh_dang_2', KL, 76)
    return f('dung', 1, 2, 3, 2) + f('di', *L8) + [g(0), g(3), g(5)] + [g(-3), n, n, n] + f('dung', 1) + f('nga', 2) + f('nga', 2, 3, 4, 5, 6, 7, 8, 8)
def ve_lao():                                                                                # vẽ lại cho liền: cán gỗ sẫm, mũi thép có ngạnh, ánh tím
    a = np.zeros((16, 64, 4), np.uint8)
    def d(x, y, c): a[y, x] = (*c, 255)
    for x in range(3, 50): d(x, 7, (96, 82, 84) if x % 7 else (150, 110, 190)); d(x, 8, (52, 42, 50))
    for x in range(46, 62): r = min(3.4, (62 - x) * .34); [d(x, y, (212, 210, 226) if y < 7.5 else (124, 118, 146)) for y in range(16) if abs(y - 7.5) <= r]
    for i in range(4): d(45 - i, 5 - i // 2, (150, 144, 172)); d(45 - i, 10 + i // 2, (98, 92, 118))
    for x in range(50, 58): d(x, 7, (186, 120, 255))
    m = a[..., 3] > 0; e = np.zeros_like(m); e[1:] |= m[:-1]; e[:-1] |= m[1:]; e[:, 1:] |= m[:, :-1]; e[:, :-1] |= m[:, 1:]; a[e & ~m] = (14, 10, 18, 255); return Image.fromarray(a)
def vach():                                                                                  # hai mép liền, mũi tên chạy dọc bên trong, xa dần thì thưa nét
    W, H = 184, 18; a = np.zeros((H, W, 4), np.uint8); y, x = np.mgrid[0:H, 0:W]; e = (y < 2) | (y > H - 3); m = np.abs(((x + np.abs(y - 8.5)) % 22) - 14) < 2.2
    a[e] = (255, 84, 120, 255); a[m & (y > 3) & (y < H - 4)] = (255, 150, 200, 255); a[(x > W - 40) & (x // 4 % 2 == 0)] = 0; return Image.fromarray(a)
def sang(q, g, tim, gm=None):                                                                         # đất Hắc Vực tím sẫm: giáp, vảy phải sáng hơn nền mới thấy được con quái
    a = np.array(q).astype(float); c = a[..., :3]; l = c.max(-1, keepdims=True); m = (a[..., 3] > 0) & (l[..., 0] > 20); xam = (l - c.min(-1, keepdims=True)) < 18; k = 255 * (np.maximum(l, 1) / 255) ** np.where(xam, g, gm or g) / np.maximum(l, 1)
    d = c * k; d = np.where(xam, d * np.array(tim), d); a[m, :3] = d[m]; return Image.fromarray(a.clip(0, 255).astype(np.uint8))
if __name__ == '__main__':
    B = {}
    for t, F in (('yeu_thu_leo', [sang(q, .66, (1., 1., 1.08), .74) for q in yeu()]), ('linh_hac_vuc', [sang(q, .44, (1., 1., 1.06), .74) for q in linh()])): W = bang(F, 128, 96); luu(W, f'chien_dau/{t}.png'); khoi(W, f'chien_dau/{t}_khoi.png'); B[t] = F; print(t, W.size, len(F))
    ve_lao().save('chien_dau/lao_hac.png'); vach().save('chien_dau/vach_lao.png')
    if len(sys.argv) > 1:
        nv = Image.open('nhan_vat/di_chuyen.png').convert('RGBA').crop((0, 0, 72, 72)); T = Image.new('RGB', (1408, 96 * 8 + 30), (150, 128, 168)); y = 0
        for t, F in B.items():
            for i, q in enumerate(F): T.paste(q, (i % 10 * 128, y + i // 10 * 96), q)
            T.paste(nv, (1310, y + 24), nv); y += -(-len(F) // 10) * 96
        for i, q in enumerate((ve_lao(), vach())): T.paste(q, (20 + i * 120, y + 6), q)
        T.save(sys.argv[1])
