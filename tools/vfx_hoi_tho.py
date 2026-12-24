"""Hiệu ứng chiêu 1 trượng nam "Hơi Thở Giá" (gen_ai/ket_qua/thuy/hoi_tho/). Không tự vẽ: khung chính bằng create_image_pixen, chuyển động bằng animate_image.
   python tools/vfx_mua_nguoc.py khung [ten,...]      -> <ten>_<seed>.png (2 bản mỗi hình)
   python tools/vfx_mua_nguoc.py dong ten:anh[:cuoi] ...  -> <ten>/NN.png (anh, cuoi: tên tệp khung trong thư mục)"""
import os, re, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cuoi_ngua_ai as ai
K = 'gen_ai/ket_qua/thuy/hoi_tho/'; os.makedirs(K, exist_ok=True)
Y = ' Beautiful detailed pixel art game spell effect, clear blue, cyan and white water, glowing highlights, slender and elegant, transparent background, nothing else.'
Y = ' Beautiful detailed pixel art game spell effect, icy white, pale blue and cyan, frost and cold mist, glowing highlights, transparent background, nothing else.'
KHUNG = {
    'gom': (128, 128, 'Wisps of icy white mist and tiny snowflakes spiralling inward toward one bright cold point in the center, frosty blue glow.'),
    'non': (256, 128, 'A wide cone of freezing frost breath blasting to the right from a narrow point at the left edge, swirling white and pale blue mist, sparkling ice crystals and snowflakes inside, the cone widens toward the right edge.'),
    'mat': (256, 96, 'A flat patch of white frost and thin ice covering the ground, seen from a low top-down angle so it is a wide flat ellipse, feathery frost crystal patterns, glints.'),
    'non2': (256, 128, 'A huge billowing gust of freezing white mist blowing to the right, thin at the left edge and spreading wider and wider toward the right like a fan of fog, made of soft swirling clouds of cold vapor with sparkling ice crystals and snowflakes, soft fading edges, no hard outline, no solid object.'),
    'mat2': (256, 96, 'Thin white frost and rime spreading flat over the ground seen from a low top-down angle, a wide flat irregular patch with soft feathery edges that fade out, delicate frost crystal patterns and glints, no rim, no soil, no walls.'),
    'manh': (128, 128, 'An explosion of shattered ice: many sharp clear pale blue ice shards and chunks bursting outward in all directions from the center, white frost dust and sparkles.'),
    'khoi': (128, 128, 'An irregular chunk of clear pale blue ice like a frozen statue block, frosty surface with white rime, cracks and shine, standing on the ground, empty inside.'),
}
DONG = {
    'gom': (12, 'The mist wisps keep spiralling inward and get sucked into the center point, which glows brighter, seamless loop.'),
    'non': (16, 'The frost breath billows and swirls continuously outward to the right, ice crystals tumbling forward, seamless loop.'),
    'tan': (16, 'The frost breath stops blowing, the mist drifts apart, thins out and fades away, leaving only a few falling snowflakes.'),
    'mat': (12, 'The frost patch glints, small sparkles twinkle across the ice, seamless loop.'),
    'dong': (12, 'Frost and ice quickly crystallize and grow upward from the ground into this ice block.'),
    'no': (16, 'The ice shards keep flying outward, tumbling and spinning, then fall down and fade away into frost dust.'),
    'sang': (8, 'The ice block stays still while light glints slide across its surface and tiny frost sparkles twinkle around it, seamless loop.'),
    'vo': (16, 'The ice block cracks all over and shatters, shards and frost dust burst outward and fall, then fade away.'),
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
