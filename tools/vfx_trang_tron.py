"""Hiệu ứng chiêu 1 trượng nữ "Trăng Tròn Dần" (gen_ai/ket_qua/thuy/trang_tron/). Không tự vẽ: khung bằng create_image_pixen, chuyển động bằng animate_image.
Trăng non, nửa vầng, trăng tròn cùng cỡ 192x192 và cùng tâm để animate_image nối từ hình này sang hình kia (trăng lớn dần).
   python tools/vfx_trang_tron.py khung [ten,...]          -> <ten>_<seed>.png (2 bản mỗi hình)
   python tools/vfx_trang_tron.py dong ten:anh[:cuoi] ...  -> <ten>/NN.png"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vfx_hai_trieu as v
from concurrent.futures import ThreadPoolExecutor
v.K = K = 'gen_ai/ket_qua/thuy/trang_tron/'; os.makedirs(K, exist_ok=True)
v.Y = ' Beautiful detailed pixel art game spell effect, layered, made entirely of clear glowing blue, cyan and white water with foam and pale silver moonlight glow, no rock, no stone, no craters, transparent background, nothing else.'
_C = ' Centered in the picture, the same size as a full round moon that fills most of the picture.'
v.KHUNG = {
    'non': (192, 192, 'A thin new crescent moon made of flowing glowing water, the thin bright curve on the right side of a round moon shape, the rest of the round moon empty and invisible, tiny droplets around it.' + _C),
    'nua': (192, 192, 'A half moon made of swirling glowing water, the right half of a round moon filled with swirling water, the left half empty and invisible, bright foamy edge, droplets around it.' + _C),
    'tron': (192, 192, 'A big full moon that is a sphere of swirling glowing water, spiral currents of water and foam inside it, a bright silver moonlight rim, droplets and small water rings orbiting around it.' + _C),
    'vo': (256, 192, 'A round full moon of water exploding outward from the center into many sharp thin crescent shaped water blades flying in all directions, spray, foam and sparkles.'),
    'gom': (192, 192, 'Many thin streams of glowing water spiraling inward from all sides toward one bright point in the center, like a small whirlpool in the air, droplets being pulled in.'),
    'luoi': (64, 64, 'One single small sharp crescent moon blade made of glowing water, thin and bright, with a short spray trail.'),
    'trung': (128, 96, 'A water splash impact on the ground, foam and droplets bursting upward and outward, a small crescent shaped spray.'),
}
v.DONG = {
    'non_nua': (12, 'The thin crescent moon of water slowly fills in and grows wider until it becomes a half moon, water flowing and swirling into it.'),
    'nua_tron': (12, 'The half moon of water fills in and grows until it becomes a full round moon of swirling water, water flowing in and shimmering.'),
    'tron': (12, 'The full moon of water stays in the same place and size, the water inside it swirls and spins, its silver rim shimmers, droplets orbit around it, seamless loop.'),
    'vo': (10, 'The water moon bursts: the crescent blades fly outward fast, spray spreads, then everything thins out and fades away.'),
    'gom': (12, 'The streams of water spiral inward faster and faster toward the center point, droplets being pulled in, seamless loop.'),
    'trung': (10, 'The water splash bursts up and out, droplets fly, then it falls and fades away.'),
}

if __name__ == '__main__':
    if sys.argv[1] == 'khung':
        ts = sys.argv[2].split(',') if len(sys.argv) > 2 else list(v.KHUNG)
        with ThreadPoolExecutor(14) as ex: list(ex.map(lambda a: v.khung(*a), [(t, s) for t in ts for s in (51, 52)]))
    else:
        with ThreadPoolExecutor(8) as ex: list(ex.map(lambda a: v.dong(*a.split(':')), sys.argv[2:]))
