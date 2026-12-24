"""Hiệu ứng chiêu 3 phi tiêu nữ Ảo Ảnh Hoàng Sa (bảng 5 chiêu đã chốt). gen_ai/ket_qua/hoa/ao_anh/. Không tự vẽ: khung create_image_pro, chuyển động animate_image (vfx_hai_trieu.dong).
   PIXELLAB_KHOA=2 python tools/vfx_ao_anh.py khung [ten,...] [seed,...]   |   dong ten:anh.png[:cuoi.png] ...
thanh: tòa thành vàng ảo ảnh giữa sa mạc (nhìn chính diện, chân thành tan vào hơi nóng); nong: làn hơi nóng bốc lên từ cát; loa: phi tiêu trên trời lóa nắng (chớp sao);
sup: thành sụp thành thác cát cháy (ảnh đầu = thành, ảnh cuối = dong_cat); dong_cat: đống cát cháy loang trên đất."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vfx_hai_trieu as v; from concurrent.futures import ThreadPoolExecutor
ai = v.ai; v.K = K = 'gen_ai/ket_qua/hoa/ao_anh/'; os.makedirs(K, exist_ok=True)
Y = (' Exquisite highly detailed pixel art game effect, elegant like an East Asian painting, colors of a desert mirage: pale gold, warm cream, amber, soft orange, faint red brown outline, crisp pixels, '
     'high contrast, transparent background, nothing else: no person, no weapon, no text. Everything inside the picture with empty margin, nothing cut off.')
T = {'thanh': (256, 192, 'A majestic golden mirage of an ancient desert palace city floating above the sand: domed towers, slender minarets, a grand arched gate in the middle, walls and palm trees, all made of shimmering translucent pale gold light, '
                         'the bottom of the city melting into wavy heat haze and rippling sand, soft glow, dreamlike and beautiful, the city slightly see-through'),
     'nong': (192, 128, 'Wavy ribbons of shimmering heat haze rising from hot desert sand: thin translucent pale gold and cream wavy lines curling upward, faint sparkles, very light and airy, mostly see-through'),
     'loa': (128, 128, 'A brilliant star of sunlight glinting off polished metal high in the sky: a white gold four pointed star flare with long thin rays, a soft golden halo, small sparkles around'),
     'vet_lua': (256, 96, 'A long horizontal comet streak of blazing golden fire and burning sand grains: thick bright white-gold head at the right end, flames and sparks stretching back and tapering thin toward the left end, swirling embers'),
     'chem': (256, 256, 'One gigantic diagonal sword slash cut of blinding white-gold fire from top right to bottom left: a thin razor sharp bright core line with flames, sparks and burning sand bursting out along both sides of the cut'),
     'dong_cat': (256, 128, 'A wide low heap of burning golden sand spread over the ground after a collapse, seen from a low angle: glowing orange embers in the sand, small flames, wisps of dust rising, the edges thin and scattered')}
v.DONG.update({
    'tsong': (8, 'The golden mirage city shimmers and wavers in the heat: wavy distortion ripples move up through the walls and towers, the glow pulses softly, the bottom keeps melting into rippling haze. Seamless loop.'),
    'nong': (8, 'The ribbons of heat haze keep rising and wavering upward, curling and fading at the top while new ones rise from the bottom. Seamless loop.'),
    'loa': (8, 'The star of sunlight flares brightly, its rays stretch longer and spin slightly, then it shrinks back and twinkles. Seamless loop.'),
    'vlua': (8, 'The comet streak of fire roars and flickers: flames ripple backward along the streak, sparks and embers fly off the tail, the bright head pulses. Seamless loop.'),
    'chem': (8, 'The giant fire slash cut bursts: the bright core line flashes brighter and wider, flames explode outward along both sides of the cut, then the fire breaks into sparks and burning sand that scatter and fade away.'),
    'chem5': (8, 'The giant fire slash cut flares: the white-hot core line blazes brighter, flames flicker and lick outward along both sides of the cut, sparks shoot off the tips.'),
    'sup2': (8, 'The golden mirage city collapses: the towers break and crumble from the top down, walls fall apart into pouring burning golden sand, everything pours down and spreads into a low heap of burning sand with embers on the ground.'),
    'sup': (8, 'The golden mirage city cracks and collapses: towers and walls crumble from the top down into a pouring cascade of burning golden sand and embers, the light turns into real sand that falls and piles up on the ground.')})


Y2 = (' Exquisite highly detailed pixel art game effect, vivid saturated colors of blazing fire: white-hot core, bright yellow, vivid orange, deep red and crimson, dark red-brown outline, strong contrast, '
      'crisp pixels, transparent background, nothing else: no person, no weapon, no text. Everything inside the picture with empty margin, nothing cut off.')
LUA = {'vet_lua', 'chem'}


def mot(a):
    t, s = a; w, h, d = T[t]; q = dict(description=d + (Y2 if t in LUA else Y), width=w, height=h, no_background=True, seed=s, reference_images=[{'url': ai.tai_len('gen_ai/ket_qua/hoa/rong_thuc/p_chom_1_0.png'), 'usage': 'only the pixel art rendering style: dark outlines, glowing orange-red-gold fire shading; do not draw this dragon'}])
    r = ai.mcp('create_image_pro', q); m = re.search(r'job_id"?\W+([0-9a-f-]{36})', r)
    if not m: print(t, r[:300]); return
    ai.cho_xong(m.group(1), f'{K}p_{t}_{s}_' + '{}.png', 1); print(t, s, flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'khung':
        ts = sys.argv[2].split(',') if len(sys.argv) > 2 else list(T); bs = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else (1, 2)
        with ThreadPoolExecutor(14) as ex: list(ex.map(mot, [(t, s) for t in ts for s in bs]))
    else:
        with ThreadPoolExecutor(10) as ex: list(ex.map(lambda a: v.dong(*a.split(':')), sys.argv[2:]))
