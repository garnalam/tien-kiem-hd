"""Gắn vũ khí đeo sau lưng cố định vào từng khung động tác.

AI vẽ lại vũ khí ở mỗi khung nên khi chạy, đi, kiếm/giáo/cung sau lưng lúc có lúc mất,
lúc hai cái. Cách làm ở đây:
  1. Nhân vật có hai trạng thái gần như giống hệt nhau: có vũ khí sau lưng và không vũ khí.
     Lấy hai hình xoay (rotation) cùng hướng trừ nhau thì ra đúng phần vũ khí AI đã vẽ.
  2. Động tác di chuyển được gen trên trạng thái KHÔNG vũ khí (thân sạch).
  3. Mỗi khung: dò xem phần thân quanh chỗ đeo vũ khí dịch đi bao nhiêu so với hình xoay,
     rồi gắn đúng hình vũ khí đó vào, dịch theo. Phần vũ khí nằm đè lên thân ở hình xoay thì
     vẽ đè lên; phần nằm ngoài thân thì vẽ phía sau.
Vũ khí vì vậy y hệt nhau ở mọi khung, không tự vẽ thêm điểm ảnh nào.

Dùng: python tools/vu_khi_lung.py <rotations có vũ khí> <rotations không vũ khí> <thư mục khung> <hướng> <thư mục ra>
"""
import os
import sys

import numpy as np
from PIL import Image
from scipy import ndimage


def mo(p):
    return np.array(Image.open(p).convert('RGBA')).astype(int)


def tach_vu_khi(co, khong, huong, nguong=30, nho_nhat=40):
    """Trả về (ảnh vũ khí RGBA, mặt nạ 'trước' = vũ khí đè lên thân) cùng cỡ hình xoay."""
    d = np.abs(co - khong).sum(2)
    m = d > nguong
    nhan, n = ndimage.label(m, structure=np.ones((3, 3)))
    if n:
        co_cum = ndimage.sum(m, nhan, range(1, n + 1))
        giu = np.isin(nhan, [i + 1 for i, s in enumerate(co_cum) if s >= nho_nhat])
    else:
        giu = m
    # nới 1 điểm để lấy cả viền, chỉ lấy điểm thực sự khác
    giu = giu | (ndimage.binary_dilation(giu, structure=np.ones((3, 3))) & (d > 8))
    giu &= co[..., 3] > 0
    vk = np.zeros_like(co)
    vk[giu] = co[giu]
    # Lớp vẽ: nhìn ngang / nhìn sau thì vũ khí nằm ngoài cùng, vẽ đè (tóc bay không che mất chuôi).
    # Nhìn trước thì phần trên hông (chuôi, ống tên nhô qua vai) vẽ đè, phần dưới hông (mũi vỏ kiếm, cán giáo) nằm sau thân.
    truoc = giu.copy()
    if huong == 'south':
        ys = np.nonzero(khong[..., 3] > 0)[0]
        hong = ys.min() + int((ys.max() - ys.min()) * 0.62)   # ngang hong
        truoc[hong:] = False
    return vk, giu, truoc


def do_lech(khung, khong, giu, tam=8):
    """Độ dịch (dx, dy) của đầu và vai so với hình xoay không vũ khí (thân trên cứng, đeo vũ khí theo)."""
    than = khong[..., 3] > 0
    ys = np.nonzero(than)[0]
    vung = than & ~ndimage.binary_dilation(giu, iterations=2)
    vung[ys.min() + int((ys.max() - ys.min()) * 0.55):] = False
    ys, xs = np.nonzero(vung)
    if len(ys) == 0:
        return 0, 0
    tot, kq = None, (0, 0)
    H, W = khung.shape[:2]
    for dy in range(-tam, tam + 1):
        for dx in range(-tam, tam + 1):
            y2, x2 = ys + dy, xs + dx
            ok = (y2 >= 0) & (y2 < H) & (x2 >= 0) & (x2 < W)
            a = khong[ys[ok], xs[ok]]
            b = khung[y2[ok], x2[ok]]
            # khác màu + phạt chỗ trong suốt
            s = (np.abs(a[:, :3] - b[:, :3]).sum(1) * (b[:, 3] > 0) + 400 * (b[:, 3] == 0)).mean()
            s += 2 * (abs(dx) + abs(dy))   # ưu tiên dịch ít
            if tot is None or s < tot:
                tot, kq = s, (dx, dy)
    return kq


def dich(a, dx, dy):
    o = np.zeros_like(a)
    H, W = a.shape[:2]
    ys, xs = slice(max(dy, 0), H + min(dy, 0)), slice(max(dx, 0), W + min(dx, 0))
    yd, xd = slice(max(-dy, 0), H + min(-dy, 0)), slice(max(-dx, 0), W + min(-dx, 0))
    o[ys, xs] = a[yd, xd]
    return o


def gan(khung, vk, truoc, dx, dy):
    vk2 = dich(vk, dx, dy)
    tr2 = dich(truoc[..., None].astype(int), dx, dy)[..., 0] > 0
    co_vk = vk2[..., 3] > 0
    o = khung.copy()
    # phía sau thân: chỉ hiện chỗ khung trong suốt
    sau = co_vk & ~tr2 & (khung[..., 3] == 0)
    o[sau] = vk2[sau]
    o[co_vk & tr2] = vk2[co_vk & tr2]
    return o


def lam_thu_muc(rot_co, rot_khong, thu_muc, huong, ra):
    co, khong = mo(f'{rot_co}/{huong}.png'), mo(f'{rot_khong}/{huong}.png')
    fs = sorted(os.listdir(thu_muc))
    k0 = mo(f'{thu_muc}/{fs[0]}')
    if k0.shape != khong.shape:
        # Don danh gen tu hinh xoay dat trong o lon hon: tim cho hinh xoay nam trong khung dau roi dat vao o cung co
        H, W = k0.shape[:2]; rh, rw = khong.shape[:2]; a0 = k0[..., 3] > 0; r = khong[..., 3] > 0; tot = None
        for oy in range(0, H - rh + 1):
            for ox in range(0, W - rw + 1):
                d = int((a0[oy:oy + rh, ox:ox + rw] != r).sum())
                if tot is None or d < tot[0]: tot = (d, ox, oy)
        _, ox, oy = tot
        def dat(a):
            c = np.zeros((H, W, 4), int); c[oy:oy + rh, ox:ox + rw] = a; return c
        co, khong = dat(co), dat(khong)
    vk, giu, truoc = tach_vu_khi(co, khong, huong)
    os.makedirs(ra, exist_ok=True)
    lech = []
    for f in sorted(os.listdir(thu_muc)):
        k = mo(f'{thu_muc}/{f}')
        dx, dy = do_lech(k, khong, giu)
        lech.append((dx, dy))
        Image.fromarray(gan(k, vk, truoc, dx, dy).astype(np.uint8)).save(f'{ra}/{f}')
    return lech


if __name__ == '__main__':
    print(lam_thu_muc(*sys.argv[1:6]))
