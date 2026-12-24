"""Hiệu ứng chiêu 1 MỚI phi tiêu nam Ảnh Bộ Liên Trảm (21/12). gen_ai/ket_qua/hoa/lien_tram/. Không tự vẽ: khung create_image_pro, chuyển động animate_image (vfx_hai_trieu.dong).
   python tools/vfx_lien_tram.py khung [ten,...] [seed,...]   |   dong ten:anh.png[:cuoi.png] ...
cat: vệt cắt lửa mảnh hình lưỡi liềm khi anh cầm tiêu cắt ngang, va: tia va kim loại khi trúng, ranh: rãnh lửa dài nằm trên đất (xoay theo từng cạnh chữ Z),
bung: cột lửa mảnh bùng ở chỗ quái đứng lúc chốt."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vfx_hai_trieu as v; from concurrent.futures import ThreadPoolExecutor
ai = v.ai; v.K = K = 'gen_ai/ket_qua/hoa/lien_tram/'; os.makedirs(K, exist_ok=True)
Y = (' Exquisite highly detailed pixel art game effect sprite, colors of red-hot iron and fire on dark shadow: white-gold, golden yellow, orange, scarlet, deep crimson, black, crisp pixels, '
     'high contrast, transparent background, nothing else: no person, no weapon, no shuriken, no text. The whole shape floats in the middle with empty margin around it.')
T = {'cat': (160, 96, 1, 'One slender crescent arc of fire left by a fast horizontal knife slash: a razor thin bright white-gold leading edge on the right, a sweeping sharp crescent of orange and crimson flame tapering to a needle point at both ends, a few sparks, elegant.'),
     'va': (96, 96, 1, 'A sharp metal slash impact: a small bright white-gold star flash, a short fan of long thin orange sparks flying out to the right, a thin diagonal crimson cut line.'),
     'ranh': (256, 48, 1, 'A long straight narrow strip of fire burning low along the ground from the far left edge to the far right edge, seen from a low side angle: thin tongues of orange and scarlet flame with white-gold hot spots along a glowing crack, black smoke wisps, slender.'),
     'bung': (96, 192, 1, 'A tall slender column of fire erupting straight up from the ground: a narrow white-gold core, swirling orange and crimson flames rising and thinning to a point, embers flying, elegant and majestic, not fat.')}
v.DONG = {'cat': (8, 'The fire crescent sweeps open from left to right and then thins out from the tail, breaking into sparks that vanish completely.'),
          'va': (8, 'The impact flashes bright, the sparks fly out fast and thin out, everything vanishes completely.'),
          'ranh': (10, 'The fire strip ignites from the left end and races to the right end, flares up, then burns down to embers and vanishes completely.'),
          'bung': (10, 'The fire column bursts up from the ground fast, flares tall and bright, then thins and burns away into rising embers that vanish completely.')}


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
