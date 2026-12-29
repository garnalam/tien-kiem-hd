# Kim Ngưu Giáp hướng xuống / lên: giáp như g_k2 + đầu trâu nhìn thẳng / nhìn sau. PIXELLAB_KHOA=2 python .../giap3.py
import sys; sys.path[:0] = ['tools', 'gen_ai/ket_qua/tho/rnu2']
import cuoi_ngua_ai as ai, chieu_riu_nu_bai as b
from giap import job, R, _
from giap2 import M
from concurrent.futures import ThreadPoolExecutor
G2 = {'south': ' She is seen from the FRONT, face visible; the golden buffalo-head guard is on one shoulder.', 'north': ' She is seen from BEHIND, back of her head with red hair and braid; the short torn crimson cape hangs down her back, golden buffalo-head guard on one shoulder.'}
T_ = ' Realistic Asian water buffalo anatomy, solid polished gold with rich gold and deep red-brown shading, two enormous long ribbed crescent horns sweeping wide left and right then curving up, large soft ears, no beard, no mane, thick muscular neck dissolving into golden light at the bottom. Majestic, noble, powerful, symmetrical, high quality detailed pixel art, crisp pixels, no body, no ground, transparent background.'
TR = {'south': 'The colossal head and neck of a mighty golden water buffalo spirit seen exactly from the FRONT, facing the viewer, head slightly lowered ready to charge, mouth firmly closed, no visible teeth, stern glowing amber eyes, big round nostrils.' + T_,
      'north': 'The colossal head and neck of a mighty golden water buffalo spirit seen exactly from BEHIND, looking away from the viewer: we see only the back of the skull, the back of the thick neck, the two ears and the two huge horns; no face, no eyes, no muzzle visible.' + T_}
if __name__ == '__main__':
    V = []
    for h in ('south', 'north'): u = ai.tai_len(b.dau(h)); V += [('edit_image_pro_flash', dict(image_url=u, description=M['k'] + G2[h] + _, no_background=True, seed=s), f'{R}h_{h}{s}_' + '{}.png') for s in (1, 2, 3)] + [('create_image_pixen', dict(description=TR[h], width=248, height=224, no_background=True, seed=s), f'{R}../tr_{h}{s}_' + '{}.png') for s in (1, 2, 3, 4)]
    with ThreadPoolExecutor(14) as ex: list(ex.map(lambda v: job(*v), V))
