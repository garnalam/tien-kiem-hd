"""Giáo nam, 5 chiêu làm lại (hướng ngang đã duyệt 25/12): đoạn múa cho hướng xuống (south) và lên (north), nối giữa các thế gốc.
   PIXELLAB_KHOA=2 python tools/chieu_giao_nam_huong.py south,north seed,seed [tên,tên] -> gen_ai/don_moi/kim_giao/moi/<tên>/<hướng>_<seed>/00..20.png (256x224)
   python tools/chieu_giao_nam_huong.py bang hướng tên,tên seed,seed ảnh;  the ảnh"""
import os, sys, re, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageDraw, ImageOps
import chieu_giao_nam_moi as cg
D, G = cg.D, cg.G; W, H = 256, 224; CHAN = {'south': (128, 164), 'north': (128, 192)}; _m = {}
# thế khóa: T thủ, U hạ thấp ngắm, D đâm bay, L đâm chân chạm đất, C dựng thương, A giơ ngang đầu, S/R/Z ba thế lấy đà quét, W quét hết sức, E thương ngang hông, M thu mình, N bật lên, X cắm đầu, G quỳ cắm thương
TH = {'south': dict(T='1/0', U='1/9', D='1/15', L='j3/8', C='2/9', A='5/8', S='j2/4', R='2/5', Z='2/3', W='5/15-', E='2/2', M='4/5', N='4/8', X='4/12', G='4/17'),
      'north': dict(T='1/0', U='1/7', D='1/14', L='1/19', C='2/9', A='5/8', S='1/5', R='2/6', Z='2/5', W='5/4', E='j2/9', M='4/5', N='4/8', X='4/12', G='4/18')}
def the(h, s):
    lat = s[-1] == '-'; n, i = s.rstrip('-').split('/'); p = f'{D}{cg.BO[n]}/sach/{h}/'
    if (h, n) not in _m: a = np.array(Image.open(p + '00.png').convert('RGBA'))[..., 3] > 0; y, x = np.nonzero(a); d = y.max(); q = x[(y > d - 6)]; c = np.median(x[(y > d - 45) & (y < d - 25)]); _m[(h, n)] = (int(c), d + 1)
    cx, day = _m[(h, n)]; a = Image.open(f'{p}{int(i):02d}.png').convert('RGBA'); o = Image.new('RGBA', (W, H)); a, cx = (ImageOps.mirror(a), a.width - 1 - cx) if lat else (a, cx); o.paste(a, (CHAN[h][0] - cx, CHAN[h][1] - day + DOI_.get((h, s), 0))); return o
DOI_ = {('north', '1/7'): -6, ('north', '1/5'): -6, ('north', '4/5'): -4, ('north', '4/18'): -6, ('south', '4/5'): -3}
NHIN = {'south': 'Seen from the front: he faces the viewer and "forward" means towards the viewer, down the picture. ', 'north': 'Seen from behind: his back is to the viewer all the time and "forward" means away from the viewer, up the picture. '}
NOI = {
 'g1': ('T', 'U', 'From his guard he steps wide, lowers the spear and draws one small tight circle with the spear tip in front of him, pressing something aside, then sinks into a crouch aiming the spear forward.'),
 'g2': ('U', 'D', 'From the crouch he explodes forward: rear leg pushes, the whole body stretches, both arms shoot the spear straight forward to full length in one flying thrust, cape streaming back.'),
 'g3': ('D', 'L', 'From the flying thrust his front foot lands, he brakes in a deep front lunge, the spear still stretched out forward.'),
 'g4': ('L', 'T', 'He pulls the spear back out of the lunge, stands up calmly, turns the spear once beside him and returns to his standing guard, cape settling.'),
 'h1': ('T', 'C', 'He swings the spear once around beside his body in a proud flourish, brings it upright and stamps its butt hard on the ground, standing tall like a guard on a wall.'),
 'h2': ('C', 'U', 'From the upright spear he steps forward and lowers the spear like a soldier in a rank, blade pointing forward, both hands on the shaft, knees bending.'),
 'h3': ('U', 'L', 'He steps forward heavily and drives the spear straight forward into a deep front lunge thrust, shouting.'),
 'h4': ('L', 'U', 'He pulls the spear straight back to his hip while his rear foot steps up behind him, ready to thrust again, blade still pointing forward.'),
 'h5': ('U', 'D', 'He draws the spear back a little and then throws his whole body forward into one very long flying thrust, arms stretched out completely.'),
 'q1': ('T', 'S', 'He drops from his guard into a wide low stance and coils his hips: the spear swings down past his legs and out to his side, until the level spear lies across his waist.'),
 'q2': ('S', 'R', 'WIDE LOW SWEEP: his hips whip around, he steps forward and the spear, held with stretched arms, swings around low in front of him in a wide flat half circle just above the ground, all the way to his other side.'),
 'q3': ('R', 'Z', 'REVERSE SWEEP: he steps forward and whips his hips the other way, the spear held with stretched arms swings back at waist height in front of him in a wide flat half circle to the opposite side.'),
 'q4': ('Z', 'A', 'GREAT WINDUP: he rises, arches his back and lifts the spear with both arms level over his head, blade staying on the same side, chest open, cape swinging, ready for one giant swing.'),
 'q5': ('A', 'W', 'GIANT SWEEP: from the spear over his head he leaps forward and swings the spear with his whole body in one huge half circle in front of him to the opposite side, arms fully stretched, landing in a wide deep lunge, shouting.'),
 'q6': ('W', 'T', 'He pulls the spear in from the side, stands up out of the lunge, turns the spear once and returns calmly to his standing guard, cape settling.'),
 'm1': ('T', 'M', 'He sinks into a very low crouch, the spear held slanting across his body, gathering strength for a leap, cape swinging back.'),
 'm2': ('M', 'N', 'From the very low crouch he pushes the spear butt against the ground like a vaulting pole and springs straight up, body stretching along the upright spear, spear blade pointing to the sky.'),
 'm3': ('N', 'X', 'In mid air, holding the upright spear, he throws his legs up and turns over head first, spear turning with him, until he dives steeply down with the blade pointing at the ground, cape streaming above.'),
 'm4': ('X', 'G', 'Diving head first with the spear blade down, his legs swing around under him and he lands in a crouch, driving the spear blade into the ground with both hands.'),
 'm5': ('G', 'T', 'Crouching with the spear blade in the ground, he stands up, pulls the spear out, turns it over beside him so the blade comes up and returns to his standing guard.'),
 'n1': ('T', 'A', 'He lifts the spear with both hands over his head and swings it around in one great horizontal circle above him, stepping into a wide proud stance.'),
 'n2': ('A', 'E', 'The spear above his head sweeps down and around his body in one big circle, legs wide, the level spear ending across his waist.'),
 'n3': ('E', 'L', 'From the spear across his waist his hips whip around and the spear swings around in a half circle into a deep front lunge thrust straight forward, shouting.')}
def ten_f(t, h, s): return f'{G}{t}/{h}_{s}'
def bang(h, T, S, ra, K=range(21)):
    V = Image.new('RGB', (11 * 170, len(T) * len(S) * 2 * 175), (64, 78, 60)); d = ImageDraw.Draw(V); r = 0
    for t in T:
        for s in S:
            for q in range(21):
                f = f'{ten_f(t, h, s)}/{q:02d}.png'; x, y = q % 11 * 170, r * 350 + q // 11 * 175
                if os.path.exists(f): a = Image.open(f).convert('RGBA').crop((43, 30, 213, 205) if h == 'south' else (43, 40, 213, 215)); V.paste(a, (x, y), a)
                d.text((x + 3, y + 2), f'{t}/{s} {q}', fill='yellow')
            r += 1
    V.save(ra)
if __name__ == '__main__':
    if sys.argv[1] == 'bang': bang(sys.argv[2], sys.argv[3].split(','), sys.argv[4].split(','), sys.argv[5]); sys.exit()
    if sys.argv[1] == 'the':
        V = Image.new('RGB', (8 * 220, 4 * 224), (64, 78, 60)); d = ImageDraw.Draw(V)
        for r, h in enumerate(TH):
            for i, (n, s) in enumerate(TH[h].items()): a = the(h, s); X, Y = i % 8 * 220, (r * 2 + i // 8) * 224; b = a.getbbox(); V.paste(a.crop((18, 0, 238, 224)), (X, Y), a.crop((18, 0, 238, 224))); d.text((X + 4, Y + 4), f'{n} {s} {b}', fill='yellow'); d.line((X + 90, Y + CHAN[h][1], X + 130, Y + CHAN[h][1]), fill='red')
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
    def mot(v): h, t, s = v; a, b, m = NOI[t]; d = ten_f(t, h, s); os.makedirs(d, exist_ok=True); job('animate_image_pixminimax', dict(description=(NHIN[h] + m + cg._S)[:1000], frame_count=20, first_frame_url=U[(h, TH[h][a])], last_frame_url=U[(h, TH[h][b])], direction=h, view='low top-down', subject_description=cg.NGUOI, seed=s), d + '/{:02d}.png', 21)
    with ThreadPoolExecutor(18) as ex: list(ex.map(mot, [(h, t, s) for s in S_ for h in HU for t in T]))
