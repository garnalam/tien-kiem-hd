"""Khung chính đẹp cho chiêu 1 quạt nữ Soi Bóng Nước bằng create_image_pro (bản pixen ra hồ xây gạch). python tools/vfx_soi_bong_pro.py [ten,...] [seed,...] -> gen_ai/ket_qua/thuy/soi_bong/p_<ten>_<seed>_<n>.png"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cuoi_ngua_ai as ai
from concurrent.futures import ThreadPoolExecutor
K = 'gen_ai/ket_qua/thuy/soi_bong/'
Y = ' Elegant detailed pixel art game effect sprite, refined shading, transparent background, nothing else: no character, no stone rim, no wall, no soil, no plants, no frame, no basin.'
T = {'guong': (256, 144, 1, 'A thin film of perfectly still clear water spread directly on flat ground like a spilled mirror, one large wide ellipse seen from above at an angle. Glassy translucent blue: deep clear azure in the center fading to pale cyan at the edge, a thin soft white foamy edge with small natural curls, long soft diagonal light reflections, two very faint wide ripples, tiny sparkles.'),
     'vo': (256, 192, 1, 'A wide still sheet of water bursting upward all at once: a low crown of many slender curling tongues of clear azure water rising from one wide flat ellipse, tallest in the middle, with white foam tips and flying round droplets, airy and see-through, graceful like opened petals of water, seen slightly from above.'),
     'toe': (96, 128, 4, 'A slender graceful splash of clear azure water leaping up from a calm surface: narrow foot with a small flat ripple ring, body curving up and opening at the top into a few curling tongues with white foam tips and droplets.'),
     'cham': (112, 112, 4, 'The impact of a soft strong slap seen from the side: a small bright white flash, around it a crisp round burst of thin curved clear azure water strokes of different lengths with white tips, droplets flying outward, light and airy, not a flower, not a wheel.')}


def mot(a):
    t, s = a; w, h, n, d = T[t]
    r = ai.mcp('create_image_pro', dict(description=d + Y, width=w, height=h, no_background=True, seed=s)); m = re.search(r'job_id"?\W+([0-9a-f-]{36})', r)
    if not m: print(t, r[:300]); return
    ai.cho_xong(m.group(1), f'{K}p_{t}_{s}_' + '{}.png', n); print(t, s, flush=True)


if __name__ == '__main__':
    ts = sys.argv[1].split(',') if len(sys.argv) > 1 else list(T); bs = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else None
    V = [(t, s) for t in ts for s in (bs or ((1, 2, 3) if T[t][2] == 1 else (1,)))]
    with ThreadPoolExecutor(8) as ex: list(ex.map(mot, V))
