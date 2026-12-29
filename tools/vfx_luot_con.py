"""Hiệu ứng chiêu 2 phi tiêu nữ Lướt Cồn (user chọn A 22/12). gen_ai/ket_qua/hoa/luot_con/. Không tự vẽ: khung create_image_pro, chuyển động animate_image (vfx_hai_trieu.dong).
   PIXELLAB_KHOA=2 python tools/vfx_luot_con.py khung [ten,...] [seed,...]   |   dong ten:anh.png[:cuoi.png] ...
con: ngọn cồn cát cháy nhìn ngang (cuộn sang phải), go: gờ cát vừa nhô lên, trao: cồn đã đổ thành dòng cát cháy loang; cot / cot_go / cot_trao: như trên nhưng nhìn chính diện (hướng xuống, lên).
toe: cát cháy tóe sau phi tiêu đang lướt; bui: bụi cát bật lên lúc đáp."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vfx_hai_trieu as v; from concurrent.futures import ThreadPoolExecutor
ai = v.ai; v.K = K = 'gen_ai/ket_qua/hoa/luot_con/'; os.makedirs(K, exist_ok=True)
Y = (' Exquisite highly detailed pixel art game effect, elegant like an East Asian painting, colors of burning desert sand: white-gold, golden yellow, amber, orange, deep red brown outline, crisp pixels, '
     'high contrast, transparent background, nothing else: no person, no weapon, no text. Everything inside the picture with empty margin, nothing cut off.')
_C = 'clearly made of grainy golden desert sand with dune ripples, not water, the crest blazing with flames'
T = {'con': (288, 208, f'A colossal breaking dune crest of burning sand seen from the side, rushing to the right like a towering curling wave, {_C}: the curling top edge glowing white gold, thick plumes of fiery sand dust spraying off the crest, the base sweeping along the ground.'),
     'go': (288, 208, f'At the bottom of the picture only: a long low ridge of burning golden sand just starting to rise from the ground, seen from the side, a small glowing crest on its top, little flames and sand dust, {_C}. The upper two thirds of the picture are empty.'),
     'trao': (288, 208, 'At the bottom of the picture: a collapsed dune crest of burning sand crashing down and spreading low and wide along the ground to the right as a rolling surge of golden sand, flames and embers, billowing dust clouds, a low sand mound glowing orange. The upper half of the picture is mostly empty.'),
     'cot': (256, 224, f'A colossal breaking dune crest of burning sand seen from the front, a towering curved wall rushing toward the viewer, its glowing white gold lip curling over toward the viewer, {_C}, plumes of fiery sand dust, the base sweeping along the ground, both sides tapering lower.'),
     'cot_go': (256, 224, f'At the bottom of the picture only: a low wide ridge of burning golden sand just starting to rise from the ground, seen from the front, a small glowing crest along its top, little flames and dust, {_C}. The upper two thirds of the picture are empty.'),
     'cot_trao': (256, 224, 'At the bottom of the picture: a collapsed dune crest of burning sand crashing down toward the viewer and spreading low and wide along the ground, seen from the front, rolling golden sand, flames and embers, billowing dust clouds. The upper half of the picture is mostly empty.'),
     'phun': (192, 128, 'A plume of fiery sand spray blown forward and to the right off the top of a breaking crest: a fan of glowing golden sand grains, tiny embers and wisps of flame streaming out from the lower left, thinning out to the right.'),
     'bui': (160, 96, 'A small puff of glowing golden sand bursting up and outwards from one point on the ground, seen from the side, low and wide, fine grains and tiny embers.')}
v.DONG = {'day': (6, 'The low ridge of burning sand rises and grows into a towering curling crest, sand pouring upward, flames flaring along the top, the crest curls forward.'),
          'cuon': (6, 'The towering crest of burning sand churns in place: sand streams up its face, the curling lip rolls forward, flames flicker along the crest, fiery dust sprays off the top. Seamless loop.'),
          'do': (6, 'The towering crest of burning sand curls over and crashes down forward, collapsing into a low rolling surge of sand and flames spreading along the ground.'),
          'tan': (6, 'The low surge of burning sand settles, the flames die down, the dust drifts away and thins, the glowing sand cools and fades away completely.'),
          'toe': (8, 'The spray of molten sand keeps fanning up and back from the bottom right, grains and sparks flying out and falling, flames flickering. Seamless loop.'),
          'bui': (8, 'The puff of sand bursts outwards and upwards, spreads wider and lower, then falls and fades away completely.')}


def mot(a):
    t, s = a; w, h, d = T[t]; q = dict(description=d + Y, width=w, height=h, no_background=True, seed=s, reference_images=[{'url': ai.tai_len('gen_ai/ket_qua/hoa/rong_thuc/p_chom_1_0.png'), 'usage': 'only the pixel art rendering style: dark outlines, glowing orange-red-gold fire shading; do not draw this dragon'}])
    r = ai.mcp('create_image_pro', q); m = re.search(r'job_id"?\W+([0-9a-f-]{36})', r)
    if not m: print(t, r[:300]); return
    ai.cho_xong(m.group(1), f'{K}p_{t}_{s}_' + '{}.png', 1); print(t, s, flush=True)


v.DONG.update({
    'cchay': (8, 'The towering crest of burning sand rushes forward with great power: sand surges up its face in fast streaks, the glowing lip curls over and pours forward in a cascade of burning sand and flames, then a new lip rises up again from the face. Strong constant motion, seamless loop.'),
    'cvo': (8, 'The towering crest of burning sand heaves and swells: the lip stretches higher and further forward, flames blaze up along the crest, burning sand spills off the lip and falls in front, the whole wave sways. Strong constant motion, seamless loop.'),
    'phun': (8, 'The fiery sand spray keeps blowing out to the right in fast gusts, grains and embers streaming away, flames flickering. Seamless loop.')})
for _a, _b in (('cday', 'day'), ('ccuon', 'cuon'), ('cdo', 'do'), ('ctan', 'tan')): v.DONG[_a] = (8, v.DONG[_b][1])      # ngang 320x224 chỉ đủ 6 khung (phải số chẵn), chính diện 256x224 đủ 8


if __name__ == '__main__':
    if sys.argv[1] == 'khung':
        ts = sys.argv[2].split(',') if len(sys.argv) > 2 else list(T); bs = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else (1, 2)
        with ThreadPoolExecutor(14) as ex: list(ex.map(mot, [(t, s) for t in ts for s in bs]))
    else:
        with ThreadPoolExecutor(10) as ex: list(ex.map(lambda a: v.dong(*a.split(':')), sys.argv[2:]))
