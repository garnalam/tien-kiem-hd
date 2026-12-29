"""Hiệu ứng chiêu 2 đao nữ Cờ Lửa (21/12). gen_ai/ket_qua/hoa/co_lua/. Cờ vẽ phẳng, trải ngang; lúc dựng uốn thành mặt vải 3 chiều theo đường đao (tools/gif_chieu_dao_nu.py: co_lua).
   python tools/vfx_co_lua.py khung [ten,...] [seed,...]   |   dong ten:anh.png[:cuoi.png] ..."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vfx_hai_trieu as v; from concurrent.futures import ThreadPoolExecutor
ai = v.ai; v.K = K = 'gen_ai/ket_qua/hoa/co_lua/'; os.makedirs(K, exist_ok=True)
Y = ' Exquisite highly detailed pixel art game effect sprite, colors of living fire: white-gold, golden yellow, orange, scarlet, deep crimson, crisp pixels, high contrast, transparent background, nothing else: no character, no weapon, no text. The whole shape floats in the middle of the picture with empty space on every side and never touches the picture border.'
_CO = ('A majestic swallow-tailed war banner made of living fire, shown completely flat and fully spread, straight front view: a long horizontal rectangle of fiery cloth, its left edge is a perfectly straight vertical bright white-gold hem, the right end splits into two long pointed tails that dissolve into torn flame tongues. '
       'In the middle of the cloth a magnificent golden phoenix emblem with wide open wings and long curling tail feathers, clearly readable, light gold on scarlet. Upper and lower borders: elegant golden flame-shaped trim. ')
T = {'co': (256, 160, 1, _CO + 'Rich silk-like cloth glowing from inside.'),
     'vong': (256, 128, 1, 'A wide round ring of flames on the ground, seen from a low top-down angle as a flat ellipse: one elegant unbroken circle of small dancing flames of even height, with a thin ornamental golden band of phoenix feather patterns glowing on the ground just inside the flames, the center completely empty and transparent.'),
     'song': (256, 128, 1, 'A round shockwave of fire spreading over the ground, seen from a low top-down angle as a flat ellipse ring: thin white-gold leading edge on the outside, short flame streaks trailing inward, center completely empty and transparent, airy.'),
     'quat': (128, 112, 4, 'A burst of fire where a heavy flaming cloth slaps something: white-hot center, curling flame tongues and torn glowing scraps of burning silk flying to the right, elegant, dynamic.'),
     'bung': (192, 224, 1, 'A tall magnificent eruption of fire rising straight up from the ground: narrow white-gold base, slender graceful flame tongues curling outward like phoenix tail feathers at the top, embers, elegant not bulky.'),
     'hao': (112, 144, 1, 'A soft blessing aura of fire around an invisible person: thin golden flame ribbons rising from a small ring on the ground and curling upward on both sides like an open tulip, the center column completely empty and transparent, delicate, airy, a few embers.')}
v.DONG = {'co': (12, 'The fiery cloth banner stays exactly in the same place, same flat rectangle shape, same phoenix emblem; only the fire inside the cloth flows from left to right, the golden phoenix shimmers and the torn flame tongues at the two tails on the right flicker, seamless loop.'),
          'vong': (10, 'The ring of flames stays in exactly the same place and size, only the small flames dance and flicker and the golden pattern shimmers, seamless loop.'),
          'song': (8, 'The ring stays in the same place and size, its flames flicker and slowly thin out into embers.'),
          'quat': (8, 'The burst of fire spreads to the right, flame tongues curl, the burning silk scraps fly away, everything gets thinner, breaks into embers and vanishes completely.'),
          'bung': (12, 'The fire erupts upward, its slender flame tongues curl outward at the top, then it gets thinner from the bottom up, breaks into embers and vanishes completely.'),
          'hao': (10, 'The thin golden flame ribbons keep rising and curling gently upward around the empty center, seamless loop.')}


def mot(a):
    t, s = a; w, h, n, d = T[t]; r = ai.mcp('create_image_pro', dict(description=d + Y, width=w, height=h, no_background=True, seed=s)); m = re.search(r'job_id"?\W+([0-9a-f-]{36})', r)
    if not m: print(t, r[:300]); return
    ai.cho_xong(m.group(1), f'{K}p_{t}_{s}_' + '{}.png', n); print(t, s, flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'khung':
        ts = sys.argv[2].split(',') if len(sys.argv) > 2 else list(T); bs = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else None
        with ThreadPoolExecutor(12) as ex: list(ex.map(mot, [(t, s) for t in ts for s in (bs or ((1, 2, 3, 4) if t == 'co' else (1, 2) if T[t][2] == 1 else (1,)))]))
    else:
        with ThreadPoolExecutor(8) as ex: list(ex.map(lambda a: v.dong(*a.split(':')), sys.argv[2:]))
