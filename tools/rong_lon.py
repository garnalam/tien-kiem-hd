"""Rồng lớn cuối chiêu 5 trượng nam (19/12): user chê rồng thân thẳng uốn dựng đứng trông dị tật -> gen riêng mỗi hướng bằng create_image_pro,
lấy rong_dai.png (rồng bay) làm mẫu để cùng màu, bờm, sừng. 160x160, 4 bản mỗi hướng -> gen_ai/ket_qua/thuy/hai_trieu/lon_<hướng>_<i>.png"""
import os, re, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cuoi_ngua_ai import mcp, tai_len, cho_xong
K = 'gen_ai/ket_qua/thuy/hai_trieu/'
CHUNG = (' It is exactly the same water dragon as the reference image: clear glowing deep blue and cyan water body with shiny water scales, a flowing white foam mane, '
         'long flowing whiskers, small antler horns, white foam highlights. Pixel art game spell effect, transparent background, nothing else.')
HUONG = {
    'east': 'A big water dragon rearing up tall out of a swirling splashing column of water at the bottom, its neck and upper body rising in a graceful S-curve, seen exactly from the side, the head at the top facing right with jaws wide open roaring, the front claws raised.',
    'south': 'A big water dragon rearing up tall out of a swirling splashing column of water at the bottom, seen from the front, its neck curving forward so the head at the top leans toward the viewer and looks straight down at the viewer, jaws wide open roaring, the face seen from the front, symmetric, the front claws spread to both sides.',
    'north': 'A big water dragon rearing up tall out of a swirling splashing column of water at the bottom, seen from directly behind, its back and the back of its head toward the viewer, the head at the top facing away from the viewer into the distance, we see its foam mane and horns from behind, the front claws spread to both sides.',
}


def lam(h, ref):
    t = mcp('create_image_pro', {'description': HUONG[h] + CHUNG, 'width': 160, 'height': 160, 'no_background': True, 'style_image_url': ref,
                                 'reference_images': [{'url': ref, 'usage': 'the dragon design: colours, water scales, foam mane, whiskers, horns, head shape'}], 'seed': 7})
    j = re.search(r'job_id"?\W+([0-9a-f-]{36})', t)
    if not j: print(h, t[:300], flush=True); return
    cho_xong(j.group(1), K + 'lon_' + h + '_{}.png', 4); print(h, 'xong', flush=True)


if __name__ == '__main__':
    ref = tai_len(K + 'rong_dai.png')
    with ThreadPoolExecutor(3) as ex: list(ex.map(lambda h: lam(h, ref), sys.argv[1:] or HUONG))
