"""Hiệu ứng chiêu 3 MỚI phi tiêu nam Hỏa Độn (21/12). gen_ai/ket_qua/hoa/hoa_don/. Không tự vẽ: khung create_image_pro, chuyển động animate_image (vfx_hai_trieu.dong).
   python tools/vfx_hoa_don.py khung [ten,...] [seed,...]   |   dong ten:anh.png[:cuoi.png] ...
sang: lửa tụ ở tay khi kết ấn, phun: luồng lửa thổi ra, cau: cầu lửa lớn lăn qua bầy, duoi: đuôi lửa sau phi tiêu bén lửa, no: lửa bùng khi cầu lửa / tiêu trúng."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vfx_hai_trieu as v; from concurrent.futures import ThreadPoolExecutor
ai = v.ai; v.K = K = 'gen_ai/ket_qua/hoa/hoa_don/'; os.makedirs(K, exist_ok=True)
Y = (' Exquisite highly detailed pixel art game effect sprite, colors of red-hot iron and fire on dark shadow: white-gold, golden yellow, orange, scarlet, deep crimson, black, crisp pixels, '
     'high contrast, transparent background, nothing else: no person, no weapon, no shuriken, no text. The whole shape floats in the middle with empty margin around it.')
T = {'sang': (96, 96, 1, 'A small bright flash of fire energy gathering between two hands: a tight glowing orange-gold spark ball with thin curling flame wisps and a few sparks flying out, radiant.'),
     'phun': (176, 96, 1, 'A jet of fire blown out sideways from the left edge toward the right: a narrow cone of roaring flame widening to the right, white-gold core, orange and scarlet edges, flowing like breath, pointing right.'),
     'cau': (176, 176, 1, 'A huge majestic churning ball of fire: a perfect sphere of swirling roaring flames, white-gold blazing core, layers of golden and orange flame curling around it like a vortex, scarlet and crimson outer tongues, a few sparks, powerful and beautiful.'),
     'duoi': (128, 48, 1, 'A slim comet tail of fire pointing left: a sharp bright white-gold head at the right end trailing into a long thin flowing streak of orange and scarlet flame fading out to the left, horizontal.'),
     'no': (144, 144, 1, 'A burst of fire flaring up as a blazing ball hits: a bright flower-like bloom of orange and golden flame tongues bursting outward from a white-gold center, with sparks and a little dark smoke at the edges.')}
v.DONG = {'sang': (8, 'The fire spark gathers, pulses brighter and flickers, seamless loop.'),
          'phun': (8, 'The fire jet roars and flows forward to the right, flickering, seamless loop.'),
          'cau': (10, 'The ball of fire churns and swirls powerfully, flames rolling around it, seamless loop.'),
          'duoi': (8, 'The fire tail flickers and streams, seamless loop.'),
          'no': (10, 'The fire bursts outward fast, flares, then burns out into sparks and thin smoke that vanish completely.')}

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
