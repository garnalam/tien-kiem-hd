"""Đóa sen nước JJJ Thủy quạt nữ: gốc gen_ai/ket_qua/thuy/sen_nu/goc_2.png (PixelLab pixen), nở và tan bằng pixminimax khoá hai đầu."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vfx_thuy_jjj as v
from PIL import Image
v.O = O = 'gen_ai/ket_qua/thuy/sen_nu/'


def chuan():
    """Khung 192x160 cho cánh bung ra không chạm mép."""
    a = Image.open(O + 'goc_2.png').convert('RGBA'); W = Image.new('RGBA', (192, 160)); W.paste(a, (16, 28)); W.save(O + 'dinh.png')


def tam():
    """chien_dau/thuy_quat_nu_sen.png: ô 192x160, tâm vòng nước (95, 122). 0-8 nở từ giọt nước, 9-11 bung hết, 12-21 cánh đổ xuống thành gợn nước rồi tan.
    Màu đưa về cùng dải xanh với vệt nước J/JJ."""
    import glob
    import numpy as np
    L = lambda k: [Image.open(p).convert('RGBA') for p in sorted(glob.glob(O + k + '/*.png'))]
    b, n = L('bup1'), L('no1'); F = [b[i] for i in (14, 13, 12, 11, 9, 7, 6, 5, 3)] + [b[1], b[0], n[1], n[2], n[3], n[4], n[5], n[6], n[7], n[9], n[10], n[11], n[12]]
    X = [0, 60, 110, 160, 205, 245]; R = np.array([(30, 44, 98), (48, 92, 168), (84, 166, 222), (124, 205, 245), (200, 234, 250), (241, 244, 247)]); W = Image.new('RGBA', (6 * 192, 4 * 160))
    for i, f in enumerate(F):
        a = np.array(f); l = a[..., :3] @ [.299, .587, .114]
        for c in range(3): a[..., c] = np.interp(l, X, R[:, c])
        W.alpha_composite(Image.fromarray(a), (i % 6 * 192, i // 6 * 160))
    W.save('chien_dau/thuy_quat_nu_sen.png'); print(len(F))


if __name__ == '__main__' and sys.argv[1:] == ['tam']: tam()
elif __name__ == '__main__':
    chuan(); import json
    W = 'blue and white splashing water'
    J = {
     'no1': v.gui('dinh.png', None, 16, 'The water lotus dissolves: its petals curl outward, tip over and melt into falling water, the foam breaks into droplets, the flower sinks into the round ripples, the ripples widen, thin out and vanish until nothing is left', 'a lotus flower made of ' + W),
     'no2': v.gui('dinh.png', None, 16, 'The lotus of water opens wider for a moment, then every petal turns to liquid and collapses downward into the pool, drops fall, rings spread and fade away completely to an empty picture', 'a lotus flower made of ' + W),
     'bup1': v.gui('dinh.png', None, 16, 'Time runs backwards: the water lotus closes, petals fold up and inward into a small tight bud, the bud shrinks down into the ripples, ripples shrink to one small drop in the middle and it disappears', 'a lotus flower made of ' + W),
     'bup2': v.gui('dinh.png', None, 16, 'The lotus flower of water closes smoothly petal by petal into a slim bud, gets smaller and smaller and sinks into the water at its base, the round ripples shrink to a tiny ring in the center', 'a lotus flower made of ' + W)}
    json.dump(J, open(O + 'viec.json', 'w'), indent=1); print(J)
    for k, j in J.items(): v.lay(j, k, 16)
