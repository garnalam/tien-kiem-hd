"""Hiệu ứng chiêu 3 đao nữ Niết Bàn (21/12). gen_ai/ket_qua/hoa/niet_ban/. Áo choàng lông phượng (ao_east / ao_south / ao_north) là áo rỗng, dựng thì bám vào vai cô (tools/gif_chieu_dao_nu.py: niet_ban).
   python tools/vfx_niet_ban.py khung [ten,...] [seed,...]   |   dong ten:anh.png[:cuoi.png] ..."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vfx_hai_trieu as v; from concurrent.futures import ThreadPoolExecutor
ai = v.ai; v.K = K = 'gen_ai/ket_qua/hoa/niet_ban/'; os.makedirs(K, exist_ok=True)
Y = ' Exquisite highly detailed pixel art game effect sprite, colors of living fire: white-gold, golden yellow, orange, scarlet, deep crimson, crisp pixels, high contrast, transparent background, nothing else: no person, no body, no head, no mannequin, no weapon, no text. The whole shape floats in the middle of the picture with empty space on every side and never touches the picture border.'
_AO = 'A magnificent long royal cloak made only of layered glowing phoenix feathers of living fire: short bright white-gold feathers at the shoulders, long golden and orange feathers below, very long deep crimson tail feathers with golden eyes and torn flame tips at the hem. An empty garment floating by itself, nobody inside. '
T = {'ao_east': (144, 128, 2, _AO + 'Seen exactly from the side: the narrow collar is at the upper right corner of the cloak, and the whole cloak streams from the collar backwards to the lower left in the wind, a long elegant curved shape like the folded tail of a phoenix.'),
     'ao_south': (144, 128, 2, _AO + 'Seen from the front, spread open behind where a person would stand: the collar at the top center, the cloak opening wide downward to the left and right like two folded wings touching the ground, the inner side deep crimson.'),
     'ao_north': (144, 128, 2, _AO + 'Seen from behind: the collar at the top center, the whole back of the cloak visible, feathers layered downward in rows, widening toward the hem, long tail feathers fanning out at the bottom.'),
     'canh': (256, 192, 1, 'A pair of huge majestic phoenix wings made of living fire, seen from the front, spread wide and raised, symmetric, one wing on the left and one wing on the right, with a clearly empty transparent gap between them in the middle: white-gold at the roots, golden and orange feathers, deep crimson torn flame tips.'),
     'phuong': (256, 256, 1, 'A majestic phoenix of living fire rising straight up from the ground, seen from the front, both wings raised high and wide, long curling tail feathers spiralling down to the ground, noble golden head with crest looking up, white-gold heart, orange and crimson feathers, beautiful and noble.'),
     'trung': (256, 256, 1, 'A phoenix of living fire being reborn, low on the ground at the bottom center of the picture: its two wings tightly folded around its body like a tall closed flower bud of golden feathers, head bowed and hidden, white-gold light shining out between the feathers, small flames around the base. The upper half of the picture is empty.'),
     'tro': (128, 96, 1, 'A low soft flat heap of fine dark grey ash on the ground with thin glowing orange veins and one small bright golden flame alive in its center, a few half-burnt feathers lying on it.'),
     'det': (176, 192, 1, 'Two ribbons made of many small glowing fire feathers spiralling upward around an invisible standing person like a double helix, from a small circle on the ground up to above head height, the center column mostly empty, elegant, airy, dynamic.'),
     'song': (256, 128, 1, 'A wide flat ring shockwave of fire feathers spreading over the ground, seen from a low top-down angle as a flat ellipse: thin golden leading edge, crimson feather-shaped flames pointing outward, the center completely empty and transparent.'),
     'long': (160, 160, 1, 'About twelve separate small burning phoenix feathers of different sizes floating in the air far apart from each other, golden quills, orange vanes, crimson glowing tips, a few embers, airy, lots of empty space between them.')}
v.DONG = {**{k: (12, 'The empty feather cloak stays in the same place with its collar fixed, the long feathers wave softly in the wind like silk, fire shimmers through the feathers, tips flicker, seamless loop. Nobody appears inside the cloak.') for k in ('ao_east', 'ao_south', 'ao_north')},
          'canh': (10, 'The two wings beat once slowly and powerfully: they lower a little, then rise wide open again, feathers of fire flicker, the gap between them stays empty, seamless loop.'),
          'trung': (8, 'The folded phoenix of fire opens: light bursts between the feathers, the head rises, the two wings unfold wide and high, the body rises straight up, long tail feathers uncurl below, majestic.'),
          'phuong': (8, 'The phoenix beats its wings once, then its body turns into many burning feathers and embers that drift upward, it gets thinner and thinner and vanishes completely.'),
          'tro': (10, 'The heap of ash stays still, its orange veins pulse slowly like breathing, the small flame in the center flickers, seamless loop.'),
          'det': (12, 'The fire feathers stream upward in two spirals around the empty center, rotating smoothly, seamless loop.'),
          'song': (8, 'The ring stays in the same place and size, the feather flames flicker and slowly thin out into embers.'),
          'long': (12, 'The burning feathers float gently, rocking and turning while slowly drifting upward, getting smaller and turning into tiny embers, vanishing completely.')}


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
