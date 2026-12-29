"""Sóng chiêu 2 trượng nữ (Sóng Đóng Băng) cho hướng xuống / lên: pixen chỉ vẽ ra sóng nhìn ngang, nên gen riêng bằng create_image_pro,
lấy song_bang/ngang_52.png (sóng hình trăng khuyết đã chọn) làm mẫu cho cùng màu, bọt, nét. 224x144, 4 bản mỗi hướng -> gen_ai/ket_qua/thuy/song_bang/<hướng>_p<i>.png"""
import os, re, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cuoi_ngua_ai import mcp, tai_len, cho_xong
K = 'gen_ai/ket_qua/thuy/song_bang/'
CHUNG = (' Exactly the same style of water as the reference image: clear glowing blue and cyan water with white foam crest and spray. No ground, no sea, no horizon. '
         'Pixel art game spell effect, transparent background, nothing else.')
HUONG = {
    'truoc': 'One wide tall wave seen from the front as it comes straight toward the viewer: a wide arched wall of water, symmetric left and right, its whole white foam crest along the top curling forward and down toward the viewer like a crescent seen from the front, the inside of the curl dark blue, spray flying toward the viewer, seen slightly from above.',
    'sau': 'One wide tall wave seen from directly behind as it rushes straight away from the viewer into the distance: a wide arched wall of water, symmetric left and right, we see its smooth glossy back slope, its white foam crest along the top curling forward away from the viewer, spray blowing back toward the viewer, seen slightly from above.',
}


def lam(h, ref):
    t = mcp('create_image_pro', {'description': HUONG[h] + CHUNG, 'width': 224, 'height': 144, 'no_background': True, 'style_image_url': ref,
                                 'reference_images': [{'url': ref, 'usage': 'the water style: colours, foam crest, spray, outline'}], 'seed': 7})
    j = re.search(r'job_id"?\W+([0-9a-f-]{36})', t)
    if not j: print(h, t[:300], flush=True); return
    cho_xong(j.group(1), K + h + '_p{}.png', 4); print(h, 'xong', flush=True)


def _chinh():
    ref = tai_len(K + 'ngang_52.png')
    with ThreadPoolExecutor(2) as ex: list(ex.map(lambda h: lam(h, ref), sys.argv[1:] or HUONG))


# sóng đã đông: cùng dáng với ảnh nước (ảnh nước làm mẫu dáng), animate_image nối nước -> băng (19/12: để máy tự đông thì sóng chỉ thẫm màu đi, không ra băng)
BANG = {'ngang': 'ngang_52.png', 'truoc': 'truoc_p0.png', 'sau': 'sau_p0.png',
        # 19/12 sóng kiểu 3 (user chọn): k3_<h>.png = k3m_<h>_0 (song_noi.py nối phần bị cắt mép) cắt sát
        'k3_ngang': 'k3_ngang.png', 'k3_truoc': 'k3_truoc.png', 'k3_sau': 'k3_sau.png'}
BANG_MO = ('Exactly the same wave as the reference image, same shape, same size, same position, same outline, but completely frozen solid into ice: pale glassy cyan and white ice, '
           'frosty white crest, bright highlights and cracks on the ice, a few short icicles hanging from the curling crest, frost mist. Pixel art game spell effect, transparent background, nothing else.')


_BANG_DAC = ' The dark hollow in the middle of the wave becomes solid deep blue-cyan ice, there are no holes, every pixel that is water in the reference is ice in the result, the silhouette fills the whole picture exactly like the reference.'


def bang(h, seed=11):
    ref = tai_len(K + BANG[h]); a = __import__('PIL.Image').Image.open(K + BANG[h])
    t = mcp('create_image_pro', {'description': BANG_MO + (_BANG_DAC if seed != 11 else ''), 'width': a.width, 'height': a.height, 'no_background': True,
                                 'reference_images': [{'url': ref, 'usage': 'exact shape, size and composition of the wave to freeze'}], 'seed': seed})
    j = re.search(r'job_id"?\W+([0-9a-f-]{36})', t)
    if not j: print(h, t[:300], flush=True); return
    cho_xong(j.group(1), K + 'bang_' + h + ('' if seed == 11 else f's{seed}') + '_{}.png', 1); print('bang', h, seed, flush=True)


# 19/12 user: "sóng hơi bé và không được đẹp" -> 4 kiểu sóng chi tiết hơn (hướng ngang) để chọn, rồi mới làm các hướng khác theo kiểu đã chọn
KIEU = {
    'k1': 'Side view of one huge majestic wave in the style of a classic Japanese woodblock great wave, rolling to the right, deep blue body fading to bright turquoise near the crest, the crest breaking into many claw-like white foam fingers, spray and droplets flying, layered foam lines on its body.',
    'k2': 'Side view of one tall towering crescent shaped wave rolling to the right, its body translucent glowing turquoise water with light shining through it, silver moonlight glints along the curl, thick white foam crest, fine sparkling mist and droplets around it.',
    'k3': 'Side view of a big curling wave rolling to the right with a smaller wave rising in front of it, lots of white foam, swirling foam patterns on the deep blue water, heavy spray and droplets flying off the crests, glowing cyan rim light.',
    'k4': 'Side view of one big wave rolling to the right whose curl forms a perfect crescent moon shape, inside the curl glows soft silver moonlight, deep blue and turquoise water with white foam edge, sparkling droplets like stars around it.',
}
KIEU_CHUNG = ' Detailed beautiful pixel art game spell effect, rich shading, no ground, no sea surface, no horizon, transparent background, nothing else.'


def kieu(k):
    t = mcp('create_image_pro', {'description': KIEU[k] + KIEU_CHUNG, 'width': 256, 'height': 192, 'no_background': True, 'seed': 21})
    j = re.search(r'job_id"?\W+([0-9a-f-]{36})', t)
    if not j: print(k, t[:300], flush=True); return
    cho_xong(j.group(1), K + 'kieu_' + k + '_{}.png', 1); print('kieu', k, flush=True)



# 19/12 user chọn kiểu 3 (hai lớp sóng) nhưng không được cắt thẳng mép trái, mép dưới -> gen lại lấy kieu_k3_0 làm mẫu, cả con sóng nằm gọn trong khung
K3 = ('Side view of a big curling wave rolling to the right with a smaller wave rising in front of it, deep blue water with swirling white foam lines, white foam crests, spray and droplets flying off the crests, glowing cyan rim light. '
      'The whole wave group floats fully inside the picture with empty transparent margin on every side: its left end tapers off into a thin trailing tail of foam and spray, '
      'its bottom edge is a ragged line of churning white foam and splashes, never a straight cut edge. No ground, no sea surface, no horizon. Detailed beautiful pixel art game spell effect, transparent background, nothing else.')
K3_HUONG = {
    'ngang': K3,
    'truoc': ('Front view of a big curling wave rushing straight toward the viewer with a smaller wave rising in front of it, a wide arched wall of deep blue water, symmetric left and right, its long white foam crest curling forward and down toward the viewer, swirling white foam lines, spray and droplets flying toward the viewer, glowing cyan rim light, seen slightly from above. '
              'The whole wave floats fully inside the picture with empty transparent margin on every side: both side ends taper into foam and spray, the bottom edge is a ragged line of churning white foam, never a straight cut edge. No ground, no sea surface. Detailed beautiful pixel art game spell effect, transparent background, nothing else.'),
    'sau': ('Back view of a big wave rushing straight away from the viewer with a smaller wave behind it closer to us, a wide arched wall of deep blue water, symmetric left and right, we see its glossy back slope with swirling white foam lines, its long white foam crest along the top curling away from the viewer, spray blowing back toward us, glowing cyan rim light, seen slightly from above. '
            'The whole wave floats fully inside the picture with empty transparent margin on every side: both side ends taper into foam and spray, the bottom edge is a ragged line of churning white foam, never a straight cut edge. No ground, no sea surface. Detailed beautiful pixel art game spell effect, transparent background, nothing else.'),
}


_GON = ' IMPORTANT: the wave is drawn small in the middle of the picture, it covers only the central 70 percent of the width and height, and a wide empty transparent border surrounds it on all four sides; nothing touches the edges of the picture.'


def k3(h, seed):
    ref = tai_len(K + 'kieu_k3_0.png')
    t = mcp('create_image_pro', {'description': K3_HUONG[h] + (_GON if seed > 32 else ''), 'width': 256, 'height': 192, 'no_background': True, 'style_image_url': ref,
                                 'reference_images': [{'url': ref, 'usage': 'the wave art style: colours, foam lines, crest shape, spray'}], 'seed': seed})
    j = re.search(r'job_id"?\W+([0-9a-f-]{36})', t)
    if not j: print(h, t[:300], flush=True); return
    cho_xong(j.group(1), K + f'k3_{h}_{seed}' + '_{}.png', 1); print('k3', h, seed, flush=True)


if __name__ == '__main__':
    if sys.argv[1:2] == ['k3']:
        with ThreadPoolExecutor(6) as ex: list(ex.map(lambda a: k3(*a), [(h, sd) for h in (sys.argv[2].split(',') if len(sys.argv) > 2 else K3_HUONG) for sd in ((31, 32) if len(sys.argv) < 4 else [int(x) for x in sys.argv[3].split(',')])]))
    elif sys.argv[1:2] == ['kieu']:
        with ThreadPoolExecutor(4) as ex: list(ex.map(kieu, sys.argv[2:] or KIEU))
    elif sys.argv[1:2] == ['bang']:
        with ThreadPoolExecutor(3) as ex: list(ex.map(lambda a: bang(*a.split(':')[:1], *[int(x) for x in a.split(':')[1:]]), sys.argv[2:] or BANG))
    else: _chinh()
