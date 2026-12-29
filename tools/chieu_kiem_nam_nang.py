"""Kiếm nam chiêu 2 làm lại (user 25/12: "hoạt cảnh chém không mượt và đẹp, không toát ra được uy lực của thanh kiếm to"): nối các thế mốc bằng đoạn chuyển động chậm, đủ khung lấy đà.
   PIXELLAB_KHOA=2 python tools/chieu_kiem_nam_nang.py seed,seed [tên,tên] -> gen_ai/don_moi/kim_kiem_nam/moi/<tên>/east_<seed>/00..20.png"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chieu_kiem_nam_moi import *
_N = ' EXTREME SLOW MOTION, one single continuous movement evenly spread over every frame, many in-between positions of the blade, no jump, no pause. The colossal greatsword is very heavy: his hips and shoulders move first, the blade drags behind, its weight pulls his whole body along. The blade is rigid, sharp and fully visible in every frame, always the same size, always gripped with both hands. No motion blur, no slash arc, no trail, no light, no dust, empty background.'
THU, CAO_, HA, VAI, NGANG, NHAY_, DAP, DAM_ = 'c1/east_3/12.png', 'c3/east_1/19.png', 'c3/east_1/29.png', 'c5/east_2/17.png', 'c1/east_3/29.png', 'm3/east_3/13.png', 'm3/east_3/18.png', 'c2/east_2/28.png'
NOI = {
 'n1': (THU, CAO_, 'From a very low coiled stance with the sword drawn far back behind him he steps forward and heaves the greatsword up: the blade scrapes low past his feet, swings up in front of him and rises to straight above his head, pulling him up onto his toes.'),
 'n2': (CAO_, HA, 'The raised greatsword tips backwards over his shoulder by its own weight, he bends his knees under it, then heaves it over the top and down in one huge diagonal cut to the low front, sinking into a wide lunge.'),
 'n3': (HA, VAI, 'He turns his hips away and drags the greatsword from the low front back along the ground past his legs, then lifts it up behind his rear shoulder, body wound up like a spring.'),
 'n4': (VAI, NGANG, 'He unwinds his whole body with a big step and swings the greatsword from behind his rear shoulder in one flat horizontal cut around to the front, ending in a long low lunge with the blade straight forward.'),
 'n5': (NGANG, NHAY_, 'From the lunge he pulls the greatsword up and back over his head and leaps high into the air, knees bending, the blade hanging far behind his back.'),
 'n6': (NHAY_, DAP, 'High in the air he arches his back, then swings the greatsword over his head and crashes down with it, landing in a deep crouch with the blade slammed down flat in front of him, cape and hair flying up.'),
 'n7': (DAP, THU, 'He rises from the crouch, turning his hips, and pulls the greatsword along the ground from the front to far behind him, sinking into a very low coiled stance with the blade pointing backwards.'),
 'n8': (THU, DAM_, 'From the low coiled stance he drives forward with a giant step, brings the greatsword from behind past his hip and rams it straight forward in one very long deep lunging thrust, whole body stretched behind the blade.')}
if __name__ == '__main__':
    S_ = [int(s) for s in sys.argv[1].split(',')]; T = sys.argv[2].split(',') if len(sys.argv) > 2 else list(NOI); U = {f: ai.tai_len(G + f) for f in {v for t in T for v in NOI[t][:2]}}
    def mot(v): t, s = v; a, b, m = NOI[t]; d = f'{G}{t}/east_{s}'; os.makedirs(d, exist_ok=True); job('animate_image_pixminimax', dict(description=(m + _N)[:1000], frame_count=20, first_frame_url=U[a], last_frame_url=U[b], direction='east', view='low top-down', subject_description=NGUOI, seed=s), d + '/{:02d}.png', 21)
    with ThreadPoolExecutor(12) as ex: list(ex.map(mot, [(t, s) for t in T for s in S_]))
