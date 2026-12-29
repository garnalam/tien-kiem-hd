"""Hiệu ứng chiêu 1 quạt nữ Soi Bóng Nước (20/12). gen_ai/ket_qua/thuy/soi_bong/. Không tự vẽ: create_image_pixen + animate_image. Bóng cô dưới nước = chính hình cô lật ngược (dựng trong gif_chieu_quat_nu.py).
   python tools/vfx_soi_bong.py khung [ten,...] [seed,...]   |   dong ten:anh.png[:cuoi.png] ..."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vfx_hai_trieu as v
v.K = 'gen_ai/ket_qua/thuy/soi_bong/'; os.makedirs(v.K, exist_ok=True)
v.Y = ' Beautiful clean detailed pixel art game effect, transparent background, nothing else. No character, no plants, no stones, no soil, no frame.'
v.KHUNG = {
    'guong': (256, 128, 'A perfectly calm thin sheet of clear water lying on the ground, one wide flat ellipse seen from above at an angle, filling the picture width: deep teal blue glassy water in the middle, lighter cyan toward the edge, a thin bright irregular rim of water, a few long soft white horizontal reflections of light, two faint wide ripples.'),
    'guong2': (256, 128, 'A magical mirror pool, one wide flat ellipse of still water seen from above at an angle, filling the picture width: smooth translucent blue gradient, soft white shine streaks like on polished glass, delicate wavy bright cyan outline made of tiny water curls, small sparkles.'),
    'toe': (112, 128, 'A slender splash of water leaping straight up from a calm surface, narrow at the bottom, opening at the top like a round hand fan made of thin water strands, bright white-cyan tips, a few droplets, a small flat ripple ring at its foot.'),
    'vo': (256, 176, 'A calm water surface bursting upward: along one wide flat ellipse many thin slender jets of clear water shoot up at different heights, taller in the middle, white-cyan tips breaking into round droplets, see-through, light and elegant, seen slightly from above.'),
    'gon': (128, 64, 'Two thin delicate ripple rings on calm water, flat ellipses seen from above at an angle, thin broken bright cyan lines, completely empty inside.'),
    'cham': (112, 96, 'A soft strong slap impact on water: a bright white round flash in the middle, short thin curved water strokes flicking out around it in a circle like the rim of a round hand fan, small round droplets flying.'),
}
v.DONG = {
    'guong': (12, 'The water surface stays exactly the same size and place; only soft ripples move slowly outward across it and the white reflections shimmer and drift, seamless loop.'),
    'toe': (8, 'The splash of water leaps up quickly from the surface, opens at the top like a fan, then breaks into droplets that fall back and fade away.'),
    'vo': (12, 'All the thin jets of water shoot up high from the surface, break into droplets at the top, then the droplets fall and everything fades away.'),
    'gon': (8, 'The two thin ripple rings spread slowly outward, get thinner and fade away.'),
    'cham': (8, 'The white flash bursts, the short water strokes flick outward in a circle and break into droplets that fly off and fade away.'),
}
# bản dùng thật: khung chính từ tools/vfx_soi_bong_pro.py (guong_a, vo_dau, vo_cuoi, toe_a/b, cham_a/b)
v.DONG['len'] = (8, 'The flat calm sheet of water suddenly bursts upward into a tall crown of curling water tongues with white foam tips.')
v.DONG['tan'] = (10, 'The crown of water reaches its top, breaks apart into many round droplets that fly outward and fall, the ripples fade, at the end everything has faded away completely and the picture is empty.')
v.DONG['toe_a'] = v.DONG['toe_b'] = (8, 'The splash of water rises a little more, then its curling tips break into droplets that fall back, the splash sinks down and fades away completely.')
v.DONG['cham_a'] = v.DONG['cham_b'] = (8, 'The white flash bursts, the thin water strokes fly outward quickly, break into droplets and fade away completely.')
if __name__ == '__main__':
    from concurrent.futures import ThreadPoolExecutor
    if sys.argv[1] == 'khung':
        ts = sys.argv[2].split(',') if len(sys.argv) > 2 else list(v.KHUNG); bs = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else [11, 12, 13, 14]
        with ThreadPoolExecutor(12) as ex: list(ex.map(lambda a: v.khung(*a), [(t, s) for t in ts for s in bs]))
    else:
        with ThreadPoolExecutor(7) as ex: list(ex.map(lambda a: v.dong(*a.split(':')), sys.argv[2:]))
