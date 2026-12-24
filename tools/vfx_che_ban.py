"""Hiệu ứng chiêu 4 trượng nam "Che Cho Bạn" (gen_ai/ket_qua/thuy/che_ban/). Không tự vẽ: khung chính bằng create_image_pixen, chuyển động bằng animate_image.
   python tools/vfx_mua_nguoc.py khung [ten,...]      -> <ten>_<seed>.png (2 bản mỗi hình)
   python tools/vfx_mua_nguoc.py dong ten:anh[:cuoi] ...  -> <ten>/NN.png (anh, cuoi: tên tệp khung trong thư mục)"""
import os, re, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cuoi_ngua_ai as ai
K = 'gen_ai/ket_qua/thuy/che_ban/'; os.makedirs(K, exist_ok=True)
Y = ' Beautiful detailed pixel art game spell effect, layered, clear blue, cyan and white water with foam, glowing highlights, transparent background, nothing else.'
KHUNG = {
    'xoan': (224, 64, 'Two thin streams of bright water twisting around each other in a tight spiral like a rope, flying to the right, a bright foamy glowing head at the right end, fine droplets spraying behind.'),
    'vom': (128, 160, 'A tall egg-shaped protective shell made of clear flowing water standing on the ground, see-through and hollow, the inside empty and transparent, bright glossy rim and white highlights at its edges, gentle ripples on its surface, a ring of foam where it meets the ground.'),
    'vom2': (128, 160, 'A large thin transparent egg-shaped bubble shield made of a thin film of water, completely empty and see-through inside so the background shows through, only its bright glossy outline rim, a few curved white highlights and faint flowing streaks on the film are visible, a thin ring of foam on the ground at its base.'),
    # làm lại 19/12 (user chê khiên mỏng, truyền như bắn chưởng)
    'thac': (176, 208, 'A powerful circular waterfall: a glowing ring of swirling water floating high in the air pours a thick curtain of rushing white and blue water straight down all around in a cylinder to the ground, huge foamy crown splash and mist at the base, the inside of the cylinder empty.'),
    'vom3': (176, 192, 'A big thick protective dome of deep blue water standing on the ground, several layers of flowing water swirling over its surface, two glowing rings of water orbiting around it at different angles, a bright foamy base, glossy white highlights, the inside empty and see-through.'),
    'song_dat': (224, 64, 'A glowing stream of water flowing along the ground from left to right like a small shining river carved in the earth, foam and sparkles along it, seen from a three-quarter top-down view.'),
    'day_noi': (224, 48, 'A long steady glowing tether made of flowing water stretched straight from left to right, a bright braided core with water streaming along it, small droplets and sparkles around it.'),
    # user chọn B Khiên Xoáy Đáy Hồ: khiên dày nhiều lớp + 2 vòng nước quay (vòng làm riêng để xoay quanh bạn)
    'vom4': (176, 192, 'A big thick protective dome shield made of deep clear water, several layers of flowing water swirling over its curved surface, glossy white highlights, bright foam at its bottom edge, the middle see-through, floating, no ground, no grass, no base.'),
    'vanh': (192, 64, 'A thin elliptical ring made of rushing water seen at a tilt from slightly above, bright white foam crest, small spray droplets, the middle empty, no ground.'),
    'trao': (128, 128, 'A circle of water surging straight up from the ground into a tall ring-shaped wall of rising water like a crown splash, the center empty, foam and droplets at the top.'),
    'gon2': (96, 96, 'Concentric ripple rings spreading across a smooth water surface from a bright point of impact, seen straight on, a white flash in the center, small droplets.'),
    'song': (224, 96, 'A wide flat ring of water wave bursting outward along the ground, seen from a three-quarter top-down view as a wide ellipse, white foam crest, spray flying outward, the center empty.'),
    'bung': (160, 160, 'A dome of water exploding outward: curved sheets of water, big splashes and many droplets flying out in every direction, bright white foam in the center.'),
}
DONG = {
    'xoan': (12, 'The two streams keep twisting around each other and flowing to the right, droplets spraying, seamless loop.'),
    'vom': (12, 'Water flows over the shell surface, the highlights glide around it, ripples shimmer, seamless loop.'),
    'vom2': (12, 'Faint water streaks flow around the thin film, the highlights glide around the rim, the film shimmers, seamless loop.'),
    'bung2': (12, 'The water fountain splashes higher, then falls back down and fades away.'),
    'vom4': (12, 'Layers of water swirl and flow over the dome surface, highlights glide around, seamless loop.'),
    'vanh': (12, 'Water rushes around the ring, the foam crest and spray travel around it, seamless loop.'),
    'vanh2': (12, 'Water rushes around the ring, the foam crest and spray travel around it, seamless loop.'),
    'trao': (12, 'The water surges higher from the ground ring, reaches up and curls inward at the top.'),
    'gon2': (12, 'The ripple rings spread outward and fade away.'),
    'song': (12, 'The ring wave expands wider outward and fades, spray flying.'),
    'bung': (12, 'The splash flies further outward, droplets scatter and fade away.'),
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
