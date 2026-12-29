"""Hiệu ứng chiêu 2 quạt nữ Vũ Y Nước (20/12). gen_ai/ket_qua/thuy/vu_y/. Nước quấn người do AI vẽ ngay trong khung nhân vật (dáng dangW), ở đây chỉ có: bung (lúc áo hiện), luoi (lưỡi nước quạt), truot (vệt lướt).
   python tools/vfx_vu_y.py khung [ten,...] [seed,...]   |   dong ten:anh.png[:cuoi.png] ..."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vfx_hai_trieu as v; from concurrent.futures import ThreadPoolExecutor
ai = v.ai; v.K = K = 'gen_ai/ket_qua/thuy/vu_y/'; os.makedirs(K, exist_ok=True)
Y = ' Elegant detailed pixel art game effect sprite, clear translucent azure water with bright white-cyan edges, transparent background, nothing else: no character, no object, whole shape inside the picture with empty margin.'
T = {'bung': (176, 128, 1, 'A graceful burst of light and water opening outward from an empty center: one thin glowing ring seen at an angle with many slender water wisps and round droplets flying outward and upward.'),
     'luoi': (112, 128, 4, 'A wide sharp slash of water flying to the right, shaped like the rim of a round hand fan: one tall thin arc bulging to the right made of several fine parallel water strands that join at both pointed ends, small droplets trailing to the left.'),
     'truot': (144, 56, 4, 'A light wake left on the ground by someone gliding fast to the right: two thin long curved ripple lines opening to the left in a narrow V, seen at an angle, small droplets jumping along them, empty in the middle.')}
# chưởng uy lực (user 20/12: bay xa, nhanh, nặng đô)
M = ' Extremely powerful and fast, high contrast: blinding white core, saturated azure body, deep blue edges.'
T.update({'chuong': (224, 112, 1, 'A massive sharp crescent blade of compressed water shot to the right at extreme speed: tall thick crescent with a razor white leading edge at the right side, behind it many long straight tapered water streaks torn backward to the left like a comet tail.' + M),
          'chuong_to': (232, 168, 1, 'A gigantic overwhelming water slash wave rushing to the right at extreme speed: one colossal thick crescent blade filling the full height at the right side with razor white leading edge, inside it layered surging water, behind it long violent straight water streaks and shards torn backward to the left.' + M),
          'no': (168, 144, 4, 'A violent heavy impact explosion: blinding white star flash in the center, long sharp water spikes and shards bursting outward in all directions, one thin broken shock ring.' + M),
          'tu': (112, 112, 4, 'Energy being compressed into one point: a small blinding white-cyan orb in the center, thin sharp curved water streaks being sucked inward from all around.' + M),
          'xe': (232, 64, 1, 'A long straight violent furrow of water torn open along the ground from left to right, seen at a low angle: two low walls of sharp water spray bursting up on both sides of a glowing white line, spray higher at the right end.' + M)})
v.DONG = {'bung': (12, 'The ring and wisps of water fly outward and upward quickly, break into droplets and light sparkles, then fade away completely.'),
          'luoi': (8, 'The water slash keeps exactly the same shape, size and place; only the water strands flow along the arc and droplets stream off to the left, seamless loop.'),
          'chuong': (8, 'The blade keeps exactly the same shape, size and place, flickering with power; the streaks behind it rush violently to the left, seamless loop.'),
          'chuong_to': (8, 'The giant blade keeps exactly the same shape, size and place; water surges inside it and the streaks behind rush violently to the left, seamless loop.'),
          'no': (12, 'The flash bursts outward violently at once, spikes and shards fly far out, then break into droplets and vanish completely.'),
          'tu': (8, 'Streaks spiral quickly inward into the orb, the orb grows brighter and smaller.'),
          'xe': (12, 'The water walls burst up sharply, then quickly collapse into droplets and vanish completely.'),
          'truot': (8, 'The wake keeps the same place and shape; ripples flow to the left along the two lines and small droplets jump, seamless loop.')}


def mot(a):
    t, s = a; w, h, n, d = T[t]; r = ai.mcp('create_image_pro', dict(description=d + Y, width=w, height=h, no_background=True, seed=s)); m = re.search(r'job_id"?\W+([0-9a-f-]{36})', r)
    if not m: print(t, r[:300]); return
    ai.cho_xong(m.group(1), f'{K}p_{t}_{s}_' + '{}.png', n); print(t, s, flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'khung':
        ts = sys.argv[2].split(',') if len(sys.argv) > 2 else list(T); bs = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else None
        with ThreadPoolExecutor(6) as ex: list(ex.map(mot, [(t, s) for t in ts for s in (bs or ((1, 2, 3) if T[t][2] == 1 else (1,)))]))
    else:
        with ThreadPoolExecutor(6) as ex: list(ex.map(lambda a: v.dong(*a.split(':')), sys.argv[2:]))
