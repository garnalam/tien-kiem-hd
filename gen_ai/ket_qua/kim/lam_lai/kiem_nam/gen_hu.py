# Hiệu ứng chiêu 1 bản 3 (hút sáng, bùng sáng), vẽ đúng cỡ dùng (màn 2x). PIXELLAB_KHOA=2 python .../gen_hu.py
import sys; sys.path[:0] = ['tools', 'gen_ai/ket_qua/tho/rnu2']
from giap import job
from concurrent.futures import ThreadPoolExecutor
R = 'gen_ai/ket_qua/kim/lam_lai/kiem_nam/vet/'; _ = ' Crisp detailed high quality pixel art game effect, luminous, strong contrast, transparent background, no character, no weapon, no object, no text.'
H = {'hut': ((224, 160), 'Many long thin curved streaks of gold and silver light spiralling from every side into one small white-hot point in the centre, like light being sucked into a vortex; streaks are thin and faint far away, bright and dense near the centre.'),
     'bung': ((192, 224), 'A violent vertical eruption of light seen from the side: a tall narrow blinding white column with a golden rim rises from the ground, two huge razor-thin crossed diagonal rays of white-gold light cut through it at chest height, hundreds of sharp slim golden slivers and silver sparks fly outward, bright gold flare on the ground at its foot.'),
     'nut': ((256, 48), 'A long thin horizontal crack of molten gold light in the ground seen from a low angle: white-hot centre line, glowing gold edges, small side branches, brighter in the middle, fading at both ends.'),
     'song': ((224, 72), 'A flat elliptical shockwave ring of white and gold light spreading over the ground, seen from a low angle, thin sharp bright rim with short light rays outward, empty in the middle.')}
if __name__ == '__main__':
    with ThreadPoolExecutor(9) as ex: list(ex.map(lambda v: job('create_image_pixen', dict(description=H[v[0]][1] + _, width=H[v[0]][0][0], height=H[v[0]][0][1], no_background=True, seed=v[1]), f'{R}{v[0]}_{v[1]}_' + '{}.png'), [(k, s) for k in H for s in (1, 2, 3)]))
