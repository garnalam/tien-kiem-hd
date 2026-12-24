# Hình của chiêu 5 Khẩu Ký Triệu Hồi (Dạ Ảnh): Hỏa Hồ chín đuôi ba hướng, cầu lửa, cầu lửa phi tiêu, cú va, cú nổ. PIXELLAB_KHOA=2 python tools/vfx_ho_ly.py dong ten:anh[:cuoi] ... | khung ten,...
import sys, os, re; sys.path.insert(0, 'tools'); import cuoi_ngua_ai as ai
from concurrent.futures import ThreadPoolExecutor
K = 'gen_ai/ket_qua/hoa/ho_ly5/'; P = 'gen_ai/ket_qua/hoa/phac_nin/'
F = 'the nine-tailed fire fox spirit '; C = ' Same fox, same place, feet do not move, same pixel art style, same colours, transparent background, nothing else appears, no ball, no beam.'
MO = {'mo': F + 'lowers its head slightly forward and opens its jaws wide, mouth stays open, nine flame tails rise and flow like ribbons.' + C,
      'giu': F + 'holds its mouth wide open, chest breathing, mane and nine flame tails keep flowing and waving like fire in the wind, seamless loop.' + C,
      'duoi': F + 'seen from behind keeps looking away from the viewer, its head stays exactly still, only its nine flame tails and mane keep flowing and waving like fire in the wind, seamless loop.' + C,
      'phun': F + 'snaps its head forward in a powerful roar with jaws wide open, mane and tails whipped backward by the force, then settles.' + C,
      'tan': F + 'dissolves gracefully into streaming ribbons of flame and embers that drift upward and burn out, until almost nothing is left. Same colours, transparent background.',
      'no': 'the spinning fire star swells and bursts open into a huge dome made of countless thin curved flame blades spinning around a blinding core. Transparent background.',
      'tan_no': 'the huge dome of curved flame blades unwinds outward, blades fly apart, fire breaks into thin curling ribbons and embers and fades away. Transparent background.',
      'cau': 'the ball of fire spins fast clockwise around its white-hot core, flame bands swirling, small flames licking off its edge, stays the same size and place, seamless loop. Transparent background.',
      'tu': 'bright embers and thin flame streaks rush inward from all sides and are swallowed by the glowing core, the core grows brighter. Transparent background.',
      'va': 'the two crossing crescent slashes of fire flare up with a blinding white flash at the crossing point and then scatter into sparks and thin flame ribbons. Transparent background.'}
ST = ' In the same elegant pixel art style as the reference: clean flowing flame shapes, rich crimson, orange, gold and white-gold, majestic and beautiful. Exquisite pixel art game effect, transparent background, nothing else, no character, everything inside the picture with empty margin, nothing cut off.'
KHUNG = {'p_tan': (256, 256, 'About twenty thin separate curling ribbons and wisps of flame with glowing embers drifting upward and burning out, spread loosely over the whole picture in a wide fan shape, large empty gaps between them, darker crimson at the ends.'),
         'p_va': (224, 224, 'Two huge sharp crescent blade slashes of fire crossing each other in an X, blinding white-gold burst where they cut through each other, sparks thrown out along both blades.'),
         'p_tu': (160, 160, 'Many thin curved streaks of flame and bright embers rushing inward from every side toward one small white-hot glowing core in the centre, like fire being gathered.')}
ANH = lambda a: (P + a[1:] if a[0] == '@' else K + a) + '.png'


def dong(v):
    ten, anh, *cuoi = v.split(':'); goc = re.sub('_[esn]$', '', ten); q = dict(action=MO[goc], frame_count=8, seed=7, first_frame_url=ai.tai_len(ANH(anh)))
    if cuoi: q['last_frame_url'] = ai.tai_len(ANH(cuoi[0]))
    r = ai.mcp('animate_image', q); m = re.search(r'job_id"?\W+([0-9a-f-]{36})', r)
    if not m: print(ten, r[:400]); return
    os.makedirs(K + ten, exist_ok=True); ai.cho_xong(m.group(1), K + ten + '/{:02d}.png', 9); print(ten, flush=True)


def khung(t):
    w, h, d = KHUNG[t]; r = ai.mcp('create_image_pro', dict(description=d + ST, width=w, height=h, no_background=True, seed=411, reference_images=[{'url': ai.tai_len('gen_ai/ket_qua/hoa/rong_thuc/p_chom_1_0.png'), 'usage': 'pixel art style, shading, colour palette and flame shapes'}]))
    m = re.search(r'job_id"?\W+([0-9a-f-]{36})', r)
    if not m: print(t, r[:400]); return
    ai.cho_xong(m.group(1), K + t + '_{}.png', 1); print(t, flush=True)


if __name__ == '__main__':
    with ThreadPoolExecutor(14) as ex: list(ex.map(dong if sys.argv[1] == 'dong' else khung, sys.argv[2:]))
