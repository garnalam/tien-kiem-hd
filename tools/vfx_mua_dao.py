"""Hiệu ứng chiêu 2 đao nam Múa Hoa Đao (20/12). gen_ai/ket_qua/hoa/mua_dao/. Dải lửa thẳng, lúc dựng uốn theo đường mũi đao (gif_chieu_dao_nam.py).
   python tools/vfx_mua_dao.py khung [ten,...] [seed,...]   |   dong ten:anh.png[:cuoi.png] ..."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vfx_hai_trieu as v; from concurrent.futures import ThreadPoolExecutor
ai = v.ai; v.K = K = 'gen_ai/ket_qua/hoa/mua_dao/'; os.makedirs(K, exist_ok=True)
Y = ' Exquisite highly detailed pixel art game effect sprite, rich deep red, orange, gold and white-hot colors, crisp pixels, transparent background, nothing else: no character. The whole shape floats in the middle of the picture with empty space on every side and never touches the picture border.'
DAO = 'One single guandao polearm lying perfectly horizontal, perfectly straight pole, butt end at the far left, big blade at the far right: long dark red lacquered pole, gold dragon-head collar with a red tassel, one very large broad curved blade with a chipped jagged notch on its back edge, the sharp convex cutting edge facing down, '
T = {'dai': (256, 56, 1, 'One long slender silk-like ribbon of fire lying perfectly horizontal, perfectly straight: the right end is the bright head, a clean razor-sharp white-hot band, then golden, orange and finally dark red toward the left, gradually getting thinner until it ends in a needle point and a few embers at the far left. Smooth upper edge, small elegant flame wisps only along the lower edge.'),
     'tan': (232, 144, 1, 'A wide flat ring of glowing embers and thin broken fire ribbons swirling outward around a large empty center, seen at a low angle as a wide ellipse, like a fire ribbon dance that has just burst apart, hundreds of fine orange and gold sparks, elegant, airy.'),
     'nhat': (144, 96, 4, 'Two crossed extremely thin razor-sharp sword cut lines of white-hot light with deep orange edges hanging in the air, long needle-pointed ends, a tiny star flash where they cross, fine sparks.'),
     'chan': (160, 72, 1, 'A thin low ring of dust and orange embers kicked up from the ground around a planted foot, seen at a low angle as a flat ellipse with an empty center, light and airy.')}
v.DONG = {'dai': (8, 'The straight ribbon of fire stays in exactly the same place, same length and thickness; only its small flame wisps and inner glow flow from the right end toward the left, seamless loop.'),
          'tan': (10, 'The ring of embers and ribbon fragments swirls and spreads outward, fades, sparks drift up and vanish completely.'),
          'nhat': (8, 'The two cuts flash bright, get thinner, break into tiny sparks and vanish completely.'),
          'chan': (8, 'The ring of dust and embers spreads outward, thins out and vanishes completely.')}


def mot(a):
    t, s = a; w, h, n, d = T[t]; q = dict(description=d + Y, width=w, height=h, no_background=True, seed=s)
    if False: q['reference_images'] = [{'url': REF, 'usage': 'the exact guandao weapon design: blade shape, gold collar, tassel, pole, pixel size and style'}]
    r = ai.mcp('create_image_pro', q); m = re.search(r'job_id"?\W+([0-9a-f-]{36})', r)
    if not m: print(t, r[:300]); return
    ai.cho_xong(m.group(1), f'{K}p_{t}_{s}_' + '{}.png', n); print(t, s, flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'khung':
        REF = ai.tai_len('gen_ai/don_moi/hoa_dai_dao/goc_south.png')
        ts = sys.argv[2].split(',') if len(sys.argv) > 2 else list(T); bs = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else None
        with ThreadPoolExecutor(10) as ex: list(ex.map(mot, [(t, s) for t in ts for s in (bs or ((1, 2, 3) if T[t][2] == 1 else (1,)))]))
    else:
        with ThreadPoolExecutor(6) as ex: list(ex.map(lambda a: v.dong(*a.split(':')), sys.argv[2:]))
