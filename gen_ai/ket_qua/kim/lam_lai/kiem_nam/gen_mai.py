# Cây mai và hoa mai rõ nét cho chiêu 2 (user 25/12: "hoa với hiệu ứng cây cối rõ ràng tí"). PIXELLAB_KHOA=2 python .../gen_mai.py <cay>
import sys; sys.path[:0] = ['tools', 'gen_ai/ket_qua/tho/rnu2']
from giap import job
from concurrent.futures import ThreadPoolExecutor
R = 'gen_ai/ket_qua/kim/lam_lai/kiem_nam/mai/'; _ = ' Crisp clean high quality pixel art, dark outline, clearly readable shapes, strong contrast, few well separated details, no noise, no glow haze, transparent background, no ground, no person, no text.'
CAY = 'ONE majestic old plum blossom tree seen from the side: thick twisted dark brown trunk rooted at the lower left with shining gold edges on the bark, the trunk leans and arches in one powerful curve up and over to the right, a few strong bare branches clearly separated with empty space between them, and '
H = {'cay': ((256, 192), CAY + 'about twenty large round five-petalled plum blossoms, each petal clearly visible, white petals with pink hearts and golden stamens, plus a few pink buds.'),
     'hoa': ((160, 160), 'ONE giant plum blossom seen exactly from the front: five wide round overlapping petals, each petal clearly outlined with a thin gold edge, white at the rim shading into rich rose pink at the heart, a crown of long golden stamens with bright round golden tips in the centre. Majestic, luminous, symmetrical.')}
if __name__ == '__main__' and len(sys.argv) == 1:
    V = [('create_image_pro', k, s) for k in H for s in (1, 2, 3)] + [('create_image_pro_flash', k, s) for k in H for s in (1, 2)]
    with ThreadPoolExecutor(6) as ex: list(ex.map(lambda v: job(v[0], dict(description=H[v[1]][1] + _, width=H[v[1]][0][0], height=H[v[1]][0][1], no_background=True, seed=v[2]), f'{R}{v[1]}_{"pro" if v[0][-1] == "o" else "pf"}{v[2]}_' + '{}.png', 4 if v[0][-1] == 'o' and v[1] == 'hoa' else 1), V))
# bước 2: cây chừa lề, cây trụi, nụ, cánh rời. python .../gen_mai.py hai
if __name__ == '__main__' and sys.argv[1:] == ['hai']:
    import cuoi_ngua_ai as ai
    u = lambda f: ai.tai_len(f'{R}{f}.png'); K = ' Keep the same pixel art style, colours, size and position. Transparent background.'
    V = [('create_image_pro', dict(description=CAY.replace('seen from the side', 'seen from the side, the WHOLE tree fits inside the picture with an empty margin on every side, no branch touches the picture edge') + 'about twenty large round five-petalled plum blossoms, each petal clearly visible, white petals with pink hearts and golden stamens, plus a few pink buds.' + _, width=256, height=192, no_background=True, seed=s, reference_images=[{'url': u('cay_pf1_0'), 'usage': 'composition: the whole tree inside the picture with margins'}]), f'{R}cay_le{s}_' + '{}.png') for s in (1, 2, 3)]
    V += [('edit_image_pro_flash', dict(image_url=u('hoa_pf1_0'), description='Replace the giant open blossom by ONE small closed round pink plum bud with a thin gold edge, about 28 pixels wide, exactly in the centre of the picture; everything else empty.' + K, no_background=True, seed=s), f'{R}nu_{s}_' + '{}.png') for s in (1, 2)]
    V += [('edit_image_pro_flash', dict(image_url=u('hoa_pf1_0'), description='The giant blossom has burst: no flower any more, only about thirty separate single petals (white with pink base, thin gold edge) and small golden stamen tips scattered evenly all over the whole picture, clearly separated, the centre almost empty.' + K, no_background=True, seed=s), f'{R}vo_{s}_' + '{}.png') for s in (1, 2)]
    V += [('create_image_pro', dict(description='ONE single plum blossom petal floating in the air, small rounded heart-like petal, white rim shading to pink base, thin darker pink outline, seen from a random angle, curled. Crisp clean pixel art, transparent background.', width=16, height=16, no_background=True, seed=1), R + 'canh_{}.png')]
    with ThreadPoolExecutor(9) as ex: list(ex.map(lambda v: job(*v, 64 if 'canh' in v[2] else 1), V))
# bước 3: cho chuyển động. python .../gen_mai.py dong
if __name__ == '__main__' and sys.argv[1:] == ['dong']:
    import cuoi_ngua_ai as ai, os
    from PIL import Image
    u = lambda f: ai.tai_len(f'{R}{f}.png')
    job('edit_image_pro_flash', dict(image_url=u('cay_le3_0'), description='Remove every blossom and every bud completely. Keep only the same bare tree: trunk, roots, all branches and twigs exactly as they are, same position, size, colours and gold edges. Transparent background.', no_background=True, seed=1), R + 'troi_{}.png')
    a = Image.open(R + 'troi_0.png').convert('RGBA'); g = Image.new('RGBA', a.size); g.paste(a.crop((0, 158, 256, 192)), (0, 158)); g.save(R + 'goc.png')
    _S = ' Crisp clean pixel art with dark outlines. No light haze, no smoke.'
    N = {'moc': ('goc', 'troi_0', 'The plum tree grows very fast out of its roots: the thick trunk shoots up from the root stump, bends over to the right in one powerful curve, and the branches and twigs stretch out from it until the whole bare tree stands.', 'the roots of a plum tree'),
         'no': ('troi_0', 'cay_le3_0', 'Round pink buds pop out on the bare twigs, then the blossoms open one after another from the left side to the right side, each one snapping open with five white petals, until the whole tree is in full bloom. The trunk and branches do not move.', 'a bare plum tree'),
         'rung': ('cay_le3_0', 'troi_0', 'A violent gust from the left hits the plum tree: branches bend to the right, all blossoms are torn off and their white-pink petals stream away to the right, until the tree is bare.', 'a plum tree in full bloom'),
         'bong': ('nu_2_0', 'hoa_pf1_0', 'The closed bud swells and bursts open: five huge petals unfold outward one after another into ONE giant plum blossom that fills the picture, golden stamens spring out last.', 'a closed plum blossom bud'),
         'tan': ('hoa_pf1_0', 'vo_1_0', 'The giant plum blossom trembles, then its five petals tear loose and shatter into many separate single petals that fly outward spinning in every direction, golden stamen tips scattering between them.', 'a giant plum blossom')}
    def dg(v):
        k, s = v; f, l, m, sub = N[k]; d = f'{R}{k}_{s}'; os.makedirs(d, exist_ok=True); job('animate_image_pixminimax', dict(description=m + _S, first_frame_url=u(f), last_frame_url=u(l), frame_count=20 if k != 'bong' else 16, direction='east' if k in ('moc', 'no', 'rung') else 'south', view='side', subject_description=sub, seed=s), d + '/{:02d}.png', 21 if k != 'bong' else 17)
    with ThreadPoolExecutor(10) as ex: list(ex.map(dg, [(k, s) for k in N for s in (1, 2)]))
