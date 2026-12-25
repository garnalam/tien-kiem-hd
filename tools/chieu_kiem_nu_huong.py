"""Kiếm nữ, 5 chiêu làm lại (hướng ngang user duyệt 25/12): đoạn nối cho hướng xuống (south) và lên (north), cùng nhịp với tools/chieu_kiem_nu_moi.py.
   PIXELLAB_KHOA=2 python tools/chieu_kiem_nu_huong.py south,north seed,seed [tên,tên] -> gen_ai/don_moi/kim_kiem/moi/<tên>/<hướng>_<seed>/00..20.png (256x224)
   python tools/chieu_kiem_nu_huong.py bang hướng tên,tên seed,seed ảnh"""
import os, sys, re, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageDraw
from chieu_kiem_nu_moi import BO, D, G, NGUOI, _K, _S
W, H = 256, 224; CHAN = {'south': (128, 172), 'north': (128, 200)}      # chỗ chân đứng trên khung
# thế khóa của từng hướng
TH = {'south': dict(thu='2/0', thap='2/3', bay='1/9', gio='2/13', bo='3/7', dap='1/14', lao='3/14', ha='2/20', lung='1/3', lui='3/9', vai='3/4', hat='2/11', dung='5/5', chi='4/10', tay='4/12', bat='4/16'),
      'north': dict(thu='2/0', thap='2/3', bay='1/9', gio='2/13', bo='3/7', dap='1/16', lao='3/14', ha='2/18', lung='2/5', lui='3/8', vai='3/4', hat='5/12', dung='5/5', chi='4/8', tay='4/2', bat='4/14')}
_m = {}
def the(h, s):
    n, i = map(int, s.split('/')); p = f'{D}{BO[n]}/sach/{h}/'
    if (h, n) not in _m: a = np.array(Image.open(p + '00.png').convert('RGBA')); y, x = np.nonzero(a[..., 3] > 0); t = x[y < y.min() + 14]; _m[(h, n)] = ((t.min() + t.max()) // 2, max(y[abs(x - (t.min() + t.max()) / 2) < 14]) + 1)
    cx, day = _m[(h, n)]; a = Image.open(f'{p}{i:02d}.png').convert('RGBA'); o = Image.new('RGBA', (W, H)); o.paste(a, (int(CHAN[h][0] - cx), int(CHAN[h][1] - day))); return o
NHIN = {'south': 'Seen from the front: she faces the viewer and "forward" means towards the viewer, down the picture. ', 'north': 'Seen from behind: her back is to the viewer all the time and "forward" means away from the viewer, up the picture. '}
NOI = {
 'l1': ('thu', 'thap', 'From her guard she steps wide and sinks into a very low side lunge while the sword sweeps in a low flat circle around her and stops stretched out to the side.'),
 'l2': ('thap', 'bay', 'From the very low lunge she shoots forward off the ground like a swallow, body stretching out in the air, the sword coming past her hip into a long straight flying thrust forward.'),
 'l3': ('bay', 'gio', 'Out of the flying thrust she pulls up, body turning upright, and the sword rises in one tall cut from the front to straight above her head.'),
 'l5': ('bo', 'thap', 'She drops from the air onto her toes, sinks into a very low side lunge and the sword sweeps low around past her knees and stops stretched out to the side.'),
 'l6': ('bay', 'dap', 'She comes out of the flying thrust, brings one foot down, lands softly on it and glides to a stop, sword lowered, hair settling.'),
 'l7': ('lao', 'thap', 'She pushes off and glides smoothly backwards close to the ground, still looking forward, while the sword sweeps in one wide flat circle in front of her, sinking into a very low side lunge.'),
 'l8': ('thap', 'gio', 'From the very low lunge she springs up on her toes, turning her hips, and the sword makes one big rising cut from low at her side, across the front, up to straight above her head.'),
 'l9': ('gio', 'ha', 'With the sword straight above her head she steps forward and cuts straight down in one clean curve in front of her, arm fully stretched, blade ending low.'),
 'l10': ('ha', 'lung', 'From the low front the sword sweeps flat in a wide backhand cut around her as her whole body twists around with a quick dancing step, blade ending stretched out to the side.'),
 'l11': ('lung', 'lao', 'She unwinds: shoulders and hips turn back, the sword whips flat all the way around in front of her into a wide stance, arm stretched out straight.'),
 'l12': ('thu', 'lui', 'She hops lightly backwards into the air, both knees bent, and as she floats back the sword cuts across the front and down.'),
 'l13': ('lui', 'ha', 'Floating backwards she swings the sword up over her head and down in front of her in one tall cut, landing softly on her toes with the blade low.'),
 'l14': ('ha', 'vai', 'She pushes off and hops backwards into the air, knees bent, lifting the sword from low up over her shoulder.'),
 'l15': ('vai', 'lao', 'Floating backwards in the air with the sword raised she cuts diagonally down across the front and lands in a wide stance, arm stretched out.'),
 'l16': ('thap', 'hat', 'From the very low lunge she dashes forward with one long step and rips the sword upward in one huge diagonal rising cut, ending on her toes, arm and sword stretched up high, hair whipping.'),
 'l18': ('thu', 'lung', 'She twists her whole body around and winds up like a thrower, swinging the sword around until it is stretched far out to the side.'),
 'l22': ('dung', 'vai', 'From standing with the upright sword she bends her knees and leaps high into the air, legs tucking under her, lifting the sword to her shoulder.'),
 'l23': ('vai', 'bo', 'In mid air with the sword raised she tips forward and cuts steeply down across the front, body leaning into the cut, hair streaming up.'),
 'l24': ('bo', 'lui', 'In mid air she lands lightly on one toe, bounces up again, the sword sweeping low past her legs to her side.'),
 'l25': ('lui', 'vai', 'In mid air she lands lightly on one toe, bounces up again, knees tucking, and the sword swings up over her shoulder.'),
 'k1': ('chi', 'tay', 'She steers something in the air with stretched fingers: her pointing arms draw one big circle while she runs lightly on her toes.'),
 'k2': ('tay', 'chi', 'She turns lightly on her toes and sweeps her arms around until her fingers point straight ahead.'),
 'k3': ('tay', 'bat', 'She leans back, then pulls one arm past her chest and reaches out to the side with an open hand to catch something.')}
def bang(h, T, S, ra, ten='{t}/{h}_{s}'):
    V = Image.new('RGB', (11 * 170, len(T) * len(S) * 2 * 160), (64, 78, 60)); d = ImageDraw.Draw(V); r = 0
    for t in T:
        for s in S:
            for q in range(21):
                f = f'{G}{ten.format(t=t, h=h, s=s)}/{q:02d}.png'; x, y = q % 11 * 170, r * 320 + q // 11 * 160
                if os.path.exists(f): a = Image.open(f).convert('RGBA').crop((43, 50, 213, 210) if h == 'south' else (43, 64, 213, 224)); V.paste(a, (x, y), a)
                d.text((x + 3, y + 2), f'{t}/{s} {q}', fill='yellow')
            r += 1
    V.save(ra)
if __name__ == '__main__':
    if sys.argv[1] == 'bang': bang(sys.argv[2], sys.argv[3].split(','), sys.argv[4].split(','), sys.argv[5]); sys.exit()
    if sys.argv[1] == 'the':
        V = Image.new('RGB', (16 * 200, 2 * 224), (64, 78, 60))
        for r, h in enumerate(TH):
            for i, (n, s) in enumerate(TH[h].items()): a = the(h, s).crop((28, 0, 228, 224)); V.paste(a, (i * 200, r * 224), a); ImageDraw.Draw(V).text((i * 200 + 4, r * 224 + 4), f'{n} {s}', fill='yellow'); ImageDraw.Draw(V).line((i * 200, r * 224 + CHAN[h][1], i * 200 + 30, r * 224 + CHAN[h][1]), fill='red')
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
    HU = sys.argv[1].split(','); S_ = [int(s) for s in sys.argv[2].split(',')]; T = sys.argv[3].split(',') if len(sys.argv) > 3 else list(NOI); os.makedirs(G + 'the', exist_ok=True); U = {}
    for h in HU:
        for s in {TH[h][v] for t in T for v in NOI[t][:2]}: f = f'{G}the/{h}_{s.replace("/", "_")}.png'; the(h, s).save(f); U[(h, s)] = ai.tai_len(f)
    def mot(v): h, t, s = v; a, b, m = NOI[t]; d = f'{G}{t}/{h}_{s}'; os.makedirs(d, exist_ok=True); tay = t[0] == 'k'; job('animate_image_pixminimax', dict(description=(NHIN[h] + m + (_K if tay else _S))[:1000], frame_count=20, first_frame_url=U[(h, TH[h][a])], last_frame_url=U[(h, TH[h][b])], direction=h, view='low top-down', subject_description=NGUOI.split(', holding')[0] + ', empty hands' if tay else NGUOI, seed=s), d + '/{:02d}.png', 21)
    with ThreadPoolExecutor(16) as ex: list(ex.map(mot, [(h, t, s) for s in S_ for h in HU for t in T]))
