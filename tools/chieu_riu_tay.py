"""Rìu nam Nghiêm Thạch, thân người TAY KHÔNG (cách của Múa Hoa Đao, đao nam). User 23/12: "class cầm rìu trông rất là đơ, so với class đao là hiểu".
Lý do đơ của bản trước: AI vẽ người cầm sẵn rìu nên chỉ nhích từng thế. Nay AI chỉ vẽ thân người múa, rìu thật (tu_dien/p_riu_*) xoay liền mạch bằng gif_chieu_riu_nam.py.
   PIXELLAB_KHOA=2 python tools/chieu_riu_tay.py dang keoT,thapT [ảnh]  |  dang8 keoT,thapT <ảnh>  |  gen kn2_tu_dien2 a,b [hướng] [bản]  |  bang kn2_tu_dien2 a <ảnh>  |  riu [seed,..]  |  kn2_tu_dien2
Tứ Diện Phủ (bộ tu_dien2): a lao tới kéo rìu; b xoắn người thúc chuôi ra sau (cũng là lấy đà); c bung ra; x xoay người như ném búa tạ, rìu tát ngang; d hạ thấp; y xoay thấp, móc chân; e bật nhảy, rìu vòng qua đầu; f chặt xuống; g giữ; h đứng dậy."""
import os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chieu_riu_nam as r
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
m = r.m; ai = m.ai; HU = r.HU
H8 = ('east', 'south-east', 'south', 'south-west', 'west', 'north-west', 'north', 'north-east')
m.GIU = (' Same young man, same face, long dark auburn hair in a high ponytail, gold headband, thick cream fur collar, golden and brown plate armour, olive green soldier cloak, same body size, small chibi hands. '
         'No weapon anywhere, his hands are empty closed fists. Nothing on his back. Empty background, no effects.')
_S = ', turned exactly the same way as now and looking the same way as now: '
m.DANG.update({
    'theT': 'Exactly the same pose as now, feet, knees, arms and hands in the same places, both hands still closed as if holding a thick pole, only the axe is removed completely.',
    'chayT': 'Sprinting at full speed' + _S + 'caught in the middle of a long running stride, torso leaning far forward, front knee lifted high, back leg stretched out behind pushing off the ground, '
             'both closed fists together low behind his back hip as if dragging something very heavy, ponytail and cloak streaming straight back, teeth clenched.',
    'gioT': 'Winding up for a savage two-handed swing' + _S + 'deep low stance with the weight on the bent back leg, hips and shoulders strongly twisted backward, both closed fists together pulled far back beside his back hip, elbows bent, chin low, cloak swinging, teeth clenched.',
    'keoT': 'Hammer thrower in the middle of his spin' + _S + 'both arms stretched straight out in front of him at waist height, both small fists closed together holding on to something very heavy, his whole body leaning far backward against the pull, '
            'knees deeply bent, heels dug into the ground, cloak and ponytail flying out behind, teeth clenched, face uncovered.',
    'thapT': 'A very low spinning sweep near the ground' + _S + 'deep crouch, one knee fully bent and the other leg stretched out to the side along the ground, torso leaning low, both arms stretched out in front of him low at knee height, '
             'both small fists closed together, cloak whirling, fierce face uncovered.',
    'nhayT': 'High in the air at the top of a mighty leap' + _S + 'both feet off the ground, both knees pulled up and bent behind, back arched like a drawn bow, both arms raised up and back above his head with both small fists closed together behind the top of his head, '
             'cloak and ponytail flying up, shouting, face uncovered.',
    'boT': 'The end of a tremendous two-handed downward blow' + _S + 'very deep long lunge, front knee fully bent, back leg stretched, torso thrown far forward and down over the front knee, both arms stretched down in front of him, both small fists closed together just in front of his front shin, '
           'cloak and ponytail flying up behind him, teeth clenched.',
})
m.DANG.update({      # chiêu 1 Trọng Sơn (làm lại 23/12)
    'nhacT': 'Straining to lift something immensely heavy off the ground' + _S + 'very deep wide squat, back bent forward, both arms stretched straight down in front of him, both small fists closed together at shin height, shoulders hunched, head lowered but eyes looking ahead, teeth clenched, cloak hanging.',
    'vaiT': 'Heaving something immensely heavy up onto his shoulder' + _S + 'wide stance with the front foot stepping forward, weight on the back leg, torso leaning back and twisted, both elbows bent high, both small fists closed together beside his ear above his back shoulder, face uncovered, teeth clenched, cloak swinging.',
    'caoT': 'Reaching both empty fists up to the sky' + _S + 'standing tall and wide on his toes, legs braced, both arms stretched completely straight up, both small fists closed together high above the top of his head, chest out, chin up, long ponytail and cloak floating upward as if there were no gravity, face uncovered, calm fierce eyes.',
})
m.DANG['cao2T'] = m.DANG.pop('caoT') + ' There is nothing above his fists, only empty air, nothing is held or carried.'      # caoT: AI vẽ hẳn quả núi trên đầu, bỏ
m.DANG.update({      # chiêu 4 Trống Đồng (23/12): dáng người đánh trống, hai nắm tay chồng lên nhau như cầm cây cột đứng
    'coT': 'War drummer about to stomp' + _S + 'balanced on one straight leg, the other knee lifted very high in front of his chest, torso upright and proud, both arms raised in front of him, both small fists stacked one on top of the other in front of his forehead as if gripping an invisible vertical pole, '
           'cloak and ponytail swinging up, shouting, face uncovered. Nothing is held.',
    'domT': 'War drummer at the moment of a mighty stomp' + _S + 'very low wide horse stance, both feet flat and wide apart, both knees deeply bent, torso upright, both arms pushed straight down in front of him, both small fists stacked one on top of the other in front of his belt as if driving an invisible vertical pole into the ground, '
            'cloak and ponytail flying up around him, shouting, face uncovered. Nothing is held.',
})
m.DANG['datT'] = ('Placing a game piece on the ground with great calm' + _S + 'kneeling low on one knee, torso bent forward, one arm stretched straight down with the open palm pressed flat on the ground in front of him, '      # chiêu 5 Lạn Kha (23/12): quỳ đặt quân cờ, tay kia chống rìu
                  'the other arm held up beside his shoulder with a closed fist as if holding an upright pole at his side, cloak spread on the ground behind him, calm fierce eyes, face uncovered. Nothing is held.')
m.DANG.update({      # chiêu 2 làm lại: Thiên Địa Quy Nhất (buff, 23/12)
    'camT': 'Standing perfectly still in deep meditation' + _S + 'upright and tall, feet together, back straight, head slightly bowed, eyes closed, one hand resting calmly in front of his chest with the palm facing down as if lying on top of a post, the other arm hanging relaxed at his side, cloak hanging straight down, serene face uncovered. Nothing is held.',
    'tinhT': 'Awakened warrior in perfect calm' + _S + 'standing tall and completely relaxed, feet slightly apart, both arms hanging low and a little away from his body, chin level, eyes open and serene, his ponytail, the hair over his forehead and his cloak all blown straight upward by a strong rising wind from below, face uncovered. Nothing is held.',
    'ne1T': 'Effortlessly dodging a blow aimed at his face' + _S + 'his upper body leans far backward and his head tilts back, knees softly bent, one foot sliding back, both arms hanging loose and relaxed behind him, cloak and ponytail swinging forward, calm relaxed face uncovered. Nothing is held.',
    'ne2T': 'Effortlessly ducking under a blow' + _S + 'his upper body bends low and sideways at the waist with one shoulder dipped toward the ground, knees bent, one leg stepping wide to the side, both arms hanging loose and relaxed, cloak and ponytail swinging up behind him, calm relaxed face uncovered. Nothing is held.'})
for k in ('camT', 'tinhT', 'ne1T', 'ne2T', 'datT', 'coT', 'domT', 'nhacT', 'vaiT', 'cao2T', 'chayT', 'gioT', 'keoT', 'thapT', 'nhayT', 'boT'): m.TU[k] = 'theT'
m.NGUOI = 'a chibi young warrior with long dark auburn hair in a high ponytail, gold headband, cream fur collar, golden armour, olive green cloak, empty-handed'
m.SACH = 'Empty closed fists, no weapon. Only his body, clothes and hair exist: no light arcs, no trail, no smear, no dust, no ground, empty background.'
from functools import lru_cache
_o = lru_cache(None)(m.o_lon)      # nhớ đường dẫn: khỏi ghi lại ảnh khóa mỗi lần tra bảng


def o_lon(ten, h):      # ten@huong: lấy dáng ở hướng khác (xoay người)
    if '@' in ten: ten, h = ten.split('@')
    return _o(ten, h)


m.o_lon = o_lon


def dang8(ten):
    t = ai.mcp('get_character', dict(character_id=open(f'{m.G}dang/{ten}/id.txt').read().strip(), include_preview=False))
    for h in H8: subprocess.run(['curl', '-s', '-L', re.search(r'\b' + h + r': (https://\S+)', t).group(1), '-o', f'{m.G}dang/{ten}/{h}.png'])


def xem8(ts, ra, K=2):
    W = Image.new('RGB', (8 * 112 * K, len(ts) * 112 * K), (64, 78, 60))
    for j, t in enumerate(ts):
        for i, h in enumerate(H8): a = Image.open(f'{m.G}dang/{t}/{h}.png').convert('RGBA'); a = a.resize((a.width * K, a.height * K), 0); W.paste(a, (i * 112 * K, j * 112 * K), a)
    W.save(ra)


def riu(s):      # cây rìu thật nằm ngang, lưỡi bên phải
    t = ai.mcp('create_image_pro', dict(width=144, height=80, no_background=True, seed=s, description='Exactly the battle axe this warrior holds, alone, lying perfectly horizontal: the round gold pommel at the far left, the long straight dark brown wooden handle with gold bands, '
        'and the big symmetrical double-bladed grey steel axe head at the right end, one curved blade pointing up and one pointing down, engraved steel plates, gold socket in the middle. Same pixel size, same colours, same outline as the reference. Crisp game sprite, whole axe inside the picture with empty margin, transparent background, no person, no hand, no effects.',
        reference_images=[{'url': ai.tai_len(_o('thucS', 'east')), 'usage': 'the exact axe design: double-bladed steel head, gold socket, brown handle, gold pommel, pixel size and style'}]))
    j = re.search(r'job_id"?\W+([0-9a-f-]{36})', t)
    if not j: print(t[:300]); return
    ai.cho_xong(j.group(1), f'gen_ai/ket_qua/tho/tu_dien/p_riu_{s}_' + '{}.png', 1); print('riu', s, flush=True)


DON = 'kn2_tu_dien2'
_M = 'Powerful agile martial arts movement of a very strong man swinging something extremely heavy, his whole body follows its weight. Empty closed fists, both fists stay together, no ground is drawn, no motion lines. '
_D = {'a': ('theT', 'chayT', 'he drops his weight, pulls both fists down behind his back hip and bursts forward into a sprint, cloak whipping straight back.'),
      'b': ('chayT', 'gioT', 'he plants his front foot hard to brake, his body sinks low and his hips and shoulders twist backward, both fists ram back beside his back hip, cloak swinging forward past him.'),
      'c': ('gioT', 'keoT', 'his hips uncoil explosively, the shoulders and then both arms whip around to the front until they are stretched out, and he leans back against the pull.'),
      'd': ('keoT', 'thapT', 'still turning, he drops down into a very low crouch, one leg sliding out along the ground, both stretched arms sinking to knee height.'),
      'e': ('thapT', 'nhayT', 'he explodes upward out of the low crouch into a high leap, both arms swinging up in a big arc above and behind his head, back arching, cloak flying.'),
      'f': ('nhayT', 'boT', 'he falls down from the leap and throws both arms and his whole torso down in front of him, landing in a very deep lunge, cloak flying up.'),
      'g': ('boT', 'boT', 'he stays pressed down in the deep lunge, shoulders heaving once, the cloak and ponytail falling and settling.'),
      'h': ('boT', 'theT', 'he pulls his fists up, rises heavily from the lunge, steps back together and settles into his guard stance.')}
for _d, (_a, _b, _x) in _D.items():
    m.DOAN[(DON, _d)] = (_a, _b, 8, [])
    for _h in HU: m.RIENG[(DON, _d, _h)] = [_M + _x + {'east': ' He keeps facing right.', 'south': ' He keeps facing the viewer.', 'north': ' Seen only from behind the whole time, he never turns around, his face is never visible.'}[_h]] * 2
# hướng lên: bản 11-12 AI tự quay mặt lại và vẽ vòng sáng -> bản 13-15 lời thật êm (cách của đao nam)
_E = 'Very slow, small and calm movement. We see only his back and the back of his head the whole time, he never turns, his face is never visible. Empty hands, no motion lines, no light: '
for _d, _x in {'a': 'he leans forward and starts to run away from us, arms going back, cloak lifting behind him.', 'b': 'he slows down, his feet spread wide, his knees bend deeply and he sinks low, cloak falling wide to both sides.',
               'c': 'he sways his hips and shoulders from one side to the other, cloak hem swinging wide, knees bent.', 'f': 'he comes down and lands softly in a deep stance, arms lowering in front of him, cloak floating up and falling.',
               'g': 'he breathes heavily, shoulders rising and falling, the cloak and ponytail flutter in the wind, feet stay in place.', 'h': 'he straightens his knees and stands up at ease, cloak settling down his back.'}.items(): m.RIENG[(DON, _d, 'north')] = [_E + _x] * 2
_T = {'east': 'right', 'south': 'the viewer', 'west': 'left', 'north': 'away from the viewer'}; VONG = ('east', 'south', 'west', 'north'); XOAY = {}
for _c, _p, _x in (('x', 'keoT', 'Hammer thrower spin: leaning back with both fists stretched out in front of him, he turns'), ('y', 'thapT', 'Low spinning sweep: staying in the very low crouch with both fists stretched out low in front of him, he turns')):
    for _i, _a in enumerate(VONG):
        _b = VONG[(_i + 1) % 4]; XOAY[f'{_c}{_i + 1}'] = _a; m.DOAN[(DON, f'{_c}{_i + 1}')] = (f'{_p}@{_a}', f'{_p}@{_b}', 8, [])
        for _h in VONG: m.RIENG[(DON, f'{_c}{_i + 1}', _h)] = [f'{_M}{_x} his whole body smoothly a quarter turn from facing {_T[_a]} to facing {_T[_b]}, quick small steps, cloak and ponytail swinging out behind.'] * 2

# ---- chiêu 1 Trọng Sơn làm lại (kn1_trong_son2, 23/12): a ghì xuống; b gồng nhấc; c hất lên vai; d-e-f quay rìu bánh xe đứng, mỗi vòng một bước; g dựng lên đỉnh đầu; h giữ; i nện; giữ và đứng dậy dùng g, h của kn2_tu_dien2
DON1 = 'kn1_trong_son2'
_C1 = 'Slow motion at constant slow speed, small even changes in every frame, every frame is a clean sharp pose, no smear, no swoosh, no light, no dust, no weapon. Empty closed fists, both fists stay together. No ground is drawn. '
_D1 = {'a': ('theT', 'nhacT', 'he steps his feet wide and sinks down into a deep squat, both fists going straight down to his shins.', 'he sinks into a low squat, cloak spreading.'),
       'b': ('nhacT', 'nhacT', 'he strains with all his strength in the deep squat, shoulders and back trembling, cloak and ponytail slowly beginning to float.', 'his shoulders rise and fall with the strain, cloak and hair swaying.'),
       'c': ('nhacT', 'vaiT', 'he heaves up out of the squat with his whole body, legs pushing, torso twisting back, both fists rising up to his back shoulder.', 'he rises out of the squat, both arms lifting to his right shoulder, cloak swinging.'),
       'd': ('vaiT', 'keoT', 'he steps forward and brings both fists from his shoulder over and down in front of him until his arms are stretched out, torso leaning forward then back.', 'he takes a step away from us, both arms reaching out in front of him, cloak swinging left.'),
       'e': ('keoT', 'gioT', 'his arms swing down and back past his hip, his hips and shoulders twist, he takes a step forward, knees bending.', 'he takes another step, knees bending, shoulders turning a little, cloak spreading wide.'),
       'f': ('gioT', 'vaiT', 'both fists rise from his back hip up behind him to his shoulder, his body uncoils upward, weight moving forward.', 'he rises a little, both arms lifting to his right shoulder, cloak hem swinging.'),
       'g': ('gioT', 'cao2T', 'his body stretches up tall from the low stance, both fists swinging up from his back hip until both arms are straight above his head, cloak and ponytail starting to float up.', 'he stands up tall, both arms lifting straight up above his head, cloak rising.'),
       'h': ('cao2T', 'cao2T', 'he stands perfectly still with both arms straight up, arms trembling slightly, only his ponytail and cloak float and wave slowly upward.', 'he stands still with raised arms, the cloak waves slowly like under water.'),
       'i': ('cao2T', 'boT', 'both arms and his whole torso come down in front of him as he steps forward into a very deep lunge, cloak flying up behind.', 'he steps forward and sinks into a deep stance, both arms coming down in front of him, cloak floating up and falling.')}
for _d, (_a, _b, _x, _y) in _D1.items():
    m.DOAN[(DON1, _d)] = (_a, _b, 8, [])
    for _h in HU: m.RIENG[(DON1, _d, _h)] = [_E + _y] * 2 if _h == 'north' else [_C1 + _x + {'east': ' He keeps facing right.', 'south': ' He keeps facing the viewer.'}[_h]] * 2

_L = 'Rear view of a man standing with his back to us, back of his head and long cloak facing us in every frame. Gentle slow idle motion like breathing, feet planted. '      # bản 13, 14 hướng lên: tả như đứng thở, AI không xoay người, không vẽ vòng sáng
for _d, _y in {'a': 'He slowly bends his knees and his shoulders sink lower, the cloak hem settles.', 'c': 'He slowly straightens up and his right fist gently rises beside his head, the cloak sways.', 'd': 'His right fist slowly lowers out of sight in front of him, the cloak sways a little.',
               'e': 'His knees slowly bend a little and the cloak hem slowly spreads wider.', 'f': 'He slowly straightens and his right fist gently rises beside his head, the cloak sways.', 'g': 'He slowly straightens up tall and both fists gently rise beside his head, the cloak drifts up.',
               'i': 'Both fists slowly lower out of sight in front of him, his knees slowly bend, the cloak billows softly.'}.items(): m.RIENG[(DON1, _d, 'north')] = [_L + _y] * 2
# ---- đòn thường J, JJ, JJJ làm lại (jjj2, 23/12): a đứng -> vác lên vai; b bổ chéo xuống; c đà kéo rìu ra sau hông; d đứng -> vặn hông lấy đà. Phần còn lại dùng chung khung của hai chiêu
DONJ = 'jjj2'
_DJ = {'a': ('theT', 'vaiT', 'he steps his front foot forward and lifts both fists up beside his ear above his back shoulder, torso twisting back.', 'His right fist gently rises beside his head, the cloak sways a little.'),
       'b': ('vaiT', 'thapT', 'both fists come from his shoulder diagonally down in front of him, his torso bends forward and he sinks low.', 'His right fist slowly lowers out of sight in front of him, his knees slowly bend and he sinks lower, the cloak spreads.'),
       'c': ('thapT', 'gioT', 'both fists go from the front past his hip to behind him, his torso twists back while he stays low.', 'His shoulders slowly tilt a little and the cloak hem slowly spreads wider, he stays low.'),
       'd': ('theT', 'gioT', 'he twists his torso back and both fists go down behind his back hip, knees bending, cloak swinging.', 'His knees slowly bend and the cloak hem slowly spreads wider.')}
for _d, (_a, _b, _x, _y) in _DJ.items():
    m.DOAN[(DONJ, _d)] = (_a, _b, 8, [])
    for _h in HU: m.RIENG[(DONJ, _d, _h)] = [_L + _y] * 2 if _h == 'north' else [_C1 + _x + {'east': ' He keeps facing right.', 'south': ' He keeps facing the viewer.'}[_h]] * 2

# ---- chiêu 3 Từ Thạch (kn3_tu_thach, 23/12): p vươn tay -> nện rìu xuống đất; q đang ghì ở thế nện -> gồng nhổ rìu dựng lên quá đầu. Phần còn lại dùng chung khung của hai chiêu và đòn thường
DON3 = 'kn3_tu_thach'
_D3 = {'p': ('keoT', 'boT', 'he steps his front foot far forward and both stretched arms come down in front of him, his torso bends deep over the front knee, cloak flying up behind.', 'Both fists slowly lower out of sight in front of him, his knees slowly bend deep, the cloak billows softly.'),
       'q': ('boT', 'cao2T', 'straining with all his strength he slowly rises out of the deep lunge, back straightening, both fists lifting heavily from the ground up past his face until both arms are straight above his head, cloak and ponytail floating up.', 'He slowly straightens up tall and both fists gently rise beside his head, the cloak drifts up.')}
for _d, (_a, _b, _x, _y) in _D3.items():
    m.DOAN[(DON3, _d)] = (_a, _b, 8, [])
    for _h in HU: m.RIENG[(DON3, _d, _h)] = [_L + _y] * 2 if _h == 'north' else [_C1 + _x + {'east': ' He keeps facing right.', 'south': ' He keeps facing the viewer.'}[_h]] * 2

# ---- chiêu 4 Trống Đồng (kn4_trong_dong, 23/12): n đang chạy -> bật nhảy; o rơi xuống giậm tấn dộng chuôi; c từ tấn co gối dựng rìu; s giậm dộng chuôi; v từ tấn vác rìu lên vai; k từ thế xoay thấp bật lên co gối; w từ tấn dựng rìu quá đầu
DON4 = 'kn4_trong_dong'
_D4 = {'n': ('chayT', 'nhayT', 'he pushes off the ground from his running stride and leaps up high, both knees pulling up, both fists swinging from his back hip up above and behind his head, cloak flying.', 'He lightly rises on his toes and both fists gently rise beside his head, his knees bend, the cloak drifts up.'),
       'o': ('nhayT', 'domT', 'he comes down from the leap, legs spreading apart, and lands on both feet in a very low wide horse stance while both stacked fists come straight down in front of him to his belt, cloak flying up.', 'He softly comes down, his feet spread wide, his knees slowly bend deep, both fists lower out of sight in front of him, the cloak floats up and falls.'),
       'c': ('domT', 'coT', 'he rises out of the low horse stance onto one straight leg, lifting the other knee high in front of his chest while both stacked fists rise in front of his face to his forehead.', 'He slowly straightens up on one leg, one knee rises in front of him, his elbows gently rise at both sides, the cloak sways.'),
       's': ('coT', 'domT', 'he stomps the lifted foot down, his feet spread wide and he sinks into a very low horse stance while both stacked fists come straight down in front of him to his belt, cloak flying up.', 'He slowly puts his foot down, his feet spread wide and his knees slowly bend deep, his elbows lower, the cloak floats up and falls.'),
       'v': ('domT', 'vaiT', 'he rises a little out of the horse stance, his torso twists back and both fists come up beside his ear above his back shoulder.', 'He rises a little and his right fist gently rises beside his head, the cloak sways.'),
       'k': ('thapT', 'coT', 'he springs up out of the very low crouch onto one straight leg, the other knee lifting high in front of his chest, both fists rising together in front of his forehead.', 'He slowly rises out of the crouch onto one leg, one knee rises in front of him, his elbows gently rise at both sides, the cloak sways.'),
       'w': ('domT', 'cao2T', 'he rises out of the low horse stance to stand tall on his toes, both fists going up past his face until both arms are straight above his head, cloak and ponytail floating up.', 'He slowly straightens up tall and both fists gently rise beside his head, the cloak drifts up.')}
for _d, (_a, _b, _x, _y) in _D4.items():
    m.DOAN[(DON4, _d)] = (_a, _b, 8, [])
    for _h in HU: m.RIENG[(DON4, _d, _h)] = [_L + _y] * 2 if _h == 'north' else [_C1 + _x + {'east': ' He keeps facing right.', 'south': ' He keeps facing the viewer.'}[_h]] * 2

# ---- chiêu 5 Lạn Kha (kn5_lan_kha, 23/12): a đứng -> quỳ xuống, úp bàn tay đặt quân cờ; b từ thế quỳ bật ra chạy
DON5 = 'kn5_lan_kha'
_D5 = {'a': ('theT', 'datT', 'he sinks down onto one knee, bends forward and presses one open palm flat on the ground in front of him, the other fist rises beside his shoulder.', 'He slowly kneels down on one knee, his head bows a little, his right fist gently rises beside his shoulder, the cloak spreads on the ground.'),
       'b': ('datT', 'chayT', 'he pushes off the ground with his palm and bursts forward out of the kneel into a long running stride, both fists sweeping down behind his back hip.', 'He slowly rises from his knee and leans forward taking a step away from us, both arms going down, the cloak lifts.')}
for _d, (_a, _b, _x, _y) in _D5.items():
    m.DOAN[(DON5, _d)] = (_a, _b, 8, [])
    for _h in HU: m.RIENG[(DON5, _d, _h)] = [_L + _y] * 2 if _h == 'north' else [_C1 + _x + {'east': ' He keeps facing right.', 'south': ' He keeps facing the viewer.'}[_h]] * 2

# ---- chiêu 2 làm lại Thiên Địa Quy Nhất (kn2_thien_dia, 23/12): a đứng -> đặt tay lên chuôi, nhắm mắt; b mở mắt, tóc áo bốc lên; c ngả người né; d từ ngả sang cúi né; e từ thế chém thấp đứng thẳng dậy
DON2 = 'kn2_thien_dia'
_D2 = {'a': ('theT', 'camT', 'he slowly brings his feet together, stands up straight, one hand comes to rest palm down in front of his chest, the other arm sinks to his side, his eyes close.', 'He slowly straightens up tall, his arms sink out of sight in front of him, his head bows a little, the cloak hangs still.'),
       'b': ('camT', 'tinhT', 'he slowly raises his head and opens his eyes, both arms sink and open a little at his sides, his ponytail and cloak begin to float and then stream straight upward.', 'He slowly raises his head, his arms open a little at both sides, his hair and the cloak hem slowly float up higher and higher.'),
       'c': ('tinhT', 'ne1T', 'he calmly slides one foot back and leans his upper body far backward, head tilting back, arms loose.', 'He softly leans his shoulders to the left and his knees bend a little, the cloak sways to the right.'),
       'd': ('ne1T', 'ne2T', 'his upper body swings smoothly from leaning back to bending low and sideways at the waist, one leg stepping wide, arms loose.', 'He softly leans his shoulders from the left over to the right and bends lower, the cloak sways to the left.'),
       'e': ('thapT', 'tinhT', 'he smoothly rises out of the very low crouch and stands up tall and relaxed, both arms sinking to his sides, ponytail and cloak floating upward.', 'He slowly rises out of the crouch and stands up tall, his arms sink to his sides, his hair and the cloak float up.')}
for _d, (_a, _b, _x, _y) in _D2.items():
    m.DOAN[(DON2, _d)] = (_a, _b, 8, [])
    for _h in HU: m.RIENG[(DON2, _d, _h)] = [_L + _y] * 2 if _h == 'north' else [_C1.replace('Empty closed fists, both fists stay together.', 'Empty hands.') + _x + {'east': ' He keeps facing right.', 'south': ' He keeps facing the viewer.'}[_h]] * 2

# khung chọn: đoạn -> [(bản, khung)], bỏ khung AI vẽ vòng sáng / bụi dính người; đoạn xoay x, y dùng 8 dáng tĩnh quay ngược chiều kim đồng hồ (rìu vung từ bên phải người), như xoay trong Múa Hoa Đao
_v = lambda b, ks: [(b, k) for k in ks]
CHON = {'east': dict(a=_v(12, [3, 4, 5, 6, 7, 8]), b=_v(11, [3, 4, 5, 6, 7, 8]), c=_v(11, [1, 2, 4, 5, 6, 7]), e=_v(11, [1]) + _v(12, [4, 5, 6, 7, 8]), f=_v(11, [1, 4, 5, 6, 7]), g=_v(11, [1]) + _v(12, [3, 4, 5, 6, 7, 8]), h=_v(11, [1]) + _v(12, [3, 4, 5, 6, 7])),
        'south': dict(a=_v(12, [1, 2, 4, 5, 6, 7, 8]), b=_v(11, [1, 4, 5, 6, 7, 8]), c=_v(11, [1, 2, 4, 5, 6, 7]), e=_v(12, [1, 4, 5, 6, 7, 8]), f=[(11, 1), (11, 4), (12, 5), (12, 7), (11, 8)], g=_v(12, [1, 2, 3, 4, 5, 6, 7]), h=_v(12, [1, 2, 3, 4, 5, 7])),
        'north': dict(a=_v(14, [2, 3, 4, 5, 6, 7, 8]), b=_v(14, [1]) + _v(13, [3, 4, 5, 6, 7]), c=_v(14, [1, 2, 3, 5, 6, 7]), e=_v(11, [3, 4, 5, 6, 7, 8]), f=[(11, 8, 'e')] + _v(14, [4, 5, 6, 7]), g=[(14, k, 'f') for k in (5, 6, 7, 8, 8, 7, 8)], h=[(14, 8, 'f'), (13, 5), (13, 6), (13, 7), (14, 7), (14, 8)])}
LAT = {'south': 'bc'}      # hướng xuống AI để tay bên trái người: lật cho cùng phía với hai hướng kia


@lru_cache(None)
def _bang(h):
    L = []; i = H8.index(h)
    for d in 'abcxyefgh': L += [(d, _o('keoT' if d == 'x' else 'thapT', H8[(i - k) % 8]), False) for k in range(8)] if d in 'xy' else [(d, f'{m.G}{DON}/doan/{(g or [d])[0]}/{h}_{b}/{k:02d}.png', d in LAT.get(h, '')) for b, k, *g in CHON[h][d]]
    return L


def _nguoi(a, tren=False):      # chỉ giữ khối người (khối chạm vùng thân giữa ảnh); tren: đưa bàn chân về đúng độ cao của dáng nhảy (độ cao do máy dựng lo)
    import numpy as np; from scipy import ndimage as nd
    A = np.array(a); L, n = nd.label(A[..., 3] > 0, np.ones((3, 3))); v = np.bincount(L[75:120, 76:100].ravel(), minlength=n + 1); v[0] = 0; A[L != v.argmax()] = 0
    if tren: ys = np.nonzero(A[..., 3].any(1))[0]; A = np.roll(A, tren - ys[-1], 0)
    return Image.fromarray(A)


BANG = {h: [(d, p) for d, p, _ in _bang(h)] for h in HU}

# chiêu 1: đoạn -> [(bản, khung[, 'L' = lật])]; k, l (vòng quay thứ hai) lấy bản khác của d, e; j lấy khung cuối của i; m lấy h của Tứ Diện
_NG = {'k': 'd', 'l': 'e', 'j': 'i'}
_lt = lambda b, ks: [(b, abs(k), 'L') if k < 0 else (b, k) for k in ks]
CHON1 = {'east': dict(a=_v(11, [1, 2, 3, 4, 6, 8]), b=_v(11, [1, 2, 3, 4, 5, 6, 7, 8]), c=_v(12, [1, 2, 3, 4, 5, 6]), d=_v(12, [1, 2, 3, 4, 5, 6]), e=_v(11, [1, 2, 3, 4, 6, 8]), f=_v(11, [1, 2, 3, 4, 5, 7]), k=_v(11, [1, 2, 3, 4, 5]), l=_v(12, [2, 3, 4, 5, 6, 8]), g=_v(11, [1, 2, 3, 4, 5, 6]), h=_v(11, [1, 2, 3, 4, 5, 6, 7, 8]), i=_v(11, [1, 2, 3, 4, 5]), j=_v(11, [6, 7, 8]) + _v(12, [4, 5, 6, 7, 8])),
         'south': dict(a=_v(12, [1, 2, 3, 4, 5, 7]), b=_v(12, [1, 2, 3, 4, 5, 6, 7, 8]), c=_v(11, [1, 2, 3, 4, 5, 7]), d=_lt(12, [1, -2, -3, -5, 7, 8]), e=_lt(12, [1, -2, -3, -4, -6, -8]), f=_lt(11, [-1, -2, 3, 4, 5, 7]), k=_lt(11, [1, -2, -4, -6, 7]), l=_lt(11, [-1, -2, -3, -5, -7, -8]), g=_lt(11, [-1, -2, 3, 4, 5, 7]), h=_v(12, [1, 2, 3, 4, 5, 6, 7, 8]), i=_v(11, [1, 2, 3, 4, 5]), j=_v(11, [6, 7, 8]) + _v(12, [4, 5, 6, 7, 8])),
         'north': dict(a=_v(14, [1, 3, 4, 5, 6, 7]), b=_v(12, [1, 2, 3, 4, 5, 6, 7, 8]), c=_v(14, [2, 3, 4, 5, 6, 7]), d=_v(14, [2, 3, 4, 5, 7, 8]), e=_v(13, [1, 3, 4, 5, 6, 7]), f=_v(13, [1, 2, 3, 4, 6, 7]), k=_v(13, [3, 4, 5, 6, 7]), l=_v(14, [2, 3, 4, 5, 6, 7]), g=_v(13, [1, 2, 3, 4, 5, 6]), h=_v(11, [1, 2, 3, 4, 5, 6, 7, 8]), i=_v(14, [1, 2, 3, 4, 5]), j=_v(14, [6, 7, 8]) + _v(13, [4, 5, 6, 7, 8]))}


@lru_cache(None)
def _bang1(h):
    L = [(d, f'{m.G}{DON1}/doan/{_NG.get(d, d)}/{h}_{b}/{k:02d}.png', bool(l)) for d in 'abcdefklghij' for b, k, *l in CHON1[h][d]]
    return L + [('m', p, l) for d, p, l in _bang(h) if d == 'h']


BANG1 = {h: [(d, p) for d, p, _ in _bang1(h)] for h in HU}


# chiêu 3: đoạn -> [(bộ, đoạn gốc, bản, khung)], khung âm = lật; x = 8 dáng tĩnh quay một vòng
_b3 = lambda bo, d, b, ks: [(bo, d, b, k) for k in ks]
CHON3 = {'east': dict(p=_b3(DON3, 'p', 11, [1, 2, 3, 4, 5]), r=_b3(DON3, 'p', 11, [6, 7, 8]) + _b3(DON3, 'p', 12, [6, 7, 8]), q=_b3(DON3, 'q', 11, [1, 2, 3, 4, 5, 6, 7, 8]), b=_b3(DONJ, 'b', 11, [1, 2, 3, 5]), u=_b3(DONJ, 'c', 11, [1, 2, 3, 5]), f=_b3(DON1, 'f', 11, [1, 2, 3, 4, 5, 7]), d=_b3(DONJ, 'b', 12, [1, 2, 3, 5]), v=_b3(DONJ, 'c', 12, [1, 2, 3, 5]),
                     g=_b3(DON1, 'g', 11, [1, 2, 3, 4, 5, 6]), i=_b3(DON1, 'i', 11, [1, 2, 3, 4, 5])),
         'south': dict(p=_b3(DON3, 'p', 11, [1, 2, 3, 4, 5]), r=_b3(DON3, 'p', 11, [6, 7, 8]) + _b3(DON3, 'p', 12, [6, 7, 8]), q=_b3(DON3, 'q', 11, [1, 2, 3, 4, 5, 6, 7, 8]), b=_b3(DONJ, 'b', 11, [1, 2, 3, 5]), u=_b3(DONJ, 'c', 12, [-2, -3, -5, -8]), f=_b3(DON1, 'f', 11, [-1, -2, 3, 4, 5, 7]), d=_b3(DONJ, 'b', 12, [1, 2, 3, 5]), v=_b3(DONJ, 'c', 11, [-1, -2, -4, -7]),
                      g=_b3(DON1, 'g', 11, [-1, -2, 3, 4, 5, 7]), i=_b3(DON1, 'i', 11, [1, 2, 3, 4, 5])),
         'north': dict(p=_b3(DON3, 'p', 12, [1, 2, 3, 4, 5]), r=_b3(DON3, 'p', 12, [6, 7, 8]) + _b3(DON3, 'p', 11, [6, 7, 8]), q=_b3(DON3, 'q', 12, [1, 2, 3, 4, 5, 6, 7, 8]), b=_b3(DONJ, 'b', 11, [2, 4, 6, 8]), u=_b3(DONJ, 'c', 11, [1, 2, 5, 8]), f=_b3(DON1, 'f', 13, [1, 2, 3, 4, 6, 7]), d=_b3(DONJ, 'b', 12, [2, 4, 5, 6]), v=_b3(DONJ, 'c', 12, [1, 2, 5, 8]),
                      g=_b3(DON1, 'g', 13, [1, 2, 3, 4, 5, 6]), i=_b3(DON1, 'i', 14, [1, 2, 3, 4, 5]))}


@lru_cache(None)
def _bang3(h):
    i = H8.index(h); A = [(d, p, l) for d, p, l in _bang(h) if d in 'ah']; T1 = _bang1(h); L = [('a', p, l) for d, p, l in A if d == 'a'] + [('x', _o('keoT', H8[(i - k - 1) % 8]), False) for k in range(8)]
    c3 = lambda d: [(d, f'{m.G}{bo}/doan/{g}/{h}_{b}/{abs(k):02d}.png', k < 0) for bo, g, b, k in CHON3[h][d]]
    for d in 'prqbufdvg': L += c3(d)
    L += [('h', p, l) for d, p, l in T1 if d == 'h'] + c3('i') + [('j', p, l) for d, p, l in T1 if d == 'j'] + [('m', p, l) for d, p, l in T1 if d == 'm']; return L


BANG3 = {h: [(d, p) for d, p, _ in _bang3(h)] for h in HU}


# chiêu 4: khung chọn đoạn mới (bản, khung); b dùng chung đoạn d (hoặc b) của chiêu 3; y = 8 dáng thapT quay hai vòng; h i j m như chiêu 3
CHON4 = {'east': dict(n=(12, [1, 2, 3, 4, 5, 7]), o=(11, [1, 2, 3, 4, 5]), c=(11, [1, 2, 3, 5, 7, 8]), s=(11, [1, 3, 4, 5, 6]), v=(12, [1, 2, 3, 6]), k=(12, [1, 2, 3, 5, 8]), z=(12, [2, 4, 5, 6, 7]), w=(11, [1, 2, 3, 4, 5, 7, 8])),
         'south': dict(n=(11, [1, 2, 3, 4, 5, 6]), o=(11, [1, 2, 3, 4, 5]), c=(12, [1, 2, 3, 5, 7, 8]), s=(12, [1, 2, 3, 4, 5]), v=(11, [1, 2, 3, 6]), k=(12, [1, 2, 3, 5, 8]), z=(11, [1, 3, 4, 5, 6]), w=(11, [1, 2, 3, 4, 5, 7, 8])),
         'north': dict(n=(11, [1, 2, 3, 5, 6, 7]), o=(12, [1, 2, 3, 4, 5]), c=(12, [1, 2, 3, 4, 6, 8]), s=(11, [2, 3, 4, 5, 6]), v=(11, [1, 2, 4, 7]), k=(12, [1, 3, 4, 5, 8]), z=(12, [2, 3, 4, 5, 6]), w=(11, [1, 2, 3, 4, 5, 7, 8]))}


def _bang4(h):
    i = H8.index(h); B3 = _bang3(h); lay = lambda d: [x for x in B3 if x[0] == d]; moi = lambda d: [(d, f"{m.G}{DON4}/doan/{'s' if d == 'z' else d}/{h}_{CHON4[h][d][0]}/{k:02d}.png", False) for k in CHON4[h][d][1]]
    return lay('a') + moi('n') + moi('o') + moi('c') + moi('s') + moi('v') + lay('b') + [('y', _o('thapT', H8[(i - k - 1) % 8]), False) for k in range(16)] + moi('k') + moi('z') + moi('w') + lay('h') + lay('i') + lay('j') + lay('m')


BANG4 = {h: [(d, p) for d, p, _ in _bang4(h)] for h in HU}


def lam4():
    import numpy as np; from PIL import ImageOps
    for h in HU:
        ra = f'{m.G}{DON4}/lan30/{h}'; os.makedirs(ra, exist_ok=True); [os.remove(f'{ra}/{f}') for f in os.listdir(ra)]; the = Image.open(_o('the', h)).convert('RGBA'); L = [the]; cy = np.nonzero(np.array(the)[..., 3].any(1))[0][-1]; dem = {}
        for d, p, lat in _bang4(h): dem[d] = dem.get(d, 0) + 1; a = _nguoi(Image.open(p).convert('RGBA'), cy if d == 'n' and dem[d] > 2 or d == 'o' and dem[d] < 3 else False); L.append(ImageOps.mirror(a) if lat else a)
        for i, a in enumerate(L + [the]): a.save(f'{ra}/{i:03d}.png')
        print(h, len(L) + 1)


# chiêu 5: hướng của từng đoạn đổi theo nước cờ (tới, phải, lùi, trái); nhìn sang trái = lật gương nhìn sang phải
CHON5 = {'east': dict(a=(11, [1, 2, 3, 4, 5, 7]), b=(12, [1, 2, 3, 4, 5, 7])), 'south': dict(a=(11, [1, 2, 3, 4, 5, 7]), b=(11, [1, 4, 5, 6, 7, 8])),
         'north': dict(a=(12, [5, 4, 3, 2, 1, 0]), b=(12, [2, 3, 5, 6, 7, 8]))}      # a nhìn sau: AI vẽ hở mắt giữa tóc nên lấy đoạn b chạy ngược


def _bang5(h):
    V4 = ('east', 'south', 'west', 'north'); i = V4.index(h); F, R, L_, _t = [V4[(i + k) % 4] for k in range(4)]; g = lambda x: ('east', True) if x == 'west' else (x, False)
    def tu(ten, x, bang, d, ks=None):      # lấy đoạn d của một bảng khung có sẵn, đổi tên thành ten
        v, lat = g(x); A = [(p, l) for e, p, l in bang(v) if e == d]; A = A if ks is None else [A[k] for k in ks]; return [(ten, p, bool(l) != lat) for p, l in A]
    m5 = lambda d: [(d, f"{m.G}{DON5}/doan/{'b' if h == 'north' else d}/{h}_{CHON5[h][d][0]}/{k:02d}.png", False) for k in CHON5[h][d][1]]
    tinh = lambda ten, dang, x0, n, chieu=-1: [(ten, _o(dang, H8[(H8.index(x0) + chieu * (k + 1)) % 8]), False) for k in range(n)]
    jv = lambda: [('w', f'{m.G}{DONJ}/doan/a/{h}_11/{k:02d}.png', False) for k in (7, 6, 5, 4, 2, 1)]
    A = m5('a'); r = [('r', A[-1][1], False)] * 3
    return A + r + m5('b') + tu('c', F, _bang, 'c', [2, 3, 4, 5]) + tinh('x', 'keoT', F, 6) + tu('d', R, _bang, 'a', [4, 5, 6, 5] if R == 'north' or R == 'south' else [3, 4, 5, 4]) + tu('e', R, _bang4, 'v', [2, 3]) + tu('f', R, _bang3, 'b') + tinh('y', 'thapT', R, 2, 1) \
        + tu('n', L_, _bang4, 'n') + tu('k', L_, _bang, 'f') + tu('p', L_, _bang, 'g', [1, 2]) + tinh('q', 'thapT', L_, 12) + tu('u', h, _bang4, 'k') + tu('h', h, _bang4, 'k', [4, 4, 4]) + tu('z', h, _bang4, 'z') + tu('v', h, _bang4, 'v') + jv()


BANG5 = {h: [(d, p) for d, p, _ in _bang5(h)] for h in HU}


def lam5():
    import numpy as np; from PIL import ImageOps
    for h in HU:
        ra = f'{m.G}{DON5}/lan30/{h}'; os.makedirs(ra, exist_ok=True); [os.remove(f'{ra}/{f}') for f in os.listdir(ra)]; the = Image.open(_o('the', h)).convert('RGBA'); L = [the]; cy = np.nonzero(np.array(the)[..., 3].any(1))[0][-1]; dem = {}
        for d, p, lat in _bang5(h): dem[d] = dem.get(d, 0) + 1; a = _nguoi(Image.open(p).convert('RGBA'), cy if d == 'n' and dem[d] > 2 or d == 'k' and dem[d] < 3 else False); L.append(ImageOps.mirror(a) if lat else a)
        for i, a in enumerate(L + [the]): a.save(f'{ra}/{i:03d}.png')
        print(h, len(L) + 1)


# chiêu 2 Thiên Địa Quy Nhất: khung chọn (bản, khung) của các đoạn mới; D = d chạy ngược, C = d; m, t, w, T giữ khung cuối đoạn trước; x = dáng thấp tĩnh
_g2 = lambda d, b, ks: [(d, b, k) for k in ks]
CHON2B = {'east': dict(a=_g2('a', 12, [1, 2, 3, 4, 5, 6, 7]), b=_g2('b', 11, [1, 2, 3, 4, 5, 6, 7]), c=_g2('c', 12, [1, 2, 3, 4, 6, 8]), d=_g2('d', 12, [1, 2, 3, 5, 6, 8]), e=_g2('e', 12, [1, 2, 3, 4, 5, 6, 8])),
          'south': dict(a=_g2('a', 11, [1, 2, 3, 4, 5, 6, 7]), b=_g2('b', 11, [1, 2, 3, 4, 5, 6, 7]), c=_g2('c', 12, [1, 2, 3, 4, 6, 8]), d=_g2('d', 12, [1, 2, 3, 5, 6, 8]), e=_g2('e', 12, [1, 2, 3, 4, 5, 6, 8])),
          'north': dict(a=_g2('e', 12, [5, 6]) + _g2('a', 12, [6, 7, 8, 8, 8]), b=_g2('e', 12, [5, 6]) + _g2('b', 12, [5, 6, 6, 7, 8]), c=_g2('c', 12, [1, 4, 5, 6, 7, 8]), d=_g2('d', 12, [3, 4, 5, 6, 7, 8]), e=_g2('e', 12, [1, 2, 3, 4, 6, 7, 8]))}      # hướng lên tránh khung băng đô trông như mắt


@lru_cache(None)
def _bang2b(h):
    fr = lambda d, b, k: f"{m.G}{DON2}/doan/{d}/{h}_{b}/{k:02d}.png"; dg = lambda d: [(d, fr(*x), False) for x in CHON2B[h][d]]; doi = lambda ten, d, n: [(ten, fr(d, CHON2B[h][d][-1][1], (8, 7)[i // 2 % 2]), False) for i in range(n)]
    d_ = [p for _, p, _ in dg('d')]; return dg('a') + doi('m', 'a', 9) + dg('b') + doi('t', 'b', 8) + dg('c') + dg('d') + [('D', p, False) for p in d_[::-1]] + [('C', p, False) for p in d_] + [('w', d_[-1], False)] * 3 + [('x', _o('thapT', h), False)] * 8 + dg('e') + doi('T', 'e', 10)


BANG2B = {h: [(d, p) for d, p, _ in _bang2b(h)] for h in HU}


# bản đấu tay đôi: ghép từ các đoạn đã có; từ U anh ở sau lưng đối thủ nên lấy khung hướng ngược lại (ngang thì lật)
def _bang2c(h):
    h2 = {'east': 'east', 'south': 'north', 'north': 'south'}[h]; B2, B3 = {k: _bang2b(k) for k in {h, h2}}, {k: _bang3(k) for k in {h, h2}}; i = H8.index(h); q = h == 'east'
    l = lambda ten, d, bo, hh, n=None, x=False: [(ten, p, bool(f) != x) for e, p, f in bo[hh] if e == d][-n if n else None:]; xo = lambda ten, d: [(ten, _o(d, H8[(i - k - 1) % 8]), False) for k in range(8)]
    L = l('A', 'a', B3, h, 6) + xo('x', 'keoT') + l('E', 'e', B2, h) + l('c', 'c', B2, h) + l('d', 'd', B2, h) + xo('y', 'thapT') + l('u', 'u', B3, h) + l('f', 'f', B3, h) + l('b', 'b', B3, h) + l('v', 'v', B3, h) + l('F', 'f', B3, h) + l('B', 'd', B3, h)
    L += [('w', L[-1][1], L[-1][2])] * 4 + l('U', 'u', B3, h2, x=q) + l('g', 'g', B3, h2, x=q) + l('i', 'i', B3, h2, x=q) + l('j', 'j', B3, h2, x=q)[:3] + l('e', 'e', B2, h2, x=q); b = [p for d, p, _ in B2[h2] if d == 'b']
    return L + [('T', b[k], q) for k in (6, 5, 4, 5, 6, 5, 4, 5, 6, 5, 4, 5)]


BANG2C = {h: _bang2c(h) for h in HU}


def lam2c():
    for h in HU:
        ra = f'{m.G}kn2_thien_dia2/lan30/{h}'; os.makedirs(ra, exist_ok=True); [os.remove(f'{ra}/{f}') for f in os.listdir(ra)]; L = [Image.open(_o('the', h)).convert('RGBA')]
        for _, p, f in _bang2c(h): a = _nguoi(Image.open(p).convert('RGBA')); L.append(a.transpose(Image.FLIP_LEFT_RIGHT) if f else a)
        L.append(L[-1])
        for i, a in enumerate(L): a.save(f'{ra}/{i:03d}.png')
        print(h, len(L))


def lam2b():
    for h in HU:
        ra = f'{m.G}{DON2}/lan30/{h}'; os.makedirs(ra, exist_ok=True); [os.remove(f'{ra}/{f}') for f in os.listdir(ra)]; the = Image.open(_o('the', h)).convert('RGBA'); L = [the] + [_nguoi(Image.open(p).convert('RGBA')) for _, p, _ in _bang2b(h)]; L.append(L[-1])
        for i, a in enumerate(L): a.save(f'{ra}/{i:03d}.png')
        print(h, len(L))


def lam3():
    from PIL import ImageOps
    for h in HU:
        ra = f'{m.G}{DON3}/lan30/{h}'; os.makedirs(ra, exist_ok=True); [os.remove(f'{ra}/{f}') for f in os.listdir(ra)]; the = Image.open(_o('the', h)).convert('RGBA'); L = [the]
        for d, p, lat in _bang3(h): a = _nguoi(Image.open(p).convert('RGBA')); L.append(ImageOps.mirror(a) if lat else a)
        for i, a in enumerate(L + [the]): a.save(f'{ra}/{i:03d}.png')
        print(h, len(L) + 1)


def lam1():
    from PIL import ImageOps
    for h in HU:
        ra = f'{m.G}{DON1}/lan30/{h}'; os.makedirs(ra, exist_ok=True); [os.remove(f'{ra}/{f}') for f in os.listdir(ra)]; the = Image.open(_o('the', h)).convert('RGBA'); L = [the]
        for d, p, lat in _bang1(h): a = _nguoi(Image.open(p).convert('RGBA')); L.append(ImageOps.mirror(a) if lat else a)
        for i, a in enumerate(L + [the]): a.save(f'{ra}/{i:03d}.png')
        print(h, len(L) + 1)


def lam():
    from PIL import ImageOps
    for h in HU:
        ra = f'{m.G}{DON}/lan30/{h}'; os.makedirs(ra, exist_ok=True); [os.remove(f'{ra}/{f}') for f in os.listdir(ra)]; the = Image.open(_o('the', h)).convert('RGBA'); L = [the]
        cy = Image.open(_o('nhayT', h)).getbbox()[3] - 1; ne = nf = 0
        for d, p, lat in _bang(h):
            a = Image.open(p).convert('RGBA'); ne += d == 'e'; nf += d == 'f'; a = _nguoi(a, cy if d == 'e' and ne > (h != 'north') or d == 'f' and nf < 3 else False); L.append(ImageOps.mirror(a) if lat else a)
        for i, a in enumerate(L + [the]): a.save(f'{ra}/{i:03d}.png')
        print(h, len(L) + 1)


if __name__ == '__main__':
    a = sys.argv
    if a[1] == 'gen':
        ds = a[3].split(','); hs = a[4].split(',') if len(a) > 4 else HU; bs = [int(x) for x in a[5].split(',')] if len(a) > 5 else [11, 12]; mat = dict(m.MAT)
        for nhom in ([d for d in ds if d not in XOAY], [d for d in ds if d in XOAY]):
            m.MAT = {h: '' for h in H8} if nhom and nhom[0] in XOAY else mat
            with ThreadPoolExecutor(20) as ex: list(ex.map(lambda v: m.mot(a[2], *v), [(d, h, b) for d in nhom for h in ([XOAY[d]] if d in XOAY else hs) for b in bs]))
    elif a[1] == DON: lam()
    elif a[1] == DON1: lam1()
    elif a[1] == DON2: lam2b()
    elif a[1] == 'kn2_thien_dia2': lam2c()
    elif a[1] == DON3: lam3()
    elif a[1] == DON4: lam4()
    elif a[1] == DON5: lam5()
    elif a[1] == 'bang': m.bang(a[2], a[3], a[4])
    elif a[1] == 'dang':
        ds = a[2].split(',')
        with ThreadPoolExecutor(6) as ex: list(ex.map(m.dang, ds))
        if len(a) > 3: m.xem_dang(ds, a[3])
    elif a[1] == 'dang8':
        for t in a[2].split(','): dang8(t)
        xem8(a[2].split(','), a[3])
    elif a[1] == 'riu':
        with ThreadPoolExecutor(4) as ex: list(ex.map(riu, [int(x) for x in a[2].split(',')]))
