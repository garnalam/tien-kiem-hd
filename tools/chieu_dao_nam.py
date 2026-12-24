"""5 chiêu (phím 1-5) của Hỏa đại đao nam Chu Dã: tạo dáng, gen chuyển động, chọn khung. Dùng lại máy của trượng nam (tools/chieu_truong_nam.py), chỉ đổi nhân vật, dáng, lời.
Cận chiến, nặng, dữ, càng đau càng đánh mạnh. Truyện: docs/truyen_nhan_vat/vung_hoa.md (nô lệ đấu trường, xích chung với Chín Mươi Chín, đao sứt lưỡi móc gãy binh khí địch).
   python tools/chieu_dao_nam.py dang keoN,quayN [ảnh xem]   |   dang8 keoN [ảnh xem]   |   gen kn1_xich_lua a,b [hướng] [bản]   |   bang kn1_xich_lua a <ảnh>   |   kn1_xich_lua
1. Xích Lửa (kn1_xich_lua, user chọn phác B 20/12): xích nô lệ năm xưa móc vào cán đao; quay đao trên đầu rồi quăng ra, người xoay theo như ném búa tạ, lưỡi đao bay sát đất quét vòng lửa quanh người, giật xích bắt đao, dộng cán xuống đất.
   Dáng không có đao trong tay (quayN, keoN, giatN): đao và xích vẽ riêng (tools/vfx_xich_lua.py), lúc dựng xoay theo vòng."""
import os, re, subprocess, sys; import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chieu_truong_nam as m
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
ai = m.ai
H8 = ('east', 'south-east', 'south', 'south-west', 'west', 'north-west', 'north', 'north-east')

m.G = 'gen_ai/don_moi/hoa_dai_dao/'; m.GOC = open(m.G + 'cam_id.txt').read().strip()[:36]
NG_ = ' Same young man, same face, spiky dark red hair in a high ponytail, red headband, cream fur collar, dark red and gold armour, dark red cape with flame-shaped orange hem, same body size. '
CO = 'Exactly one guandao, the same one: long dark red pole, gold dragon collar with red tassel, big broad curved plain silver blade with a chipped back edge, same size. Nothing on his back. Empty background, no fire, no effects.'
KO = 'The guandao is completely gone: no weapon anywhere, only his bare fists. A short dark iron chain is wound around each of his forearms like a bracer. Nothing on his back. Empty background, no fire, no effects.'
CO_DAO = {'thuN', 'vungN', 'batN', 'dongN', 'vung2N', 'bat2N', 'dong2N', 'saoN', 'nhunN', 'bayN'}      # vungN, batN, dongN: lưỡi đao chạm mép ảnh bị cụt, bỏ; quayN nắm tay quá to, bỏ
m.DANG = {
    'vungN': 'He swings the weapon up: wide stance, one arm raised straight up high above his head, the fist holding the very butt end of the long pole, the whole guandao lying almost horizontally in the air above his head with the big blade far out to one side, other arm stretched low for balance, fierce face uncovered.',
    'quayN': 'Whirling something heavy overhead: wide strong stance, knees bent, one arm raised straight up high above his head with a closed fist, the other arm stretched out low to the side for balance, chest open, cape lifted by the wind, fierce eyes looking ahead, face uncovered.',
    'keoN': 'Hammer thrower in the middle of his spin: both arms stretched straight out in front of him at waist height, both fists closed together holding on to something very heavy, his whole body leaning far backward against the pull, knees deeply bent, heels dug into the ground, cape and ponytail flying behind, teeth clenched, face uncovered.',
    'giatN': 'Yanking with all his strength: deep wide stance, body twisted and turned back, both closed fists pulled in hard to his hip, one elbow far behind him, front leg braced straight, head looking ahead, cape whipping around, teeth clenched, face uncovered.',
    'quay2N': 'Whirling something heavy overhead: wide strong stance, knees bent, one arm raised with a bent elbow, its small closed fist just above the top of his head, the arm covered by his dark red sleeve and gold armour, the other arm stretched out low to the side for balance, hands small as before, cape lifted by the wind, fierce eyes looking ahead, face uncovered.',
    'vung2N': 'He swings the weapon up: wide stance, both arms raised, the small fists holding the middle of the long pole just above his head, the guandao slanted above his head, big blade up at one side, the whole weapon from the butt end to the tip of the blade completely inside the picture with empty margin, compact, fierce face uncovered.',
    'bat2N': 'Catching his weapon out of the air: compact pose, one arm bent, the hand gripping the pole close below the gold collar beside his shoulder, the guandao strongly slanted across his body, blade tip just above his head, butt end low behind him near the ground, the whole weapon completely inside the picture with empty margin, other fist at his hip, cape blown up, proud fierce face uncovered.',
    'dong2N': 'He has just slammed the butt end of the pole down on the ground: very low wide heavy stance, both hands gripping the guandao in front of him, the pole slanted forward, butt end on the ground between his feet, the big blade pointing forward and up at head height in the direction he faces, the whole weapon completely inside the picture with empty margin, cape and hair blown upward by the shock, dignified fierce face uncovered.',
    'batN': 'Catching his weapon out of the air: he stands tall on his toes, one arm raised high, the hand gripping the middle of the long pole, the guandao upright and slightly slanted beside him with the big blade high above his head, other fist at his hip, cape blown up, proud fierce face uncovered.',
    'dongN': 'He has just slammed the butt end of the pole down on the ground: very low wide heavy stance, one hand gripping the guandao which stands exactly upright beside him, big blade above his head height, butt end on the ground next to his front foot, other fist clenched behind, cape and hair blown upward by the shock, dignified fierce face uncovered.',
    # chiêu 2 Múa Hoa Đao: thân người tay không (đao thật xoay bằng code theo tay), chỉ thế kết cầm đao
    'theT': 'Exactly the same pose as now, feet, knees, arms and hands in the same places, both hands still closed as if holding a thick pole, only the weapon is removed.',
    'hoaN': 'Twirling a pole in front of his chest: knees bent, light confident stance, one foot forward, both small fists held close together in front of the middle of his chest with bent elbows, wrists crossed, shoulders relaxed, cape swinging, calm fierce face uncovered.',
    'lungN': 'Passing something behind his back while turning: knees bent, long step, torso twisted, one arm folded behind his waist at the small of his back, the other arm stretched out wide to the side at waist height with a half open hand, cape swirling, face uncovered.',
    'coN': 'Martial dance pose: knees bent, torso leaning forward, neck and upper back lowered, both arms spread wide open to the sides like eagle wings with open palms, looking ahead with fierce calm eyes, cape lifted behind him, face uncovered.',
    'thuN': 'Final martial pose: low wide bow stance, one hand behind him holding the guandao slanted diagonally behind his back, butt end above his rear shoulder, the big blade low near the ground in front of his front knee, the other open palm pushed forward at chest height, the whole weapon completely inside the picture with empty margin, calm and deadly, face uncovered.',
    'trenN': 'Holding something up above his head with both hands: wide strong stance, knees bent, both arms stretched straight up, both small fists touching each other above the top of his head, higher than his ponytail, forearms visible on both sides of his head, hands small as before, cape lifted by the wind, fierce eyes looking ahead, face uncovered.',
    'trenM': 'One arm stretched completely straight up to the sky: wide strong stance, knees bent, the elbow locked straight, the small closed fist high above the top of his head, higher than his ponytail, hand small as before, the other arm stretched out low to the side for balance, cape lifted by the wind, fierce eyes looking ahead, face uncovered.',
    'tren2N': 'Exactly the same pose as now, both arms straight up above his head, only two changes: both fists are much smaller, half the size, small chibi fists pressed together, and both arms are fully covered by dark red sleeves with gold cuffs, no bare skin on the arms.',
    'tren3N': 'Exactly the same pose as now, arms up above his head, but the hands are tiny closed fists, crossed at the wrists at one single point right above his head, the arms slim and covered by dark red sleeves with leather bracers.',
    'quyN': 'Down on one knee after taking heavy blows: back bent, head lowered, hair hiding his eyes, one bent arm raised in front of his chest with a closed fist as if leaning on a tall staff, the other fist pressed on the ground beside his knee.',
    'gamR': 'He roars to the sky: wide powerful stance, chest pushed out, head thrown back, mouth wide open, both arms thrown wide open to the sides at shoulder height, both hands closed into fists.',
    'cuongR': 'Berserk fighting stance: wide low stance, whole body leaning forward like a predator, one closed fist low behind his hip, the other arm in front of him bent with open clawed fingers, fierce clenched teeth.',
    'gioR': 'Winding up for a savage blow: body twisted back, weight on the back leg, both closed fists together raised high above and behind his back shoulder, elbows bent, front foot lifting, eyes fixed ahead.',
    'chemR': 'The end of a savage downward cut: deep long lunge forward, torso thrown forward over the front knee, both arms stretched down in front of him, both closed fists together at knee height in front, cape flying up behind.',
    'quetR': 'A savage one-handed backhand sweep: long step forward, hips twisted, one arm stretched straight out forward at waist height with a closed fist, the other fist pulled back beside his ribs, cape whirling.',
    'gam2R': 'Same roaring pose, same arms. Only the cape changes: from the middle of his back down the whole cape is now a big roaring stream of real fire, yellow at the bottom and deep red above, long flame tongues flying out wide behind him and to both sides, reaching beyond his legs.',
    'cuong2R': 'Berserk fighting stance, turned exactly the same way as now: knees bent very deeply, back bent, torso leaning far forward over the front foot, head pushed forward and low, one closed fist low behind his hip, the other arm hanging in front with open clawed fingers, clenched teeth.',
    'gio2R': 'Winding up for a savage blow, turned exactly the same way as now: deep stance with the weight on the back leg, shoulders twisted, both closed fists held together beside his back hip on one side of the body, elbows bent, chin low, eyes fixed ahead.',
    'chem2R': 'The end of a savage forward blow, turned exactly the same way as now and looking the same way as now: long deep lunge with the front knee bent and the back leg stretched, torso thrown forward, both arms stretched out in front of him with both closed fists together at belly height.',
    'quet2R': 'A savage rising backhand sweep, turned exactly the same way as now: long step forward, one arm stretched forward and up with a closed fist at head height, the other fist pulled back beside his ribs, chest open, shouting.',
    'chayR': 'Sprinting at full speed, turned exactly the same way as now: caught in the middle of a long running stride, torso leaning far forward, front knee lifted high, back leg stretched out behind pushing off the ground, one closed fist held low behind his hip as if dragging something heavy, the other bent arm swinging in front, flaming ponytail and flaming cape streaming straight back, clenched teeth.',
    # chiêu 4 Rồng Thức Giấc: thân tay không, đao gắn bằng code
    'giuN': 'Calm strong guard, turned exactly the same way as now: wide low stance, both arms bent in front of him at chest height as if holding a thick horizontal pole, the two small closed fists apart from each other, one in front of each side of his chest, chin slightly lowered, fierce calm eyes, cape hanging.',
    'gio4N': 'Winding up for a huge swing, turned exactly the same way as now: deep stance with the weight on the back leg, shoulders twisted, both small closed fists held together beside his back hip on one side of the body, elbows bent, chin low, eyes fixed ahead.',
    'quet4N': 'The end of a huge low horizontal swing, turned exactly the same way as now and looking the same way as now: very low wide stance, both knees deeply bent, torso leaning forward, both arms stretched out in front of him with both small closed fists together at belly height, cape whirling behind.',
    'hat4N': 'The end of a huge rising swing, turned exactly the same way as now and looking the same way as now: stretched up tall on the front foot, back arched, both arms stretched forward and up in front of him, both small closed fists together at the height of the top of his head, shouting, cape and ponytail whipping up.',
    'dam4N': 'The end of a mighty two-handed thrust, turned exactly the same way as now and looking the same way as now: very long deep lunge, front knee bent, back leg completely stretched, torso leaning into it, both arms driven straight forward at chest height, the two small closed fists close together in front of him, teeth clenched, cape flying straight back.',
    # chiêu 5 Thiết Kỵ Lửa: huýt sáo, bật nhảy lên lưng ngựa (trên ngựa: tools/ngua_lua.py)
    'saoN': 'Whistling loudly for his horse: standing relaxed and confident with feet apart, chest out, one arm bent with two fingers of that small hand at his lips, cheeks slightly puffed, whistling; the other hand holds the guandao upright beside him, butt end on the ground, blade beside and above his head, the whole weapon completely inside the picture, cape and ponytail lifted by the wind, proud calm eyes looking ahead.',
    'nhunN': 'Coiling to jump: knees deeply bent, body low and leaning forward on the balls of his feet, one hand holding the guandao slanted behind him with the blade low, the other arm stretched back, head up, eyes looking ahead, the whole weapon completely inside the picture.',
    'bayN': 'Leaping high in the air to mount a horse: body in the air, both knees pulled up and legs spread wide apart astride as if about to land in a saddle (no horse), one hand reaching forward and down, the other arm holding the guandao slanted up behind his shoulder, blade high, cape and ponytail flying up behind, fierce joyful face, the whole weapon completely inside the picture.',
    'thuT': 'Exactly the same pose as now, same low wide bow stance, same open palm pushed forward, the other closed fist behind his back, only the weapon is removed.',
}
m.TU['thuT'] = 'thuN'
for _t in ('cuongR', 'gioR', 'chemR', 'quetR', 'gam2R'): m.TU[_t] = 'gamR'
for _t in ('cuong2R', 'gio2R', 'chem2R', 'quet2R', 'chayR'): m.TU[_t] = 'gam2R'
CHAY = 'He is burning with rage: the tips of his ponytail and the whole lower half of his cape have turned into real living bright orange flames streaming upward, glowing orange lava cracks on his bare forearms, glowing orange eyes. No weapon anywhere, only his bare fists. Nothing on his back. Empty background, no fire on the ground, no other effects.'
m.TU['tren2N'] = m.TU['tren3N'] = 'trenN'
m.MAT = {'east': 'His face stays in side profile looking to the right.', 'south': 'He faces the viewer, his face is never covered.', 'north': 'Seen from behind, his face is not visible.'}
m.NGUOI = 'a chibi young man with spiky dark red hair in a high ponytail, red headband, cream fur collar, dark red and gold armour, dark red cape with orange flame hem'


_o = m.o_lon


def o_lon(ten, h):      # ten@huong = lấy dáng ở hướng khác (xoay người); khoa/v_* = ảnh đã vá mũi đao bị cụt
    if '@' in ten: ten, h = ten.split('@')
    p = f'{m.G}khoa/v_{ten}_{h}.png'; return p if os.path.exists(p) else _o(ten, h)


def va(a):      # vá mũi đao bị cụt ở mép trên: dán vào khung 176 rồi nhờ PixelLab vẽ nốt phần ngọn
    ten, h = a; p = _o(ten, h); x = np.array(Image.open(p))[..., 3]; c = np.nonzero(x[44:48].any(0))[0]; x0, x1 = int(c.min()), int(c.max())
    r = ai.mcp('inpaint_image', dict(image_url=ai.tai_len(p), description='the sharp pointed tip of a big curved silver guandao blade with light steel edge and dark outline, the blade tapers smoothly to one point, transparent background around it, nothing else', mask_x=x0 - 7, mask_y=31, mask_width=x1 - x0 + 15, mask_height=18, no_background=True, seed=5))
    i = re.search(r'job_id"?\W+([0-9a-f-]{36})', r)
    if not i: print(ten, h, r[:300]); return
    ai.cho_xong(i.group(1), f'{m.G}khoa/v_{ten}_{h}' + '{}.png', 1); os.replace(f'{m.G}khoa/v_{ten}_{h}0.png', f'{m.G}khoa/v_{ten}_{h}.png'); print('va', ten, h, flush=True)


m.o_lon = o_lon
m.SACH = 'Only his body and clothes exist: no weapon, no fire, no light arcs, no motion lines, no ground, empty background.'
SACH_D = 'There is exactly one guandao, always the same length, shape and plain silver blade. Only his body, clothes and the guandao exist: no fire, no light arcs, no trail, no ground, empty background.'
_N = 'He stays at the same spot in the picture, no ground is drawn, no motion lines. '
_D1 = {'a': ('the', 'vung2N', 12, ['he pulls the guandao back low beside him, then heaves the huge weapon up above his head with both arms in one powerful swing.', 'with a heavy step he swings the guandao up from below and lifts it high above his head, cape flying.']),
       'b': ('quay2N', 'quay2N', 8, ['slow breathing stance with empty bare fists: the raised fist rocks gently around beside his head, shoulders, hips and cape sway softly with it.', 'calm idle: both empty fists stay in place, the raised fist moves in one tiny circle, his knees bend and straighten a little, cape and ponytail swing.']),      # bản 12 khung: AI tự vẽ gậy vào tay, bỏ
       'c': ('quay2N', 'keoN', 8, ['he throws the whirling arm forward and both fists come together in front of him as he leans far back against a sudden heavy pull.', 'his raised fist swings down and forward, the other hand joins it, and his body leans backward, heels digging in.']),
       'f': ('keoN', 'giatN', 8, ['he twists his whole body and yanks both fists back hard to his hip.', 'with a roar he pulls both fists back to his side in one explosive jerk.']),
       'g': ('giatN', 'quay2N', 8, ['he straightens up and throws one arm up above his head to catch something.', 'he springs up from the deep stance, his fist shooting up above his head.']),
       'h': ('vung2N', 'dongN', 12, ['he swings the guandao upright and slams its butt end straight down onto the ground beside him, dropping into a very low heavy stance.', 'he turns the weapon vertical and drives the pole down with his whole weight, cape thrown up by the shock.']),
       'i': ('dongN', 'dongN', 8, ['he holds the heavy stance without moving, only cape, ribbons and hair flutter.', 'the pose stays exactly the same like a statue, only cape, ribbons and hair move in hot wind.']),
       'j': ('dongN', 'the', 12, ['he rises calmly, lifts the guandao off the ground and lowers it diagonally in front of him into his ready stance.', 'he stands up slowly and the guandao sinks back into his usual two-handed guard.'])}
m.DOAN = {}; m.RIENG = {}
for _d, (_a, _b, _n, _ms) in _D1.items():
    m.DOAN[('kn1_xich_lua', _d)] = (_a, _b, _n, [])
    for _h in ('east', 'south', 'north'): m.RIENG[('kn1_xich_lua', _d, _h)] = [_N + x + {'east': '', 'south': ' He keeps facing the viewer.', 'north': ' Seen only from behind the whole time, his face is never visible.'}[_h] for x in _ms]
# xoay người kiểu ném búa tạ: 4 góc phần tư theo chiều kim đồng hồ trên màn hình, dùng chung cho mọi hướng
for _d, _a, _b in (('e1', 'east', 'south'), ('e2', 'south', 'west'), ('e3', 'west', 'north'), ('e4', 'north', 'east')):
    m.DOAN[('kn1_xich_lua', _d)] = (f'keoN@{_a}', f'keoN@{_b}', 8, [f'{_N}Hammer thrower spin: leaning back with both fists stretched out in front of him, he turns his whole body smoothly from facing {x} to facing {y}, small quick steps of his feet, cape and ponytail swinging out.' for x, y in [({'east': 'right', 'south': 'the viewer', 'west': 'left', 'north': 'away'}[_a], {'east': 'right', 'south': 'the viewer', 'west': 'left', 'north': 'away'}[_b])] * 2])
CO_DAO_D = set('ahij')
# chiêu 2 Múa Hoa Đao: thân múa tay không; đao xoay bằng code (gif_chieu_dao_nam.py mua_dao)
_M = 'Skilled martial arts dance, agile and powerful, empty bare hands, no ground is drawn, no motion lines. '
_D2 = {'a': ('theT', 'hoaN', 8, ['he sinks low with a springy step and both fists sweep up together in front of his chest.', 'he bends his knees, steps in, and his hands come together before his chest with a quick roll of the wrists.']),
       'b': ('hoaN', 'hoaN', 12, ['both fists roll quickly around each other in front of his chest in a figure eight, shoulders and hips swinging left and right, light springy steps, cape swinging.', 'his two fists circle each other fast before his chest, his torso leaning left then right with each circle, knees bouncing, ponytail and cape swinging.']),
       'c': ('hoaN', 'lungN', 8, ['he twists his torso strongly, one arm sweeping behind his waist and the other flying wide open to the side, cape whirling.', 'a quick twist of the hips: one hand goes behind his back, the other arm opens wide, long step forward.']),
       'd': ('lungN', 'coN', 8, ['he ducks low with his head and shoulders forward while both arms swing open like wings.', 'he bows his upper body down and forward in one wave, arms opening wide to both sides, cape flying up.']),
       'e': ('coN', 'coN', 12, ['with arms spread wide like wings his upper body dips low and rolls around in a circle from one side to the other and back up, knees bending deeply, cape sweeping.', 'arms wide open, he ducks his head very low, sways his shoulders in a big circle and rises again, light on his feet.']),
       'f': ('coN', 'quay2N', 8, ['he springs up from the crouch, one fist rising above his head, the other arm stretched low for balance.', 'he straightens with a bounce and throws one arm up above his head.']),
       'h': ('quay2N', 'thuT', 8, ['he drops sharply into a low wide bow stance, the raised arm sweeping down behind his back, the other open palm pushing forward.', 'one sharp stop: he sinks low, one fist goes behind his back and the other palm strikes forward.']),
       'k': ('coN', 'tren2N', 8, ['he springs up from the crouch and both arms swing up until his two fists meet high above his head.', 'he rises with one strong push of the legs, both empty fists lifting together straight up above his head.']),
       'l': ('tren2N', 'thuT', 8, ['he drops sharply into a low wide bow stance, both raised arms come down: one fist behind his back, the other open palm pushing forward.', 'one sharp stop: he sinks low, his arms swing down, one fist goes behind his back and the other palm strikes forward.']),
       'i': ('thuT', 'thuT', 8, ['he holds the low stance completely still like a statue, only cape, ribbons and ponytail settle in the wind.', 'the pose stays exactly the same, only cloth and hair flutter gently.']),
       'j': ('thuT', 'theT', 8, ['he rises calmly from the low stance and both hands come back in front of him into his ready guard.', 'he stands up slowly and returns to his usual guard.'])}
for _d, (_a, _b, _n, _ms) in _D2.items():
    m.DOAN[('kn2_mua_dao', _d)] = (_a, _b, _n, [])
    for _h in ('east', 'south', 'north'): m.RIENG[('kn2_mua_dao', _d, _h)] = [_M + x + {'east': '', 'south': ' He keeps facing the viewer.', 'north': ' Seen only from behind the whole time, his face is never visible.'}[_h] for x in _ms]
# hướng lên, bản 13-14: bản 11-12 AI tự quay mặt lại, da trắng bệch -> lời thật êm, cấm quay người
_E = 'Very slow and small calm movement. We see only his back and the back of his head the whole time, his feet stay in place, he never turns, his face is never visible. No motion lines, empty hands: '
for _d, _ms in {'a': ['he bends his knees a little deeper and his elbows close in, cape swings softly left and right.', 'he sinks slightly into his knees, shoulders drop, cape and ribbons sway.'],
                'b': ['his shoulders and hips sway gently from side to side, knees bouncing lightly, the cape swings left, then right, ponytail swaying.', 'he rocks his weight from the left foot to the right foot and back, cape hem swinging wide to each side.'],
                'h': ['he lowers into a wider stance, both arms come down, cape settles.', 'he sinks calmly into a low wide stance, the raised arm lowers behind his back, cape falling.'],
                'k': ['he rises from the crouch and lifts both arms straight up above his head, cape falling down his back.', 'he stands up, both fists lifting together above his head.'],
                'l': ['he sinks into a low wide stance and lowers both arms, cape settling.', 'he bends his knees deeply while his arms come down to his sides and behind his back, cape falling.'],
                'i': ['only the cape hem, the ribbons and the ponytail flutter in a soft wind, the body is still like a statue.', 'he breathes quietly, the cape ripples gently.'],
                'j': ['he straightens his knees a little and stands at ease, cape settling.', 'he rises slightly and relaxes, the cape hangs down again.']}.items(): m.RIENG[('kn2_mua_dao', _d, 'north')] = [_E + x for x in _ms]
# chiêu 3 Đốt Máu (user chọn C 20/12): quỳ, gầm lên hóa lửa, ba nhát cuồng; thân tay không, đao nung đỏ gắn vào nắm tay bằng code
_R = 'Empty fists, no weapon, no ground is drawn, no motion lines, no light arcs. '
SACH_R = 'Only his body, his burning ponytail and his burning cape exist; their flames keep flickering all the time. No weapon, no slash arcs, no motion lines, no ground, empty background.'
_D3 = {'a': ('theT', 'quyN', 8, 'he staggers and sinks heavily down on one knee, head dropping, one fist on the ground.'),
       'b': ('quyN', 'quyN', 8, 'kneeling, his shoulders heave with heavy breaths, his fists tremble with held back rage, head stays low.'),
       'c': ('quyN', 'gam2R', 8, 'he rises from his knee with a violent burst of power, throws both arms wide open and roars; his ponytail and cape catch fire and become streaming flames.'),
       'd': ('gam2R', 'gam2R', 8, 'he keeps roaring with arms wide open, chest shaking with the force, the flames of hair and cape blazing up higher and higher and settling.'),
       'e': ('gam2R', 'cuong2R', 8, 'he lowers his arms and bends forward into a crouching predator stance, flames streaming.'),
       'f': ('cuong2R', 'cuong2R', 12, 'he holds the berserk stance, breathing heavily, shoulders rising and falling, clawed fingers flexing, flames of hair and cape flickering.'),
       'g': ('cuong2R', 'gio2R', 8, 'he twists his hips and pulls both fists back beside his hip, coiling for a huge blow.'),
       'h': ('gio2R', 'chem2R', 8, 'he explodes forward with a savage two-handed swing from his hip to the front, long lunge, flames streaming behind him.'),
       'k': ('chem2R', 'quet2R', 8, 'without stopping he steps in and rips one arm upward and forward in a savage backhand, the other fist pulled back.'),
       'l': ('quet2R', 'gio2R', 8, 'he brings the raised fist down and back, both fists meeting beside his hip, coiling again.'),
       'n': ('chem2R', 'cuong2R', 8, 'he pulls back from the lunge into his crouching berserk stance.'),
       'r': ('chayR', 'chayR', 8, 'he sprints at full speed on the spot: one complete running cycle, the left leg and the right leg swing past each other in big strides, knees lifting high, both feet leaving the ground, body bobbing up and down, one fist stays low behind his hip the whole time, flames of hair and cape streaming back.'),
       'o': ('cuong2R', 'theT', 8, 'he slowly straightens up into his calm guard while the flames on his hair and cape shrink and go out, hair and cloth return to normal.')}
for _d, (_a, _b, _n, _x) in _D3.items():
    m.DOAN[('kn3_dot_mau', _d)] = (_a, _b, _n, [])
    for _h in ('east', 'south', 'north'): m.RIENG[('kn3_dot_mau', _d, _h)] = [_R + t + {'east': ' He keeps facing right.', 'south': ' He keeps facing the viewer.', 'north': ' We see only his back and the back of his head the whole time, he never turns around, his face is never visible.'}[_h] for t in (_x, 'Calm controlled movement. ' + _x)]
for _d, _ms in {'a': ['he slowly bends and sinks down on one knee, head dropping, cape folding on the ground.', 'his knees give way and he lowers himself onto one knee.'],
                'b': ['kneeling, his shoulders and back rise and fall with heavy breaths.', 'he breathes heavily, shoulders trembling a little.'],
                'g': ['both fists come down to his right side, shoulders dipping to the right, burning cape flickering.', 'he lowers his right shoulder and draws both fists to his right hip.'],
                'h': ['his arms move forward in front of his chest where we cannot see them, shoulders lean forward, burning cape swings from right to left.', 'he leans forward away from us, the burning cape lifts and swings to the left.'],
                'k': ['he raises his left arm up with a closed fist, shoulders tilting, burning cape swings to the right.', 'his left fist rises to head height, the cape of fire sways to the right.'],
                'l': ['he lowers the left arm, both fists come to his right hip, burning cape flickering.', 'the raised arm comes down to his right side, shoulders dipping.'],
                'n': ['both arms come back down to his sides, burning cape settling.', 'he straightens a little, arms lowering to both sides.']}.items(): m.RIENG[('kn3_dot_mau', _d, 'north')] = [_E.replace('empty hands', 'no weapon, empty fists') + x for x in _ms]
# chiêu 4 Rồng Thức Giấc (user chọn A 20/12): cầm đao ngang, thu đao, quét, hất ngược, thu, đâm ngoạm, về
_D4 = {'a': ('theT', 'giuN', 8, 'he sinks into a strong low guard and brings both fists in front of his chest.', 'he lowers himself a little, elbows lifting, cape swaying.'),
       'b': ('giuN', 'giuN', 8, 'he holds the guard, both fists trembling with growing power, cape and ponytail fluttering in hot wind.', 'he stands still in his guard, cape and ribbons fluttering in hot wind.'),
       'c': ('giuN', 'gio4N', 8, 'he twists his hips and pulls both fists back beside his hip, coiling for a huge swing.', 'he lowers his right shoulder and draws both fists to his right hip.'),
       'd': ('gio4N', 'quet4N', 8, 'he explodes into a huge low horizontal swing, both fists flying from his hip to the front, cape whirling.', 'his arms move forward in front of him where we cannot see them, shoulders turn, cape swings from right to left.'),
       'e': ('quet4N', 'hat4N', 8, 'without stopping he rises and rips both fists up from below to head height, back arching, cape whipping upward.', 'he straightens up and lifts both fists above his head, cape swinging.'),
       'f': ('hat4N', 'gio4N', 8, 'he lets both fists swing down and back beside his hip, coiling again, weight on the back leg.', 'he lowers both arms to his right hip, shoulders dipping.'),
       'g': ('gio4N', 'dam4N', 8, 'he drives both fists straight forward in a mighty thrust, sliding into a very long deep lunge, cape flying back.', 'he lunges away from us with both arms pushed forward in front of him where we cannot see them, cape flying.'),
       'h': ('dam4N', 'dam4N', 8, 'he holds the lunge with both arms stretched out, straining with all his strength against a huge shaking pull, shoulders trembling, cape fluttering.', 'he holds the lunge, shoulders trembling, cape fluttering.'),
       'i': ('dam4N', 'theT', 8, 'he pulls back from the lunge and rises calmly into his usual guard.', 'he draws his feet together, stands up and relaxes, cape settling.')}
for _d, (_a, _b, _n, _x, _y) in _D4.items():
    m.DOAN[('kn4_rong_thuc', _d)] = (_a, _b, _n, [])
    for _h in ('east', 'south'): m.RIENG[('kn4_rong_thuc', _d, _h)] = [_R + t + {'east': ' He keeps facing right.', 'south': ' He keeps facing the viewer.'}[_h] for t in (_x, 'Calm controlled movement. ' + _x)]
    m.RIENG[('kn4_rong_thuc', _d, 'north')] = [_E.replace('empty hands', 'no weapon, empty fists') + _y, _E.replace('empty hands', 'no weapon, empty fists') + 'Gentle. ' + _y]
# chiêu 5 Thiết Kỵ Lửa (user chọn 20/12, dặn huýt sáo rồi nhảy lên đúng lúc ngựa lao ra): phần trên mặt đất, có đao trong tay
_D5 = {'a': ('the', 'saoN', 8, 'he plants the butt end of the guandao on the ground beside him with one hand, and lifts his other hand until two fingers touch his lips.', 'he plants the guandao upright beside him and lifts his other hand toward his mouth.'),
       'b': ('saoN', 'saoN', 8, 'he whistles loudly through his fingers: his chest swells, his head tips up a little and comes back, cape and ponytail sway.', 'he whistles: his shoulders rise, his head tips back a little and returns, cape and ribbons sway.'),
       'c': ('saoN', 'bayN', 12, 'he crouches deeply, coils, then springs up into a high leap, legs opening wide astride, the guandao swinging up with him.', 'he crouches deeply, then springs up into a high leap, legs opening wide, cape flying up.'),
       'd': ('bayN', 'bayN', 8, 'he hangs in the air in the leap, cape, ribbons and ponytail whipping in the wind, legs spread.', 'he hangs in the air in the leap, cape and ribbons whipping.'),
       'e': ('bayN', 'the', 8, 'he lands softly on his feet, knees bending to absorb the fall, then straightens into his calm guard, lowering the guandao in front of him.', 'he lands softly on his feet, knees bending, then straightens up calmly, lowering the guandao.')}
for _d, (_a, _b, _n, _x, _y) in _D5.items():
    m.DOAN[('kn5_thiet_ky', _d)] = (_a, _b, _n, [])
    for _h in ('east', 'south', 'north'): m.RIENG[('kn5_thiet_ky', _d, _h)] = ['No ground is drawn, no motion lines. ' + t + {'east': ' He keeps facing right.', 'south': ' He keeps facing the viewer.', 'north': ' Seen only from behind the whole time, his face is never visible.'}[_h] for t in ((_y if _h == 'north' else _x), 'Smooth controlled movement. ' + (_y if _h == 'north' else _x))]
_C5 = 'Slow motion at constant slow speed, the weapon moves only a little and evenly in every frame, every frame is a clean sharp pose, no smear, no swoosh. No ground is drawn. '
for _d, _x in {'a': 'He gently brings the guandao in front of him until it stands upright beside him on the ground, then lifts his other hand until two fingers touch his lips.', 'c': 'He slowly bends his knees deeply, then rises and floats up into a leap with legs opening wide, gently tilting the guandao beside him.', 'e': 'He gently comes down onto his feet, knees bending, then straightens into his calm guard, gently lowering the guandao.'}.items():
    for _h in ('east', 'south', 'north'): m.RIENG[('kn5_thiet_ky', _d, _h)] += [_C5 + _x + {'east': ' He keeps facing right.', 'south': ' He keeps facing the viewer.', 'north': ' Seen only from behind the whole time, his face is never visible.'}[_h]] * 2      # bản 14, 15, 18, 19: ít bị vẽ thêm vệt vung
XOAY = [('e3', 'west_12', 8, 0), ('e4', 'north_12', 1, 1), ('dang', 'north-east', 0, 0), ('e4', 'north_11', 1, 1), ('e4', 'north_12', 3, 1), ('e4', 'north_12', 4, 1), ('e4', 'north_11', 3, 1), ('dang', 'south-east', 0, 0),
        ('e4', 'north_11', 4, 1), ('e4', 'north_12', 6, 1), ('e4', 'north_11', 5, 1), ('e4', 'north_12', 7, 1), ('e3', 'west_12', 1, 0), ('e3', 'west_12', 2, 0), ('e3', 'west_12', 3, 0), ('e3', 'west_12', 5, 0)]      # một vòng theo chiều kim đồng hồ, bắt đầu từ lúc quay lưng (-90 độ), mỗi khung 22,5 độ; (đoạn, bản, khung, lật): AI xoay ngược chiều nên lật gương lại
_W = {'north': 0, 'east': 4, 'south': 8}
BO1 = {'east': [('a', 12, [0, 3, 4, 5, 5, 9, 10, 11, 12, 12]), ('b', 0), ('c', 12, [1, 3, 4, 5, 6, 8]), ('x',), ('f', 11, [2, 3, 4, 5, 6, 8]), ('g', 11, [1, 3, 4, 5, 8]), ('h', 12, [0, 0, 1, 1, 2, 2, 4, 5, 6, 7, 8, 9, 10]), ('i', 11, [1, 2, 3, 4, 5, 6]), ('j', 12, [1, 2, 3, 4, 5, 6, 7, 8, 12])],
       'south': [('a', 11, [0, 1, 1, 2, 2, 7, 8, 9, 10, 12]), ('b', 0), ('c', 12, [4, 4, 5, 6, 7, 8]), ('x',), ('f', 11, [1, 3, 4, 4, 5, 6]), ('g', 11, [3, 3, 4, 5, 8]), ('h', 11, [0, 0, 1, 1]), ('h', 12, [2, 2]), ('h', 11, [4, 4, 5, 6, 7, 8, 9]), ('i', 11, [1, 2, 3, 4, 5, 6]), ('j', 12, [1, 2, 3, 4, 5, 6, 7, 8, 12])],
       'north': [('a', 12, [0, 3, 4, 5, 5, 8, 9, 10, 11, 12]), ('b', 0), ('c', 12, [4, 4, 5, 6, 7, 8]), ('x',), ('f', 11, [3, 4, 5, 6, 7, 8]), ('g', 11, [2, 3, 4, 5, 8]), ('h', 12, [0, 0, 1, 1, 2, 2, 5, 5, 5, 6, 7, 8, 9]), ('i', 12, [1, 2, 3, 2, 1, 0]), ('j', 12, [1, 2, 3, 4, 5, 6, 7, 8, 12])]}
QUAY = {'east': (22, [1, 2, 3, 4, 5, 6, 7, 8] * 2), 'south': (21, [1, 2, 3, 4, 5, 6, 7, 8] * 2), 'north': (22, [1, 2, 3, 4, 5, 6, 7, 8] * 2)}


def lam1(don='kn1_xich_lua'):
    from PIL import ImageOps
    D = f'{m.G}{don}/doan/'; doc = lambda d, b, k: Image.open(f'{D}{d}/{b}/{k:02d}.png').convert('RGBA')
    for h, ds in BO1.items():
        ra = f'{m.G}{don}/lan30/{h}'; os.makedirs(ra, exist_ok=True); [os.remove(f'{ra}/{f}') for f in os.listdir(ra)]; L = []
        for d in ds:
            if d[0] == 'b': n, ks = QUAY[h]; L += [doc('b', f'{h}_{n}', k) for k in ks]
            elif d[0] == 'x':
                for i in range(32):
                    e, b, k, lat = XOAY[(_W[h] + i + 1) % 16]; a = Image.open(_o('keoN', b)).convert('RGBA') if e == 'dang' else doc(e, b, k)
                    L.append(ImageOps.mirror(a) if lat else a)
            else: L += [doc(d[0], f'{h}_{d[1]}', k) for k in d[2]]
        for i, a in enumerate(L): m.cn.khoi_lon(a).save(f'{ra}/{i:03d}.png')
        print(h, len(L))


# chiêu 2: 0 gốc, 1-5 a, 6-16 b, 17-19 c, 20-27 xoay lungN, 28-32 d, 33-44 e, 45-49 k (nhảy), 50-65 xoay tren2N hai vòng (hai tay nâng trên đầu), 66-70 l, 71-80 i, 81-85 j, 86 gốc
_I10 = [1, 2, 3, 4, 5, 6, 7, 8, 8, 8]
BO2 = {'east': dict(a=(12, [1, 2, 3, 4, 5]), b=(11, range(1, 12)), c=(12, [1, 3, 4]), d=(11, [1, 2, 3, 4, 6]), e=(12, range(1, 13)), k=(12, [1, 3, 4, 5, 6]), l=(12, [2, 3, 4, 5, 6]), i=(11, _I10), j=(12, [3, 5, 6, 7, 8])),
       'south': dict(a=(12, [1, 3, 4, 5, 6]), b=(11, range(1, 12)), c=(12, [1, 3, 4]), d=(11, [3, 4, 5, 6, 7]), e=(12, range(1, 13)), k=(12, [2, 3, 4, 5, 6]), l=(12, [1, 2, 3, 4, 5]), i=(12, _I10), j=(12, [4, 5, 6, 7, 8])),
       'north': dict(a=(14, [1, 2, 4, 5, 6]), b=(14, range(1, 12)), c=(14, None), d=(12, [1, 5, 6, 7, 8]), e=(12, range(1, 13)), k=(11, [1, 2, 3, 4, 5]), l=(11, [3, 4, 5, 6, 7]), i=(13, _I10), j=(14, [3, 5, 6, 7, 8]))}


def lam2(don='kn2_mua_dao'):
    D = f'{m.G}{don}/doan/'
    for h, b in BO2.items():
        ra = f'{m.G}{don}/lan30/{h}'; os.makedirs(ra, exist_ok=True); [os.remove(f'{ra}/{f}') for f in os.listdir(ra)]; mo_ = lambda p: Image.open(p).convert('RGBA'); L = [mo_(_o('the', h))]; i0 = H8.index(h)
        for d in 'abcTdekUlij':
            if d in 'TU': L += [mo_(_o('lungN' if d == 'T' else 'tren2N', H8[(i0 + 1 + k // (1 if d == 'T' else 1)) % 8])) for k in range(8 if d == 'T' else 16)]
            elif b[d][1] is None: L += [mo_(_o('lungN', h))] * 3
            else: L += [mo_(f'{D}{d}/{h}_{b[d][0]}/{k:02d}.png') for k in b[d][1]]
        L.append(mo_(_o('the', h)))
        L = [m.cn.khoi_lon(a) for a in L]
        if h == 'north':      # bản AI hướng lưng không nhảy: nhấc cả người lên cho khớp hai hướng kia
            for n, y in zip(range(45, 50), (4, 11, 15, 11, 2)): L[n] = Image.fromarray(np.roll(np.array(L[n]), -y, 0))
        for i, a in enumerate(L): a.save(f'{ra}/{i:03d}.png')
        print(h, len(L))


# chiêu 3 Đốt Máu: 0 gốc, 1-6 a quỳ, 7-14 b thở, 15-20 c bùng lửa, 21-32 d gầm, 33-37 e, 38-43 f thế cuồng, 44-48 g lấy đà, 49-53 h nhát 1, 54-58 k nhát 2, 59-62 l, 63-67 h nhát 3, 68-71 giữ, 72-76 n, 77-88 f, 89-95 o lửa tắt, 96 gốc
_V = lambda b, ks: [(b, k) for k in ks]
_F6, _F12, _D12 = [1, 3, 5, 7, 9, 11], list(range(1, 13)), [5, 6, 7, 8, 1, 2, 3, 4, 5, 6, 7, 8]
BO3 = {'east': [('a', _V(11, [1, 4, 5, 6, 7, 8])), ('b', _V(11, range(1, 9))), ('c', _V(11, [1]) + _V(12, [4, 5, 6, 7, 8])), ('d', _V(11, _D12)), ('e', _V(11, [1, 2, 3, 5, 7])), ('f', _V(11, _F6)), ('g', _V(11, [1, 2, 3, 5, 7])), ('h', _V(12, [4, 5, 6, 7, 8])), ('k', _V(11, [4, 5, 6, 7, 8])), ('l', _V(11, [1, 2, 4, 7])), ('h', _V(12, [4, 5, 6, 7, 8, 7, 8, 7, 8])), ('n', _V(11, [4, 5, 6, 7, 8])), ('f', _V(11, _F12)), ('o', _V(12, [2, 3, 4, 5, 6, 7, 8]))],
       'south': [('a', _V(12, [3, 4, 5, 6, 7, 8])), ('b', _V(11, range(1, 9))), ('c', _V(12, [1, 5, 6, 6, 7, 8])), ('d', _V(12, _D12)), ('e', _V(12, [1, 2, 3, 5, 7])), ('f', _V(11, _F6)), ('g', _V(11, [1, 2, 3, 5, 7])), ('h', _V(12, [5, 5, 6, 7, 8])), ('k', _V(12, [1, 5, 6, 7, 8])), ('l', _V(11, [1, 2, 4, 7])), ('h', _V(12, [5, 5, 6, 7, 8, 7, 8, 7, 8])), ('n', _V(11, [1, 4, 5, 6, 8])), ('f', _V(11, _F12)), ('o', _V(12, [2, 3, 4, 5, 6, 7, 8]))],
       'north': [('a', _V(13, [3, 4, 5, 6, 7, 8])), ('b', _V(14, range(1, 9))), ('c', _V(12, [4, 4, 5, 6, 7, 8])), ('d', _V(12, _D12)), ('e', _V(11, [1, 2, 3, 5, 7])), ('f', _V(12, _F6)), ('g', _V(13, [1, 2, 3, 5, 7])), ('h', _V(13, [1, 3, 5, 6, 7])), ('k', _V(13, [3, 4, 5, 6, 8])), ('l', _V(14, [1, 2, 4, 7])), ('h', _V(13, [1, 3, 5, 6, 7, 6, 7, 6, 7])), ('n', _V(14, [1, 3, 4, 6, 8])), ('f', _V(12, _F12)), ('o', _V(11, [1, 2, 3, 4, 5, 6, 8]))]}


# chiêu 4 Rồng Thức Giấc: 0 gốc, 1-4 a, 5-14 b rồng tỉnh, 15-19 c thu đao, 20-24 d quét, 25-28 giữ, 29-33 e hất ngược, 34-37 giữ, 38-41 f thu đao, 42-46 g đâm, 47-62 h ngoạm giữ, 63-68 i về, 69 gốc
_B10, _H16 = [1, 2, 3, 4, 5, 6, 7, 8, 1, 2], list(range(1, 9)) * 2
BO4 = {'east': [('a', _V(11, [4, 5, 6, 8])), ('b', _V(11, _B10)), ('c', _V(11, [1, 4, 5, 7, 8])), ('d', _V(11, [1]) + _V(12, [4, 5, 6, 8])), ('d', _V(12, [7, 8, 7, 8])), ('e', _V(11, [1]) + _V(12, [4, 5, 6, 8])), ('e', _V(12, [7, 8, 7, 8])), ('f', _V(11, [1, 2, 4, 6])), ('g', _V(12, [2]) + _V(11, [4, 5, 6, 8])), ('h', _V(11, _H16)), ('i', _V(12, [3, 4, 5, 6, 7, 8]))],
       'south': [('a', _V(11, [4, 5, 6, 8])), ('b', _V(11, _B10)), ('c', _V(11, [1, 4, 5, 7, 8])), ('d', _V(11, [1, 5, 6, 7, 8])), ('d', _V(11, [7, 8, 7, 8])), ('e', _V(11, [1, 4, 5, 6, 8])), ('e', _V(11, [7, 8, 7, 8])), ('f', _V(11, [1, 2, 4, 6])), ('g', _V(12, [1, 4, 5, 6, 8])), ('h', _V(11, _H16)), ('i', _V(11, [1, 2, 3, 5, 6, 8]))],
       'north': [('a', _V(12, [1, 3, 5, 8])), ('b', _V(11, _B10)), ('c', _V(12, [1, 3, 5, 6, 8])), ('c', _V(12, [8])), ('d', _V(11, [6, 7, 7, 8])), ('d', _V(11, [8])), ('e', _V(12, [1, 1, 2])), ('e', _V(12, [3, 4, 6, 7, 8])), ('e', _V(12, [7, 8, 7, 8])), ('f', _V(11, [1, 3, 4, 6])), ('f', _V(11, [8])), ('g', _V(12, [6, 7])), ('h', _V(11, [1, 2])), ('h', _V(11, _H16)), ('h', _V(11, [8])), ('i', _V(12, [8])), ('a', _V(12, [5, 3, 1, 0]))]}

# chiêu 5 Thiết Kỵ Lửa, phần đứng dưới đất: 0 gốc, 1-8 a rút đao dựng xuống, 9-16 b huýt sáo, 17-19 nhún, 20-22 bật lên, 23-30 d lơ lửng, 31-38 e đáp đất, 39 gốc (trên ngựa: tools/ngua_lua.py lan)
BO5 = {'east': [('a', _V(14, range(1, 9))), ('b', _V(11, range(1, 9))), ('c', _V(15, [1, 2, 3, 4, 5, 6])), ('d', _V(12, range(1, 9))), ('e', _V(12, range(1, 9)))],
       'south': [('a', _V(18, range(1, 9))), ('b', _V(11, [1, 2, 3, 4, 3, 2, 1, 0])), ('c', _V(15, [1, 2, 3, 4, 5, 6])), ('d', _V(12, range(1, 9))), ('e', _V(12, range(1, 9)))],
       'north': [('a', _V(19, range(1, 9))), ('b', _V(11, [1, 2, 1, 0, 1, 2, 1, 0])), ('c', _V(14, [1, 2, 3, 5, 6, 7])), ('d', _V(11, range(1, 9))), ('e', _V(15, range(1, 9)))]}


def lam3(don='kn3_dot_mau', bo=BO3):
    mo_ = lambda p: Image.open(p).convert('RGBA')
    for h, b in bo.items():
        ra = f'{m.G}{don}/lan30/{h}'; os.makedirs(ra, exist_ok=True); [os.remove(f'{ra}/{f}') for f in os.listdir(ra)]
        L = [mo_(_o('the', h))] + [mo_(f'{m.G}{don}/doan/{d}/{h}_{v}/{k:02d}.png') for d, ks in b for v, k in ks] + [mo_(_o('the', h))]
        for i, a in enumerate(L): m.cn.khoi_lon(a).save(f'{ra}/{i:03d}.png')
        print(h, len(L))


def dang8(ten):
    i = open(f'{m.G}dang/{ten}/id.txt').read().strip(); t = ai.mcp('get_character', dict(character_id=i, include_preview=False))
    for h in H8:
        u = re.search(r'\b' + h + r': (https://\S+)', t); subprocess.run(['curl', '-s', '-L', u.group(1), '-o', f'{m.G}dang/{ten}/{h}.png'])


def xem8(ten, ra, K=3):
    W = Image.new('RGB', (8 * 100 * K, 112 * K), (95, 110, 120))
    for i, h in enumerate(H8): a = Image.open(f'{m.G}dang/{ten}/{h}.png').convert('RGBA').resize((112 * K, 112 * K), 0); W.paste(a, (i * 100 * K - 6 * K, 0), a)
    W.save(ra)


if __name__ == '__main__':
    a = sys.argv
    if a[1] == 'gen':
        don, ds = a[2], a[3].split(','); hs = a[4].split(',') if len(a) > 4 else ['east', 'south', 'north']; bs = [int(x) for x in a[5].split(',')] if len(a) > 5 else [11, 12]
        kh, dd = m.SACH, m.NGUOI
        mat = m.MAT; HD = {'e1': 'east', 'e2': 'south', 'e3': 'west', 'e4': 'north'}
        for nhom in ([d for d in ds if d in CO_DAO_D and not (don == 'kn3_dot_mau' and d not in 'ab')], [d for d in ds if (d not in CO_DAO_D or don == 'kn3_dot_mau' and d not in 'ab') and d not in HD], [d for d in ds if d in HD]):      # cầm đao / tay không / xoay người: lời giữ sạch khác nhau
            if not nhom: continue
            co = don == 'kn5_thiet_ky' or nhom[0] in CO_DAO_D and don == 'kn1_xich_lua'; m.SACH = SACH_D if co else SACH_R if don == 'kn3_dot_mau' and nhom[0] not in 'ab' else kh; m.NGUOI = dd + (', holding one huge guandao with a big curved silver blade' if co else ', empty-handed'); m.MAT = {h: '' for h in H8} if nhom[0] in HD else mat
            with ThreadPoolExecutor(16) as ex: list(ex.map(lambda v: m.mot(don, *v), [(d, h, b) for d in nhom for h in ([HD[d]] if d in HD else hs) for b in bs]))
    elif a[1] == 'bang': m.bang(a[2], a[3], a[4])
    elif a[1] == 'dang':
        ds = a[2].split(',')
        for x in ds: assert x in m.DANG
        for nhom in ([x for x in ds if x in CO_DAO], [x for x in ds if x not in CO_DAO and x[-1] != 'R'], ['gamR'] if 'gamR' in ds else [], ['gam2R'] if 'gam2R' in ds else [], [x for x in ds if x[-1] == 'R' and x not in ('gamR', 'gam2R')]):      # lời giữ nguyên khác nhau: có đao / không đao / đang cháy (tên kết thúc bằng R, lấy từ gamR)
            if nhom:
                m.GIU = NG_ + (CO if nhom[0] in CO_DAO else CHAY if nhom[0][-1] == 'R' else KO)
                with ThreadPoolExecutor(6) as ex: list(ex.map(m.dang, nhom))
        if len(a) > 3: m.xem_dang(ds, a[3])
    elif a[1] == 'va':
        with ThreadPoolExecutor(6) as ex: list(ex.map(va, [(t, h) for t in a[2].split(',') for h in ('east', 'south', 'north')]))
    elif a[1] == 'dang8': dang8(a[2]); xem8(a[2], a[3])
    elif a[1] == 'kn1_xich_lua': lam1()
    elif a[1] == 'kn2_mua_dao': lam2()
    elif a[1] == 'kn3_dot_mau': lam3()
    elif a[1] == 'kn4_rong_thuc': lam3(a[1], BO4)
    elif a[1] == 'kn5_thiet_ky': lam3(a[1], BO5)
    elif a[1].startswith('kn'): m.lam(a[1])
