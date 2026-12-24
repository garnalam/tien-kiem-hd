"""Hiệu ứng chiêu 2 phi tiêu nữ Tứ Phương Tiếp Tiêu (user chọn A 22/12). gen_ai/ket_qua/hoa/tu_phuong/. Không tự vẽ: khung create_image_pro, chuyển động animate_image (vfx_hai_trieu.dong).
   PIXELLAB_KHOA=2 python tools/vfx_tu_phuong.py khung [ten,...] [seed,...]   |   dong ten:anh.png[:cuoi.png] ...
vet: vệt cát lửa phi tiêu bay để lại (nằm ngang, đầu sáng bên phải); trung: tia cắt trúng đòn tóe cát; bat: chớp vàng lúc bắt tiêu."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vfx_hai_trieu as v; from concurrent.futures import ThreadPoolExecutor
ai = v.ai; v.K = K = 'gen_ai/ket_qua/hoa/tu_phuong/'; os.makedirs(K, exist_ok=True)
Y = (' Exquisite highly detailed pixel art game effect, elegant like an East Asian painting, colors of burning desert sand: white-gold, golden yellow, amber, orange, deep red brown outline, crisp pixels, '
     'high contrast, transparent background, nothing else: no person, no weapon, no text. Everything inside the picture with empty margin, nothing cut off.')
T = {'vet': (256, 64, 'One long straight horizontal ribbon of burning golden sand hanging in the air, left behind by something flying very fast to the right: a sharp bright white gold cutting line along its centre, '
                     'molten sand grains spiralling around it in a twisted braid, licking orange flames along its edges, the right end bright, the left end thinning out into golden dust and embers.'),
     'trung': (128, 128, 'A sharp slash impact: one bright white gold diagonal cut line with a burst of molten sand grains, small embers and flame wisps spraying out sideways from the cut.'),
     'bat': (128, 128, 'A small round burst of golden light and sand sparks: a bright white gold flash in the centre with a thin ring of glowing sand grains and embers spreading out.')}
v.DONG.update({
    'vsong': (8, 'The ribbon of burning sand stays in place and churns: sand grains swirl along the braid, the flames along its edges flicker and lick, embers drift up, the white gold core shimmers. Seamless loop.'),
    'vtan': (8, 'The ribbon of burning sand stops burning and breaks apart: the flames die out, the sand grains loosen and scatter, drifting down and away as golden dust that fades until nothing is left.'),
    'trung': (8, 'The cut line flashes bright, the molten sand grains and embers burst out from it, fly apart and fade away completely.'),
    'bat': (8, 'The flash of golden light bursts, the ring of sand sparks spreads out wider and fades away completely.')})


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
