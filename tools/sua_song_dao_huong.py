"""Nữ song đao Thổ: sửa hướng TRƯỚC (south) và hướng SAU (north) của các đòn đánh trên bản cũ, giữ nguyên nét vẽ.
  Hướng trước
    - lưỡi đao AI tô hồng nhạt như da -> thép (theo độ sáng);
    - khung đã cầm đao mà vẫn còn chuôi đao thò trên vai -> xóa chuôi (bao rỗng).
  Hướng sau
    - AI bỏ mất hai bao đao, nhìn chỉ thấy một khối tóc -> vẽ lại hai bao RỖNG bắt chéo trên lưng
      (cắt từ hình xoay north, bỏ phần chuôi), chỉ tô lên tóc/váy, không đè lên tay, đao.
Chạy SAU tools/sua_bao_tho.py, mỗi lần tải lại dl (từ thư mục gốc dự án):
  ~/anaconda3/python.exe -I tools/sua_song_dao_huong.py
Script này đã gồm luôn việc của sua_dao_j3_tho.py (gọi lại nó cho các khung chung), luôn làm từ bản gốc goc_sua/
nên chạy lại bao nhiêu lần cũng được."""
import os
import shutil
import sys

import numpy as np
from PIL import Image
from scipy import ndimage

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sua_dao_j3_tho as j3  # noqa: E402

GOC, SAO = j3.GOC, j3.SAO
XOAY_N = os.path.join(j3.ND, 'dl', 'Idle', 'rotations', 'north.png')

# khung đang dùng trong game (theo tools/nhan_vat_pixellab.py, BO tho_song_dao)
TRUOC = {'J1_song_xuong_v3': range(1, 13), 'J2_song_xuong_v3': range(1, 13),
         'J3_song_xuong_v3': range(1, 13), 'K_song_xuong_v3': range(1, 17)}
# khung đã cầm đao trong tay (chuôi trên vai phải mất)
CAM_DAO_TRUOC = {'J1_song_xuong_v3': range(1, 13), 'J2_song_xuong_v3': range(1, 13),
                 'J3_song_xuong_v3': range(3, 13), 'K_song_xuong_v3': range(2, 17)}
SAU = {'J1_song_len': (1, 2, 3, 4, 7, 8, 9, 10, 11, 12), 'J2_song_len': (2, 3, 5, 7, 8, 9, 10, 11, 12),
       'J3_song_len': range(2, 13), 'K_song_len': (2, 3, 4, 5, 15, 16)}

GO = {(0x72, 0x49, 0x34), (0x68, 0x41, 0x33), (0x55, 0x34, 0x2c), (0x42, 0x28, 0x25)}   # gỗ bao/chuôi
VANG = {(0xdf, 0xac, 0x45), (0xcf, 0x98, 0x40), (0xed, 0xc3, 0x54), (0xb9, 0x87, 0x3b), (0xa8, 0x70, 0x35),
        (0x8f, 0x5c, 0x33)}


def la_mau(a, bo):
    m = np.zeros(a.shape[:2], bool)
    for c in bo:
        m |= (a[..., 0] == c[0]) & (a[..., 1] == c[1]) & (a[..., 2] == c[2])
    return m & (a[..., 3] > 0)


def den(a):
    return (a[..., 3] > 0) & (a[..., :3].astype(int).sum(-1) < 45)


def mo(thu_muc, i):
    """Ảnh vào: bản gốc (hoặc bản đã qua sua_dao_j3_tho nếu khung đó có trong việc của nó)."""
    duong = os.path.join(GOC, thu_muc, 'frame_%03d.png' % i)
    goc = os.path.join(SAO, thu_muc, 'frame_%03d.png' % i)
    os.makedirs(os.path.dirname(goc), exist_ok=True)
    if not os.path.exists(goc):
        shutil.copy(duong, goc)
    da_j3 = False
    for tm, khung, bang, duoc, gieo in j3.VIEC:
        if tm == thu_muc and i in khung:
            j3.sua(tm, i, bang, duoc, gieo)
            da_j3 = True
    return np.array(Image.open(duong if da_j3 else goc).convert('RGBA')), duong


def dinh_dau(a):
    """(đỉnh đầu, tâm ngang) – không bị lưỡi đao giơ cao làm lệch."""
    ys, xs = np.nonzero(a[..., 3])
    cx = float(np.median(xs))
    o = np.abs(xs - cx) <= 5
    tren = ys[o].min()
    return tren, float(xs[o & (ys <= tren + 4)].mean())


NAU = np.array([(0x2c, 0x18, 0x10), (0x4a, 0x2c, 0x1a), (0x6a, 0x42, 0x26), (0x86, 0x58, 0x34)], float)


def dao_thep(a, bao=False):
    """bao=True (khung chưa rút đao): khối hồng nhạt ở hông là đầu bao -> nâu gỗ thay vì thép.
    Lưỡi đao hồng nhạt -> thép. Chỉ khối màu nhạt ít bão hòa vươn ra xa thân (không đụng da mặt, lông vai)."""
    h, w = a.shape[:2]
    r, g, b = [a[..., k].astype(int) for k in range(3)]
    ung = (a[..., 3] > 0) & (r > 140) & (r >= g) & (g >= b) & (r - b <= 70) & ~la_mau(a, VANG)
    nhan, n = ndimage.label(ung, structure=np.ones((3, 3)))
    ys, xs = np.nonzero(a[..., 3])
    cx = (xs.min() + xs.max()) / 2 if len(xs) else w / 2
    xx = np.arange(w)[None, :].repeat(h, 0)
    yy = np.arange(h)[:, None].repeat(w, 1)
    m = np.zeros_like(ung)
    for k in range(1, n + 1):
        kk = nhan == k
        if kk.sum() >= 6 and (np.abs(xx[kk] - cx).max() >= 17 or (kk.sum() >= 10 and yy[kk].max() >= ys.max() - 14)):
            m |= kk
    L = (r * 0.3 + g * 0.59 + b * 0.11)
    if bao:
        t = np.clip((L - 95) / 140, 0, 1) * (len(NAU) - 1)
        i = np.floor(t).astype(int).clip(0, len(NAU) - 2)
        f = (t - i)[..., None]
        moi = NAU[i] * (1 - f) + NAU[i + 1] * f
    else:
        L = np.clip((L - 120) * 1.25 + 130, 70, 250)
        moi = np.stack([L * 0.94, L * 0.97, np.minimum(255, L * 1.03 + 6)], -1)
    a[..., :3] = np.where(m[..., None], moi, a[..., :3]).astype(np.uint8)
    return int(m.sum())


def la_vang(a):
    r, g, b = [a[..., k].astype(int) for k in range(3)]
    return (a[..., 3] > 0) & (r > 140) & (g > 95) & (b < 95) & (r - g >= 15) & (r - g <= 95)


def la_go(a):
    r, g, b = [a[..., k].astype(int) for k in range(3)]
    return la_mau(a, GO) | ((a[..., 3] > 0) & (r >= 60) & (r <= 135) & (g >= 35) & (g <= 85) & (r > g) & (g - b >= 8))


def dao_nau_thep(a):
    """Lưỡi đao AI tô nâu như gỗ (chĩa xuống dưới tay) -> thép."""
    h, w = a.shape[:2]
    tren, cx = dinh_dau(a)
    ys, _ = np.nonzero(a[..., 3])
    yy, xx = np.mgrid[0:h, 0:w]
    go = (la_go(a) | la_mau(a, set(j3.THEP))) & (yy >= ys.max() - 30) & (np.abs(xx - cx) >= 11)
    nhan, n = ndimage.label(go, structure=np.ones((3, 3)))
    m = np.zeros_like(go)
    for k in range(1, n + 1):
        kk = nhan == k
        if kk.sum() >= 15:
            m |= kk
    r, g, b = [a[..., k].astype(float) for k in range(3)]
    L = np.clip((r * 0.3 + g * 0.59 + b * 0.11) * 2.1, 90, 245)
    thep = np.stack([L * 0.94, L * 0.97, np.minimum(255, L * 1.03 + 6)], -1)
    a[..., :3] = np.where(m[..., None], thep, a[..., :3]).astype(np.uint8)
    return int(m.sum())


DAO_NAU_TRUOC = {'J3_song_xuong_v3': (8,)}


def bo_chuoi(a):
    """Xóa chuôi đao thò lên trên vai: loang từ núm chuôi (cụm vàng nằm xa hai bên đầu, ngang vai)
    qua các điểm vàng/gỗ, dừng ở tóc; rồi xóa viền đen và vụn còn sót."""
    h, w = a.shape[:2]
    tren, cx = dinh_dau(a)
    yy, xx = np.mgrid[0:h, 0:w]
    vang, go = la_vang(a), la_go(a)
    duoc = (vang | go) & (yy <= tren + 44)
    gieo = vang & (yy >= tren + 18) & (yy <= tren + 36) & (np.abs(xx - cx) >= 18)
    nhan, n = ndimage.label(duoc, structure=np.ones((3, 3)))
    xoa = np.zeros((h, w), bool)
    for k in set(nhan[gieo]) - {0}:
        kk = nhan == k
        if kk.sum() <= 90 and go[kk].sum() >= 3:
            xoa |= kk
    if not xoa.any():
        return 0
    a[xoa, 3] = 0
    con = (a[..., 3] > 0) & ~den(a)
    ke = ndimage.binary_dilation(con, structure=np.ones((3, 3)))
    gan = ndimage.binary_dilation(xoa, structure=np.ones((3, 3)), iterations=2)
    a[den(a) & ~ke & gan, 3] = 0
    # gỗ chuôi còn sót sát tóc
    a[gan & la_go(a) & (yy <= tren + 44), 3] = 0
    # nét mảnh (1-2 điểm) còn thò ra chỗ chuôi cũ: viền, bóng của chuôi
    for _ in range(2):
        than = ndimage.binary_opening(a[..., 3] > 0, structure=np.ones((3, 3)))
        than = ndimage.binary_dilation(than, structure=np.ones((3, 3)))
        a[gan & ~than, 3] = 0
    # vụn rời khỏi thân gần chỗ xóa
    nh, m = ndimage.label(a[..., 3] > 0, structure=np.ones((3, 3)))
    if m > 1:
        to = np.bincount(nh.ravel())[1:].argmax() + 1
        gan = ndimage.binary_dilation(xoa, structure=np.ones((3, 3)), iterations=3)
        for k in range(1, m + 1):
            kk = nh == k
            if k != to and kk.sum() <= 15 and (kk & gan).any():
                a[kk, 3] = 0
    return int(xoa.sum())


def lop_bao_rong():
    """Hai bao đao bắt chéo trên lưng, cắt từ hình xoay north, bỏ phần chuôi phía trên miệng bao."""
    a = np.array(Image.open(XOAY_N).convert('RGBA'))
    h, w = a.shape[:2]
    ys, xs = np.nonzero(a[..., 3])
    tren = ys.min()
    yy = np.arange(h)[:, None].repeat(w, 1)
    go = la_mau(a, GO) & (yy >= tren + 26) & (yy <= tren + 57)
    vien = den(a) & ndimage.binary_dilation(go, structure=np.ones((3, 3))) & (yy >= tren + 26)
    vang = la_mau(a, VANG) & ndimage.binary_dilation(go, structure=np.ones((3, 3))) & (yy >= tren + 25)
    m = go | vien | vang
    lop = a.copy()
    lop[~m, 3] = 0
    neo = (tren, xs[ys <= tren + 4].mean())
    return lop, neo


def dan_bao(a, lop, neo):
    h, w = a.shape[:2]
    tren, cx = dinh_dau(a)
    dy, dx = int(round(tren - neo[0])), int(round(cx - neo[1]))
    lh, lw = lop.shape[:2]
    toi = (a[..., 3] > 0) & (a[..., :3].max(-1) < 120)     # tóc, váy, viền: được tô; da, đao, vàng: không
    n = 0
    for y in range(lh):
        for x in range(lw):
            if lop[y, x, 3] == 0:
                continue
            Y, X = y + dy, x + dx
            if 0 <= Y < h and 0 <= X < w and toi[Y, X]:
                a[Y, X] = lop[y, x]
                n += 1
    return n


# J hướng trước, khung 2..6: AI vẽ hai lưỡi như cái liềm trên cán dài -> thay bằng lưỡi đao cắt từ JJ hướng trước
# (khung nguồn, nguồn: lấy x < Ls / x > Rs, tay nguồn cao y, đích: tay trái/phải ở x Ld/Rd, cao y, các hộp xóa)
THAY_LUOI = {
    ('J1_song_xuong_v3', 2): (2, 55, 89, 78, 47, 92, 77, [(0, 74, 47, 128), (93, 74, 200, 128)]),
    ('J1_song_xuong_v3', 3): (4, 53, 91, 72, 46, 92, 73, [(0, 64, 46, 90), (93, 64, 200, 90)]),
    ('J1_song_xuong_v3', 4): (4, 53, 91, 72, 47, 91, 72, [(0, 62, 47, 90), (92, 62, 200, 90)]),
    ('J1_song_xuong_v3', 5): (4, 53, 91, 72, 48, 90, 73, [(0, 62, 48, 90), (91, 62, 200, 90)]),
    ('J1_song_xuong_v3', 6): (2, 55, 89, 78, 53, 88, 84,
                              [(0, 77, 47, 128), (0, 82, 53, 128), (94, 77, 200, 128), (89, 82, 200, 128)]),
    ('J1_song_xuong_v3', 11): (12, 57, 88, 81, 49, 89, 80, [(0, 78, 49, 128), (90, 78, 200, 128)]),
    ('J1_song_xuong_v3', 12): (2, 55, 89, 78, 47, 90, 78, [(0, 75, 47, 128), (91, 75, 200, 128)]),
    # JJ khung 9: lưỡi nhìn nghiêng mảnh như sợi chỉ -> lưỡi của khung 8
    ('J2_song_xuong_v3', 9): (8, 49, 97, 70, 50, 95, 71, [(0, 66, 50, 77), (96, 66, 200, 77)]),
}


def thay_luoi(a, tm, i):
    si, Ls, Rs, hys, Ld, Rd, hyd, hop = THAY_LUOI[(tm, i)]
    src, _ = mo('J2_song_xuong_v3/south', si)
    dao_thep(src)
    bo_chuoi(src)
    for x0, y0, x1, y1 in hop:
        a[y0:y1, x0:x1, 3] = 0
    h, w = a.shape[:2]
    sh, sw = src.shape[:2]
    dy = hyd - hys
    n = 0
    for y in range(sh):
        for x in range(sw):
            if src[y, x, 3] == 0 or Ls <= x <= Rs or not (hys - 7 <= y <= hys + 12):
                continue
            X = x + (Ld - Ls) if x < Ls else x + (Rd - Rs)
            Y = y + dy
            if 0 <= X < w and 0 <= Y < h and a[Y, X, 3] == 0:
                a[Y, X] = src[y, x]
                n += 1
    return n


# Vẽ bao rỗng chéo trên lưng ở hướng sau: TẮT (10/12: người dùng thấy bao nâu lẫn vào màu tóc, rối mắt)
VE_BAO_SAU = False

# K hướng sau: thân lưỡi AI tô nâu hồng (814946) -> thép
LUOI_SAU = {'K_song_len': (2, 3, 4, 5, 15, 16)}
THEP_SAU = {(0x81, 0x49, 0x46): (152, 158, 168), (0xa3, 0x75, 0x6d): (178, 184, 194)}


def luoi_sau_thep(a):
    h, w = a.shape[:2]
    _, cx = dinh_dau(a)
    xx = np.arange(w)[None, :].repeat(h, 0)
    ung = la_mau(a, THEP_SAU) & (np.abs(xx - cx) >= 12)
    nhan, n = ndimage.label(ung, structure=np.ones((3, 3)))
    m = np.zeros_like(ung)
    for k in range(1, n + 1):
        kk = nhan == k
        if np.abs(xx[kk] - cx).max() >= 22:
            m |= kk
    for c, moi in THEP_SAU.items():
        a[m & la_mau(a, {c})] = moi + (255,)
    return int(m.sum())


def don_vun(a, toi_da=4):
    """Xóa chấm vụn lơ lửng (sót lại từ vệt chém AI vẽ)."""
    nh, m = ndimage.label(a[..., 3] > 0, structure=np.ones((3, 3)))
    if m <= 1:
        return 0
    dem = np.bincount(nh.ravel())
    n = 0
    for k in range(1, m + 1):
        if dem[k] <= toi_da:
            a[nh == k, 3] = 0
            n += int(dem[k])
    return n


def main():
    for tm, khung in TRUOC.items():
        out = []
        for i in khung:
            a, duong = mo(tm + '/south', i)
            t = dao_thep(a, bao=i not in CAM_DAO_TRUOC[tm])
            c = bo_chuoi(a) if i in CAM_DAO_TRUOC[tm] else 0
            if (tm, i) in THAY_LUOI:
                c = (c, 'thay', thay_luoi(a, tm, i))
            if i in DAO_NAU_TRUOC.get(tm, ()):
                t += dao_nau_thep(a)
            Image.fromarray(a).save(duong)
            out.append((i, t, c))
        print('truoc', tm, out)
    lop, neo = lop_bao_rong()
    for tm, khung in SAU.items():
        out = []
        for i in khung:
            a, duong = mo(tm + '/north', i)
            t = (luoi_sau_thep(a) if i in LUOI_SAU.get(tm, ()) else 0, don_vun(a))
            out.append((i, dan_bao(a, lop, neo) if VE_BAO_SAU else 0, t))
            Image.fromarray(a).save(duong)
        print('sau', tm, out)


if __name__ == '__main__':
    main()
