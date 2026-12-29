"""Giáo nam Hàn Liệt, làm lại 5 chiêu (bảng phác user duyệt 25/12 "Đạt, làm thật"): đoạn nối giữa các thế sẵn có (gen_ai/don_moi/kim_giao) để bài múa liền mạch.
   PIXELLAB_KHOA=2 python tools/chieu_giao_nam_moi.py seed,seed [tên,tên] -> gen_ai/don_moi/kim_giao/moi/<tên>/east_<seed>/00..20.png (256x224, đất y=196)
   python tools/chieu_giao_nam_moi.py bang tên,tên seed,seed ảnh | the ảnh"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageOps
D = 'gen_ai/don_moi/kim_giao/'; G = D + 'moi/'; W, H = 256, 224; FX, FY = 122, 196
BO = {'1': 'kn1_xuyen_van', '2': 'kn2_thuong_lam', '3': 'kn3_hoi_thuong', '4': 'kn4_thien_truy', '5': 'kn5_kim_long', 'j1': 'j1', 'j2': 'j2', 'j3': 'j3', 'k': 'k'}
def the(s):      # thế gốc 'bộ/khung' (thêm - ở cuối = quay lưng lại) trên khung 256x224, chân chạm y=196, giữa hai bàn chân x=FX
    lat = s[-1] == '-'; n, i = s.rstrip('-').split('/'); p = f'{D}{BO[n]}/sach/east/'; b = Image.open(p + '00.png').convert('RGBA').getbbox(); a = Image.open(f'{p}{int(i):02d}.png').convert('RGBA'); o = Image.new('RGBA', (W, H)); o.paste(a, (FX - 18 - b[0], FY - b[3]))
    return ImageOps.mirror(o).transform((W, H), Image.AFFINE, (1, 0, W - 1 - 2 * FX, 0, 1, 0)) if lat else o
NGUOI = 'a chibi young warrior with short messy black hair, a small golden crown with a tall curved white horsehair plume, silver scale armour robe with golden round shoulder guards, dark navy blue cape, white boots, holding one long brown wooden spear with a big silver leaf-shaped blade and a RED TASSEL under the blade'
_S = ' SLOW MOTION, one single continuous powerful movement evenly spread over every frame, many in-between positions, no jump, no pause. A master of the spear: hips turn first, arms follow, cape and white plume flow behind. The spear is one rigid straight pole, always fully visible, always the same length, one blade only at one end, held by the shaft. Face, armour and short sturdy legs stay exactly as in the first frame. No motion blur, no slash arc, no trail, no light, no dust, empty background.'
NOI = {
 'g1': ('1/0', '1/6', 'From his guard he steps wide, lowers the spear and draws one small tight circle with the spear tip in front of him, pressing something aside, then sinks into a deep wide crouch with the spear level at his hip.'),
 'g2': ('1/6', '1/12', 'From the deep crouch he explodes forward: rear leg pushes, the whole body stretches out long and low, both arms shoot the level spear straight forward to full length in one thrust.'),
 'g3': ('1/12', '5/15', 'From the stretched flying thrust his front foot lands, he brakes in a deep front lunge, shouting, the level spear still stretched out forward.'),
 'g4': ('5/15', '1/0', 'He pulls the spear back out of the long lunge, stands up calmly, turns the spear once along his side and returns to his standing guard, cape settling.'),
 'h1': ('1/0', '2/7', 'He swings the spear once around beside his body in a proud flourish, brings it upright and stamps its butt hard on the ground in front of him, standing tall like a guard on a wall.'),
 'h2': ('2/7', 'k/4', 'From the upright spear he steps forward and lowers the spear to level like a soldier in a rank, blade pointing forward, both hands on the shaft, knees bending.'),
 'h3': ('k/4', '5/15', 'He steps forward heavily and drives the level spear straight forward into a deep front lunge thrust, shouting.'),
 'h4': ('5/15', 'k/4', 'He pulls the level spear straight back to his hip while his rear foot steps up behind him, ready to thrust again, blade still pointing forward.'),
 'h5': ('k/4', '1/14', 'He draws the level spear back a little and then throws his whole body forward into one very long low thrust, arms stretched out completely.'),
 'i1': ('1/0', '5/8-', 'He suddenly turns away from the enemy and runs off to the left, looking back over his shoulder, dragging the spear behind him so its blade points back to the right.'),
 'i2': ('5/8-', '5/8-', 'He runs away to the left with fast steps, legs alternating in a full running cycle, holding the spear across his shoulders with its blade pointing back to the right behind him, cape and plume streaming to the right.'),
 'i3': ('5/8-', 'j3/8', 'While running to the left he plants his foot, whirls around in one instant to face right, the spear whipping around low with its red tassel flying, into a low crouch with the blade stabbing low to the right.'),
 'i4': ('j3/8', '1/14', 'From the low crouch he drives forward with the hips into one very long low thrust to the right, arms stretched out completely.'),
 'i5': ('1/14', '5/23', 'From the very long low thrust he heaves the spear blade upward with both arms as if lifting a heavy enemy on it, rising to his feet, blade ending high in front.'),
 'i6': ('5/23', '1/0', 'He lowers the spear from high in front, draws it back beside his body and returns calmly to his standing guard.'),
 'm1': ('1/0', '4/5', 'He sinks into a very low crouch, one knee deep, the spear held slanting forward, gathering strength for a leap, cape swinging back.'),
 'm2': ('4/5', '4/8', 'From the very low crouch he pushes the spear butt against the ground like a vaulting pole and springs straight up, body rising along the upright spear, knees pulling in, spear blade pointing to the sky.'),
 'm3': ('4/8', '4/12', 'In mid air, holding the upright spear, he throws his legs up and turns over head first, spear turning with him, until he dives steeply down with the blade pointing at the ground, cape streaming above.'),
 'm4': ('4/12', '4/17', 'Diving head first with the spear blade down, his legs swing around under him and he lands on one knee, driving the spear blade into the ground with both hands.'),
 'm5': ('4/17', '1/0', 'Kneeling with the spear blade in the ground, he stands up, pulls the spear out, turns it over beside him so the blade comes up and returns to his standing guard.'),
 'n1': ('1/0', '5/8', 'He lifts the spear with both hands over his head and swings it around in one great horizontal circle above him, stepping into a wide proud stance, the blade ending behind him to the left.'),
 'n2': ('5/8', 'j2/8', 'The spear above his head sweeps down and around his body in one big circle while he turns his chest to the viewer, legs wide, the level spear ending across his waist with the blade to the left.'),
 'n3': ('j2/8', '5/15', 'From the spear across his waist with the blade to the left, his hips whip around to the right and the spear swings around in a half circle into a deep front lunge thrust to the right, shouting.'),
 'q1': ('1/0', 'j2/8', 'He drops from his guard into a wide low stance and coils his hips: the spear blade swings down past his front leg and back to the left side, until the level spear lies across his waist with the blade behind him to the left.'),
 'q2': ('j2/8', 'j3/8', 'WIDE LOW SWEEP to the right: from the blade at the left his hips whip around, the rear foot steps forward and the spear, held at the end of the shaft with stretched arms, swings around low in front of him in a wide flat half circle just above the ground, from left to right, ending in a low crouch with the blade low at the right.'),
 'q3': ('j3/8', 'j2/8', 'REVERSE SWEEP: from the low crouch with the blade at the right he steps forward and whips his hips the other way, the spear held with stretched arms swings back at waist height in front of him in a wide flat half circle from right to left, ending with the level spear across his waist, blade at the left.'),
 'q4': ('j2/8', '5/8', 'GREAT WINDUP: from the spear across his waist with the blade at the left he steps forward, rises, arches his back and lifts the spear with both arms over his head, blade still far back at the left, chest open, cape swinging, ready for one giant swing.'),
 'q5': ('5/8', '5/15', 'GIANT SWEEP: from the spear over his head with the blade far back at the left he leaps forward and swings the spear with his whole body in one huge flat half circle in front of him from left to right, arms fully stretched, landing in a deep front lunge, shouting, the blade far out at the right.'),
 'n4': ('5/15', '1/12', 'From the deep lunge he launches himself forward off the rear leg, body stretching out long and low above the ground, the level spear reaching far forward, cape streaming.')}
def bang(T, S, ra):
    V = Image.new('RGB', (11 * 190, len(T) * len(S) * 2 * 146), (64, 78, 60)); d = ImageDraw.Draw(V); r = 0
    for t in T:
        for s in S:
            for q in range(21):
                f = f'{G}{t}/east_{s}/{q:02d}.png'; x, y = q % 11 * 190, r * 292 + q // 11 * 146
                if os.path.exists(f): a = Image.open(f).convert('RGBA').crop((32, 64, 222, 210)); V.paste(a, (x, y), a)
                d.text((x + 3, y + 2), f'{t}/{s} {q}', fill='yellow')
            r += 1
    V.save(ra)
if __name__ == '__main__':
    if sys.argv[1] == 'bang': bang(sys.argv[2].split(','), sys.argv[3].split(','), sys.argv[4]); sys.exit()
    if sys.argv[1] == 'the':
        T = sorted({v for q in NOI.values() for v in q[:2]}); V = Image.new('RGB', (7 * 256, -(-len(T) // 7) * 224), (64, 78, 60)); d = ImageDraw.Draw(V)
        for i, s in enumerate(T): x, y = i % 7 * 256, i // 7 * 224; a = the(s); V.paste(a, (x, y), a); d.text((x + 4, y + 4), s + str(a.getbbox()), fill='yellow'); d.line((x + FX, y + 190, x + FX, y + 206), fill='red'); d.line((x, y + 196, x + 255, y + 196), fill='gray')
        V.save(sys.argv[2]); sys.exit()
    import cuoi_ngua_ai as ai
    def job(tool, q, ra, n=1):
        import re, time
        if os.path.exists(ra.format(0)): return
        for _i in range(60):
            t = ai.mcp(tool, q); j = re.search(r'job_id"?\W+([0-9a-f-]{36})', t)
            if j: ai.cho_xong(j.group(1), ra, n); print(ra, flush=True); return
            if 'rate limit' not in t and 'concurrent' not in t: print(ra, t[:300], flush=True); return
            time.sleep(12)
    from concurrent.futures import ThreadPoolExecutor
    S_ = [int(s) for s in sys.argv[1].split(',')]; T = sys.argv[2].split(',') if len(sys.argv) > 2 else list(NOI); os.makedirs(G + 'the', exist_ok=True); U = {}
    for s in {v for t in T for v in NOI[t][:2]}: f = G + 'the/' + s.replace('/', '_') + '.png'; the(s).save(f); U[s] = ai.tai_len(f)
    def mot(v): t, s = v; a, b, m = NOI[t]; d = f'{G}{t}/east_{s}'; os.makedirs(d, exist_ok=True); job('animate_image_pixminimax', dict(description=(m + _S)[:1000], frame_count=20, first_frame_url=U[a], last_frame_url=U[b], direction='east', view='low top-down', subject_description=NGUOI, seed=s), d + '/{:02d}.png', 21)
    with ThreadPoolExecutor(18) as ex: list(ex.map(mot, [(t, s) for s in S_ for t in T]))
