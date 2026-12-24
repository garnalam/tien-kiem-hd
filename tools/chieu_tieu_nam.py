"""5 chiêu (phím 1-5) của Hỏa phi tiêu nam Dạ Ảnh: tạo dáng, gen chuyển động, chọn khung. Dùng máy của trượng nam (tools/chieu_truong_nam.py) như đao nữ.
Đánh xa, sát thủ che mặt, năm năm chỉ học BẮT tiêu: ném gì ra cũng biết nó về đâu. Truyện: docs/truyen_nhan_vat/vung_hoa.md.
   python tools/chieu_tieu_nam.py dang keoN,nemN [ảnh xem]   |   gen kn1_doi_da a,b [hướng] [bản]   |   bang kn1_doi_da a <ảnh>   |   kn1_doi_da
dang/the = trạng thái Cam_tieu_to (cầm tiêu to trong tay, cam_id.txt), dang/khong = Tay_khong (khong_id.txt): dáng tay không tạo từ đây.
1. Dội Đá (kn1_doi_da, user chọn phác A 21/12): ném tiêu thật thấp, tiêu dội qua năm con (sợi sắt đỏ nối), anh đứng chờ tay không, tiêu về đúng tay,
   bắt được thì mọi vết cứa cùng bùng lửa, anh quay lưng, cả bầy khuỵu một lượt.
2. Ghim Bóng (kn2_ghim_bong, phác B 21/12): ném chúc tiêu cắm đất giữa bầy, lửa chạy vào bóng từng con, bóng cháy giữ chân; giật tay, tiêu về, bóng rách, cả bầy khuỵu.
BỘ NINJA (21/12, user chê bộ cũ, chốt 5 chiêu ninja): 1 Ảnh Bộ Liên Trảm (kn1_lien_tram): lao chữ Z, cầm tiêu cắt, đá xoay, lộn nghiêng ném ngược bắt lại, đáp quỳ, đường Z bốc lửa.\n   2 Yên Ẩn (kn2_yen_an): bom khói biến mất, chớp hiện sau lưng 3 con đâm, lộn vào khói, về chỗ cũ búng tay, lửa đen đỏ bùng.\n3. Thằng Tiêu (kn3_thang_tieu, phác B 21/12, đã bỏ): tiêu buộc dây lửa, đá tiêu ra, bắn thẳng, vắt qua vai, quất số tám, bắt lại. Thân tay không; dây + tiêu dựng trong GIF."""
import os, re, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chieu_truong_nam as m
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
ai = m.ai
HU = ('east', 'south', 'north')
m.G = 'gen_ai/don_moi/hoa_tieu4_nam/'; m.GOC = open(m.G + 'cam_id.txt').read().strip()[:36]; m.THE = {}; m.TU = {}
m.GIU = (' Same young man, same face, spiky auburn red hair in a high ponytail, red headband with a small gold plate, black cloth mask over nose and mouth, long red ribbons, '
         'black and dark crimson assassin outfit with gold trim, red sash, gold and black boots, same body size. Empty background, no fire, no effects.')
_T = ' Eyes sharp and calm above the mask, silent deadly assassin.'
_TIEU = ' He holds exactly one huge four-bladed shuriken, the same one: dark iron with glowing orange-red edges and a round red-black centre, same big size as before, gripped by its centre.'
_KHONG = ' Both hands are completely empty: no shuriken in his hands and none on his back.'
m.DANG = {
    'keoN': 'Winding up a low flat sidearm throw: deep low crouch, knees bent, torso twisted far back, his throwing arm pulled back behind his hip, the huge shuriken held flat and low behind him, his other arm stretched forward pointing at the target.' + _TIEU + _T,
    'nemN': 'The instant right after a low flat sidearm throw: deep low lunge, torso twisted forward, his throwing arm fully extended straight forward at waist height with open fingers, his other arm swung back behind him, ponytail and ribbons flying forward.' + _KHONG + _T,
    'choN': 'Waiting calmly for his returning weapon: standing upright and still, feet apart, one open hand raised loosely in front of his chest with fingers relaxed, ready to catch, the other hand resting behind his back, eyes following something far ahead.' + _KHONG + _T,
    'batN': 'Catching: standing firm, one arm raised forward at head height, his hand gripping the centre of the huge shuriken that just flew into it, the shuriken held up beside his head, the other hand behind his back, ribbons blown back.' + _TIEU + _T,
    'xongN': 'Calm finishing pose: standing straight, body turned half away, holding the huge shuriken low beside his leg with a relaxed arm, the other hand behind his back, eyes closed, ribbons settling.' + _TIEU + _T,
}
for _k in ('nemN', 'choN'): m.TU[_k] = 'khong'
m.MAT = {'east': 'His face stays in side profile looking to the right.', 'south': 'He faces the viewer, the black mask covers his nose and mouth.', 'north': 'Seen from behind, his face is not visible.'}
m.NGUOI = 'a chibi masked young man with spiky red hair in a ponytail, red headband and ribbons, black and crimson assassin outfit, a huge four-bladed dark iron shuriken with glowing red edges'
m.SACH = 'Only his body, clothes, hair and shuriken exist: no fire, no light arcs, no trail, no smear, no ground, empty background.'
_C = 'Slow motion at constant slow speed, every frame is a clean sharp pose, no smear, no swoosh. No ground is drawn. He stays at the same spot in the picture. '
_LB = 'We see only his back and the back of his head the whole time, he never turns, his face is never visible. '
_E = {'east': ' He keeps facing right.', 'south': ' He keeps facing the viewer.', 'north': ''}
m.DOAN = {}; m.RIENG = {}
for _d, _a, _b, _x, _y in (
        ('a', 'the', 'keoN', 'he sinks into a low crouch, twisting his torso back and pulling the huge shuriken back behind his hip, his other arm pointing forward.', 'he sinks into a low crouch, pulling the huge shuriken back to his right side, his other arm pointing forward.'),
        ('b', 'keoN', 'nemN', 'he whips his throwing arm forward low and flat and lets the shuriken go, his torso untwisting, ending with his arm stretched forward and his hand open and empty.', 'he whips his throwing arm forward and lets the shuriken go, ending with his arm stretched forward and his hand open and empty.'),
        ('c', 'nemN', 'choN', 'he slowly rises from the lunge and stands upright and calm, one open hand raised in front of his chest, the other hand going behind his back.', 'he slowly rises from the lunge and stands upright and calm, one hand going behind his back.'),
        ('d', 'choN', 'choN', 'he stands perfectly still and calm with empty hands, only his ponytail, ribbons and the hem of his clothes sway, his eyes follow something moving far ahead.', 'he stands perfectly still with empty hands, only his ponytail, ribbons and the hem of his clothes sway.'),
        ('e', 'choN', 'batN', 'he raises his open hand forward to head height and his fingers close around the centre of the huge shuriken that arrives into his hand.', 'he raises one hand to head height and catches the huge shuriken that arrives into his hand.'),
        ('f', 'batN', 'xongN', 'he slowly lowers the caught shuriken down beside his leg, turns his body half away and closes his eyes.', 'he slowly lowers the caught shuriken down beside his leg and stands calm.'),
        ('g', 'xongN', 'xongN', 'he stands perfectly still with eyes closed, only his ponytail and ribbons settle and sway.', 'he stands perfectly still, only his ponytail and ribbons settle and sway.'),
        ('i', 'xongN', 'the', 'he opens his eyes, turns back and raises the shuriken into his usual ready stance.', 'he turns back and raises the shuriken into his usual ready stance.')):
    m.DOAN[('kn1_doi_da', _d)] = (_a, _b, 8, [])
    for _h in HU: m.RIENG[('kn1_doi_da', _d, _h)] = [_C + (_LB + _y if _h == 'north' else _x + _E[_h])] + [_C + 'Tiny gentle movement. ' + (_LB + _y if _h == 'north' else _x + _E[_h])]

# bản 14-15 (21/12): b, c bản 11-12 bị AI vẽ vệt lửa vung và tiêu bay -> lời chỉ tả thân người, tiêu biến khỏi tay, không vẽ ở đâu cả
_KO = ' The shuriken is simply gone from the picture: it is not drawn anywhere, not flying, no trail, no fire, no arc, no swoosh, nothing in the air.'
for _h in HU:
    _x = {'east': 'his arm moves forward from behind his hip to straight in front of him at waist height while his body untwists and leans forward; from the third frame on his open hand is empty.',
          'south': 'his arm moves from his side out to the left at waist height while his body untwists; from the third frame on his open hand is empty.',
          'north': 'his right arm moves forward low while his body untwists; from the third frame on his hand is empty.'}[_h]
    _y = 'he slowly rises from the low lunge and stands upright and calm, his empty open hand raised in front of his chest, the other hand going behind his back.'
    m.RIENG[('kn1_doi_da', 'b', _h)] += [_C + (_LB if _h == 'north' else '') + _x + _KO + _E[_h]] * 2
    m.RIENG[('kn1_doi_da', 'c', _h)] += [_C + (_LB if _h == 'north' else '') + _y + _KO + _E[_h]] * 2


# 2. Ghim Bóng (kn2_ghim_bong, user chọn phác B 21/12): ném chúc tiêu cắm đất giữa bầy, lửa chạy vào bóng từng con, bóng cháy -> chôn chân;
#    anh đứng chỉ hai ngón tay xuống đất giữ chúng; giật tay -> tiêu bật về tay, bóng rách toạc, cả bầy khuỵu rạp.
m.DANG.update({
    'camN': 'Winding up a hard downward overhand throw: standing tall on his toes, his throwing arm raised high above and behind his head holding the huge shuriken up high, his other arm stretched forward and down pointing at the ground ahead, body arched back.' + _TIEU + _T,
    'cam2N': 'The instant right after a hard downward overhand throw at the ground ahead: body bent sharply forward, his throwing arm whipped down and fully extended toward the ground in front of him with open fingers, his other arm swung back behind him, ponytail and ribbons flying forward.' + _KHONG + _T,
    'chiN': 'Holding a binding command: standing perfectly upright and still, his right arm stretched forward and down at a slant with index and middle fingers together pointing at the ground far ahead, the other fingers closed, his left hand resting behind his back, cold stare.' + _KHONG + _T,
    'giatN': 'Yanking back hard: leaning back with his weight on the back foot, his right fist pulled back hard to his chest as if ripping something out of the ground with an invisible string, his left hand open forward, ribbons flying back.' + _KHONG + _T,
})
for _k in ('cam2N', 'chiN', 'giatN'): m.TU[_k] = 'khong'
for _d, _a, _b, _x, _y in (
        ('a', 'the', 'camN', 'he rises onto his toes and lifts the huge shuriken high above and behind his head, his other arm pointing forward and down.', 'he lifts the huge shuriken high above his head, his other arm pointing forward and down.'),
        ('b', 'camN', 'cam2N', 'he whips his throwing arm down hard toward the ground ahead and lets the shuriken go, his body bending forward, ending with his arm stretched down and his hand open and empty.', 'he whips his throwing arm down hard and lets the shuriken go, ending with his arm stretched down and his hand open and empty.'),
        ('c', 'cam2N', 'chiN', 'he slowly straightens up and stands still, his right arm stays stretched forward and down with two fingers pointing at the ground ahead, his left hand goes behind his back.', 'he slowly straightens up and stands still, one arm pointing forward and down, the other hand going behind his back.'),
        ('d', 'chiN', 'chiN', 'he stands perfectly still pointing two fingers at the ground ahead, his arm trembles very slightly with effort, only his ponytail, ribbons and the hem of his clothes sway.', 'he stands perfectly still pointing at the ground ahead, only his ponytail, ribbons and the hem of his clothes sway.'),
        ('e', 'chiN', 'giatN', 'his pointing hand closes into a fist and he yanks it back hard to his chest, leaning back onto his back foot, his left hand opening forward.', 'his pointing hand closes into a fist and he yanks it back hard to his chest, leaning back.'),
        ('f', 'giatN', 'batN', 'he raises his open hand forward to head height and his fingers close around the centre of the huge shuriken that arrives into his hand.', 'he raises one hand to head height and catches the huge shuriken that arrives into his hand.'),
        ('g', 'batN', 'the', 'he lowers the caught shuriken and settles back into his usual ready stance.', 'he lowers the caught shuriken and settles back into his usual ready stance.')):
    m.DOAN[('kn2_ghim_bong', _d)] = (_a, _b, 8, [])
    for _h in HU: m.RIENG[('kn2_ghim_bong', _d, _h)] = [_C + (_LB + _y if _h == 'north' else _x + _E[_h])] + [_C + 'Tiny gentle movement. ' + (_LB + _y if _h == 'north' else _x + _E[_h])]


# 3. Thằng Tiêu (kn3_thang_tieu, user chọn phác B 21/12, "phi tiêu phải có động tác mãn nhãn"): tiêu buộc sợi dây lửa, múa như dây phi tiêu.
#    Thân người tay không, KHÔNG vẽ dây và tiêu (dây + tiêu dựng trong gif_chieu_tieu_nam.py theo đường múa).
_DAY = ' Both hands are empty: no shuriken, no rope, no chain, no string anywhere, nothing in his hands.'
m.DANG.update({
    'daN': 'A high front kick: standing on his left leg, his right leg kicked straight up high in front of him at head height, his left hand pulled back beside his hip, his right arm stretched forward for balance, body leaning back.' + _DAY + _T,
    'banN': 'Shooting forward: deep wide front stance, his right arm fully extended straight forward at shoulder height with the fist closed, his left hand pulled back hard beside his hip, body leaning forward.' + _DAY + _T,
    'vaiN': 'Turning and guiding something over his shoulder: body twisted to look back over his right shoulder, his right arm raised high above his head with the elbow bent, his left knee lifted high, standing on one leg.' + _DAY + _T,
    'quatN': 'Whipping in a big figure-eight: low wide horse stance, both arms swung across in front of his body to the left side, hands together low, body twisted, ribbons flying.' + _DAY + _T,
    'quat2N': 'Whipping in a big figure-eight: low wide horse stance, both arms swung across in front of his body up to the right side above his shoulder, hands together high, body twisted the other way, ribbons flying.' + _DAY + _T,
})
for _k in ('daN', 'banN', 'vaiN', 'quatN', 'quat2N'): m.TU[_k] = 'khong'
for _d, _a, _b, _x, _y in (
        ('a', 'the', 'daN', 'he drops the huge shuriken down to his foot and kicks his right leg straight up high in front of him, standing on his left leg, his left hand pulling back to his hip.', 'he kicks his right leg straight up high in front of him, standing on his left leg.'),
        ('b', 'daN', 'banN', 'he brings his kicking leg down into a deep wide front stance and punches his right arm straight forward at shoulder height, his left hand snapping back to his hip.', 'he brings his leg down into a deep stance and punches his right arm straight forward, his left hand snapping back to his hip.'),
        ('c', 'banN', 'vaiN', 'he pulls his right arm back and up high over his head with the elbow bent, turning his body to look back over his right shoulder, lifting his left knee high.', 'he pulls his right arm up high over his head, turning his body and lifting one knee high.'),
        ('d', 'vaiN', 'quatN', 'he steps down into a low wide horse stance and swings both arms down and across in front of his body to the left side.', 'he steps down into a low wide stance and swings both arms down and across in front of his body.'),
        ('e', 'quatN', 'quat2N', 'he swings both arms up and across in front of his body to the right side above his shoulder, twisting his body the other way, staying in the low wide stance.', 'he swings both arms up and across in front of his body to the other side, staying in the low wide stance.'),
        ('f', 'quat2N', 'quatN', 'he swings both arms down and across in front of his body back to the left side, staying in the low wide stance.', 'he swings both arms down and across in front of his body back to the other side, staying in the low wide stance.'),
        ('g', 'quatN', 'batN', 'he rises from the stance and raises his right hand forward to head height, his fingers close around the centre of the huge shuriken that arrives into his hand.', 'he rises and raises one hand to head height and catches the huge shuriken that arrives into his hand.'),
        ('h', 'batN', 'the', 'he lowers the caught shuriken and settles back into his usual ready stance.', 'he lowers the caught shuriken and settles back into his usual ready stance.')):
    m.DOAN[('kn3_thang_tieu', _d)] = (_a, _b, 8, [])
    _K = '' if _d in ('g', 'h') else ' No rope, no shuriken, nothing in his hands, no fire, no swoosh.'
    for _h in HU: m.RIENG[('kn3_thang_tieu', _d, _h)] = [_C + (_LB + _y if _h == 'north' else _x + _E[_h]) + _K] + [_C + 'Tiny gentle movement. ' + (_LB + _y if _h == 'north' else _x + _E[_h]) + _K]


# 1 MỚI. Ảnh Bộ Liên Trảm (kn1_lien_tram, user chốt bộ 5 chiêu ninja 21/12): lao chữ Z giữa bầy, cầm tiêu cắt như dao, đá xoay, lộn nghiêng ném ngược ra sau
#    rồi bắt lại, đáp quỳ; đường chữ Z bốc lửa. Thân TAY KHÔNG (AI không được vẽ tiêu); phi tiêu gốc dán trong gif_chieu_tieu_nam.py.
_KN = ' His hands hold nothing at all: no shuriken, no knife, no weapon anywhere in the picture.'
m.DANG.update({
    'laoN': 'Dashing forward extremely low and fast: body leaning far forward almost horizontal, right arm swept back behind him with an empty closed fist, left arm forward, back leg stretched, ribbons streaming straight back.' + _KN + _T,
    'catN': 'A wide horizontal slash: deep forward lunge, his right arm swept across in front of his body to the far side with an empty closed fist at chest height, torso twisted, left arm back.' + _KN + _T,
    'daxN': 'A spinning hook kick in the air: both feet off the ground, body leaning back, his right leg whipped high around in front at head height, arms tucked to his chest.' + _KN + _T,
    'luonN': 'An aerial cartwheel: in mid air, body sideways and upside down, head down, legs spread wide above, his right arm flung back toward where he came from with an open empty hand.' + _KN + _T,
    'datN': 'Landing in a low crouch on one knee, left hand touching the ground, right arm stretched out behind him with an empty closed fist, head down, ribbons settling.' + _KN + _T,
})
for _k in ('laoN', 'catN', 'daxN', 'luonN', 'datN'): m.TU[_k] = 'khong'
_NS = ' No shuriken, no weapon, no fire, no swoosh, no trail.'
for _d, _a, _b, _x, _y in (
        ('a', 'the', 'laoN', 'he drops low and leans far forward into a fast dash, his right arm sweeping back behind him with a closed fist, ribbons streaming back.', 'he drops low and leans forward into a dash, one arm sweeping back.'),
        ('b', 'laoN', 'catN', 'he plants his front foot into a deep lunge and sweeps his right fist across in front of his body in a wide flat slash, torso twisting.', 'he plants into a deep lunge and sweeps one fist across in front of him in a wide flat slash.'),
        ('c', 'catN', 'daxN', 'he springs off the ground, spinning, and whips his right leg high around in a hook kick, arms tucked.', 'he springs up spinning and whips one leg high around in a hook kick.'),
        ('d', 'daxN', 'luonN', 'he turns sideways in the air into a cartwheel, going upside down, legs spreading wide above, his right arm flinging back with an open hand.', 'he turns sideways in the air into a cartwheel, going upside down, legs spreading wide above.'),
        ('e', 'luonN', 'datN', 'he comes down out of the cartwheel and lands in a low crouch on one knee, left hand touching the ground, right arm stretched out behind him.', 'he comes down out of the cartwheel and lands in a low crouch on one knee, one hand touching the ground.'),
        ('f', 'datN', 'the', 'he rises from the crouch and settles back into his usual ready stance holding the huge shuriken.', 'he rises from the crouch and settles back into his usual ready stance holding the huge shuriken.')):
    m.DOAN[('kn1_lien_tram', _d)] = (_a, _b, 8, [])
    _K = '' if _d == 'f' else _NS
    for _h in HU: m.RIENG[('kn1_lien_tram', _d, _h)] = [_C + (_LB + _y if _h == 'north' else _x + _E[_h]) + _K] + [_C + 'Tiny gentle movement. ' + (_LB + _y if _h == 'north' else _x + _E[_h]) + _K]


# 2 MỚI. Yên Ẩn (kn2_yen_an, bộ ninja 21/12): đập bom khói biến mất, chớp hiện sau lưng từng con đâm một nhát (để dấu lửa), lộn ngược vào khói,
#    hiện lại chỗ cũ búng tay: mọi dấu bùng lửa đen đỏ. Thân TAY KHÔNG; tiêu gốc dán trong GIF. Đoạn đâm ở hướng xuống dùng khung hướng lên (đứng sau con quái) và ngược lại.
m.DANG.update({
    'bomN': 'Crouched low on one knee, his right palm slammed flat on the ground in front of him, left hand raised at his chest in a ninja seal, head lowered, ribbons flying up.' + _KN + _T,
    'damN': 'A low lunging stab: deep forward lunge, torso low and leaning forward, his right arm thrust straight forward at waist height with an empty closed fist, left hand pulled back, eyes cold.' + _KN + _T,
    'luiN': 'A backflip in mid air: body upside down and curled, knees tucked to his chest, arms out to the sides, ponytail and ribbons hanging down.' + _KN + _T,
    'bungN': 'Standing calm and straight, body half turned, his right hand raised beside his shoulder snapping his fingers, left hand resting behind his back, eyes half closed.' + _KN + _T,
})
for _k in ('bomN', 'damN', 'luiN', 'bungN'): m.TU[_k] = 'khong'
for _d, _a, _b, _x, _y in (
        ('a', 'the', 'bomN', 'he drops into a crouch on one knee and slams his right palm flat onto the ground in front of him, his left hand rising to a seal at his chest.', 'he drops into a crouch on one knee and slams one palm onto the ground.'),
        ('b', 'bomN', 'damN', 'he springs up from the crouch into a deep low lunge and thrusts his right fist straight forward at waist height in a stab.', 'he springs up from the crouch into a low lunge and thrusts one fist forward in a stab.'),
        ('c', 'damN', 'luiN', 'he pushes off and springs backward into a backflip, his body going upside down, knees tucking in.', 'he springs backward into a backflip, his body going upside down, knees tucking in.'),
        ('d', 'luiN', 'bungN', 'he comes out of the backflip, lands on his feet, straightens up calmly and raises his right hand beside his shoulder.', 'he comes out of the backflip, lands on his feet and straightens up calmly, one hand rising beside his shoulder.'),
        ('e', 'bungN', 'bungN', 'he snaps his fingers once sharply, only his hand moves, ribbons sway.', 'he snaps his fingers once, only his hand moves, ribbons sway.'),
        ('f', 'bungN', 'the', 'he lowers his hand and settles back into his usual ready stance holding the huge shuriken.', 'he lowers his hand and settles back into his usual ready stance holding the huge shuriken.')):
    m.DOAN[('kn2_yen_an', _d)] = (_a, _b, 8, [])
    _K = '' if _d == 'f' else _NS
    for _h in HU: m.RIENG[('kn2_yen_an', _d, _h)] = [_C + (_LB + _y if _h == 'north' else _x + _E[_h]) + _K] + [_C + 'Tiny gentle movement. ' + (_LB + _y if _h == 'north' else _x + _E[_h]) + _K]


# 3 MỚI. Hỏa Độn (kn3_hoa_don, bộ ninja 21/12): lùi một bước kết ấn liên tiếp, đưa tay lên miệng thổi ra cầu lửa lớn lăn qua cả bầy,
#    bật nhảy cao ném hai phi tiêu từ trên không xuyên qua cầu lửa (tiêu bén lửa ghim hai con), đáp quỳ. Thân TAY KHÔNG; tiêu gốc dán trong GIF.
#    Đoạn g (quỳ -> thủ) chép từ kn1_lien_tram/doan/f (cùng dáng datN), không gen lại.
m.DANG.update({
    'anN': 'Standing in a firm wide stance, both hands pressed together in front of his chest forming a ninja hand seal, index and middle fingers pointing up, elbows out, eyes narrowed in focus, ribbons lifting.' + _KN + _T,
    'thoiN': 'Leaning forward from the waist, his face mask pulled down below his chin, his right hand raised to his mouth with fingers curled into a ring in front of his lips, left hand flat at his chest, cheeks puffed, blowing hard.' + _KN + _T,
    'nhayN': 'Leaping high in mid air, both feet off the ground and knees bent, body leaning back, both arms crossed in front of his chest with empty hands ready to throw, ribbons flying up.' + _KN + _T,
    'nemN': 'In mid air throwing hard downward: body twisting forward, both arms flung out forward and down diagonally with open empty hands, fingers spread, legs trailing behind.' + _KN + _T,
})
for _k in ('anN', 'thoiN', 'nhayN', 'nemN'): m.TU[_k] = 'khong'
for _d, _a, _b, _x, _y in (
        ('a', 'the', 'anN', 'he hops one step backward and brings both hands together in front of his chest into a ninja hand seal.', 'he hops one step backward and brings both hands together in front of his chest into a hand seal.'),
        ('b', 'anN', 'anN', 'he changes his ninja hand seal quickly three times, fingers interlocking in different signs in front of his chest, only his hands move.', 'he changes his hand seal quickly three times in front of his chest, only his hands move.'),
        ('c', 'anN', 'thoiN', 'he pulls his face mask down, draws a deep breath leaning back, then leans forward and raises his right hand to his mouth to blow hard.', 'he pulls his mask down, breathes in, then leans forward with one hand at his mouth to blow hard.'),
        ('d', 'thoiN', 'nhayN', 'he crouches and springs high up into the air, knees bending, crossing both arms in front of his chest.', 'he crouches and springs high up into the air, crossing both arms in front of his chest.'),
        ('e', 'nhayN', 'nemN', 'high in the air he whips both arms out forward and down hard in a two handed throw, body twisting forward.', 'high in the air he whips both arms out forward and down hard in a two handed throw.'),
        ('f', 'nemN', 'datN', 'he drops down out of the air and lands in a low crouch on one knee, left hand touching the ground, right arm stretched out behind him.', 'he drops down out of the air and lands in a low crouch on one knee, one hand touching the ground.')):
    m.DOAN[('kn3_hoa_don', _d)] = (_a, _b, 8, [])
    for _h in HU: m.RIENG[('kn3_hoa_don', _d, _h)] = [_C + (_LB + _y if _h == 'north' else _x + _E[_h]) + _NS] + [_C + 'Tiny gentle movement. ' + (_LB + _y if _h == 'north' else _x + _E[_h]) + _NS]


# 3 MỚI (lần 3). Tam Ba Hỏa Ấn (kn3_tam_ba, user chọn phác D 21/12 sau khi bỏ Hỏa Độn): lao vào bầy cầm tiêu múa như dao, mỗi nhát (hất lên, quét thấp,
#    xoay bướm trên không) để lại một dấu phẩy lửa; ba dấu phẩy đuổi nhau thành ấn tam ba lửa khổng lồ; anh ném tiêu vào tâm ấn, kết ấn một tay,
#    ấn quay lăn qua bầy rồi tan, tiêu bay về tay. Thân TAY KHÔNG; tiêu gốc dán trong GIF.
m.DANG.update({
    'hatN': 'A rising upward diagonal slash: body stretched up on the toes of his front foot, his right arm swung up high above and in front of his head with an empty closed fist, torso twisted upward, left arm low behind him, ribbons flying up.' + _KN + _T,
    'queN': 'Crouched very low in a spin, body twisted, his right arm stretched straight out to the side at knee height with an empty closed fist, left hand touching the ground, back leg stretched out, ribbons swirling around him.' + _KN + _T,
    'buomN': 'A butterfly twist kick in mid air: his body spinning almost horizontal high off the ground, legs spread wide like scissors, his right arm stretched out wide with an empty closed fist, left arm tucked, ribbons spiralling.' + _KN + _T,
    'phongN': 'A powerful throw just released: deep forward lunge, his right arm fully extended straight forward at shoulder height with an open empty hand, fingers spread, left arm pulled far back, eyes fixed ahead.' + _KN + _T,
    'an1N': 'Standing firm in a wide stance, his right hand raised in front of his face making a one-handed ninja seal with index and middle fingers pointing straight up, left hand open low at his side, eyes narrowed, ribbons lifting.' + _KN + _T,
})
for _k in ('hatN', 'queN', 'buomN', 'phongN', 'an1N'): m.TU[_k] = 'khong'
for _d, _a, _b, _x, _y in (
        ('a', 'the', 'hatN', 'he dashes forward two quick steps and swings his right fist up high in a rising diagonal slash, body stretching upward.', 'he dashes forward two quick steps and swings one fist up high in a rising diagonal slash.'),
        ('b', 'hatN', 'queN', 'he spins all the way around and drops very low, sweeping his right fist out flat at knee height in a wide circle, left hand touching the ground.', 'he spins all the way around and drops very low, sweeping one fist out flat at knee height in a wide circle.'),
        ('c', 'queN', 'buomN', 'he springs up from the low spin into a butterfly twist high in the air, his body spinning almost flat, legs scissoring wide, right arm stretched out.', 'he springs up from the low spin into a butterfly twist high in the air, body spinning almost flat, legs scissoring wide.'),
        ('d', 'buomN', 'phongN', 'he lands out of the twist and steps straight into a deep lunge, flinging his right arm forward hard in a throw, hand opening.', 'he lands out of the twist and steps into a deep lunge, flinging one arm forward hard in a throw.'),
        ('e', 'phongN', 'an1N', 'he pulls back from the lunge into a wide firm stance and raises his right hand in front of his face in a one-handed seal, two fingers pointing up.', 'he pulls back into a wide firm stance and raises one hand in front of his face in a one-handed seal.'),
        ('f', 'an1N', 'the', 'he lowers his hand, reaches out to catch, and settles back into his usual ready stance holding the huge shuriken.', 'he lowers his hand, reaches out to catch, and settles back into his usual ready stance holding the huge shuriken.')):
    m.DOAN[('kn3_tam_ba', _d)] = (_a, _b, 8, [])
    _K = '' if _d == 'f' else _NS
    for _h in HU: m.RIENG[('kn3_tam_ba', _d, _h)] = [_C + (_LB + _y if _h == 'north' else _x + _E[_h]) + _K] + [_C + 'Tiny gentle movement. ' + (_LB + _y if _h == 'north' else _x + _E[_h]) + _K]


# Bản tay không sạch (21/12): NGUOI có câu "huge shuriken" nên AI cứ vẽ phi tiêu + vệt chém vào khung xoay. Các bản >= 21 dùng lời tả riêng, không nhắc vũ khí, không nhắc chém.
_NGS = 'a chibi masked young man with spiky red hair in a ponytail, red headband and ribbons, black and crimson outfit, bare empty hands'
_SS = ' A smooth unarmed acrobatic dance move. Bare hands, he holds nothing. Only his body, hair and clothes are drawn, nothing else, plain empty background, every frame a clean sharp pose.'
SACH3 = {'a': ('laoN', 'hatN', 'from a low running pose he rises up tall while his right arm sweeps from low behind him forward and up above his head, body stretching upward like a dancer.'),
         'b': ('hatN', 'queN', 'he turns one full spin on the spot like a dancer while sinking down into a low crouch, arms open wide, one hand touching the floor at the end.'),
         'c': ('queN', 'buomN', 'he pushes off the floor and leaps up, turning one full spin in the air, legs opening wide, arms open wide.'),
         'd': ('buomN', 'phongN', 'he comes down from the leap, lands softly with bent knees and steps into a long lunge, his right arm swinging from behind to straight forward, palm open.'),
         'e': ('phongN', 'an1N', 'he slowly rises from the lunge, stands up straight and brings his right hand in front of his chin.')}


# 4 MỚI. Phân Thân (kn4_phan_than, bộ ninja, 21/12): tung tiêu lên đầu, hai tay kết ấn, khói bung, ba phân thân bật ra mỗi người bắt một tiêu;
#    bốn người chạy vòng ra bốn phía vây bầy, cùng bật xoay lên ném chéo vào giữa; bốn vệt lửa gặp nhau bùng lớn, tiêu bay sang tay người đối diện;
#    phân thân tan, người thật đáp quỳ. Chỉ dùng dáng có sẵn; đoạn a chép kn3_hoa_don/doan/a, đoạn g chép kn1_lien_tram/doan/f.
SACH4 = {'b': ('anN', 'laoN', 'he opens his hands apart, bends his knees and springs forward into a very low fast run, arms sweeping back behind him.'),
         'c': ('laoN', 'laoN', 'he sprints very low and fast, legs running in full strides, both arms trailing back behind him, body leaning far forward, a seamless running cycle.'),
         'd': ('laoN', 'vaiN', 'he plants one foot and leaps straight up, turning one full spin in the air, knees tucked, his right arm rising high above his head at the end.'),
         'e': ('vaiN', 'nemN', 'high in the air he swings his raised right arm down and forward in one big arc, body folding forward, palm open at the end, legs trailing behind.'),
         'f': ('nemN', 'datN', 'he drops down out of the air and lands softly in a low crouch on one knee, one hand touching the floor, the other arm stretched out behind him.')}


# 5 MỚI. Khẩu Ký Triệu Hồi (kn5_ho_ly, user tả lại 21/12): kết ấn liên tiếp -> bóng Hỏa Hồ chín đuôi hiện sau lưng; anh giơ lòng bàn tay, tiêu xoay tít trên tay,
#    cùng lúc cáo tụ cầu lửa trong mồm; phóng ra, tiêu và cầu lửa chém vào nhau hợp thành một quả cầu lửa phi tiêu, cuốn vào bầy rồi nổ.
#    a, b chép kn3_hoa_don (kết ấn, đổi ấn). Dáng giơ tay '@gio' = khung cuối của đoạn c (sinh không cần khung cuối), chọn bản ở GIO5.
SACH5 = {'c6': ('anN', '@gio', 'he sweeps his right arm down, out to the side and up in one wide slow circle while his body twists and rises from the crouch, robe and ribbons swinging with the movement, ending with the open palm raised high above his head. Smooth continuous motion.', 16),
         'g6': ('@gio', '@gio', 'he keeps the palm raised and braces against a strong wind: hair, headband ribbons and robe whip and flutter hard, his knees bend and his chest breathes, his weight shifts slowly from one leg to the other. Seamless loop.', 16),
         'd6': ('@gio', 'phongN', 'he leans far back to load, then spins his whole body one full turn on his front foot with robe and ribbons flying, and ends in a long low lunge with the open palm pushed forward. Hands keep their normal small size, no motion blur, no smear.', 16),
         'h6': ('phongN', 'phongN', 'he holds the low lunge while a strong wind blows: hair, ribbons and robe flutter, his body sinks and breathes slightly. Seamless loop.', 16),
         'b': ('anN', 'anN', 'he stays in place and rapidly changes hand signs in front of his chest, big clear gestures: both hands clasped, then one fist on top of the other at the side, then arms crossed at the wrists in front of his face, then two fingers raised, finishing in the first pose.'),
         'c': ('anN', None, 'he opens his hands apart and raises his right arm (long black arm guard with gold trim on the forearm, short dark red sleeve) straight up high above his head, the open palm facing up, left arm lowered at his side, chest out, then he holds this pose proudly.'),
         'd': ('@gio', 'phongN', 'he swings his raised right arm down and forward in one big arc while stepping into a long low lunge, right palm open and pushed straight forward at the end. Hands keep their normal small size, no motion blur, no smear.'),
         'dl': ('@gio', 'phongN', 'Seen from behind the whole time, only the back of his head and his back are visible, his face never appears, he never turns around. He lowers his raised arm and pushes the open palm away from the viewer while stepping forward into a lunge.'),
         'f': ('phongN', 'the', 'he slowly rises from the lunge, draws his arm back and stands upright, relaxed and calm.')}
GIO5 = {'east': 24, 'south': 25, 'north': 24}
_o_lon = m.o_lon
def o_lon5(ten, h): return f'{m.G}kn5_ho_ly/doan/c/{h}_{GIO5[h]}/08.png' if ten == '@gio' else _o_lon(ten, h)
m.o_lon = o_lon5      # c6, g6, d6, h6 (21/12, user chê gượng): bản 16 khung, tay vung vòng, giữ thế có gió, xoay một vòng rồi phóng


def mot3(doan, h, ban, B=None, don='kn3_tam_ba'):
    dau, cuoi, mo, *nk = (B or SACH3)[doan]; nk = nk[0] if nk else 8; ra = f'{m.G}{don}/doan/{doan}/{h}_{ban}'
    if os.path.exists(f'{ra}/{nk:02d}.png'): return
    goc = '' if (doan in 'bc' if not B else doan == 'd') else {'east': ' He keeps facing right.', 'south': ' He keeps facing the viewer.', 'north': ' Seen from behind the whole time, his face is never visible.'}[h]
    q = dict(description=mo + goc + _SS, frame_count=nk, first_frame_url=m.ai.tai_len(m.o_lon(dau, h)), **({'last_frame_url': m.ai.tai_len(m.o_lon(cuoi, h))} if cuoi else {}), direction=h, view='low top-down',
             subject_description=_NGS, initial_pose='unarmed dance pose, empty hands', seed=300 + 7 * ban)
    for _ in range(40):
        t = m.ai.mcp('animate_image_pixminimax', q); j = re.search(r'job_id"?\W+([0-9a-f-]{36})', t)
        if j: break
        if 'validation' in t: raise SystemExit(t[:500])
        time.sleep(12)
    os.makedirs(ra, exist_ok=True); m.ai.cho_xong(j.group(1), ra + '/{:02d}.png', nk + 1); print(ra, flush=True)



def lam(don, bo):      # bo[h] = [(đoạn, bản, [khung])] -> lan30; thêm ảnh gốc đầu cuối
    mo_ = lambda p: Image.open(p).convert('RGBA')
    for h, b in bo.items():
        ra = f'{m.G}{don}/lan30/{h}'; os.makedirs(ra, exist_ok=True); [os.remove(f'{ra}/{f}') for f in os.listdir(ra)]
        L = [mo_(m.o_lon('the', h))] + [mo_(f'{m.G}{don}/doan/{d.split("~")[0]}/{v}/{k:02d}.png') for d, v, ks in b for k in ks] + [mo_(m.o_lon('the', h))]
        for i, a in enumerate(L): m.cn.khoi_lon(a).save(f'{ra}/{i:03d}.png')
        print(h, len(L))


BO = {}# 1. Dội Đá (21/12): 0 gốc, 1-8 lấy đà (a), ném (b, AI cứ vẽ vệt vung -> bỏ khung vệt, cú ném là một cái búng), đứng dậy (c), chờ tay không (d x2), bắt (e), hạ tiêu quay lưng (f), đứng lặng (g), về thủ (i, chỉ hướng ngang; dọc xongN gần như thế gốc)
R8 = list(range(1, 9)); N9 = list(range(9))
BO['kn1_doi_da'] = {'east': [('a', 'east_11', R8), ('b', 'east_11', [1, 3, 4, 5, 6, 7, 8]), ('c', 'east_11', R8), ('d', 'east_11', R8 + R8), ('e', 'east_11', [0, 1, 3, 4, 5, 6, 7, 8]), ('f', 'east_11', R8), ('g', 'east_11', R8), ('i', 'east_11', R8)],
                    'south': [('a', 'south_11', R8), ('b', 'south_11', [1, 4, 5, 6, 7, 8]), ('c', 'south_11', [6, 7, 8]), ('d', 'south_11', R8 + R8), ('e', 'south_11', [0, 1, 3, 4, 5, 6, 7, 8]), ('f', 'south_11', R8), ('g', 'south_11', R8)],
                    'north': [('a', 'north_11', R8), ('b', 'north_15', [1, 2, 3, 8]), ('c', 'north_12', [4, 5, 6, 7, 8]), ('d', 'north_11', R8 + R8), ('e', 'north_11', [0, 1, 5, 6, 7, 8]), ('f', 'north_11', R8), ('g', 'north_11', R8)]}

# 2. Ghim Bóng (21/12): giơ tiêu (a), ném chúc xuống (b, bỏ khung vệt vung), đứng thẳng chỉ tay (c), giữ (d x3), nắm tay giật về (e, bản 11 AI vẽ thêm tiêu to), bắt tiêu (f), về thủ (g)
BO['kn2_ghim_bong'] = {'east': [('a', 'east_11', R8), ('b', 'east_11', [4, 5, 6, 7, 8]), ('c', 'east_11', R8), ('d', 'east_11', R8 * 3), ('e', 'east_12', [0, 1, 5, 6, 7, 8]), ('f', 'east_11', R8), ('g', 'east_11', R8)],
                       'south': [('a', 'south_11', R8), ('b', 'south_11', [4, 5, 6, 7, 8]), ('c', 'south_11', R8), ('d', 'south_11', R8 * 3), ('e', 'south_12', [0, 4, 5, 6, 7, 8]), ('f', 'south_11', R8), ('g', 'south_11', R8)],
                       'north': [('a', 'north_11', R8), ('b', 'north_11', [1, 2, 3, 8]), ('c', 'north_11', R8), ('d', 'north_12', R8 * 3), ('e', 'north_12', R8), ('f', 'north_11', R8), ('g', 'north_11', R8)]}

# 3. Thằng Tiêu (21/12): đá (a), đấm thẳng bắn tiêu (b), vắt vai (c), hạ tấn quất trái (d), quất phải (e), quất trái = e ngược (nhãn 'e~f': lấy hình đoạn e, tính giờ là f), bắt tiêu (g), về thủ (h). AI hay vẽ thêm vệt cong + tiêu to -> chỉ giữ khung sạch
BO['kn3_thang_tieu'] = {'east': [('a', 'east_11', [1, 4, 5, 6, 7, 8, 8]), ('b', 'east_11', [4, 5, 6, 7, 8]), ('c', 'east_12', [3, 4, 5, 6, 7, 8]), ('d', 'east_12', [5, 6, 7, 8]), ('e', 'east_11', [3, 4, 5, 6, 7, 8]), ('e~f', 'east_11', [7, 6, 5, 4, 3, 0]), ('e', 'east_11', [3, 4, 5, 6, 7, 8]), ('g', 'east_12', R8), ('h', 'east_11', R8)],
                        'south': [('a', 'south_11', [1, 4, 5, 6, 7, 8, 8]), ('b', 'south_12', [3, 4, 5, 6, 7, 8]), ('c', 'south_12', [3, 4, 5, 6, 7, 8]), ('d', 'south_12', [3, 4, 5, 6, 7, 8]), ('e', 'south_11', [4, 5, 6, 7, 8]), ('e~f', 'south_11', [7, 6, 5, 4, 0]), ('e', 'south_11', [4, 5, 6, 7, 8]), ('g', 'south_12', R8), ('h', 'south_11', R8)],
                        'north': [('a', 'north_12', [1, 2, 4, 5, 6, 7, 8]), ('b', 'north_12', [3, 4, 5, 6, 7, 8]), ('c', 'north_11', [1, 1, 8, 8]), ('d', 'north_12', [5, 6, 7, 8]), ('e', 'north_11', [1, 1, 1]), ('e~f', 'north_11', [0, 0, 0]), ('e', 'north_11', [1, 1, 1]), ('g', 'north_11', R8), ('h', 'north_11', R8)]}

# 1 MỚI Ảnh Bộ Liên Trảm (21/12): lao (a), cắt (b), đá xoay (c), lộn nghiêng (d), đáp quỳ (e, giữ lâu lúc rãnh lửa chữ Z bùng), đứng về thủ (f). Bỏ mọi khung AI vẽ vệt vung / tiêu to.
BO['kn1_lien_tram'] = {'east': [('a', 'east_11', [1, 4, 5, 6, 7, 8]), ('b', 'east_11', [0, 3, 4, 5, 6, 7, 8]), ('c', 'east_11', [0, 1, 5, 6, 7, 8]), ('d', 'east_11', R8), ('e', 'east_11', [0, 1, 5, 6, 7, 8] + [8] * 12), ('f', 'east_11', [0, 2, 3, 4, 5, 6, 8])],
                       'south': [('a', 'south_11', [1, 5, 6, 7, 8]), ('b', 'south_11', [0, 1, 7, 8]), ('c', 'south_11', [0, 6, 7, 8]), ('d', 'south_11', [0, 2, 3, 4, 5, 6, 7, 8]), ('e', 'south_11', [0, 1, 4, 5, 6, 7, 8] + [8] * 12), ('f', 'south_11', R8)],
                       'north': [('a', 'north_12', [1, 3, 4, 5, 8]), ('b', 'north_11', [0, 0, 8, 8]), ('c', 'north_12', [0, 5, 6, 7, 8]), ('d', 'north_11', [0, 5, 6, 7, 8]), ('e', 'north_11', [0, 1, 2, 3, 4, 5, 6, 8] + [8] * 12), ('f', 'north_11', [0, 5, 6, 7, 8])]}

# 2 MỚI Yên Ẩn (21/12): đập bom (a), bật lên đâm (b, GIF dùng lại 3 lần ở 3 chỗ), lộn ngược (c), đáp trong khói (d), búng tay (e), về thủ (f). Bỏ khung AI vẽ vệt / tiêu to.
BO['kn2_yen_an'] = {'east': [('a', 'east_11', [0, 4, 5, 6, 7, 8]), ('b', 'east_11', [0, 4, 5, 6, 7, 8]), ('c', 'east_12', [0, 3, 4, 5, 6, 7, 8]), ('d', 'east_11', [0, 6, 7, 8]), ('e', 'east_12', [0, 4, 5, 6, 7, 8]), ('f', 'east_11', R8)],
                    'south': [('a', 'south_11', [0, 5, 6, 7, 8]), ('b', 'south_11', [0, 4, 5, 6, 7, 8]), ('c', 'south_11', N9), ('d', 'south_11', [0, 1, 6, 7, 8]), ('e', 'south_11', [0, 1, 7, 8]), ('f', 'south_11', [0, 3, 4, 5, 6, 7, 8])],
                    'north': [('a', 'north_11', [0, 5, 6, 7, 8]), ('b', 'north_12', [0, 7, 8]), ('c', 'north_11', [0, 4, 5, 6, 7, 8]), ('d', 'north_11', [0, 1, 5, 6, 7, 8]), ('e', 'north_11', [0, 1, 6, 7, 8]), ('f', 'north_11', [0, 3, 4, 5, 6, 7, 8])]}

# 3 MỚI Hỏa Độn (21/12): lùi kết ấn (a), đổi ấn (b), thổi (c), bật nhảy (d), ném 2 tay trên không (e), đáp quỳ (f), về thủ (g = kn1 f). Bỏ khung AI vẽ vòng chém / tiêu to / lửa ở miệng.
BO['kn3_hoa_don'] = {'east': [('a', 'east_11', [0, 4, 5, 6, 7, 8]), ('b', 'east_12', [0, 4, 5, 6, 7, 8]), ('c', 'east_12', [0, 3, 4, 8]), ('d', 'east_11', N9), ('e', 'east_11', [0, 5, 6, 7, 8]), ('f', 'east_12', [0, 4, 5, 6, 7, 8]), ('g', 'east_11', [0, 2, 3, 4, 5, 6, 8])],
                     'south': [('a', 'south_11', [0, 2, 3, 4, 5, 6, 7, 8]), ('b', 'south_11', N9), ('c', 'south_11', [0, 1, 8]), ('d', 'south_11', N9), ('e', 'south_11', [0, 5, 6, 7, 8]), ('f', 'south_12', [0, 3, 4, 5, 6, 7, 8]), ('g', 'south_11', R8)],
                     'north': [('a', 'north_12', [0, 7, 8]), ('b', 'north_11', [0, 1, 8]), ('c', 'north_11', [0, 8]), ('d', 'north_12', [0, 3, 4, 5, 6, 7, 8]), ('e', 'north_11', [0, 8, 8]), ('f', 'north_12', [0, 4, 5, 6, 7, 8]), ('g', 'north_11', [0, 5, 6, 7, 8])]}

BO['kn3_tam_ba'] = {h: [('z', *[(b, k) for d, b, k in BO['kn1_lien_tram'][h] if d == 'a'][0])] + [(d, f'{h}_{b}', k) for d, b, k in v] for h, v in {
    'east': [('a', 23, R8), ('b', 22, R8), ('c', 23, R8), ('d', 23, R8), ('e', 21, R8), ('f', 11, [1, 3, 4, 5, 6, 7, 8])],
    'south': [('a', 21, R8), ('b', 22, R8), ('c', 22, R8), ('d', 23, R8), ('e', 21, R8), ('f', 11, [0, 2, 3, 4, 5, 6, 7, 8])],
    'north': [('a', 23, R8), ('b', 22, R8), ('c', 22, R8), ('d', 22, R8), ('e', 21, R8), ('f', 11, R8)]}.items()}      # z = đoạn lao của chiêu 1 (cùng dáng laoN)

BO['kn4_phan_than'] = {h: [('a', dict((d, (b, k)) for d, b, k in BO['kn3_hoa_don'][h])['a'][0], dict((d, k) for d, b, k in BO['kn3_hoa_don'][h])['a'][1:])] + [(d, f'{h}_{b}', k) for d, b, k in v]
    + [('g', f'{h}_11', dict((d, k) for d, b, k in BO['kn1_lien_tram'][h])['f'])] for h, v in {
    'east': [('b', 22, R8), ('c', 21, R8), ('d', 21, R8), ('e', 21, [1, 4, 5, 6, 8]), ('f', 21, R8)],
    'south': [('b', 22, R8), ('c', 22, R8), ('d', 22, R8), ('e', 22, [1, 2, 3, 5, 6]), ('f', 21, R8)],
    'north': [('b', 22, R8), ('c', 21, R8), ('d', 22, R8), ('e', 22, [1, 4, 5, 6, 8]), ('f', 21, R8)]}.items()}      # a = kết ấn của kn3_hoa_don; g = quỳ về thủ của chiêu 1; đoạn e bỏ khung dính vệt chém

R16 = list(range(1, 17))
BO['kn5_ho_ly'] = {h: [('a', dict((d, (b, k)) for d, b, k in BO['kn3_hoa_don'][h])['a'][0], dict((d, k) for d, b, k in BO['kn3_hoa_don'][h])['a'][1:])] + v for h, v in {
    'east': [('b', 'east_21', [1, 3, 4, 5, 6, 7, 8]), ('c6~c', 'east_32', list(range(1, 11))), ('g6~g', 'east_31', R16), ('d6~d', 'east_33', list(range(1, 15))), ('h6~h', 'east_31', R16), ('f', 'east_21', [1, 2, 3, 4, 5, 6, 7])],
    'south': [('b', 'south_23', R8), ('c6~c', 'south_32', list(range(1, 11))), ('g6~g', 'south_31', R16), ('d6~d', 'south_31', list(range(1, 15))), ('h6~h', 'south_31', R16), ('f', 'south_22', [0, 1, 2, 3, 4, 5, 6])],
    'north': [('b', 'north_21', R8), ('c6~c', 'north_32', list(range(1, 11))), ('g6~g', 'north_31', R16), ('d6~d', 'north_32', list(range(1, 15))), ('h6~h', 'north_31', R16), ('f', 'north_21', [1, 2, 3, 4, 5, 6, 7])]}.items()}      # a = kết ấn của kn3_hoa_don; c, g, d, h: bản 16 khung cho mượt (21/12)

if __name__ == '__main__':
    a = sys.argv
    if a[1] == 'gen':
        don, ds = a[2], a[3].split(','); hs = a[4].split(',') if len(a) > 4 else list(HU); bs = [int(x) for x in a[5].split(',')] if len(a) > 5 else [11, 12]
        with ThreadPoolExecutor(16) as ex: list(ex.map(lambda v: m.mot(don, *v), [(d, h, b) for d in ds for h in hs for b in bs]))
    elif a[1] == 'gen5':
        with ThreadPoolExecutor(18) as ex: list(ex.map(lambda v: mot3(*v, SACH5, 'kn5_ho_ly'), [(d, h, int(b)) for b in a[4].split(',') for d in a[2].split(',') for h in a[3].split(',')]))
    elif a[1] == 'gen4':      # gen4 b,c,.. hướng bản,..
        with ThreadPoolExecutor(18) as ex: list(ex.map(lambda v: mot3(*v, SACH4, 'kn4_phan_than'), [(d, h, int(b)) for b in a[4].split(',') for d in a[2].split(',') for h in a[3].split(',')]))
    elif a[1] == 'gen3':      # gen3 a,b,.. hướng bản,..
        with ThreadPoolExecutor(18) as ex: list(ex.map(lambda v: mot3(*v), [(d, h, int(b)) for b in a[4].split(',') for d in a[2].split(',') for h in a[3].split(',')]))
    elif a[1] == 'bang': m.bang(a[2], a[3], a[4])
    elif a[1] == 'dang':
        ds = a[2].split(',')
        with ThreadPoolExecutor(6) as ex: list(ex.map(m.dang, ds))
        if len(a) > 3: m.xem_dang(ds, a[3])
    else: lam(a[1], BO[a[1]])
