"""Hiệu ứng chiêu 4 rìu nam Trống Đồng (user chọn A 23/12, bảng riu_nam_chieu4_phac.png). gen_ai/ket_qua/tho/trong_dong/. Không tự vẽ: khung create_image_pro, chuyển động animate_image.
   PIXELLAB_KHOA=2 python tools/vfx_trong_dong.py khung [ten,...] [seed,...]   |   dong ten:anh.png[:cuoi.png] ...
trong: trống đồng Đông Sơn thấp, tròn (mặt trống dẹt đúng góc nhìn); song: vành hoa văn răng cưa bật lên từ mặt trống mỗi nhịp; sao: chớp ngôi sao giữa mặt trống; cot: cột sáng cú kết; chim: chim Lạc bằng ánh vàng."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vfx_hai_trieu as v; from concurrent.futures import ThreadPoolExecutor
ai = v.ai; v.K = K = 'gen_ai/ket_qua/tho/trong_dong/'; os.makedirs(K, exist_ok=True)
Y = (' Exquisite highly detailed pixel art game asset, majestic and luminous, colors: shining gold, deep amber shadow, blazing white-gold light, crisp pixels, high contrast, clean, no dust, no smoke, no dirt, no rocks, '
     'transparent background, nothing else: no person, no monster, no weapon, no text, no floor. Everything inside the picture with empty margin, nothing cut off.')
T = {'trong': (256, 208, 'A colossal low wide ancient Dong Son bronze drum of polished gold standing upright, seen from a high three-quarter top-down view: the flat round drum top is a wide ellipse facing up and takes most of the picture, engraved with a fourteen-pointed star in the exact centre '
                         'surrounded by many fine concentric rings of sawtooth triangles, dotted circles and flying long-beaked birds; below the overhanging rim a short curved drum body with engraved bands, warm rim light. Perfectly symmetrical left and right.'),
     'song': (256, 144, 'One flat horizontal ring of golden light seen from a high three-quarter view as a wide thin ellipse, the ring band is made of ancient Dong Son drum ornament: a row of small glowing sawtooth triangles pointing outward and a row of tiny dotted circles between two fine bright lines. '
                        'The whole inside of the ring is completely empty and transparent.'),
     'sao': (160, 112, 'A brilliant flat star of light lying on a horizontal surface seen from a high three-quarter view, so it is a wide squashed star: fourteen long thin sharp rays radiating from a blazing white-gold core, fine golden sawtooth ring around it'),
     'cot': (160, 256, 'A towering vertical pillar of golden light rising from a flat round glowing base at the bottom to the top of the picture and fading out softly at the top: translucent bright gold streaks, blazing white-gold core, thin elegant spiral ribbons of light winding upward around it, small gold sparks'),
     'chim': (80, 64, 'One Lac bird from an ancient Dong Son bronze drum, made of glowing golden light, in flight, side view facing right: very long straight beak, long swept back head crest, slender body, long fan tail with stripes, two big wings raised, flat elegant stylised engraved ornament on the wings')}
v.DONG.update({
    'trong': (8, 'The engraved star in the centre of the golden drum top flares up blazing white-gold, then rings of white-gold light run outward through the engraved circles from the centre to the rim and fade. The drum itself never moves and never changes its shape.'),
    'cot': (8, 'The pillar of golden light surges upward, streaks and spiral ribbons of light rush up around it, sparks fly up. The pillar stays in the same place with the same width. Seamless loop.'),
    'chim': (8, 'The golden bird flies in place facing right, its wings beat down and up in one full smooth cycle, tail feathers wave. It stays in the same place. Seamless loop.'),
    'sao': (6, 'The star of light bursts: the rays shoot outward longer, then become thin and fade away.')})


def mot(a):
    t, s = a; w, h, d = T[t]; q = dict(description=d + Y, width=w, height=h, no_background=True, seed=s,
                                       reference_images=[{'url': ai.tai_len('gen_ai/ket_qua/tho/phac_rn/' + ('r_trong3_0.png' if t in ('chim', 'cot') else 'r_trong1_0.png')), 'usage': 'only the material, colours, engraving style and viewing angle of the golden bronze drum and its light; do not draw any character or scene'}])
    r = ai.mcp('create_image_pro', q); m = re.search(r'job_id"?\W+([0-9a-f-]{36})', r)
    if not m: print(t, r[:300]); return
    ai.cho_xong(m.group(1), f'{K}p_{t}_{s}_' + '{}.png', 1); print(t, s, flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'khung':
        ts = sys.argv[2].split(',') if len(sys.argv) > 2 else list(T); bs = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else (1, 2)
        with ThreadPoolExecutor(10) as ex: list(ex.map(mot, [(t, s) for t in ts for s in bs]))
    else:
        with ThreadPoolExecutor(8) as ex: list(ex.map(lambda a: v.dong(*a.split(':')), sys.argv[2:]))
