"""Hiệu ứng chiêu 1 trượng nam "Mưa Ngược" (gen_ai/ket_qua/thuy/mua_nguoc/). Không tự vẽ: khung chính bằng create_image_pixen, chuyển động bằng animate_image.
   python tools/vfx_mua_nguoc.py khung [ten,...]      -> <ten>_<seed>.png (2 bản mỗi hình)
   python tools/vfx_mua_nguoc.py dong ten:anh[:cuoi] ...  -> <ten>/NN.png (anh, cuoi: tên tệp khung trong thư mục)"""
import os, re, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cuoi_ngua_ai as ai
K = 'gen_ai/ket_qua/thuy/mua_nguoc/'; os.makedirs(K, exist_ok=True)
Y = ' Beautiful detailed pixel art game spell effect, clear blue, cyan and white water, glowing highlights, slender and elegant, transparent background, nothing else.'
KHUNG = {
    'gon': (192, 80, 'Concentric water ripple rings spreading on the ground, seen from a low top-down angle so the rings are flat ellipses, a few small droplets just lifting off the ripples.'),
    'len': (96, 192, 'A column of many separate water droplets rising straight upward from the ground like rain falling in reverse, droplets slightly elongated vertically, small ripples on the ground at the bottom.'),
    'treo': (256, 160, 'A wide oval cloud of hundreds of separate glittering water droplets suspended motionless in mid-air, dense in the middle and sparse at the edges, each droplet round and shiny with a white highlight, no cloud, no ground.'),
    'kim': (256, 160, 'A wide oval cloud of hundreds of thin straight needles of water suspended in mid-air, every needle pointing exactly to the right, dense in the middle and sparse at the edges, glinting, no cloud, no ground.'),
    'kim2': (256, 144, 'Hundreds of thin short horizontal streaks of water scattered over a wide area, all exactly parallel and pointing to the right like rain flying sideways, separated with empty space between them, each streak with a bright head on the right, no cloud, no ground.'),
    'treo2': (256, 144, 'Many separate small round sparkling water droplets of different sizes scattered sparsely and floating in mid-air over a wide area, lots of empty space between them, each droplet shiny with a white highlight, no cloud, no ground.'),
    'trung': (128, 128, 'Many thin water needles striking one spot and shattering into a bright splash burst, droplets and spray flying outward in a star shape.'),
    'mua': (192, 160, 'A rain shower falling straight down from a thin pale mist, many long thin rain streaks, small splash rings popping on the ground at the bottom.'),
}
DONG = {
    'gon': (12, 'The ripple rings expand outward and fade away while the small droplets rise up and leave the top.'),
    'len': (16, 'The droplets keep moving straight upward steadily, new droplets keep rising from the ground ripples, seamless loop.'),
    'treo': (12, 'The droplets stay in place, each one gently bobbing up and down and twinkling, seamless loop.'),
    'keo': (8, 'Each floating droplet slowly stretches into a thin needle of water pointing to the right.'),
    'dong': (16, 'The needles stream to the right continuously like a river current, flowing, seamless loop.'),
    'trung': (12, 'The needles hit, the splash bursts outward, spray flies off and fades away.'),
    'mua': (16, 'The rain keeps falling straight down and splash rings keep popping at the bottom, seamless loop.'),
}


def khung(ten, seed):
    w, h, d = KHUNG[ten]; r = ai.mcp('create_image_pixen', dict(width=w, height=h, description=d + Y, no_background=True, seed=seed)); m = re.search(r'job_id"?\W+([0-9a-f-]{36})', r)
    if not m: print(ten, r[:300]); return
    ai.cho_xong(m.group(1), f'{K}{ten}_{seed}' + '{}.png', 1); os.replace(f'{K}{ten}_{seed}0.png', f'{K}{ten}_{seed}.png'); print(ten, seed, flush=True)


def dong(ten, anh, cuoi=None):
    n, mo = DONG[ten]; q = dict(action=mo, frame_count=n, first_frame_url=ai.tai_len(K + anh), seed=7)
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
