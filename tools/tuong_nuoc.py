"""Chiêu 3 trượng nữ "Lặn Triều" (user chọn 19/12): tượng nước của Nguyệt Triều làm mồi (user: "làm cái tượng nữ thật đẹp, to một chút").
Mỗi hướng một ảnh (east nghiêng, south trước mặt, north sau lưng), mẫu dáng = dáng gõ trượng của cô (dang/goN, goS). Không tự vẽ.
   python tools/tuong_nuoc.py tuong [h,...] [seed,...]   -> gen_ai/ket_qua/thuy/lan_trieu/tuong_<h>_<seed>_0.png"""
import os, re, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cuoi_ngua_ai import mcp, tai_len, cho_xong
from PIL import Image
K = 'gen_ai/ket_qua/thuy/lan_trieu/'; os.makedirs(K, exist_ok=True); D = 'gen_ai/don_moi/thuy_truong_nu/dang/'
MAU = {'east': D + 'goN/east.png', 'south': D + 'goS/south.png', 'north': D + 'goN/north.png'}
NHIN = {'east': 'seen from the side, facing right', 'south': 'seen from the front, facing the viewer', 'north': 'seen from behind, her back to the viewer'}
TUONG = ('A beautiful elegant statue of this exact young woman in this exact pose ({nhin}), standing tall holding her long staff planted upright, '
         'the whole figure sculpted entirely out of clear flowing seawater: translucent glowing aqua and pale cyan water body, you can faintly see through it, '
         'soft water currents flowing down over the dress, the long hair and the wide sleeves, delicate white foam lace along the hems, sleeve edges and hair tips, '
         'a few droplets falling, tiny silver moonlight glints on the water surface, the staff and its crescent moon top also made of water. '
         'Graceful, serene and gorgeous, detailed shading, the figure fills the whole height of the picture. Pixel art, transparent background, nothing else, no ground, no puddle.')


# lần 2: lần 1 (seed 41/42) nhạt, phẳng màu -> thêm chiều sâu: lõi xanh thẳm, viền sáng, dòng nước chảy, ánh trăng; khung lớn hơn
TUONG2 = ('A gorgeous glowing statue of this exact young woman in this exact pose ({nhin}), standing tall and graceful holding her long staff planted upright, '
          'the whole figure made of living clear seawater with real depth: deep sapphire blue in the inner folds and shadows, turquoise in the middle, bright white-cyan glowing rim light along her outline, '
          'visible streams of water flowing down her long hair, her dress and her wide sleeves like a small waterfall, white foam lace at the hems and sleeve edges, '
          'a soft silver moonlight sheen on her face and shoulders, sparkling droplets and tiny glints around her, the staff with its crescent moon top made of shining water. '
          'Serene, elegant, magical and beautiful, rich detailed shading. The figure fills the whole height of the picture. Pixel art, transparent background, nothing else, no ground, no puddle.')


def to(a, k):
    return a.resize((a.width * k, a.height * k), Image.NEAREST)


def tuong(h, seed):
    a = Image.open(MAU[h]).convert('RGBA'); a = to(a.crop(a.getbbox()), 2); p = K + f'mau_{h}.png'; a.save(p); ref = tai_len(p)
    t = mcp('create_image_pro', {'description': (TUONG2 if seed > 42 else TUONG).format(nhin=NHIN[h]), 'width': 112 if seed <= 42 else 128, 'height': 128 if seed <= 42 else 144, 'no_background': True, 'seed': seed,
                                 'reference_images': [{'url': ref, 'usage': 'exact pose, silhouette, hairstyle, dress and staff of the woman'}]})
    j = re.search(r'job_id"?\W+([0-9a-f-]{36})', t)
    if not j: print(h, t[:300], flush=True); return
    cho_xong(j.group(1), K + f'tuong_{h}_{seed}' + '_{}.png', 1); print('tuong', h, seed, flush=True)


# chọn (19/12): tuong_east = seed 43, tuong_south = 44 (bản 43 tay còn màu da), tuong_north = 43 -> tuong_<h>.png
VUNG = ('A small round puddle of clear dark blue seawater lying flat on the ground, seen from a low top-down angle so it looks like a wide flat oval, '
        'a soft silver moon reflection in it, gentle concentric ripples, a thin ring of white foam at its edge. No rocks, no grass, no ground texture outside the puddle. Pixel art, transparent background, nothing else.')


def vung(seed):
    t = mcp('create_image_pro', {'description': VUNG, 'width': 128, 'height': 64, 'no_background': True, 'seed': seed})
    j = re.search(r'job_id"?\W+([0-9a-f-]{36})', t)
    if not j: print('vung', t[:300], flush=True); return
    cho_xong(j.group(1), K + f'vung_{seed}' + '_{}.png', 1); print('vung', seed, flush=True)


import vfx_hai_trieu as v
v.K = K
_SONG = 'The water statue stays exactly in the same pose, place and size; water keeps flowing down over her hair, dress and sleeves, glints of moonlight slide over the surface, foam at the hem ripples, droplets fall, seamless loop.'
_VO = 'The water statue suddenly bursts apart: the whole figure explodes outward into a big splash of water, many drops and streams flying out in all directions and falling down, white spray, then everything fades away.'
_LEN = 'A water statue of a young woman rises up out of a puddle: first a low splash, then water surges upward and takes her shape from the bottom up, ending as the complete standing water statue of the last frame.'
_GON = 'Gentle ripples spread across the puddle again and again, the moon reflection wobbles softly, seamless loop.'
v.DONG = {}
for _h in ('east', 'south', 'north'): v.DONG.update({'t_' + _h + '_song': (8, _SONG), 't_' + _h + '_vo': (12, _VO), 't_' + _h + '_len': (8, _LEN)})
v.DONG['vung_gon'] = (8, _GON)
# lần 2 vỡ: t_<h>_vo chỉ hóa nước rồi liền lại -> làm sẵn ảnh nước nổ (no_<h>, pro, cùng khung) rồi nối tượng -> nổ, và cho ảnh nổ tung tóe rồi tan
NO = ('A big explosion of seawater bursting outward from the center in every direction: thick splashes, streams and countless drops flying out, white foam and spray, '
      'bright cyan and deep blue water, the burst is about the size of a standing person, its bottom touching the bottom of the picture. Pixel art game spell effect, transparent background, nothing else.')


def no(seed=71):
    t = mcp('create_image_pro', {'description': NO, 'width': 128, 'height': 144, 'no_background': True, 'seed': seed})
    j = re.search(r'job_id"?\W+([0-9a-f-]{36})', t)
    if not j: print('no', t[:300], flush=True); return
    cho_xong(j.group(1), K + f'no_{seed}' + '_{}.png', 1); print('no', seed, flush=True)


_HOA = 'The water statue of a young woman violently bursts: her shape breaks apart and explodes outward, ending exactly as the big water explosion of the last frame.'
_TAN = 'The water explosion keeps flying outward: the splashes and drops spread wider and fall down to the ground, getting thinner, until only a few droplets remain and everything disappears.'
for _h in ('east', 'south', 'north'): v.DONG['t_' + _h + '_hoa'] = (8, _HOA)
v.DONG['no_tan'] = (10, _TAN)

if __name__ == '__main__':
    if sys.argv[1] == 'no':
        with ThreadPoolExecutor(2) as ex: list(ex.map(no, [71, 72]))
    if sys.argv[1] == 'vung':
        with ThreadPoolExecutor(2) as ex: list(ex.map(vung, [61, 62]))
    if sys.argv[1] == 'dong':
        with ThreadPoolExecutor(10) as ex: list(ex.map(lambda a: v.dong(*a.split(':')), sys.argv[2:]))
    if sys.argv[1] == 'tuong':
        hs = sys.argv[2].split(',') if len(sys.argv) > 2 else list(MAU); ss = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else [41, 42]
        with ThreadPoolExecutor(6) as ex: list(ex.map(lambda q: tuong(*q), [(h, s) for h in hs for s in ss]))
