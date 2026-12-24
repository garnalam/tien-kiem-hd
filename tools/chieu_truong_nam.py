"""5 chiêu (phím 1-5) của Thủy trượng nam Giang Trạm: tạo dáng, gen chuyển động, chọn khung (cùng cách với tools/chieu_con_nu.py).
Trượng = đánh xa: anh đứng xa, mọi hiệu ứng xuất phát từ đầu rồng của trượng. Truyện: docs/truyen_nhan_vat/vung_thuy.md (học võ dưới đáy hồ, không thừa động tác).
   python tools/chieu_truong_nam.py dang quyN,nangN [ảnh xem]                      -> gen_ai/don_moi/thuy_truong/dang/<ten>/<huong>.png
   python tools/chieu_truong_nam.py gen kn1_mua_nguoc a,b [east,south,north] [11,12] -> .../<don>/doan/<doan>/<huong>_<ban>/NN.png
   python tools/chieu_truong_nam.py bang kn1_mua_nguoc a <ảnh>                       -> bảng xem các bản gen của một đoạn
   python tools/chieu_truong_nam.py kn1_mua_nguoc                                    -> .../lan30/<huong>/NN.png
1. Thủy Tiễn kiểu Mưa Ngược (kn1_mua_nguoc): quỳ áp tay xuống đất, giọt nước bay ngược lên trời, nâng trượng: cả khoảng trời đầy giọt nước
   lơ lửng như dưới đáy hồ; múa trượng một vòng rồi chĩa tới: giọt nước kéo thành kim, ùa tới như dòng sông, rồi rơi xuống thành mưa thật.
Khung 176, chân (88, 144). dang/the = ảnh gốc của nhân vật (goc_*)."""
import os, re, sys, subprocess, time
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cuoi_ngua_ai as ai
import cung_nhin as cn
G = 'gen_ai/don_moi/thuy_truong/'; GOC = open(G + 'cam_id.txt').read().strip()[:36]; O, DX, DY = 176, 32, 44
GIU = (' Same young man, same face, dark purple-black hair tied in a high topknot with a small silver crown and long teal ribbons, white and blue layered hanfu robe with wide white sleeves and a teal sash. '
       'The staff is the same rigid straight long silver staff with a silver dragon head holding a white pearl at its top, same length as before, held in his hands. Empty background, no effects, no water.')
DANG = {
    'quyN': 'Kneeling to listen: he kneels on one knee, the long staff planted upright on the ground beside him held in his right hand, his left palm pressed flat on the ground in front of his knee, head slightly bowed, eyes calm and focused, face uncovered.',
    'nangN': 'Raising the staff to the sky: standing tall and straight, feet together, both hands hold the long staff high above his head, the staff points straight up vertically, the dragon head at the very top, chin lifted, wide sleeves falling down his arms, face uncovered.',
    'nangM': 'Calling the rain upward: standing tall, his right arm stretched high up to the side holding the long staff upright far above his shoulder so the dragon head is high in the sky beside him, the staff never in front of his face, his left palm open and turned up beside his chest, chin lifted, eyes looking up, sleeves falling, face clearly visible.',
    'chiN': 'Pointing the staff forward: a long low lunge, front knee bent, back leg straight, both arms extended forward holding the long staff level like a spear, the dragon head pointing straight forward at chest height, sleeves and ribbons blown back, face uncovered.',
    # chiêu 2 Hơi Thở Giá
    'hutN': 'Drawing in the cold: standing with feet apart in a steady stance, he pulls the long staff back so it is held level beside his waist in his right hand with the dragon head pointing forward, his left hand raised with the palm open in front of his chest, chest expanded, breathing in, eyes half closed, face uncovered.',
    'haN': 'Breathing out the frost: a wide low horse stance facing forward, his right arm stretched straight forward holding the long staff level by its middle so the dragon head points far forward at shoulder height, his left palm pushing flat forward beside the staff, calm cool face, sleeves and ribbons blown back, face uncovered.',
    'goN': 'Tapping the staff: standing upright with feet together, the long staff upright in his right hand with its bottom end touching the ground beside his foot, his left hand behind his back, calm face, eyes looking forward, face uncovered.',
    # chiêu 3 Bọt Khí Đáy Hồ
    'damN': 'A one-handed thrust: a long step forward, his right arm fully extended forward holding the long staff near its end so the staff points straight forward at waist height with the dragon head jabbing forward, his left hand tucked behind his back, body upright and calm, face uncovered.',
    # chiêu 4 Che Cho Bạn
    'baoN': 'Sending protection: a firm wide stance, his right arm stretched straight forward holding the long staff upright and vertical at arm length like a banner pole, the dragon head at the top, his left hand raised in front of his chest with index and middle fingers pointing up in a sword-finger gesture, sharp focused eyes, face uncovered.',
    'namN': 'Crushing grip: leaning forward in a strong stance, his left arm stretched forward with the hand clenched into a tight fist as if crushing something far away, his right hand holding the long staff upright close beside his body, determined fierce eyes, face uncovered.',
    'nhacN': 'Lifting upward: standing tall with feet apart, both hands sweep the long staff up so it points diagonally up into the sky in front of him with the dragon head high, chin raised, eyes looking up, wide sleeves falling, face uncovered.',
}
TU = {}
THE = {(k, h): k + 'N' for k in ('quy', 'nang', 'chi') for h in ('east', 'south', 'north')}; THE.update({('nang', h): 'nangM' for h in ('south', 'north')})
MAT = {'east': 'His face stays in side profile looking to the right.', 'south': 'He faces the viewer, his face is never covered by the staff, a hand or a sleeve.', 'north': 'Seen from behind, his face is not visible.'}
NGUOI = 'a chibi young man with dark hair in a high topknot with teal ribbons, white and blue hanfu robe, holding a long straight silver staff with a dragon head and a white pearl'
SACH = 'The staff is one rigid straight piece, always the same length, the dragon head and pearl always the same. Only his body, clothes and staff exist: no drawn arcs, no trail, no light, no water, no splash, empty background.'
DOAN = {('kn1_mua_nguoc', 'a'): ('the', 'quy', 12, []), ('kn1_mua_nguoc', 'b'): ('quy', 'nang', 12, []), ('kn1_mua_nguoc', 'c'): ('nang', 'chi', 12, []),
        ('kn1_mua_nguoc', 'd'): ('chi', 'chi', 8, []), ('kn1_mua_nguoc', 'e'): ('chi', 'the', 12, [])}
RIENG = {}
_S = 'Clean character sprite only, plain empty background, nothing drawn in the air. '
_N = 'He stays at the same spot in the picture, no ground is drawn. '
for _h in ('east', 'south', 'north'):
    for _d, _m in (('a', ['he takes half a step back, sinks down onto one knee, plants the staff upright beside him with his right hand and presses his left palm flat on the ground, head bowing as if listening.',
                          'calmly he lowers himself onto one knee, the staff set upright on the ground at his side, his free hand laid flat on the ground before him, listening.']),
                   ('b', ['he rises slowly from the knee, both hands sliding onto the staff and lifting it upward until it points straight up to the sky above his head, standing tall.',
                          'he stands up calmly, raising the staff in both hands higher and higher until it is held straight up over his head, his body stretching up.']),
                   ('c', ['the raised staff makes one big slow circle above his head, then he steps forward into a long low lunge and brings the staff down to point straight ahead at chest height with both hands.',
                          'he turns the staff overhead in one calm wide circle, then lowers it forward while stepping into a deep lunge until it points level straight ahead like a spear.']),
                   ('d', ['he holds the lunge without moving, the staff stays pointed forward, only his ribbons, sleeves and robe hem flutter softly backward.',
                          'the pose stays exactly the same like a statue, only cloth and ribbon tips sway backward.']),
                   ('e', ['he holds the lunge a moment, then draws back and stands up, bringing the staff back to rest upright beside him. He does not turn around.',
                          'breathing out he steps back from the lunge and straightens, the staff returning to his side. He does not turn around.'])):
        RIENG[('kn1_mua_nguoc', _d, _h)] = [_S + 'Very slow tai chi movement, no motion lines: ' + _N + x for x in _m]
RIENG[('kn1_mua_nguoc', 'c', 'north')] = [_S + 'Very slow motion, seen only from behind the whole time, he never turns around and his face is never visible: ' + _N + x for x in (
    'with his back to us the raised staff makes one big slow circle above his head, then he steps forward away from us into a long lunge, pointing the staff straight ahead away from us.',
    'his back stays toward us: the staff turns overhead in one calm wide circle and comes down forward, he lunges away from us with the staff level, pointing ahead.')]

# bản 13-14 (19/12): bản 11-12 đoạn c (múa vòng) dính vệt cung, b hướng xuống trượng che mặt, e dọc dính vệt -> lời êm hơn, không chữ "circle"
for _h in ('east', 'south', 'north'):
    RIENG[('kn1_mua_nguoc', 'c', _h)] = [_S + 'Very slow tai chi movement, no motion lines, nothing drawn in the air: ' + _N + x for x in (
        'the raised staff slowly tilts forward and down like the hand of a clock moving from twelve to three, while he steps forward into a long low lunge, until the staff is level and points straight ahead at chest height.',
        'he slowly lowers the raised staff forward in front of him, his front foot sliding forward into a deep lunge, and stops with the staff held level in both hands pointing straight ahead.')]
RIENG[('kn1_mua_nguoc', 'c', 'north')] = [_S + 'Very slow motion, no motion lines, seen only from behind the whole time, he never turns around and his face is never visible: ' + _N + x for x in (
    'with his back to us the raised staff slowly tilts forward away from us, he steps forward into a long lunge and the staff ends level, pointing straight ahead away from us.',
    'his back stays toward us: he lowers the raised staff forward away from us while lunging forward, the staff ends level pointing ahead.')]
RIENG[('kn1_mua_nguoc', 'b', 'south')] = [_S + 'Very slow tai chi movement, no motion lines: ' + _N + x for x in (
    'he rises slowly from the knee; his right hand lifts the upright staff straight up along his right side until his right arm is high, the staff never passes in front of his face, his left palm turns up beside his chest.',
    'he stands up calmly, his right arm raising the upright staff higher and higher at his right side, the staff stays beside him and never crosses his face, the left hand opens palm up.')]
for _h in ('south', 'north'):
    RIENG[('kn1_mua_nguoc', 'e', _h)] = [_S + 'Very slow tai chi movement, no motion lines, nothing drawn in the air: ' + _N + x for x in (
        'he slowly straightens up from the lunge, drawing his front foot back, and the staff tip rises gently until the staff stands upright at his side. He does not turn around.',
        'breathing out he stands up slowly from the lunge, bringing the staff back to rest upright beside him, feet together. He does not turn around.')]
if True:
    RIENG[('kn1_mua_nguoc', 'e', 'north')] = [_S + 'Very slow motion, no motion lines, seen only from behind the whole time, he never turns around and his face is never visible: ' + x for x in (
        'he slowly straightens up from the lunge away from us, the staff tip rises gently until it stands upright at his right side.',
        'his back stays toward us: he stands up slowly, feet together, the staff returning upright beside him.')]

# chiêu 2 Hơi Thở Giá: a hít hơi lạnh, b hà hơi (đẩy trượng tới), c giữ (gió lạnh thổi áo), d thu trượng gõ xuống đất (băng vỡ), e về thủ
DOAN.update({('kn2_hoi_tho', 'a'): ('the', 'hutN', 12, []), ('kn2_hoi_tho', 'b'): ('hutN', 'haN', 12, []), ('kn2_hoi_tho', 'c'): ('haN', 'haN', 8, []),
             ('kn2_hoi_tho', 'd'): ('haN', 'goN', 12, []), ('kn2_hoi_tho', 'e'): ('goN', 'the', 8, [])})
for _h in ('east', 'south', 'north'):
    for _d, _m in (('a', ['he slowly draws the staff back to his waist, holding it level, and raises his open left palm before his chest while breathing in deeply, chest rising.',
                          'calmly he pulls the staff back beside his hip, level, his left hand lifts palm open in front of him, he inhales slowly with eyes half closed.']),
                   ('b', ['he sinks into a wide low stance and pushes the staff straight forward with his right arm while his left palm pushes forward beside it, breathing out.',
                          'one smooth push: his feet slide apart into a horse stance, his right arm extends the staff level far forward and his left palm presses forward with it.']),
                   ('c', ['he holds the stance without moving, the staff stays pointed forward, only his ribbons, sleeves and robe hem flutter backward in a cold wind.',
                          'the pose stays exactly the same like a statue, only cloth and ribbon tips sway backward.']),
                   ('d', ['he draws his feet together and stands up, bringing the staff back to stand upright at his side, then lightly taps its bottom end on the ground once, left hand going behind his back.',
                          'calmly he straightens up, the staff swings back upright beside him and its butt taps the ground once, his free hand moves behind his back.']),
                   ('e', ['he relaxes and returns to his normal calm standing pose with the staff.',
                          'he breathes out and settles back into his usual relaxed stance holding the staff.'])):
        RIENG[('kn2_hoi_tho', _d, _h)] = [_S + 'Very slow tai chi movement, no motion lines, nothing drawn in the air: ' + _N + x + (' He does not turn around.' if _h != 'east' else '') for x in _m]

# đoạn f: thu thế hà hơi về thủ thẳng (bỏ gõ trượng, vì đoạn e từ gõ về thủ bị máy vung vòng lớn)
DOAN[('kn2_hoi_tho', 'f')] = ('haN', 'the', 12, [])
for _h in ('east', 'south', 'north'):
    RIENG[('kn2_hoi_tho', 'f', _h)] = [_S + 'Very slow and small calm movement, no swinging, no motion lines, nothing drawn in the air: ' + _N + x + (' He does not turn around.' if _h != 'east' else '') for x in (
        'he slowly draws his feet together and straightens up, his left hand lowers, and the staff is drawn back calmly to rest in his usual hold at his side.',
        'breathing out he stands up from the wide stance, feet closing, the staff pulled back gently to his side in his relaxed standing pose.')]

# chiêu 3 Bọt Khí Đáy Hồ: a đâm trượng một tay (chuỗi bọt bay ra), b giữ thế (bọt bám kín địch, nhấc địch nổi lên), c hất trượng lên trời, d giữ (bọt vỡ), e về thủ
DOAN.update({('kn3_bot_khi', 'a'): ('the', 'damN', 12, []), ('kn3_bot_khi', 'b'): ('damN', 'damN', 8, []), ('kn3_bot_khi', 'c'): ('damN', 'nhacN', 12, []),
             ('kn3_bot_khi', 'd'): ('nhacN', 'nhacN', 8, []), ('kn3_bot_khi', 'e'): ('nhacN', 'the', 12, [])})
for _h in ('east', 'south', 'north'):
    for _d, _m in (('a', ['he takes one long smooth step forward and thrusts the staff straight forward with his right arm only, his left hand sliding behind his back.',
                          'one calm quick step in, his right arm extends the staff forward like a fencer, the other hand going behind his back.']),
                   ('b', ['he holds the thrust without moving, the staff stays pointed forward, only his ribbons, sleeves and robe hem sway softly.',
                          'the pose stays exactly the same like a statue, only cloth and ribbon tips sway gently.']),
                   ('c', ['he draws his feet under him and slowly sweeps the staff upward with both hands until it points diagonally up into the sky in front of him, looking up.',
                          'calmly he brings his back foot forward and raises the staff tip higher and higher with both hands until it points up high in front of him.']),
                   ('d', ['he holds the raised staff without moving, only his ribbons and sleeves sway.',
                          'the pose stays exactly the same, only cloth and ribbon tips sway gently.']),
                   ('e', ['he slowly lowers the staff and settles back into his relaxed standing pose holding the staff at his side.',
                          'breathing out he brings the staff down gently and returns to his usual calm stance.'])):
        RIENG[('kn3_bot_khi', _d, _h)] = [_S + 'Very slow tai chi movement, no swinging, no motion lines, nothing drawn in the air: ' + _N + x + (' He does not turn around.' if _h != 'east' else '') for x in _m]

# chiêu 3 đoạn e bản 13-14: bản 11-12 vung vòng có vệt, hướng lên còn quay nghiêng người
RIENG[('kn3_bot_khi', 'e', 'south')] = [_S + 'Very slow and small calm movement, no swinging, no spinning, no motion lines, nothing drawn in the air: ' + _N + x + ' He keeps facing the viewer the whole time.' for x in (
    'the raised staff slowly tilts down and to his side, his feet close together, and he settles into his relaxed standing pose holding the staff.',
    'breathing out he lowers the staff gently back to his side, no circle, just a straight calm lowering, and stands relaxed.')]
RIENG[('kn3_bot_khi', 'e', 'north')] = [_S + 'Very slow and small motion, no swinging, no spinning, seen only from behind the whole time, he never turns sideways and his face is never visible: ' + _N + x for x in (
    'with his back to us the raised staff slowly tilts down to his side and he settles into his relaxed stance.',
    'his back stays toward us: he lowers the staff gently back to his side, feet together.')]


# chiêu 4 Che Cho Bạn: a chĩa trượng dựng đứng về phía bạn, tay bắt kiếm chỉ (dòng nước xoắn bay tới bạn), b giữ thế (vỏ nước trùm bạn, đòn địch dội ra),
# c thu tay nắm chặt (vỏ nước bung ra đẩy lùi địch), d giữ, e về thủ
DOAN.update({('kn4_che_ban', 'a'): ('the', 'baoN', 12, []), ('kn4_che_ban', 'b'): ('baoN', 'baoN', 8, []), ('kn4_che_ban', 'c'): ('baoN', 'namN', 12, []),
             ('kn4_che_ban', 'd'): ('namN', 'namN', 8, []), ('kn4_che_ban', 'e'): ('namN', 'the', 12, [])})
for _h in ('east', 'south', 'north'):
    for _d, _m in (('a', ['he steps into a firm wide stance, stretches his right arm forward holding the staff upright and vertical, and raises two fingers of his left hand in front of his chest.',
                          'calmly he plants his feet wide, holds the upright staff out at arm length and lifts his left hand into a sword-finger gesture.']),
                   ('b', ['he holds the pose without moving, the staff stays upright, only his ribbons, sleeves and robe hem sway softly.',
                          'the pose stays exactly the same like a statue, only cloth and ribbon tips sway gently.']),
                   ('c', ['he draws the staff in close beside his body and pushes his left arm forward, closing the hand into a tight fist.',
                          'his left hand opens forward and then squeezes shut into a strong fist, the staff pulled upright beside him.']),
                   ('d', ['he holds the fist forward without moving, only his ribbons and sleeves sway.',
                          'the pose stays exactly the same, only cloth and ribbon tips sway gently.']),
                   ('e', ['he lowers his fist, brings his feet together and settles back into his relaxed standing pose holding the staff at his side.',
                          'breathing out he relaxes his arms, no circle, just a calm return to his usual stance.'])):
        RIENG[('kn4_che_ban', _d, _h)] = [_S + 'Very slow tai chi movement, no swinging, no spinning, no motion lines, nothing drawn in the air: ' + _N + x + {'east': '', 'south': ' He keeps facing the viewer the whole time.', 'north': ' Seen only from behind the whole time, he never turns sideways and his face is never visible.'}[_h] for x in _m]

# chiêu 4 làm lại (user chọn B Khiên Xoáy Đáy Hồ): a2 gõ trượng xuống đất, b2 giữ, c2 gõ trượng -> nắm tay; d, e như cũ
DOAN.update({('kn4_che_ban', 'a2'): ('the', 'goN', 12, []), ('kn4_che_ban', 'b2'): ('goN', 'goN', 8, []), ('kn4_che_ban', 'c2'): ('goN', 'namN', 12, [])})
for _h in ('east', 'south', 'north'):
    for _d, _m in (('a2', ['he brings the staff upright in front of his side, lifts it a little and taps its bottom end firmly down on the ground beside his foot, the other hand going behind his back.',
                           'calmly he stands the staff upright and knocks its bottom end down onto the ground once, the staff staying vertical.']),
                   ('b2', ['he holds the staff upright on the ground without moving, only his ribbons, sleeves and robe hem sway softly.',
                           'the pose stays exactly the same like a statue, only cloth and ribbon tips sway gently.']),
                   ('c2', ['keeping the staff upright beside his body, he pushes his left arm forward and closes the hand into a tight fist.',
                           'his left hand opens forward and then squeezes shut into a strong fist, the staff staying upright beside him.'])):
        RIENG[('kn4_che_ban', _d, _h)] = [_S + 'Very slow tai chi movement, no swinging, no spinning, no motion lines, nothing drawn in the air: ' + _N + x + {'east': '', 'south': ' He keeps facing the viewer the whole time.', 'north': ' Seen only from behind the whole time, he never turns sideways and his face is never visible.'}[_h] for x in _m]

# chiêu 5 Đại Hải Triều Âm (duyệt 19/12, phác 3): a-d chép từ kn3 (đâm trượng, giữ, hất lên, giữ), e hất -> giơ cao, f giữ, g-i chép từ kn1 c-e (chĩa tới, giữ, về thủ)
DOAN.update({('kn5_hai_trieu', 'a'): ('the', 'damN', 12, []), ('kn5_hai_trieu', 'b'): ('damN', 'damN', 8, []), ('kn5_hai_trieu', 'c'): ('damN', 'nhacN', 12, []), ('kn5_hai_trieu', 'd'): ('nhacN', 'nhacN', 8, []),
             ('kn5_hai_trieu', 'e'): ('nhacN', 'nang', 12, []), ('kn5_hai_trieu', 'f'): ('nang', 'nang', 8, []),
             ('kn5_hai_trieu', 'g'): ('nang', 'chi', 12, []), ('kn5_hai_trieu', 'h'): ('chi', 'chi', 8, []), ('kn5_hai_trieu', 'i'): ('chi', 'the', 12, [])})
for _h in ('east', 'south', 'north'):
    for _d, _m in (('e', ['keeping both hands on the staff he lifts it from the diagonal up to straight vertical high above, the dragon head pointing at the sky.',
                          'calmly he raises the staff higher until it stands upright high in the air, his body tall and straight.']),
                   ('f', ['he holds the raised staff without moving, only his ribbons, sleeves and robe hem sway softly.',
                          'the pose stays exactly the same like a statue, only cloth and ribbon tips sway gently.'])):
        RIENG[('kn5_hai_trieu', _d, _h)] = [_S + 'Very slow tai chi movement, no swinging, no spinning, no motion lines, nothing drawn in the air: ' + _N + x + {'east': '', 'south': ' He keeps facing the viewer the whole time.', 'north': ' Seen only from behind the whole time, he never turns sideways and his face is never visible.'}[_h] for x in _m]

def dang(ten):
    d = f'{G}dang/{ten}'; os.makedirs(d, exist_ok=True); p = d + '/id.txt'
    if not os.path.exists(p):
        goc = open(f'{G}dang/{TU[ten]}/id.txt').read().strip() if ten in TU else GOC
        for _ in range(40):
            t = ai.mcp('create_character_state', dict(character_id=goc, edit_description=(DANG[ten] + GIU)[:1000], state_name=ten)); m = [x for x in re.findall(r'[0-9a-f]{8}-[0-9a-f-]{27}', t) if x not in (GOC, goc)]
            if m and 'rror' not in t[:60]: break
            print(t[:300], flush=True); time.sleep(25)
        open(p, 'w').write(m[0])
    i = open(p).read().strip()
    for _ in range(80):
        t = ai.mcp('get_character', dict(character_id=i, include_preview=False)); u = {h: re.search(r'https://\S*/' + h + r'\.png\S*', t) for h in ('east', 'south', 'north', 'west')}
        if all(u.values()): break
        time.sleep(15)
    else: print(ten, 'chưa xong', t[:600]); return
    for h, m in u.items(): subprocess.run(['curl', '-s', '-L', m.group(0).rstrip(')"\','), '-o', f'{d}/{h}.png'])
    print(ten, Image.open(f'{d}/south.png').size, flush=True)


def xem_dang(ds, ra, K=3):
    W = Image.new('RGB', (len(ds) * 112 * K, 3 * 112 * K), (95, 110, 120))
    for i, x in enumerate(ds):
        for j, h in enumerate(('east', 'south', 'north')): a = Image.open(f'{G}dang/{x}/{h}.png').convert('RGBA'); a = a.resize((a.width * K, a.height * K), 0); W.paste(a, (i * 112 * K + (112 * K - a.width) // 2, j * 112 * K + (112 * K - a.height) // 2), a)
    W.save(ra)


def o_lon(ten, h):
    ten = THE.get((ten, h), ten); p = f'{G}khoa/c_{ten}_{h}.png'; os.makedirs(os.path.dirname(p), exist_ok=True)
    a = Image.open(f'{G}dang/{ten}/{h}.png').convert('RGBA'); t = Image.new('RGBA', (O, O)); t.paste(a, (DX, DY), a); t.save(p); return p


def mot(don, doan, h, ban):
    dau, cuoi, n, mo = DOAN[(don, doan)]; mo = RIENG.get((don, doan, h), mo) if ban > 10 or not mo else mo; ra = f'{G}{don}/doan/{doan}/{h}_{ban}'
    if os.path.exists(f'{ra}/{n:02d}.png'): return
    q = dict(description=f'{mo[ban % len(mo)]} {MAT[h]} {SACH}'[:1000], frame_count=n, first_frame_url=ai.tai_len(o_lon(dau, h)), last_frame_url=ai.tai_len(o_lon(cuoi, h)),
             direction=h, view='low top-down', subject_description=NGUOI, initial_pose='staff fighting stance', seed=300 + 7 * ban)
    for _ in range(40):
        t = ai.mcp('animate_image_pixminimax', q); m = re.search(r'job_id"?\W+([0-9a-f-]{36})', t)
        if m: break
        if 'validation' in t: raise SystemExit(t[:500])
        time.sleep(20)
    os.makedirs(ra, exist_ok=True); ai.cho_xong(m.group(1), ra + '/{:02d}.png', n + 1); print(ra, flush=True)


def bang(don, doan, ra, K=2, hs=None):
    d = f'{G}{don}/doan/{doan}'; ds = [x for x in sorted(os.listdir(d)) if not hs or x.split('_')[0] in hs]; n = DOAN[(don, doan)][2] + 1; W = Image.new('RGB', (n * 130 * K, len(ds) * 124 * K), (95, 110, 120))
    for j, x in enumerate(ds):
        for i in range(n):
            a = Image.open(f'{d}/{x}/{i:02d}.png').convert('RGBA').crop((23, 32, 153, 156)); a = a.resize((a.width * K, a.height * K), 0); W.paste(a, (i * 130 * K, j * 124 * K), a)
    W.save(ra); print(ra, ds)


BO = {}
# Mưa Ngược (19/12): a quỳ chạm đất (0-9), b đứng dậy giơ trượng (10-19), c hạ trượng chĩa tới (20-30), d giữ thế (31-47, lặp), e về thủ (48-57). Bỏ các bản có vệt vòng cung.
_D = list(range(9)) + list(range(1, 9)); _A = [0, 1, 2, 3, 4, 5, 6, 8, 10, 12]
# Hơi Thở Giá (19/12): a hít hơi (0-9), b hà hơi đẩy trượng (10-19), c giữ thế trong gió lạnh (20-44, lặp), f thu thế về thủ (45-54). Đoạn d/e (gõ trượng) bỏ vì vệt vung vòng.
_C = list(range(9)) + list(range(1, 9)) * 2
BO['kn2_hoi_tho'] = {'east': [('a', 11, [0, 1, 1, 4, 5, 6, 7, 8, 10, 12]), ('b', 11, _A), ('c', 12, _C), ('f', 11, _A)],
                     'south': [('a', 12, _A), ('b', 12, _A), ('c', 11, _C), ('f', 11, _A)],
                     'north': [('a', 12, _A), ('b', 11, [0, 1, 2, 4, 5, 6, 7, 8, 10, 12]), ('c', 12, _C), ('f', 12, [0, 0, 3, 4, 5, 6, 7, 8, 10, 12])]}
# Bọt Khí Đáy Hồ (19/12): a đâm trượng (0-9, chuỗi bọt bay ra), b giữ (10-26, bọt bám, địch nổi lên), c hất trượng lên (27-36), d giữ (37-45, bọt vỡ), e về thủ (46-55)
_B = list(range(9)) + list(range(1, 9)); _9 = list(range(9))
BO['kn3_bot_khi'] = {'east': [('a', 12, _A), ('b', 11, _B), ('c', 11, _A), ('d', 11, _9), ('e', 11, [0, 1, 1, 4, 5, 6, 7, 8, 10, 12])],
                     'south': [('a', 12, [0, 0, 3, 4, 5, 6, 7, 8, 10, 12]), ('b', 11, _B), ('c', 11, [0, 1, 2, 3]), ('c', 12, [7, 8, 9, 10, 11, 12]), ('d', 11, _9), ('e', 14, [0, 1, 2, 2, 5, 6, 7, 8, 10, 12])],
                     'north': [('a', 12, _A), ('b', 12, _B), ('c', 11, _A), ('d', 11, _9), ('e', 14, _A)]}
# Che Cho Bạn (19/12): a dựng trượng, kiếm chỉ (0-9, dòng nước xoắn bay tới bạn), b giữ (10-26, vỏ nước trùm bạn, địch đánh dội ra), c nắm tay (27-36), d giữ (37-45, vỏ bung), e về thủ (46-55)
_BN = [0, 1, 6, 7, 8, 7, 6, 1] * 2 + [0]
BO['kn4_che_ban'] = {'east': [('a', 12, [0, 0, 3, 4, 5, 6, 7, 8, 10, 12]), ('b', 12, _B), ('c', 12, [0, 0, 3, 4, 5, 6, 7, 8, 10, 12]), ('d', 11, _9), ('e', 12, [0, 0, 3, 4, 5, 6, 7, 8, 10, 12])],
                     'south': [('a', 11, [0, 1, 2, 2, 5, 6, 7, 8, 10, 12]), ('b', 11, _B), ('c', 12, [0, 1, 2]), ('c', 11, [3, 4, 5, 6, 8, 10, 12]), ('d', 11, _9), ('e', 11, [0, 1, 1, 6, 7, 8, 9, 10, 11, 12])],
                     'north': [('a', 12, [0, 0, 4, 5, 6, 7, 8, 9, 10, 12]), ('b', 11, _BN), ('c', 12, [0, 1, 1, 6, 7, 8, 9, 10, 11, 12]), ('d', 12, [0, 1, 5, 6, 7, 8, 7, 6, 5]), ('e', 12, [0, 0, 4, 5, 6, 7, 8, 10, 12, 12])]}
# làm lại theo B Khiên Xoáy Đáy Hồ: hướng ngang giữ a/b/c cũ (trượng dựng chống đất phía trước, không che mặt; goN ngang bị trượng che mặt), hướng dọc dùng a2/b2/c2 gõ trượng
BO['kn4_che_ban']['south'] = [('a2', 12, _A), ('b2', 11, _B), ('c2', 11, _A)] + BO['kn4_che_ban']['south'][-2:]
BO['kn4_che_ban']['north'] = [('a2', 12, _A), ('b2', 12, _B), ('c2', 12, [0, 1, 2, 2, 5, 6, 7, 8, 10, 12])] + BO['kn4_che_ban']['north'][-2:]
# Đại Hải Triều Âm (19/12): a đâm trượng (0-9, rồng 1 lao ra), b giữ (10-26), c hất lên (27-36, rồng 2), d giữ (37-53), e giơ cao (54-63, rồng 3), f giữ (64-80, rồng cuộn),
# g chĩa tới (81-91, ba rồng nhập một), h giữ (92-108, đầu rồng gầm), i về thủ (109-118). a-d là khung kn3, g-i là khung kn1 (chép thư mục)
_C1 = [0, 1, 2, 3, 4, 5, 6, 7, 8, 10, 12]; _N4 = [0, 1, 2, 3, 4, 3, 2, 1] * 2 + [0]
_G5 = [0, 1, 2, 1, 0]      # làm nhanh lại 19/12: các đoạn giữ chỉ 5 khung
BO['kn5_hai_trieu'] = {'east': [('a', 12, _A), ('b', 11, _G5), ('c', 11, _A), ('d', 11, _G5), ('e', 12, [0, 0, 3, 4, 5, 6, 7, 8, 10, 12]), ('f', 12, _9), ('g', 13, _C1), ('h', 12, _9), ('i', 12, _A)],
                       'south': [('a', 12, [0, 0, 3, 4, 5, 6, 7, 8, 10, 12]), ('b', 11, _G5), ('c', 11, [0, 1, 2, 3]), ('c', 12, [7, 8, 9, 10, 11, 12]), ('d', 11, _G5), ('e', 12, [0, 0, 3, 4, 5, 6, 7, 8, 10, 12]), ('f', 11, _9), ('g', 13, _C1), ('h', 11, _9), ('i', 13, _A)],
                       'north': [('a', 12, _A), ('b', 12, _G5), ('c', 11, _A), ('d', 11, _G5), ('e', 11, [0, 0, 3, 4, 5, 6, 7, 8, 10, 12]), ('f', 11, _9), ('g', 14, [0, 1, 2, 3, 4]), ('g', 13, [5, 6, 7, 8, 10, 12]), ('h', 11, _9), ('i', 14, _A)]}
BO['kn1_mua_nguoc'] = {'east': [('a', 12, _A), ('b', 11, _A), ('c', 13, [0, 1, 2, 3, 4, 5, 6, 7, 8, 10, 12]), ('d', 12, _D), ('e', 12, _A)],
                       'south': [('a', 12, _A), ('b', 13, _A), ('c', 13, [0, 1, 2, 3, 4, 5, 6, 7, 8, 10, 12]), ('d', 11, _D), ('e', 13, _A)],
                       'north': [('a', 12, _A), ('b', 11, _A), ('c', 14, [0, 1, 2, 3, 4]), ('c', 13, [5, 6, 7, 8, 10, 12]), ('d', 11, _D), ('e', 14, _A)]}
CAT = {}


def _cat(a, y):
    if y: a.paste((0, 0, 0, 0), (0, y, a.width, a.height))
    return a


def lam(don):
    """BO[don][h] = [(đoạn, bản, [khung], (hướng khác))] -> lan30, chỉ giữ khối người + trượng."""
    for h, ds in BO[don].items():
        d = f'{G}{don}/lan30/{h}'; os.makedirs(d, exist_ok=True); [os.remove(f'{d}/{f}') for f in os.listdir(d)]; i = 0
        for doan, ban, ks, *g in ds:
            for k in ks: cn.khoi_lon(_cat(Image.open(f'{G}{don}/doan/{doan}/{(g or [h])[0]}_{ban}/{k:02d}.png').convert('RGBA'), CAT.get((don, doan, (g or [h])[0], ban, k)))).save(f'{d}/{i:02d}.png'); i += 1
        print(don, h, i)


if __name__ == '__main__':
    if sys.argv[1] == 'gen':
        don, ds = sys.argv[2], sys.argv[3].split(','); hs = sys.argv[4].split(',') if len(sys.argv) > 4 else ['east', 'south', 'north']; bs = [int(x) for x in sys.argv[5].split(',')] if len(sys.argv) > 5 else [11, 12]
        with ThreadPoolExecutor(12) as ex: list(ex.map(lambda a: mot(don, *a), [(d, h, b) for d in ds for h in hs for b in bs]))
    elif sys.argv[1] == 'bang': bang(sys.argv[2], sys.argv[3], sys.argv[4])
    elif sys.argv[1].startswith('kn'): lam(sys.argv[1])
    if sys.argv[1] == 'dang':
        ds = sys.argv[2].split(',')
        with ThreadPoolExecutor(6) as ex: list(ex.map(dang, ds))
        if len(sys.argv) > 3: xem_dang(ds, sys.argv[3])
