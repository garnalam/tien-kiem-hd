"""Hiệu ứng chiêu 3 đao nam Đốt Máu (20/12). gen_ai/ket_qua/hoa/dot_mau/. dai = dải lửa thẳng dữ dội, lúc dựng uốn theo đường mũi đao (gif_chieu_dao_nam.py).
   python tools/vfx_dot_mau.py khung [ten,...] [seed,...]   |   dong ten:anh.png[:cuoi.png] ..."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vfx_hai_trieu as v; from concurrent.futures import ThreadPoolExecutor
ai = v.ai; v.K = K = 'gen_ai/ket_qua/hoa/dot_mau/'; os.makedirs(K, exist_ok=True)
Y = ' Exquisite highly detailed pixel art game effect sprite, rich deep red, orange, gold and white-hot colors, crisp pixels, transparent background, nothing else: no character. The whole shape floats in the middle of the picture with empty space on every side and never touches the picture border.'
DAO = 'One single guandao polearm lying perfectly horizontal, perfectly straight pole, butt end at the far left, big blade at the far right: long dark red lacquered pole, gold dragon-head collar with a red tassel, one very large broad curved blade with a chipped jagged notch on its back edge, the sharp convex cutting edge facing down, '
T = {'dao': (144, 64, 4, DAO + 'exactly the same weapon as in the reference, same size, same shape, same position, but the whole blade is glowing red hot like iron in a forge: bright yellow-white along the cutting edge, orange in the middle, deep red near the back edge, thin lava cracks in the steel. No flames around it.'),
     'dai': (256, 80, 1, 'One long savage streak of fire lying perfectly horizontal and straight: the right end is the bright white-hot head with a razor-sharp front, then yellow, orange and dark red toward the left, the upper edge smooth and sharp, the lower edge torn into long wild flame tongues all streaming to the left, getting thinner until it ends in needle-pointed wisps and embers at the far left.'),
     'bung': (232, 168, 1, 'A majestic eruption of fire around an empty center, seen at a low angle: a low wide ring of flames on the ground, from it on the left and the right side tall elegant curved tongues of fire rise and bend inward at their tips like a crown, the middle completely empty, embers and ash flying up.'),
     'gam': (256, 128, 1, 'A thin shock wave of heat spreading over the ground around a completely empty center, seen at a low angle as a wide flat ellipse: one sharp thin ring of bright orange light, outside of it fine streaks of dust and embers blown outward in all directions, airy and elegant.'),
     'dap': (256, 112, 1, 'A line of fire running along the ground to the right, seen at a low angle: thin cracked dark ground plates with glowing lava between them, a row of sharp elegant flame tongues bursting out, small at the left end and tall at the right end, both ends tapering naturally, embers.'),
     'no': (136, 120, 4, 'The impact of a red-hot heavy blade: a sharp white-hot star flash in the middle, long thin flame tongues and molten steel drops thrown outward to the right, a few dark smoke wisps, asymmetric and violent, not a round ball.'),
     'tu': (144, 120, 1, 'Many fine glowing embers and thin curved threads of red and orange light rising slowly from the ground and being drawn together toward the middle, sparse and delicate, empty in between, like the first breath of a great fire.'),
     'chay': (80, 80, 4, 'Sparse ragged fire clinging to something invisible: five or six thin torn flame tongues of very different heights, scattered apart from each other with empty gaps between them, sharp curved tips all leaning slightly to the left, no round bases, no teardrop shapes, orange and dark red with thin yellow cores, a few embers.'),
     'vien': (96, 48, 4, 'A long low fringe of fire running along an invisible horizontal line: many thin torn flame tongues of different heights streaming up and to the left, sharp tips, thin yellow line at the bottom, orange and dark red above, both ends tapering to nothing, no round shapes.'),
     'lua': (56, 64, 4, 'A small wild flame burning in the air, three separate slender tongues of orange fire licking upward, yellow core, dark red tips, two embers.')}
v.DONG = {'dai': (8, 'The streak of fire stays in exactly the same place, same length and thickness; its flame tongues and inner glow stream from the right end toward the left, seamless loop.'),
          'bung': (12, 'The ring of fire erupts violently upward, the tall tongues reach their full height, then collapse, thin out, turn into rising embers and vanish completely.'),
          'gam': (8, 'The ring of light and dust streaks spreads quickly outward in all directions, gets thinner and vanishes completely.'),
          'dap': (12, 'The flames shoot up one after another from left to right, reach full height, then shrink and die out; only dim glowing cracks and embers remain.'),
          'no': (8, 'The flash bursts, flames and molten drops fly outward, thin out into sparks and vanish completely.'),
          'tu': (12, 'The embers and threads of light rise slowly and flow toward the middle, seamless loop.'),
          'chay': (8, 'The thin flame tongues flicker and wave upward in place, seamless loop.'),
          'vien': (8, 'The fringe of flames flickers and streams upward to the left in place, seamless loop.'),
          'lua': (8, 'The small flame flickers upward in place, seamless loop.')}


def mot(a):
    t, s = a; w, h, n, d = T[t]; q = dict(description=d + Y, width=w, height=h, no_background=True, seed=s)
    if t == 'dao': q['reference_images'] = [{'url': REF, 'usage': 'the exact guandao weapon design: blade shape, gold collar, tassel, pole, pixel size and style'}]
    r = ai.mcp('create_image_pro', q); m = re.search(r'job_id"?\W+([0-9a-f-]{36})', r)
    if not m: print(t, r[:300]); return
    ai.cho_xong(m.group(1), f'{K}p_{t}_{s}_' + '{}.png', n); print(t, s, flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'khung':
        REF = ai.tai_len('gen_ai/ket_qua/hoa/xich_lua/p_dao_1_0.png')
        ts = sys.argv[2].split(',') if len(sys.argv) > 2 else list(T); bs = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else None
        with ThreadPoolExecutor(10) as ex: list(ex.map(mot, [(t, s) for t in ts for s in (bs or ((1, 2) if T[t][2] == 1 else (1,)))]))
    else:
        with ThreadPoolExecutor(6) as ex: list(ex.map(lambda a: v.dong(*a.split(':')), sys.argv[2:]))
