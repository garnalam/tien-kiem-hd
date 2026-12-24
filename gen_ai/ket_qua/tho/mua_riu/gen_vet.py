# vệt rìu chiêu 1 rìu nữ (user 23/12: "vệt rìu trông xấu"). PIXELLAB_KHOA=2 python gen_ai/ket_qua/tho/mua_riu/gen_vet.py  -> vet/<kiểu>_<seed>_0.png
import re, sys, os; sys.path.insert(0, 'tools'); import cuoi_ngua_ai as ai
from concurrent.futures import ThreadPoolExecutor
R = 'gen_ai/ket_qua/tho/mua_riu/vet/'; os.makedirs(R, exist_ok=True)
_ = ' One single perfectly horizontal streak filling the whole width of the picture, brightest and widest at the right end, tapering to nothing at the left end. High quality pixel art game effect, crisp pixels, rich shading, no weapon, no character, no text, transparent background.'
T = {'lua': 'A long flowing comet tail of golden light made of many very thin silky parallel strands, razor-thin brilliant white upper edge, warm gold body, ruby red and copper hair-thin threads separating at the left, tiny gold sparkles drifting off.',
     'son': 'A long flowing streak of liquid gold in the style of Vietnamese lacquer art: elegant curling golden cloud scrolls and flowing filigree lines inside deep ruby red translucent lacquer, brilliant ivory upper edge, gold leaf flakes breaking off at the left end.',
     'nung': 'A long streak of molten red-hot bronze metal: white-hot thin upper edge, glowing yellow then orange then dark ruby red below, fine flowing metal grain lines, small glowing embers and droplets breaking off at the left end.',
     'sang': 'A very slender razor-sharp sword light: a thin brilliant ivory white line along the top, soft translucent golden aurora veil hanging under it that fades out downward in fine vertical rays, a few star-shaped gold glints.'}


def g(a):
    k, s = a; t = ai.mcp('create_image_pixen', dict(description=T[k] + _, width=256, height=64, no_background=True, seed=s)); j = re.search(r'job_id"?\W+([0-9a-f-]{36})', t)
    if not j: print(k, t[:300]); return
    ai.cho_xong(j.group(1), f'{R}{k}_{s}_' + '{}.png', 1)


with ThreadPoolExecutor(6) as ex: list(ex.map(g, [(k, s) for k in T for s in (1, 2, 3)]))
