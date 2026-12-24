"""5 chiêu (phím 1-5) của Mộc côn nữ: tạo dáng, gen chuyển động, chọn khung. Chủ đề nữ = Thanh Xà + ngọc bích (côn nam = gỗ già, mực, Hầu Vương; rễ cây và cột sáng là của K).
Lối đánh nữ: một tay, uyển chuyển, quấn - kéo - khóa (kiểu bổng pháp của nữ hiệp), khác lối nặng quét vòng của nam.
   python tools/chieu_con_nu.py dang damA,giatA [ảnh xem]                  -> gen_ai/don_moi/moc_gay/dang/<ten>/<huong>.png
   python tools/chieu_con_nu.py gen kn1_xa_trien a,b [east,south,north] [11,12] -> .../<don>/doan/<doan>/<huong>_<ban>/NN.png
   python tools/chieu_con_nu.py kn1_xa_trien                              -> .../lan30/<huong>/NN.png
1. Thanh Xà Triền Bổng (kn1_xa_trien): xoay bổng một tay rồi vươn người đâm một tay, bóng bổng hóa rắn ngọc lao tới quấn địch đầu tiên;
   cô giật bổng về, rắn kéo địch về trước mặt; cô quất bổng xuống, rắn quật địch xuống đất rồi vỡ thành vảy ngọc. Tác dụng: kéo + quật ngã.
Khung 176, chân (88, 144)."""
import os, re, sys, subprocess, time
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cuoi_ngua_ai as ai
import cung_nhin as cn
G = 'gen_ai/don_moi/moc_gay/'; GOC = open(G + 'cam_id.txt').read().strip().strip('}'); O, DX, DY = 176, 32, 44
GIU = (' Same young woman, same face, long dark brown hair in a high bun with a small white flower hairpin and a green leaf, jade mark on the forehead, light green layered hanfu dress with cream skirt and brown sash. '
       'The staff is the same rigid straight green jade bamboo staff with bamboo nodes and a jade ring near each end, same length as before, held in her hands. Empty background, no effects.')
DANG = {
    'damA': 'Snake-strike thrust: a very long low forward lunge, front knee deeply bent, back leg straight, body leaning far forward, the right arm fully extended holding the rear end of the long staff with ONE hand so the staff points straight forward level at waist height, the left arm stretched back behind her for balance, hair flowing back, face uncovered.',
    'damB': 'Elegant one-handed thrust: long lunge, the right hand alone pushes the long staff straight forward at waist height, the staff level and pointing at the enemy, left arm thrown back gracefully, body leaning forward, face clearly visible.',
    'giatA': 'Pulling back hard: weight shifted onto her bent back leg, front leg straight, body leaning back, both hands grip the staff near her hip and yank it back toward her, the staff slanting with its front end raised forward and up, hair swinging forward, face uncovered, determined look.',
    'giatB': 'Yanking pose: she leans back on the rear leg like pulling a rope, both hands close together at the waist holding the long staff, the staff points forward and slightly up, face uncovered.',
    'quatA': 'Downward whip strike: she has stepped forward, knees bent, body bent forward, both hands hold the rear end of the long staff low in front of her belly, the staff slanting down so its front tip strikes the ground in front of her feet, hair swinging forward, face uncovered.',
    'quatB': 'End of a downward lash: low stance, body bent forward over the front knee, both hands at the hip pressing the long staff down, its front tip on the ground ahead of her, face uncovered.',
    'chongN': 'Pole spin start: she has planted the long staff upright on the ground right in front of her, both hands grip it high above her head, her body leans out to the side away from the staff, one foot on tiptoe, the other leg lifted behind, skirt swaying, face uncovered.',
    'chongM': 'Holding a planted pole: the long staff stands vertical on the ground beside her, both hands high on it near the top, she hangs her weight out from it leaning sideways, one leg stretched out, face clearly visible.',
    'vongN': 'Only the body and legs change: the hands keep holding the planted upright staff high at the same place, both feet have left the ground, her body swings out almost horizontal beside the staff, both legs together stretched straight out to the side in a flying kick, skirt wrapped around the legs, face uncovered. The staff stays exactly as it is.',
    'vongM': 'Only the body and legs change: the hands keep holding the vertical staff high at the same place, she has jumped up off the ground and her whole body flies out sideways from the staff, almost horizontal in the air, both legs together stretched straight out in a flying side kick, feet higher than the ground, skirt wrapped tightly around the legs, face uncovered and not hidden by the staff. The staff stays exactly as it is.',
    'vongP': 'Only the body and legs change: the hands keep holding the vertical staff high at the same place, both feet are high off the ground, knees tucked up to her chest as she swings around the staff in the air, skirt tight around the legs, face uncovered. The staff stays exactly as it is.',
    'hatN': 'Rising upswing that launches an enemy into the air: she has stepped far forward onto the front foot, rising up on tiptoe, both hands at the lower end of the long staff swing it from low behind up to high in front, the staff points steeply up and forward above her head, body stretched, back leg trailing, face uncovered.',
    'bayN': 'Leaping high in the air: both feet off the ground, knees tucked up, skirt gathered tight around her legs, both hands hold the long staff horizontally above her head, hair flying upward, face uncovered.',
    'chemN': 'Mid-air downward diagonal strike: in the air with both knees bent under her, her body twisted, both hands swing the long staff down diagonally across in front of her so its front end points down and forward, hair streaming up, face uncovered.',
    'haN': 'Light landing: crouching low on bent knees with one knee lower, skirt spread on the ground, the long staff held horizontally behind her back along both forearms, one hand forward, face uncovered, alert.',
    'xoayA': 'Light stance stepping forward: her right arm stretched straight out in front of her chest holds the long staff exactly at its middle, the staff lies horizontal across in front of her like the spoke of a wheel, left hand open beside her hip, face uncovered.',
    'dayN': 'Powerful two-handed shove: deep long front lunge, both arms pushed straight forward holding the long staff horizontally crosswise in front of her at chest height, hands wide apart on it, like slamming a bar into someone, hair flying back, face uncovered.',
    'nguaN': 'Leaping backward in mid-air: her body leans far back, both legs kicked up high in front of her, both hands swing the long staff upward in front of her, skirt and hair flowing, face uncovered, eyes on the enemy in front.',
    'truotN': 'Landing while sliding backward: very low crouch, one leg stretched far forward and the other bent under her, one hand touching the ground behind her, the other hand holds the long staff pointing forward at the enemy, face uncovered.',
    'xaN': 'Snake stance: very low deep crouch with the body leaning forward close to the ground, both hands hold the long staff low near the ground, its front end raised a little and pointing forward like the head of a snake ready to strike, back leg stretched far behind, face uncovered, eyes fixed forward.',
    'mo1N': 'Low snake strike: from a deep crouch she shoots the long staff straight forward at knee height, both arms extended, body stretched low and long, face uncovered.',
    'mo3N': 'Rising snake strike: body uncoiling upward from a crouch onto the front foot, she drives the long staff forward and upward at throat height of a standing man, arms extended, face uncovered.',
    'keoN': 'Hooking pull: weight thrown back onto the rear leg, leaning back, both hands yank the long staff back toward her hip, its front end still pointing forward and slightly down as if hooked behind something, hair swinging forward, face uncovered.',
    'diemN': 'Precise point strike: long deep lunge forward on the front leg, back leg straight far behind, she thrusts the long staff straight forward holding it near its end with both hands, the tip pointing precisely forward at chest height, body low and stretched, face uncovered, hair flowing back.',
    'thuN': 'Calm finish pose: standing tall and still, the long staff spun behind her back and held under one arm along her back, its tip pointing down behind her, the other hand raised in front of her chest with two fingers pointing up, eyes calm, face uncovered.',
    'vungN': 'Wind-up for a huge horizontal swing: wide low stance, upper body twisted far back, both hands holding the end of the long staff drawn back behind her at waist height, the staff pointing backward, face uncovered, eyes looking forward.',
    'quetN': 'Follow-through of a huge horizontal swing: wide low stance, upper body twisted forward, both arms extended, the long staff swept across in front of her and held out far to the side at waist height, hair swinging, face uncovered.',
}
TU = {'vongN': 'chongN', 'vongM': 'chongM', 'vongP': 'chongM'}
THE = {(a, h): b for a, b in (('dam', 'damA'), ('giat', 'giatA'), ('quat', 'quatA'), ('chong', 'chongM'), ('vong', 'vongM')) for h in ('east', 'south', 'north')}; THE[('quat', 'north')] = 'quatB'
THE.update({('dam', h): 'damB' for h in ('east', 'south', 'north')})
THE.update({(k, h): k + 'N' for k in ('vung', 'quet') for h in ('east', 'south', 'north')})      # chiêu 1 bản Đốn
THE.update({(k, h): k + 'N' for k in ('diem', 'thu') for h in ('east', 'south', 'north')})      # chiêu 4 Cuồng Côn
THE.update({(k, h): k + 'N' for k in ('xa', 'mo1', 'mo3', 'keo') for h in ('east', 'south', 'north')})      # chiêu 4 bản Xà Hình
THE.update({('ngua', h): 'nguaN' for h in ('east', 'south', 'north')}); THE.update({('truot', h): 'truotN' for h in ('east', 'south', 'north')})      # chiêu 4
THE.update({('xoay', h): 'xoayA' for h in ('east', 'south', 'north')}); THE.update({('day', h): 'dayN' for h in ('east', 'south', 'north')})      # chiêu 3
THE.update({(a, h): a + 'N' for a in ('hat', 'bay', 'chem', 'ha') for h in ('east', 'south', 'north')})      # chiêu 2      # damB: một tay cầm đuôi bổng, cả cây chĩa ra trước
MAT = {'east': 'Her face stays in side profile looking to the right, except while she spins.', 'south': 'She faces the viewer, her face is never covered by the staff, a hand or her hair.', 'north': 'Seen from behind, her face is not visible.'}
NGUOI = 'a chibi young woman with long dark brown hair in a high bun with a white flower, light green hanfu dress, holding a long straight green jade bamboo staff with bamboo nodes and jade rings'
SACH = 'The staff is one rigid straight piece, always the same length and shape. Only her body, clothes and staff exist: no drawn arcs, no trail, no light, no dust, no leaves, empty background.'
DOAN = {('kn1_xa_trien', 'a'): ('the', 'dam', 12, []), ('kn1_xa_trien', 'b'): ('dam', 'dam', 8, []), ('kn1_xa_trien', 'c'): ('dam', 'giat', 8, []),
        ('kn1_xa_trien', 'd'): ('giat', 'quat', 8, []), ('kn1_xa_trien', 'e'): ('quat', 'the', 12, [])}
# chiêu 1 bản 2 Toàn Phong Bổng: a = lướt tới cắm côn; b = đu người lên; c = bay vòng quanh côn đá; d = rút côn lộn tới bổ xuống; e = về thủ (lấy của kn1_xa_trien)
DOAN.update({('kn1_toan_phong', 'a'): ('the', 'chong', 12, []), ('kn1_toan_phong', 'b'): ('chong', 'vong', 8, []), ('kn1_toan_phong', 'c'): ('vong', 'vong', 16, []),
             ('kn1_toan_phong', 'd'): ('vong', 'quat', 12, []), ('kn1_toan_phong', 'e'): ('quat', 'the', 12, [])})
# chiêu 2 Phá Vân Liên Côn: a = vào bước hất côn tung địch; b = bật nhảy theo; c = chém chéo trên không; d = hai đòn nữa trên không; e = đáp đất; f = về thủ
DOAN.update({('kn2_pha_van', 'a'): ('the', 'hat', 12, []), ('kn2_pha_van', 'b'): ('hat', 'bay', 8, []), ('kn2_pha_van', 'c'): ('bay', 'chem', 8, []),
             ('kn2_pha_van', 'd'): ('chem', 'chem', 12, []), ('kn2_pha_van', 'e'): ('chem', 'ha', 8, []), ('kn2_pha_van', 'f'): ('ha', 'the', 12, [])})
# chiêu 3 Phong Xa Côn: a = đưa côn ra trước nắm giữa; b = côn quay trong tay như bánh xe gió (cô bước tới); c = dừng quay, đẩy ngang côn hất văng; d = về thủ
DOAN.update({('kn3_phong_xa', 'a'): ('the', 'xoay', 8, []), ('kn3_phong_xa', 'b'): ('xoay', 'xoay', 16, []), ('kn3_phong_xa', 'c'): ('xoay', 'day', 8, []), ('kn3_phong_xa', 'd'): ('day', 'the', 12, [])})
# chiêu 4 Hồi Phong Thoái: a = ngồi xuống rồi bật ngửa ra sau, chân đá hất lên, côn vung từ dưới lên; b = rơi xuống đáp trượt thấp; c = đứng dậy về thủ
DOAN.update({('kn4_hoi_phong', 'a'): ('the', 'ngua', 12, []), ('kn4_hoi_phong', 'b'): ('ngua', 'truot', 8, []), ('kn4_hoi_phong', 'c'): ('truot', 'the', 12, [])})
# chiêu 4 bản 2 Xà Hình (18/12, bản bật lùi bị chê nhạt): a = hạ thấp vào thế rắn; b = lướt uốn lượn, đầu côn lắc như đầu rắn; c = mổ thấp; d = thu về mổ bụng rồi mổ cổ; e = móc kéo về; f = về thủ
DOAN.update({('kn4_xa_hinh', 'a'): ('the', 'xa', 8, []), ('kn4_xa_hinh', 'b'): ('xa', 'xa', 16, []), ('kn4_xa_hinh', 'c'): ('xa', 'mo1', 8, []),
             ('kn4_xa_hinh', 'd'): ('mo1', 'mo3', 12, []), ('kn4_xa_hinh', 'e'): ('mo3', 'keo', 8, []), ('kn4_xa_hinh', 'f'): ('keo', 'the', 12, [])})
# chiêu 4 bản 3 Cuồng Côn (18/12, chủ đề điểm huyệt): a = lao vào đâm điểm huyệt; b = thu côn ra sau lưng, đứng thủ hai ngón tay
DOAN.update({('kn4_cuong_con', 'a'): ('the', 'diem', 8, []), ('kn4_cuong_con', 'b'): ('diem', 'thu', 12, [])})
# chiêu 1 bản 2 "Đốn" (18/12, theo truyện Đỗ Linh Chi): a, b chép từ kn3_phong_xa (vào thế, quay côn như bánh xe); c = kéo côn ra sau lấy đà; d = quét ngang; e = về thủ
DOAN.update({('kn1_don', 'c'): ('xoay', 'vung', 8, []), ('kn1_don', 'd'): ('vung', 'quet', 8, []), ('kn1_don', 'e'): ('quet', 'the', 12, [])})
RIENG = {}
_S = 'Clean character sprite only, plain empty background, nothing drawn in the air. '
_N = 'She stays at the same spot in the picture, no ground is drawn. '
for _h in ('east', 'south', 'north'):
    for _d, _m in (('a', ['Slow graceful dance: she lets go with the left hand, the right hand rolls the staff once around her waist behind her back, then she glides forward into a very long low lunge and the right hand pushes the staff straight forward, left arm stretched back.',
                          'Calm and flowing: the staff passes behind her back from one hand to the other and comes forward again, she steps into a deep long lunge and extends the staff forward with one hand at waist height.']),
                   ('b', ['She holds the lunge without moving, the staff stays pointed forward, only her hair, sleeves and skirt hem flutter softly.', 'The pose stays exactly the same like a statue, only cloth and hair tips sway.']),
                   ('c', ['Slow and strong: the left hand comes forward to grip the staff too, she shifts her weight back onto the rear leg and pulls the staff back toward her hip, leaning back, the front end of the staff rising.',
                          'She draws back like pulling a heavy rope: both hands on the staff, weight moves to the back leg, body leans back, staff pulled in to her waist.']),
                   ('d', ['Slow powerful motion: she lifts the staff up over her head with both hands, steps forward and brings it down in front of her so its tip strikes the ground ahead, body bending forward.',
                          'The staff rises high above her head, she steps in and lowers it in one calm arc until the tip touches the ground in front, knees bend.']),
                   ('e', ['She holds the low pose for a moment, then rises, lifts the staff from the ground and holds it diagonally across her body in guard. She does not turn around.',
                          'Breathing calmly she straightens up, the staff comes back into both hands across her body, feet closer together. She does not turn around.'])):
        RIENG[('kn1_xa_trien', _d, _h)] = [_S + 'Very slow tai chi movement: ' + _N + x for x in _m]

# hướng lên: cô không được quay mặt lại (lần đầu cả hai bản đều quay người lộ mặt)
RIENG[('kn1_xa_trien', 'a', 'north')] = [_S + 'Very slow motion, seen only from behind the whole time, she never turns around and her face is never visible: ' + _N + x for x in (
    'with her back to us she lifts the staff, it passes up over her right shoulder and down again, she steps forward into a long low lunge away from us and the right hand pushes the staff straight forward, the left arm stretched back toward us.',
    'her back stays toward us: the staff makes one calm turn above her head, then she leans forward into a deep lunge facing away and extends the staff forward with one hand, left hand open behind her.')]

for _h in ('east', 'south', 'north'):
    for _d, _m in (('a', ['she darts forward with two quick light steps, swings the staff upright and plants its lower end on the ground beside her, both hands sliding up to grip it high.',
                          'two nimble running steps forward, the staff turns upright in her hands and is planted on the ground at her side, she grabs it high with both hands and leans out from it.']),
                   ('b', ['holding the planted staff high she pulls herself up, both feet leave the ground and her body swings out sideways from the staff, legs together kicking out. The staff does not move.',
                          'she springs up on the planted staff, her weight hangs from her hands, legs lift and stretch out to the side. The staff does not move.']),
                   ('c', ['hanging from the planted upright staff she whirls around it one full circle in the air, legs stretched out together kicking, seen from front, side, back, side, and ends exactly as she began. The staff stays upright at the same spot.',
                          'like a pole dancer in a kung fu film she spins around the vertical staff one whole turn, body flying out, skirt tight around her legs, feet kicking, then she is back at the start. The staff stays upright at the same spot.']),
                   ('d', ['she lets her body fly forward over the staff, pulls it out of the ground, lifts it above her head in the air and lands in front striking the staff down onto the ground ahead of her, knees bent.',
                          'she vaults forward off the staff, sweeping it up over her head as she flies, then comes down and smashes the staff onto the ground in front of her feet.'])):
        RIENG[('kn1_toan_phong', _d, _h)] = [_S + 'Slow motion: ' + _N + x for x in _m]
    # bản 13-14: lời êm kiểu thái cực, không có chữ xoay/đá (lần đầu máy vẽ vệt cung quanh người ở hướng ngang và xuống)
    RIENG[('kn1_toan_phong', 'c', _h)] = [_S + 'Very slow tai chi movement, no motion lines: ' + _N + x for x in (
        'holding the upright staff with both hands she floats around it step by step, one whole turn, legs together stretched out, we see her front, side, back and side, and she ends as she began. The staff stays upright at the same spot.',
        'hanging calmly from the upright staff her body travels around it one whole turn like the hand of a clock, seen from all sides, legs straight out together, and returns to the start. The staff stays upright at the same spot.')]

for _h in ('east', 'south', 'north'):
    for _d, _m in (('a', ['she steps far forward and sweeps the staff from low behind her up through the air in front of her, rising onto her toes, the staff ends pointing high up and forward.',
                          'one long step in, the staff swings from the ground behind her up past her side to high in front of her, body stretching up after it.']),
                   ('b', ['she springs up from her toes into the air, knees tucking up, the staff comes up above her head held across in both hands.',
                          'she leaps straight up, knees pulled up, lifting the staff horizontally over her head with both hands.']),
                   ('c', ['in the air she twists her body and brings the staff down diagonally across in front of her with both hands, knees bent under her.',
                          'still in the air she cuts the staff down at a slant in front of her body, turning her hips, legs folded.']),
                   ('d', ['still in the air she lifts the staff again and cuts down at a slant a second time, then lifts it and cuts down at a slant a third time, ending as she began.',
                          'floating in the air she raises the staff and strikes down diagonally, raises it again and strikes again, twice in all, ending in the same pose.']),
                   ('e', ['she drops lightly down and lands in a low crouch on bent knees, the staff swinging behind her back along her forearms.',
                          'she comes down softly, knees bending deep as she lands, sliding the staff behind her back.']),
                   ('f', ['from the crouch she rises calmly and brings the staff around in front of her, holding it diagonally across her body in guard. She does not turn around.',
                          'she stands up slowly, the staff comes from behind her back to the front in both hands, held across her body. She does not turn around.'])):
        RIENG[('kn2_pha_van', _d, _h)] = [_S + 'Very slow tai chi movement, no motion lines: ' + _N + x for x in _m]


for _h in ('east', 'south', 'north'):
    for _d, _m in (('a', ['she lets go with one hand and brings the staff forward, her right hand slides to the middle of the staff and holds it out in front of her chest.',
                          'she shifts her grip to the middle of the staff with her right hand and extends it in front of her, left hand opening beside her.']),
                   ('b', ['her right wrist turns the staff around its middle in front of her like the spokes of a wheel, the staff rotating flat in front of her body two whole turns, her body stays still and calm, and the staff ends where it began.',
                          'only her right hand moves: it rolls the staff around its center point in front of her chest like a windmill, two full turns, the staff stays the same length, and it returns to the start position.']),
                   ('c', ['she catches the staff with both hands wide apart and steps into a deep lunge, shoving the staff crosswise straight forward with both arms.',
                          'the left hand grabs the staff too, she drops into a long lunge and pushes the horizontal staff forward hard with both arms straight.']),
                   ('d', ['she holds the lunge for a moment, then draws back calmly, standing up, the staff comes to rest diagonally across her body in guard. She does not turn around.',
                          'breathing out she steps back from the lunge and stands, holding the staff diagonally across her body in both hands. She does not turn around.'])):
        RIENG[('kn3_phong_xa', _d, _h)] = [_S + 'Very slow tai chi movement, no motion lines: ' + _N + x for x in _m]


for _h in ('east', 'south', 'north'):
    for _d, _m in (('a', ['she sinks low on bent knees, then springs up and backward off both feet, her body leaning back, both legs kicking up high in front of her, the staff swinging up from low to high in front of her.',
                          'a quick dip of the knees, then she jumps backward into the air, leaning back with her feet kicking upward in front and the staff rising up before her.']),
                   ('b', ['she drops back down and lands in a very low crouch, sliding, one leg stretched forward, one hand touching the ground, the staff pointing forward.',
                          'she comes down behind and lands low, one leg sliding out in front of her, a hand on the ground for balance, staff aimed forward.']),
                   ('c', ['from the low slide she rises calmly to her feet, bringing the staff diagonally across her body in guard. She does not turn around.',
                          'she pushes up from the ground and stands, the staff coming back across her body in both hands. She does not turn around.'])):
        RIENG[('kn4_hoi_phong', _d, _h)] = [_S + 'Very slow tai chi movement, no motion lines: ' + _N + x for x in _m]


for _h in ('east', 'south', 'north'):
    for _d, _m in (('a', ['she sinks down into a very low crouch, leaning forward, lowering the staff close to the ground with its front end raised like a snake head.',
                          'she drops low like a coiling snake, body bending forward, the staff sliding down to point ahead just above the ground.']),
                   ('b', ['staying low, her body weaves gently left and right like a snake and the front end of the staff sways side to side like a snake head searching, then returns to the start.',
                          'low to the ground she sways her shoulders and hips in a slow S motion, the staff tip swaying left, right, left like a snake head, ending where she began.']),
                   ('c', ['she darts the staff straight forward at knee height, arms shooting out, body stretching low and long.',
                          'sudden low strike: the staff shoots forward close to the ground, her body extending behind it.']),
                   ('d', ['she pulls the staff back to her waist and strikes again at belly height, pulls back once more and rises up, driving the staff forward and upward at throat height.',
                          'two more strikes: back and forward at the middle, then back and forward rising high, her body uncoiling upward onto the front foot.']),
                   ('e', ['she throws her weight back onto the rear leg and yanks the staff back toward her hip as if hooking something.',
                          'she leans back hard, pulling the staff toward her with both hands, hooking and dragging.']),
                   ('f', ['she rises calmly from the pull and brings the staff diagonally across her body in guard. She does not turn around.',
                          'she straightens up, the staff coming back across her body in both hands. She does not turn around.'])):
        RIENG[('kn4_xa_hinh', _d, _h)] = [_S + 'Very slow tai chi movement, no motion lines: ' + _N + x for x in _m]


# hướng lên: lần đầu cô quay người lộ mặt khi mổ, bản 13-14 dặn chỉ thấy lưng
RIENG[('kn4_xa_hinh', 'd', 'north')] = [_S + 'Very slow motion, seen only from behind the whole time, she never turns around and her face is never visible: ' + _N + x for x in (
    'with her back to us she pulls the staff back to her waist and pushes it forward again away from us, pulls back once more and rises up, driving the staff forward and upward away from us.',
    'her back stays toward us: two more pushes of the staff straight ahead away from us, the second one rising higher as she stands up onto her front foot.')]


for _h in ('east', 'south', 'north'):
    for _d, _m in (('a', ['she darts forward into a long deep lunge, thrusting the staff straight ahead to touch one precise point with its tip.',
                          'one quick step into a low lunge, the staff shooting forward in both hands, its tip stopping exactly at chest height.']),
                   ('b', ['she draws the staff back, spins it once slowly beside her and tucks it behind her back under one arm, then stands up tall and raises two fingers before her chest. She does not turn around.',
                          'she pulls the staff back, rolls it behind her back under her arm and straightens up calmly, the free hand coming up with two fingers raised. She does not turn around.'])):
        RIENG[('kn4_cuong_con', _d, _h)] = [_S + 'Very slow tai chi movement, no motion lines: ' + _N + x for x in _m]


for _h in ('east', 'south', 'north'):
    for _d, _m in (('c', ['she stops the turning staff and slowly draws it back behind her with both hands, twisting her upper body back into a wide low stance.',
                          'the staff stops turning; she pulls it back behind her at waist height, body coiling back, weight sinking low.']),
                   ('d', ['she slowly swings the staff horizontally from behind her across her front at waist height, upper body turning forward, arms extending far to the side.',
                          'one big horizontal swing: the staff travels from behind her across her front at waist height and ends held out far to the side.']),
                   ('e', ['she calmly brings the staff back in front of her and rises into a ready guard. She does not turn around.',
                          'she draws the staff back across her body and stands up into guard. She does not turn around.'])):
        RIENG[('kn1_don', _d, _h)] = [_S + 'Very slow tai chi movement, no motion lines, nothing drawn in the air: ' + _N + x for x in _m]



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
    if ban > 30: q = dict(action=q['description'], frame_count=n, first_frame_url=q['first_frame_url'], last_frame_url=q['last_frame_url'], seed=ban)
    for _ in range(40):
        t = ai.mcp('animate_image' if ban > 30 else 'animate_image_pixminimax', q); m = re.search(r'job_id"?\W+([0-9a-f-]{36})', t)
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


# xoay bổng rồi đâm (11), giữ thế đâm khi rắn bay tới quấn (8), giật bổng về (8), quất xuống (7, chạm đất ở khung 30), đứng dậy về thủ (8)
# Toàn Phong Bổng: lướt tới cắm côn (10), đu lên (7), bay một vòng quanh côn (16), lộn tới giơ côn (8, chạm đất ở khung 40), giữ (2), về thủ (8)
# Phá Vân Liên Côn: hất (trúng ở 3), nhảy, chém 1 (17), thêm hai chém (28, 32), đáp (36), về thủ — bỏ khung có vệt cung
BO_2 = {'east': [('a', 12, [0, 1, 2, 6, 7, 9, 11, 12]), ('b', 11, [0, 1, 3, 4, 5, 6, 7, 8]), ('c', 11, [0, 3, 4, 5, 6, 7, 8]), ('d', 12, [0, 1, 2, 3, 4, 6, 7, 8, 9, 11, 12]), ('e', 12, [0, 1, 2, 3, 4, 5, 6, 8]), ('f', 12, [0, 1, 4, 5, 6, 8, 10, 12])],
        'south': [('a', 11, [0, 1, 2, 6, 7, 9, 11, 12]), ('b', 12, [0, 1, 2, 3, 5, 6, 7, 8]), ('c', 11, [0, 1, 5, 5, 6, 7, 8]), ('d', 12, [0, 1, 2, 3, 4, 7, 8, 9, 10, 11, 12]), ('e', 11, [0, 1, 2, 3, 4, 5, 6, 8]), ('f', 11, [0, 1, 5, 6, 7, 8, 10, 12])],
        'north': [('a', 11, [0, 1, 2, 3, 4, 5, 8, 12]), ('b', 11, [0, 1, 4, 5, 6, 7, 8, 8]), ('c', 11, [0, 1, 4, 5, 6, 7, 8]), ('d', 11, [0, 1, 2, 2, 5, 6, 9, 10, 10, 11, 12]), ('e', 11, [0, 1, 2, 3, 4, 5, 6, 8]), ('f', 11, [0, 1, 5, 6, 7, 8, 10, 12])]}
# Phong Xa Côn: đưa côn ra (0-6), xoay bánh xe 2 vòng (7-22; hướng xuống bỏ các khung côn dựng đứng che mặt), đẩy ngang (23-29, trúng ở 26), về thủ (30-37)
BO_3 = {'east': [('a', 11, [0, 1, 2, 3, 4, 6, 8]), ('b', 11, list(range(16))), ('c', 12, [0, 2, 3, 4, 5, 7, 8]), ('d', 11, [0, 1, 2, 4, 6, 8, 10, 12])],
        'south': [('a', 11, [0, 0, 1, 1, 6, 7, 8]), ('b', 12, [0, 0, 1, 1, 5, 5, 6, 6, 7, 7, 11, 11, 12, 12, 13, 14]), ('c', 11, [0, 1, 2, 6, 7, 8, 8]), ('d', 11, [0, 1, 2, 5, 6, 8, 10, 12])],
        'north': [('a', 12, [0, 1, 4, 5, 6, 7, 8]), ('b', 11, list(range(16))), ('c', 12, [0, 2, 3, 4, 5, 7, 8]), ('d', 11, [0, 1, 4, 5, 6, 8, 10, 12])]}
# Hồi Phong Thoái: ngồi rồi bật ngửa ra sau (rời đất ở 5, đá hất trúng ở 6), rơi đáp trượt (chạm ở 12), đứng dậy về thủ
BO_4 = {'east': [('a', 12, [0, 1, 2, 3, 4, 7, 8, 9, 10, 12]), ('b', 11, [0, 1, 4, 5, 6, 8]), ('c', 12, [0, 1, 2, 3, 4, 6, 8, 10, 12])],
        'south': [('a', 12, [0, 1, 2, 3, 4, 8, 9, 10, 11, 12]), ('b', 11, [0, 1, 5, 6, 7, 8]), ('c', 11, [0, 1, 2, 7, 8, 9, 10, 11, 12])],
        'north': [('a', 11, [0, 1, 2, 3, 4, 5, 6, 8, 10, 12]), ('b', 11, [0, 1, 5, 6, 7, 8]), ('c', 11, [0, 1, 2, 6, 7, 8, 9, 10, 12])]}
# chiêu 4 bản Xà Hình: bỏ các khung máy tự vẽ vòng cung; hướng lên đoạn d dùng bản 13 (chỉ thấy lưng)
BO_4X = {'east': [('a', 11, [0, 1, 2, 3, 5, 7, 8]), ('b', 11, list(range(0, 17, 2))), ('c', 12, [0, 1, 2, 4, 6, 7, 8]),
                  ('d', 12, [0, 1, 2, 3, 4, 6, 7, 8, 9, 10, 12]), ('e', 12, [0, 3, 4, 5, 6, 7, 8]), ('f', 11, [0, 1, 2, 4, 6, 8, 10, 12])],
         'south': [('a', 12, [0, 1, 2, 3, 5, 7, 8]), ('b', 11, list(range(0, 17, 2))), ('c', 11, [0, 0, 4, 5, 6, 7, 8]),
                   ('d', 12, [0, 1, 2, 3, 4, 7, 8, 9, 10, 11, 12]), ('e', 11, [0, 1, 5, 6, 7, 8, 8]), ('f', 11, [0, 1, 5, 6, 7, 8, 10, 12])],
         'north': [('a', 12, [0, 1, 2, 3, 5, 7, 8]), ('b', 11, list(range(0, 17, 2))), ('c', 11, [0, 1, 4, 5, 6, 7, 8]),
                   ('d', 13, [0, 1, 2, 3, 4, 5, 6, 8, 10, 11, 12]), ('e', 12, [0, 1, 4, 5, 6, 7, 8]), ('f', 11, [0, 4, 5, 6, 8, 9, 10, 12])]}
# chiêu 4 Cuồng Côn: a = lao vào điểm huyệt (bỏ khung có vòng cung); b = thu côn ra sau lưng, đứng thủ
BO_4C = {'east': [('a', 12, [0, 1, 2, 3, 4, 6, 8]), ('b', 11, [0, 1, 2, 3, 4, 5, 6, 8, 10, 12])],
         'south': [('a', 12, [0, 1, 4, 5, 6, 7, 8]), ('b', 11, [0, 2, 4, 5, 6, 7, 8, 9, 10, 12])],
         'north': [('a', 12, [0, 1, 2, 3, 4, 6, 8]), ('b', 11, [0, 1, 3, 4, 5, 6, 7, 8, 10, 12])]}
# chiêu 1 bản 2 "Đốn": a, b = quay côn (giống Phong Xa); c = kéo ra sau lấy đà; d = quét ngang (côn qua trước mặt ở khung 3); e = về thủ. Bỏ các khung máy vẽ vòng cung.
BO_1D = {'east': [('a', 11, [0, 1, 2, 3, 4, 6, 8]), ('b', 11, list(range(16))), ('c', 11, [0, 1, 3, 4, 6, 7, 8]), ('d', 12, [0, 1, 2, 3, 4, 5, 6, 8]), ('e', 12, [0, 1, 2, 4, 6, 8, 10, 12])],
         'south': [('a', 11, [0, 0, 1, 1, 6, 7, 8]), ('b', 12, [0, 0, 1, 1, 5, 5, 6, 6, 7, 7, 11, 11, 12, 12, 13, 14]), ('c', 11, [0, 1, 4, 5, 6, 7, 8]), ('d', 12, [0, 1, 2, 3, 4, 5, 6, 8]), ('e', 11, [0, 1, 2, 4, 6, 8, 10, 12])],
         'north': [('a', 12, [0, 1, 4, 5, 6, 7, 8]), ('b', 11, list(range(16))), ('c', 12, [0, 0, 4, 5, 6, 7, 8]), ('d', 12, [0, 1, 2, 3, 4, 5, 6, 8]), ('e', 11, [0, 1, 2, 4, 6, 8, 10, 12])]}
BO = {'kn1_toan_phong': {'east': [('a', 11, [0, 1, 2, 3, 4, 5, 8, 9, 10, 12]), ('b', 12, [0, 1, 4, 5, 6, 7, 8]), ('c', 13, list(range(1, 17))), ('d', 12, [0, 1, 2, 3, 4, 5, 7, 12, 12, 12]), ('e', 12, [1, 2, 3, 4, 6, 8, 10, 12])],
                         'south': [('a', 11, [0, 1, 2, 3, 4, 5, 8, 9, 10, 12]), ('b', 11, [0, 2, 3, 4, 5, 6, 8]), ('c', 13, list(range(1, 17))), ('d', 12, [0, 1, 2, 3, 4, 5, 6, 12, 12, 12]), ('e', 11, [1, 2, 3, 4, 6, 8, 10, 12])],
                         'north': [('a', 11, [0, 2, 3, 4, 5, 6, 7, 8, 10, 12]), ('b', 11, [0, 1, 2, 3, 4, 6, 8]), ('c', 11, list(range(1, 17))), ('d', 12, [0, 1, 2, 3, 4, 5, 6, 12, 12, 12]), ('e', 11, [1, 2, 3, 4, 6, 8, 10, 12])]},
      'kn2_pha_van': BO_2, 'kn3_phong_xa': BO_3, 'kn4_hoi_phong': BO_4, 'kn4_xa_hinh': BO_4X, 'kn4_cuong_con': BO_4C, 'kn1_don': BO_1D,
      'kn1_xa_trien': {'east': [('a', 11, [0, 1, 2, 3, 4, 5, 6, 7, 8, 10, 12]), ('b', 12, [1, 2, 3, 4, 5, 6, 7, 8]), ('c', 11, [1, 2, 3, 4, 5, 6, 7, 8]), ('d', 12, [0, 1, 2, 3, 8, 8, 8]), ('e', 12, [1, 2, 3, 4, 6, 8, 10, 12])],
                       'south': [('a', 12, [0, 1, 2, 3, 4, 5, 6, 7, 8, 10, 12]), ('b', 11, [1, 2, 3, 4, 5, 6, 7, 8]), ('c', 11, [1, 2, 3, 4, 5, 6, 7, 8]), ('d', 12, [0, 1, 2, 3, 4, 8, 8]), ('e', 11, [1, 2, 3, 4, 6, 8, 10, 12])],
                       'north': [('a', 13, [0, 1, 2, 3, 4, 5, 8, 9, 10, 11, 12]), ('b', 11, [1, 2, 3, 4, 5, 6, 7, 8]), ('c', 11, [1, 2, 3, 4, 5, 6, 7, 8]), ('d', 12, [0, 1, 2, 3, 4, 5, 8]), ('e', 11, [1, 2, 3, 4, 6, 8, 10, 12])]}}
CAT = {}


def _cat(a, y):
    if y: a.paste((0, 0, 0, 0), (0, y, a.width, a.height))
    return a


def lam(don):
    """BO[don][h] = [(đoạn, bản, [khung], (hướng khác))] -> lan30, chỉ giữ khối người + côn."""
    for h, ds in BO[don].items():
        d = f'{G}{don}/lan30/{h}'; os.makedirs(d, exist_ok=True); [os.remove(f'{d}/{f}') for f in os.listdir(d)]; i = 0
        for doan, ban, ks, *g in ds:
            for k in ks: cn.khoi_lon(_cat(Image.open(f'{G}{don}/doan/{doan}/{(g or [h])[0]}_{ban}/{k:02d}.png').convert('RGBA'), CAT.get((don, doan, (g or [h])[0], ban, k)))).save(f'{d}/{i:02d}.png'); i += 1
        print(don, h, i)


if __name__ == '__main__':
    if sys.argv[1] == 'gen':
        don, ds = sys.argv[2], sys.argv[3].split(','); hs = sys.argv[4].split(',') if len(sys.argv) > 4 else ['east', 'south', 'north']; bs = [int(x) for x in sys.argv[5].split(',')] if len(sys.argv) > 5 else [11, 12]
        with ThreadPoolExecutor(12) as ex: list(ex.map(lambda a: mot(don, *a), [(d, h, b) for d in ds for h in hs for b in bs]))
    elif sys.argv[1].startswith('kn'): lam(sys.argv[1])
    if sys.argv[1] == 'dang':
        ds = sys.argv[2].split(',')
        with ThreadPoolExecutor(6) as ex: list(ex.map(dang, ds))
        if len(sys.argv) > 3: xem_dang(ds, sys.argv[3])
