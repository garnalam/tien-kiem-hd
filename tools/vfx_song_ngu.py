"""Hiệu ứng chiêu 5 quạt nữ Song Ngư Thái Cực (20/12). gen_ai/ket_qua/thuy/song_ngu/. Cá nhìn từ trên xuống, thân thẳng, đầu bên phải: lúc dựng uốn theo đường bơi (gif_chieu_quat_nu.py).
   python tools/vfx_song_ngu.py khung [ten,...] [seed,...]   |   dong ten:anh.png[:cuoi.png] ...
   ct / cx = cá lớn trắng / xanh thẳm, nt / nx = cá nhỏ, dia = mặt nước thái cực nhìn thẳng từ trên, trung = nước tóe lúc cá quật trúng, khep = vòng nước bung lúc hai cá khép lại"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vfx_hai_trieu as v; from concurrent.futures import ThreadPoolExecutor
ai = v.ai; v.K = K = 'gen_ai/ket_qua/thuy/song_ngu/'; os.makedirs(K, exist_ok=True)
Y = ' Exquisite highly detailed pixel art game effect sprite, transparent background, nothing else: no character. The whole shape floats in the middle of the picture with empty space on every side and never touches the picture border.'
CA = 'One magnificent sacred koi fish seen from directly above, swimming to the right, body perfectly straight and horizontal like a spine on the middle line, broad round head at the right, body tapering to the left into very long flowing silky veil tail fins, two wide veil side fins spread symmetrically up and down, '
TR = 'made of luminous pure white foam water with pale cyan shading and fine scales, one round deep indigo spot on top of its head.'
XA = 'made of deep indigo and midnight blue water with bright azure rim light and fine scales, one round glowing white spot on top of its head.'
T = {'ct': (256, 104, 1, CA + TR), 'cx': (256, 104, 1, CA + XA), 'nt': (136, 64, 4, CA + TR), 'nx': (136, 64, 4, CA + XA),
     'dia': (256, 256, 1, 'A perfectly round taiji yin-yang disc made of swirling water seen from directly above: one half pure white foam water, the other half deep indigo-blue water, flowing into each other along a smooth S curve with elegant ancient Chinese wave lines, soft foam spray around the rim. No fish, no dots.'),
     'trung': (144, 144, 4, 'A heavy water impact splash: bright white flash in the center, thick curled splashes of white foam water and deep indigo water bursting outward in all directions, round droplets.'),
     'khep': (232, 144, 1, 'A huge wide shockwave of water bursting outward on the ground seen at a low angle: one flat elliptical ring of tall curling waves leaning outward, half of it pure white foam and half deep indigo-blue water, empty calm center.')}
v.DONG = {'ct': (8, 'The fish swims in place: its long veil tail and side fins ripple softly in waves, body and head stay straight and in the same place, same size, seamless loop.'),
          'trung': (10, 'The splash bursts outward at once, droplets fly away and fall, everything vanishes completely.'),
          'khep': (10, 'The ring of waves rushes outward getting wider and lower, breaks into foam and droplets and vanishes completely.')}
for k in ('cx', 'nt', 'nx'): v.DONG[k] = v.DONG['ct']


def mot(a):
    t, s = a; w, h, n, d = T[t]; r = ai.mcp('create_image_pro', dict(description=d + Y, width=w, height=h, no_background=True, seed=s)); m = re.search(r'job_id"?\W+([0-9a-f-]{36})', r)
    if not m: print(t, r[:300]); return
    ai.cho_xong(m.group(1), f'{K}p_{t}_{s}_' + '{}.png', n); print(t, s, flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'khung':
        ts = sys.argv[2].split(',') if len(sys.argv) > 2 else list(T); bs = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else None
        with ThreadPoolExecutor(8) as ex: list(ex.map(mot, [(t, s) for t in ts for s in (bs or ((1, 2, 3) if T[t][2] == 1 else (1,)))]))
    else:
        with ThreadPoolExecutor(6) as ex: list(ex.map(lambda a: v.dong(*a.split(':')), sys.argv[2:]))
