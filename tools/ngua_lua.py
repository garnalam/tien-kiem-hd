"""Ngựa lửa của Chu Dã (hỏa đại đao nam, chiêu 5 Thiết Kỵ Lửa). Khung 240x240, chân ngựa ở y=200, giữa x=120.
   python tools/ngua_lua.py goc        -> sửa dáng cưỡi ngựa có sẵn thành ngựa lửa + đao cầm tay, 3 hướng (gen_ai/don_moi/hoa_dai_dao/ngua/goc/)
"""
import os, re, subprocess, sys; import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cuoi_ngua_ai as ai
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
R = 'gen_ai/don_moi/hoa_dai_dao/ngua/'; O = 240; U = r'[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}'
NGUA = 'a majestic blazing fire war horse: powerful deep crimson and orange body with glowing golden highlights, its mane and tail are long streaming golden-white flames, small flames around its four hooves, dark simple saddle with gold trim, noble beautiful horse head'
DAO = 'one huge guandao: long dark red pole, gold dragon collar with red tassel, big broad curved plain silver blade with a chipped back edge'


def viec(ten, q):      # gọi PixelLab, chờ tới khi nhận việc
    import time
    for _ in range(60):
        t = ai.mcp(ten, q); m = re.search(r'job_id"?\W+(' + U + ')', t)
        if m: return m.group(1)
        if 'validation' in t.lower(): raise SystemExit(t[:600])
        print(t[:160], flush=True); time.sleep(20)


def khung(a):      # ô 160x176 của bộ cưỡi ngựa -> khung 240, chân dưới cùng ở y=200
    a = a.convert('RGBA'); t = Image.new('RGBA', (O, O)); t.paste(a, (40, 200 - a.getbbox()[3]), a); return t


def goc():
    os.makedirs(R + 'goc', exist_ok=True)
    TAY = {'east': 'He holds it upright in his right hand beside his body, butt end low beside the horse belly, blade high above his head, completely inside the picture.',
           'south': 'He holds it upright in his right hand (on the left side of the picture), butt end low beside the horse, blade high beside and above his head, completely inside the picture, never in front of his face.',
           'north': 'Seen from behind: he holds it upright in his right hand (on the right side of the picture), butt end low beside the horse, blade high beside and above his head, completely inside the picture.'}
    def mot(v):
        h, s = v; p = f'{R}goc/vao_{h}.png'
        khung(Image.open(f'gen_ai/cuoi_ngua/ai/hoa_dai_dao/dung_{h}_0.png' if not os.path.exists(f'gen_ai/cuoi_ngua/ghep_kvk/hoa_dai_dao_{h}.png') else f'gen_ai/cuoi_ngua/ghep_kvk/hoa_dai_dao_{h}.png')).save(p)
        j = viec('edit_image', dict(image_urls=[ai.tai_len(p)], description=f'Change the brown horse into {NGUA}. Remove reins and harness straps. The weapon is no longer on his back: now the rider holds {DAO} in his hand. {TAY[h]} Keep the same rider face, hair, armour and body size, same horse size, same viewing direction, same position, same pixel size. No ground, no background.', seed=s, no_background=True))
        ai.cho_xong(j, f'{R}goc/{h}_{s}_' + '{}.png', 1); print(h, s, flush=True)
    with ThreadPoolExecutor(6) as ex: list(ex.map(mot, [(h, s) for h in ('east', 'south', 'north') for s in (1, 2)]))


H8 = ('east', 'south-east', 'south', 'south-west', 'west', 'north-west', 'north', 'north-east')
GIU = ' Same young rider, same face, dark red ponytail, red headband, cream fur collar, dark red and gold armour, dark red cape with flame hem, same body size. Same fire horse with golden-white flame mane and tail, same size, same viewing direction. Exactly one guandao, same length, same broad grey blade with the golden lightning crack engraved on it, same gold dragon collar and red tassel, completely inside the picture. No ground, no background, no slash effects.'
GIU_N = ' Same horse, same size, same viewing direction, same flame mane and tail, same dark saddle. No person, no weapon, no ground, no background.'
DANG = {
    'khong': 'The rider and his guandao are completely gone. Only the fire horse with its empty saddle remains, standing in the same pose.',
    'khongP': 'The rider and his guandao are completely gone. Only the fire horse with its empty saddle remains, in full gallop: body low and stretched, front legs reaching far forward, hind legs stretched back, mane and tail streaming behind.',
    'cuoiN': 'Full gallop, just landed in the saddle: the horse in full gallop, body low and stretched, front legs reaching far forward, hind legs stretched back, mane and tail streaming. The rider sits firmly, one hand on the mane, the other arm lifting the guandao up beside him, the pole slanted, the big blade high in the air. Confident fierce face.',
    'phiN': 'Full gallop, winding up: the horse in full gallop, body stretched, front legs reaching far forward, hind legs stretched back, mane and tail streaming. The rider leans forward, holds the guandao with both hands pulled back beside him, the pole slanted, the big blade low behind near the horse tail, ready to swing. Fierce face.',
    'quetN': 'End of a huge sweep from the saddle in full gallop: the horse in full gallop, body stretched. The rider leans far forward out of the saddle, both arms stretched, the guandao swung forward: the pole slanted down and forward past the horse neck, the big blade in front of the horse, low, in the direction he rides. Shouting fierce face.',
    'xoayN': 'Full gallop, spinning the guandao overhead: the horse in full gallop, body stretched, mane and tail streaming. The rider stands up in the stirrups, both arms raised straight up, holding the guandao perfectly horizontal above his head like a helicopter rotor, the big blade pointing forward over the horse head, the butt end pointing back. Proud fierce face.',
    'xoaySN': 'Full gallop, spinning the guandao overhead: the horse in full gallop, body stretched, mane and tail streaming. The rider stands up in the stirrups, both arms raised straight up, holding the guandao perfectly horizontal above his head like a helicopter rotor, the big blade pointing backward over the horse tail, the butt end pointing forward. Proud fierce face.',
    'chomN': 'War horse rearing up extremely high like a heroic statue: the horse stands almost vertically on its two hind legs, its chest and belly lifted, both front legs kicking high in the air, its head far higher than before, tail touching the ground. The rider stays in the saddle leaning forward, one arm raised, the guandao lifted above his head with the big blade up.',
    'giamN': 'Stomp: the horse has just slammed both front hooves down, front legs planted wide and bent, chest and head low, hindquarters higher, mane whipping upward. The rider has swung the guandao straight down in front: both arms stretched, the pole slanted forward and down, the big blade near the ground in front of the horse. Fierce face.',
}


def tai(i, d):
    import time
    os.makedirs(d, exist_ok=True)
    for _ in range(100):
        t = ai.mcp('get_character', dict(character_id=i, include_preview=False)); u = {h: re.search(r'\b' + h + r': (https://\S+)', t) for h in H8}
        if all(u.values()): break
        time.sleep(12)
    else: raise SystemExit(t[:800])
    for h, m in u.items(): subprocess.run(['curl', '-s', '-L', m.group(1), '-o', f'{d}/{h}.png'])


def nhan():      # nhập thành nhân vật 8 hướng
    from PIL import ImageOps
    ImageOps.mirror(Image.open(R + 'goc/east_v_0.png')).save(R + 'goc/west_v_0.png'); u = {h: ai.tai_len(f'{R}goc/{h}_v_0.png') for h in ('south', 'east', 'north', 'west')}
    t = ai.mcp('create_character', dict(mode='v3', name='hoa dai dao nam ngua lua', description='young warrior with dark red ponytail riding a blazing fire horse, holding a huge guandao upright in his right hand', reference_image_url=u['south'], direction_images={h: u[h] for h in ('east', 'west', 'north')}, template='horse'))
    m = re.search(U, t); print(t[:300]); open(R + 'id.txt', 'w').write(m.group(0)); tai(m.group(0), R + 'dang/the')


def dang(ten):
    import time
    d = R + 'dang/' + ten; os.makedirs(d, exist_ok=True); goc_ = open(R + 'id.txt').read().strip(); p = d + '/id.txt'
    if not os.path.exists(p):
        for _ in range(60):
            t = ai.mcp('create_character_state', dict(character_id=goc_, edit_description=(DANG[ten] + (GIU_N if ten.startswith('khong') else GIU))[:1000], state_name=ten)); m = [x for x in re.findall(U, t) if x != goc_]
            if m and 'rror' not in t[:60]: break
            print(ten, t[:250], flush=True); time.sleep(25)
        open(p, 'w').write(m[0])
    tai(open(p).read().strip(), d); print(ten, flush=True)


def xem(ds, ra, hs=H8, K=1):
    W = Image.new('RGB', (len(hs) * O * K, len(ds) * O * K), (64, 78, 60))
    for j, x in enumerate(ds):
        for i, h in enumerate(hs): a = Image.open(f'{R}dang/{x}/{h}.png').convert('RGBA').resize((O * K, O * K), 0); W.paste(a, (i * O * K, j * O * K), a)
    W.save(ra)


# ---- chuyển động ----
NANG = {'east': 25, 'south': 18, 'north': 4}      # cú chồm vẽ cao: các đoạn x/y/z hạ người cưỡi xuống bấy nhiêu cho đủ chỗ
CHOM = {'east': 1, 'south': 1, 'north': 2}
_P = 'the horse keeps galloping in place at full speed, legs cycling through the gallop stride, flame mane and tail streaming; '
DOAN = {   # đoạn: (dáng đầu, dáng cuối, số khung, lời); '-' trước tên = lật gương (chỉ hướng trước/sau)
    'h': ('khongP', 'khongP', 8, 'one complete gallop stride cycle in place, legs gather under the body and stretch out again once, flame mane and tail streaming, ending in the same pose it starts'),
    'r': ('cuoiN', 'cuoiN', 8, 'one complete gallop stride cycle in place, horse legs gather and stretch out again once, rider bounces with the stride keeping the raised guandao still, ending in the same pose it starts'),
    'a': ('cuoiN', 'phiN', 8, _P + 'the rider grips the pole with both hands and swings the raised guandao down and back beside him, winding up'),
    'b': ('phiN', 'quetN', 8, _P + 'the rider explodes into one huge fast low sweep with the guandao, the blade flying from behind him around to the front, his body leaning out of the saddle'),
    'c': ('quetN', 'cuoiN', 8, _P + 'the rider sits back up and lifts the guandao from the low sweep up high beside him'),
    'x': ('cuoiN', 'chom', 8, 'the horse stops its gallop, gathers its hind legs and rears up very high on its hind legs, front legs lifting into the air, the rider leaning forward and lifting the guandao above his head'),
    'y': ('chom', 'chom', 8, 'the horse stands reared up high on its hind legs, its front legs pawing the air, flame mane and tail blazing, the rider keeps the guandao raised'),
    'z': ('chom', 'giamN', 8, 'the horse drops down and slams both front hooves onto the ground, while the rider swings the guandao straight down in front with all his strength'),
    'w': ('giamN', 'the', 8, 'the horse lifts its head and stands up proudly and still, the rider sits upright and raises the guandao to rest upright beside him'),
    'n': ('the', 'the', 8, 'the horse stands proudly, breathing, flame mane and tail flickering, one ear twitches, the rider sits upright and still'),
}
DOAN['b1'] = ('phiN', 'giamN', 4, ''); DOAN['b2'] = ('giamN', 'quetN', 4, '')      # quét nhìn từ trước chia hai nửa cho khỏi bị vẽ thêm vệt
DOAN['z1'] = ('chom', 'cuoiN', 4, ''); DOAN['z2'] = ('cuoiN', 'giamN', 4, '')      # giậm vó chia hai: hạ ngựa, rồi bổ đao
DOAN['h2'] = ('khong', 'khong', 8, '')      # ngựa không người nhìn từ trước: phi tại chỗ từ dáng đứng (dáng phi bị đuôi đè lên đầu)
DOAN['m'] = ('ngoiN', 'cuoiN', 8, ''); DOAN['k'] = ('the', 'xuongN', 8, '')      # vừa ngồi xuống yên -> giơ đao phi; đứng oai -> nhổm khỏi yên
DOAN['d'] = ('cuoiN', 'quetN', 8, ''); DOAN['e'] = ('quetN', 'phiN', 8, ''); DOAN['f'] = ('phiN', 'cuoiN', 8, '')      # chuỗi chém liên hoàn (user 20/12: "phải chém quái rất nhiều"): bổ, quét ngược, hất lên
DOAN['g1'] = ('cuoiN', 'xoayN', 4, ''); DOAN['g2'] = ('xoayN', 'xoayN', 8, ''); DOAN['g4'] = ('xoayN', 'quetN', 4, '')      # quay đao trên đầu
LEN = {'east': (47, -2), 'south': (63, 0), 'north': (60, 0)}      # người đang nhảy đặt lên yên: (cao, lệch ngang) điểm ảnh
VONG = {'v1': ('east', 'south-east'), 'v2': ('south-east', 'south'), 'v3': ('south', 'south-west'), 'v4': ('south-west', 'west'), 'v5': ('east', 'north-east'), 'v6': ('north-east', 'north')}      # quay ngựa từng góc 45 độ, dáng cuoiN
for _v in VONG: DOAN[_v] = ('cuoiN', 'cuoiN', 4, 'the galloping horse with its rider turns in a tight curve, body leaning into the turn, legs moving, flame mane and tail whipping around; the rider keeps the guandao raised')

# vòng ngựa vừa quét đao: t<hướng người><chặng>
_T = {'e': (('east', 'cuoiN'), ('south-east', 'quetN'), ('south', 'giamN'), ('south-west', 'quetN'), ('west', 'cuoiN')),
      's': (('south', 'cuoiN'), ('south-east', 'quetN'), ('east', 'quetN'), ('north-east', 'quetN'), ('north', 'cuoiN')),
      'n': (('north', 'cuoiN'), ('north-east', 'quetN'), ('east', 'quetN'), ('south-east', 'giamN'), ('south', 'cuoiN'))}
for _k, _ds in _T.items():
    for _i in range(4): VONG[f't{_k}{_i + 1}'] = (_ds[_i][0], _ds[_i + 1][0]); DOAN[f't{_k}{_i + 1}'] = (_ds[_i][1], _ds[_i + 1][1], 4, '')

_C = 'Slow motion at constant slow speed, the weapon moves only a little and evenly in every frame, every frame is a clean sharp pose, no smear, no swoosh. '
CHAM = {'d': _C + 'The horse gallops in place. The warrior gently brings the raised guandao down to the low front', 'e': _C + 'The horse gallops in place. The warrior gently moves the guandao from its low position back around to the other side', 'f': _C + 'The horse gallops in place. The warrior gently lifts the guandao from its low position behind up to upright beside him',
        **{f'g{i}': _C + 'The horse gallops in place. The warrior stands in the stirrups and gently turns the long guandao flat above his raised hands' for i in (1, 4)}, 'g2': _C + 'The horse gallops in place. The warrior stands in the stirrups and spins the long guandao flat above his raised hands through one complete full circle like a helicopter rotor: the blade comes around to the front, passes in front of his head, and returns to where it started',
        **{v: _C + 'The galloping horse with its rider gradually turns in a tight curve, leaning into the turn, legs moving, mane and tail whipping around, while the warrior gently moves the guandao around with the turn' for v in VONG if v[0] == 't'},
        'm': _C + 'The horse gallops in place. The warrior settles into the saddle, his legs go down along the horse sides, and he gently lifts the guandao from in front of his chest to upright beside him', 'k': _C + 'The horse stands still. The warrior gently lowers the guandao from upright to across his chest, then lifts himself lightly up out of the saddle',
        'h2': 'Slow motion, every frame is a clean sharp pose. The horse gallops in place toward the viewer: front legs fold up and reach down in turn, the head bobs a little, the flame mane blows upward. No dust, no swoosh',
        'b1': _C + 'The horse gallops in place. The rider gently moves the guandao from his side to straight down in front of him', 'b2': _C + 'The horse gallops in place. The rider gently moves the guandao from straight down in front of him out to the other side',
        'z1': _C + 'The horse gradually comes down from its hind legs, the rider keeps the guandao raised still', 'z2': _C + 'The horse lands on its front hooves and bends them, the rider gently lowers the raised guandao to the front until the blade is near the ground',
        'y': 'Almost still like a heroic statue. The horse stays reared up, gently bending and stretching its raised front legs a little, flame mane and tail flicker softly. The rider and the guandao do not move. No swoosh, no dust',
        'a': _C + 'The horse gallops in place. The rider gently lowers the guandao from above down along his side until it points back', 'b': _C + 'The horse gallops in place. The rider gently moves the guandao from its low position at one side around to the other side in front of him',
        'c': _C + 'The horse gallops in place. The rider gently lifts the guandao from low up to above', 'x': _C + 'The horse gathers its hind legs and gradually rises up on them, front legs lifting, the rider leans forward and gently lifts the guandao',
        'z': _C + 'The horse gradually comes down from its hind legs onto its front hooves, while the rider gently lowers the guandao from above to the front', 'w': _C + 'The horse gradually lifts its head and stands up straight, the rider sits upright and gently raises the guandao until it is upright beside him'}      # bản 3 trở đi: lời chậm đều, ít bị AI vẽ thêm vệt vung


def ngoi():      # ghép người đang nhảy lên lưng ngựa làm khung đầu / khung cuối cho AI nối
    for ten, ng, k in (('ngoiN', 'phi', 30), ('xuongN', 'dung', 23)):
        os.makedirs(R + 'dang/' + ten, exist_ok=True)
        for h, (cao, dx) in LEN.items():
            a = (Image.open(f'{R}lan/{h}/h/03.png') if ng == 'phi' else Image.open(f'{R}dang/khong/{h}.png')).convert('RGBA'); a = a.crop((0, 40, O, 280)) if ng == 'phi' else a
            f = Image.open(f'gen_ai/don_moi/hoa_dai_dao/kn5_thiet_ky/lan30/{h}/{k:03d}.png').convert('RGBA'); t = Image.new('RGBA', (O, O)); b = Image.new('RGBA', (O, O)); b.paste(f, (120 - 88 + dx + (11 if ng == 'phi' and h == 'east' else 0), 200 - 131 - cao), f)
            for c in ((b, a) if h == 'south' else (a, b)): t.alpha_composite(c)
            t.save(f'{R}dang/{ten}/{h}.png')


def o(ten, h, dy=0):      # ảnh dáng 240x240 đã dịch
    from PIL import ImageOps
    lat = ten[0] == '-'; ten = ten.lstrip('-')
    if ten == 'chom':
        a = Image.open(f'{R}goc/chom_{h}_{CHOM[h]}_0.png').convert('RGBA'); return a
    if ten == 'khongP': h = {'east': 'west', 'west': 'east'}.get(h, h)      # AI vẽ ngược hai hướng ngang
    a = Image.open(f'{R}dang/{ten}/{h}.png').convert('RGBA'); a = ImageOps.mirror(a) if lat else a
    t = Image.new('RGBA', (O, O)); t.paste(a, (0, dy), a); return t


def mot(v):
    d, h, ban = v; A, B, n, mo = DOAN[d]; mo = CHAM.get(d, mo) if ban > 2 else mo; ra = f'{R}doan/{d}/{h}_{ban}'
    if os.path.exists(f'{ra}/{n:02d}.png'): return
    h0, h1 = VONG.get(d, (h, h)); dy = NANG[h] if d[0] in 'xyz' else 0; os.makedirs(ra, exist_ok=True)
    if h != 'east' and d not in VONG and 'quetN' in (A, B): A, B = [('-' + q if q == 'quetN' else q) for q in (A, B)]      # nhìn trước/sau: quét từ bên này sang hẳn bên kia
    us = []
    for k, (q, hh) in enumerate(((A, h0), (B, h1))): p = f'{ra}/_{k}.png'; o(q, hh, dy).save(p); us.append(ai.tai_len(p))
    HU = {'east': 'Seen from the side, always facing right.', 'south': 'Seen from the front, always facing the viewer.', 'north': 'Seen only from behind the whole time, the face is never visible.'}
    nguoi = 'a blazing fire war horse with an empty saddle' if A.startswith('khong') else 'a young warrior with a dark red ponytail riding a blazing fire war horse, holding one huge guandao with a big curved grey blade'
    sach = 'The horse stays at the same spot in the picture. ' + ('' if A.startswith('khong') else 'There is exactly one guandao, always the same length and shape. ') + 'No ground, no dust, no light arcs, no trail, no slash effects, empty background.'
    j = viec('animate_image_pixminimax', dict(description=f"{'' if ban % 2 else 'Smooth controlled movement. '}{mo}. {'' if d in VONG else HU[h]} {sach}"[:1000], frame_count=n, first_frame_url=us[0], last_frame_url=us[1], view='low top-down', subject_description=nguoi, initial_pose='galloping' if d[0] in 'hrabcdefg' or d in VONG else 'on horseback', seed=300 + 7 * ban, **({} if d in VONG else {'direction': h})))
    ai.cho_xong(j, ra + '/{:02d}.png', n + 1); print(ra, flush=True)


def bang(d, ra, K=1, hs=('east', 'south', 'north')):
    ds = sorted(os.listdir(f'{R}doan/{d}'), key=lambda x: (hs.index(x.split('_')[0]) if x.split('_')[0] in hs else 9, x)); n = DOAN[d][2] + 1; w = 216
    W = Image.new('RGB', (n * w * K, len(ds) * O * K), (64, 78, 60))
    for j, x in enumerate(ds):
        for i in range(n): a = Image.open(f'{R}doan/{d}/{x}/{i:02d}.png').convert('RGBA').crop((12, 0, 228, O)).resize((w * K, O * K), 0); W.paste(a, (i * w * K, j * O * K), a)
    W.save(ra); print(ra, ds)


# ---- chọn khung sạch (20/12) -> ngua/lan/<hướng>/<đoạn>/NN.png, đã nâng về chân ở y=200 (khung 280 cao thêm 40 phía trên cho cú chồm)
_L = lambda d, b, ks: [(d, b, k) for k in ks]
CHON = {'east': dict(h=_L('h', 'east_2', range(8)), r=_L('r', 'east_1', range(8)), a=_L('a', 'east_4', range(1, 9)), b=_L('b', 'east_3', range(1, 9)), c=_L('c', 'east_4', range(1, 9)), x=_L('x', 'east_5', range(1, 9)), y=_L('y', 'east_6', range(1, 9)), z=_L('z', 'east_6', range(2, 9)), w=_L('w', 'east_5', range(1, 9))),
        'south': dict(h=_L('h2', 'south_3', range(8)), r=_L('r', 'south_1', range(8)), a=_L('a', 'south_4', range(1, 9)), b=_L('b1', 'south_4', range(1, 5)) + _L('b2', 'south_4', range(1, 5)), c=_L('c', 'south_5', range(1, 9)), x=_L('x', 'south_4', range(1, 9)), y=_L('y', 'south_6', range(1, 9)), z=_L('z', 'south_6', (3, 4)) + _L('z1', 'south_4', (2,)) + _L('z2', 'south_4', (3, 4)) + _L('z', 'south_4', (7, 8)), w=_L('w', 'south_5', range(1, 9))),
        'north': dict(h=_L('h', 'north_2', range(8)), r=_L('r', 'north_1', range(8)), a=_L('a', 'north_4', range(1, 9)), b=_L('b', 'north_3', range(1, 9)), c=_L('c', 'north_5', range(1, 9)), x=_L('x', 'north_4', range(1, 9)), y=_L('y', 'north_4', range(1, 9)), z=_L('z', 'north_3', range(1, 8)), w=_L('w', 'north_5', range(1, 9)))}
_v = lambda d, b, nguoc=False: _L(d, 'x_%d' % b, range(3, -1, -1) if nguoc else range(1, 5))
for _h, _m, _k in (('east', 3, 4), ('south', 3, 3), ('north', 4, 4)): CHON[_h]['m'] = _L('m', f'{_h}_{_m}', range(1, 9)); CHON[_h]['k'] = _L('k', f'{_h}_{_k}', range(1, 9))
CHON['east']['v'] = _v('v1', 2) + _v('v2', 1) + _v('v3', 2) + _v('v4', 2)      # vòng xuống phía máy quay: phải -> trước mặt -> trái
CHON['south']['v'] = _v('v2', 1, True) + _v('v1', 2, True) + _v('v5', 2) + _v('v6', 1)      # xuống -> phải -> lên
CHON['north']['v'] = _v('v6', 1, True) + _v('v5', 2, True) + _v('v1', 2) + _v('v2', 1)      # lên -> phải -> xuống

CHON['east'].update(d=_L('d', 'east_4', (4, 5, 7, 8)), e=_L('e', 'east_4', range(1, 9)), f=_L('f', 'east_3', range(1, 9)), g1=_L('g1', 'east_4', range(1, 5)), g2=_L('g2', 'east_3', range(1, 9)), g4=_L('g4', 'east_4', (3, 4)), t=_L('te1', 'x_3', (3, 4)) + _L('te2', 'x_3', range(1, 5)) + _L('te3', 'x_3', range(1, 5)) + _L('te4', 'x_3', range(1, 5)))
CHON['south'].update(d=_L('c', 'south_5', (6, 4, 2, 0)), e=_L('e', 'south_4', range(1, 9)), f=_L('f', 'south_5', range(1, 9)), g1=_L('g1', 'south_5', range(1, 5)), g2=_L('g2', 'south_3', range(1, 9)), g4=_L('g4', 'south_3', (3, 4)), t=_L('ts1', 'x_3', (3, 4)) + _L('ts2', 'x_3', range(1, 5)) + _L('ts3', 'x_3', range(1, 5)) + _L('ts4', 'x_3', range(1, 5)))
CHON['north'].update(d=_L('d', 'north_4', (2, 3, 4, 8)), e=_L('e', 'north_4', range(1, 9)), f=_L('f', 'north_3', range(1, 9)), g1=_L('g1', 'north_5', range(1, 5)), g2=_L('g2', 'north_3', range(1, 9)), g4=_L('g4', 'north_4', (3, 4)), t=_L('tn1', 'x_3', (3, 4)) + _L('tn2', 'x_3', range(1, 5)) + _L('tn3', 'x_3', range(1, 5)) + _L('tn4', 'x_3', range(1, 5)))


def mui_dao(a):      # đầu lưỡi đao trong khung 240x280: mảng xám bạc lớn nhất, điểm xa người nhất
    from scipy import ndimage as nd
    x = np.array(a).astype(int); r, g, b = x[..., 0], x[..., 1], x[..., 2]; ok = (x[..., 3] > 0) & (np.abs(r - g) < 34) & (np.abs(g - b) < 40) & (r + g + b > 330); ok = nd.binary_closing(ok, iterations=2); l, n = nd.label(ok, np.ones((3, 3))); tot = None
    for i in range(1, n + 1):
        ys, xs = np.nonzero(l == i)
        if len(ys) < 25: continue
        d = np.hypot(xs - 120, ys - 160); k = int(np.argmax(d)); v = len(ys) * (d[k] / 90) ** 2
        if d[k] > 35 and (tot is None or v > tot[0]): tot = (v, int(xs[k]), int(ys[k]))
    return tot and tot[1:]


def lan():
    import shutil, cung_nhin as cn
    for h, ds in CHON.items():
        for d, ks in ds.items():
            ra = f'{R}lan/{h}/{d}'; shutil.rmtree(ra, ignore_errors=True); os.makedirs(ra)
            for i, (q, b, k) in enumerate(ks):
                a = Image.open(f'{R}doan/{q}/{b}/{k:02d}.png').convert('RGBA'); dy = NANG[h] if q[0] in 'xyz' else 0
                x = np.array(a); y = np.array(cn.khoi_lon(a.copy())); xa = np.abs(np.arange(O)[:, None] - 110) > 0      # bỏ mảnh vụn rời, chỉ giữ tàn lửa màu cam vàng sát thân
                from scipy import ndimage as nd
                gan = nd.binary_dilation(y[..., 3] > 0, iterations=5); lua = (x[..., 0] > 200) & (x[..., 2] < 150); x[..., 3] = np.where((y[..., 3] > 0) | (gan & lua), x[..., 3], 0)
                t = Image.new('RGBA', (O, 280)); t.paste(Image.fromarray(x), (0, 40 - dy)); t.save(f'{ra}/{i:02d}.png')
        print(h, {d: len(k) for d, k in ds.items()})


if __name__ == '__main__':
    if sys.argv[1] == 'lan': lan()
    if sys.argv[1] == 'ngoi': ngoi(); xem(['ngoiN', 'xuongN'], sys.argv[2], ('east', 'south', 'north'), 2)
    if sys.argv[1] == 'gen':
        hs = sys.argv[3].split(',') if len(sys.argv) > 3 else ['east', 'south', 'north']; bs = [int(x) for x in sys.argv[4].split(',')] if len(sys.argv) > 4 else [1, 2]
        with ThreadPoolExecutor(16) as ex: list(ex.map(mot, [(d, h, b) for d in sys.argv[2].split(',') for h in (['x'] if d in VONG else hs) for b in bs]))
    if sys.argv[1] == 'bang': bang(sys.argv[2], sys.argv[3])
    if sys.argv[1] == 'nhan': nhan(); xem(['the'], sys.argv[2])
    if sys.argv[1] == 'dang':
        ds = sys.argv[2].split(',')
        with ThreadPoolExecutor(6) as ex: list(ex.map(dang, ds))
        xem(ds, sys.argv[3])
    if sys.argv[1] == 'goc': goc()
