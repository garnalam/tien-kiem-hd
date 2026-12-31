"""Hiệu ứng đòn đâm của Thiết Vệ Giáp (trùm Tháp Thiết Vệ, tầng ba), vẽ bằng mã, cùng cỡ điểm ảnh với trùm.   py -X utf8 tools/ve_don_thiet_ve.py [ảnh xem thử]
   -> chien_dau/tv_phong.png  lúc vút đi: vòng khí nổ dựng đứng sau lưng, vệt gió giật ngược về sau. 9 khung 176x128, tâm (64, 64)
   -> chien_dau/tv_tu.png     khí xanh dồn về mũi thương lúc lấy đà. 8 khung 88x88, tâm giữa ô
   -> chien_dau/tv_mui.png    mũi khoan gió quấn thương lúc lao. 8 khung 184x72, mũi thương ở (160, 36): 0-3 chạy vòng, 4-7 tan ra
   -> chien_dau/tv_no.png     đâm trúng: chớp xuyên, vòng khí dựng đứng, mảnh sáng văng về trước. 9 khung 176x128, tâm (64, 64)
   -> chien_dau/tv_gio_0..2.png   gió lướt sát mặt sàn dọc đường lao, tan nhanh, không để lại vết. 72x40, đầu hướng sang phải"""
import sys, math
import numpy as np
from PIL import Image
XANH = [(16, 34, 92), (34, 84, 188), (74, 162, 246), (158, 228, 255), (255, 255, 255)]        # ma khí xanh như mắt nó
VANG = [(96, 48, 20), (176, 98, 28), (238, 168, 54), (255, 226, 132), (255, 252, 226)]
GO = [(58, 26, 20), (104, 50, 34), (150, 84, 52), (202, 134, 84)]
def o(w, h): return np.zeros((h, w, 4), np.uint8)
def ve(a, m, mau): a[m] = (*mau, 255)
def bac(a, f, mau):                                                                          # f: độ sáng, > 0 thì hiện; chia bậc theo bảng màu
    for i, c in enumerate(mau): ve(a, f > i, c)
def cham(a, x, y, mau, r=0):
    H, W = a.shape[:2]; x, y = round(x), round(y)
    for dy in range(r + 1):
        for dx in range(r + 1):
            if 0 <= x + dx < W and 0 <= y + dy < H: a[y + dy, x + dx] = (*mau, 255)
def net(a, x0, y0, x1, y1, r0, r1, mau0, mau1=None):                                          # nét thon từ r0 về r1, lõi mau1
    H, W = a.shape[:2]; yy, xx = np.mgrid[0:H, 0:W]; dx, dy = x1 - x0, y1 - y0; L = max(dx * dx + dy * dy, 1e-6)
    u = np.clip(((xx - x0) * dx + (yy - y0) * dy) / L, 0, 1); d = np.hypot(xx - x0 - u * dx, yy - y0 - u * dy); r = r0 + (r1 - r0) * u
    ve(a, d <= r, mau0); mau1 and ve(a, d <= r * .45, mau1)
def tu():
    W = 88; C = 43.5; g = np.random.default_rng(3); K = []; yy, xx = np.mgrid[0:W, 0:W]; T = [(g.uniform(0, 2 * math.pi), g.uniform(26, 43), g.uniform(0, 1), g.uniform(8, 15)) for _ in range(20)]
    for f in range(8):
        a = o(W, W); t = f / 7
        for q, R, p, l in T:
            u = (f / 8 * 1.6 + p) % 1; r1 = R * (1 - u) ** 1.3 + 3; r0 = r1 + l * (1 - u * .5); xoay = q + (1 - r1 / 46) * 1.1; x0, y0 = C + math.cos(xoay - .22) * r0, C + math.sin(xoay - .22) * r0; x1, y1 = C + math.cos(xoay) * r1, C + math.sin(xoay) * r1
            net(a, x1, y1, x0, y0, 1.6, .6, XANH[2 if u > .35 else 1], XANH[4 if u > .55 else 3])
        r = np.hypot(xx - C, yy - C); d = np.abs(xx - C) * np.abs(yy - C); k = 4 + 7 * t; bac(a, (1 - r / k) * 4.6, XANH[1:]); s = 9 + 22 * t                    # sao bốn cánh lớn dần
        m = (np.abs(xx - C) / s) ** .62 + (np.abs(yy - C) / (s * .8)) ** .62; ve(a, m < 1, XANH[3]); ve(a, m < .82, XANH[4]); K.append(a)
    return K
def mui():
    W, H, TX, TY = 184, 72, 160, 36; K = []; yy, xx = np.mgrid[0:H, 0:W]; u = (TX + 12 - xx).astype(float); g = np.random.default_rng(8); hat = [(g.uniform(0, 1), g.uniform(-1, 1), g.uniform(5, 14)) for _ in range(15)]
    for f in range(8):
        a = o(W, H); tan = max(0, f - 3) / 4; ph = f / 4 * 2 * math.pi; du = np.maximum(u, 0); w = (2 + 25 * (1 - np.exp(-du / 48))) * (1 + tan * .5); dy = yy - TY; L = 158 * (1 - tan * .25)
        ok = (u > 0 + tan * 46) & (u < L)
        for i in range(3):                                                                   # ba dải xoắn quấn quanh thương, chỉ thấy nửa phía trước
            p = du * .105 / (1 + du * .004) + ph * 1 + i * 2 * math.pi / 3; tam = w * .86 * np.sin(p); tr = np.cos(p) > -.12; dr = np.cos(p); b = (3.4 * (1 - du / L) + .75) * np.clip(.45 + .6 * dr, 0, 1) * (1 - tan * .75)
            v = 1 - np.abs(dy - tam) / np.maximum(b, .1); sang = 4.7 - 3.2 * du / L - tan * 2; bac(a, np.where(ok & tr & (b > .45) & (v > 0), np.maximum(v * sang, .3), 0), XANH)
        v = 1 - np.abs(np.abs(dy) - w) / (2.6 * np.clip(1 - du / L, 0, 1) ** .8 + .9) / (1 - tan * .7); khe = np.sin(du * .21 + ph * 1 + (dy > 0) * 1.7) > -1.15 + 2.1 * du / L + tan * 1.5                                          # sóng rẽ hai bên
        bac(a, np.where(ok & khe & (v > 0), np.maximum(v * (5.4 - 4.2 * du / L), .3), 0), XANH)
        if tan < .6:                                                                         # mũi nhọn chớp sáng
            z = np.abs(dy) / 5.6 + np.abs(xx - TX - 1) / np.where(xx > TX, 21., 15.) * (1 + tan); bac(a, (1 - z) * 7.5 * (1 - tan), XANH[1:])
        for p, y, l in hat:                                                                  # tia gió ngang vút về sau
            s = (p + f / 4) % 1; x = TX - 8 - s * 140; yb = TY + y * (6 + 27 * (1 - math.exp(-(TX - x) / 48))) * (1 + tan * .5); tan < .8 and net(a, x, yb, x - l * (1 + s), yb, .8, .4, XANH[2 if s > .5 else 3], XANH[4 if s < .4 else 3])
        K.append(a)
    return K
def no(phong=False):
    W, H, CX, CY = 176, 128, 64, 64; N = 9; g = np.random.default_rng(21 if phong else 12); K = []; yy, xx = np.mgrid[0:H, 0:W]; dx, dy = xx - CX, yy - CY
    M = [(g.normal(0, .42), g.uniform(46, 112), g.uniform(8, 24), g.random() < .45) for _ in range(24)] + [(math.pi + g.normal(0, .8), g.uniform(18, 46), g.uniform(5, 11), True) for _ in range(9)]
    if phong: M = [(g.normal(0, .3), g.uniform(34, 100), g.uniform(16, 40), False) for _ in range(20)]
    for f in range(N):
        t = f / (N - 1); e = 1 - (1 - t) ** 2.6; a = o(W, H)
        if t < .8:                                                                           # vòng khí dựng đứng bị thương xuyên qua
            R = 12 + 46 * e; r = np.hypot((dx - 6 * e) / (R * .34), dy / R); q = np.arctan2(dy, dx * 2.6); v = 1 - np.abs(r - 1) / (.34 * (1 - t) + .05); dut = np.sin(q * 9 + 2) + np.sin(q * 4) > (t - .3) * 3.4 - 1; bac(a, np.where(dut, v * (4.8 - 2.6 * t), 0), XANH[1:])
        for q, v, l, vang in M:                                                              # mảnh sáng văng theo hướng đâm
            s = v * e; k = l * (1 - t) ** .8
            if t < .97 and k > .8: c, n_ = math.cos(q), math.sin(q); B = VANG if vang else XANH; net(a, CX + c * (s + 4), CY + n_ * (s + 4) + 9 * t * t, CX + c * (s + 4 - k), CY + n_ * (s + 4 - k) + 9 * t * t, 1.9 * (1 - t) + .5, .4, B[2], B[4 if t < .45 else 3])
        if t < .62 and not phong:                                                                          # chớp xuyên dài theo thân thương
            L = (104 if f < 2 else 90) * (1 - t * .5); m = (np.abs(dx - 14) / L) ** .55 + (np.abs(dy) / (31 * (1 - t) ** 1.3)) ** .55; ve(a, m < 1, XANH[2]); ve(a, m < .93, XANH[3]); ve(a, m < .84, XANH[4])
            q = np.arctan2(dy, dx); gai = 1 + .75 * np.abs(np.cos(q * 4 + .5)) ** 5 + .35 * np.abs(np.cos(q * 6.5 + 1)) ** 7; r = 1 - np.hypot(dx, dy) / (19 * (1 - t * 1.25) * gai); bac(a, r * 5.5, [VANG[1], VANG[2], VANG[3], XANH[4], XANH[4]])                                                                 # tia lửa vàng tóe chỗ chạm
        K.append(a)
    return K
def gio():                                                                                   # gió lướt sát sàn: các vệt cong thon hai đầu, dạt ra hai bên
    W, H = 72, 40; g = np.random.default_rng(6); K = []; xx = np.arange(W)
    V = [(s * g.uniform(2, 13), s * g.uniform(1, 5), g.uniform(2, 30), g.uniform(26, 44), g.uniform(1.1, 2.3)) for s in (-1, 1) for _ in range(5)]
    for f in range(3):
        a = o(W, H); yy = np.arange(H)[:, None]
        for y, loe, x0, l, day in V:
            x = x0 - f * 4; u = (xx - x) / l; ok = (u > 0) & (u < 1); tam = 19.5 + y * (1 + f * .12) + loe * (1 - np.clip(u, 0, 1)) ** 2; b = day * np.sin(np.clip(u, 0, 1) * math.pi) ** .7 * (1 - f * .22); v = 1 - np.abs(yy - tam[None]) / np.maximum(b[None], .1); bac(a, np.where(ok[None] & (b[None] > .4) & (v > 0), np.maximum(v * (2.2 + 2.6 * u[None]), .3), 0), XANH[1:])
        K.append(a)
    return K
def luu(K, ten): W = np.concatenate(K, 1); Image.fromarray(W).save(f'chien_dau/{ten}.png'); print(ten, len(K), W.shape[1], W.shape[0]); return K
if __name__ == '__main__':
    B = [luu(no(True), 'tv_phong'), luu(tu(), 'tv_tu'), luu(mui(), 'tv_mui'), luu(no(), 'tv_no')]; G = gio(); [luu([k], f'tv_gio_{i}') for i, k in enumerate(G)]
    if len(sys.argv) > 1:
        T = Image.new('RGB', (1840, 1000), (96, 46, 42)); y = 0
        for K in B:
            h, w = K[0].shape[:2]; n = 1840 // w
            for i, k in enumerate(K): q = Image.fromarray(k); T.paste(q, (i % n * w, y + i // n * h), q)
            y += -(-len(K) // n) * h
        for i, k in enumerate(G): q = Image.fromarray(k).resize((144, 80), 0); T.paste(q, (i * 160, y + 4), q)
        T.crop((0, 0, 1840, y + 90)).save(sys.argv[1])
