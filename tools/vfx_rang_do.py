"""Hiệu ứng chiêu 4 đao nữ Ráng Đỏ (21/12). gen_ai/ket_qua/hoa/rang_do/. Mặt trời, mây xa, mây gần là lớp rời để trôi khác nhịp nhau và để xẻ đôi mặt trời (tools/gif_chieu_dao_nu.py: rang_do).
   python tools/vfx_rang_do.py khung [ten,...] [seed,...]   |   dong ten:anh.png[:cuoi.png] ..."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vfx_hai_trieu as v; from concurrent.futures import ThreadPoolExecutor
ai = v.ai; v.K = K = 'gen_ai/ket_qua/hoa/rang_do/'; os.makedirs(K, exist_ok=True)
Y = ' Exquisite highly detailed pixel art game effect sprite in the style of an East Asian sunset painting, colors: white-gold, gold, orange, crimson, rose, deep violet, crisp pixels, high contrast, transparent background, nothing else: no person, no weapon, no landscape, no text, no frame. The whole shape floats in the middle of the picture with at least 12 pixels of empty space on every side and never touches the picture border.'
_MAY = 'long flowing layered sunset clouds drawn in elegant curling East Asian cloud scrolls with thin golden outlines, '
T = {'troi': (128, 128, 2, 'A perfectly round large setting sun disc, deep crimson at the top melting to glowing orange gold at the bottom, with a few very thin horizontal streaks, a thin bright white-gold rim, no rays, no clouds.'),
     'troil': (192, 192, 1, 'A perfectly round huge setting sun disc filling most of the picture, deep crimson at the top melting through scarlet to glowing orange gold at the bottom, a few thin horizontal streaks of cloud across its lower half, a thin bright gold rim, no rays, no clouds outside.'),
     'mayxa': (256, 112, 1, 'A wide band of ' + _MAY + 'rose, violet and deep crimson, low and wide like a calm sea of clouds, thinning out to fine wisps at the left and right ends, irregular upper and lower edges.'),
     'maygan': (256, 112, 1, 'A wide band of ' + _MAY + 'bright gold, orange and crimson, big round curls in the middle, lower at both ends, thinning out to fine curling wisps at the left and right ends, irregular edges.'),
     'luoi': (224, 144, 1, 'A huge flying sword wave moving to the right: the front on the right side is one tall clean crescent blade of white-gold light, razor sharp, round side facing right, its two tips curving back to the left; behind it streams a body of curling sunset clouds, gold then crimson then rose then violet, torn into long thin wisps pointing to the left. Fast and elegant.'),
     'luoi_d': (160, 176, 1, 'A huge flying sword wave moving straight down toward the viewer: the front at the bottom is one wide clean crescent blade of white-gold light, razor sharp, round side facing down, its two tips curving up; above it streams a body of curling sunset clouds, gold then crimson then rose then violet, torn into long thin wisps pointing up. Fast and elegant.'),
     'cuon': (176, 176, 1, 'A spiral whirl of sunset clouds being drawn inward to one bright white-gold point in the center: several long thin curling cloud arms of gold, crimson, rose and violet winding around the empty space toward the center, airy with large gaps between the arms.'),
     'xe': (224, 176, 1, 'A burst of sunset clouds cut open: one long sharp diagonal white-gold cut from lower left to upper right, curling crimson, rose, orange and violet clouds torn open to both sides of the cut, golden sparks, irregular wispy edges.'),
     'no': (112, 112, 2, 'A small sharp impact burst: a bright white-gold star flash in the center, short curls of crimson and rose sunset cloud bursting outward from it, few golden sparks.'),
     'manh': (160, 160, 1, 'About ten separate small curls of sunset cloud of different sizes floating far apart from each other, gold, crimson, rose and violet, thin golden outlines, lots of empty space between them.'),
     'dai': (240, 64, 1, 'One perfectly straight horizontal strip from left to right like a piece of silk: its straight upper edge is a razor thin white-gold line of light, below it smooth fine horizontal streaks of gold, crimson, rose and deep violet, the lower edge torn into fine wisps.')}
v.DONG = {'mayxa': (10, 'The sea of clouds stays in the same place, its scrolls roll very slowly and softly, seamless loop.'),
          'maygan': (10, 'The clouds stay in the same place, their curls roll slowly and softly, thin wisps wave, seamless loop.'),
          'luoi': (10, 'The crescent blade stays fixed at the right, the clouds behind it stream fast to the left like silk in strong wind, curls unrolling, seamless loop.'),
          'luoi_d': (10, 'The crescent blade stays fixed at the bottom, the clouds above it stream fast upward like silk in strong wind, curls unrolling, seamless loop.'),
          'cuon': (12, 'The cloud arms rotate quickly and are sucked into the bright center, continuous inward spiral, seamless loop.'),
          'xe': (10, 'The bright cut opens wider, the clouds are pushed apart to both sides, unroll into thin wisps and golden sparks, then vanish completely.'),
          'no': (8, 'The flash bursts outward, the small cloud curls unroll, drift apart and vanish completely.')}


def mot(a):
    t, s = a; w, h, n, d = T[t]
    for _ in range(3):
        r = ai.mcp('create_image_pro', dict(description=d + Y, width=w, height=h, no_background=True, seed=s)); m = re.search(r'job_id"?\W+([0-9a-f-]{36})', r)
        if not m: print(t, r[:200]); continue
        ai.cho_xong(m.group(1), f'{K}p_{t}_{s}_' + '{}.png', n); print(t, s, flush=True); return


if __name__ == '__main__':
    if sys.argv[1] == 'khung':
        ts = sys.argv[2].split(',') if len(sys.argv) > 2 else list(T); bs = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else None
        with ThreadPoolExecutor(13) as ex: list(ex.map(mot, [(t, s) for t in ts for s in (bs or (1, 2))]))
    else:
        with ThreadPoolExecutor(10) as ex: list(ex.map(lambda a: v.dong(*a.split(':')), sys.argv[2:]))
