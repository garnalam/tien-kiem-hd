# Tách riêng ánh sáng của bảng phác đã được khen (a1 hút sáng, a3 bùng sáng) trên nền đen để cộng sáng lên map. PIXELLAB_KHOA=2 python .../gen_sang.py tach
import sys; sys.path[:0] = ['tools', 'gen_ai/ket_qua/tho/rnu2']
import cuoi_ngua_ai as ai
from giap import job
from concurrent.futures import ThreadPoolExecutor
R = 'gen_ai/ket_qua/kim/lam_lai/kiem_nam/'; _ = ' Remove the courtyard, the pavement, the buildings, the lanterns, both people, their shadows and all weapons completely. The whole background becomes flat pure black #000000. Keep ONLY the light effect, complete and symmetrical where the people stood, same position, same size, same colours: white-hot cores, gold, amber and silver. Crisp detailed pixel art.'
T = {'a1': 'Keep only the light being sucked in: many long thin curved streaks of gold and silver light flowing from every side into one white-hot point at the left.' + _,
     'a3': 'Keep only the light eruption: the tall bright column of light, the big crossed diagonal rays, the flying golden slivers, silver sparks and the flare on the ground.' + _}
if __name__ == '__main__' and sys.argv[1:] == ['tach']:
    with ThreadPoolExecutor(6) as ex: list(ex.map(lambda v: job('edit_image_pro_flash', dict(image_url=ai.tai_len(f'{R}{v[0]}_1_0.png'), description=T[v[0]], no_background=False, seed=v[1]), f'{R}vet/t{v[0]}_{v[1]}_' + '{}.png'), [(k, s) for k in T for s in (1, 2, 3)]))
# chuyển động: python .../gen_sang.py dong   |  tách trăng khuyết: python .../gen_sang.py trang
if __name__ == '__main__' and sys.argv[1:] == ['dong']:
    import os; from PIL import Image; Image.new('RGB', (256, 172)).save(R + 'vet/den.png'); den = ai.tai_len(R + 'vet/den.png'); f = {k: ai.tai_len(f'{R}vet/t{k}_1_0.png') for k in ('a1', 'a3')}; os.makedirs(R + 'vet', exist_ok=True)
    N = {'bung': dict(description='An explosion of light on a flat pure black background: the white-gold column and the crossed rays burst at full power, then the rays shoot outward and grow thinner, the column narrows into thin vertical threads, golden slivers fly far outward and fade, until everything is pure black. No smoke.', first_frame_url=f['a3'], last_frame_url=den),
         'hut': dict(description='On a flat pure black background thin curved streaks of gold and silver light flow quickly along their paths from the edges into the white-hot point at the left, continuously sucked in, the point pulses and grows brighter. Smooth continuous flow. No smoke.', first_frame_url=f['a1'], last_frame_url=f['a1'])}
    def mot(v): d = f'{R}vet/d_{v[0]}_{v[1]}'; os.makedirs(d, exist_ok=True); job('animate_image_pixminimax', dict(N[v[0]], frame_count=20, direction='east', view='side', subject_description='light effect on black background', seed=v[1]), d + '/{:02d}.png', 21)
    with ThreadPoolExecutor(4) as ex: list(ex.map(mot, [(k, s) for k in N for s in (1, 2)]))
if __name__ == '__main__' and sys.argv[1:] == ['trang']:
    TT = 'Keep only the ONE huge vertical crescent wave of sword light with its white-hot sharp leading edge, layered gold and silver bands and long curling trailing wisps; no line on the ground.' + _
    with ThreadPoolExecutor(3) as ex: list(ex.map(lambda s: job('edit_image_pro_flash', dict(image_url=ai.tai_len(R + 'c2_1_0.png'), description=TT, no_background=False, seed=s), f'{R}vet/tc2_{s}_' + '{}.png'), (1, 2, 3)))
# hiệu ứng chiêu 2-5 tách khỏi bảng phác: python .../gen_sang.py tach2
T2 = {'b1': ('b1_3_0', 'Keep only the one glowing golden plum branch with its big white-pink blossoms, complete, with bright glowing gold bark.'),
      'b2': ('b2_3_0', 'Keep only the arched golden plum branch with all its white-pink blossoms, complete from the root at the left to the tip at the right, with bright glowing gold bark. Fill in the parts that were hidden.'),
      'b3': ('b3_1_0', 'Keep only the ONE giant luminous plum blossom, all five petals complete, white and pink with glowing golden edges, golden stamens, and the flying petals and golden streaks around it.'),
      'c1': ('c1_3_0', 'Keep only the fan of flying hot orange-gold metal sparks and the small white flash at its source on the ground.'),
      'd1': ('d1_1_0', 'Keep only the winding river of white-gold light with curling cloud-like wave crests, complete, flowing from left to right.'),
      'd2': ('d2_1_0', 'Keep only the big elliptical ring of flowing white, gold and silver light with curling cloud-like wave crests, complete closed ring, empty in the middle.'),
      'd3': ('d3_1_0', 'Keep only the great wave of white-gold light crashing and breaking to the right with curling silver cloud crests, sharp golden rays and spray.'),
      'e3': ('e3_3_0', 'Keep only the ONE colossal glowing golden-white greatsword stuck vertically point down in the ground, complete from pommel to tip, fully inside the picture, and the flat golden light rings on the ground around it.')}
if __name__ == '__main__' and sys.argv[1:] == ['tach2']:
    BO = ' Erase the courtyard, the pavement, the buildings, the lanterns, all people, their shadows and all weapons carried by people completely. The whole background becomes flat pure black #000000. Same position, same size, same colours. Crisp detailed pixel art.'
    with ThreadPoolExecutor(8) as ex: list(ex.map(lambda v: job('edit_image_pro_flash', dict(image_url=ai.tai_len(f'{R}{T2[v[0]][0]}.png'), description=T2[v[0]][1] + BO, no_background=False, seed=v[1]), f'{R}vet/t{v[0]}_{v[1]}_' + '{}.png'), [(k, s) for k in T2 for s in (1, 2)]))
