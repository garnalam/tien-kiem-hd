"""Hiệu ứng chiêu 5 trượng nam "Đại Hải Triều Âm" (gen_ai/ket_qua/thuy/hai_trieu/). Không tự vẽ: khung chính bằng create_image_pixen, chuyển động bằng animate_image.
   python tools/vfx_mua_nguoc.py khung [ten,...]      -> <ten>_<seed>.png (2 bản mỗi hình)
   python tools/vfx_mua_nguoc.py dong ten:anh[:cuoi] ...  -> <ten>/NN.png (anh, cuoi: tên tệp khung trong thư mục)"""
import os, re, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cuoi_ngua_ai as ai
K = 'gen_ai/ket_qua/thuy/hai_trieu/'; os.makedirs(K, exist_ok=True)
Y = ' Beautiful detailed pixel art game spell effect, layered, clear blue, cyan and white water with foam, glowing highlights, transparent background, nothing else.'
KHUNG = {
    # phác 2 (19/12): A lưới nước, B một hơi đáy hồ, C mặt hồ soi bóng
    'luoi': (224, 128, 'A huge fishing net woven from thin glowing threads of water, thrown wide open in the air and spreading out, seen from a three-quarter view, sparkling droplets hanging on every knot.'),
    'luoi_bo': (128, 128, 'A round bundle tightly wrapped in a net of glowing water threads, the net being twisted shut at the top, water squeezed out and spraying from the gaps.'),
    'anh_day': (256, 160, 'Soft beams of light shining down through deep lake water, rippling caustic light patterns, many small air bubbles floating up, deep blue-green tint, underwater mood.'),
    'rong_kinh': (224, 96, 'A long slender serpentine water dragon made of almost invisible clear glassy water, seen only by its bright thin outline, refraction and a trail of tiny bubbles, swimming silently to the right, calm and graceful.'),
    'guong': (224, 96, 'A perfectly still round lake surface lying flat on the ground like a mirror, reflecting a pale sky, a thin bright rim, seen from a three-quarter top-down view.'),
    'guong_vo': (224, 128, 'A flat round lake surface on the ground shattering like glass, bright cracks radiating from the center, sharp shards of water flying upward, seen from a three-quarter view.'),
    # phác 3 (19/12): user muốn rồng nước, ngầu, đánh liên hoàn như chiêu 5 các phái khác
    'rong': (224, 96, 'A fierce long water dragon made of rushing deep blue water, white foam mane and whiskers, glowing cyan eyes, open jaws, body undulating, swimming fast to the right, spray and droplets trailing behind.'),
    'rong_vong': (192, 128, 'A long water dragon of rushing blue water and white foam coiled in a wide flat ring chasing its own tail, seen from a three-quarter top-down view, the middle of the ring empty, spray flying.'),
    'dau_rong': (192, 192, 'A giant fierce water dragon head roaring with its jaws wide open, facing right, made of rushing blue water and white foam, horns and long flowing whiskers of water, glowing cyan eyes, spray flying.'),
    'gam': (224, 128, 'A wide cone-shaped roaring blast of water and foam bursting out to the right, with concentric ripple rings of sound inside it and spray flying at the edges.'),
    # duyệt 19/12, user muốn rồng đẹp như rồng vàng giáo nam (kim/kim_long: thân dài thẳng 400x96 rồi uốn theo đường bay bằng rong_uon)
    'rong_dai': (400, 96, 'A very long slender Chinese dragon seen exactly from the side, its body stretched out perfectly straight and horizontal from the tail at the far left to the head at the far right, head facing right with open jaws, long flowing whiskers, antler horns, a flowing white foam mane along its whole back, four small clawed legs, the whole body made of clear glowing deep blue and cyan water with shiny water scales and white foam highlights, the tail ending in a fan of white foam.'),
}
DONG = {
    'rong_dai': (12, 'The dragon stays in exactly the same place and shape; only its foam mane, whiskers and tail foam ripple and flow, and light shimmers along its water body, seamless loop.'),
    'r_dau': (8, 'The dragon head and front body stay in exactly the same place and shape; only the foam mane, the long whiskers and the jaw move a little, water shimmers, seamless loop.'),
    'r_duoi': (8, 'The dragon tail and body stay in exactly the same place and shape; only the white foam fan at the tail tip and the foam mane ripple and flow, seamless loop.'),
    # rồng lớn cuối (tools/rong_lon.py, chọn lon_east_0, lon_south_0, lon_north_1)
    'lon_east': (12, 'The dragon stays in the same place, rearing up; it roars with its jaws opening wider, its foam mane and whiskers whip back, the water column at the bottom swirls and splashes, seamless loop.'),
    'lon_south': (12, 'The dragon stays in the same place, facing the viewer; it roars with its jaws opening wider, its foam mane and whiskers whip back, the whirlpool at the bottom swirls and splashes, seamless loop.'),
    'lon_north': (12, 'The dragon stays in the same place, seen from behind; its foam mane and whiskers whip and flow, its head pushes forward a little as it roars, the water at the bottom swirls and splashes, seamless loop.'),
    'dau_rong': (12, 'The dragon head roars: the jaws open wider, the whiskers and foam mane whip back, spray bursts from its mouth, then it keeps roaring.'),
    'gam': (12, 'The roaring blast pushes outward to the right, the ripple rings travel along it, spray flies, then it fades.'),
}

def khung(ten, seed):
    w, h, d = KHUNG[ten]; r = ai.mcp('create_image_pixen', dict(width=w, height=h, description=d + Y, no_background=True, seed=seed)); m = re.search(r'job_id"?\W+([0-9a-f-]{36})', r)
    if not m: print(ten, r[:300]); return
    ai.cho_xong(m.group(1), f'{K}{ten}_{seed}' + '{}.png', 1); os.replace(f'{K}{ten}_{seed}0.png', f'{K}{ten}_{seed}.png'); print(ten, seed, flush=True)


def dong(ten, anh, cuoi=None):
    n, mo = DONG[ten]; q = dict(action=mo, frame_count=n, seed=7)
    if anh: q['first_frame_url'] = ai.tai_len(K + anh)
    if cuoi: q['last_frame_url'] = ai.tai_len(K + cuoi)
    r = ai.mcp('animate_image', q); m = re.search(r'job_id"?\W+([0-9a-f-]{36})', r)
    if not m: print(ten, r[:400]); return
    os.makedirs(K + ten, exist_ok=True); ai.cho_xong(m.group(1), K + ten + '/{:02d}.png', n + 1); print(ten, flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'khung':
        ts = sys.argv[2].split(',') if len(sys.argv) > 2 else list(KHUNG)
        with ThreadPoolExecutor(12) as ex: list(ex.map(lambda a: khung(*a), [(t, s) for t in ts for s in (51, 52)]))
    else:
        with ThreadPoolExecutor(8) as ex: list(ex.map(lambda a: dong(*a.split(':')), sys.argv[2:]))
