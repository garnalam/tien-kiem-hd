# Phác bộ 5 chiêu rìu nữ Kiều Mãn, chủ đề TRÂU VÀNG (user chốt 23/12: "tôi hướng đến con trâu vàng"). Tích Trâu Vàng Hồ Tây + hội chọi trâu + truyện học võ từ bò húc nhau.
# Mỗi chiêu trâu hiện một kiểu, khống chế một kiểu; cô luôn tự cầm rìu đánh. create_image_pro_flash 256x172 (9 lượt/cảnh).
# PIXELLAB_KHOA=2 python gen_ai/ket_qua/tho/phac_rnu/phac1_gen.py [tên[:seed] ...]
import sys, re; sys.path.insert(0, 'tools')
from concurrent.futures import ThreadPoolExecutor
import cuoi_ngua_ai as ai
R = 'gen_ai/ket_qua/tho/phac_rnu/'
NG = 'the axe woman from the style image (young woman, red-brown hair in a bun with a long thick braid and yellow ribbons, small gold crown, white fur collar, brown and gold armour, yellow skirt, one huge single-bladed battle axe with gold inlay and steel spikes)'
C = ('Pixel art game screenshot of a spectacular skill in a 2.5D wuxia action RPG, three-quarter top-down view, small chibi people about 40 pixels tall. {} '
     'The golden water buffalo is a majestic Asian WATER BUFFALO: massive low heavy head, very long thick crescent horns sweeping back and outward, broad muscular body, made of brilliant polished gold and golden light. It is COLOSSAL, many times taller than the people, and dominates the picture. '
     'Palette: brilliant gold, amber, white-gold highlights, deep bronze-red shadows, on a very dark blue-black stone field at night. Serious, majestic, powerful, crisp clean pixels, no dust clouds, no rubble, no mud, no text, no letters, no interface, no border.')
T = {
    'huc': NG + ' charges to the left bent very low behind her braced axe, legs driving hard; around her upper body the COLOSSAL head and horns of a golden water buffalo made of light charges together with her, and its horns shove five small dark purple imps backward, crushed together into one heap in front of the horns, streaks of gold light behind.',
    'khoac': NG + ' stands in a wide deep unshakable stance in the centre, axe held across her body; a translucent COLOSSAL golden water buffalo spirit stands over her and around her like living armour, its glowing horns rising above her, shining thin gold inlay lines run over her armour and axe; small dark purple imps strike at her from both sides and their blades bounce off with white-gold sparks.',
    'choi': 'TWO COLOSSAL golden water buffaloes charge from the left side and from the right side and smash their foreheads together in the middle, their long horns locking like a cage around a group of small dark purple imps trapped between them, a brilliant white-gold burst at the impact; ' + NG + ' leaps in front of the locked horns swinging her axe in a wide golden arc at the trapped imps.',
    'che': 'One COLOSSAL golden water buffalo stands sideways across the whole picture like a fortress wall, four thick legs planted wide, tail visible, massive head lowered to the right with horns pointing at the enemy; ' + NG + ' stands in front of its belly, protected under it, axe raised ready to strike back; a storm of dark purple arrows and small dark purple imps at the right side crash against its horns and shoulder and shatter into white-gold sparks.',
    'ho': 'A titanic golden water buffalo tall as a mountain rises in the background, its front hooves stamping down so that the ground sinks into a wide glowing LAKE OF LIQUID GOLD with mirror-bright ripples; small dark purple imps sink into the gold up to their waists; ' + NG + ' stands high between its horns with her axe lifted overhead, a big ancient bronze bell of golden light glows in the sky behind.',
}


def lam(x):
    ten, seed = (x.split(':') + ['3101'])[:2]
    t = ai.mcp('create_image_pro_flash', dict(description=C.format(T[ten]), width=256, height=172, no_background=False, seed=int(seed),
        style_image=dict(url=REF, usage_description='exact face, hair, armour, battle axe and pixel size of the axe woman'), style_options=dict(color_palette=False, outline=True, detail=True, shading=True)))
    m = re.search(r'job_id: ([0-9a-f-]{36})', t) or re.search(r'([0-9a-f]{8}-[0-9a-f-]{27})', t)
    if not m: return ten, t[:500]
    ai.cho_xong(m.group(1), R + ten + '_' + seed + '_{}.png', 1); return ten, 'xong', re.search(r'cost: [^\n]*', t)


if __name__ == '__main__':
    REF = ai.tai_len('gen_ai/don_moi/tho_riu_nu/goc_south.png')
    with ThreadPoolExecutor(5) as ex:
        for k in ex.map(lam, sys.argv[1:] or list(T)): print(k, flush=True)
    print(ai.mcp('get_balance', {}).split('\n')[1])
