"""Sửa riêng cây trâm của mũ số 1 (29/12, user: "cái trâm cài nhìn hơi thô"): vẽ tiếp từ hình tram3_1, khăn đen và lụa đỏ giữ nguyên.
   PIXELLAB_KHOA=3 python tools/mu_tram.py ve <seed> <tên,...>   -> gen_ai/trang_bi/mu/dep/<tên>_<seed>/"""
import os, sys; sys.path.insert(0, 'tools')
from mu_dep import *
GIU = (' Change only the hairpin. The black silk wrap with gold edges, the crimson red ribbons, the high silver ponytail, the hair, face, body, clothes and pose stay exactly the same. The same hairpin in the same size in every frame, seen from the matching direction. '
       'It is fine jewellery made by a master goldsmith: slim, elegant and precise, with a clean thin dark outline, never thick, chunky or toy like. Crisp clean pixel art, no cross shape, no background.')
TRAM = {
    'tramA': 'Replace the big thick golden sword hairpin with one very slender straight golden hairpin, only two pixels thick, thrust through the black hair wrap at a gentle slant. Its short tip shows on one side; on the other side it ends in a tiny neat antique sword hilt: a small slim guard and a small round pommel. It reaches only a little past the hair on both sides.',
    'tramB': 'Replace the big thick golden sword hairpin with one slim polished dark steel hairpin shaped like a delicate broken sword blade, two pixels thick with a bright fine edge, thrust through the black hair wrap at a gentle slant; its short tip shows on one side and on the other side it ends in a small golden curling cloud head. It reaches only a little past the hair on both sides.',
    'tramC': 'Replace the big thick golden sword hairpin with one slender golden hairpin, two pixels thick, thrust through the black hair wrap at a gentle slant, ending in a small elegant golden sword pommel from which one short thin crimson red tassel hangs beside the wrap. The tip on the other side is short and fine. It reaches only a little past the hair on both sides.',
}


def ve(seed, ten):
    import cuoi_ngua_ai as ai; from thay_ao import cho_job; from concurrent.futures import ThreadPoolExecutor
    g = D + 'goc_tram/'; os.makedirs(g, exist_ok=True)
    for i, (bo, h, c) in enumerate(MAU): cua(lap('tram3_1', i), h).save(f'{g}{i}.png')
    with ThreadPoolExecutor(5) as ex: u = list(ex.map(lambda i: ai.tai_len(f'{g}{i}.png'), range(9)))
    def mot(a):
        t, s = a; d = f'{D}{t}_{s}/'; os.makedirs(d, exist_ok=True)
        r = ai.mcp('edit_image', dict(image_urls=u, description=TRAM[t] + GIU, width=80, height=80, seed=int(s), no_background=True)); j = cho_job(r)
        if not j: print(t, r[:300]); return
        open(d + 'job.txt', 'w').write(j); ai.cho_xong(j, d + 've_{}.png', 9); print(t, s, 'xong', flush=True)
    with ThreadPoolExecutor(6) as ex: list(ex.map(mot, [(t, s) for t in ten.split(',') for s in seed.split(',')]))


if __name__ == '__main__': ve(*sys.argv[2:])
