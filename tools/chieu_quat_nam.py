"""5 chiêu (phím 1-5) của Thủy quạt nam Tạ Lãng: tạo dáng, gen chuyển động, chọn khung. Dùng lại máy của trượng nam (tools/chieu_truong_nam.py), chỉ đổi nhân vật, dáng, lời.
Quạt = CẬN CHIẾN: anh luôn áp sát, tự tay đánh bằng quạt. Truyện: docs/truyen_nhan_vat/vung_thuy.md.
   python tools/chieu_quat_nam.py dang ngonN,lungN [ảnh xem]   |   gen kn1_lan_vai a,b [hướng] [bản]   |   bang kn1_lan_vai a <ảnh>   |   kn1_lan_vai
1. Quạt Lăn Vai (kn1_lan_vai, duyệt phác 19/12): quạt xoay trên đầu ngón tay, lăn dọc cánh tay, qua vai sau lưng, sang tay kia; người xoay mềm theo, mép quạt lướt qua mọi con đứng quanh; chụp quạt, gập lại.
2. Quạt Của Bà Lão (kn2_ba_lao, duyệt phác 19/12): ngón học từ bà lão từng quạt anh rơi xuống biển. Tát quạt, hất quạt ngược lên, lấy đà thật xa (tay kia chỉ vào bầy, cười), rồi quạt một phát bay cả bầy.
3. Say Sóng (kn3_say_song, user chọn 19/12, bản CHỦ ĐỘNG): loạng choạng như trên thuyền lắc: chúi tới vả quạt, hích hông dồn bầy, ngả ra sau đá hất lên, bật dậy xoay vả văng hết.
4. Cầu Gió (kn4_cau_gio, user chọn 19/12): cuộn gió thành cầu tâng trên mặt quạt, đập vào bầy, cầu bật lại, chạy tới đỡ hất tiếp, nhảy lên đập nổ giữa bầy.
5. Trận Trên Boong (kn5_boong, duyệt ý 19/12): thuyền nước trồi lên nhấc anh và bầy, vừa chạy tới vừa đánh: đâm quạt khép, quét chân, đá bay, thu quạt lấy đà, xoay quét sạch boong; thuyền tan."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chieu_truong_nam as m
from concurrent.futures import ThreadPoolExecutor

m.G = 'gen_ai/don_moi/thuy_quat_nam/'; m.GOC = open(m.G + 'cam_id.txt').read().strip()[:36]
_Q = 'The fan is the same one folding war fan with thin dark ribs, a pale blue leaf painted with waves and a silver edge, same size as before. '
m.GIU = (' Same young man, same face, long silver lavender hair in a high ponytail with silver and teal hair ornaments, same blue and white layered hanfu robe with white sleeves and teal sash. ' + _Q + 'Only one fan, nothing on his back. Empty background, no effects, no water.')
m.DANG = {
    'ngonN': 'Juggler pose: he stands lightly on one foot with the other foot lifted behind him, one arm raised to the side above shoulder height with only the index finger pointing up, and the fully opened fan balances flat on top of that fingertip like a spinning plate, his other arm stretched out for balance, relaxed smile, hair and robe swinging, face uncovered.',
    'lungN': 'Rolling the fan across his shoulders: he leans slightly forward with both arms stretched out wide to both sides and both hands empty and open, the fully opened fan lies flat across the back of his neck and shoulders behind his head, like a juggler rolling it from one arm to the other, graceful wide stance, face uncovered.',
    'lung2N': 'Rolling the fan across his shoulders like a juggler: both arms stretched out wide to both sides at shoulder height, both hands empty and open, robe sleeves hanging. The opened fan is SMALL, only as wide as his own shoulders, the same small fan as in his hand before with the same painted blue and lilac wave picture on its leaf, balanced on the back of his neck behind his head so only its two ends peek out beside his neck. Face uncovered.',
    'lung3N': 'He leans forward a little, both arms stretched out wide and both hands empty, while the same small hand fan (not bigger than his head, leaf painted with blue and lilac waves, silver edge) lies on top of one shoulder next to his neck, rolling over it like a juggling trick. Light smile, face uncovered.',
    'cuiN': 'Low sweeping dancer pose: deep low lunge, body tilted, one arm stretched out far and low to the side holding the fully opened fan level at knee height as if its edge just skimmed past something, the other arm raised behind him, hair and robe flowing with the turn, face uncovered.',
    'khepN': 'Calm finish: he stands upright and relaxed with feet together, the fan is now completely folded shut into one short thin dark stick, held upright in his raised hand beside his shoulder, his other hand behind his back, confident light smile, face uncovered.',
    'tatN': 'Follow-through of a quick slap with the open fan: front foot stepped forward, body twisted, the fan arm stretched straight out forward at chest height, the fully opened fan held upright with its painted flat side facing forward, the other hand behind his back, hair whipping sideways, playful face uncovered.',
    'hatN': 'Follow-through of an upward fanning swing: he rises on tiptoe with his back slightly arched, the fan arm raised forward and high so the fully opened fan is above head height in front of him, the other arm swung down behind him, sleeves and robe hem blown upward, face uncovered.',
    'veN': 'End of a beckoning fan sweep toward himself: body leaning back, weight on the back leg, the fan arm bent with the elbow high so the fully opened fan is held close beside his shoulder at face height, tilted back toward him as if he had just scooped the air toward himself, the other hand open palm up in front of him, inviting confident smile, face uncovered.',
    'layN': 'Huge playful wind-up: weight on his bent back leg, body leaning back and twisted away, the fully opened fan pulled far back behind his head at the end of his long arm, his other arm stretched forward with one finger pointing ahead, one eyebrow raised, cheeky grin, face uncovered.',
    'quetN': 'End of one gigantic fan swing: a very deep long forward lunge, the whole body thrown forward and low, the fan arm stretched out far forward and low with the fully opened fan, the other arm flung up high behind him, hair, ribbons and robe streaming, fierce joyful smile, face uncovered.',
    'loangN': 'Drunken boxing stumble: he lurches forward off balance as if on a rocking ship, body tilted steeply forward over one deeply bent front leg, the back foot dragging, the fan arm swung loosely far forward at chest height with the fully opened fan, the other arm flung up behind him, loose tipsy smile, face uncovered.',
    'hichN': 'Drunken boxing hip bump: he stands twisted on one bent leg with the other knee lifted, his hip and side pushed strongly out forward in front of him to bump something, upper body leaning back the other way, the fully opened fan held low behind his back in one hand, the other arm flung up loosely, laughing, face uncovered.',
    'daN': 'Drunken boxing lean-back kick: his upper body falls far backward almost lying in the air, supported on one bent leg, while the other leg kicks straight up high in front of him, the fan arm stretched out low behind him with the fully opened fan almost touching the ground for balance, the other arm loose, relaxed grin, face uncovered.',
    'loang2N': 'Drunken boxing stumble in the SAME facing direction as before, he keeps looking the same way: he lurches forward off balance as if on a rocking ship, body tilted steeply forward over one deeply bent front leg, the back foot dragging behind, the hand with the fully opened fan swung far out in front of his face direction at chest height, the empty arm flung up behind his back, loose tipsy smile, face uncovered.',
    'da2N': 'Drunken boxing lean-back kick: he leans far backward with his chin up, supported on one bent leg, while his other leg is kicked out high and wide to the side at head height, the whole leg in white trousers and dark boot clearly visible beside his body, the fan arm stretched out low on the opposite side with the fully opened fan near the ground for balance, the empty arm loose, relaxed grin, face uncovered.',
    'vaN': 'End of a wild full-body spin slap: wide low wobbly stance, body turned and leaning, the fan arm stretched straight out to the side at shoulder height with the fully opened fan, the other arm stretched out to the opposite side with a loose hand, long hair, sleeves and robe whirling around him, big happy tipsy smile, face uncovered.',
    'nangN': 'Balancing trick: he stands with knees slightly bent, one arm stretched forward holding the fully opened fan flat and level like a tray at chest height, its painted side facing up, his eyes look up above the fan, the other hand behind his back, playful smile, face uncovered. There is nothing on the fan.',
    'docN': 'Low badminton return: a very deep long side lunge close to the ground, the fan arm reaching far forward and low with the fully opened fan scooping just above the ground, the other arm flung up behind him, eyes looking up ahead, grin, face uncovered. There is no ball.',
    'nhayN': 'High jump smash wind-up: he is in the air with both feet off the ground and knees bent back, body arched like a bow, the fan arm raised high behind his head with the fully opened fan, the other arm pointing forward, hair and robe streaming, excited grin, face uncovered. There is no ball.',
    'dapN': 'Landing after a smash: he has landed in a deep crouch, one knee near the ground, the fan arm swung all the way down so the fully opened fan is held low in front of him, the other arm stretched back for balance, hair and robe still lifted by the fall, fierce joyful smile, face uncovered. There is no ball.',
    'damN': 'Fencer thrust with a CLOSED fan: deep forward lunge, the fan is completely folded shut into one short thin dark stick and held like a dagger, the arm stretched perfectly straight forward at chest height, poking with its tip, the other hand raised behind his head, sharp focused smile, face uncovered.',
    'chanN': 'Low spinning leg sweep: he squats very low on one bent leg, the other leg stretched out long and flat along the ground in front of him, one hand touching the ground beside him for support, the other hand holds the fully opened fan up behind his shoulder, hair whirling, grin, face uncovered.',
    'bayN': 'Flying side kick: his whole body is in the air, one leg stretched out straight forward with the sole of the boot leading, the other knee pulled up tight, the fan arm stretched back behind him with the fully opened fan, hair and robe streaming backward, fierce grin, face uncovered.',
    'conN': 'Coiled wind-up like drawing a sword: very low wide stance with both knees bent, his upper body twisted strongly away, both hands together at his far hip, the folded shut fan held low behind his hip like a sheathed blade, eyes looking ahead over his shoulder, calm dangerous smile, face uncovered.',
    'ketN': 'End of a giant full spin sweep: he stands tall in a wide proud stance, chest open, the fan arm stretched straight out to the side at shoulder height holding the fully opened fan, the other arm stretched out to the opposite side with an open palm, long hair, ribbons, sleeves and robe whirling around him, triumphant smile, face uncovered.',
    'ket2N': 'End of a giant sweep, seen from the side: he stands in a wide proud lunge toward the right, the fan arm stretched straight out forward to the right at shoulder height, far away from his body, holding the fully opened fan upright, the other arm stretched straight back to the left with an open palm, chest open, long hair, ribbons and robe streaming to the left, triumphant smile, face and body uncovered.',
}
m.THE = {('lungN', 'east'): 'lung3N', ('lungN', 'south'): 'lung2N', ('lungN', 'north'): 'lung2N'}      # lungN: quạt to gần gấp đôi, bỏ; lung2 nhìn ngang bị đuôi tóc che quạt -> ngang dùng lung3
m.THE.update({('loangN', 'east'): 'loang2N', ('daN', 'south'): 'da2N', ('daN', 'north'): 'da2N'})      # loangN ngang quay mặt ngược; daN dọc chân đá bị che
m.THE[('ketN', 'east')] = 'ket2N'      # ketN ngang: quạt che người, có vạch đen
m.MAT = {'east': 'His face stays in side profile looking to the right.', 'south': 'He faces the viewer, his face is never covered by the fan.', 'north': 'Seen from behind, his face is not visible.'}
m.NGUOI = 'a chibi young man with long silver lavender hair in a high ponytail, blue and white hanfu robe, with one folding war fan with a pale blue wave-painted leaf'
m.SACH = 'There is exactly one fan, always the same size and colors. Only his body, clothes and the fan exist: no drawn arcs, no trail, no light, no water, empty background.'
_S = 'Clean character sprite only, plain empty background, nothing drawn in the air. '; _N = 'He stays at the same spot in the picture, no ground is drawn. '
_H = {'east': '', 'south': ' He ends facing the viewer.', 'north': ' Seen from behind, he ends with his back to the viewer.'}
_D1 = {'a': ('the', 'ngonN', 12, 'Light graceful dance, no motion lines', [
            'he flicks the opened fan up and sets it spinning flat on the tip of his raised index finger, rising onto one foot.',
            'he lifts his arm, tosses the fan lightly and it lands spinning flat on his fingertip while his other foot lifts off the ground.']),
       'b': ('ngonN', 'ngonN', 12, 'Light graceful dance, no motion lines', [
            'the open fan keeps spinning flat like a plate on his fingertip, the arm sways in a soft circle, hair and sleeves swing.',
            'balancing on one foot he lets the fan spin round and round on his fingertip, his body swaying softly.']),
       'c': ('ngonN', 'lungN', 12, 'Smooth juggling, no motion lines', [
            'he tips his finger and the spinning fan rolls down along his arm onto the back of his shoulders while both arms open wide.',
            'the fan rolls from his fingertip along the raised arm to his shoulders behind his neck, he leans forward and spreads both arms.']),
       'd': ('lungN', 'cuiN', 12, 'Smooth flowing dance, no motion lines', [
            'the fan rolls off his shoulders along the other arm into his hand, and he turns and sinks into a low lunge, sweeping the open fan out wide and low.',
            'he catches the fan as it rolls down the other arm and with a soft full turn glides into a deep lunge, the open fan skimming outward.']),
       'x': ('cuiN', 'cuiN', 12, 'Graceful low spin, no motion lines', [
            'staying low he turns once in a full circle on the ball of his foot, the open fan held out at arm length gliding level all the way around him, hair and sleeves flowing, ending in the same low pose.',
            'one full soft low turn like a dancer, the outstretched open fan skims around him at knee height, then he is back in the same pose.']),
       'e': ('cuiN', 'khepN', 12, 'Smooth then one quick snap, no motion lines', [
            'he rises from the lunge with a graceful turn, brings the fan up and snaps it completely shut beside his shoulder, standing upright.',
            'he glides up to standing, the open fan folds shut with a flick of the wrist into a short stick next to his shoulder.']),
       'f': ('khepN', 'khepN', 8, 'Very slow, no motion lines', [
            'he stands still holding the closed fan, only hair, ribbons and robe settle softly.', 'the pose stays exactly the same like a statue, only hair and cloth tips sway.']),
       'g': ('khepN', 'the', 12, 'Slow relaxed movement, no motion lines', [
            'he flicks the fan open again and lowers it in front of him, returning to his relaxed stance.', 'with a light flick the fan opens and he settles back into his calm ready stance.'])}
m.DOAN = {}; m.RIENG = {}
for _d, (_a, _b, _n, _k, _ms) in _D1.items():
    m.DOAN[('kn1_lan_vai', _d)] = (_a, _b, _n, [])
    for _h in ('east', 'south', 'north'): m.RIENG[('kn1_lan_vai', _d, _h)] = [_S + _k + ': ' + _N + x + _H[_h] for x in _ms]
# chiêu 2 Quạt Của Bà Lão: a tát quạt, b hất quạt ngược lên, c lấy đà thật xa, d giữ đà (nhún, chỉ tay), e quạt một phát, f giữ (áo tóc bay), g về thủ
_D2 = {'a': ('the', 'tatN', 12, 'Quick light movement, no motion lines', [
            'he draws the open fan back a little, then steps forward and slaps it through the air in front of him, ending with the fan arm stretched forward.',
            'with a playful step he swats the open fan forward like slapping a fly, his other hand going behind his back.']),
       'b': ('tatN', 'hatN', 12, 'Quick light movement, no motion lines', [
            'he lets the fan drop low and swings it up in front of him in one scooping motion, rising onto his toes.',
            'the fan dips down beside his knee and fans upward until it is high above his head in front of him, his body stretching up.']),
       'c': ('hatN', 'layN', 12, 'Smooth movement, no motion lines', [
            'he steps back, leans away and pulls the open fan far behind his head while his other hand points forward.',
            'he sinks onto his back leg, winding up his whole body, the fan going far back behind him, his free hand pointing ahead.']),
       'd': ('layN', 'layN', 8, 'Very slow, no motion lines', [
            'he holds the wind-up, bouncing slightly on his back leg with a grin, only hair, sleeves and robe sway.', 'the pose stays the same, he only leans back a tiny bit more and returns, cloth tips swaying.']),
       'e': ('layN', 'quetN', 12, 'One fast powerful movement, no motion lines', [
            'he throws his whole body forward into a deep lunge and swings the open fan from far behind him all the way to the front in one gigantic fanning motion.',
            'his back leg pushes off, his body whips around and the fan comes over from behind and sweeps far forward, ending in a very deep lunge.']),
       'f': ('quetN', 'quetN', 8, 'Very slow, no motion lines', [
            'he holds the deep lunge without moving, only hair, ribbons, sleeves and robe stream in the wind.', 'the pose stays exactly the same like a statue, only hair and cloth flutter.']),
       'g': ('quetN', 'the', 12, 'Slow relaxed movement, no motion lines', [
            'he rises from the lunge, draws his feet together and brings the open fan back in front of him into his relaxed stance.', 'he stands up calmly, the fan returning to his usual hold, settling into his ready stance.'])}
# làm lại 19/12 theo ý user: hai cái phẩy là KÉO quái từ xa về (k1, k2), rồi mới lấy đà quạt bay đi
_D2.update({'k1': ('the', 'veN', 12, 'Smooth light movement, no motion lines', [
                'he reaches the open fan far out and low in front of him, then scoops it up and back toward his own shoulder, leaning back, as if calling the wind to come to him.',
                'he stretches the fan arm forward and down, then draws the fan toward himself in one soft upward pull, his body rocking back.']),
            'k2': ('veN', 'hatN', 12, 'Smooth light movement, no motion lines', [
                'he stretches the open fan forward and low again, then scoops upward once more, higher, until the fan is above his head and he rises on his toes.',
                'the fan dips far forward near the ground and then lifts up high in one big soft scooping motion, his whole body stretching up.'])})
for _d, (_a, _b, _n, _k, _ms) in _D2.items():
    m.DOAN[('kn2_ba_lao', _d)] = (_a, _b, _n, [])
    for _h in ('east', 'south', 'north'): m.RIENG[('kn2_ba_lao', _d, _h)] = [_S + _k + ': ' + _N + x + {'east': '', 'south': ' He keeps facing the viewer.', 'north': ' Seen only from behind the whole time, his face is never visible.'}[_h] for x in _ms]
# chiêu 3 Say Sóng: a chúi tới vả quạt, b hích hông, c ngả ra sau đá hất, d bật dậy xoay vả, e lảo đảo giữ, f về thủ
_D3 = {'a': ('the', 'loangN', 12, 'Loose drunken stumbling, no motion lines', [
            'he sways back on his heels, then tips forward off balance and stumbles one big step, the open fan arm swinging loosely around into a forward slap.',
            'his knees wobble, he falls forward into a long staggering step and the open fan swings from behind him to the front in a lazy slap.']),
       'b': ('loangN', 'hichN', 12, 'Loose drunken boxing, no motion lines', [
            'he swings his weight around, the fan drops behind his back and he bumps his hip sharply forward, one knee lifting, arm flying up.',
            'he staggers upright, twists and pops his hip out forward in one quick bump, the fan going behind his back.']),
       'c': ('hichN', 'daN', 12, 'Loose drunken boxing, no motion lines', [
            'he loses balance and falls backward, and while leaning far back his front leg swings up high in a kick.',
            'his upper body drops back as if fainting, the lifted knee straightens into a high kick in front of him, the fan arm reaching low behind him.']),
       'd': ('daN', 'vaN', 12, 'One fast whirling movement, no motion lines', [
            'the kicking leg drops, he springs up and whirls around once with the open fan at arm length, ending in a wide wobbly stance with the fan stretched out.',
            'he swings the leg down, rolls his body upright in one full turn and slaps the open fan all the way around him, both arms ending wide open.']),
       'e': ('vaN', 'vaN', 8, 'Slow, no motion lines', [
            'he wobbles softly from one foot to the other like on a rocking boat, arms out for balance, hair and sleeves settling.', 'he keeps the pose, swaying gently left and right like a sailor on deck.']),
       'f': ('vaN', 'the', 12, 'Slow relaxed movement, no motion lines', [
            'he steadies himself, draws his feet together and brings the open fan back in front of him into his relaxed stance.', 'he straightens up with a small sway, the fan returning to his usual hold in his calm ready stance.'])}
_D3['s'] = ('the', 'loangN', 16, 'Drunken staggering run in place, legs moving clearly, no motion lines', [      # user chê gần như đứng yên: thêm đoạn chạy loạng choạng
            'he tips forward and runs with big clumsy drunken steps, left foot, right foot, left foot, knees high, body swaying from side to side, arms swinging loosely, the open fan held low, and ends in a lurching lunge with the fan swung forward.',
            'he stumbles ahead like a sailor on a rocking deck: several long staggering strides crossing his feet, robe and hair bouncing, leaning left then right, ending falling forward into a lunge with the open fan stretched out.'])
for _d, (_a, _b, _n, _k, _ms) in _D3.items():
    m.DOAN[('kn3_say_song', _d)] = (_a, _b, _n, [])
    for _h in ('east', 'south', 'north'): m.RIENG[('kn3_say_song', _d, _h)] = [_S + _k + ': ' + _N + x + {'east': '', 'south': ' He ends facing the viewer.', 'north': ' He ends with his back to the viewer.'}[_h] for x in _ms]
m.RIENG[('kn3_say_song', 'b', 'north')] = [_S + 'Small loose drunken sway, no motion lines: ' + _N + x + ' Seen strictly from behind in every frame, only the back of his head and long hair, he never turns around.' for x in (      # bản 11, 12 quay mặt ra, áo khác màu
    'he sways his hips to the right, then pops them to the left in one quick bump while one knee lifts and his empty hand flies up.', 'his weight rolls from one foot to the other, his hip bumps sideways and the long hair swings, one foot lifting.')]
# chiêu 4 Cầu Gió: a múc gió, tâng cầu; b đập cú 1; c chạy tới, cúi đỡ hất cầu (cú 2); d nhảy vọt; e đập xuống (cú 3); h giữ; g về thủ
_D4 = {'a': ('the', 'nangN', 12, 'Light playful movement, no motion lines', [
            'he swirls the open fan once in front of him as if gathering the air, then turns it flat like a tray and bobs it up and down gently.',
            'he scoops the open fan in a small circle and levels it flat at chest height, knees bouncing softly, eyes following something above the fan.']),
       'b': ('nangN', 'tatN', 12, 'Quick sporty movement, no motion lines', [
            'he pops the flat fan upward once, draws it back beside his shoulder and slaps it forward with a step.',
            'he tosses with the fan, pulls his arm back behind him and swats the open fan straight ahead, stepping forward.']),
       'c': ('tatN', 'docN', 16, 'Fast run in place then a low lunge, legs moving clearly, no motion lines', [
            'he sprints forward with long quick strides, left, right, left, robe and hair flying back, then drops into a deep low lunge scooping the open fan near the ground.',
            'he runs after something ahead of him, arms pumping, several fast steps, and ends stretching into a very low reaching lunge with the open fan.']),
       'd': ('docN', 'nhayN', 12, 'Explosive jump, no motion lines', [
            'he flicks the fan sharply upward from the ground, pushes off with both legs and leaps high, the fan going back behind his head, body arching.',
            'he swings the open fan up from below, springs off the ground and rises into the air, drawing the fan far back over his shoulder.']),
       'e': ('nhayN', 'dapN', 12, 'One fast powerful movement, no motion lines', [
            'in the air he whips the open fan from behind his head down to the front in a mighty smash and drops into a deep crouched landing.',
            'he snaps his arched body forward, smashing the fan downward, then lands low with bent knees.']),
       'h': ('dapN', 'dapN', 8, 'Very slow, no motion lines', [
            'he holds the crouched landing, only hair, ribbons, sleeves and robe flutter in the wind.', 'the pose stays exactly the same like a statue, only hair and cloth wave.']),
       'g': ('dapN', 'the', 12, 'Slow relaxed movement, no motion lines', [
            'he rises calmly from the crouch and brings the open fan back in front of him into his relaxed stance.', 'he stands up, draws his feet together, the fan returning to his usual hold.'])}
for _d, (_a, _b, _n, _k, _ms) in _D4.items():
    m.DOAN[('kn4_cau_gio', _d)] = (_a, _b, _n, [])
    for _h in ('east', 'south', 'north'): m.RIENG[('kn4_cau_gio', _d, _h)] = [_S + _k + ': ' + _N + x + ' There is no ball in the picture.' + {'east': '', 'south': ' He keeps facing the viewer.', 'north': ' Seen strictly from behind in every frame, only the back of his head and long hair, he never turns around.'}[_h] for x in _ms]
m.RIENG[('kn4_cau_gio', 'a', 'north')] = [_S + 'Very small calm movement, no motion lines: ' + _N + x + ' The camera only sees his back and long hair in every frame; his body never turns.' for x in (      # bản 11, 12 quay mặt ra, áo khác màu
    'he lowers the open fan beside him, lifts it again and levels it flat, knees bending softly, the fan bobbing up and down twice.', 'his arm on the right dips down and rises, holding the open fan level like a tray, his shoulders bobbing gently.')]
# chiêu 5 Trận Trên Boong: a phẩy quạt gọi thuyền, b gập quạt đâm, p đâm liên tiếp, c quét chân, d bật lên đá bay, e đáp xuống thu quạt lấy đà, f xoay trọn vòng quét sạch boong, h giữ, g về thủ
_D5 = {'a': ('the', 'hatN', 12, 'Big lifting movement, no motion lines', [
            'he bends his knees and dips the open fan low, then swings it up high above his head as if lifting something huge out of the ground, rising on his toes.',
            'he crouches, scoops the open fan near his feet and raises it high with his whole body stretching up.']),
       'b': ('hatN', 'damN', 12, 'Quick sharp movement, no motion lines', [
            'the raised fan snaps completely shut into a short stick, he pulls it back to his shoulder and lunges forward, thrusting its tip straight ahead.',
            'he flicks the fan closed, steps forward with a long stride and stabs forward with the closed fan like a fencer.']),
       'p': ('damN', 'damN', 12, 'Very fast repeated stabs, no motion lines', [
            'he pulls the closed fan back to his chest and stabs forward again, three quick thrusts one after another like a fencer, feet shuffling forward.',
            'rapid fencing: the arm with the closed fan jabs forward, back, forward, back, forward, his hair bouncing.']),
       'c': ('damN', 'chanN', 12, 'One fast low spin, no motion lines', [
            'he drops very low, puts one hand on the ground and spins around once with one leg stretched out flat, sweeping it along the ground, while the fan opens in his other hand.',
            'he squats down and whirls in a full circle close to the ground, the long leg sweeping around, ending with the leg stretched out in front and the open fan raised.']),
       'd': ('chanN', 'bayN', 12, 'Explosive leap, no motion lines', [
            'he pushes off the ground from the squat, springs up into the air and shoots one leg straight forward in a flying side kick.',
            'he bounces up from the low pose, knees tucked, then snaps his leg out forward in the air, the open fan streaming behind.']),
       'e': ('bayN', 'conN', 12, 'Landing then slow coil, no motion lines', [
            'he lands softly with bent knees, folds the fan shut and draws it to his far hip, twisting his body away like a swordsman about to draw.',
            'his feet touch down, the fan snaps closed, he sinks into a low wide stance and winds his upper body back, holding the closed fan at his hip.']),
       'f': ('conN', 'ketN', 12, 'One giant powerful spin, no motion lines', [
            'he explodes out of the coil, the fan flies open and he whirls around once in a full circle with the fan at arm length, ending in a wide proud stance with both arms spread.',
            'he draws the fan like a sword, it opens wide and sweeps all the way around him in one full turn, hair and robe whirling, then he stops with arms open.']),
       'h': ('ketN', 'ketN', 8, 'Very slow, no motion lines', [
            'he holds the pose without moving, only hair, ribbons, sleeves and robe stream in the wind.', 'the pose stays exactly the same like a statue, only hair and cloth flutter.']),
       'g': ('ketN', 'the', 12, 'Slow relaxed movement, no motion lines', [
            'he lowers his arms, draws his feet together and brings the open fan back in front of him into his relaxed stance.', 'he relaxes calmly, the fan returning to his usual hold in his ready stance.'])}
for _d, (_a, _b, _n, _k, _ms) in _D5.items():
    m.DOAN[('kn5_boong', _d)] = (_a, _b, _n, [])
    for _h in ('east', 'south', 'north'): m.RIENG[('kn5_boong', _d, _h)] = [_S + _k + ': ' + _N + x + {'east': '', 'south': ' He ends facing the viewer.', 'north': ' Seen strictly from behind in every frame, only the back of his head and long hair.'}[_h] for x in _ms]
m.BO = {}
# Quạt Lăn Vai (19/12): a hất quạt lên đầu ngón tay (0-6), b quạt xoay trên ngón tay, người xoay mềm (7-15), c quạt lăn dọc tay qua vai (16-22), d lăn sang tay kia, quét một nhịp (23-29),
# x xoay thấp trọn vòng, mép quạt lướt qua cả vòng (30-38), e đứng lên, gập quạt "xoạch" (39-44, gập ở 42), giữ (45-48), g bật mở quạt về thủ (49-54).
# Bản 3x = bản 1x đã nhờ PixelLab xóa vệt vòng cung (hàm sach). x hướng lên = ghép từ x/east_12 (phải -> mặt -> trái -> lưng), vì mặt trước ở bản hướng lên ra áo khác.
# Đoạn f (giữ quạt khép) bỏ: cả hai bản đều bật ra chiếc quạt khác màu.
_A = [0, 1, 2, 3, 4, 5, 6]; _B = [1, 2, 3, 4, 5, 6, 7, 8, 10]; _C = [1, 2, 3, 4, 5, 6, 8]; _D = [2, 3, 4, 5, 6, 7, 9]; _X = [1, 2, 3, 4, 5, 6, 7, 8, 10]; _E = [1, 2, 3, 4, 5, 7]; _G = [9, 10, 11, 12]
m.BO['kn1_lan_vai'] = {
    'east': [('a', 12, _A), ('b', 12, _B), ('c', 11, _C), ('d', 32, _D), ('x', 12, _X), ('e', 11, _E), ('e', 11, _G), ('g', 12, [1, 2, 3, 4, 6, 12])],
    'south': [('a', 11, _A), ('b', 12, _B), ('c', 11, _C), ('d', 31, [1, 2, 3, 4, 5, 6, 7]), ('x', 12, _X), ('e', 11, [2, 3, 4, 5, 6, 7]), ('e', 11, _G), ('g', 12, [1, 3, 4, 5, 6, 12])],
    'north': [('a', 11, _A), ('b', 12, _B), ('c', 11, _C), ('d', 32, _D), ('x', 11, [1]), ('x', 12, [7, 1, 2, 3, 4, 5], 'east'), ('x', 11, [9, 11]), ('e', 11, _E), ('e', 11, _G), ('g', 12, [2, 3, 4, 6, 8, 12])]}

# Quạt Của Bà Lão (19/12): a rút quạt rồi tát (0-8, trúng ở 5), b hất ngược lên (9-15, trúng ở 13), c lùi lấy đà (16-19), d nhún, cười, chỉ tay (20-28), e quạt một phát (29-34, trúng ở 32), f giữ, tóc áo bay (35-43), g về thủ (44-49).
# Bản 3x = đã xóa vệt (sach). e hướng lên ghép 12 (rút quạt sang trái) rồi 31/11 (vung ra), vì 11 đầu đoạn quay mặt trước. f hướng lên bỏ khung 2-5: viền quạt ngả cam.
m.BO['kn2_ba_lao'] = {
    'east': [('a', 12, [1, 2, 3, 4, 5]), ('a', 32, [6, 7]), ('a', 12, [8, 10]), ('b', 12, [1, 2, 3]), ('b', 32, [4, 5]), ('b', 12, [6, 8]), ('c', 11, [1]), ('c', 31, [2]), ('c', 11, [3, 5]), ('d', 12, _9 := [0, 1, 2, 3, 4, 5, 6, 7, 8]), ('e', 11, [1, 2]), ('e', 31, [3, 4]), ('e', 11, [5, 6]), ('f', 12, _9), ('g', 12, [1, 2, 3, 4, 6, 12])],
    'south': [('a', 12, [1, 2, 3, 4]), ('a', 32, [5, 6, 7]), ('a', 12, [9, 10]), ('b', 11, [1, 2, 3, 4, 5, 6, 8]), ('c', 11, [1]), ('c', 31, [2]), ('c', 11, [3, 5]), ('d', 12, _9), ('e', 12, [2, 3]), ('e', 32, [4, 5, 6]), ('e', 12, [7]), ('f', 12, _9), ('g', 11, [1, 2, 3, 4, 6, 12])],
    'north': [('a', 12, [1, 2, 3, 4, 5]), ('a', 32, [6]), ('a', 12, [7, 8, 10]), ('b', 11, [2, 3, 4, 5, 6, 7, 8]), ('c', 11, [1]), ('c', 31, [2]), ('c', 11, [3, 5]), ('d', 11, _9), ('e', 12, [2, 3]), ('e', 31, [5, 6]), ('e', 11, [7, 8]), ('f', 11, [0, 1, 7, 8, 7, 6, 1, 0, 8]), ('g', 12, [1, 2, 3, 4, 6, 12])]}

# làm lại 19/12 (duyệt kiểu A Gió sợi mảnh): phẩy 1 (0-6, múc gió về ở 3), phẩy 2 (7-14, múc ở 10), lấy đà (15-18), nhún (19-24), quạt bay đi (25-30, trúng 27, xuống 28), giữ (31-39), về thủ (40-45)
_C2 = [('c', 11, [1]), ('c', 31, [2]), ('c', 11, [3, 5])]; _G2 = [1, 2, 3, 4, 6, 12]; _N2 = [0, 1, 3, 4, 5, 7]
m.BO['kn2_ba_lao'] = {
    'east': [('k1', 12, [1, 2, 3, 4, 5, 6, 8]), ('k2', 12, [1, 2]), ('b', 11, [1, 3, 5, 6]), ('k2', 12, [9, 10])] + _C2 + [('d', 12, _N2), ('e', 11, [1, 2]), ('e', 31, [3, 4]), ('e', 11, [5, 6]), ('f', 12, _9), ('g', 12, _G2)],
    'south': [('k1', 11, [1, 2, 4]), ('k1', 31, [5, 6]), ('k1', 11, [7, 8]), ('k2', 12, [1, 2, 4, 6]), ('k2', 32, [7]), ('k2', 12, [8, 9, 10])] + _C2 + [('d', 12, _N2), ('e', 12, [2, 3]), ('e', 32, [4, 5, 6]), ('e', 12, [7]), ('f', 12, _9), ('g', 11, _G2)],
    'north': [('k1', 12, [1, 2, 3, 4, 5, 6, 8]), ('k2', 12, [1, 2]), ('b', 11, [3, 5, 6, 7]), ('k2', 12, [9, 10])] + _C2 + [('d', 11, _N2), ('e', 12, [2, 3]), ('e', 31, [5, 6]), ('e', 11, [7, 8]), ('f', 11, [0, 1, 7, 8, 7, 6, 1, 0, 8]), ('g', 12, _G2)]}

# Say Sóng (19/12): s chạy loạng choạng (0-11), a chúi tới vả quạt (12-15, trúng ở 13), b hích hông (16-21, trúng 18), c ngả ra sau đá hất (22-27, trúng 23), d hạ chân, xoay vả (28-36, quạt quét 29-34), e lảo đảo giữ (37-45), f về thủ (46-51).
# Bản 3x = đã xóa vệt. Hướng lên: vòng xoay mượn khung mặt trước của d/south và khung lưng của d/east (bản hướng lên ra áo khác màu); b dùng bản 14 (không quay mặt).
_S3 = list(range(1, 13)); _K3 = [('c', 11, [1]), ('c', 31, [2]), ('c', 11, [3, 4, 6, 8])]
m.BO['kn3_say_song'] = {
    'east': [('s', 12, _S3), ('a', 11, [5]), ('a', 31, [6]), ('a', 11, [7, 8]), ('b', 11, [1, 2, 3, 4, 5, 7])] + _K3 + [('d', 11, [1]), ('d', 32, [1, 2, 3]), ('d', 12, [4, 5, 6, 7, 9]), ('e', 12, _9), ('f', 12, _G2)],
    'south': [('s', 12, _S3), ('a', 11, [6]), ('a', 31, [7]), ('a', 11, [8, 10]), ('b', 11, [1, 2, 3, 5, 6, 8])] + _K3 + [('d', 11, [1]), ('d', 32, [1, 2, 3]), ('d', 12, [4]), ('d', 32, [5]), ('d', 12, [6, 7, 9]), ('e', 12, _9), ('f', 12, _G2)],
    'north': [('s', 12, _S3), ('a', 12, [5]), ('a', 32, [6]), ('a', 12, [7, 9]), ('b', 14, [1, 2, 6, 7, 8, 10]), ('c', 11, [1]), ('c', 31, [2]), ('c', 11, [4, 5, 6, 8])] + [('d', 11, [1, 2]), ('d', 12, [6], 'south'), ('d', 12, [5, 4], 'east'), ('d', 11, [7, 8, 9, 11]), ('e', 12, _9), ('f', 11, _G2)]}

# Cầu Gió (19/12): a múc gió, tâng cầu (0-7), b đập cú 1 (8-14, trúng 12), c chạy theo, cúi xuống (15-24), d hất cú 2 (25) rồi nhảy vọt (26-30), e đập cú 3 (31-36, trúng 33), h giữ (37-45), g về thủ (46-51). Bản 3x = đã xóa vệt.
m.BO['kn4_cau_gio'] = {
    'east': [('a', 11, [1]), ('a', 31, [2, 3]), ('a', 11, [4, 5, 6, 8, 10]), ('b', 12, [1, 2, 3, 5]), ('b', 32, [7]), ('b', 12, [9, 11]), ('c', 12, [2, 3, 4, 5, 6, 8, 9, 11, 12, 14]), ('d', 11, [1]), ('d', 31, [2, 3]), ('d', 11, [4, 6, 8]), ('e', 12, [1, 3]), ('e', 32, [4]), ('e', 12, [6, 7, 8]), ('h', 11, _9), ('g', 12, _G2)],
    'south': [('a', 11, [1]), ('a', 31, [2]), ('a', 11, [3, 4, 5, 6, 8, 10]), ('b', 12, [2, 3, 5, 7, 9, 10, 12]), ('c', 12, [1, 2, 3, 5, 6, 7, 9, 10, 12, 14]), ('d', 11, [1]), ('d', 31, [2, 3]), ('d', 11, [4, 5, 7]), ('e', 12, [1, 2]), ('e', 32, [5]), ('e', 12, [6, 7, 9]), ('h', 11, _9), ('g', 12, _G2)],
    'north': [('a', 13, [1, 2, 3, 4, 5, 6, 7, 8]), ('b', 12, [1, 3, 4, 6]), ('b', 32, [9]), ('b', 12, [10, 12]), ('c', 12, [1, 2, 3, 4, 5, 6, 7, 8, 10, 13]), ('d', 11, [1]), ('d', 31, [2]), ('d', 11, [4, 5, 6, 8]), ('e', 12, [1, 2]), ('e', 32, [4]), ('e', 12, [5, 6, 8]), ('h', 12, _9), ('g', 12, _G2)]}

# Trận Trên Boong (19/12): a phẩy quạt gọi thuyền (0-8, gọi ở 3), b gập quạt, đâm nhát 1 (9-14, trúng 13), p đâm nhát 2, 3 (15-20, trúng 16, 19; ghép từ đoạn b vì đoạn p tự sinh hiện quạt vàng lạ),
# c xoay thấp quét chân (21-27, trúng 25), d bật lên đá bay (28-34, trúng 32), e đáp, thu quạt bên hông (35-43), f xoay trọn vòng, quạt bung lớn (44-52, quét 46-50), h giữ (53-61), g về thủ (62-67). Bản 3x = đã xóa vệt.
# Hướng lên: vòng xoay ở c, f mượn khung hướng xuống (mặt trước của bản hướng lên ra áo khác màu).
m.BO['kn5_boong'] = {
    'east': [('a', 12, [1, 2, 3]), ('a', 32, [4, 5]), ('a', 12, [6, 7, 8, 10]), ('b', 12, [2, 3, 4, 5, 9, 10]), ('b', 12, [7, 9, 10, 6, 9, 12]), ('c', 32, [2]), ('c', 12, [3, 4]), ('c', 32, [5, 6]), ('c', 12, [8, 9]),
             ('d', 11, [2, 4, 5]), ('d', 12, [4, 5, 7, 9]), ('e', 11, [1, 2, 3, 4, 5, 6, 7, 8, 10]), ('f', 11, [1, 2, 3, 4, 5, 6, 7, 8, 9]), ('h', 11, _9), ('g', 12, _G2)],
    'south': [('a', 12, [1, 2, 3, 4]), ('a', 32, [5, 6]), ('a', 12, [7, 8, 10]), ('b', 12, [1, 2, 3, 4, 6, 7]), ('b', 12, [4, 6, 7, 3, 6, 9]), ('c', 12, [2, 3, 4]), ('c', 32, [5, 6, 7]), ('c', 12, [9]),
              ('d', 11, [1]), ('d', 12, [2, 3, 4, 5, 7, 9]), ('e', 12, [1, 2, 4, 5, 6, 7, 8, 9, 11]), ('f', 11, [1, 2, 3, 4, 5, 6, 7, 8, 9]), ('h', 12, _9), ('g', 12, _G2)],
    'north': [('a', 12, [2, 3, 4]), ('a', 32, [5, 6]), ('a', 12, [7, 8, 9, 10]), ('b', 12, [4, 5, 7, 8]), ('p', 12, [2, 7]), ('b', 11, [5]), ('p', 12, [2, 7]), ('b', 12, [8]), ('p', 12, [11]), ('b', 11, [12]),
              ('c', 11, [1]), ('c', 12, [4], 'south'), ('c', 32, [5, 6], 'south'), ('c', 31, [7]), ('c', 11, [9, 10]), ('d', 11, [1]), ('d', 12, [3, 4, 5, 6, 8, 10]), ('e', 11, [1, 2, 3, 4, 5, 6, 7, 8, 10]),
              ('f', 12, [1]), ('f', 11, [5, 6, 7, 3, 4], 'south'), ('f', 11, [7, 8, 10]), ('h', 11, _9), ('g', 12, _G2)]}

def khoi(a, nho=90):
    """Giữ người và chiếc quạt đang bay rời tay; bỏ bụi, vệt rời (khối dưới nho điểm)."""
    import numpy as np; from scipy import ndimage; from PIL import Image
    x = np.array(a); l, n = ndimage.label(x[..., 3] > 0, structure=np.ones((3, 3))); z = ndimage.sum(x[..., 3] > 0, l, range(1, n + 1))
    for i, v in enumerate(z):
        if v < nho: x[l == i + 1] = 0
    return Image.fromarray(x)


m.cn.khoi_lon = khoi


VK = 'a folding war fan with dark ribs and a pale blue wave-painted leaf'


def sach(don, viec):
    """viec: 'd/south_11/2,3,4,5' ... (cộng lại tối đa 4 khung): nhờ PixelLab xóa vệt vòng cung -> doan/<d>/<h>_<bản+20>."""
    import re, shutil, subprocess, time; from PIL import Image; import don_gen as dg; from xoa_vet import MO, bo_cham
    V = []
    for v in viec:
        d, hb, ks = v.split('/'); h, b = hb.split('_'); g = f'{m.G}{don}/doan/{d}/{hb}'; r = f'{m.G}{don}/doan/{d}/{h}_{int(b) + 20}'
        if not os.path.isdir(r): shutil.copytree(g, r)
        V += [(f'{g}/{int(k):02d}.png', f'{r}/{int(k):02d}.png') for k in ks.split(',')]
    assert len(V) <= 4; U = []
    for i, (g, r) in enumerate(V): t = f'{m.G}_s{os.getpid()}_{i}.png'; Image.open(g).convert('RGBA').crop((23, 32, 151, 160)).save(t); U.append(dg.ai.tai_len(t)); os.remove(t)
    t = dg.ai.mcp('edit_image', dict(image_urls=U, description=MO.format(vk=VK), width=128, height=128, no_background=True)); j = re.search(r'job_id"?\W+([0-9a-f-]{36})', t)
    if not j: raise SystemExit(t[:500])
    j = j.group(1)
    for _ in range(50):
        time.sleep(8)
        if 'completed' in dg.ai.mcp('get_image', dict(job_id=j)): break
    for i, (g, r) in enumerate(V):
        subprocess.run(['curl', '-sS', '-L', '--fail', '-o', r + '.tmp', f'https://api.pixellab.ai/mcp/images/{j}/download?index={i}'], check=True)
        W = Image.new('RGBA', Image.open(g).size); W.paste(Image.open(r + '.tmp').convert('RGBA'), (23, 32)); W.save(r); os.remove(r + '.tmp'); print(r, bo_cham(r, g), flush=True)


if __name__ == '__main__':
    a = sys.argv
    if a[1] == 'gen':
        don, ds = a[2], a[3].split(','); hs = a[4].split(',') if len(a) > 4 else ['east', 'south', 'north']; bs = [int(x) for x in a[5].split(',')] if len(a) > 5 else [11, 12]
        with ThreadPoolExecutor(12) as ex: list(ex.map(lambda q: m.mot(don, *q), [(d, h, b) for d in ds for h in hs for b in bs]))
    elif a[1] == 'bang': m.bang(a[2], a[3], a[4])
    elif a[1] == 'sach': sach(a[2], a[3:])
    elif a[1] == 'dang':
        ds = a[2].split(',')
        with ThreadPoolExecutor(6) as ex: list(ex.map(m.dang, ds))
        if len(a) > 3: m.xem_dang(ds, a[3])
    elif a[1].startswith('kn'): m.lam(a[1])
