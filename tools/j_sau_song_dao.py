"""Đòn J (rút song đao, chém) của nữ song đao Thổ, HƯỚNG SAU – làm theo cách mới:
  1. PixelLab chỉ vẽ động tác NGƯỜI (bản không vũ khí), theo khung xương tư thế do script này vạch;
  2. script ghép MỘT thanh đao chuẩn (vẽ bằng hình học, luôn cùng dài/cong/màu) vào cổ tay ở mọi khung.
Quy tắc (theo ghi chú người dùng): mỗi tay giữ làn của nó, khuỷu mở 30-45 độ để lưỡi đao tách khỏi viền người;
lưỡi đi theo chiều cong; pha rút -> tụ lực (V trên đầu) -> chém (vai nghiêng, mũi đao ra hai sườn) -> thu (mũi chúc
xuống hai bên hông, không thành khối tròn). Nhìn từ sau: đao ở phía trước người nên bị người che (dán dưới lớp người).

  python tools/j_sau_song_dao.py xuong [JJ]       -> in khung xương (JSON) cho animate_with_skeleton_v3
  python tools/j_sau_song_dao.py xem [JJ] <ra>     -> ảnh xem khung xương
  python tools/j_sau_song_dao.py ghep [JJ] <thư mục khung PixelLab> <ra> [bao]  -> ghép đao (+ bao rỗng nếu 'bao')
  (không ghi tên đòn = J)
"""
import json
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

W = H = 160
# khung xương ước lượng của hình không vũ khí (north, đặt ở (32,40) trên khung 160): phải nhân vật = phải ảnh
GOC = {"NOSE": (79.8, 73.2), "NECK": (80, 83.4), "RIGHT SHOULDER": (90, 83.4), "RIGHT ELBOW": (94.1, 92.7),
       "RIGHT ARM": (93.3, 100.2), "LEFT SHOULDER": (70, 83.4), "LEFT ELBOW": (65.7, 92.7), "LEFT ARM": (66.5, 100.2),
       "RIGHT HIP": (86, 101.6), "RIGHT KNEE": (86.5, 109.9), "RIGHT LEG": (86.9, 116.5), "LEFT HIP": (73.8, 101.6),
       "LEFT KNEE": (73.3, 109.9), "LEFT LEG": (73, 116.7), "RIGHT EYE": (83.5, 70), "LEFT EYE": (76.3, 69.9),
       "RIGHT EAR": (89.3, 67.7), "LEFT EAR": (70.8, 67.5)}
Z = {"NOSE": -2, "NECK": -2, "RIGHT SHOULDER": 0, "RIGHT ELBOW": 0, "RIGHT ARM": 0, "LEFT SHOULDER": -4,
     "LEFT ELBOW": -4, "LEFT ARM": -4, "RIGHT HIP": -1, "RIGHT KNEE": -1, "RIGHT LEG": -1, "LEFT HIP": -3,
     "LEFT KNEE": -3, "LEFT LEG": -3, "RIGHT EYE": -1, "LEFT EYE": -3, "RIGHT EAR": 0, "LEFT EAR": -4}

# Mỗi khung: (khuỷu phải, cổ tay phải, hạ người px, góc đao độ [0 = chĩa ra ngoài ngang, 90 = chĩa lên], cong, hiện đao)
# tay trái đối xứng qua trục giữa x=80.
KHUNG = [
    ((99, 80), (89, 71), 0, None, 0, 'bao'),     # 1 vươn tay nắm chuôi trên vai (đao còn trong bao)
    ((101, 73), (95, 63), 0, -115, 1, 'rut'),    # 2 rút: lưỡi còn chĩa xuống chéo vào trong (sau người)
    ((99, 67), (93, 57), -1, 75, 1, 'dao'),      # 3 tụ lực: hai đao vươn cao khỏi đầu, mở chữ V
    ((98, 66), (91, 56), -1, 95, 1, 'dao'),      # 4 đỉnh tụ lực: mũi đao hơi ngả ra sau đầu
    ((101, 76), (107, 70), 2, 35, 1, 'dao'),     # 5 bắt đầu chém: vung ra ngoài-xuống
    ((101, 85), (108, 89), 4, -15, 1, 'dao'),    # 6 chém: vai hạ, mũi đao ra hai sườn
    ((99, 91), (104, 100), 5, -55, 1, 'dao'),    # 7 thu: mũi chúc xuống hai bên hông, trọng tâm thấp
    ((99, 92), (104, 101), 5, -60, 1, 'dao'),    # 8 giữ
    ((98, 90), (102, 99), 3, -45, 1, 'dao'),     # 9 đứng dậy
    ((97, 89), (101, 98), 2, 0, 1, 'dao'),       # 10
    ((96, 89), (100, 97), 1, 40, 1, 'dao'),      # 11 thủ thế: đao ở hông, mũi chếch lên ra ngoài
    ((96, 89), (100, 97), 0, 55, 1, 'dao'),      # 12
]
# JJ: hai lần quét ngang liên tiếp (mặt phẳng ngang ngang ngực). Nhìn từ sau: đao chĩa lên = chĩa ra trước mặt.
# Mỗi lần: đao kéo về trước mặt -> chĩa thẳng ra trước -> quét ra hai bên
# (lưỡi ngang) -> thu về phía sau-ngoài. Lần 2 rộng hơn, hạ người. Đao giữ nguyên dài/cong suốt đòn.
KHUNG_JJ = [
    ((96, 89), (100, 97), 0, 55, 1, 'dao'),      # 1 thủ thế (khớp cuối J)
    ((100, 85), (97, 88), 1, 80, 1, 'dao'),      # 2 gập tay đưa đao lên trước (không bắt chéo: sau lưng sẽ bị tóc che mất)
    ((101, 82), (95, 82), 1, 100, 1, 'dao'),     # 3 đao chĩa ra trước mặt
    ((103, 83), (109, 85), 2, 8, 1, 'dao'),      # 4 quét 1: lưỡi ngang ra hai bên
    ((101, 87), (106, 90), 2, -35, 1, 'dao'),    # 5 thu về sau-ngoài
    ((101, 86), (100, 88), 2, 65, 1, 'dao'),     # 6 kéo đao về trước lần 2
    ((101, 84), (96, 84), 3, 95, 1, 'dao'),      # 7 chĩa ra trước
    ((104, 87), (112, 90), 4, -3, 1, 'dao'),     # 8 quét 2 (trúng): rộng hơn, hạ người
    ((102, 91), (108, 95), 4, -40, 1, 'dao'),    # 9 thu
    ((101, 92), (107, 96), 4, -45, 1, 'dao'),    # 10 giữ
    ((98, 90), (102, 98), 2, 20, 1, 'dao'),      # 11 đứng dậy
    ((96, 89), (100, 97), 0, 55, 1, 'dao'),      # 12 thủ thế
]
# JJJ: nhún -> bật nhảy, hai đao dựng đứng hai bên rồi giơ cao quá đầu -> lao xuống, vung ra ngoài -> cắm hai đao
# xuống đất HAI BÊN SƯỜN (ngồi thấp nhưng vai mở, tay tách khỏi thân -> không thành khối tròn) -> rút đao, đứng dậy.
# ha < 0 = nhảy (cả người, kể cả chân, lên cao).
KHUNG_JJJ = [
    ((96, 89), (100, 97), 0, 55, 1, 'dao'),      # 1 thủ thế
    ((99, 92), (101, 99), 4, 20, 1, 'dao'),      # 2 nhún, đao chếch ra ngoài thấp
    ((101, 78), (99, 70), -6, 85, 1, 'dao'),     # 3 bật lên, đao dựng đứng hai bên
    ((102, 70), (97, 60), -12, 92, 1, 'dao'),    # 4 đỉnh nhảy, đao cao quá đầu
    ((102, 68), (96, 58), -12, 100, 1, 'dao'),   # 5 giữ đỉnh, mũi hơi ngả ra sau (lấy đà)
    ((105, 80), (106, 78), -5, 20, 1, 'dao'),    # 6 lao xuống, vung ra ngoài-xuống
    ((105, 85), (107, 92), 6, -86, 1, 'dao'),    # 7 TRÚNG: tay duỗi thẳng xuống hai bên sườn, cắm đao xuống đất
    ((105, 85), (107, 93), 7, -87, 1, 'dao'),    # 8 giữ  (cổ tay phải ở NGOÀI khuỷu, nếu không AI vẽ tay chống hông)
    ((105, 85), (107, 92), 6, -86, 1, 'dao'),    # 9 giữ
    ((104, 86), (107, 94), 3, -40, 1, 'dao'),    # 10 rút đao
    ((99, 90), (102, 98), 1, 15, 1, 'dao'),      # 11 đứng dậy
    ((96, 89), (100, 97), 0, 55, 1, 'dao'),      # 12 thủ thế
]
DON = {'J': KHUNG, 'JJ': KHUNG_JJ, 'JJJ': KHUNG_JJJ}
DAI = 24      # dài lưỡi (px), bằng lưỡi đao các hướng khác
RONG = 3.4    # bản lưỡi ở gốc
CONG = 2.6    # độ võng của sống đao


def tu_the(k):
    ek, wk, ha, *_ = KHUNG[k] if k < len(KHUNG) else KHUNG[-1]
    p = {n: list(v) for n, v in GOC.items()}
    for n in p:                       # hạ người: thân trên xuống ha, gối mở ra ngoài; ha < 0: nhảy, cả người lên
        if ha < 0 or n not in ("RIGHT LEG", "LEFT LEG", "RIGHT KNEE", "LEFT KNEE"):
            p[n][1] += ha
    for s, d in (("RIGHT", 1), ("LEFT", -1)):
        if ha < 0:
            continue
        p[s + " KNEE"][1] += ha * 0.5
        p[s + " KNEE"][0] += d * abs(ha) * 0.6
        p[s + " LEG"][0] += d * max(ha, 0) * 0.4
    p["RIGHT ELBOW"] = [ek[0], ek[1] + ha]
    p["RIGHT ARM"] = [wk[0], wk[1] + ha]
    p["LEFT ELBOW"] = [160 - ek[0], ek[1] + ha]
    p["LEFT ARM"] = [160 - wk[0], wk[1] + ha]
    return p


def xuong():
    out = []
    for k in range(len(KHUNG)):
        p = tu_the(k)
        out.append([{"label": n, "x": round(p[n][0] / W, 4), "y": round(p[n][1] / H, 4), "z_index": Z[n]} for n in GOC])
    return out


def ve_dao(goc_do, cong=1, dai=DAI):
    """Thanh đao chuẩn trên lớp RGBA riêng, gốc lưỡi ở (0,0) của hệ toạ độ trả về (lop, ox, oy)."""
    a = math.radians(goc_do)
    ux, uy = math.cos(a), -math.sin(a)          # hướng mũi (y ảnh hướng xuống)
    nx, ny = -uy * cong, ux * cong              # pháp tuyến phía sống đao
    R = dai + 6
    S = 2 * R + 1
    lop = np.zeros((S, S, 4), np.uint8)
    THEP = [(96, 101, 112), (150, 156, 168), (205, 211, 222), (246, 248, 252)]
    m = np.zeros((S, S), bool)
    mau = np.zeros((S, S), int)
    for yy in range(S):
        for xx in range(S):
            dx, dy = xx - R, yy - R
            best = None
            for i in range(0, 101):
                t = i / 100
                cx = ux * t * dai + nx * CONG * 4 * t * (1 - t)
                cy = uy * t * dai + ny * CONG * 4 * t * (1 - t)
                d2 = (dx - cx) ** 2 + (dy - cy) ** 2
                if best is None or d2 < best[0]:
                    best = (d2, t, cx, cy)
            d2, t, cx, cy = best
            w = RONG * (1 - t ** 1.6) / 2 + 0.25
            if t < 0.999 and d2 <= w * w:
                m[yy, xx] = True
                lech = (dx - cx) * nx + (dy - cy) * ny      # >0: phía sống
                mau[yy, xx] = 1 if lech > 0.6 else (3 if lech < -0.6 else 2)
    for yy in range(S):
        for xx in range(S):
            if m[yy, xx]:
                lop[yy, xx] = THEP[mau[yy, xx]] + (255,)
    vien = np.zeros_like(m)
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            vien |= np.roll(np.roll(m, dy, 0), dx, 1)
    vien &= ~m
    lop[vien] = (5, 2, 2, 255)
    # chắn tay vàng ngang gốc lưỡi
    for s in (-2, -1, 0, 1, 2):
        gx, gy = int(round(R - uy * s * 1.0)), int(round(R + ux * s * 1.0))
        lop[gy, gx] = (237, 195, 84, 255) if abs(s) < 2 else (185, 135, 59, 255)
    return lop, R, R


def dan_duoi(nen, lop, x, y):
    """Dán lớp vào chỗ trống của nền (đao nằm sau người khi nhìn từ sau)."""
    h, w = nen.shape[:2]
    S = lop.shape[0]
    for yy in range(S):
        for xx in range(S):
            if lop[yy, xx, 3] == 0:
                continue
            X, Y = x + xx, y + yy
            if 0 <= X < w and 0 <= Y < h and nen[Y, X, 3] == 0:
                nen[Y, X] = lop[yy, xx]


def xem(ra):
    o = Image.new('RGBA', (W * 6, H * 2), (60, 72, 60, 255))
    nen = Image.open(os.path.join(os.path.dirname(__file__), '..', 'gen_ai', 'ket_qua', 'tho', 'moi_J_sau', 'goc_north.png'))
    noi = [("NECK", "RIGHT SHOULDER"), ("RIGHT SHOULDER", "RIGHT ELBOW"), ("RIGHT ELBOW", "RIGHT ARM"),
           ("NECK", "LEFT SHOULDER"), ("LEFT SHOULDER", "LEFT ELBOW"), ("LEFT ELBOW", "LEFT ARM"),
           ("NECK", "RIGHT HIP"), ("RIGHT HIP", "RIGHT KNEE"), ("RIGHT KNEE", "RIGHT LEG"),
           ("NECK", "LEFT HIP"), ("LEFT HIP", "LEFT KNEE"), ("LEFT KNEE", "LEFT LEG"), ("NECK", "NOSE")]
    for k in range(len(KHUNG)):
        p = tu_the(k)
        c = Image.new('RGBA', (W, H))
        c.alpha_composite(nen)
        a = np.array(c)
        goc, cong, hien = KHUNG[k][3], KHUNG[k][4], KHUNG[k][5]
        if goc is not None:
            for s, sx in (("RIGHT", 1), ("LEFT", -1)):
                g = goc if sx > 0 else 180 - goc
                lop, ox, oy = ve_dao(g, cong * sx)
                wx, wy = p[s + " ARM"]
                dan_duoi(a, lop, int(round(wx)) - ox, int(round(wy)) - oy)
        c = Image.fromarray(a)
        d = ImageDraw.Draw(c)
        for u, v in noi:
            d.line([tuple(p[u]), tuple(p[v])], fill=(255, 60, 60, 255) if 'RIGHT' in u + v else (60, 160, 255, 255), width=1)
        o.alpha_composite(c, ((k % 6) * W, (k // 6) * H))
    o.resize((o.width * 2, o.height * 2), Image.NEAREST).save(ra)


def lop_bao(rong=True):
    """Hai bao chéo trên lưng cắt từ hình xoay north có vũ khí; rong=True bỏ chuôi (đao đã rút)."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import sua_song_dao_huong as sh
    if rong:
        return sh.lop_bao_rong()
    a = np.array(Image.open(sh.XOAY_N).convert('RGBA'))
    ys, xs = np.nonzero(a[..., 3])
    tren = ys.min()
    go = sh.la_mau(a, sh.GO) | sh.la_mau(a, sh.VANG)
    from scipy import ndimage
    yy = np.arange(a.shape[0])[:, None].repeat(a.shape[1], 1)
    vien = sh.den(a) & ndimage.binary_dilation(go, structure=np.ones((3, 3)))
    m = (go | vien) & (yy >= tren + 12)
    lop = a.copy()
    lop[~m, 3] = 0
    return lop, (tren, xs[ys <= tren + 4].mean())


def dan_bao(a, lop, neo, ngoai=False):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import sua_song_dao_huong as sh
    tren, cx = sh.dinh_dau(a)
    dy, dx = int(round(tren - neo[0])), int(round(cx - neo[1]))
    h, w = a.shape[:2]
    toi = (a[..., 3] > 0) & (a[..., :3].max(-1) < 120)
    for y in range(lop.shape[0]):
        for x in range(lop.shape[1]):
            if lop[y, x, 3] == 0:
                continue
            Y, X = y + dy, x + dx
            if 0 <= Y < h and 0 <= X < w and (toi[Y, X] or (ngoai and a[Y, X, 3] == 0)):
                a[Y, X] = lop[y, x]


def ghep(thu, ra, bao):
    import glob
    fs = sorted(glob.glob(os.path.join(thu, '*.png')))
    os.makedirs(ra, exist_ok=True)
    day, rong = lop_bao(False), lop_bao(True)
    for k, f in enumerate(fs):
        a = np.array(Image.open(f).convert('RGBA'))
        p = tu_the(k)
        goc, cong, hien = KHUNG[k][3], KHUNG[k][4], KHUNG[k][5]
        if hien == 'bao':
            dan_bao(a, *day, ngoai=True)        # đang nắm chuôi: bao còn đủ chuôi
        elif bao:
            dan_bao(a, *rong)                   # đã rút: bao rỗng
        if goc is not None:
            for s, sx in (("RIGHT", 1), ("LEFT", -1)):
                g = goc if sx > 0 else 180 - goc
                lop, ox, oy = ve_dao(g, cong * sx)
                wx, wy = p[s + " ARM"]
                dan_duoi(a, lop, int(round(wx)) - ox, int(round(wy)) - oy)
        Image.fromarray(a).save(os.path.join(ra, 'frame_%03d.png' % k))


if __name__ == '__main__':
    lenh = sys.argv[1]
    if len(sys.argv) > 2 and sys.argv[2] in DON:     # vd: ghep JJ <vào> <ra>
        KHUNG = DON[sys.argv.pop(2)]
    if lenh == 'xuong':
        print(json.dumps({"first": [{"label": n, "x": round(GOC[n][0] / W, 4), "y": round(GOC[n][1] / H, 4),
                                     "z_index": Z[n]} for n in GOC], "frames": xuong()}, separators=(',', ':')))
    elif lenh == 'xem':
        xem(sys.argv[2])
    elif lenh == 'ghep':
        ghep(sys.argv[2], sys.argv[3], len(sys.argv) > 4 and sys.argv[4] == 'bao')
