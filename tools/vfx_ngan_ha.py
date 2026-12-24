"""Hiệu ứng chiêu 4 quạt nữ Ngân Hà Vũ (20/12, "làm cái ru ngủ đi"). gen_ai/ket_qua/thuy/ngan_ha/. Dải sao quấn người nằm ngay trong khung nhân vật (dáng ...G).
   python tools/vfx_ngan_ha.py khung [ten,...] [seed,...]   |   dong ten:anh.png[:cuoi.png] ...
   song / song_doc = sông sao nằm lại trên đất (ngang / dọc), dem = màn đêm phủ xuống bầy, bay = sao bay lên, cham = chớp sao lúc quất trúng, mo = bụi sao lơ lửng trên đầu con đang ngủ"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vfx_hai_trieu as v; from concurrent.futures import ThreadPoolExecutor
ai = v.ai; v.K = K = 'gen_ai/ket_qua/thuy/ngan_ha/'; os.makedirs(K, exist_ok=True)
Y = ' Exquisite highly detailed pixel art game effect sprite, rich glowing light, transparent background, nothing else: no character, no object. The whole shape floats in the middle of the picture with wide empty space on every side and never touches the picture border.'
L = 'deep indigo and azure starry night water with bright cyan edges, soft violet nebula haze, full of white and pale gold stars of different sizes'
T = {'bui': (144, 144, 4, 'A loose drift of dream stars: about twenty separate twinkling four-pointed white and pale gold stars, a few larger ones and many tiny ones, scattered in the air with two or three soft short wisps of translucent azure and violet mist between them, like fireflies floating up at night. Stars are far apart. No vertical lines, no beams, no trails, no ring, no swirl.'),
     'song': (256, 104, 1, f'One long river of the Milky Way lying flat on the ground, winding from the left to the right in two soft waves, seen at a low angle, made of {L}; wide in the middle, tapering to a fine point at both ends.'),
     'song_doc': (160, 232, 1, f'One long narrow river of the Milky Way lying flat on the ground, winding from the bottom up to the top in two gentle shallow waves, staying near the vertical center line, seen from above at an angle, made of {L}; wide in the middle, tapering to a fine point at both ends.'),
     'vong': (232, 144, 1, f'One very wide silky ribbon of the Milky Way sweeping in a single big open loop around an empty center, seen at a low angle like a wide flat ellipse: the front part broad, bright and flowing with elegant folds, the back part thinner, one end tapering to a fine curl, made of {L}.'),
     'dem': (232, 144, 1, f'A wide calm whirl of night sky lying flat on the ground seen at a low angle: one large flat ellipse like a slowly turning spiral galaxy made of {L}, brightest in the center, its spiral arms dissolving into soft star dust at the rim.'),
     'bay': (168, 168, 4, 'Many glowing stars rising gently upward like fireflies at night: about thirty four-pointed white and pale gold stars of different sizes with thin soft cyan and indigo light trails below them, denser at the bottom, scattered at the top.'),
     'cham': (144, 144, 4, f'A burst of starlight where a silk ribbon strikes: one large sharp four-pointed white star flash in the center, curved splash of {L}, small stars flying out.'),
     'mo': (112, 96, 4, 'A small soft crown of dream dust: a thin flat swirl of indigo and azure nebula mist with a few twinkling white and pale gold stars circling in it, seen at a low angle, gentle and quiet.')}
v.DONG = {'bui': (14, 'Every star floats gently and slowly upward on its own path, swaying and twinkling, soft mist wisps drift and dissolve, the stars get smaller one after another and fade away completely. No lines, no beams.'),
          'vong': (10, 'The ribbon flows quickly all the way around the loop like a ribbon dance, its folds and stars rushing along it, same place, same size, same open loop shape with empty center, seamless loop.'),
          'song': (8, 'The river keeps exactly the same shape, size and place; starry water flows slowly along it to the right and the stars twinkle, seamless loop.'),
          'song_doc': (8, 'The river keeps exactly the same shape, size and place; starry water flows slowly upward along it and the stars twinkle, seamless loop.'),
          'dem': (12, 'The flat galaxy keeps the same place and size and turns slowly around its center, stars twinkle, seamless loop.'),
          'bay': (12, 'All stars float slowly upward, twinkling, getting smaller, then fade away completely.'),
          'cham': (10, 'The star flash bursts at once, the splash curls outward, small stars fly away and everything vanishes completely.'),
          'mo': (8, 'The small mist swirl turns slowly around its center, stars twinkle softly, same place and size, seamless loop.')}


def mot(a):
    t, s = a; w, h, n, d = T[t]; r = ai.mcp('create_image_pro', dict(description=d + Y, width=w, height=h, no_background=True, seed=s)); m = re.search(r'job_id"?\W+([0-9a-f-]{36})', r)
    if not m: print(t, r[:300]); return
    ai.cho_xong(m.group(1), f'{K}p_{t}_{s}_' + '{}.png', n); print(t, s, flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'khung':
        ts = sys.argv[2].split(',') if len(sys.argv) > 2 else list(T); bs = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else None
        with ThreadPoolExecutor(8) as ex: list(ex.map(mot, [(t, s) for t in ts for s in (bs or ((1, 2, 3) if T[t][2] == 1 else (1,)))]))
    else:
        with ThreadPoolExecutor(6) as ex: list(ex.map(lambda a: v.dong(*a.split(':')), sys.argv[2:]))
