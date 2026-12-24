"""Hiệu ứng chiêu 3 rìu nam Từ Thạch (user chọn 23/12, bảng riu_nam_chieu3_phac2.png hướng D). gen_ai/ket_qua/tho/tu_thach/. Không tự vẽ: khung create_image_pro, chuyển động animate_image.
   PIXELLAB_KHOA=2 python tools/vfx_tu_thach.py khung [ten,...] [seed,...]   |   dong ten:anh.png[:cuoi.png] ...
cat: dải cát sắt đen óng viền vàng (uốn theo đường sức nam châm, trôi dọc đường bằng cách cuộn ảnh); chan: chùm gai cát sắt dựng ở chỗ rìu cắm; hoa: hoa kim sắt bung lúc cả bầy đập vào nhau;
quan: vòng cát sắt quấn quanh thân quái đang bị treo; dong: đống cát sắt sụp xuống sau cùng."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vfx_hai_trieu as v; from concurrent.futures import ThreadPoolExecutor
ai = v.ai; v.K = K = 'gen_ai/ket_qua/tho/tu_thach/'; os.makedirs(K, exist_ok=True)
Y = (' Exquisite highly detailed pixel art game effect, majestic and luminous, colors: glossy jet black iron, bright gold and amber rim light, blazing white-gold core, crisp pixels, high contrast, '
     'clean, no dust, no smoke, no dirt, no rocks, transparent background, nothing else: no person, no monster, no weapon, no text. Everything inside the picture with empty margin, nothing cut off.')
T = {'cat': (256, 56, 'One long horizontal stream of magnetised iron sand, perfectly straight and level, filling the picture from the left edge to the right edge with the same thickness all along: many parallel flowing strands of glossy black iron filings like combed hair, '
                      'thin glowing gold lines running between the strands, both long edges rimmed with bright gold light and tiny bristling black needles'),
     'chan': (160, 112, 'A magnificent crown of glossy black ferrofluid spikes standing up from the ground around one bright spot, seen from a three-quarter top-down view: smooth curved black iron needles leaning outward to both sides, tallest in the middle, '
                        'each spike edged with gold light, a blazing white-gold glow at their base in the centre'),
     'hoa': (192, 192, 'A huge explosive flower of iron: hundreds of long sharp glossy black iron needles radiating outward in every direction from a blazing white-gold centre, layered like a chrysanthemum, needles edged with bright gold, '
                       'curved golden magnetic field lines looping between them, brilliant gold sparks'),
     'quan': (96, 64, 'Two or three slanted loops of black iron sand coiling around an empty space in the middle like a floating bracelet seen slightly from above: glossy black bristling iron filings with bright gold edges, the middle of the picture completely empty and transparent'),
     'chop': (128, 128, 'A brilliant round magnetic pulse flash: a small blazing white-gold core with thin elegant curved golden magnetic field lines looping out symmetrically to the left and to the right like butterfly wings, tiny black iron filings along the lines')}
v.DONG.update({
    'hoa': (8, 'The iron flower bursts open: the needles shoot outward and grow longer, the white-gold centre flares.'),
    'hoa_tan': (8, 'The iron flower loses its magnetism: the needles droop, break apart into fine black iron sand and pour straight down, the golden light in the centre fades out, everything falls and vanishes. Nothing re-forms.'),
    'chan': (8, 'The black iron spikes bristle and sway, growing taller and shorter in waves like living ferrofluid, gold light running up along them. They stay in the same place. Seamless loop.'),
    'quan': (8, 'The loops of black iron sand flow and rotate around the empty middle, filings bristling, gold light running along them. The middle stays empty. Seamless loop.'),
    'chop': (6, 'The magnetic pulse flashes: the golden field lines expand outward to both sides, then thin out and fade away.')})


def mot(a):
    t, s = a; w, h, d = T[t]; q = dict(description=d + Y, width=w, height=h, no_background=True, seed=s,
                                       reference_images=[{'url': ai.tai_len('gen_ai/ket_qua/tho/phac_rn/r_tu2_0.png'), 'usage': 'only the material and colours of the black iron sand arcs with glowing gold edges; do not draw any character or scene'}])
    r = ai.mcp('create_image_pro', q); m = re.search(r'job_id"?\W+([0-9a-f-]{36})', r)
    if not m: print(t, r[:300]); return
    ai.cho_xong(m.group(1), f'{K}p_{t}_{s}_' + '{}.png', 1); print(t, s, flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'khung':
        ts = sys.argv[2].split(',') if len(sys.argv) > 2 else list(T); bs = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else (1, 2)
        with ThreadPoolExecutor(10) as ex: list(ex.map(mot, [(t, s) for t in ts for s in bs]))
    else:
        with ThreadPoolExecutor(8) as ex: list(ex.map(lambda a: v.dong(*a.split(':')), sys.argv[2:]))
