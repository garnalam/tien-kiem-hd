"""Kiếm nữ Yến Sương, làm lại 5 chiêu (user 25/12 chọn 2A Ngũ Hoàn, 3C Thoái Bộ Liên Trảm): đoạn nối giữa các thế sẵn có (gen_ai/don_moi/kim_kiem/kn*/sach/east) để bài múa liền mạch.
   PIXELLAB_KHOA=2 python tools/chieu_kiem_nu_moi.py seed,seed [tên,tên] -> gen_ai/don_moi/kim_kiem/moi/<tên>/east_<seed>/00..20.png (256x224, đất y=196)
   python tools/chieu_kiem_nu_moi.py bang tên,tên seed,seed ảnh"""
import os, sys, glob; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
G = 'gen_ai/don_moi/kim_kiem/moi/'; D = 'gen_ai/don_moi/kim_kiem/'; W, H = 256, 224
BO = {1: 'kn1_nhat_thiem', 2: 'kn2_mai_hoa', 3: 'kn3_kiem_khi', 4: 'kn4_ngu_kiem', 5: 'kn5_van_kiem'}
def the(s):      # thế gốc 'chiêu/khung' đặt lên khung 256x224, chân chạm y=196
    n, i = map(int, s.split('/')); p = f'{D}{BO[n]}/sach/east/'; b = Image.open(p + '00.png').convert('RGBA').getbbox(); a = Image.open(f'{p}{i:02d}.png').convert('RGBA'); o = Image.new('RGBA', (W, H)); o.paste(a, (104 - b[0], 196 - b[3])); return o
NGUOI = 'a chibi young swordswoman with very long dark violet hair, golden crown with a hanging golden tassel, white and gold armoured dress with a short split skirt, white boots, holding one slim straight silver sword with a golden guard in one hand'
_S = ' SLOW MOTION, one single continuous graceful movement evenly spread over every frame, many in-between positions, no jump, no pause. She is light, quick and precise like a dancer; hips and shoulders lead, arm and blade follow, long hair and tassel flow behind. The slim sword is rigid, straight, fully visible, always the same length, always held by its hilt. No motion blur, no slash arc, no trail, no light, no dust, empty background.'
_K = ' SLOW MOTION, one single continuous graceful movement evenly spread over every frame, no jump, no pause. Her hands are EMPTY, there is no sword anywhere in the picture. She is light and precise like a dancer, long hair and tassel flow behind. No light, no trail, no dust, empty background.'
NOI = {
 'l1': ('2/0', '2/6', 'From her guard she steps wide and sinks into a very low side lunge, one leg stretched forward, while the sword sweeps in a low flat circle from the front around to far behind her.'),
 'l2': ('2/6', '1/9', 'From the very low lunge she shoots forward off the ground like a swallow: body stretching out horizontally in the air, the sword coming from behind past her hip into a long straight flying thrust.'),
 'l3': ('1/9', '2/14', 'Out of the horizontal flying thrust she pulls up, body turning upright in the air, and the sword rises in one tall cut from the front to straight above her head.'),
 'l4': ('2/14', '3/6', 'With the sword straight above her head she leaps, tips forward in the air and cuts steeply from high above down to the low front, hair flying up behind.'),
 'l5': ('3/6', '2/6', 'She drops from the air onto her toes, sinks into a very low side lunge and the sword sweeps low from the front around past her knees to far behind her.'),
 'l6': ('1/9', '1/15', 'She comes out of the horizontal flying thrust, brings one foot down, lands softly on it and glides to a stop leaning forward, sword stretched out in front, hair settling.'),
 'l7': ('3/15', '2/6', 'From the long front lunge she pushes off with her front foot and glides smoothly backwards close to the ground, facing forward, while the sword sweeps in one wide flat circle from the front around to far behind her, sinking into a very low side lunge.'),
 'l8': ('2/6', '2/14', 'From the very low lunge she springs up on her toes, turning her hips, and the sword makes one big rising cut from low behind, past the ground in front, up to straight above her head.'),
 'l9': ('2/14', '2/21', 'With the sword straight above her head she steps forward and cuts down in one clean curve in front of her, arm fully stretched, blade ending low in front.'),
 'l10': ('2/21', '2/9', 'From the low front the sword sweeps flat in a wide backhand cut around her as she turns her back with a quick step, blade ending stretched out behind her.'),
 'l11': ('2/9', '3/15', 'She unwinds: shoulders and hips turn forward, the sword whips flat around from behind into a long front lunge, arm stretched out straight, blade pointing forward.'),
 'l12': ('2/0', '3/9', 'She hops lightly backwards into the air, both knees bent, and as she floats back the sword cuts from the front down and around to low behind her.'),
 'l13': ('3/9', '2/21', 'Floating backwards in the air she swings the sword from low behind up over and down in front of her in one tall cut, landing softly on her toes with the blade low in front.'),
 'l14': ('2/21', '3/4', 'She pushes off and hops backwards into the air, knees bent, lifting the sword from the low front up over her head to behind her shoulder.'),
 'l15': ('3/4', '3/15', 'Floating backwards in the air with the sword behind her shoulder she cuts diagonally down across the front and lands in a long stretched lunge, blade pointing forward.'),
 'l16': ('2/6', '5/15', 'From the very low lunge she dashes forward with one long step and rips the sword upward in one huge diagonal rising cut from low behind to high front, ending on her toes, arm and sword stretched up and forward, hair whipping back.'),
 'l18': ('2/0', '1/4', 'She turns her back to the front and winds up like a thrower, swinging the sword around behind her until it is stretched far back, weight on the rear leg.'),
 'l22': ('5/5', '3/4', 'From standing with the upright sword she bends her knees and leaps high into the air, legs tucking under her, lifting the sword over her shoulder.'),
 'l23': ('3/4', '3/6', 'In mid air with the sword behind her shoulder she tips forward and cuts steeply down to the low front, body leaning into the cut, hair streaming up.'),
 'l24': ('3/6', '3/9', 'In mid air she lands lightly on one toe, bounces up again and turns, the sword sweeping from the low front around to low behind her.'),
 'l25': ('3/9', '3/4', 'In mid air she lands lightly on one toe, bounces up again, knees tucking, and the sword swings from low behind up over her shoulder.'),
 'k1': ('4/8', '4/12', 'She steers something in the air with two stretched fingers: the pointing arm draws one big circle from the front up to above her head while she runs lightly on her toes.'),
 'k2': ('4/12', '4/8', 'With both hands above her head she turns lightly on her toes and sweeps one arm down and forward until two fingers point straight ahead.'),
 'k3': ('4/12', '4/18', 'With both hands above her head she leans back, then pulls one arm down past her chest and reaches forward with an open hand to catch something.')}
def bang(T, S, ra):
    V = Image.new('RGB', (12 * 160, len(T) * len(S) * 2 * 132), (64, 78, 60)); d = ImageDraw.Draw(V); r = 0
    for t in T:
        for s in S:
            for q in range(21):
                f = f'{G}{t}/east_{s}/{q:02d}.png'; x, y = q % 11 * 160, r * 264 + q // 11 * 132
                if os.path.exists(f): a = Image.open(f).convert('RGBA').crop((50, 74, 210, 206)); V.paste(a, (x, y), a)
                d.text((x + 3, y + 2), f'{t}/{s} {q}', fill='yellow')
            r += 1
    V.save(ra)
if __name__ == '__main__':
    if sys.argv[1] == 'bang': bang(sys.argv[2].split(','), sys.argv[3].split(','), sys.argv[4]); sys.exit()
    import cuoi_ngua_ai as ai
    def job(tool, q, ra, n=1):      # như giap.job nhưng chờ khi đủ 20 lượt chạy cùng lúc; đã có ảnh thì bỏ qua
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
    def mot(v): t, s = v; a, b, m = NOI[t]; d = f'{G}{t}/east_{s}'; os.makedirs(d, exist_ok=True); tay = t[0] == 'k'; job('animate_image_pixminimax', dict(description=(m + (_K if tay else _S))[:1000], frame_count=20, first_frame_url=U[a], last_frame_url=U[b], direction='east', view='low top-down', subject_description=NGUOI.split(', holding')[0] + ', empty hands' if tay else NGUOI, seed=s), d + '/{:02d}.png', 21)
    with ThreadPoolExecutor(16) as ex: list(ex.map(mot, [(t, s) for s in S_ for t in T]))
