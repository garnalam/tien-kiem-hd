import sys, os; sys.path[:0] = ['tools', 'gen_ai/ket_qua/tho/rnu2']; t_ = sys.argv; sys.argv = ['x', '', '']
R = 'gen_ai/ket_qua/tho/rnu2/'; src = open(R + 'gen.py', encoding='utf8').read().split('k, ten = sys.argv')[0]; exec(src)
from PIL import Image
V = {'mo': ('cong_3_0', 'The two bronze doors, shut at first, are smashed WIDE OPEN outward by a huge blow from behind, swinging fast toward the right side on their hinges until both doors stand fully open and the dark passage through the arch is visible. The stone frame does not move at all. No dust, empty background.', 'an ancient bronze gate with two doors'),
 'bo': ('quan_cat', 'All the axe warriors in the line together, in perfect unison, chop their big axes from high overhead straight down in front of them to the right, ending in low lunges with axe heads at the ground. They stay in place in the line. No dust, no slash arcs, empty background.', 'a line of ghostly armored axe warriors')}

V5 = dict(V, bo5=('quan5_1_0', V['bo'][1].replace('ghostly ', ''), 'a row of five blue and gold armored axe soldiers')); f, d, su = V5[t_[1]]
for s in (1,): os.makedirs(f'{R}{t_[1]}_{s}', exist_ok=True); job('animate_image_pixminimax', dict(description=d, frame_count=8, first_frame_url=ai.tai_len(f'{R}{f}.png'), direction='east', view='low top-down', subject_description=su, seed=s), f'{R}{t_[1]}_{s}/' + '{:02d}.png', 9)
