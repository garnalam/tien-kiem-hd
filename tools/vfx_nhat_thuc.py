"""Hiệu ứng chiêu 5 phi tiêu nữ Nhật Thực (chiêu buff, phác 22/12). gen_ai/ket_qua/hoa/nhat_thuc/. Không tự vẽ: khung create_image_pro, chuyển động animate_image (vfx_hai_trieu.dong).
   PIXELLAB_KHOA=2 python tools/vfx_nhat_thuc.py khung [ten,...] [seed,...]   |   dong ten:anh.png[:cuoi.png] ...
mat_troi: mặt trời rực giữa trưa; p_nhat_thuc_0 = nhật thực của bảng phác (đã duyệt); cat_bong: nhát cắt ánh nhật hoa; manh_bong: bóng đen vỡ thành mảnh; hao: vầng nhật hoa quanh người."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vfx_hai_trieu as v; from concurrent.futures import ThreadPoolExecutor
ai = v.ai; v.K = K = 'gen_ai/ket_qua/hoa/nhat_thuc/'; os.makedirs(K, exist_ok=True)
Y = (' Exquisite highly detailed pixel art game effect, majestic and awe-inspiring, crisp pixels, strong contrast, transparent background, nothing else: no person, no weapon, no text. Everything inside the picture with empty margin, nothing cut off.')
T = {'mat_troi': (256, 256, 'The blazing midday sun high in the sky: a perfectly round brilliant white-gold disc in the centre, the same size as the disc in the reference, surrounded by long elegant streamers of golden fire flaring outward in all directions and a soft bright glow, dazzling and majestic'),
     'cat_bong': (192, 192, 'One single razor-sharp crescent slash of eclipse light cutting diagonally from top right to bottom left: a thin blazing white-gold edge with a deep black core line, golden corona flame wisps peeling off its outer side, black smoky shadow fragments torn away along it'),
     'manh_bong': (192, 192, 'A burst of pitch black shadow shards exploding outward from the centre: many sharp angular black fragments like broken dark glass, each with a thin glowing golden rim, flying in every direction, wisps of black smoke and golden sparks'),
     'hao': (128, 160, 'A tall narrow aura of white-gold corona fire shaped like the glowing outline around a standing person: two thin bright rims of golden flame curving up both sides and joining above the head, completely hollow and empty in the middle, small flame streamers rising upward from the shoulders and head')}
v.DONG.update({
    'vao': (8, 'The black moon slides in from the left and covers the blazing sun completely: the sunlight shrinks to a thin brilliant ring and the long golden corona flames burst out around the black disc.'),
    'song': (8, 'The total solar eclipse burns in the sky: the golden corona streamers around the black disc slowly ripple, stretch and curl like flames, the thin ring of light pulses softly. Seamless loop.'),
    'cat': (8, 'The crescent slash of eclipse light flashes across very fast, then its golden edge burns out and the black shadow fragments drift away and fade to nothing.'),
    'manh': (8, 'The black shadow shards fly outward fast, spinning, their golden rims flickering, then they shrink and dissolve into black smoke and sparks that fade away.'),
    'hao': (8, 'The corona aura burns steadily: the golden flame rims flicker and stream upward, small flames rise and fade above the head. Seamless loop.')})


def mot(a):
    t, s = a; w, h, d = T[t]
    ref = [{'url': ai.tai_len(K + 'p_nhat_thuc_0.png'), 'usage': 'same pixel art style, same golden fire colours and line work as this eclipse; ' + ('draw the sun instead of the eclipse' if t == 'mat_troi' else 'do not draw this eclipse')}]
    q = dict(description=d + Y, width=w, height=h, no_background=True, seed=s, reference_images=ref)
    r = ai.mcp('create_image_pro', q); m = re.search(r'job_id"?\W+([0-9a-f-]{36})', r)
    if not m: print(t, r[:300]); return
    ai.cho_xong(m.group(1), f'{K}p_{t}_{s}_' + '{}.png', 1); print(t, s, flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'khung':
        ts = sys.argv[2].split(',') if len(sys.argv) > 2 else list(T); bs = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else (1, 2)
        with ThreadPoolExecutor(8) as ex: list(ex.map(mot, [(t, s) for t in ts for s in bs]))
    else:
        with ThreadPoolExecutor(6) as ex: list(ex.map(lambda a: v.dong(*a.split(':')), sys.argv[2:]))
