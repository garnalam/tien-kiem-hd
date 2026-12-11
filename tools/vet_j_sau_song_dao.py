"""Vệt chém đòn J hướng sau của nữ song đao (J1_song_len_moi): hai vệt trăng lưỡi liềm hai bên,
bám đúng đường mũi đao (giơ chữ V trên đầu -> vung ra ngoài -> bổ xuống hai bên hông).
Ghi ra gen_ai/ket_qua/tho/vfx/song_chem_north/game (manifest kiểu PixelLab VFX, lớp 'behind' = bị người che).
Khung hiệu ứng e khớp khung hoạt cảnh frame_00e (đòn J: trúng ở khung 7).

JJ (song_quet_north): hai lần quét ngang -> cung bầu dục (vòng tròn nằm ngang nhìn chéo từ trên bị dẹt theo chiều đứng).

  python tools/vet_j_sau_song_dao.py [JJ] [xem.png]
"""
import json
import math
import os
import sys

import numpy as np
from PIL import Image

GOC = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
HOAT = os.path.join(GOC, 'gen_ai/ket_qua/tho/nu_song_dao/dl/Idle/animations/J1_song_len_moi/north')
RA = os.path.join(GOC, 'gen_ai/ket_qua/tho/vfx/song_chem_north/game')
W, H = 140, 132
TRUC = 69.5                  # trục giữa người (toạ độ khung 140x132)
TAM = (86.0, 62.0)           # tâm cung chém bên phải (vai phải)
# bán kính đường mũi đao theo góc (độ, chiều toán học; ảnh y hướng xuống)
BK = [(100, 52), (40, 42), (-23, 38), (-62, 46), (-75, 47)]
# mỗi khung: (góc đuôi, góc đầu, độ dày tối đa, độ đậm)
KHUNG = {5: (100, 40, 3.5, 0.9), 6: (78, -23, 6.5, 1.0), 7: (38, -62, 8.0, 1.0),
         8: (-12, -66, 4.5, 0.75)}
AX = BY = 1.0               # J: cung tròn (bán kính theo BK); JJ: bầu dục bán trục AX x BY, BK = hệ số
DON = {
    'JJ': dict(HOAT=os.path.join(GOC, 'gen_ai/ket_qua/tho/nu_song_dao/dl/Idle/animations/J2_song_len_moi/north'),
               RA=os.path.join(GOC, 'gen_ai/ket_qua/tho/vfx/song_quet_north/game'),
               TAM=(80.0, 62.0), AX=43.0, BY=26.0, BK=[(180, 1.0), (-180, 1.0)],   # tâm = vai phải
               # quét 1 (khung 3-5), quét 2 rộng + thấp hơn (khung 7-9); góc: 90 = mũi chĩa ra trước, 0 = ngang ra ngoài
               KHUNG={4: (92, 2, 5.0, 1.0), 5: (40, -38, 3.0, 0.7),
                      8: (95, -4, 7.0, 1.0), 9: (45, -42, 4.0, 0.75), 10: (-10, -46, 1.8, 0.45)},
               TAM2={8: (80.0, 66.0), 9: (80.0, 66.0), 10: (80.0, 66.0)},
               TEN='Tho song dao J2 len - hai vet quet', TIA=(8, 9)),
}
TAM2 = {}
TIA = (7, 8)
TEN = 'Tho song dao J1 len - hai vet chem'
MAU = [(255, 252, 238), (255, 232, 150), (236, 182, 76), (176, 112, 42)]


def bk(g):
    for (g0, r0), (g1, r1) in zip(BK, BK[1:]):
        if g1 <= g <= g0:
            t = (g0 - g) / (g0 - g1)
            return r0 + (r1 - r0) * t
    return BK[0][1] if g > BK[0][0] else BK[-1][1]


def mot_ben(k):
    duoi, dau, day, dam = KHUNG[k]
    tam = TAM2.get(k, TAM)
    a = np.zeros((H, W, 4), np.uint8)
    for y in range(H):
        for x in range(W):
            dx, dy = (x + 0.5 - tam[0]) / AX, -(y + 0.5 - tam[1]) / BY
            g = math.degrees(math.atan2(dy, dx))
            if not (dau <= g <= duoi):
                continue
            t = (duoi - g) / max(duoi - dau, 1e-6)          # 0 đuôi -> 1 đầu
            sc = math.hypot(AX * math.cos(math.radians(g)), BY * math.sin(math.radians(g)))  # px / đơn vị
            r = math.hypot(dx, dy) * sc
            R = bk(g) * sc + 2.0
            d = day * (t ** 0.8) * (1 - max(t - 0.9, 0) * 6) # nhọn hai đầu, dày gần đầu
            if d < 0.6:
                continue
            u = (R - r) / d                                  # 0 mép ngoài -> 1 mép trong
            if not (0 <= u <= 1):
                continue
            # chấm thưa ở phần đuôi cho mềm (Bayer)
            by = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]][y % 4][x % 4] / 16
            if t < 0.35 and by > t / 0.35 * dam:
                continue
            c = 0 if u < 0.3 else (1 if u < 0.6 else (2 if u < 0.85 else 3))
            if dam < 0.8:
                c = min(c + 1, 3)
            a[y, x] = MAU[c] + (255,)
    # tia lửa nhỏ ở mũi đao lúc trúng / sau trúng
    if k in TIA:
        rng = np.random.default_rng(k)
        for _ in range(6 if k == TIA[0] else 4):
            g = math.radians(dau + rng.uniform(-6, 14))
            sc = math.hypot(AX * math.cos(g), BY * math.sin(g))
            r = bk(math.degrees(g)) + rng.uniform(3, 9) / sc
            x, y = int(tam[0] + AX * r * math.cos(g)), int(tam[1] - BY * r * math.sin(g))
            if 0 <= x < W and 0 <= y < H:
                a[y, x] = MAU[1 if k == TIA[0] else 2] + (255,)
    return a


def khung(k):
    a = mot_ben(k)
    b = a[:, ::-1].copy()                 # bên trái: lật qua trục người
    sh = int(round(2 * TRUC - (W - 1)))   # lật quanh TRUC thay vì giữa khung
    b = np.roll(b, sh, axis=1)
    m = b[..., 3] > 0
    a[m] = b[m]
    return a


def main(xem=None):
    os.makedirs(RA, exist_ok=True)
    ks = list(range(min(KHUNG), max(KHUNG) + 1))   # dải liền: khung không có vệt để trống (khớp đúng số khung)
    hop = None
    for f in sorted(os.listdir(HOAT)):
        bb = Image.open(os.path.join(HOAT, f)).getchannel('A').getbbox()
        if bb:
            hop = bb if hop is None else (min(hop[0], bb[0]), min(hop[1], bb[1]), max(hop[2], bb[2]), max(hop[3], bb[3]))
    neo_x, neo_y = (hop[0] + hop[2] - 1) / 2, hop[3] - 1   # "chân" kiểu PixelLab: đáy-giữa cả dải khung
    cot = len(ks)
    S = Image.new('RGBA', (W * cot, H))
    fr = [khung(k) if k in KHUNG else np.zeros((H, W, 4), np.uint8) for k in ks]
    for i, a in enumerate(fr):
        S.paste(Image.fromarray(a), (i * W, 0))
    for ten in ('behind', 'whole'):
        S.save(os.path.join(RA, ten + '.png'))
    clip = lambda ten: {"name": ten, "depth": "back" if ten == 'behind' else "both", "loop": False,
                        "start_frame": ks[0], "frames": cot, "frame": {"w": W, "h": H},
                        "sheets": [{"file": ten + ".png", "first_frame": 0, "frames": cot, "columns": cot, "rows": 1}],
                        "offset": {"x": int(round(-neo_x)), "y": int(round(-neo_y))}}
    M = {"app": "tools/vet_j_sau_song_dao.py", "name": TEN, "fps": 16,
         "frames": ks[-1] + 1, "loop": False, "anchor": {"kind": "feet"}, "clips": [clip('behind'), clip('whole')]}
    json.dump(M, open(os.path.join(RA, 'manifest.json'), 'w'), indent=1)
    if xem:
        o = Image.new('RGBA', (W * 13, H), (60, 72, 60, 255))
        for k in range(13):
            nen = Image.open(os.path.join(HOAT, 'frame_%03d.png' % k)).convert('RGBA')
            c = Image.new('RGBA', (W, H))
            if k in KHUNG:
                v = Image.fromarray(fr[ks.index(k)])
                an = np.array(v)
                an[np.array(nen)[..., 3] > 0, 3] = 0       # lớp sau: bị người che
                c.alpha_composite(Image.fromarray(an))
            c.alpha_composite(nen)
            o.alpha_composite(c, (k * W, 0))
        o.resize((o.width * 2, o.height * 2), Image.NEAREST).save(xem)


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] in DON:
        globals().update(DON[sys.argv.pop(1)])
    main(sys.argv[1] if len(sys.argv) > 1 else None)
