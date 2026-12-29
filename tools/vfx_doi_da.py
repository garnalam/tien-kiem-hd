"""Hiệu ứng chiêu 1 phi tiêu nam Dội Đá (21/12). gen_ai/ket_qua/hoa/doi_da/. Không tự vẽ: khung bằng create_image_pro, chuyển động bằng animate_image (vfx_hai_trieu.dong).
   python tools/vfx_doi_da.py khung [ten,...] [seed,...]   |   dong ten:anh.png[:cuoi.png] ...
soi: sợi sắt nung đỏ nằm ngang (kéo dài, xoay giữa hai điểm dội), doi: tia lửa chỗ tiêu dội, cua: vết cứa bùng lửa trên địch, bat: chớp sáng lúc bắt tiêu."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vfx_hai_trieu as v; from concurrent.futures import ThreadPoolExecutor
ai = v.ai; v.K = K = 'gen_ai/ket_qua/hoa/doi_da/'; os.makedirs(K, exist_ok=True)
Y = (' Exquisite highly detailed pixel art game effect sprite, colors of red-hot iron and fire: white-gold, golden yellow, orange, scarlet, deep crimson, a little black smoke, crisp pixels, '
     'high contrast, transparent background, nothing else: no person, no weapon, no shuriken, no text. The whole shape floats in the middle with empty margin around it.')
T = {'soi': (256, 48, 1, 'One extremely thin straight horizontal thread of red-hot iron stretched from the far left edge to the far right edge, like a glowing wire just pulled from a forge: a one-pixel white-gold core, '
                         'an orange glow around it, a few tiny drops of molten metal and embers hanging under it, slender and elegant.'),
     'doi': (96, 96, 1, 'A small sharp spark burst where a spinning iron blade ricochets: a bright white-gold four-pointed star flash in the center, short straight sparks shooting out in a fan, a few orange embers, tiny.'),
     'cua': (128, 128, 1, 'A sharp cut that bursts into fire: one short thin diagonal white-gold slash line from lower left to upper right, red and orange flames bursting out sideways along it, embers flying, wisps of black smoke.'),
     'bat': (96, 96, 1, 'A small bright flash at the moment a hand catches a flying blade: a white-gold four-pointed star, a thin ring of orange sparks around it, a short crescent of motion streaks.')}
v.DONG = {'soi': (12, 'The thin red-hot iron thread stays in exactly the same place and shape, light pulses along it, tiny drops of molten metal drip and embers fall from it, seamless loop.'),
          'soi_nguoi': (8, 'The thin red-hot iron thread stays in exactly the same place and shape while it slowly cools from bright orange to dull dark red and finally to black iron, the glow fading, embers falling.'),
          'doi': (8, 'The spark burst flashes bright, the sparks fly outward fast and thin out, the star shrinks and vanishes completely, leaving a few falling embers.'),
          'cua': (10, 'The slash line flashes white, then flames burst out of it, grow big and roar upward, then break into embers and black smoke that drift up and vanish completely.'),
          'bat': (8, 'The star flashes bright, the spark ring expands and thins out, everything fades and vanishes completely.')}

# làm lại 21/12 (user: "hiệu ứng nảy không đẹp, nảy chưa đủ lực, chiêu chưa đủ lực")
T.update({'dap_a': (128, 128, 1, 'A violent ricochet impact seen from the side, the blade came from the left and bounced off: a blinding white-gold flash core at the left, a wide cone of long thin sharp sparks and molten iron droplets spraying out to the right and up, a thin bright shock ring around the core.'),
          'dap_b': (128, 128, 1, 'A powerful impact where a red-hot iron blade strikes and bounces off: a bright white-gold impact flash, a short thick crescent of fire and molten metal flung out to the right, dozens of tiny sparks, a puff of dark smoke.'),
          'dap_c': (128, 128, 1, 'A hard metal impact burst: a sharp eight-pointed white-hot star flash, thick spikes of orange fire bursting outward, chunks of glowing molten iron flying away, a ring of heat shimmer, very energetic and forceful.'),
          'vet': (192, 48, 1, 'A long thin horizontal comet-like fire trail left by a blade spinning at extreme speed to the right: the head at the right end is a small white-hot point, behind it a slender streak of orange and red flame and sparks that thins out and fades to dark red smoke at the left end.'),
          'bung': (160, 160, 1, 'A powerful explosion of fire and molten iron bursting from one point: a white-gold core, a big round burst of orange and scarlet flames, molten droplets and sparks flying outward in every direction, black smoke at the edges.')})
v.DONG.update({'dap_a': (8, 'The impact flashes blindingly, the cone of sparks shoots out fast and long to the right, then the sparks fall, thin out and vanish completely.'),
               'dap_b': (8, 'The impact flashes, the crescent of fire flies outward and breaks into sparks, the smoke puff grows and vanishes completely.'),
               'dap_c': (8, 'The star flashes and grows, the fire spikes burst outward fast, the molten chunks fly away, then everything shrinks into embers and vanishes completely.'),
               'vet': (8, 'The fire trail stays in exactly the same place and shape, flames flicker and sparks stream along it, seamless loop.'),
               'bung': (10, 'The explosion bursts out fast from the center, flames grow big and roar outward, molten drops fly, then it breaks into embers and black smoke that drift up and vanish completely.')})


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
