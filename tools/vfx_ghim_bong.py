"""Hiệu ứng chiêu 2 phi tiêu nam Ghim Bóng (21/12). gen_ai/ket_qua/hoa/ghim_bong/. Không tự vẽ: khung bằng create_image_pro, chuyển động bằng animate_image (vfx_hai_trieu.dong).
   python tools/vfx_ghim_bong.py khung [ten,...] [seed,...]   |   dong ten:anh.png[:cuoi.png] ...
cam_no: tiêu cắm đất (một lần), lua_cam: lửa cháy quanh chỗ tiêu cắm (lặp), duong: rãnh lửa chạy dọc mặt đất (lặp, kéo giữa hai điểm),
bong: bóng quái bị ghim bốc cháy (lặp), rach: bóng rách toạc thành mảnh đen cháy tan (một lần), cang: sợi chỉ lửa căng từ tay anh tới tiêu lúc giật."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vfx_hai_trieu as v; from concurrent.futures import ThreadPoolExecutor
ai = v.ai; v.K = K = 'gen_ai/ket_qua/hoa/ghim_bong/'; os.makedirs(K, exist_ok=True)
Y = (' Exquisite highly detailed pixel art game effect sprite, colors of red-hot iron and fire on dark shadow: white-gold, golden yellow, orange, scarlet, deep crimson, black, crisp pixels, '
     'high contrast, transparent background, nothing else: no person, no weapon, no shuriken, no text. The whole shape floats in the middle with empty margin around it.')
T = {'cam_no': (128, 96, 1, 'A blade biting hard into the ground seen from the side in a top-down game: a burst of dirt clods, small rocks and sparks thrown up in a V shape from one point on the ground, a bright white-gold flash at the point, a low ring of dust spreading flat along the ground.'),
     'lua_cam': (96, 64, 1, 'A small fierce fire burning flat on the ground around a point where a blade is stuck, seen from a high side angle: a low ring of red and orange flame tongues, a glowing molten crack under them, sparks rising.'),
     'duong': (256, 32, 1, 'One long thin straight horizontal crack in the ground filled with racing fire, seen from a high angle so it is very flat: a glowing white-gold and orange molten line, small flame tongues licking up along it, sparks, slender and precise.'),
     'bong': (128, 64, 1, 'A dark flat oval shadow lying on the ground seen from a high angle, very flat and wide, pierced at its centre by a short vertical nail of white-gold fire, its whole outline burning with thin crimson flames, glowing red cracks spreading through the shadow like veins.'),
     'rach': (128, 96, 1, 'A flat dark shadow lying on the ground being torn apart: ragged black shreds ripping off and flying upward, burning away at their edges into red embers and grey ash, a bright crimson tear through its middle.'),
     'cang': (256, 32, 1, 'One extremely thin straight horizontal thread of red fire stretched tight from the far left edge to the far right edge, vibrating, a one-pixel white-gold core with a crimson glow, tiny sparks along it.')}
v.DONG = {'cam_no': (8, 'The flash bursts, dirt clods and sparks fly up and out in a V and fall back, the dust ring spreads flat along the ground and fades away completely.'),
          'lua_cam': (8, 'The low ring of flames burns and flickers in exactly the same place, flame tongues lick up and sparks rise, seamless loop.'),
          'duong': (8, 'The fire crack stays in exactly the same place and shape, flames flicker along it and sparks stream up, seamless loop.'),
          'bong': (8, 'The shadow stays in exactly the same place and shape, its burning outline flickers, the red veins pulse, the fire nail flickers, seamless loop.'),
          'rach': (10, 'The shadow tears apart through the middle, the black shreds rip off and fly upward while burning into embers and ash, until nothing is left at all.'),
          'cang': (8, 'The fire thread stays in exactly the same place, it vibrates and flickers, sparks fly off it, seamless loop.')}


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
