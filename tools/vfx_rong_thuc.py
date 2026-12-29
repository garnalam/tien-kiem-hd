"""Hiệu ứng chiêu 4 đao nam Rồng Thức Giấc (20/12). gen_ai/ket_qua/hoa/rong_thuc/. Rồng vẽ riêng cho từng hướng (không uốn một con cho mọi hướng).
   python tools/vfx_rong_thuc.py khung [ten,...] [seed,...]   |   dong ten:anh.png[:cuoi.png] ..."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vfx_hai_trieu as v; from concurrent.futures import ThreadPoolExecutor
ai = v.ai; v.K = K = 'gen_ai/ket_qua/hoa/rong_thuc/'; os.makedirs(K, exist_ok=True)
Y = ' Exquisite highly detailed pixel art game effect sprite, crisp pixels, transparent background, nothing else: no character, no weapon, no ground. Drawn with empty space on every side: the whole head, snout, horns, whiskers and flames are completely visible and never touch the picture border.'
R = 'the same majestic slender eastern fire dragon as in the reference (ember-red scales with bright golden edges, golden belly plates, mane of orange flames, dark red antler horns, long whiskers, glowing white-gold eyes)'
T = {'quet': (208, 128, 1, f'{R}, its long thin body bent into one wide flat half circle lying horizontally, seen at a low angle: the thin tail starts at the far left and dissolves into flames, the body curves down along the bottom of the picture toward the viewer and up again to the right, at the right end the head rises with open jaws, roaring to the right. The middle of the picture is completely empty.'),
     'quet_n': (208, 128, 1, f'{R}, its long thin body bent into one wide flat arch lying horizontally, seen at a low angle: the thin tail starts at the far right and dissolves into flames, the body curves up along the top of the picture and then to the left, at the left end the neck turns outward and the head looks away to the LEFT, out of the arch, snout pointing to the left picture edge, open jaws roaring to the left. Everything inside and below the arch is completely empty.'),
     'chom': (168, 152, 4, f'The head and neck of {R}, lunging up and to the right with jaws wide open, seen from the side, the neck bends in an elegant S curve and dissolves completely into long thin streaming flames at the lower left corner, no cut edge.'),
     'chom_s': (136, 168, 4, f'The head and neck of {R}, lunging straight down toward the viewer, the head in the lower half of the picture seen from the front and slightly from above, both eyes and both horns visible, jaws wide open, the neck curves up behind the head and dissolves completely into thin streaming flames at the top, no cut edge.'),
     'chom_n': (136, 168, 4, f'The head and neck of {R}, seen from behind, lunging upward away from the viewer: the back of the head with both antler horns and the flaming mane in the upper half of the picture, snout pointing up and away, face not visible, the scaly back of the neck with its flame crest curves down and dissolves completely into thin streaming flames at the bottom, no cut edge.'),
     'ngoam': (168, 136, 4, f'Only the gigantic head of {R}, without any neck, seen exactly from the side facing right, jaws opened extremely wide, long curved white fangs, dark glowing throat, horns swept back. Directly behind the cheeks and the jaw there is no neck and no scaly body at all: the mane turns into long flames streaming horizontally to the left and thinning out into wisps.'),
     'ngoam_s': (152, 152, 4, f'Only the gigantic head of {R}, seen from the front and slightly from above, coming down toward the viewer, jaws opened extremely wide toward the viewer, long curved white fangs above and below, dark glowing throat, both horns and the mane streaming up and dissolving into flames at the top.'),
     'ngoam_n': (152, 152, 4, f'Only the gigantic head of {R}, seen from behind and slightly from above, facing straight away from the viewer toward the top: back of the skull, both antler horns, the long snout pointing up, jaws opened wide to the left and right around something, only the tips of the fangs visible, mane streaming down and dissolving into flames at the bottom.'),
     'tinh': (120, 104, 4, f'A stream of fire pours out of one small point at the lower left, curls up and takes the shape of a small living head of {R}, half flame and half dragon, waking up and looking to the right, eyes just opening, very light and elegant.')}
v.DONG = {'quet': (8, 'The dragon stays in the same curved position; its body ripples like a wave from tail to head, flames of the mane stream, whiskers swing, the jaws open wide and roar, seamless loop.'),
          'quet_n': (8, 'The dragon stays in the same position and slowly undulates: the body sways gently like a swimming snake, the head opens its jaws a little wider, the tail flame and the mane wave in the wind. The colors stay exactly the same in every frame: no flashing, no glow, no brightness change, no light effects, seamless loop.'),
          'chom': (12, 'The dragon thrusts its head forward and snaps its jaws shut with full force, then opens them again and roars, neck stretching and coiling back, mane of flames and whiskers whipping.'),
          'chom_s': (12, 'The dragon thrusts its head down toward the viewer and snaps its jaws shut with full force, then opens them again and roars, neck stretching and coiling back, mane of flames and whiskers whipping.'),
          'chom_n': (12, 'Seen from behind the whole time: the dragon thrusts its head upward away from us and bites, the neck stretching and coiling back, mane of flames whipping.'),
          'ngoam': (12, 'The gigantic jaws snap shut with full force and stay clenched, fangs locked together, the head shakes left and right like a predator holding its prey, fire bursting out between the teeth.'),
          'ngoam_s': (12, 'The gigantic jaws snap shut with full force and stay clenched, fangs locked together, the head shakes left and right like a predator holding its prey, fire bursting out between the teeth.'),
          'ngoam_n': (12, 'Seen from behind the whole time: the dragon head lunges forward and bites, then shakes slowly left and right like a predator holding its prey, long whiskers whipping, mane of flames flowing. The colors stay exactly the same in every frame: no flashing, no glow, no brightness change, no light effects.'),
          'tinh': (12, 'The fire pours out of the point at the lower left, grows and curls up, the small dragon head forms, opens its eyes, opens its jaws and roars, flames flowing.')}


def mot(a):
    t, s = a; w, h, n, d = T[t]; r = ai.mcp('create_image_pro', dict(description=d + Y, width=w, height=h, no_background=True, seed=s, reference_images=[{'url': REF, 'usage': 'design, colors and pixel art style of the fire dragon only, not its pose'}])); m = re.search(r'job_id"?\W+([0-9a-f-]{36})', r)
    if not m: print(t, r[:300]); return
    ai.cho_xong(m.group(1), f'{K}p_{t}_{s}_' + '{}.png', n); print(t, s, flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'khung':
        REF = ai.tai_len('gen_ai/ket_qua/hoa/phac_dn4/r_can2_0.png')
        ts = sys.argv[2].split(',') if len(sys.argv) > 2 else list(T); bs = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else None
        with ThreadPoolExecutor(10) as ex: list(ex.map(mot, [(t, s) for t in ts for s in (bs or ((1, 2, 3) if T[t][2] == 1 else (1,)))]))
    else:
        with ThreadPoolExecutor(6) as ex: list(ex.map(lambda a: v.dong(*a.split(':')), sys.argv[2:]))
