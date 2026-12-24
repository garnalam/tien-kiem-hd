"""Hiệu ứng chiêu 2 phi tiêu nam Thằng Tiêu (21/12). gen_ai/ket_qua/hoa/thang_tieu/. Không tự vẽ: khung bằng create_image_pro, chuyển động bằng animate_image (vfx_hai_trieu.dong).
   python tools/vfx_ghim_bong.py khung [ten,...] [seed,...]   |   dong ten:anh.png[:cuoi.png] ...
day: dây lửa (lặp, uốn theo đường cong giữa tay và tiêu), trung: chỗ tiêu trúng, vet8: vệt lửa sau tiêu lúc quất,
tam: số tám lửa lớn (khung từ bản phác phac_tie3b/vong_day_0.png) bừng lên rồi cháy tan."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vfx_hai_trieu as v; from concurrent.futures import ThreadPoolExecutor
ai = v.ai; v.K = K = 'gen_ai/ket_qua/hoa/thang_tieu/'; os.makedirs(K, exist_ok=True)
Y = (' Exquisite highly detailed pixel art game effect sprite, colors of red-hot iron and fire on dark shadow: white-gold, golden yellow, orange, scarlet, deep crimson, black, crisp pixels, '
     'high contrast, transparent background, nothing else: no person, no weapon, no shuriken, no text. The whole shape floats in the middle with empty margin around it.')
T = {'day': (256, 24, 1, 'One extremely thin straight horizontal rope of fire stretched from the far left edge to the far right edge, a one-pixel bright white-gold core inside a slim orange and crimson glow, a few tiny sparks, slender and elegant.'),
     'trung': (128, 128, 1, 'A sharp metal impact where a spinning blade on a rope strikes: a bright white-gold star flash, a short fan of long thin orange sparks flying out to the right, a thin crimson shock ring.'),
     'vet8': (128, 128, 1, 'A short curved comet trail of fire left by a blade whirling fast on a rope: a white-hot head at the right end, a slender bending crescent of orange and crimson flame behind it, sparks, fading to dark red.')}
v.DONG = {'day': (8, 'The fire rope stays in exactly the same place and shape, light flickers along it, tiny sparks fly off, seamless loop.'),
          'trung': (8, 'The impact flashes bright, the sparks fly out fast and thin out, the shock ring expands and everything vanishes completely.'),
          'vet8': (8, 'The curved fire trail stays in the same place, flames flicker and stream along it, seamless loop.'),
          'tam': (10, 'The huge figure-eight of fire flares up bright, then burns away from one end around to the other, breaking into embers and sparks that drift and vanish completely.')}


def mot(a):
    t, s = a; w, h, n, d = T[t]; r = ai.mcp('create_image_pro', dict(description=d + Y, width=w, height=h, no_background=True, seed=s)); m = re.search(r'job_id"?\W+([0-9a-f-]{36})', r)
    if not m: print(t, r[:300]); return
    ai.cho_xong(m.group(1), f'{K}p_{t}_{s}_' + '{}.png', n); print(t, s, flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'khung':
        ts = sys.argv[2].split(',') if len(sys.argv) > 2 else list(T); bs = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else None
        with ThreadPoolExecutor(14) as ex: list(ex.map(mot, [(t, s) for t in ts for s in (bs or (1, 2))]))
    else:
        with ThreadPoolExecutor(10) as ex: list(ex.map(lambda a: v.dong(*a.split(':')), sys.argv[2:]))
