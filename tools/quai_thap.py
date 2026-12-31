"""Hình nhân rơm, giáp trống, Thiết Vệ Giáp: quái Tháp Thiết Vệ (user chọn rơm mẫu 3, giáp mẫu 1, trùm mẫu 4 ngày 31/12/2026).   py -X utf8 tools/quai_thap.py [ảnh xem thử]
   Hình PixelLab gen_ai/ban_do/kim/thap_thiet_ve/quai/<hn|gt|tr>_<cử động>_<khung>.png (128x128; dáng lấy đà, đâm 176x128), quay mặt sang phải.
   -> chien_dau/hinh_nhan.png (+_khoi): ô 96x80, chân ở hàng 75. 33 cột: đứng 0-3, nhảy lò cò 4-11, vặn người 12-13, xoay quất tay 14-19, trúng đòn 20, ngã 21-28, đứng im chưa bị nhập -> mắt sáng lên 29-32.
   -> chien_dau/giap_trong.png (+_khoi): ô 112x80, chân ở hàng 75. 33 cột: đứng 0-3, đi 4-11, rút thương 12-13, đâm 14-19, trúng đòn 20, ngã 21-28, đứng im -> mắt sáng lên 29-32.
   -> chien_dau/thiet_ve.png (+_khoi): ô 200x136, chân ở hàng 129. 35 cột: đứng 0-3, đi 4-11, hạ người kéo thương ra sau 12-15, đâm thẳng 16-17, khựng lại 18-21, trúng đòn 22, quỵ 23-30, đứng im -> mắt sáng lên 31-34.  Hình trùm giữ nguyên điểm ảnh, không thu nhỏ."""
import sys, math
import numpy as np
from PIL import Image
from scipy import ndimage as nd
sys.path.insert(0, 'tools')
from nhan_vat_kho import luu, khoi
from quai_vach_day_leo import thu, bang
import quai_rung_thong as R
R.Q = 'gen_ai/ban_do/kim/thap_thiet_ve/quai/'; day = R.day; K = .52; L8 = tuple(range(1, 9))
def mo(t): a = R.mo(t); (t in ('gt_lay', 'tr_lay')) and a.__setitem__(slice(118, None), 0); return a                  # hai dáng này bị vẽ kèm bóng dưới đất
def tat(a, k=0.):                                                                            # ánh xanh trong người: k = 0 tắt hẳn, 1 sáng nguyên
    a = a.copy(); r, g, b = [a[..., i].astype(float) for i in range(3)]; m = (b > r + 28) & (g > r + 14) & (b > 120); t = np.stack([.30 * b, .21 * b, .14 * b], -1); a[m, :3] = (t[m] * (1 - k) + a[m, :3] * k).astype(np.uint8); return a
def nghieng(a, s):                                                                           # đung đưa: chân đứng yên, càng lên cao càng lệch
    y = day(a); o = np.zeros_like(a); [o.__setitem__(i, np.roll(a[i], round(s * (y - i) / 100), 0)) for i in range(a.shape[0])]; return o
def lun(a, hong, n):                                                                          # thở: từ hông trở lên hạ xuống n điểm
    o = a.copy(); o[n:hong] = a[:hong - n]; o[:n] = 0; return o
def chuc(a, k=.15, giua=70):                                                                  # chúc mũi thương xuống ngang ngực người: cột càng xa về trước càng hạ, phần chân giữ nguyên
    o = np.zeros_like(a); yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]; q = np.round((xx - giua) * k * np.clip((92 - yy) / 14, 0, 1)).astype(int); y0 = yy - q; m = (y0 >= 0) & (y0 < a.shape[0]); o[m] = a[y0[m], xx[m]]; return o
def rom():
    CW, CH = 96, 80; f = lambda a, dy=0, y=None: thu(a, K, CW, CH, (64, y or 123), (48, 75 - dy)); A = lambda cd, i: mo(f'hn_{cd}_{i}'); g = mo('hn_goc')
    def quat(i, a0):                                                                         # vệt gió quét ngang tầm tay, nửa trước đậm nửa sau nhạt
        h = np.array(f(A('quat', i))); y, x = np.mgrid[0:CH, 0:CW]; t = np.degrees(np.arctan2((y - 44) * 3.0, x - 48)) % 360; r = np.hypot((x - 48) / 41, (y - 44) / 13.6); d = (t - a0) % 360; day_ = .16 * (1 - d / 210)
        v = (d < 210) & (np.abs(r - .93) < day_) & ((h[..., 3] == 0) | (t < 180)); s = v & (np.abs(r - .93) < day_ * .45); h[v] = (214, 178, 112, 255); h[s] = (255, 244, 208, 255); return Image.fromarray(h)
    nhay = [f(A('nhay', 2)), f(A('nhay', 3)), f(A('nhay', 8), 4), f(g, 9), f(g, 10), f(A('nhay', 8), 5), f(A('nhay', 4)), f(A('nhay', 6))]
    nga = [A('nga', i) for i in (3, 4, 5, 6, 7, 8, 8, 8)]; nga = [f(tat(a, max(0, 1 - i / 3)), 0, day(a)) for i, a in enumerate(nga)]
    return [f(nghieng(g, s)) for s in (0, 3, 0, -3)] + nhay + [f(A('quat', 1)), f(A('quat', 2))] + [quat(3, 60), quat(4, 200), quat(5, 330), quat(6, 90), f(A('quat', 7)), f(A('quat', 8))] + [f(nghieng(g, -14))] + nga + [f(tat(g)), f(nghieng(tat(g, .35), 4)), f(nghieng(tat(g, .7), -6)), f(g)]
def giap():
    CW, CH = 112, 80; f = lambda a, tam=62, y=None: thu(a, K, CW, CH, (tam, y or day(a)), (50, 75)); A = lambda cd, i: mo(f'gt_{cd}_{i}'); g = mo('gt_goc'); lay, dam = mo('gt_lay'), mo('gt_dam')
    d1 = f(dam, 76); h = np.array(d1); x1 = int(np.nonzero(h[..., 3].any(0))[0].max()); y1 = int(np.median(np.nonzero(h[:, x1 - 3, 3])[0]))      # vệt thép ở mũi thương lúc vừa đâm tới
    for i in range(34):
        for dy in (-3, 3): x, y = x1 - 4 - i, y1 + dy; (h[y, x, 3] == 0) and (i % 9 < 6) and h.__setitem__((y, x), (226, 236, 255, 255))
    nga = [A('nga', i) for i in (2, 3, 4, 5, 6, 7, 8, 8)]
    return [f(g), f(g), f(lun(g, 84, 2)), f(lun(g, 84, 2))] + [f(A('di', i)) for i in L8] + [f(lay, 72), f(lun(lay, 84, 2), 72)] + [Image.fromarray(h), d1, d1, d1, f(lay, 72), f(g)] + [f(A('nga', 3))] + [f(tat(a, max(0, 1 - i / 4))) for i, a in enumerate(nga)] + [f(tat(g)), f(tat(g, .4)), f(tat(g, .8)), f(g)]
def trum():
    CW, CH = 200, 136
    def f(a, tam=64):                                                                        # giữ nguyên điểm ảnh gốc
        o = np.zeros((CH, CW, 4), np.uint8); y = day(a); X = 92 - tam
        for i in range(a.shape[0]):
            q = i + 129 - y
            if 0 <= q < CH: x0, x1 = max(0, -X), min(a.shape[1], CW - X); o[q, X + x0:X + x1] = a[i, x0:x1]
        return Image.fromarray(o)
    A = lambda cd, i: mo(f'tr_{cd}_{i}'); g = mo('tr_goc'); dam = chuc(mo('tr_dam'))
    return [f(g), f(g), f(lun(g, 84, 2)), f(lun(g, 84, 2))] + [f(A('di', i)) for i in L8] + [f(nghieng(lun(g, 84, 2), -5), 66), f(nghieng(lun(g, 84, 4), -11), 69), f(nghieng(lun(g, 84, 6), -16), 72), f(nghieng(lun(g, 84, 7), -18), 73)] + [f(dam, 78), f(lun(dam, 80, 1), 78)] + [f(dam, 78), f(lun(dam, 80, 2), 78), f(A('nga', 3)), f(g)] + [f(A('nga', 2))] + [f(tat(A('nga', i), max(0, 1 - j / 5))) for j, i in enumerate((2, 3, 4, 5, 6, 7, 8, 8))] + [f(tat(g)), f(tat(g, .4)), f(tat(g, .8)), f(g)]
BO = {'hinh_nhan': (rom, 96, 80), 'giap_trong': (giap, 112, 80), 'thiet_ve': (trum, 200, 136)}
def sang(q, g, k): a = np.array(q).astype(float); a[..., :3] = 255 * (a[..., :3] / 255) ** g * np.array(k); return Image.fromarray(a.clip(0, 255).astype(np.uint8))
if __name__ == '__main__':
    X = []
    for ten, (ham, w, h) in BO.items():
        F = ham(); F = [sang(q, *((.72, (1.10, 1.06, 1.0)) if ten == 'hinh_nhan' else (.80, (1.04, 1.04, 1.06)))) for q in F]; W = bang(F, w, h); luu(W, f'chien_dau/{ten}.png'); khoi(W, f'chien_dau/{ten}_khoi.png'); X.append((F, w, h)); print(ten, len(F), W.size)
    if len(sys.argv) > 1:
        T = Image.new('RGB', (1400, 1130), (140, 132, 146)); y = 0; nv = Image.open('nhan_vat/di_chuyen.png').convert('RGBA').crop((0, 0, 72, 72)); nv = nv.crop(nv.getbbox())
        for F, w, h in X:
            n = 1400 // w
            for i, q in enumerate(F): T.paste(q, (i % n * w, y + i // n * h), q)
            y += -(-len(F) // n) * h
        T.save(sys.argv[1])
