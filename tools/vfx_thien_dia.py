"""Hiệu ứng chiêu 2 rìu nam Thiên Địa Quy Nhất (buff; user duyệt phác 23/12, r_khi1..4). gen_ai/ket_qua/tho/thien_dia/. Không tự vẽ: khung create_image_pro, chuyển động animate_image.
   PIXELLAB_KHOA=2 python tools/vfx_thien_dia.py khung ten:seed ...   |   dong ten:anh.png[:cuoi.png] ...
khi: dải khí bạc (dán theo đường xoáy, bản vàng là tô màu); hao: hào quang như lửa trắng bạc; vong: vòng sóng thức tỉnh; chem: vệt chém bạc viền vàng khổng lồ. Mạch đất vàng dùng lại p_nut của lan_kha."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vfx_hai_trieu as v; from concurrent.futures import ThreadPoolExecutor
ai = v.ai; v.K = K = 'gen_ai/ket_qua/tho/thien_dia/'; os.makedirs(K, exist_ok=True)
Y = (' Exquisite highly detailed pixel art game effect, serene, majestic and powerful, colors: brilliant silver-white, pearl, pale blue-silver shadows, a few thin accents of warm gold, crisp pixels, high contrast, clean, no dust, no smoke, no dirt, '
     'transparent background, nothing else: no person, no monster, no weapon, no letters, no text, no ground. Everything inside the picture with empty margin, nothing cut off.')
T = {'khi': (256, 64, 1, 'One long flowing horizontal river of life energy running straight from the left edge to the right edge of the picture with even thickness: many smooth parallel silken strands of silver-white light weaving gently together, bright white core, pale blue-silver darker strands between them, soft tapering wisps along both sides'),
     'lua': (256, 80, 1, 'A straight horizontal river of silver light like a long brush stroke, running from the left edge to the right edge with even thickness: about ten slender PARALLEL horizontal streaks of different thickness lying one above another, all flowing straight in the same direction, never crossing, never twisting, never braided; bright white core streaks in the middle, pale blue-silver streaks around them, thin transparent gaps between the streaks, the outermost streaks very thin'),
     'hao': (160, 224, 3, 'A tall blazing battle aura of silver-white flame-like light, front view: wide at the bottom and rising into several sharp graceful layered tongues with a high pointed middle tongue, bright pearl-white edges, translucent pale blue-silver inside, a few thin warm gold lines along the tongues; the middle is hollow and nearly empty so that a person can stand inside it'),
     'vong': (320, 160, 2, 'One wide flat shockwave ring of silver-white light seen from a high three-quarter view as a wide ellipse, completely empty in the middle: a bright razor-thin white front edge outside, short sharp tongues of silver light sweeping outward behind it all around, thin gold inner line'),
     'chem': (384, 256, 4, 'ONE single gigantic razor-sharp crescent axe slash of blinding silver-white light sweeping across the whole picture like a huge new moon, opening to the right: very thick in the middle on the left, tapering to long needle-thin points at the upper right and lower right, layered streaks of pearl white and pale blue-silver flowing along the curve, a clean thin warm gold edge along the outer rim. The crescent is drawn SMALLER than the picture: a wide empty transparent margin of at least 24 pixels on all four sides, the curve never touches the border')}
v.DONG.update({'hao': (8, 'The silver-white flame aura burns steadily: its tongues of light flow and lick upward again and again, waving gently, small sparks of silver light rising. It keeps the same size, the same place and stays bright in every frame. Seamless loop. No smoke.')})


def mot(a):
    t, s = a.split(':'); w, h, r_, d = T[t]
    r = ai.mcp('create_image_pro', dict(description=d + '.' + Y, width=w, height=h, no_background=True, seed=int(s), reference_images=[{'url': ai.tai_len(f'gen_ai/ket_qua/tho/phac_rn/r_khi{r_}_0.png'), 'usage': 'only the material, colours and quality of the silver-white light; do not draw any character or scene'}]))
    m = re.search(r'job_id"?\W+([0-9a-f-]{36})', r)
    if not m: print(t, r[:300]); return
    ai.cho_xong(m.group(1), f'{K}p_{t}_{s}_' + '{}.png', 1); print(t, s, flush=True)


if __name__ == '__main__':
    with ThreadPoolExecutor(8) as ex: list(ex.map(mot if sys.argv[1] == 'khung' else (lambda a: v.dong(*a.split(':'))), sys.argv[2:]))
