# Kiếm nữ, ý mới cho chiêu 2 và 3 (user 25/12: "2 trùng với ý tưởng hoa đào của kiếm nam còn 3 thì trùng với quạt nữ"). Cách chạy như phac.py
import sys, importlib.util as iu
_a = sys.argv; sys.argv = ['x', 'x']; _s = iu.spec_from_file_location('phac1', 'gen_ai/ket_qua/kim/lam_lai/kiem_nu/phac.py'); p = iu.module_from_spec(_s); _s.loader.exec_module(p); sys.argv = _a
p.B.clear(); p.T.clear(); p.KIEM_.clear()
E, D3, F = (0, 1), (0, 3), (18, 1)
p.B.update({
 'f1': ((1, 9), 560, 30, E, 800, 0), 'f2': ((2, 6), 512, 0, D3, 800, 0), 'f3': ((1, 15), 760, 0, F, 580, 20),
 'g1': ((3, 15), 520, 0, E, 800, 0), 'g2': ((2, 12), 520, 10, D3, 770, 0), 'g3': ((2, 21), 520, 0, F, 780, 30),
 'h1': ((5, 9), 560, 0, E, 800, 0), 'h2': ((3, 6), 600, 50, D3, 760, 0), 'h3': ((3, 15), 540, 0, F, 770, 30),
 'i1': ((5, 3), 560, 0, E, 730, 0), 'i2': ((5, 3), 490, 0, D3, 790, 0), 'i3': ((3, 15), 520, 0, F, 780, 30),
 'j1': ((2, 3), 490, 0, E, 800, 0), 'j2': ((2, 21), 540, 0, D3, 810, 0), 'j3': ((2, 21), 500, 0, F, 780, 40),
 'k1': ((3, 9), 520, 16, E, 790, 0), 'k2': ((2, 6), 512, 0, D3, 780, 0), 'k3': ((3, 15), 500, 0, F, 780, 30)})
R_ = 'solid ornate polished GOLD, engraved with fine cloud patterns, dark amber shadows, white-hot razor outer edge, thin violet glow'
P_ = 'thin glowing GOLD FOIL PAPER with deep violet back side, cut in the traditional Asian papercut style'
p.T.update({
 'f1': f'She flies through the centre of ONE LARGE UPRIGHT RING, a hoop taller than a person, seen at an angle, made of {R_}; the ring stands around her waist, front half in front of her, back half behind; a second such ring is just being drawn in the air behind her at the left by a curved sword trail; the thrusting blade glows white.',
 'f2': f'FIVE LARGE UPRIGHT RINGS, hoops taller than a person made of {R_}, float in a straight row from the swordswoman to the red warrior like a tunnel, all facing her at the same angle, evenly spaced, each slightly larger toward the warrior, the last one encircles him; thin gold light lines connect them; clearly drawn, solid, separate rings.',
 'f3': f'She has shot through all rings in one thrust and landed at the right: a perfectly straight blazing white-gold lance of light runs from the left edge through the red warrior to her; along it FIVE LARGE UPRIGHT RINGS, hoops of {R_}, burst one after the other: the left ones already broken into flying curved gold arcs, the one around the warrior exploding in a great bright wheel of light.',
 'g1': f'In front of her sword hangs one huge round upright sheet of {P_}, taller than two people, almost untouched; her quick sword strokes have already cut several elegant curved openings into it, bright white light shines through the slits, small cut paper pieces fly off.',
 'g2': f'Behind the red warrior stands a GIGANTIC ROUND PAPERCUT MEDALLION, taller than two people, of {P_}: an intricate symmetric lace of clouds, waves of wind, five crossing swords and geometric lattice, sharp clean cut-out holes, violet light glowing through the openings and throwing the same lace pattern as light on the pavement. No flowers.',
 'g3': f'The gigantic round papercut medallion of {P_} is torn by her cut and bursts: hundreds of sharp little cut-out shapes, clouds, crescents, tiny swords and long curling paper strips, whirl like blades around the red warrior and to the right, two halves of the lace medallion still visible flying apart. No flowers.',
 'h1': 'In her empty other hand she now also holds a SECOND SWORD made of pure bright AMETHYST VIOLET LIGHT, the same slim shape and length as her silver sword; her real sword glows champagne GOLD. From the two blades trail two long curved light trails, one gold and one violet, crossing behind her like open wings of a dancer.',
 'h2': 'Twin sword dance: a dense beautiful DOUBLE HELIX of two crossing trails, one of blazing champagne GOLD light and one of deep AMETHYST VIOLET light, each with white-hot razor edge, spins from her around the red warrior like a braid; six or seven crossing gold and violet slash arcs with sparks where they meet. She holds in her other hand a second sword of violet light.',
 'h3': 'Two COLOSSAL slim crescent slashes, one blazing champagne GOLD and one deep AMETHYST VIOLET, taller than two people, curved toward each other and interlocked like a pair of scissors, close on the red warrior; where they cross a white star burst; layered fine engraved lines in the crescents, gold and violet sparks. She holds a second sword of violet light in her other hand.',
 'i1': 'The heavy curved polearm blade of the warrior smashes against her slim sword; her sword is a SOFT FLEXIBLE BLADE: change only her sword: it BENDS strongly backward into a glowing round curve like a drawn bow, hilt still in her hands; compressed golden shock ripples and violet arcs gather around the bent blade, bright sparks at the contact point.',
 'i2': 'She has slid back; long bright skid lines of light on the pavement lead from the warrior to her feet. Change only her sword: her SOFT FLEXIBLE slim silver sword is bent into a nearly full circle like a drawn bow, white-hot, trembling with stored power, surrounded by many tight golden and violet compressed rings of force and vibrating thin lines pulled into it.',
 'i3': 'Her soft flexible sword has snapped straight like a whip: ONE COLOSSAL whip-like slash of light, a long razor thin serpentine S-CURVE rising diagonally from her sword tip through the red warrior to the top right, taller than two people, white-hot core, layered champagne gold and violet bands that ripple like a vibrating string, with many fine parallel echo lines, great bright snap flash at the warrior.',
 'j1': 'Golden light glows behind the red warrior and throws his HUGE LONG PITCH BLACK SHADOW flat on the pavement, stretching from his feet to the left all the way to the feet of the swordswoman; the shadow is a clear sharp silhouette of him with polearm, much bigger than he is, deep black violet with a thin glowing gold rim.',
 'j2': 'The HUGE LONG PITCH BLACK SHADOW of the red warrior, a clear silhouette with a thin glowing gold rim, lies flat on the pavement from his feet to hers. Her sword cuts into the SHADOW: one brilliant white-gold diagonal cut crosses the shadow on the ground, the shadow is split in two shifted halves, black wisps rise from the cut edges; the same cut begins to shine as a thin line on the body of the warrior.',
 'j3': 'ONE COLOSSAL diagonal white-gold slash with violet edge, taller than two people, opens across the red warrior from upper left to lower right; at the same moment his huge pitch black shadow with gold rim is torn off the pavement and flies up around him in large sharp black violet shreds and ribbons with glowing gold edges. High contrast black and gold.',
 'k1': 'She leaps backwards. Where she stood a moment before, ONE TALL STANDING CRESCENT of sword light hangs motionless in the air, upright, as tall as a person, like a thin crystal blade: white-hot edge, champagne gold and violet layers, fine engraved lines, a small shine on the pavement below it; a thin light line links it with her sword tip.',
 'k2': 'THREE TALL STANDING CRESCENTS of sword light hang motionless in the air in a row between her and the red warrior, upright, each bigger than the one before, the biggest near the warrior: white-hot edge, champagne gold and violet layers, fine engraved lines; the chasing warrior has just run into the biggest crescent: bright sparks and a cut flash on him.',
 'k3': 'She dashes forward again and all her hanging crescents fuse with her cut into ONE COLOSSAL DIAGONAL CRESCENT, taller than two people, made of four nested razor edges, white-hot, champagne gold and deep violet with fine engraved lines, which slams through the red warrior from lower left to upper right, throwing slim curved light blades and sparks.'})
import math, numpy as np
from PIL import Image
p.B.update({'i1': ((4, 6), 540, 0, E, 760, 0), 'i2': ((4, 6), 480, 0, D3, 800, 0), 'i3': ((3, 15), 500, 0, F, 780, 30), 'j1': ((2, 3), 480, 0, E, 820, 0), 'j2': ((2, 21), 500, 0, E, 830, 0)})
_n = p.nen; _b = p.pn.bong_dat
def kiem_cong(vong):      # uốn chính thanh kiếm của cô thành cung tròn: vong = góc quét (độ)
    k = np.array(Image.open(f'{p.D}{p.C[1]}/sach/east/09.png').convert('RGBA').crop((154, 120, 199, 134))); L = 45; r = L / math.radians(vong); o = np.zeros((90, 90, 4), np.uint8); yy, xx = np.mgrid[0:90, 0:90] + .0
    cx, cy = 30, 60 - r; a = np.arctan2(xx - cx, yy - cy); s = a * r; t = np.hypot(xx - cx, yy - cy) - r      # chuôi ở (30, 60), lưỡi cong lên rồi ngả về phía cô
    si, ti = np.round(s).astype(int), np.round(t + 6.5).astype(int); m = (si >= 0) & (si < L) & (ti >= 0) & (ti < 14); o[m] = k[ti[m], si[m]]; return Image.fromarray(o)
def bong_dai(xd, dai):      # bóng người của địch nằm dài trên sân, đầu hướng về phía cô
    a, ch = p.pn.dich(0, 0); a = a.crop((0, 0, a.width, ch)); b = a.crop(a.getbbox()); al = np.array(b)[..., 3] > 0; im = Image.fromarray((al * 255).astype(np.uint8)).rotate(90, expand=True).resize((dai // 2, 54), 0); m = np.array(im) > 128
    o = np.zeros(m.shape + (4,), np.uint8); o[m] = (22, 10, 34, 235); return Image.fromarray(o)
def nen(t):
    g = p.pn.dan; dem = [0]; (n, i), xn, zn, _, xd, zd = p.B[t]
    def dan(P, a, x, y):
        dem[0] += 1
        if dem[0] == 1 and t in ('j1', 'j2'): h = bong_dai(xd, xd - xn - 20); g(P, h, xn + 14, p.pn.GY - 54)
        g(P, a, x, y)
        if dem[0] == 2 and t in ('i1', 'i2'): g(P, kiem_cong(105 if t == 'i1' else 215), xn + 86 - 60, p.pn.GY - 74 - 120)
    G0 = p.pn.GY; p.pn.GY = G0 - (52 if t in ('j1', 'j2') else 0); p.pn.dan = dan; p.pn.bong_dat = (lambda *a: None) if t in ('j1', 'j2') else _b; _n(t); p.pn.dan = g; p.pn.bong_dat = _b; p.pn.GY = G0
C_ = 'She holds a SOFT FLEXIBLE SWORD that is BENT into a round curve like a drawn bow, exactly as drawn in the picture: keep the bent silver blade and golden guard exactly in that curved shape and place. '
p.T['i1'] = C_ + 'The polearm of the warrior has just smashed against the outer side of the bent blade: a bright round golden impact flash with sparks there, three strong curved golden and violet shock ripples run along the bent blade, the pavement at her feet lights up.'
p.T['i2'] = C_ + 'She has slid back: two long bright skid lines of light on the pavement lead from the warrior to her feet. The bent blade is loaded with power: white-hot edge, many tight concentric golden and violet curved force lines around it like a wound spring, streaks of light sucked into it.'
p.T['i3'] = 'Her soft sword has snapped straight like a whip: ONE COLOSSAL DIAGONAL WHIP SLASH, one continuous smooth thick wavy band of light like a cracking whip, sweeps from her sword tip through the red warrior up to the top right corner, wide and heavy, taller than two people, white-hot core, broad champagne GOLD layer, dark VIOLET outer layer with clear edges, several fine parallel echo waves, a great round snap flash on the warrior.'
p.T['j1'] = 'On the pavement lies the HUGE BLACK SHADOW of the red warrior, stretching from his feet to the swordswoman, exactly as drawn in the picture: keep its shape, size and place, deep black violet, and give it a clear thin glowing GOLD rim. Strong low golden light shines behind the warrior and makes the pavement glow warm around the shadow.'
p.T['j2'] = 'On the pavement lies the HUGE BLACK SHADOW of the red warrior, stretching from his feet to the swordswoman, exactly as drawn in the picture, deep black violet, with a clear thin glowing GOLD rim. Her sword has cut the shadow: one brilliant white-gold crescent cut crosses the middle of the shadow, the shadow is broken in two pieces shifted apart, black violet wisps rise from the cut; the same thin shining cut line appears across the chest of the warrior.'
p.T['g1'] = f'Between the fighters stands an upright FLAT round paper screen, paper-thin, taller than two people, seen from an angle, of {P_}: clear pattern of clouds and lattice cut out of it with sharp clean holes, bright violet light shining through the holes; her sword is slicing its last curved cut, a long curl of gold paper peels off the blade, small sharp cut paper pieces fly.'
if __name__ == '__main__':
    from PIL import Image
    if sys.argv[1] == 'nen':
        for t in p.B: nen(t)
        V = Image.new('RGB', (3 * 512, 6 * 344))
        for j, t in enumerate(p.B): V.paste(Image.open(f'{p.R}nen_{t}.png').resize((512, 344), 0), (j % 3 * 512, j // 3 * 344))
        V.save(p.R + 'bang_nen2.png')
    else:
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(18) as ex: list(ex.map(p.ve, sys.argv[2:] or [f'{t}:{s}' for s in (1, 2) for t in p.T]))
