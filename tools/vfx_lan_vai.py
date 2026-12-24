"""Hiệu ứng chiêu 1 quạt nam "Quạt Lăn Vai" (gen_ai/ket_qua/thuy/lan_vai/). Không tự vẽ: khung chính create_image_pixen, chuyển động animate_image.
   python tools/vfx_lan_vai.py khung [ten,...]   |   dong ten:anh[:cuoi] ..."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vfx_hai_trieu as v
v.K = 'gen_ai/ket_qua/thuy/lan_vai/'; os.makedirs(v.K, exist_ok=True)
v.KHUNG = {
    # vành nước mảnh chạy theo mép quạt (hai nửa trước/sau cắt lúc dựng)
    'vanh': (256, 128, 'One very thin elegant ring of flowing water seen from a three-quarter top-down view as a wide flat ellipse, like the trace of a brush stroke: thin bright white-cyan line, a little thicker at the front, fading to a hair-thin line at the back, a few tiny wave curls and droplets along it, the inside completely empty.'),
    'cham': (96, 96, 'A light graceful touch of a fan edge on water: one thin curved crescent cut of bright water with three small curling wave crests and a few tiny droplets flying off to the right.'),
    'vanhm': (224, 128, 'One extremely thin delicate closed ellipse line of bright water, like a single hair-thin brush stroke loop, wide and flat, seen from a three-quarter top-down view, filling the picture width. The line is only one or two pixels thick everywhere, white-cyan, slightly brighter at the front, with just three or four tiny curled wave tips and a few small droplets on it. The inside is completely empty, no band, no thick ring, no wall of water.'),
    'net': (128, 64, 'One single thin horizontal sweeping brush stroke of bright water going from left to right, slightly arched, hair-thin at the left end, with one small curling wave crest like in a Japanese wave painting at the right end, a few tiny droplets. Very slender and elegant, not a moon.'),
    'gon': (96, 64, 'A small delicate splash: three short thin strokes of water flicking outward like an opened fan, with tiny round droplets at their tips, very light and slender.'),
    'bung': (128, 96, 'A soft low burst of water opening outward like a small opened folding fan made of wave crests, white foam tips, droplets flying, seen from a three-quarter view.'),
}
v.DONG = {
    'vanh': (12, 'The thin ring of water flows around in a circle, the little wave curls and droplets travel along the ring, the ring keeps exactly the same size and place, seamless loop.'),
    'cham': (8, 'The thin water crescent flashes, the small wave crests curl over and break into tiny droplets that fly to the right and fade away.'),
    'vanhm': (12, 'The thin line of water flows around in a circle, the tiny wave curls and droplets travel along the line, the ellipse keeps exactly the same size, thickness, color and place, seamless loop.'),
    'net': (8, 'The thin brush stroke of water sweeps quickly from left to right, the small wave crest curls over and breaks into tiny droplets, then the stroke fades away.'),
    'gon': (8, 'The three thin strokes of water flick outward quickly, droplets fly off their tips, then everything fades away.'),
    'bung': (8, 'The fan of wave crests opens quickly outward, then breaks into droplets and fades away.'),
}
if __name__ == '__main__':
    from concurrent.futures import ThreadPoolExecutor
    if sys.argv[1] == 'khung':
        ts = sys.argv[2].split(',') if len(sys.argv) > 2 else list(v.KHUNG)
        with ThreadPoolExecutor(8) as ex: list(ex.map(lambda a: v.khung(*a), [(t, s) for t in ts for s in (51, 52, 53)]))
    else:
        with ThreadPoolExecutor(8) as ex: list(ex.map(lambda a: v.dong(*a.split(':')), sys.argv[2:]))
