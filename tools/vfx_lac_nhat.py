"""Hiệu ứng chiêu 5 đao nữ Lạc Nhật (21/12). gen_ai/ket_qua/hoa/lac_nhat/. Cảnh hoàng hôn trên biển (canh, không có mặt trời), mặt trời rời để rơi xuống biển, vệt nắng trên nước, lau sậy, lá phong, vệt chém bùng lửa.
   python tools/vfx_lac_nhat.py khung [ten,...] [seed,...]   |   dong ten:anh.png[:cuoi.png] ..."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vfx_hai_trieu as v; from concurrent.futures import ThreadPoolExecutor
ai = v.ai; v.K = K = 'gen_ai/ket_qua/hoa/lac_nhat/'; os.makedirs(K, exist_ok=True)
G = ' Exquisite highly detailed pixel art, crisp pixels, masterful color harmony like a Japanese woodblock print mixed with an East Asian ink painting.'
Y = G + ' Transparent background, nothing else: no person, no text, no frame. The whole shape floats in the middle with at least 10 pixels of empty space on every side and never touches the picture border.'
_C = 'A breathtaking wide scenic background at the last minute of sunset over a perfectly calm endless shallow sea like a mirror. The horizon is one straight horizontal line across the whole width, at 42 percent of the height from the top. '
_C2 = ' There is NO sun, no moon, no person, no boat, no building, no text. The middle of the picture is simple and open.'
T = {'canh': (688, 384, False, 1, _C + 'Upper part: a glowing sky, deep crimson and violet at the top melting into scarlet, orange and pale gold at the horizon, long thin layered streaks of cloud lit from below with gold edges, tiny far mountain silhouettes at the left and right ends of the horizon. Lower part: the still water mirrors the sky, gold near the horizon, then orange, crimson and dark plum toward the bottom, fine thin horizontal ripple lines.' + _C2 + G),
     'troi': (300, 300, True, 1, 'One enormous perfectly round setting sun disc filling almost the whole picture, smooth vertical gradient from deep scarlet at the top to molten gold at the bottom, thin bright golden rim, clean, no rays, no clouds, no streaks.' + G + ' Transparent background, nothing else, at least 8 pixels of empty space on every side.'),
     'troiden': (300, 300, False, 1, 'One enormous perfectly round setting sun disc exactly in the center on a plain flat pure black background, the disc is 270 pixels wide, smooth solid vertical gradient from deep scarlet at the top through bright orange to molten gold at the bottom, completely filled, thin bright golden rim, clean, no rays, no clouds.' + G),      # nền đen, cắt tròn lúc dựng
     'nang': (176, 192, True, 1, 'The shining path of sunlight reflected on calm water seen from the front: a tall column made of many separate short thin horizontal dashes of white-gold, gold and orange light, dense and narrow at the top, wider and more broken toward the bottom, lots of empty gaps between the dashes.' + Y),
     'lau': (256, 176, True, 1, 'A dense cluster of tall reeds and silver grass plumes growing up from the bottom, pure dark plum black silhouettes with thin glowing orange gold light on their right edges, stems of different heights bending gently to the right, feathery plumes, elegant, airy at the top.' + Y),
     'la': (48, 48, True, 25, 'One single autumn maple leaf seen at a slight angle, glowing crimson and orange with golden veins, crisp.' + Y),
     'vet': (384, 160, True, 1, 'One perfectly straight long horizontal blade cut of light across the whole width that has just burst into fire: a razor thin white-gold line from left to right, tall elegant silky flames rising above it and shorter ones falling below it, golden near the line, then orange, crimson, dark red torn tips, both ends thinning out to needle points.' + Y),
     'loe': (112, 112, True, 4, 'A long thin four pointed star glint of white-gold light, horizontal rays much longer than the vertical ones, tiny, elegant, small warm orange halo.' + Y)}
v.DONG = {'nang': (10, 'The golden dashes of light shimmer and slide gently left and right on the water, twinkling, seamless loop.'),
          'lau': (10, 'The reeds sway slowly and softly in the wind, rooted at the bottom, seamless loop.'),
          'vet': (10, 'The flames surge up high from the straight line, then thin out into long silky wisps and rising embers and vanish completely.')}


def mot(a):
    t, s = a; w, h, nb, n, d = T[t]
    for _ in range(3):
        r = ai.mcp('create_image_pro', dict(description=d, width=w, height=h, no_background=nb, seed=s)); m = re.search(r'job_id"?\W+([0-9a-f-]{36})', r)
        if not m: print(t, r[:200]); continue
        ai.cho_xong(m.group(1), f'{K}p_{t}_{s}_' + '{}.png', n); print(t, s, flush=True); return


if __name__ == '__main__':
    if sys.argv[1] == 'khung':
        ts = sys.argv[2].split(',') if len(sys.argv) > 2 else list(T); bs = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else None
        with ThreadPoolExecutor(13) as ex: list(ex.map(mot, [(t, s) for t in ts for s in (bs or ((1, 2, 3) if t == 'canh' else (1,) if T[t][3] > 1 else (1, 2)))]))
    else:
        with ThreadPoolExecutor(10) as ex: list(ex.map(lambda a: v.dong(*a.split(':')), sys.argv[2:]))
