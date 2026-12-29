"""Hiệu ứng chiêu 1 đao nam Xích Lửa (20/12). gen_ai/ket_qua/hoa/xich_lua/. Đao, xích, vệt lửa nhìn từ trên xuống: lúc dựng xoay theo vòng rồi ép dẹt theo mặt đất (gif_chieu_dao_nam.py).
   python tools/vfx_xich_lua.py khung [ten,...] [seed,...]   |   dong ten:anh.png[:cuoi.png] ..."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vfx_hai_trieu as v; from concurrent.futures import ThreadPoolExecutor
ai = v.ai; v.K = K = 'gen_ai/ket_qua/hoa/xich_lua/'; os.makedirs(K, exist_ok=True)
Y = ' Exquisite highly detailed pixel art game effect sprite, rich deep red, orange, gold and white-hot colors, crisp pixels, transparent background, nothing else: no character. The whole shape floats in the middle of the picture with empty space on every side and never touches the picture border.'
DAO = 'One single guandao polearm lying perfectly horizontal, perfectly straight pole, butt end at the far left, big blade at the far right: long dark red lacquered pole, gold dragon-head collar with a red tassel, one very large broad curved blade with a chipped jagged notch on its back edge, the sharp convex cutting edge facing down, '
T = {'dao': (144, 64, 4, DAO + 'plain polished silver steel blade. A small iron ring at the butt end.'),
     'dao_lua': (168, 88, 4, DAO + 'the blade heated orange-hot with white-hot cutting edge, long sharp flames streaming upward and backward from the back of the blade like from a torch racing downward. A small iron ring at the butt end.'),
     'xich': (256, 40, 1, 'One perfectly straight horizontal heavy iron chain stretched tight from the left to the right, large clear interlocking oval links all the same size, dark iron glowing red-hot at the edges, small flames licking along it.'),
     'duoi': (256, 256, 1, 'A huge circular comet trail of fire seen from directly above: one thin sharp ring-shaped swoosh around a large empty center, the head of the trail at the right side is thick and white-hot, then golden, orange and dark red as it goes back around the circle, getting thinner and breaking into sharp flame tongues and embers at the tail after three quarters of the circle.'),
     'vong': (232, 168, 1, 'A large ring of fire burning on the ground seen at a low angle as a wide flattened ellipse with a big empty center, sharp slender flame tongues standing upright all along the ring, short flames at the far side, taller flames at the near side, glowing golden base line, a few embers.'),
     'bung': (256, 224, 1, 'A huge majestic ring-shaped wall of fire erupting upward from the ground, seen at a low angle: a wide flattened ellipse of tall roaring slender flames standing upright all around a big empty center, white-hot and gold at the base, orange then dark red at the sharp tips, embers flying up.'),
     'trung': (144, 120, 4, 'The flash of a red-hot blade cutting sideways: one long thin razor-sharp horizontal white-hot slash line with a small star flash in its middle, long thin orange sparks flying to the right, a few molten drops.'),
     'dat': (168, 120, 4, 'The ground struck by a heavy pole, seen at a low angle: black cracked earth with bright molten orange cracks spreading like a star, broken stones jumping up, a crown of sharp short flames and embers bursting up from the center.'),
     'vo': (144, 144, 4, 'A burning iron chain shattering in the air: separate broken glowing oval chain links flying apart in all directions, each link turning into embers and sparks, no rope, dynamic.')}
v.DONG = {'xich2': (8, 'The chain stays perfectly straight and still in the same place, same links; only the small flames and the red-hot glow along it flicker, seamless loop.'),
          'dao_lua': (8, 'The guandao stays perfectly still in the same place; only the flames on the back of the blade stream and flicker, seamless loop.'),
          'xich': (8, 'The chain stays perfectly straight and still in the same place; only the small flames and the red-hot glow along it flicker, seamless loop.'),
          'duoi': (8, 'The ring-shaped fire trail stays in exactly the same place and shape; only its flame tongues flicker and stream backward, embers drift, seamless loop.'),
          'vong': (10, 'The ring of fire keeps burning in the same place with the same shape; its upright flame tongues dance and flicker, embers rise, seamless loop.'),
          'bung': (8, 'The wall of fire surges up higher, then the flames tear off upward, thin out into embers and vanish completely.'),
          'trung': (8, 'The slash flashes bright, sparks fly far to the right, everything fades and vanishes completely.'),
          'dat': (10, 'Stones and flames burst up from the crack and fall back, flames die down, the cracks cool from orange to dark, everything fades away completely.'),
          'dat2': (8, 'The molten light in the cracks pulses once, then slowly cools from bright orange to dark red, small flames die down, the loose stones fall and stay, the shape of the cracked ground stays exactly the same.'),
          'dat3': (8, 'The small crown of flames flares up once, then dies down, the glowing cracks slowly cool from orange to dark red, the shape of the cracked ground stays exactly the same.'),
          'vo': (10, 'The broken links fly apart and fall, burning away into embers and sparks, everything vanishes completely.')}


def mot(a):
    t, s = a; w, h, n, d = T[t]; q = dict(description=d + Y, width=w, height=h, no_background=True, seed=s)
    if t.startswith('dao'): q['reference_images'] = [{'url': REF, 'usage': 'the exact guandao weapon design: blade shape, gold collar, tassel, pole, pixel size and style'}]
    r = ai.mcp('create_image_pro', q); m = re.search(r'job_id"?\W+([0-9a-f-]{36})', r)
    if not m: print(t, r[:300]); return
    ai.cho_xong(m.group(1), f'{K}p_{t}_{s}_' + '{}.png', n); print(t, s, flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'khung':
        REF = ai.tai_len('gen_ai/don_moi/hoa_dai_dao/goc_south.png')
        ts = sys.argv[2].split(',') if len(sys.argv) > 2 else list(T); bs = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else None
        with ThreadPoolExecutor(10) as ex: list(ex.map(mot, [(t, s) for t in ts for s in (bs or ((1, 2, 3) if T[t][2] == 1 else (1,)))]))
    else:
        with ThreadPoolExecutor(6) as ex: list(ex.map(lambda a: v.dong(*a.split(':')), sys.argv[2:]))
