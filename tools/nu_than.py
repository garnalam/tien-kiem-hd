"""Chiêu 5 trượng nữ "Hóa Bóng Nước" (Đại Hải Triều Âm; user chọn 19/12 kiểu B, nữ thần mẫu B = phac_tnu/nu_than_1_0.png):
cô múa trượng vẽ trận tuần trăng dưới chân bầy, bay lên hóa nữ thần nước, ánh trăng từ mũ rọi xuống lòng trận, kẻ trong trận hóa thành nước
(game đổi màu chính hình quái bằng lớp bong của chien_dau/hinh.gdshader), nữ thần nắm tay thì từng con vỡ tan. Không tự vẽ.
   python tools/nu_than.py nt [h,...] [seed,...]   -> gen_ai/ket_qua/thuy/nu_than/nt_<h>_<seed>_0.png (south = mẫu B có sẵn)
   python tools/nu_than.py tran [seed,...]         -> tran_<seed>_0.png (trận pháp nằm trên đất)
   python tools/nu_than.py trang [seed,...]        -> trang_<seed>_0.png (luồng ánh trăng rọi xuống)
   python tools/nu_than.py dong ten:anh[:cuoi] ..."""
import os, re, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cuoi_ngua_ai import mcp, tai_len, cho_xong
from PIL import Image
K = 'gen_ai/ket_qua/thuy/nu_than/'; os.makedirs(K, exist_ok=True); D = 'gen_ai/don_moi/thuy_truong_nu/dang/'
NHIN = {'east': 'seen exactly from the side, facing right', 'north': 'seen from behind, her back to the viewer, her face not visible'}
NT = ('The same majestic water goddess as the first reference picture, now {nhin}: floating in the air, her whole body made of clear translucent glowing seawater you can see through, '
      'deep blue in the folds, turquoise in the middle, bright white-cyan rim light, her long hair flowing up and outward like streams of water, a silver crescent moon crown on her head, '
      'her hands held together in front of her chest holding the long staff with the crescent moon top upright, a long flowing gown whose hem dissolves into falling water and foam, wide sleeves of water. '
      'Same size, same proportions, same colors and same style as the first reference. Serene and divine. Pixel art, transparent background, nothing else, no ground.')
TRAN = ('A large magic formation circle lying flat on the ground, seen from a three-quarter top-down view so it is a wide flat ellipse, drawn entirely with glowing cyan and white water lines on nothing: '
        'an outer double ring with the eight phases of the moon placed evenly around it (new moon, crescents, half moons, full moon), flowing wave patterns and small ancient water runes between the rings, '
        'an inner ring and a glowing full moon symbol in the center, tiny droplets rising from the lines. Elegant, symmetrical, magical. Pixel art game spell effect, transparent background, nothing else, no ground texture.')
TRANG = ('A soft cone of silver-white moonlight shining straight down from a small point at the top, widening toward the bottom, translucent and glowing, '
         'shimmering sparkles and tiny water droplets drifting down inside it. Pixel art game spell effect, transparent background, nothing else.')


def nt(h, seed):
    g = tai_len(K + 'nt_south.png'); m = Image.open(D + f'goN/{h}.png').convert('RGBA'); m = m.crop(m.getbbox()); m = m.resize((m.width * 2, m.height * 2), Image.NEAREST); p = K + f'mau_{h}.png'; m.save(p)
    t = mcp('create_image_pro', {'description': NT.format(nhin=NHIN[h]), 'width': 160, 'height': 192, 'no_background': True, 'seed': seed,
                                 'reference_images': [{'url': g, 'usage': 'the water goddess: exact design, colors, crown, hair, gown and staff'},
                                                      {'url': tai_len(p), 'usage': 'only the viewing direction of the body'}]})
    j = re.search(r'job_id"?\W+([0-9a-f-]{36})', t)
    if not j: print(h, t[:300], flush=True); return
    cho_xong(j.group(1), K + f'nt_{h}_{seed}' + '_{}.png', 1); print('nt', h, seed, flush=True)


def anh(ten, mo, w, h, seed):
    t = mcp('create_image_pro', {'description': mo, 'width': w, 'height': h, 'no_background': True, 'seed': seed})
    j = re.search(r'job_id"?\W+([0-9a-f-]{36})', t)
    if not j: print(ten, seed, t[:300], flush=True); return
    cho_xong(j.group(1), K + f'{ten}_{seed}' + '_{}.png', 1); print(ten, seed, flush=True)


import vfx_hai_trieu as v
v.K = K
v.DONG = {}
_SONG = 'The water goddess stays in exactly the same place, pose and size, floating; her water hair and sleeves flow and ripple upward, water streams down her gown, light shimmers over her translucent body, her moon crown glows softly, seamless loop.'
_ROI = 'The water goddess stays in the same place and pose; her silver crescent moon crown begins to glow brighter and brighter until it shines with strong white moonlight, her body brightens, then the glow settles a little but stays bright.'
_NAM = 'The water goddess stays in the same place; she opens her eyes, lets go of the staff with one hand and stretches that hand forward and down, then slowly clenches it into a fist, water swirling around her fist.'
_HOA = 'A young woman floating in the air transforms into the water goddess of the last frame: water rises around her and she grows taller, her body turning into clear glowing seawater, her hair streaming upward, a moon crown forming, ending exactly as the goddess of the last frame.'
for _h in ('east', 'south', 'north'):
    v.DONG.update({f'song_{_h}': (8, _SONG), f'roi_{_h}': (8, _ROI), f'nam_{_h}': (8, _NAM), f'hoa_{_h}': (12, _HOA)})
# tan: từ khung nắm tay cuối (nam_<h>/08.png) tan về thành cô lơ lửng (co_<h>.png = dáng bayN đặt trong khung 160x192)
for _h in ('east', 'south', 'north'):
    v.DONG[f'tan_{_h}'] = (12, 'The water goddess dissolves: her glowing water body loosens and streams down and away, shrinking, and the normal young woman in her white and blue dress is revealed floating with her staff, ending exactly as the last frame.')
# chọn 19/12: nt_east = 191, nt_north = 192 lật ngang (trượng bên phải người xem, khớp dáng bayN), trang = 211, tran = 201.
# animate_image bắt buộc có khung đầu nên trận "tự vẽ ra" = chạy ngược tran_tat (trận đủ -> các nét tắt dần)
v.DONG['tran_tat'] = (12, 'The glowing magic circle un-draws itself: starting from the top, its lines go dark and vanish one after another running clockwise around the ring, the moon phases blink out one by one, then the inner rings, and last the center moon, until nothing is left at all. The circle never moves or changes size.')
v.DONG['tran_sang'] = (8, 'The magic circle stays in exactly the same place and shape; its water lines pulse with light, the moon phases twinkle in turn, tiny droplets rise from the lines, seamless loop.')
v.DONG['trang_roi'] = (8, 'The cone of moonlight keeps shining down in the same place; its light shimmers and ripples, sparkles and droplets drift down inside it, seamless loop.')

VIEC = {'tran': lambda s: anh('tran', TRAN, 256, 144, s), 'trang': lambda s: anh('trang', TRANG, 128, 192, s)}
if __name__ == '__main__':
    c = sys.argv[1]
    if c == 'nt':
        hs = sys.argv[2].split(',') if len(sys.argv) > 2 else ['east', 'north']; ss = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else [191, 192]
        with ThreadPoolExecutor(4) as ex: list(ex.map(lambda q: nt(*q), [(h, s) for h in hs for s in ss]))
    elif c in VIEC:
        ss = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else [201, 202]
        with ThreadPoolExecutor(4) as ex: list(ex.map(VIEC[c], ss))
    elif c == 'dong':
        def _d(x):
            p = x.split(':'); v.dong(p[0], p[1] if len(p) > 1 and p[1] else None, p[2] if len(p) > 2 else None)
        with ThreadPoolExecutor(4) as ex: list(ex.map(_d, sys.argv[2:]))
