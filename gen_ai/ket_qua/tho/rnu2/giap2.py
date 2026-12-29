# sửa theo user 23/12: trâu không có răng nanh; bỏ mũ to, thử không mũ / cài trán sừng mảnh ôm đầu. PIXELLAB_KHOA=2 python .../giap2.py
import sys; sys.path[:0] = ['tools', 'gen_ai/ket_qua/tho/rnu2']
import cuoi_ngua_ai as ai, chieu_riu_nu_bai as b
from giap import job, R, _
from concurrent.futures import ThreadPoolExecutor
AO = ' Heavy yet elegant feminine golden armor: golden buffalo-head shoulder guard with small curved horns, fitted golden breastplate, golden scale skirt, golden gauntlets and greaves, short torn crimson cape behind.'
HO = ' Her head stays exactly the same size as now, her own red hair, high ponytail and yellow ribbon stay fully visible, face visible.'
M = {'k': 'Dress her in armor but NO helmet and nothing on her head.' + HO + AO,
 't': 'NO helmet. She wears a slim delicate golden tiara band that fits tightly around her forehead under the hair, with two slender graceful crescent buffalo horns of polished gold, each about half as tall as her head, growing from the band at her temples close against the hair.' + HO + AO,
 'v': 'NO helmet. A phoenix-crown style golden hair crown fitted snugly around the base of her high ponytail, with two slim elegant curved golden horns hugging the hair and sweeping backward, a small red gem on the forehead.' + HO + AO}
TR = 'The colossal head and neck of a mighty Asian water buffalo spirit made of polished gold, bellowing with its muzzle raised, facing right in profile three-quarter view. Realistic buffalo anatomy: broad flat forehead, long wide muzzle, big round nostrils, large soft ears, herbivore mouth with only a low row of small flat blunt teeth on the lower jaw, absolutely NO fangs, no sharp teeth, no beard, no lion mane. Two enormous long flattened ribbed crescent horns sweeping outward and back. Glowing amber eyes, short hair, thick muscular neck dissolving into golden light at the bottom. Majestic, noble, powerful, high quality detailed pixel art, crisp pixels, rich gold and deep red-brown shading, no body, no ground, transparent background.'
TR2 = TR.replace('bellowing with its muzzle raised', 'mouth firmly closed, snorting two jets of golden steam from its nostrils, head lowered ready to charge').replace('herbivore mouth with only a low row of small flat blunt teeth on the lower jaw, absolutely NO fangs, no sharp teeth,', 'closed mouth, no visible teeth,')


if __name__ == '__main__':
    u = ai.tai_len(b.dau('east')); V = [('edit_image_pro_flash', dict(image_url=u, description=M[k] + _, no_background=True, seed=s), f'{R}g_{k}{s}_' + '{}.png') for k in M for s in (1, 2, 3)]
    V += [('create_image_pixen', dict(description=d, width=248, height=224, no_background=True, seed=s), f'{R}../tr_{k}{s}_' + '{}.png') for k, d in (('a', TR), ('b', TR2)) for s in (1, 2, 3, 4)]
    with ThreadPoolExecutor(17) as ex: list(ex.map(lambda v: job(*v), V))
