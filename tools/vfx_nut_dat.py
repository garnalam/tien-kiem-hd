"""Lửa nứt đất JJJ Hỏa đại đao nam: mồi là ngọn lửa PixelLab vẽ trong jjj_bo lan6 (hướng lên, khung 10), cho bùng ra rồi tắt bằng pixminimax."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image
from scipy import ndimage as nd
import vfx_thuy_jjj as v
v.O = O = 'gen_ai/ket_qua/hoa/nut_dat/'
CW, CH, TX, TY = 208, 176, 104, 132      # ô và tâm nứt trên mặt đất


def moi():
    a = np.array(Image.open('gen_ai/don_moi/hoa_dai_dao/jjj_bo/lan6/north/10.png').convert('RGBA')); lb, n = nd.label(a[..., 3] > 0, np.ones((3, 3)))
    s = (slice(61, 90), slice(91, 104)); j = np.bincount(lb[s].ravel())[1:].argmax() + 1; a[lb != j] = 0
    f = Image.fromarray(a[s]); W = Image.new('RGBA', (CW, CH)); W.paste(f, (TX - f.width // 2, TY - f.height), f); W.save(O + 'moi.png'); print(W.getbbox())


C = 'orange and yellow pixel fire with deep red tips'
BO = {'a': 'The small flame strikes the ground and the earth splits: five thin crooked glowing cracks race outward along the floor in a wide flat star, and slim uneven tongues of fire leap out of the cracks one after another from the center to the ends; then the flames shrink, break into sparks, the cracks dim from orange to dark red and everything is gone, empty picture',
      'b': 'The little fire bursts: ragged slender flames shoot up and fan outward to the left and right from one point, jagged lines of burning lava spread flat over the ground underneath, sparks fly; flames get thin and short, the lines burn out and vanish completely until nothing remains',
      # bản được chọn: khung đầu là a/10 (vết nứt đã có sẵn, màu cam)
      'e': 'A sudden burst: one tall ragged pillar of flame roars up from the middle of the star cracks and splits into curling tongues falling to all sides, while small flames run along the crooked cracks to their ends; the fire shrinks back into the cracks, embers float up, cracks darken and disappear',
      'c': 'A wave of low fire runs outward from the flame in every direction along zigzag cracks on the floor, tips curling, tallest in the middle; it burns out from the middle to the edges, leaving only a few embers and then nothing'}


def tam():
    """chien_dau/hoa_dai_dao_nut.png: 6x3 ô 208x176, tâm (104, 122), 17 khung: 0-2 cột lửa phụt lên, 3-9 xòe ra rồi rơi xuống dọc vết nứt, 10-16 tắt. Nguyên bản e."""
    W = Image.new('RGBA', (6 * CW, 3 * CH))
    for i, k in enumerate((1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 16, 18, 19)): W.paste(Image.open(f'{O}e/{k:02d}.png').convert('RGBA'), (i % 6 * CW, i // 6 * CH))
    W.save('chien_dau/hoa_dai_dao_nut.png')


if __name__ == '__main__' and sys.argv[1:] == ['tam']: tam()
elif __name__ == '__main__':
    moi(); J = {}
    for k in sys.argv[1:] or ('a', 'b', 'c'):
        J[k] = v.gui('a/10.png' if k == 'e' else 'moi.png', None, 20, BO[k] + '. No rocks, no smoke, no floor drawn.', C, view='low top-down')
    json.dump(J, open(O + 'viec.json', 'w'), indent=1)
    for k, j in J.items(): v.lay(j, k, 20)
