# Cho hiệu ứng chiêu 2-5 và năm người thầy chuyển động. PIXELLAB_KHOA=2 python .../gen_dong.py <nhóm: mot|hai>
import sys, os; sys.path[:0] = ['tools', 'gen_ai/ket_qua/tho/rnu2', 'gen_ai/ket_qua/kim/lam_lai/kiem_nam']
import cuoi_ngua_ai as ai
from giap import job
from gen_thay import TH, R, G
from concurrent.futures import ThreadPoolExecutor
V = R + 'vet/'; DEN = 'den'; _ = ' Flat pure black background everywhere, no smoke, no person, no weapon.'
D = {'moc': (DEN, 'tb2_1_0', 'A glowing golden plum branch grows quickly from its root at the lower left, arching up and over to the lower right, twigs sprouting, then many white-pink blossoms pop open one after another along it.'),
     'canh': (DEN, 'tb1_1_0', 'A thin glowing golden plum branch shoots out of a bright spark at the bottom, bends upwards and to the right, and three big white-pink blossoms pop open one after another.'),
     'no': (DEN, 'tb3_1_0', 'A small white-pink bud of light in the centre opens violently into ONE giant luminous plum blossom, five petals unfolding outward, golden stamens shooting out.'),
     'tan': ('tb3_1_0', DEN, 'The giant luminous plum blossom bursts apart: its five petals break into hundreds of small white-pink petals and golden sparks that fly outward in a storm, grow fewer and fade until everything is pure black.'),
     'song': ('td1_1_0', 'td1_1_0', 'The river of white-gold light flows fast from right to left like a stream, its cloud-like crests rolling and curling continuously. Seamless loop.'),
     'vo': ('td3_1_0', DEN, 'The great wave of light crashes and breaks: golden rays shoot out, silver crests curl over and dissolve into spray and drops of light, until everything is pure black.'),
     'trang': ('tc2_1_0', DEN, 'The huge crescent of golden sword light holds its sharp white leading edge for a moment while layered gold and silver bands stream backwards from it, then it grows thinner and thinner from its tail, breaking into fine golden threads, until everything is pure black.'),
     'vong': ('td2s_1_0', 'td2s_1_0', 'The elliptical ring of white, gold and silver light flows round and round very fast like a river running in a circle, cloud-like crests rolling and curling. Seamless loop.'),
     'an': ('te3s_1_0', DEN, 'The flat golden rings of light on the ground spread outward from the centre like ripples, growing larger, thinner and fainter until everything is pure black.')}
def sang(v): u = lambda f: ai.tai_len(f'{V}{f}.png'); a, b, m = D[v[0]]; d = f'{V}d_{v[0]}_{v[1]}'; os.makedirs(d, exist_ok=True); job('animate_image_pixminimax', dict(description=m + _, first_frame_url=u(a), last_frame_url=u(b), frame_count=20, direction='east', view='side', subject_description='light effect on black background', seed=v[1]), d + '/{:02d}.png', 21)
def thay(v): k, s = v; u = ai.tai_len(f'{R}thay/{k}_1_0.png'); d = f'{G}t{k}/east_{s}'; os.makedirs(d, exist_ok=True); job('animate_image_pixminimax', dict(description=f'From his guard the master {TH[k][1]}, whole body driving the blade, cloth whipping; holds the end pose, then returns to the guard. The greatsword is heavy and rigid, always the same size and shape, always in both hands. Clean sharp poses, snappy strike. No light, no trail, no dust, empty background.', frame_count=20, first_frame_url=u, last_frame_url=u, direction='east', view='low top-down', subject_description='a chibi ' + TH[k][0] + ', holding one huge broad steel greatsword with gold edges', seed=s), d + '/{:02d}.png', 21)
if __name__ == '__main__':
    N = sys.argv[1]
    if N == 'mot': VI = [(sang, (k, s)) for k in ('moc', 'canh', 'no', 'tan', 'song', 'vo', 'trang') for s in (1,)] + [(thay, (k, s)) for k in TH for s in (1, 2)]
    else:
        BO = ' Everything else stays exactly the same: same position, size and colours, flat pure black background #000000. Crisp pixel art.'
        pre = [('edit_image_pro_flash', dict(image_url=ai.tai_len(V + 'td2_1_0.png'), description='Remove the little red-haired warrior and his weapon at the lower right completely; continue the flowing ring of light there so the ring is closed.' + BO, no_background=False, seed=1), V + 'td2s_1_{}.png'),
               ('edit_image_pro_flash', dict(image_url=ai.tai_len(V + 'te3_1_0.png'), description='Remove the giant sword, the vertical pillar and all the small floating rings and shards. Keep only the flat golden light rings on the ground, complete and concentric.' + BO, no_background=False, seed=1), V + 'te3s_1_{}.png')] 
        with ThreadPoolExecutor(6) as ex: list(ex.map(lambda q: job(*q), pre))
        VI = [(sang, ('vong', 1)), (sang, ('an', 1))]
    with ThreadPoolExecutor(17) as ex: list(ex.map(lambda v: v[0](v[1]), VI))
