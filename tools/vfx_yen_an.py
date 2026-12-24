"""Hiệu ứng chiêu 2 MỚI phi tiêu nam Yên Ẩn (21/12). gen_ai/ket_qua/hoa/yen_an/. Không tự vẽ: khung create_image_pro, chuyển động animate_image (vfx_hai_trieu.dong).
   python tools/vfx_yen_an.py khung [ten,...] [seed,...]   |   dong ten:anh.png[:cuoi.png] ...
khoi (không dùng: giống vụ nổ, đáy phẳng), phut: chùm khói mỗi lần chớp hiện / biến, ghép 5 chùm thành bom khói, dau (không dùng: như đồng xu), den: lửa đen đỏ bùng lúc búng tay, thu nhỏ làm dấu cháy trên lưng con bị đâm."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vfx_hai_trieu as v; from concurrent.futures import ThreadPoolExecutor
ai = v.ai; v.K = K = 'gen_ai/ket_qua/hoa/yen_an/'; os.makedirs(K, exist_ok=True)
Y = (' Exquisite highly detailed pixel art game effect sprite, colors of red-hot iron and fire on dark shadow: white-gold, golden yellow, orange, scarlet, deep crimson, black, crisp pixels, '
     'high contrast, transparent background, nothing else: no person, no weapon, no shuriken, no text. The whole shape floats in the middle with empty margin around it.')
T = {'khoi': (192, 160, 1, 'A thick burst of ninja smoke bomb smoke billowing outward from the ground in a wide low dome: dark charcoal grey and ash smoke puffs with deep crimson glow inside and a few orange embers, soft round puffy shapes, dense.'),
     'phut': (112, 112, 1, 'A small quick puff of dark ninja smoke, a round cluster of charcoal grey smoke balls with a thin crimson rim light and two or three tiny embers.'),
     'dau': (64, 64, 1, 'A small burning brand mark: a tiny flickering black and crimson flame with a glowing deep red core, like a dark fire seal stuck on a target.'),
     'den': (128, 176, 1, 'A violent burst of black fire engulfing a body from the ground up: tongues of pitch black flame with crimson and deep red edges and a few bright orange sparks, rising and twisting, dark and menacing yet elegant.')}
v.DONG = {'khoi': (10, 'The smoke bursts outward fast from the ground, billows, then thins out and dissolves completely into the air.'),
          'phut': (8, 'The smoke puff pops out fast, expands a little and dissolves completely.'),
          'dau': (8, 'The small dark flame flickers and pulses in place, seamless loop.'),
          'den': (10, 'The black fire bursts up fast from the ground, flares tall, twists, then burns out into drifting dark embers that vanish completely.')}


def mot(a):
    t, s = a; w, h, n, d = T[t]; r = ai.mcp('create_image_pro', dict(description=d + Y, width=w, height=h, no_background=True, seed=s)); m = re.search(r'job_id"?\W+([0-9a-f-]{36})', r)
    if not m: print(t, r[:300]); return
    ai.cho_xong(m.group(1), f'{K}p_{t}_{s}_' + '{}.png', n); print(t, s, flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'khung':
        ts = sys.argv[2].split(',') if len(sys.argv) > 2 else list(T); bs = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else None
        with ThreadPoolExecutor(14) as ex: list(ex.map(mot, [(t, s) for t in ts for s in (bs or (1, 2))]))
    else:
        with ThreadPoolExecutor(10) as ex: list(ex.map(lambda a: v.dong(*a.split(':')), sys.argv[2:]))
