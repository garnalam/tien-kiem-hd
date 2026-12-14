"""PixelLab ve bieu tuong o chieu / vat pham cho HUD (create_image_pixflux 48x48, 1 luot/cai).
   Ra gen_ai/ui/hud/bieu_tuong/<ten>.png"""
import sys, re, os
sys.path.insert(0, os.path.dirname(__file__))
from cuoi_ngua_ai import mcp, cho_xong, G
from concurrent.futures import ThreadPoolExecutor
D = G + '/gen_ai/ui/hud/bieu_tuong/'; os.makedirs(D, exist_ok=True)
NEN = 'square skill icon, pixel art, dark navy blue background filling the whole square, '
DS = {
    'j_chem': NEN + 'no weapon, only a big bright white and pale blue crescent slash arc of light curving across the square, like a sword trail, motion streaks',
    'k_kiem': NEN + 'a glowing cyan flying sword diving down from the sky with a light trail and sparkles',
    'l_luot': NEN + 'a fast dash: swirling white wind gust streaks rushing to the right with afterimages',
    'n_ngua': 'square icon, pixel art, dark brown background filling the whole square, a brown horse head in profile with a red bridle and flowing mane',
    'thuoc_do': 'small round glass potion flask with red liquid and a cork, pixel art game item icon',
    'thuoc_xanh': 'small round glass potion flask with blue liquid and a cork, pixel art game item icon',
}
def lam(k):
    if os.path.exists(D + k + '.png'): return k + ' co roi'
    nb = k.startswith('thuoc')
    t = mcp('create_image_pixflux', {'description': DS[k], 'width': 48, 'height': 48, 'no_background': nb, 'detail': 'highly detailed', 'seed': 7})
    j = re.search(r'job_id: ([0-9a-f-]{36})', t)
    if not j: return k + ' loi ' + t[:200]
    cho_xong(j.group(1), D + k + '_{}.png', 1); os.replace(D + k + '_0.png', D + k + '.png'); return k + ' xong'
with ThreadPoolExecutor(6) as ex:
    for r in ex.map(lam, DS): print(r, flush=True)
