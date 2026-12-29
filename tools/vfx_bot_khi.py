"""Hiệu ứng chiêu 1 trượng nam "Bọt Khí Đáy Hồ" (gen_ai/ket_qua/thuy/bot_khi/). Không tự vẽ: khung chính bằng create_image_pixen, chuyển động bằng animate_image.
   python tools/vfx_mua_nguoc.py khung [ten,...]      -> <ten>_<seed>.png (2 bản mỗi hình)
   python tools/vfx_mua_nguoc.py dong ten:anh[:cuoi] ...  -> <ten>/NN.png (anh, cuoi: tên tệp khung trong thư mục)"""
import os, re, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cuoi_ngua_ai as ai
K = 'gen_ai/ket_qua/thuy/bot_khi/'; os.makedirs(K, exist_ok=True)
Y = ' Beautiful detailed pixel art game spell effect, clear blue, cyan and white water, glowing highlights, slender and elegant, transparent background, nothing else.'
Y = ' Beautiful detailed pixel art game spell effect, clear transparent water bubbles with white highlights and pale blue and cyan rims, glossy, transparent background, nothing else.'
KHUNG = {
    'chuoi': (192, 96, 'A stream of many round shiny air bubbles of different sizes flying to the right in a long wavy line, bigger bubbles at the front on the right, small ones trailing at the left.'),
    'cum': (128, 128, 'A dense round ball made of many shiny transparent air bubbles of different sizes packed together, like a big cluster of bubbles underwater, the middle area empty and see-through.'),
    'noi': (96, 160, 'Many small and tiny round air bubbles rising upward in a loose wavy column like underwater, sparse at the top.'),
    'vo': (128, 128, 'A big water bubble bursting: a bright splash ring and many droplets and tiny bubbles flying outward in all directions.'),
}
DONG = {
    'chuoi': (12, 'The bubbles keep flowing to the right along the wavy line, wobbling, seamless loop.'),
    'cum': (12, 'The bubbles wobble, bob and drift gently around the ball, a few small bubbles float off upward, seamless loop.'),
    'noi': (16, 'The bubbles keep rising upward, wobbling side to side, new ones appearing at the bottom, seamless loop.'),
    'vo': (12, 'The splash and droplets fly further outward, fall and fade away.'),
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
