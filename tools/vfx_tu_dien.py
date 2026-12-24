"""Hiệu ứng chiêu 2 rìu nam Tứ Diện Phủ (user chọn 23/12, bảng riu_nam_chieu2_phac3.png). gen_ai/ket_qua/tho/tu_dien/. Không tự vẽ: khung create_image_pro, chuyển động animate_image (vfx_hai_trieu.dong).
   PIXELLAB_KHOA=2 python tools/vfx_tu_dien.py khung [ten,...] [seed,...]   |   dong ten:anh.png[:cuoi.png] ...   (đã chọn 23/12: cong<-p_cong_1, thang<-p_thang_2, tia<-p_tia_1, tia2<-p_tia_2, dai<-p_dai_1, cha<-p_cha_1; p_cong_2 có mảng đen, bỏ)
Tông vàng hợp giáp (user 23/12: chỉ một chiêu tím). Hiệu ứng chỉ là phần nối dài của rìu (user: "game võ thuật không phải game chưởng"):
cong: vệt lưỡi rìu hình trăng khuyết (tát bản lưỡi, móc chân, chặt); thang: vệt thẳng ngắn (thúc chuôi); tia: tia va chạm vàng chỗ trúng."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vfx_hai_trieu as v; from concurrent.futures import ThreadPoolExecutor
ai = v.ai; v.K = K = 'gen_ai/ket_qua/tho/tu_dien/'; os.makedirs(K, exist_ok=True)
Y = (' Exquisite highly detailed pixel art game effect for a martial arts action game, crisp and clean, colors: blazing white core, bright pale gold, warm gold, a thin amber edge, '
     'transparent background, nothing else: no person, no monster, no weapon, no text, no dust, no smoke, no magic symbols. Everything inside the picture with empty margin, nothing cut off.')
T = {'cong': (160, 96, 'A single sharp crescent-shaped motion trail left by a heavy axe blade swinging fast from left to right: thick and blazing white-gold at the leading end on the right, '
                       'tapering into a thin fading gold tail on the left, smooth clean curve, a few tiny sparks flying off the outer edge'),
     'thang': (128, 48, 'A short straight horizontal speed streak of a fast thrust pointing to the right: a bright white-gold core line with thin gold speed lines along it, sharp tip on the right, fading tail on the left'),
     'dai': (256, 56, 'One long slender ribbon of polished golden light lying perfectly horizontal, perfectly straight, the trail of a heavy battle axe blade: the right end is the bright head, a clean razor-sharp white-gold band, '
                     'then bright gold, warm amber and finally deep bronze toward the left, gradually getting thinner until it ends in a needle point and a few gold sparkles at the far left. Smooth crisp edges, a thin brighter line along its upper edge'),
     'cha': (96, 144, 'One huge heavy vertical cleave of an axe: a tall wedge-shaped split of blazing white-gold light, wide and bright at the top, tapering to a sharp point at the bottom, thin gold cracks of light branching out to both sides and gold sparks bursting outward'),
     'tia': (64, 64, 'A small sharp impact flash where a heavy steel weapon strikes: a bright white-gold star burst with crisp radiating spikes and a few tiny gold sparks flying out')}
v.DONG.update({
    'cong': (8, 'The crescent motion trail fades away from its tail to its head: the thin tail disappears first, the bright head thins out, tiny sparks drift off and vanish. The curve does not move.'),
    'thang': (6, 'The speed streak flashes bright then quickly thins and fades from the tail to the tip.'),
    'dai': (8, 'The straight ribbon of golden light stays in exactly the same place, same length and thickness; only its inner glow and tiny sparkles flow from the right end toward the left, seamless loop.'),
    'cha': (8, 'The cleave flashes brighter, the side cracks shoot outward, then everything gets thinner, breaks into tiny gold sparks and vanishes completely.'),
    'tia2': (6, 'The impact flash bursts outward: the spikes shoot out, the sparks fly, then everything shrinks and fades away quickly.'),
    'tia': (6, 'The impact flash bursts outward: the spikes shoot out, the sparks fly, then everything shrinks and fades away quickly.')})


def mot(a):
    t, s = a; w, h, d = T[t]; q = dict(description=d + Y, width=w, height=h, no_background=True, seed=s,
                                       reference_images=[{'url': ai.tai_len('gen_ai/ket_qua/tho/phac_rn/p_tu3_0.png'), 'usage': 'only the pixel art rendering style and the gold colour of the axe trail; do not draw any character or scene'}])
    r = ai.mcp('create_image_pro', q); m = re.search(r'job_id"?\W+([0-9a-f-]{36})', r)
    if not m: print(t, r[:300]); return
    ai.cho_xong(m.group(1), f'{K}p_{t}_{s}_' + '{}.png', 1); print(t, s, flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'khung':
        ts = sys.argv[2].split(',') if len(sys.argv) > 2 else list(T); bs = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else (1, 2)
        with ThreadPoolExecutor(6) as ex: list(ex.map(mot, [(t, s) for t in ts for s in bs]))
    else:
        with ThreadPoolExecutor(6) as ex: list(ex.map(lambda a: v.dong(*a.split(':')), sys.argv[2:]))
