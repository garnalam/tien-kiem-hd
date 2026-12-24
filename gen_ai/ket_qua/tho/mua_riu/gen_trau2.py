# trâu vàng nhìn từ trước (south) / từ sau (north), cùng con với p_trau_3. PIXELLAB_KHOA=2 python .../gen_trau2.py tinh | dong <hướng> <seed>
import re, sys, os; sys.path.insert(0, 'tools'); import cuoi_ngua_ai as ai
from concurrent.futures import ThreadPoolExecutor
R = 'gen_ai/ket_qua/tho/mua_riu/'
_ = 'A majestic golden water buffalo spirit, solid heavy muscular golden body with deep red-brown shading and red outline, very long thick ivory ribbed crescent horns, serious, powerful, high quality pixel art, crisp pixels, low top-down game view, no rider, no ground, no dust, transparent background. '
T = {'south': _ + 'Seen from the FRONT, charging straight toward the viewer at full gallop, head lowered to butt, both horns sweeping wide left and right and up, front hooves pounding, symmetrical.',
     'north': _ + 'Seen from BEHIND, charging straight away from the viewer at full gallop: broad golden rump and swinging tail nearest to us, high shoulder hump, beyond it the two long horns spreading wide left and right, hind hooves kicking.'}
M = {'south': 'charges straight toward the viewer at a powerful gallop, legs pumping, head driving down then tossing its long horns up in one strong butting motion', 'north': 'charges straight away from the viewer at a powerful gallop, hind legs pumping, back rolling, tail whipping, tossing its long horns up in one strong butting motion'}


def job(tool, q, ra, n):
    t = ai.mcp(tool, q); j = re.search(r'job_id"?\W+([0-9a-f-]{36})', t)
    if not j: print(ra, t[:300]); return
    ai.cho_xong(j.group(1), ra, n); print(ra, flush=True)


if sys.argv[1] == 'tinh':
    with ThreadPoolExecutor(6) as ex: list(ex.map(lambda v: job('create_image_pixen', dict(description=T[v[0]], width=176, height=176, no_background=True, seed=v[1]), f'{R}p_trau_{v[0]}_{v[1]}_' + '{}.png', 1), [(h, s) for h in T for s in (1, 2, 3, 4)]))
else:
    h, s = sys.argv[2:4]; os.makedirs(f'{R}trau_{h}', exist_ok=True)
    job('animate_image_pixminimax', dict(description=f'The golden water buffalo {M[h]}. It stays the same size in the middle of the picture. Clean sharp frames, no dust, no ground, empty background.', frame_count=8, first_frame_url=ai.tai_len(f'{R}p_trau_{h}_{s}_0.png'), direction=h, view='low top-down', subject_description='a golden water buffalo spirit with long ivory horns', seed=4), f'{R}trau_{h}/' + '{:02d}.png', 9)
