# phác chiêu 3 rìu nữ: A Đấu Lực, B Nghìn Tay, C Kim Chung. PIXELLAB_KHOA=2 python .../gen.py <hinh|bai> ; ra: rnu3/*.png, don_moi/tho_riu_nu/kn3/<bài>/east_<seed>/
import os, sys; sys.path[:0] = ['tools', 'gen_ai/ket_qua/tho/rnu2']
import cuoi_ngua_ai as ai, chieu_riu_nu_bai as b
from giap import job
from chieu_riu_nu import G
from concurrent.futures import ThreadPoolExecutor
R = 'gen_ai/ket_qua/tho/rnu3/'
C = ' High quality detailed pixel art, crisp pixels, no ground, no floor, no text, transparent background.'
H = {'tay_a': ((248, 232), 'A colossal radiant goddess of war of polished ivory and gold, upper body only, serene fierce face with closed eyes, tall ornate golden crown, seen from the front; from behind her shoulders spreads a perfect giant FAN of dozens of slender golden arms, layer upon layer like a peacock tail, every hand holding a small curved bronze battle axe; vermilion silk ribbons; body dissolves into golden light at the waist. Majestic, sacred, awe-inspiring.' + C),
     'tay_b': ((248, 232), 'A giant radiant fan of dozens of slender golden arms spreading out in a huge half circle like a peacock tail, layer upon layer, every hand gripping a shining curved bronze battle axe pointing outward, glowing ivory core at the center bottom, vermilion and gold light, empty in the middle, no head, no body. Majestic, sacred, symmetrical, seen from the front.' + C),
     'chuong': ((136, 168), 'A colossal ancient Asian temple bell of dark bronze with luminous turquoise jade green patina, rows of polished golden studs, golden raised cloud and dragon-scale bands, ornate golden loop on top, thick flared golden rim at the bottom, seen straight from the side, symmetrical, imposing, sacred.' + C),
     'luc': ((160, 240), 'A towering vertical wall of clashing energy: on the left side blazing golden amber light, on the right side fierce crimson red light, colliding along one jagged vertical white-hot seam in the center, streams of energy shooting upward, tapered at the top, sparks flying to both sides. Violent, brilliant, epic.' + C)}
NG = 'a small chibi woman warrior with a long red braid holding a big heavy battle axe with a wide steel blade, gold ornament and long wooden shaft in both hands'
NG2 = 'a small chibi woman warrior with a long red braid holding two short bronze and gold one-handed battle axes, one in each hand'
BAI = {'d_luc': (NG, 'She swings the axe hard in one big diagonal chop straight ahead, but the axe STOPS DEAD in mid-air at chest height right in front of her, locked against an invisible enemy blade. She leans her whole body into the shaft, front knee bent, back leg straight, teeth clenched, and PUSHES forward with tremendous strength, feet grinding step by heavy step, braid and ribbons blown backward, axe held steady in front the whole time; then with a fierce shout she breaks through and smashes the axe down and forward in one crushing stroke into a deep lunge; holds; returns to her guard.' + b._S),
       'd_chuong': (NG, 'She fights a big invisible target right in front of her: a wide slanted axe cut from high left to low right, then a slanted cut back from low right to high left, then a rising cut straight up. Then she steps back, lowers the axe behind her hip, twists her waist and winds up like someone about to strike a huge temple bell, holds one breath, and slams the heavy axe head HORIZONTALLY straight forward with her whole body, stopping dead at the impact, body shaking from the recoil; holds; returns to her guard.' + b._S)}
BAI2 = {'d_tay': (NG2, 'Lightning fast two-axe martial art, a storm of short snappy alternating chops straight ahead: right axe chops down, left axe chops down, right axe backhand cut, left axe rising cut, both axes chop in an X, then again right, left, right, left faster and faster, stepping forward, hips and shoulders driving every blow; then she raises both axes high above her head, holds one breath, and smashes both axes down together into a deep low lunge; holds; returns to her guard. Both axes stay rigid, same size and shape, one in each hand, never thrown, never joined. She never spins around. Clean sharp poses, no dust, empty background.')}


def bai(L, f):
    u = ai.tai_len(f)
    def m(v): t, s = v; su, d = L[t]; o = f'{G}kn3/{t}/east_{s}'; os.makedirs(o, exist_ok=True); job('animate_image_pixminimax', dict(description=d[:1000], frame_count=40, first_frame_url=u, last_frame_url=u, direction='east', view='low top-down', subject_description=su, seed=s), o + '/{:02d}.png', 41)
    with ThreadPoolExecutor(4) as ex: list(ex.map(m, [(t, s) for t in L for s in (1, 2)]))


if __name__ == '__main__':
    if sys.argv[1] == 'hinh':
        u = ai.tai_len(b.dau('east')); V = [('create_image_pixen', dict(description=H[k][1][:1000], width=H[k][0][0], height=H[k][0][1], no_background=True, seed=s), f'{R}{k}{s}_' + '{}.png') for k in H for s in (1, 2, 3)]
        V += [('edit_image_pro_flash', dict(image_url=u, description='Replace the single long battle axe with TWO matching short one-handed battle axes, one in each hand, each with a wide curved steel blade and gold inlay on a short wooden handle: front hand holds one axe raised in front of her, back hand holds the other axe low at her side, ready to fight. Exactly the same woman: same face, long red braid, yellow ribbons, clothes, same body size and position. Keep the pixel art style and black outline.', no_background=True, seed=s), f'{R}doi{s}_' + '{}.png') for s in (1, 2, 3)]
        with ThreadPoolExecutor(12) as ex: list(ex.map(lambda v: job(*v), V))
    elif sys.argv[1] == 'bai': bai(BAI, b.dau('east'))
    else: bai(BAI2, R + sys.argv[2])
