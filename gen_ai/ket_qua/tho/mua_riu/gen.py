# hiệu ứng chiêu 1 rìu nữ: vệt rìu như dải lụa đồng đỏ + vàng (khác vệt vàng của rìu nam). PIXELLAB_KHOA=2 python gen_ai/ket_qua/tho/mua_riu/gen.py ten[:seed] ...
import re, sys; sys.path.insert(0, 'tools'); import cuoi_ngua_ai as ai
from concurrent.futures import ThreadPoolExecutor
R = 'gen_ai/ket_qua/tho/mua_riu/'
T = {'lua': (256, 48, 'One long perfectly horizontal streak of light like flowing silk, a game sword-trail texture filling the whole width: the right end is wide and brilliant ivory white and gold, flowing left into warm gold, then rich copper red, thinning into several fine separate hair-like silk threads that fade out at the left end. '
             'Clean crisp pixel art, smooth parallel flowing strands, elegant, no sparks, no outline, transparent background.'),
     'trau': (224, 144, 'A majestic golden water buffalo spirit charging at full gallop to the RIGHT, pure side view, head lowered to butt, two very long thick crescent horns sweeping forward and up, front legs leaping forward, its body made of flowing strands of light: brilliant ivory white and gold on the horns, head and shoulders, turning into warm gold and copper red flowing streaks that dissolve behind it instead of a rear body. '
              'Serious, powerful, elegant, pixel art game spirit effect, crisp clean pixels, no rider, no ground, transparent background.')}


def g(a):
    k, s = (a.split(':') + ['1'])[:2]; w, h, d = T[k]; t = ai.mcp('create_image_pixen', dict(description=d, width=w, height=h, no_background=True, seed=int(s))); j = re.search(r'job_id"?\W+([0-9a-f-]{36})', t)
    if not j: print(k, t[:300]); return
    ai.cho_xong(j.group(1), f'{R}p_{k}_{s}_' + '{}.png', 1); print(k, s, 'xong', flush=True)


with ThreadPoolExecutor(4) as ex: list(ex.map(g, sys.argv[1:]))
