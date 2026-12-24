"""Chiêu 4 trượng nữ "Đèn Lồng Trăng" (user chọn 19/12 từ truong_nu_chieu4_phac2.png, dặn "đèn lồng to đẹp 1 chút").
Cô múa trượng, đầu trăng móc ra từng chiếc đèn lồng bằng nước treo thành vòng cung trước mặt; độc bắn vào đèn thì đèn lóe sáng nuốt mất;
cuối cùng cô vung trượng thả cả chùm đèn bay vào bầy, nổ sáng. Không tự vẽ: ảnh chính bằng create_image_pro, chuyển động bằng animate_image.
   python tools/den_long.py den [seed,...]      -> gen_ai/ket_qua/thuy/den_long/den_<seed>_0.png
   python tools/den_long.py no [seed,...]       -> no_<seed>_0.png (đèn nổ sáng)
   python tools/den_long.py doc [seed,...]      -> doc_<seed>_0.png (cục độc cóc phun)
   python tools/den_long.py dong ten:anh[:cuoi] ...  (xem vfx_hai_trieu)"""
import os, re, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cuoi_ngua_ai import mcp, cho_xong
K = 'gen_ai/ket_qua/thuy/den_long/'; os.makedirs(K, exist_ok=True)

DEN = ('One large beautiful round oriental paper lantern made entirely of clear glowing seawater, floating in the air: '
       'a full rounded body with elegant curved vertical ribs of flowing water, a deep sapphire to turquoise water skin, '
       'a soft silver full moon glowing inside it and shining through the water, little ripples and glints of moonlight on its surface, '
       'a small elegant cap on top and at the bottom made of white foam, a long graceful tassel of water threads and droplets hanging below. '
       'Magical, serene and gorgeous, rich detailed shading, the lantern fills most of the picture. Pixel art game spell effect, transparent background, nothing else, no stick, no string, no hand.')
DEN2 = ('A big gorgeous floating oriental lantern sculpted from living clear water, shaped like a plump round Mid-Autumn lantern with soft lobes: '
        'its water skin is deep blue in the folds, turquoise in the middle and bright white-cyan at the rim light, water slowly flows down its ribs, '
        'a warm silver moon glow at its heart lights it from inside, a ring of white foam lace at its top and bottom caps, '
        'a long tassel of falling water drops below it, a few sparkling droplets around. Magical and elegant, detailed shading, the lantern fills most of the picture. '
        'Pixel art game spell effect, transparent background, nothing else, no stick, no string, no hand.')
NO = ('A bright burst of silver moonlight and seawater exploding outward from one point: a glowing white-silver flash at the center, '
      'a round shockwave ring of water spray, many shining drops and short streams flying out in every direction, white foam, cyan and deep blue water, '
      'a few tiny sparkles. Pixel art game spell effect, transparent background, nothing else.')
DOC = ('Side view, a glob of thick sickly green toad poison spit flying to the right, bubbly glossy slime with a dark green core and pale yellow-green highlights, '
       'a short dripping trail behind it and a few tiny droplets. Pixel art game effect, transparent background, nothing else.')


def anh(ten, mo, w, h, seed):
    t = mcp('create_image_pro', {'description': mo, 'width': w, 'height': h, 'no_background': True, 'seed': seed})
    j = re.search(r'job_id"?\W+([0-9a-f-]{36})', t)
    if not j: print(ten, seed, t[:300], flush=True); return
    cho_xong(j.group(1), K + f'{ten}_{seed}' + '_{}.png', 1); print(ten, seed, flush=True)


VIEC = {'den': lambda s: anh('den', DEN if s % 2 else DEN2, 112, 144, s),
        'no': lambda s: anh('no', NO, 144, 144, s),
        'doc': lambda s: anh('doc', DOC, 64, 48, s)}

import vfx_hai_trieu as v
v.K = K
v.DONG = {
    'den_song': (8, 'The water lantern stays in exactly the same place, shape and size; it bobs very gently, the moon glow inside it pulses softly, water flows down its ribs, '
                    'the foam caps ripple and the tassel of water drops sways, seamless loop.'),
    'den_nuot': (8, 'The water lantern stays in the same place and size: a ripple spreads over its water skin as if something was swallowed, '
                    'the moon glow inside flares up very bright white, then settles back to the gentle glow of the first frame.'),
    'den_hoa': (8, 'The glowing water lantern swells, its moon glow flares blinding white, then it bursts open, ending exactly as the bright burst of moonlight and water of the last frame.'),
    'no_tan': (10, 'The burst of moonlight and water keeps flying outward: the flash fades, the ring of spray spreads wider and thinner, the drops fall and vanish until nothing remains.'),
    'doc_bay': (8, 'The poison glob keeps flying in place: its slime wobbles and bubbles, the dripping trail flickers behind it, seamless loop.'),
}

# chọn 19/12: đèn a=den_121, b=den_122, c=den_123 (đệm ra 144x144 cho cùng khung với ảnh nổ), nổ = no_131, độc = doc_142
for _k in 'abc':
    v.DONG['song_' + _k] = v.DONG['den_song']; v.DONG['nuot_' + _k] = v.DONG['den_nuot']; v.DONG['hoa_' + _k] = v.DONG['den_hoa']

if __name__ == '__main__':
    c = sys.argv[1]
    if c in VIEC:
        s = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else [121, 122, 123, 124]
        with ThreadPoolExecutor(4) as ex: list(ex.map(VIEC[c], s))
    elif c == 'dong':
        def _d(x):
            p = x.split(':'); v.dong(p[0], p[1], p[2] if len(p) > 2 else None)
        with ThreadPoolExecutor(4) as ex: list(ex.map(_d, sys.argv[2:]))
