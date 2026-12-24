"""Rìu nữ chiêu 3 "Lên Mây", dáng người hướng xuống / lên (user duyệt bản phác hướng ngang 24/12). Hướng ngang: gen_ai/ket_qua/tho/rnu8/nguoi.py.
   PIXELLAB_KHOA=2 python tools/chieu_riu_nu_may.py [tên:hướng:seed ..]   -> gen_ai/don_moi/tho_riu_nu/kn3/<tên>/<hướng>_<seed>/00..40.png (256x256; cô: chân x=128, đất y=184 xuống / 216 lên; đối thủ: x=128, y=208)"""
import os, sys; sys.path[:0] = ['tools', 'gen_ai/ket_qua/tho/rnu2']
import cuoi_ngua_ai as ai, chieu_riu_nu_bai as b
from giap import job
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
F = {'south': 'toward the viewer, downward in the picture', 'north': 'away from the viewer, upward in the picture, back view'}
SU = 'a small chibi woman warrior with a long dark red braid, white blouse, brown and gold skirt, holding a big heavy battle axe with a wide steel blade, gold ornament and long wooden shaft in both hands'
SD = 'a small chibi male warrior with wild dark red hair and red armor holding a long curved glaive'
_M = ' Smooth motion, every pose flows continuously into the next, no pauses, no sudden jumps. The weapon is rigid and always the same size and shape, both hands stay on the shaft. Always faces {f}, stays in the middle of the picture, never spins around. No motion trails, no slash effects, no dust, empty background.'
B = {'m_chay': (0, 1, 24, 'She runs {f} with quick light steps, dragging the heavy axe low behind her hip in both hands, body leaning into the run, braid and skirt flying behind; continuous run cycle.'),
     'm_leo': (0, 1, 40, 'Airborne duel, she floats in the air the whole time with bent knees, braid and skirt blowing: she draws the axe low beside her hip, sweeps it up in one long rising cut {f} until it stands high above her head, turns the blade over and cuts down across in front of her, gathers it low again and sweeps up into a second even taller rising cut, axe high above her, then settles back to her guard.'),
     'm_leo3': (0, 1, 40, 'Pure back view the whole time, we only ever see her back, her braid and the back of her head. Airborne duel, she floats with bent knees: she lowers the axe head to her right side beside her hip, then rips it straight up along her right side in one tall rising cut until the axe stands high above her head, holds it there, chops it down in front of her {f}, brings the axe head out low to her right side again, and rips it up along her right side a second time until it stands high above her head, then settles back to her guard. The axe never passes to her left and never swings across her back.'),
     'm_chot': (0, 1, 40, 'Final blow: floating in the air she slowly lifts the heavy axe back and high above her head, body arched like a bow, holds one breath, then brings it down in one huge overhead chop straight ahead {f}, folding her whole body behind it, sinks into a deep low kneeling stance with the axe head on the ground ahead, then rises calmly to her guard.'),
     'd_do': (1, 1, 40, 'Airborne duel, he floats in the air with bent knees, hair and coat blowing, always facing {f}: raises the glaive to block a blow with the shaft held high, is pushed back a little, recovers and swings the glaive in a wide cut ahead, draws it back, blocks again with the shaft held high, leans back from the force, then returns to his guard.'),
     'd_roi': (1, 0, 40, 'He faces {f} and is struck hard from above: his body folds, he falls backwards through the air on his back, arms and coat trailing, the glaive slips from his hand, he hits the ground on his back, bounces once softly and lies still on the ground beside his glaive until the end.')}
CHAN = {'south': 184, 'north': 216}


_co = {}
def dau(dt, h):
    if (dt, h) in _co: return _co[(dt, h)]
    a = Image.open(f'gen_ai/don_moi/hoa_dai_dao/goc_{h}.png' if dt else b.dau(h)).convert('RGBA'); w = Image.new('RGBA', (256, 256))
    w.paste(a, (128 - 56, 208 - a.getbbox()[3]) if dt else (128 - 96, CHAN[h] - (136 if h == 'south' else 160))); f = f'gen_ai/ket_qua/tho/rnu8/nen_{"d" if dt else "m"}_{h}.png'; w.save(f); _co[(dt, h)] = f; return f
def mot(v):
    t, h, s = v; dt, lap, n, d = B[t]; u = ai.tai_len(dau(dt, h)); o = f'gen_ai/don_moi/tho_riu_nu/kn3/{t}/{h}_{s}'; os.makedirs(o, exist_ok=True)
    q = dict(description=(d + _M).replace('{f}', F[h])[:1000], frame_count=n, first_frame_url=u, direction=h, view='low top-down', subject_description=SD if dt else SU, seed=int(s)); q.update(dict(last_frame_url=u) if lap and t != 'm_chay' else {}); job('animate_image_pixminimax', q, o + '/{:02d}.png', n + 1)


if __name__ == '__main__':
    V = [x.split(':') for x in sys.argv[1:]] or [(t, h, s) for t in B for h in F for s in (1, 2)]
    for t, h, _s in V: dau(B[t][0], h)      # làm sẵn ảnh đầu, tránh nhiều luồng ghi cùng tệp
    with ThreadPoolExecutor(18) as ex: list(ex.map(mot, V))
