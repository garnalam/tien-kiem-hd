"""Hiệu ứng chiêu 4 phi tiêu nữ Kính Nắng (bảng 5 chiêu đã chốt). gen_ai/ket_qua/hoa/kinh_nang/. Không tự vẽ: khung create_image_pro, chuyển động animate_image (vfx_hai_trieu.dong).
   PIXELLAB_KHOA=2 python tools/vfx_kinh_nang.py khung [ten,...] [seed,...]   |   dong ten:anh.png[:cuoi.png] ...
cat_bay: dòng cát bay lên tỏa thành vòng; kinh: tấm kính tròn nung từ cát (nhìn chếch từ dưới); cot: cột nắng lửa thẳng đứng; cham: chỗ cột nắng chạm đất sôi lên;
ranh: rãnh cát chảy thành thủy tinh vàng trên mặt đất; manh: một mảnh kính nắng rơi có vệt sáng."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vfx_hai_trieu as v; from concurrent.futures import ThreadPoolExecutor
ai = v.ai; v.K = K = 'gen_ai/ket_qua/hoa/kinh_nang/'; os.makedirs(K, exist_ok=True)
Y = (' Exquisite highly detailed pixel art game effect, elegant and majestic, colors of desert noon sunlight: white-hot core, bright gold, warm amber, vivid orange, a little deep red, dark red-brown outline, '
     'crisp pixels, strong contrast, transparent background, nothing else: no person, no weapon, no text. Everything inside the picture with empty margin, nothing cut off.')
T = {'cat_bay': (192, 192, 'Many thin streams of glowing golden sand flowing upward from the bottom and spreading out at the top into a flat horizontal ring, grains and sparkles, airy and graceful'),
     'kinh': (256, 128, 'A large round lens of clear molten golden glass floating flat in the air, seen from slightly below so it looks like a wide ellipse: smooth transparent amber center with a bright white glare, a thick rim of flowing glowing sand around the edge, small sparkles'),
     'cot': (96, 256, 'A tall straight vertical column of focused sunlight fire from top to bottom: a narrow white-hot core, bright golden yellow around it, thin orange flames licking along both edges, heat sparkles'),
     'cham': (160, 96, 'The spot where a focused beam of sunlight hits desert sand: a small pool of glowing molten sand bubbling and boiling, bright white-gold center, splashes of molten droplets, small flames and smoke wisps'),
     'ranh': (256, 64, 'A long horizontal groove of desert sand melted into glowing golden glass, seen from above at an angle: a smooth shiny molten amber channel with bright highlights, glowing orange edges, cooling dark red spots'),
     'manh': (64, 128, 'A single sharp falling shard of glowing golden glass pointing down, with a thin streak of white-gold light trailing above it, small sparkles')}
v.DONG.update({
    'tao': (8, 'The streams of golden sand swirl in and melt together into a smooth round lens of molten golden glass with a glowing rim, a bright glare flashes across it.'),
    'ksong': (8, 'The golden glass lens shimmers: a bright glare slowly slides across its surface, the sand rim keeps flowing around the edge, sparkles twinkle. Seamless loop.'),
    'kvo': (8, 'The golden glass lens cracks from the center and shatters into many sharp glowing shards that burst outward and fall down, sparkles scatter and fade.'),
    'cot': (8, 'The column of sunlight fire blazes: the white-hot core pulses, flames flicker and lick upward along the edges, sparks rise. Seamless loop.'),
    'cham': (8, 'The molten sand bubbles and boils, droplets splash up and fall back, small flames flicker and smoke wisps rise. Seamless loop.'),
    'cat_bay': (8, 'The streams of golden sand keep flowing upward and spreading into the ring at the top, grains sparkle. Seamless loop.')})


def mot(a):
    t, s = a; w, h, d = T[t]; q = dict(description=d + Y, width=w, height=h, no_background=True, seed=s, reference_images=[{'url': ai.tai_len('gen_ai/ket_qua/hoa/rong_thuc/p_chom_1_0.png'), 'usage': 'only the pixel art rendering style: dark outlines, glowing orange-red-gold fire shading; do not draw this dragon'}])
    r = ai.mcp('create_image_pro', q); m = re.search(r'job_id"?\W+([0-9a-f-]{36})', r)
    if not m: print(t, r[:300]); return
    ai.cho_xong(m.group(1), f'{K}p_{t}_{s}_' + '{}.png', 1); print(t, s, flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'khung':
        ts = sys.argv[2].split(',') if len(sys.argv) > 2 else list(T); bs = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else (1, 2)
        with ThreadPoolExecutor(14) as ex: list(ex.map(mot, [(t, s) for t in ts for s in bs]))
    else:
        with ThreadPoolExecutor(10) as ex: list(ex.map(lambda a: v.dong(*a.split(':')), sys.argv[2:]))
