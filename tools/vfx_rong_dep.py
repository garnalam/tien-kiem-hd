"""Rồng lửa bản đẹp cho chiêu 4 đao nam (user 20/12: 'mặt rồng hơi ghê, không đẹp như con giáo nam, cả dáng và hiệu ứng'): vẽ từ chính dáng rồng vàng của giáo nam (kim/kim_long/dau_rong.png), và lửa cuộn / vòng lửa / vảy lửa từ mây cuộn, vòng gió, vảy rơi của chiêu đó. gen_ai/ket_qua/hoa/rong_dep/
   python tools/vfx_rong_dep.py khung ten:seed,...   |   dong ten:anh.png ..."""
import os, re, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vfx_hai_trieu as v; from concurrent.futures import ThreadPoolExecutor
ai = v.ai; KL = 'gen_ai/ket_qua/kim/kim_long/'; v.K = K = 'gen_ai/ket_qua/hoa/rong_dep/'; os.makedirs(K, exist_ok=True)
Y = ' Exquisite clean pixel art game sprite, crisp pixels, transparent background, nothing else in the picture: no character, no weapon, no ground.'
R1 = ('Exactly the same elegant eastern dragon as in the reference picture: the same slender graceful long body, the same gentle wave of the body, the same refined noble face with a slim smooth snout, calm bright eye with a dark pupil, small neat teeth, the same golden branching antlers, thin whiskers, the same legs with small claws, the same pose, the same size and the same position. Only the colors are different: it is now a FIRE dragon. '
      'Small regular scales in bright vermilion red with glowing orange-gold highlights, smooth pale golden belly, golden antlers, golden whiskers. The fur of the mane, the neat crest along the back and the tail tuft become soft elegant flames, from pale cream yellow to bright orange, keeping the same neat pointed shapes as the fur in the reference. Beautiful, noble, divine, graceful, clean colors, thin soft outlines. Not scary, not a monster, no bulging face, no thick black outlines.')
R2 = R1 + ' The flame mane and the tail flame are a little longer and more flowing, like silk ribbons of fire streaming backward.'
W1 = ('The same elegant effect as in the reference picture with the same shape and composition, but made of fire instead of clouds: slender curling ribbons of flame spiralling upward in an elegant swirl, with a ring of rolling flame curls around it on the ground, thin ripple rings and a few small sparks. Colors: cream white core, golden yellow, bright orange, thin vermilion red edges. Calligraphic, graceful, clean, like a traditional East Asian painting of flames.')
W2 = ('The same elegant effect as in the reference picture with the same shape and the same ellipse seen at a low angle: thin graceful swirling lines rotating around an empty center, but made of fire instead of wind: fine flowing lines of flame in cream white, golden yellow, orange and vermilion red, small curls and tiny sparks. Thin, light, elegant.')
W3 = ('The same effect as in the reference picture, the same scattered small falling pieces in the same layout, but they are glowing dragon scales and embers: vermilion red, bright orange and golden yellow with cream white hot centers.')
LE = ' The whole dragon is drawn a little smaller with a wide empty margin on every side: the complete snout, whiskers, antlers, claws and tail flame are inside the picture, nothing is cut off. Rich saturated colors: deep vermilion and crimson scales with golden shine, golden orange flames.'
T = {'r3': (400, 112, R1 + LE, '../../hoa/rong_dep/mau_rong.png'), 'r4': (400, 112, R2 + LE, '../../hoa/rong_dep/mau_rong.png'), 'r1': (400, 96, R1, 'dau_rong.png'), 'r2': (400, 112, R2, 'dau_rong.png'), 'cuon': (240, 176, W1, 'dau_bung.png'), 'vong': (208, 128, W2, 'dau_may.png'), 'vay': (192, 192, W3, 'vay_roi/05.png')}
G = ' The colors stay exactly the same in every frame: no flashing, no brightness change. Seamless loop.'
v.DONG = {'r_dau': (8, 'The dragon head, neck, front legs and body stay in exactly the same place and shape; only the mane of soft flames and the back crest stream backward to the left like in strong wind, the whiskers wave, the mouth opens and closes very slightly.' + G),
          'r_duoi': (8, 'The dragon tail, hind legs and body stay in exactly the same place and shape; only the flame tuft at the tail tip and the back crest stream to the left and wave softly, always the same size.' + G),
          'cuon_mo': (8, 'The swirl of flame ribbons unwinds and fades backwards: the ribbons quickly shrink and curl down into the center point and the ring shrinks into the center until nothing is left, empty picture at the end.'),
          'cuon_tan': (12, 'The flame ribbons and the ring slowly unwind outward and upward, become thinner, break into short thin curls and small sparks and vanish; empty picture at the end.'),
          'vong_mo': (8, 'The swirling fire lines shrink inward and fade until nothing is left, empty picture at the end.'),
          'vong_quay': (16, 'The thin fire lines rotate smoothly counterclockwise around the empty center, always the same size of ellipse.' + G),
          'vong_tan': (12, 'The thin fire lines keep rotating, spread a little outward, become thinner, break into small sparks and vanish; empty picture at the end.'),
          'vay_roi': (14, 'The small glowing scales and embers flutter softly and drift slowly down, get smaller and fade away one after another; empty picture at the end.')}

v.DONG |= {'cuon_tb': (12, 'The orange ribbons of flame keep curling slowly, get thinner and thinner, break into short curved wisps that drift upward and disappear. The center stays calm: no ball, no flash, no explosion, no white light, no star. Same orange and golden colors. Empty picture at the end.'),
           'cuon_tc': (10, 'The whole swirl of flame gently fades away: every ribbon becomes a thin orange line, then small orange curls, then nothing. Nothing new appears, nothing glows white, no ball, no burst.')}
v.DONG |= {'ca_a': (10, 'The dragon flies forward to the right in place, graceful like swimming in the air: the four legs paddle gently, the flame mane, the back crest, the whiskers and the tail flame stream backward to the left like silk in the wind. The body keeps the same gentle wave, the head stays at the same place, same size and same face.' + G),
           'ca_b': (10, 'The dragon body, head and legs stay perfectly still in exactly the same place and shape; only the flame mane, the back crest, the long whiskers and the tail flame stream softly backward to the left like silk in the wind.' + G)}


def mot(a):
    t, s = a; w, h, d, r_ = T[t]; r = ai.mcp('create_image_pro', dict(description=d + Y, width=w, height=h, no_background=True, seed=s, reference_images=[{'url': REF[r_], 'usage': 'the exact drawing to follow: same shapes, same proportions, same pose, same pixel art style; only the colors and the material change to fire'}])); m = re.search(r'job_id"?\W+([0-9a-f-]{36})', r)
    if not m and 'rate limit' in r: time.sleep(20); return mot(a)
    if not m: print(t, r[:300]); return
    ai.cho_xong(m.group(1), f'{K}p_{t}_{s}_' + '{}.png', 1 if max(w, h) > 170 else 4); print(t, s, flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'khung':
        L = [(x.split(':')[0], int(x.split(':')[1])) for x in sys.argv[2].split(',')]; REF = {r: ai.tai_len(KL + r) for r in {T[t][3] for t, _ in L}}
        with ThreadPoolExecutor(8) as ex: list(ex.map(mot, L))
    else:
        with ThreadPoolExecutor(8) as ex: list(ex.map(lambda a: v.dong(*a.split(':')[:2], *([a.split(':')[1]] if a.startswith('ca_') else [])), sys.argv[2:]))
