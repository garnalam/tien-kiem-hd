"""Hiệu ứng chiêu 1 rìu nam Trọng Sơn (phác lần 7 hướng B, user chọn 22/12). gen_ai/ket_qua/tho/trong_son/. Không tự vẽ: khung create_image_pro, chuyển động animate_image (vfx_hai_trieu.dong).
   PIXELLAB_KHOA=2 python tools/vfx_trong_son.py khung [ten,...] [seed,...]   |   dong ten:anh.png[:cuoi.png] ...
quang: quầng trọng lực tím bốc lên quanh người lúc nâng rìu; da: tảng đá thiên thạch đen viền sáng (nổi lơ lửng); cot: cột trọng lực tím ập xuống từng con;
ho: hố lún viền nứt vàng dưới chỗ quái bị đè; vo: tảng đá rơi xuống vỡ vụn."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vfx_hai_trieu as v; from concurrent.futures import ThreadPoolExecutor
ai = v.ai; v.K = K = 'gen_ai/ket_qua/tho/trong_son/'; os.makedirs(K, exist_ok=True)
Y = (' Exquisite highly detailed pixel art game effect, epic and majestic, rich luminous colors: deep indigo, glowing violet and magenta-purple, black meteoric rock, bright white and pale gold rim light, '
     'crisp pixels, high contrast, transparent background, nothing else: no person, no monster, no weapon, no text, no ground circle, no ring. Everything inside the picture with empty margin, nothing cut off.')
T = {'quang': (128, 160, 'A tall rising aura of gravity: glowing violet and purple haze flowing upward like slow flames around an empty space in the middle where a person would stand, '
                         'bending the air, small black pebbles floating up inside it, bright white-violet wisps at the edges, the bottom wide and the top tapering'),
     'da': (64, 64, 'A single floating chunk of black meteoric rock, jagged and heavy, its edges rimmed with bright white and pale gold light, faint violet glow around it, a few tiny pebbles beside it'),
     'cot': (96, 224, 'A crushing vertical column of gravity slamming straight down from the top: a tall beam of glowing violet and magenta energy, bright white core, '
                      'the bottom end splashing flat outward against the ground in a short bright burst, dark purple distortion along its edges'),
     'ho': (128, 64, 'A small irregular crater pressed down into dark rocky ground seen from a three-quarter top-down view: a dark sunken hollow, its broken edge rimmed with glowing pale gold and white cracks, '
                     'a few cracks running outward, faint violet glow inside, not round, uneven jagged shape'),
     'vo': (96, 96, 'A chunk of black meteoric rock smashing on the ground and shattering: black rock shards flying outward, bright pale gold sparks, a puff of violet light')}
# lần 2 (user 23/12: "đất đá kèm theo nhìn bẩn quá"): đá, hố, đá vỡ làm sạch, sáng, không bụi đất sỏi vụn
_S = ' Clean and luminous, smooth crisp shapes, no dust, no dirt, no pebbles, no rubble, no smoke.'
T.update({'da2': (64, 64, 'A single floating shard of polished black obsidian crystal with smooth sharp facets and a clean silhouette, glowing violet light inside its cracks, its edges rimmed with bright white and pale gold light' + _S),
          'ho2': (128, 64, 'A glowing gravity imprint pressed into the ground seen from a three-quarter top-down view: a shallow clean oval dent filled with soft violet light, '
                           'thin radiant white-gold cracks spreading outward from it like a star, the cracks glowing' + _S),
          'vo2': (96, 96, 'A shard of black obsidian crystal shattering into many glittering pieces: sharp clean crystal fragments flying outward, bursts of violet and white-gold light and sparkles' + _S)})
T['dai'] = (256, 56, 'One long slender ribbon of polished violet light lying perfectly horizontal, perfectly straight, the trail of a heavy battle axe blade: the right end is the bright head, a clean razor-sharp white-lavender band, then bright violet, '
            'rich purple and finally deep indigo toward the left, gradually getting thinner until it ends in a needle point and a few violet sparkles at the far left. Smooth crisp edges, a thin brighter line along its upper edge')      # làm lại 23/12: dải tím bám lưỡi rìu
v.DONG['dai'] = (8, 'The straight ribbon of violet light stays in exactly the same place, same length and thickness and same brightness; only its inner glow and tiny sparkles flow from the right end toward the left, seamless loop.')
v.DONG.update({
    'quang': (8, 'The violet gravity aura flows upward like slow flames, wisps rising and curling, small black pebbles drifting upward inside it, the glow pulsing. The overall shape stays the same. Seamless loop.'),
    'cot': (8, 'The gravity column slams down: it shoots down from the top in an instant, flashes bright white, splashes flat against the ground, then thins out and fades away from the top down.'),
    'ho': (8, 'The crater appears: the ground sinks, the glowing gold cracks spread outward from the hollow and flare bright, then the glow slowly dims to embers.'),
    'ho2': (8, 'The gravity imprint appears: the violet dent glows up, the white-gold cracks race outward and flare bright, then the light slowly dims to a soft glow. Clean, no dust.'),
    'ho2b': (8, 'The gravity imprint appears: the violet dent glows up, the bright core flashes, the white-gold cracks race outward and flare bright, then the light slowly dims to a soft glow. Clean, no dust.'),
    'vo2': (8, 'The crystal shatters: the glittering fragments fly outward and spin, violet and gold sparkles scatter, everything fades away into light. Nothing re-forms. Clean, no dust.'),
    'vo': (8, 'The rock shatters: shards fly outward and fall, gold sparks scatter and fade, the violet puff spreads and vanishes.')})


def mot(a):
    t, s = a; w, h, d = T[t]; q = dict(description=d + Y, width=w, height=h, no_background=True, seed=s,
                                       reference_images=[{'url': ai.tai_len('gen_ai/ket_qua/tho/phac_rn/m_luc2_0.png' if t in ('quang', 'da', 'cot', 'ho', 'vo') else K + 'p_quang_1_0.png'), 'usage': 'only the pixel art rendering style and colour palette; do not draw any character or scene'}])
    r = ai.mcp('create_image_pro', q); m = re.search(r'job_id"?\W+([0-9a-f-]{36})', r)
    if not m: print(t, r[:300]); return
    ai.cho_xong(m.group(1), f'{K}p_{t}_{s}_' + '{}.png', 1); print(t, s, flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'khung':
        ts = sys.argv[2].split(',') if len(sys.argv) > 2 else list(T); bs = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else (1, 2)
        with ThreadPoolExecutor(14) as ex: list(ex.map(mot, [(t, s) for t in ts for s in bs]))
    else:
        with ThreadPoolExecutor(10) as ex: list(ex.map(lambda a: v.dong(*a.split(':')), sys.argv[2:]))
