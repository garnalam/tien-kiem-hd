"""Hình bay của phi tiêu 4 cánh (nữ Hỏa mới) cho chien_dau/:
- tieu4_* (nữ, vàng) và tieu4_nam_* (nam, sắt đen viền đỏ): đúng phi tiêu cầm tay, gen_ai/don_moi/<nv>/tieu_bay.png (PixelLab tách từ hình nhân vật)
  python tools/ve_tieu4.py
"""
import math
import os

import numpy as np
from PIL import Image

GOC = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
LUA = [(255, 250, 222), (255, 214, 92), (255, 146, 40), (222, 70, 22), (140, 30, 14)]
TAM = {'hoa_tieu4': (32, 35), 'hoa_tieu4_nam': (31, 32)}     # tâm trục phi tiêu trong tieu_bay.png
BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16.0


def vong_lua(n=64, r_ngoai=29.0, r_trong=17.0):
    """4 vệt lửa hình dấu phẩy: đầu sáng ở góc 45+90k (ngay mũi cánh), đuôi kéo ngược chiều quay (ngược kim đồng hồ)."""
    a = np.zeros((n, n, 4), np.uint8)
    c = (n - 1) / 2
    for y in range(n):
        for x in range(n):
            dx, dy = x - c, -(y - c)
            r = math.hypot(dx, dy)
            if not (r_trong - 3 <= r <= r_ngoai + 1):
                continue
            g = math.degrees(math.atan2(dy, dx)) % 360
            # khoảng cách góc phía sau đầu vệt gần nhất (quay theo chiều kim đồng hồ -> đuôi ở góc lớn hơn)
            sau = min(((g - (45 + 90 * k)) % 360) for k in range(4))
            if sau > 80:
                continue
            t = sau / 80                                    # 0 đầu -> 1 cuối đuôi
            mid = r_ngoai - 4 - t * 5                       # đuôi co vào trong
            day = 7.0 * (1 - t) ** 0.6 + 1.0
            u = abs(r - mid) / day
            if u > 1:
                continue
            if t > 0.55 and BAYER[y % 4, x % 4] < (t - 0.55) * 2.2:   # cuối đuôi tan bằng chấm thưa
                continue
            k = 0 if (u < 0.35 and t < 0.3) else 1 if (u < 0.65 and t < 0.55) else 2 if t < 0.75 else 3 if t < 0.92 else 4
            a[y, x] = LUA[k] + (255,)
    return a


def tam_xoay(nv, dau, goc_mui):
    """Các tấm hình đạn cho game (mỗi tấm 1 hàng, 16 khung xoay 22.5°/khung theo chiều kim đồng hồ, xoay đúng điểm ảnh):
    - tieu4_xoay.png (72): phi tiêu + vòng lửa xoáy (J/JJ/JJJ)      - tieu4_tran.png (72): phi tiêu trơn (K lúc vừa rời tay / sắp về)
    - tieu4_banh.png (144): lưỡi cưa lửa K (vfx/t4_cua_lua/banh.png, PixelLab) + phi tiêu
    - tieu4_dat.png (48, 16 khung): lửa cháy trên đất   - tieu4_bung.png (96, 9 khung): chớp bùng lửa"""
    V = os.path.join(GOC, 'gen_ai/ket_qua/hoa/vfx/t4_cua_lua')
    tieu = Image.open(os.path.join(GOC, f'gen_ai/don_moi/{nv}/tieu_bay.png')).convert('RGBA')
    x0, y0, x1, y1 = tieu.getbbox(); cx, cy = TAM[nv]; r = int(max(cx - x0, x1 - cx, cy - y0, y1 - cy)) + 1     # trục xoay ở đúng tâm phi tiêu
    tieu = tieu.crop((cx - r, cy - r, cx + r + 1, cy + r + 1))
    tieu.save(os.path.join(GOC, f'chien_dau/{dau}_bay.png'))
    lua = Image.fromarray(vong_lua()).rotate(goc_mui - 45, resample=Image.NEAREST)     # đầu vệt lửa nằm đúng mũi cánh

    def cat(ten, n, c, w):
        im = Image.open(os.path.join(V, ten)).convert('RGBA')
        return [im.crop(((i % c) * w, (i // c) * w, (i % c + 1) * w, (i // c + 1) * w)) for i in range(n)]

    def dan(nen, im):
        nen.alpha_composite(im, ((nen.width - im.width) // 2, (nen.height - im.height) // 2))

    xoay, tran, banh = Image.new('RGBA', (72 * 16, 72)), Image.new('RGBA', (72 * 16, 72)), Image.new('RGBA', (144 * 16, 144))
    B = cat('banh.png', 16, 4, 144)
    for i in range(16):
        r = tieu.rotate(-22.5 * i, resample=Image.NEAREST, expand=True)
        o = Image.new('RGBA', (72, 72)); dan(o, lua.rotate(-22.5 * i, resample=Image.NEAREST, expand=True)); dan(o, r); xoay.paste(o, (72 * i, 0))
        o = Image.new('RGBA', (72, 72)); dan(o, r); tran.paste(o, (72 * i, 0))
        o = B[i].copy(); dan(o, r); banh.paste(o, (144 * i, 0))
    for ten, im in (('xoay', xoay), ('tran', tran), ('banh', banh)):
        im.save(os.path.join(GOC, f'chien_dau/{dau}_{ten}.png')); print(f'chien_dau/{dau}_{ten}.png', im.size)
    if dau != 'tieu4': return      # lửa đất và chớp bùng dùng chung
    dat = Image.new('RGBA', (48 * 16, 48))
    for i, f in enumerate(cat('dat.png', 16, 4, 48)): dat.paste(f, (48 * i, 0))
    bung = Image.new('RGBA', (96 * 9, 96))
    for i, f in enumerate(cat('bung.png', 9, 3, 96)): bung.paste(f, (96 * i, 0))
    for ten, im in (('dat', dat), ('bung', bung)):
        im.save(os.path.join(GOC, f'chien_dau/tieu4_{ten}.png')); print(f'chien_dau/tieu4_{ten}.png', im.size)


if __name__ == '__main__':
    tam_xoay('hoa_tieu4', 'tieu4', 22)
    tam_xoay('hoa_tieu4_nam', 'tieu4_nam', 45)
