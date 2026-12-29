# hình động phác chiêu 3: quat (quạt tay chém), chuong (chuông rung rồi vỡ), luc (tường lực giằng co). PIXELLAB_KHOA=2 python .../dong.py
import os, sys; sys.path[:0] = ['tools', 'gen_ai/ket_qua/tho/rnu2']
import cuoi_ngua_ai as ai; from giap import job
from concurrent.futures import ThreadPoolExecutor
R = 'gen_ai/ket_qua/tho/rnu3/'
A = {'quat': ('tay_b20_0' if 0 else 'tay_b2_0', 8, 0, 'The giant fan of golden arms comes alive: all arms draw their axes back, then the arms chop outward one after another in a fast rippling wave from left to right, axes flashing white-gold. Arms and axes keep the same size, the glowing center stays in place.', 'a giant fan of many golden arms each holding a bronze axe'),
     'xoe': ('tay_b2_0', 8, 2, 'Reverse unfolding: the giant fan of golden arms closes like a folding hand fan, the arms on the left and right sweep upward together until only one bundle of upright arms with axes remains in the center, then it fades into golden light. Center stays in place.', 'a giant fan of many golden arms each holding a bronze axe'),
     'rung': ('chuong_rong', 8, 1, 'The colossal bronze bell is struck hard from the left: it shudders and rings violently, tilting right then left, its jade green patina flashing with golden light, thin golden sound waves shimmering on its surface, then it settles. Same size and place.', 'a colossal ancient bronze temple bell with jade green patina'),
     'vo': ('chuong_rong', 8, 2, 'The colossal bronze bell glows brighter and brighter along golden cracks, then bursts apart into large clean shards of bronze and jade light flying outward to all sides, which dissolve into golden sparks and vanish completely. Empty at the end. No smoke, no dust.', 'a colossal ancient bronze temple bell with jade green patina'),
     'luc': ('luc3_0', 8, 1, 'The wall of clashing energy surges violently: golden light on the left and crimson light on the right push against each other, the white-hot seam trembles, energy streams shoot upward continuously. Seamless loop, same size and place.', 'a vertical wall of golden and crimson energy clashing')}
def m(k):
    f, n, che, d, su = A[k]; u = ai.tai_len(f'{R}{f}.png'); os.makedirs(R + 'd_' + k, exist_ok=True)
    q = dict(description=d + ' Empty background.', frame_count=n, first_frame_url=u, direction='south', view='low top-down', subject_description=su, seed=1)
    if che == 1: q['last_frame_url'] = u
    job('animate_image_pixminimax', q, R + 'd_' + k + '/{:02d}.png', n + 1)
if __name__ == '__main__':
    with ThreadPoolExecutor(5) as ex: list(ex.map(m, sys.argv[1:] or A))
