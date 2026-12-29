"""Hiệu ứng chiêu 5 rìu nam Lạn Kha (user chọn 23/12, phác r_co1..3). gen_ai/ket_qua/tho/lan_kha/. Không tự vẽ: khung create_image_pro, chuyển động animate_image.
   PIXELLAB_KHOA=2 python tools/vfx_lan_kha.py khung ten:seed ...   |   dong ten:anh.png[:cuoi.png] ...
nen: mặt bàn cờ sơn mài viền vàng (đường kẻ do máy dựng dán dải `day` theo lưới cho đều); quan_*: quân cờ tròn chạm hình (bánh xe, đầu ngựa, nòng pháo, mũ trụ); khoa: trụ sáng khóa quái; vet: vết chém đứng yên; no: cú nổ chữ X."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vfx_hai_trieu as v; from concurrent.futures import ThreadPoolExecutor
ai = v.ai; v.K = K = 'gen_ai/ket_qua/tho/lan_kha/'; os.makedirs(K, exist_ok=True)
Y = (' Exquisite highly detailed pixel art game asset, majestic and luminous, colors: bright gold, deep amber, blazing white-gold light, near-black blue lacquer, crisp pixels, high contrast, clean, no dust, no smoke, no dirt, no rocks, '
     'transparent background, nothing else: no person, no monster, no weapon, no letters, no text. Everything inside the picture with empty margin, nothing cut off.')
_Q = 'One big thick round Chinese chess piece of polished gold lying flat, seen from a high three-quarter top-down view so its round top is a wide ellipse and its smooth thick rim shows below, double engraved ring near the edge, and in the centre of the top a bold simple raised relief of {}, warm glowing light.'
T = {'nen': (336, 208, 'A luxurious giant game board lying flat on the ground seen from a high three-quarter view without any perspective convergence: a perfect wide rectangle whose edges are exactly horizontal and exactly vertical. The surface is polished near-black blue lacquer with very faint inlaid golden cloud curls, '
                       'the frame is a rich carved golden border with ornate corner pieces and a thin glowing inner line. The surface is plain: no grid, no lines, no pieces on it.'),
     'day': (256, 32, 'One perfectly straight thin horizontal beam of golden light running from the left edge to the right edge of the picture with the same thickness all along: a blazing white-gold core line with soft bright gold on both sides and tiny gold sparks'),
     'quan_xe': (112, 80, _Q.format('an ancient chariot wheel with eight spokes')), 'quan_ma': (112, 80, _Q.format('a proud war horse head with flowing mane in side view')),
     'quan_phao': (112, 80, _Q.format('an ancient bronze cannon barrel on two wheels in side view')), 'quan_tuong': (112, 80, _Q.format('an ancient Chinese general helmet with two long plumes')),
     'khoa': (80, 144, 'An empty tall upright cylinder made only of its glowing outline: one bright thin golden ellipse ring on the ground at the bottom, one fainter thin golden ellipse ring at the top, and a few very thin vertical golden light lines on the left and right sides joining them. '
                       'The whole middle of the cylinder is completely empty and fully transparent, nothing is drawn inside it, like an invisible glass tube seen from a high three-quarter view'),
     'vet': (144, 112, 'One long razor-thin curved axe slash hanging frozen in the air, running diagonally from the lower left to the upper right: a sharp slender crescent of blazing white-gold light with bright gold edges tapering to points at both ends, and thin glowing golden cracks spreading from it like cracks in glass'),
     # bản hầm hố hơn (user 23/12: "effect hầm hố lực hơn 1 chút nữa là ok")
     'phut': (160, 224, 'A violent towering eruption of golden energy bursting straight up out of the ground at the bottom centre: thick jagged razor-sharp blades of blazing white-gold light like huge shards fanning upward, deep amber and dark burnt-gold inner shadows between them, white-hot base, heavy, fierce, powerful, sharp silhouettes, a few big glowing shards flying'),
     'nut': (336, 208, 'A huge network of deep cracks splitting the ground, seen from a high three-quarter top-down view: from the exact centre thick jagged fissures full of blazing white-gold light branch outward in all directions to the edges like shattered glass, thick and white-hot near the centre, thinner and amber toward the ends. Only the glowing cracks, no ground surface'),
     'xx': (384, 256, 'Two colossal heavy axe slashes crossing in a gigantic wide X that fills the whole picture: each slash a massive thick curved crescent blade of blazing white-gold light with jagged torn burning edges, deep amber and dark burnt-gold outer rim, tapering to sharp points in the four corners, savage and powerful, a white-hot tearing core where they cross, sharp shards of light flying outward'),
     'no': (192, 192, 'A gigantic brilliant explosion of two crossing axe slashes forming a sharp X of blazing white-gold light, long tapering points, bright gold edges, a white-hot core in the centre, golden shards and sparks flying outward in all directions')}
v.DONG.update({
    'phut': (8, 'The golden blades of energy shoot up higher with great violence, then split into sharp shards of golden light flying upward and vanish completely. No smoke.'),
    'xx': (8, 'The two gigantic slashes tear wider with a violent white flash, then become thinner and thinner blades of golden light, break into sharp golden shards flying outward and vanish completely. No smoke.'),
    'no': (8, 'The two crossing slashes flash and burst: the X of light shoots outward longer and brighter, then becomes thin, breaks into golden sparks flying outward and fades away completely.'),
    'vet': (6, 'The frozen slash of light shimmers, light runs along its edge from one end to the other, the thin golden cracks grow a little longer. It stays in exactly the same place.')})


def mot(a):
    t, s = a.split(':'); w, h, d = T[t]; xe = K + 'p_quan_xe_1_0.png'; mau = xe if t.startswith('quan_') and t != 'quan_xe' else f"gen_ai/ket_qua/tho/phac_rn/r_co{3 if t in ('no', 'vet', 'xx') else 2 if t == 'phut' else 1}_0.png"
    r = ai.mcp('create_image_pro', dict(description=d + Y, width=w, height=h, no_background=True, seed=int(s), reference_images=[{'url': ai.tai_len(mau), 'usage': 'exactly the same piece: same shape, size, viewing angle, rim, colours; only the relief in the centre is different' if mau == xe else 'only the material, colours and golden light; do not draw any character or scene'}]))
    m = re.search(r'job_id"?\W+([0-9a-f-]{36})', r)
    if not m: print(t, r[:300]); return
    ai.cho_xong(m.group(1), f'{K}p_{t}_{s}_' + '{}.png', 1); print(t, s, flush=True)


if __name__ == '__main__':
    with ThreadPoolExecutor(8) as ex: list(ex.map(mot if sys.argv[1] == 'khung' else (lambda a: v.dong(*a.split(':'))), sys.argv[2:]))
