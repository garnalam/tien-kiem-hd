"""Hiệu ứng chiêu 4 quạt nam Cầu Gió (19/12). gen_ai/ket_qua/thuy/cau_gio/. Không tự vẽ: create_image_pixen + animate_image. Cùng chất gió trắng bạc với chiêu 2, 3.
   python tools/vfx_cau_gio.py khung [ten,...] [seed,...]   |   dong ten:anh.png[:cuoi.png] ..."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vfx_hai_trieu as v
v.K = 'gen_ai/ket_qua/thuy/cau_gio/'; os.makedirs(v.K, exist_ok=True)
v.Y = ' Beautiful clean pixel art game effect sprite of moving AIR, white and pale silver blue, transparent background, nothing else. No water, no foam, no yarn, no wool, no planet, no character, no ground.'
v.KHUNG = {
    'cau': (144, 144, 'A see-through sphere of compressed spinning wind: a bright glowing white core, around it several thin crescent shaped wind streaks orbiting at different tilts like a small round storm, thin bright rim, a few short curled wisps trailing off its edge, lots of transparent space between the streaks.'),
    'no': (240, 208, 'A big explosion of wind seen slightly from above: from a bright white center many thick and thin curved wind blades burst outward in all directions in a wide flat spiral star, the tips breaking into small open curls.'),
}
_G = ' Only white and very pale blue curved brush strokes with empty transparent gaps between them. NOT glass, NOT a marble, NOT a crystal ball, no dark or grey fill, no outline circle.'      # bản đầu giống viên bi thủy tinh tối
v.KHUNG['cau2'] = (144, 144, 'A small ball-shaped whirl of wind: about ten bright white curved wind strokes of different thickness wrapping around an invisible round shape in different directions, a soft white glow in the middle, and five short curled strands flying off its edge like a pinwheel.' + _G)
v.KHUNG['cau3'] = (144, 144, 'A round swirling gust of wind, like a tiny typhoon seen from above: three thick white spiral arms and many thin ones curling around a small bright center, the outer ends open into loose curls.' + _G)
v.DONG = {'cau': (8, 'The sphere of wind spins fast in place, its thin streaks orbit around the glowing core, it keeps exactly the same size and place, seamless loop.'),
          'no': (8, 'The wind explosion bursts outward quickly, the blades spiral out and get thinner, the center empties and everything fades away completely.')}
v.DONG['cau2'] = v.DONG['cau3'] = (8, 'The ball of wind spins fast in place, its white strokes whirl around the bright center, it keeps exactly the same size and place, seamless loop.')
if __name__ == '__main__':
    from concurrent.futures import ThreadPoolExecutor
    if sys.argv[1] == 'khung':
        ts = sys.argv[2].split(',') if len(sys.argv) > 2 else list(v.KHUNG); bs = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else [11, 12, 13, 14]
        with ThreadPoolExecutor(12) as ex: list(ex.map(lambda a: v.khung(*a), [(t, s) for t in ts for s in bs]))
    else:
        with ThreadPoolExecutor(7) as ex: list(ex.map(lambda a: v.dong(*a.split(':')), sys.argv[2:]))
