"""Hiệu ứng chiêu 1 đao nữ Hoa Sắt (20/12). gen_ai/ket_qua/hoa/hoa_sat/. Hình gốc phác: gen_ai/ket_qua/hoa/phac_dnu1 (hoa1, sat).
   python tools/vfx_hoa_sat.py khung [ten,...] [seed,...]   |   dong ten:anh.png[:cuoi.png] ..."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vfx_hai_trieu as v; from concurrent.futures import ThreadPoolExecutor
ai = v.ai; v.K = K = 'gen_ai/ket_qua/hoa/hoa_sat/'; os.makedirs(K, exist_ok=True)
Y = ' Exquisite highly detailed pixel art game effect sprite, colors of real molten iron: white-hot, pale gold, amber, deep orange, crisp pixels, transparent background, nothing else: no character, no weapon. The whole shape floats in the middle of the picture with empty space on every side and never touches the picture border.'
T = {'dai': (256, 56, 1, 'One long slender stream of liquid molten iron flying through the air, lying perfectly horizontal, perfectly straight: the right end is the bright head, white-hot, then pale gold, amber and finally dark orange toward the left, gradually getting thinner until it breaks into round glowing droplets and a needle point at the far left. Smooth liquid metal surface with shiny highlights, small round droplets along the lower edge.'),
     'ray': (256, 48, 1, 'A long narrow furrow cut in the ground filled with glowing liquid molten iron, lying perfectly horizontal, seen from a low top-down angle: white-hot center line, amber and dark orange edges, small crust flakes and tiny sparks, both ends tapering into thin points.'),
     'to': (400, 300, 1, 'Chinese molten iron fireworks (da tie hua) at their peak: one immense round canopy of golden sparks like a giant blossoming willow tree of light, thousands of thin spark trails bursting outward from one bright white point in the upper middle and curving down on all sides like weeping willow branches, long elegant arcs, dense and bright at the center, thinner and darker orange at the tips, the lower tips fading out above the ground.'),
     'nho': (128, 112, 4, 'A small burst of molten iron sparks struck by a blade: a round chrysanthemum of short thin golden spark trails shooting outward from a white-hot center, a few round droplets, elegant.'),
     'mua': (256, 192, 1, 'A gentle rain of many separate fine golden sparks falling straight down: short thin vertical trails of different lengths and brightness, scattered evenly with empty space between them, dots and tiny glints, no ground, nothing at the bottom.'),
     # 21/12 user chê "chém chưa đã": lưỡi chém to (uốn thành hình lưỡi liềm lúc dựng) và tia sắt tóe theo hướng chém
     'luoi': (256, 112, 1, 'A wide straight horizontal band showing the trail of a mighty blade cut: the top edge is one perfectly straight razor-sharp white-hot line along the whole length; below it dense long horizontal speed streaks of molten metal, pale gold, then amber, orange, and deep crimson at the bottom, where the streaks separate into thin torn strips with gaps. Left end fades into thin needle streaks, right end is brightest and full height.'),
     'tia': (192, 128, 1, 'A violent directional spray of molten iron sparks thrown to the right by a heavy blade hit: a white-hot impact point at the far left, dozens of long sharp spark streaks shooting to the right in a cone, round glowing droplets at the tips, dynamic and powerful.'),
     'nut': (192, 96, 1, 'A deep jagged crack split open in the ground by a heavy blade blow, seen from a low top-down angle, filled with glowing white-hot and orange molten iron, small dark stone chips lifted around it, ends tapering into thin cracks.'),
     'toe': (192, 80, 1, 'Many small golden sparks bouncing off the ground, seen at a low angle: dozens of tiny star-shaped splashes and little arcs of bright droplets scattered over a wide flat ellipse area, airy, empty space between them.')}
v.DONG = {'dai': (8, 'The stream of liquid molten iron stays in exactly the same place, same length and thickness; only its glowing surface and droplets flow from the right end toward the left, seamless loop.'),
          'ray': (10, 'The furrow of molten iron stays in the same place and slowly cools down: the white-hot center turns amber, then dark red, then fades away completely with a few last sparks.'),
          'moc1': (8, 'From one small bright white flash, thousands of thin golden spark trails burst outward and grow into a huge dome-shaped firework blossom.'),
          'tan1': (12, 'The dome of golden sparks slowly droops: the trails curve downward and fall like a weeping willow, getting thinner and darker orange, breaking into tiny falling embers and vanishing completely.'),
          'moc2': (8, 'From one small bright white flash, thousands of thin golden spark trails burst outward and grow into an immense round canopy of sparks.'),
          'tan2': (16, 'The immense canopy of golden sparks slowly droops: the long trails fall like weeping willow branches, getting thinner and darker orange, breaking into tiny falling embers and vanishing completely.'),
          'nho': (8, 'The small burst of sparks shoots outward, the trails spread, curve down, get thinner and vanish completely.'),
          'mua': (12, 'The golden sparks keep falling straight down at the same speed, twinkling, continuous rain, seamless loop.'),
          'toe': (8, 'The small sparks bounce off the ground: new tiny star-shaped splashes pop up in different places while old ones fade, continuous, seamless loop.')}


def mot(a):
    t, s = a; w, h, n, d = T[t]; r = ai.mcp('create_image_pro', dict(description=d + Y, width=w, height=h, no_background=True, seed=s)); m = re.search(r'job_id"?\W+([0-9a-f-]{36})', r)
    if not m: print(t, r[:300]); return
    ai.cho_xong(m.group(1), f'{K}p_{t}_{s}_' + '{}.png', n); print(t, s, flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'khung':
        ts = sys.argv[2].split(',') if len(sys.argv) > 2 else list(T); bs = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else None
        with ThreadPoolExecutor(10) as ex: list(ex.map(mot, [(t, s) for t in ts for s in (bs or ((1, 2, 3) if t in ('to', 'dai', 'luoi') else (1, 2) if T[t][2] == 1 else (1,)))]))
    else:
        with ThreadPoolExecutor(8) as ex: list(ex.map(lambda a: v.dong(*a.split(':')), sys.argv[2:]))
