"""Kiếm nam, 5 chiêu làm lại (hướng ngang đã duyệt 25/12): đoạn múa cho hướng xuống (south) và lên (north), nối giữa các thế khóa lấy từ dáng gốc.
   PIXELLAB_KHOA=2 python tools/chieu_kiem_nam_huong.py south,north seed,seed [tên,tên] -> gen_ai/don_moi/kim_kiem_nam/moi/<tên>/<hướng>_<seed>/00..20.png (256x224)
   python tools/chieu_kiem_nam_huong.py bang hướng tên,tên seed,seed ảnh;  the ảnh"""
import os, sys, re, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageDraw
G0 = 'gen_ai/don_moi/kim_kiem_nam/'; G = G0 + 'moi/'; W, H = 256, 224; CHAN = {'south': (128, 166), 'north': (128, 200)}
NGUOI = 'a chibi young swordsman with long silver-lavender hair, small gold crown, white and gold armour, gold round shoulder guards, dark cape with gold trim, holding one huge broad steel greatsword with gold edges and a gold crossguard'
_N = ' EXTREME SLOW MOTION, one single continuous movement evenly spread over every frame, no jump, no pause. The colossal greatsword is very heavy: hips and shoulders move first, the blade drags behind. The blade is rigid, sharp, fully visible in every frame, always the same size, always gripped in his hands. No motion blur, no slash arc, no trail, no light, no dust, empty background.'
KN = {1: 'kn1_nhat_thiem', 2: 'kn2_mai_hoa', 3: 'kn3_kiem_khi', 4: 'kn4_ngu_kiem', 5: 'kn5_van_kiem', 'j': 'j3'}
# thế khóa: T thủ, Q kiếm kéo sang bên phải người (thủ thấp), P kiếm sang bên trái, C giơ khỏi đầu, V vác vai, H bổ thấp phía trước, D đâm thẳng, L cưỡi kiếm, K kiếm ngang làm khiên, N trên không giơ kiếm (AI vẽ từ C)
TH = {'south': dict(T='1/0', Q='1/4', P='1/12', C='5/6', V='3/5', H='3/16', D='2/22', L='4/8', K='j/9', N='n0'), 'north': dict(T='1/0', Q='1/5', P='1/13', C='5/9', V='3/4', H='3/15', D='2/18', L='4/10', K='j/10', N='n0')}
DOI_ = {('north', '1/13'): 20}; SN = {'south': 2, 'north': 1}; N0 = {'south': 3, 'north': 3}; _m = {}
def the(h, s):
    if s == 'n0': a = Image.open(f'{G}n0/{h}_{SN[h]}/{N0[h]:02d}.png').convert('RGBA'); b = a.getbbox(); o = Image.new('RGBA', (W, H)); o.paste(a, (0, CHAN[h][1] - b[3])); return o
    n, i = s.split('/'); n = int(n) if n.isdigit() else n; p = f'{G0}{KN[n]}/sach/{h}/'
    if (h, n) not in _m: a = np.array(Image.open(p + '00.png').convert('RGBA'))[..., 3] > 0; y, x = np.nonzero(a); d = y.max(); q = x[y > d - 10]; _m[(h, n)] = ((q.min() + q.max()) // 2, d + 1)
    cx, day = _m[(h, n)]; a = Image.open(f'{p}{int(i):02d}.png').convert('RGBA'); o = Image.new('RGBA', (W, H)); o.paste(a, (int(CHAN[h][0] - cx), int(CHAN[h][1] - day + DOI_.get((h, s), 0)))); return o
NHIN = {'south': 'Seen from the front: he faces the viewer and "forward" means towards the viewer, down the picture. ', 'north': 'Seen from behind: his back is to the viewer all the time and "forward" means away from the viewer, up the picture. '}
NOI = {
 'n0': ('C', None, 'With the greatsword raised above his head he jumps straight up and hangs in mid air, both knees tucked up under him, feet off the ground, cape and long hair flying upwards, the sword still held high above his head.'),
 'a1': ('T', 'Q', 'From his guard he turns his hips and sinks into a very low wide stance while the greatsword swings down and is drawn far out to his side.'),
 'a2': ('Q', 'P', 'He unwinds his whole body with a big step and swings the greatsword in one huge flat horizontal cut all the way across in front of him to his other side, ending in a low lunge.'),
 'a3': ('P', 'Q', 'He turns his hips back and swings the greatsword in a flat backhand cut all the way across in front of him to the other side, sinking into a very low wide stance.'),
 'a4': ('Q', 'C', 'From the very low stance he heaves the greatsword up: the blade scrapes low past his feet, swings up in front of him and rises straight above his head, pulling him up onto his toes.'),
 'a5': ('C', 'H', 'The raised greatsword tips back by its own weight, he bends his knees under it, then heaves it over the top and down in one huge crushing cut to the low front, sinking into a wide lunge.'),
 'a6': ('H', 'V', 'He turns his hips away and drags the greatsword from the low front back past his legs, then lifts it up over his shoulder, body wound up like a spring.'),
 'a7': ('V', 'H', 'He steps forward and heaves the greatsword off his shoulder in one great diagonal cut across his body down to the low front, sinking into a wide lunge.'),
 'a8': ('H', 'Q', 'He rises a little, turning his hips, and drags the greatsword along the ground in a wide low circle until it is drawn far out to his side, sinking into a very low coiled stance.'),
 'a9': ('Q', 'D', 'From the low coiled stance he drives forward, brings the greatsword in from the side past his hip and rams it straight forward in one very long deep lunging thrust, both arms fully stretched.'),
 'a10': ('D', 'Q', 'He pulls the greatsword back out of the thrust, turning his hips, and swings it low around to his side, sinking into a very low wide stance.'),
 'a11': ('P', 'V', 'He pulls the greatsword in from the side past his hips, turns the blade over and lifts it up over his shoulder, standing up straighter.'),
 'a12': ('V', 'D', 'From the shoulder he lowers the greatsword level with his chest, point forward, steps in and thrusts it straight forward with both arms fully stretched.'),
 'a13': ('D', 'C', 'He draws the greatsword back from the thrust and lifts it slowly and majestically straight above his head with both hands, standing tall, cape and hair billowing.'),
 'a14': ('H', 'T', 'He rises from the lunge, breathes out, lifts the greatsword and calmly settles back into his guard.'),
 'a15': ('P', 'T', 'He rises from the low lunge, draws the greatsword in and calmly settles back into his guard.'),
 'a16': ('D', 'T', 'He pulls the greatsword back out of the thrust, stands up and calmly settles back into his guard.'),
 'a17': ('T', 'K', 'He lifts the greatsword and turns its broad flat side forward like a shield in front of his chest, then shoves forward hard with his shoulder behind it, knees bent.'),
 'a18': ('K', 'Q', 'From behind the shield he lets the greatsword swing out and down to his side, sinking into a very low wide stance.'),
 'u0': ('T', 'L', 'He throws the greatsword flat into the air in front of his feet, hops up and lands on the flat of the blade with both feet, balancing on it, cape flying.'),
 'u1': ('L', 'L', 'He rides on the flat of the flying greatsword like a board, knees bent, arms out for balance, leaning gently from side to side, cape and long hair streaming.'),
 'u2': ('L', 'N', 'He stamps on the sword so that it flips up into his hands, and in the same motion he rips it upwards in one tall rising cut, both feet in the air, ending with the sword high above his head.'),
 'u3': ('P', 'N', 'From the low lunge he pulls the greatsword up over his head and leaps high into the air, knees tucked, cape and hair flying.'),
 'u4': ('N', 'H', 'High in the air he arches his back, then swings the greatsword over his head and crashes down with it, landing in a deep crouch with the blade slammed down in front of him.')}
MUA = {'u5': ('N', 'N', 'He fights in mid air, both feet off the ground all the time, knees bent, cape and long hair streaming: from the raised sword he cuts diagonally down across the front to one side, turns his hips and cuts flat all the way across to the other side, cuts flat back again, then sweeps the sword low and rips it back up straight above his head.')}      # 40 khung
def ten_f(t, h, s): return f'{G}{t}/{h}_{s}'
def bang(h, T, S, ra):
    V = Image.new('RGB', (11 * 180, len(T) * len(S) * 2 * 175), (64, 78, 60)); d = ImageDraw.Draw(V); r = 0
    for t in T:
        for s in S:
            for q in range(21):
                q_ = q * 2 if t in MUA else q; f = f'{ten_f(t, h, s)}/{q_:02d}.png'; x, y = q % 11 * 180, r * 350 + q // 11 * 175
                if os.path.exists(f): a = Image.open(f).convert('RGBA').crop((38, 40, 218, 215) if h == 'south' else (38, 49, 218, 224)); V.paste(a, (x, y), a)
                d.text((x + 3, y + 2), f'{t}/{s} {q_}', fill='yellow')
            r += 1
    V.save(ra)
if __name__ == '__main__':
    if sys.argv[1] == 'bang': bang(sys.argv[2], sys.argv[3].split(','), sys.argv[4].split(','), sys.argv[5]); sys.exit()
    if sys.argv[1] == 'the':
        V = Image.new('RGB', (9 * 220, 2 * 224), (64, 78, 60))
        for r, h in enumerate(TH):
            for i, (n, s) in enumerate(list(TH[h].items())[:9]): a = the(h, s).crop((18, 0, 238, 224)); V.paste(a, (i * 220, r * 224), a); d = ImageDraw.Draw(V); d.text((i * 220 + 4, r * 224 + 4), f'{n} {s}', fill='yellow'); d.line((i * 220 + 90, r * 224 + CHAN[h][1], i * 220 + 130, r * 224 + CHAN[h][1]), fill='red')
        V.save(sys.argv[2]); sys.exit()
    import cuoi_ngua_ai as ai
    def job(tool, q, ra, n=1):
        if os.path.exists(ra.format(0)): return
        for _i in range(60):
            t = ai.mcp(tool, q); j = re.search(r'job_id"?\W+([0-9a-f-]{36})', t)
            if j: ai.cho_xong(j.group(1), ra, n); print(ra, flush=True); return
            if 'rate limit' not in t and 'concurrent' not in t: print(ra, t[:300], flush=True); return
            time.sleep(12)
    from concurrent.futures import ThreadPoolExecutor
    B = NOI | MUA; HU = sys.argv[1].split(','); S_ = [int(s) for s in sys.argv[2].split(',')]; T = sys.argv[3].split(',') if len(sys.argv) > 3 else [t for t in B if t != 'n0']; os.makedirs(G + 'the', exist_ok=True); U = {}
    for h in HU:
        for s in {TH[h][v] for t in T for v in B[t][:2] if v}: f = f'{G}the/{h}_{s.replace("/", "_")}.png'; the(h, s).save(f); U[(h, s)] = ai.tai_len(f)
    def mot(v): h, t, s = v; a, b, m = B[t]; d = ten_f(t, h, s); os.makedirs(d, exist_ok=True); n = 40 if t in MUA else 20; job('animate_image_pixminimax', dict(description=(NHIN[h] + m + (_N if t != 'u5' else _N.replace(' EXTREME SLOW MOTION, one single continuous movement evenly spread over every frame, no jump, no pause.', '')))[:1000], frame_count=n, first_frame_url=U[(h, TH[h][a])], direction=h, view='low top-down', subject_description=NGUOI, seed=s) | ({'last_frame_url': U[(h, TH[h][b])]} if b else {}), d + '/{:02d}.png', n + 1)
    with ThreadPoolExecutor(18) as ex: list(ex.map(mot, [(h, t, s) for s in S_ for h in HU for t in T]))
