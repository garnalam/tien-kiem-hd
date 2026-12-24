"""5 chiêu (phím 1-5) của Thủy trượng nữ Nguyệt Triều: tạo dáng, gen chuyển động, chọn khung. Dùng lại máy của trượng nam (tools/chieu_truong_nam.py), chỉ đổi nhân vật, dáng, lời.
Truyện: docs/truyen_nhan_vat/vung_thuy.md (trời sinh, sức lên xuống theo trăng; múa trượng thành vòng, gom chút nước thành lưỡi trăng).
   python tools/chieu_truong_nu.py dang muaN,nangN [ảnh xem]   |   gen kn1_trang_tron a,b [hướng] [bản]   |   bang kn1_trang_tron a <ảnh>   |   kn1_trang_tron
1. Thủy Tiễn kiểu Trăng Tròn Dần (kn1_trang_tron, duyệt phác 19/12): múa trượng hai vòng, mỗi vòng gom thêm nước, trăng non -> nửa vầng -> trăng tròn
   cao gấp đôi cô trên đầu trượng; đẩy tới: trăng lăn vào bầy địch, vỡ thành trăm lưỡi trăng."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chieu_truong_nam as m
from concurrent.futures import ThreadPoolExecutor

m.G = 'gen_ai/don_moi/thuy_truong_nu/'; m.GOC = open(m.G + 'cam_id.txt').read().strip()[:36]
m.GIU = (' Same young woman, same face, long wavy dark purple-brown hair with a high bun, teal hair ornaments, white and blue layered hanfu dress with long wide white sleeves and teal ribbons. '
         'The staff is the same rigid straight long silver staff with a silver crescent moon at its top and a small hanging blue charm, same length as before, held in her hands. Empty background, no effects, no water, no moon in the sky.')
m.DANG = {
    'muaN': 'Twirling the staff: graceful dancer pose, standing on her left foot with the right knee lifted, both hands hold the long staff level across her body at chest height, the crescent moon end pointing forward, her body turned slightly, long hair and sleeves swinging, face uncovered.',
    'nangN': 'Holding up the moon: standing tall on tiptoe, both arms stretched high above her head holding the long staff straight up vertically, the crescent moon at the very top high above her, chin lifted, eyes looking up, wide sleeves falling down her arms, face uncovered.',
    'dayN': 'Pushing the moon away: a long forward lunge, front knee bent, back leg straight, both arms thrust forward holding the long staff slanted upward in front of her, the crescent moon end forward and up at head height, hair and ribbons blown back, face uncovered.',
    'dayE': 'Pushing the moon away, facing right: a long forward lunge to the right, front right knee bent, back leg straight, both arms thrust forward to the right holding the long staff slanted up toward the upper right, the crescent moon end is in FRONT of her face on the right side at head height, the bottom end of the staff behind her lower left, hair and ribbons blown back to the left, face uncovered.',
    'nangE': 'Holding up the moon, facing right: standing tall on tiptoe, both arms stretched straight up above her head, her two hands gripping the long staff above her head so the whole staff stands vertical high over her head, the crescent moon top far above her, looking up, sleeves fallen down her arms, face uncovered.',
    # chiêu 2 Sóng Đóng Băng
    'quetN': 'Low sweeping stance: crouching very low in a deep wide stance, one knee almost touching the ground, both hands hold the long staff level and low just above the ground pointing forward, the crescent moon top skimming forward near the ground, hair and sleeves swept back, face uncovered.',
    'goN': 'Striking the ground: standing upright and firm with feet together, both hands grip the long staff held vertically in front of her body, its bottom end planted hard on the ground, the crescent moon top above her head, chin raised, determined eyes, face uncovered.',
    'goS': 'Striking the ground, facing the viewer: standing upright and firm with feet together, her right hand grips the long staff held vertically at her right side, well beside her body and never in front of her face, its bottom end planted hard on the ground, the crescent moon top above her shoulder, her left palm open beside her chest, determined eyes, face fully visible.',
    'chiN': 'Commanding gesture: standing in a firm side stance, her left arm stretched straight forward with an open palm pushing out, her right hand holds the long staff upright beside her body, fierce calm eyes looking forward, sleeves and ribbons blown back, face uncovered.',
    # chiêu 4 Đèn Lồng Trăng
    'mocN': 'Hooking a lantern: a graceful dancer pose standing on her right foot with the left leg lifted behind her, body turned slightly, both hands hold the long staff slanted steeply up and forward, the crescent moon top raised high in front of her well above her head as if a lantern hangs from it, she looks up at the moon tip, hair and sleeves swinging, face uncovered.',
    'vungN': 'Flinging forward: a wide forward stance with the back heel lifted, body twisted forward, her right arm swung far forward holding the long staff by its lower part so the staff points far forward and slightly down, the crescent moon end at the front, her left arm stretched back for balance, wide sleeves and hair flying forward, face uncovered.',
    # chiêu 5 Hóa Bóng Nước (nữ thần nước)
    'veN': 'Drawing a magic circle: a graceful low dancer stance, body leaning forward, both hands hold the long staff slanted down so its crescent moon top touches the ground far in front of her as if drawing a line on the ground, one leg stretched back, hair and sleeves swinging, face uncovered.',
    'bayN': 'Floating up: she floats in the air on tiptoe with her feet off the ground, body upright and serene, both hands holding the long staff upright in front of her chest, eyes closed, long hair, ribbons and wide sleeves lifting upward and outward, face uncovered.',
}
m.THE = {('dayN', 'east'): 'dayE', ('goN', 'south'): 'goS'}      # nangE gen ra vẫn cầm trượng bên người như nangN: dùng nangN
m.MAT = {'east': 'Her face stays in side profile looking to the right.', 'south': 'She faces the viewer, her face is never covered by the staff, a hand or a sleeve.', 'north': 'Seen from behind, her face is not visible.'}
m.NGUOI = 'a chibi young woman with long wavy dark hair in a high bun, white and blue hanfu dress with wide sleeves, holding a long straight silver staff topped with a silver crescent moon'
m.SACH = 'The staff is one rigid straight piece, always the same length, the crescent moon top always the same. Only her body, clothes and staff exist: no drawn arcs, no trail, no light, no water, no splash, empty background.'
_S = 'Clean character sprite only, plain empty background, nothing drawn in the air. '
_N = 'She stays at the same spot in the picture, no ground is drawn. '
_H = {'east': '', 'south': ' She keeps facing the viewer the whole time.', 'north': ' Seen only from behind the whole time, she never turns sideways and her face is never visible.'}
m.DOAN = {('kn1_trang_tron', 'a'): ('the', 'muaN', 12, []), ('kn1_trang_tron', 'b'): ('muaN', 'muaN', 12, []), ('kn1_trang_tron', 'c'): ('muaN', 'nangN', 12, []),
          ('kn1_trang_tron', 'd'): ('nangN', 'nangN', 8, []), ('kn1_trang_tron', 'e'): ('nangN', 'dayN', 12, []), ('kn1_trang_tron', 'f'): ('dayN', 'dayN', 8, []),
          ('kn1_trang_tron', 'g'): ('dayN', 'the', 12, [])}
m.DOAN.update({('kn2_song_bang', 'a'): ('the', 'quetN', 12, []), ('kn2_song_bang', 'b'): ('quetN', 'quetN', 8, []), ('kn2_song_bang', 'c'): ('quetN', 'goN', 12, []),
               ('kn2_song_bang', 'd'): ('goN', 'goN', 8, []), ('kn2_song_bang', 'e'): ('goN', 'chiN', 12, []), ('kn2_song_bang', 'f'): ('chiN', 'chiN', 8, []), ('kn2_song_bang', 'g'): ('chiN', 'the', 12, [])})
# chiêu 3 Lặn Triều (user chọn 19/12): a đứng thủ -> gõ trượng xuống vũng nước (mới gen); b..e dùng lại đoạn d,e,f,g của kn2_song_bang (giữ gõ, chỉ tay, giữ, về thủ)
m.DOAN.update({('kn3_lan_trieu', 'a'): ('the', 'goN', 12, []), ('kn3_lan_trieu', 'd'): ('goN', 'goN', 8, []), ('kn3_lan_trieu', 'e'): ('goN', 'chiN', 12, []),
               ('kn3_lan_trieu', 'f'): ('chiN', 'chiN', 8, []), ('kn3_lan_trieu', 'g'): ('chiN', 'the', 12, [])})
m.RIENG = {}
for _h in ('east', 'south', 'north'):
    for _d, _ms, _k in (('a', ['like a dancer she spins the long staff once around her hand in front of her body, rising onto one foot, and catches it level across her chest.',
                              'she twirls the staff one full turn with both hands, the staff rotating like a windmill in front of her, then holds it level across her chest standing on one leg.'], 'Graceful dance, the staff spins quickly but no motion lines are drawn'),
                        ('b', ['she spins the long staff around one more full turn in front of her like a windmill, her body turning gracefully with it, and catches it level again across her chest.',
                               'one more elegant full twirl of the staff in front of her body, hair and sleeves swinging, ending with the staff level across her chest again.'], 'Graceful dance, the staff spins quickly but no motion lines are drawn'),
                        ('c', ['she sweeps the staff upward and stretches up on tiptoe, lifting the staff straight up high above her head with both hands, looking up.',
                               'she rises tall, both arms carrying the staff up until it stands straight up high above her head, chin lifted.'], 'Smooth graceful movement, no motion lines'),
                        ('d', ['she holds the staff high without moving as if holding something heavy above her, only her hair, ribbons and sleeves sway softly.',
                               'the pose stays exactly the same like a statue, only hair and ribbon tips sway gently.'], 'Very slow, no motion lines'),
                        ('e', ['she steps forward into a long lunge and thrusts the raised staff forward and down with both hands as if pushing a heavy ball away.',
                               'with one strong step forward she pushes both arms forward, the staff swinging from straight up to slanted forward, like shoving something huge away.'], 'Strong quick push, no motion lines'),
                        ('f', ['she holds the lunge without moving, the staff stays pushed forward, only her hair, ribbons and sleeves flutter backward.',
                               'the pose stays exactly the same like a statue, only cloth and hair tips sway backward.'], 'Very slow, no motion lines'),
                        ('g', ['she draws back from the lunge, stands up straight and brings the staff back to rest upright beside her, calm and graceful.',
                               'breathing out she steps back and straightens, the staff returning upright to her side.'], 'Slow graceful movement, no motion lines')):
        m.RIENG[('kn1_trang_tron', _d, _h)] = [_S + _k + ', nothing drawn in the air: ' + _N + x + _H[_h] for x in _ms]
for _h in ('east', 'south', 'north'):
    for _d, _ms, _k in (('a', ['she drops low into a deep crouch and sweeps the long staff in a wide low arc along the ground in front of her, ending crouched with the staff level and low pointing forward.',
                              'in one flowing motion she sinks into a low stance while the staff sweeps low across the ground from one side to the front, ending low with the staff pointing forward near the ground.'], 'Graceful sweeping movement, no motion lines'),
                        ('b', ['she holds the low crouch without moving, the staff stays low and forward, only her hair, ribbons and sleeves flutter backward.',
                               'the pose stays exactly the same like a statue, only hair and cloth tips sway backward.'], 'Very slow, no motion lines'),
                        ('c', ['she rises from the crouch, lifts the staff upright in front of her with both hands and strikes its bottom end down hard onto the ground once.',
                               'she stands up straight, swinging the staff up to vertical in front of her body and stamps its bottom end down firmly on the ground.'], 'Strong movement, no motion lines'),
                        ('d', ['she holds the staff planted on the ground without moving, only her hair, ribbons and sleeves sway softly.',
                               'the pose stays exactly the same like a statue, only hair and ribbon tips sway gently.'], 'Very slow, no motion lines'),
                        ('e', ['keeping the staff upright at her side in her right hand, she turns slightly and thrusts her left palm straight forward.',
                               'she shifts into a firm stance, her left arm shooting forward with the palm open, the staff staying upright beside her.'], 'Quick firm movement, no motion lines'),
                        ('f', ['she holds the pose with the palm pushed forward without moving, only her hair, ribbons and sleeves flutter backward.',
                               'the pose stays exactly the same like a statue, only cloth and hair tips sway backward.'], 'Very slow, no motion lines'),
                        ('g', ['she lowers her arm, relaxes and stands calmly with the staff resting upright beside her.',
                               'breathing out she brings her hand back and stands at ease, the staff upright at her side.'], 'Slow graceful movement, no motion lines')):
        m.RIENG[('kn2_song_bang', _d, _h)] = [_S + _k + ', nothing drawn in the air: ' + _N + x + _H[_h] for x in _ms]
for _h in ('east', 'south', 'north'):
    m.RIENG[('kn3_lan_trieu', 'a', _h)] = [_S + 'Firm quick movement, no motion lines, nothing drawn in the air: ' + _N + x + _H[_h] for x in (
        'from her calm stance she lifts the long staff a little with both hands and stamps its bottom end straight down hard onto the ground at her feet, ending standing upright with the staff planted vertically.',
        'she raises the staff upright in front of her and strikes its bottom end down firmly on the ground right at her feet, then holds it planted, standing straight.')]
# chiêu 4 Đèn Lồng Trăng (user chọn 19/12, "đèn lồng to đẹp 1 chút"): a xoay một vòng rồi hất trượng móc đèn 1, b xoay tiếp móc đèn 2 (bản 11), đèn 3 (bản 12),
# d giữ thế móc (độc bắn vào đèn, đèn nuốt), e vung trượng thả cả chùm đèn, f giữ (đèn bay vào bầy, nổ), g về thủ.
m.DOAN.update({('kn4_den_long', 'a'): ('the', 'mocN', 12, []), ('kn4_den_long', 'b'): ('mocN', 'mocN', 12, []), ('kn4_den_long', 'd'): ('mocN', 'mocN', 8, []),
               ('kn4_den_long', 'e'): ('mocN', 'vungN', 12, []), ('kn4_den_long', 'f'): ('vungN', 'vungN', 8, []), ('kn4_den_long', 'g'): ('vungN', 'the', 12, [])})
for _h in ('east', 'south', 'north'):
    for _d, _ms, _k in (('a', ['like a dancer she spins around once on one foot, the long staff sweeping around with her body, and at the end of the spin she scoops the staff upward so its crescent moon top rises high in front of her, ending on one foot.',
                              'she twirls gracefully on her toes in one full turn, hair and sleeves flowing out, then lifts the staff in a rising scoop until the crescent moon top is raised high in front of her, standing on one leg.'], 'Graceful dance, no motion lines'),
                        ('b', ['she lowers the staff and turns around once more in an elegant pirouette, then scoops the staff up again so the crescent moon top rises high in front of her, ending in the same pose.',
                               'one more graceful spin on her toes with the staff dipping low during the turn, then a rising scoop that lifts the crescent moon top high in front of her again.'], 'Graceful dance, no motion lines'),
                        ('d', ['she holds the pose without moving, the staff raised high in front of her, only her hair, ribbons and sleeves sway softly.',
                               'the pose stays exactly the same like a statue, only hair and ribbon tips sway gently.'], 'Very slow, no motion lines'),
                        ('e', ['she draws the staff back over her shoulder, then steps forward and swings it in a big arc from high behind her down and forward, ending with the staff flung far forward, as if throwing many things ahead.',
                               'with a graceful step forward she whips the long staff from up high in a wide forward arc, her body twisting with the swing, ending with the staff pointing far forward.'], 'Strong flowing swing, no motion lines'),
                        ('f', ['she holds the forward pose without moving, the staff pointing forward, only her hair, ribbons and sleeves flutter forward then settle.',
                               'the pose stays exactly the same like a statue, only cloth and hair tips sway.'], 'Very slow, no motion lines'),
                        ('g', ['she draws the staff back, stands up straight and rests the staff upright beside her, calm and graceful.',
                               'breathing out she steps back and straightens, the staff returning upright to her side.'], 'Slow graceful movement, no motion lines')):
        m.RIENG[('kn4_den_long', _d, _h)] = [_S + _k + ', nothing drawn in the air: ' + _N + x + _H[_h] for x in _ms]
# chiêu 5 Hóa Bóng Nước (user chọn 19/12 kiểu B, nữ thần mẫu B): a cúi người hạ đầu trượng xuống đất, b xoay người kéo đầu trượng vẽ vòng trận, c nhún bay lên ôm trượng,
# d lơ lửng (hóa nữ thần: hoa_<h> của tools/nu_than.py), g từ lơ lửng đáp xuống về thủ.
m.DOAN.update({('kn5_hoa_nuoc', 'a'): ('the', 'veN', 12, []), ('kn5_hoa_nuoc', 'b'): ('veN', 'veN', 12, []), ('kn5_hoa_nuoc', 'c'): ('veN', 'bayN', 12, []),
               ('kn5_hoa_nuoc', 'd'): ('bayN', 'bayN', 8, []), ('kn5_hoa_nuoc', 'g'): ('bayN', 'the', 12, [])})
for _h in ('east', 'south', 'north'):
    for _d, _ms, _k in (('a', ['she steps into a long low dancer stance and lowers the staff until its crescent moon top touches the ground in front of her.',
                              'she bends forward gracefully, one leg sliding back, and brings the crescent moon top of the staff down to the ground ahead of her.'], 'Smooth graceful movement, no motion lines'),
                        ('b', ['staying low she spins around once in a full circle, dragging the crescent moon top of the staff along the ground around her like drawing a circle, ending in the same low stance.',
                               'one full low turn like a dancer, the staff tip gliding over the ground all the way around her, hair and sleeves flowing, ending in the same pose.'], 'Graceful low spin, no motion lines'),
                        ('c', ['she rises, draws the staff upright to her chest with both hands, closes her eyes and gently lifts off the ground onto floating tiptoes.',
                               'she straightens up, holds the staff vertical before her chest and floats up weightlessly, hair and sleeves lifting.'], 'Soft weightless movement, no motion lines'),
                        ('d', ['she floats in place with eyes closed, only her hair, ribbons and sleeves drift upward softly.',
                               'the pose stays exactly the same, only hair and ribbon tips drift gently as if under water.'], 'Very slow, no motion lines'),
                        ('g', ['she gently lands on her feet, opens her eyes and lowers the staff to rest upright beside her.',
                               'she comes down softly, straightens and stands calmly, the staff returning to her side.'], 'Slow graceful movement, no motion lines')):
        m.RIENG[('kn5_hoa_nuoc', _d, _h)] = [_S + _k + ', nothing drawn in the air: ' + _N + x + _H[_h] for x in _ms]
m.BO = {}
# Trăng Tròn Dần (19/12): a múa vòng 1 (0-9, trăng non hiện), b múa vòng 2 (10-20, trăng non -> nửa vầng), c giơ trượng (21-29, nửa -> tròn, bay lên trên đầu),
# d giữ (30-38, trăng tròn xoáy), e đẩy tới (39-48, trăng bay vào bầy địch), f giữ (49-57, trăng vỡ thành trăm lưỡi trăng), g về thủ (58-67).
# Vệt cung xanh pixminimax tự vẽ lúc múa trượng: giữ lại (như vệt trăng non của đòn J), bỏ vệt xám. Hướng lên: đoạn a quay mặt ra máy quay -> thay bằng b (luôn quay lưng).
_A1 = [0, 1, 2, 3, 4, 5, 6, 8, 10, 12]; _B1 = [0, 1, 2, 3, 4, 5, 6, 7, 8, 10, 12]; _C1 = [0, 1, 2, 3, 4, 6, 8, 10, 12]; _9 = list(range(9)); _G1 = [0, 1, 2, 3, 4, 5, 6, 8, 10, 12]
m.BO['kn1_trang_tron'] = {'east': [('a', 11, _A1), ('b', 11, _B1), ('c', 11, _C1), ('d', 11, _9), ('e', 11, [0, 1, 2, 4, 5, 6, 7, 8, 10, 12]), ('f', 11, _9), ('g', 11, _G1)],
                          'south': [('a', 11, _A1), ('b', 11, _B1), ('c', 11, _C1), ('d', 11, _9), ('e', 11, [0, 1, 2, 4, 5, 6, 7, 8, 10, 12]), ('f', 11, _9), ('g', 11, _G1)],
                          'north': [('a', 11, [0]), ('b', 11, [0, 1, 2, 3, 4, 5, 6, 7, 8]), ('b', 11, _B1), ('c', 11, _C1), ('d', 11, _9), ('e', 12, [0, 1, 2, 4, 5, 6, 7, 8, 10, 12]), ('f', 11, _9), ('g', 11, _G1)]}

# Sóng Đóng Băng (19/12): a quét trượng sát đất (0-9, sóng hình trăng cuộn lên ở 4), b giữ thế thấp (10-18, sóng lớn dần cuốn tới trùm bầy địch), c đứng dậy gõ trượng (19-28, đông băng ở 25),
# d giữ (29-37, sóng băng đứng yên), e chỉ tay (38-47, sóng băng vỡ ở 41), f giữ (48-56), g về thủ (57-66). Hướng lên: bỏ các khung quay mặt ra máy quay; xuống: bỏ khung có vòng tròn lúc chỉ tay.
m.BO['kn2_song_bang'] = {'east': [('a', 11, _A1), ('b', 11, _9), ('c', 11, _A1), ('d', 11, _9), ('e', 11, _A1), ('f', 11, _9), ('g', 11, _A1)],
                         'south': [('a', 11, _A1), ('b', 11, _9), ('c', 11, _A1), ('d', 11, _9), ('e', 11, [0, 1, 2, 2, 5, 6, 7, 8, 10, 12]), ('f', 11, _9), ('g', 11, _A1)],
                         'north': [('a', 11, [0, 0, 0, 5, 6, 7, 8, 9, 10, 12]), ('b', 11, _9), ('c', 11, [0, 3, 4, 5, 6, 7, 8, 10, 12, 12]), ('d', 11, _9), ('e', 12, _A1), ('f', 11, _9), ('g', 11, [0, 1, 4, 5, 6, 7, 8, 10, 12, 12])]}

# Lặn Triều (19/12): a gõ trượng xuống vũng nước (0-9, chạm ở 5), d giữ x3 (10-18 cô chìm xuống vũng, tượng nước trồi lên chỗ cũ; 19-27 cô ẩn, bầy xông vào tượng;
# 28-36 cô trồi lên ở vũng xa phía sau), e chỉ tay (37-46, tượng nổ ở 41), f giữ (47-55), g về thủ (56-65). Đoạn d..g chép từ kn2_song_bang (cùng khung đã chọn).
# a: ngang/xuống lấy bản 12 (bản 11 có vệt vung lớn); lên: bỏ khung quay nghiêng và khung có vệt.
m.BO['kn3_lan_trieu'] = {'east': [('a', 12, _A1), ('d', 11, _9), ('d', 11, _9), ('d', 11, _9), ('e', 11, _A1), ('f', 11, _9), ('g', 11, _A1)],
                         'south': [('a', 12, [0, 1, 2, 3, 4, 6, 7, 8, 10, 12]), ('d', 11, _9), ('d', 11, _9), ('d', 11, _9), ('e', 11, [0, 1, 2, 2, 5, 6, 7, 8, 10, 12]), ('f', 11, _9), ('g', 11, _A1)],
                         'north': [('a', 11, [0, 0, 0, 4, 5, 6, 7, 8, 10, 12]), ('d', 11, _9), ('d', 11, _9), ('d', 11, _9), ('e', 12, _A1), ('f', 11, _9), ('g', 11, [0, 1, 4, 5, 6, 7, 8, 10, 12, 12])]}

# Đèn Lồng Trăng (19/12): a xoay móc đèn 1 (0-9, đèn hiện ở 8), b xoay móc đèn 2 (10-19, bản 11), b xoay móc đèn 3 (20-29, bản 12), d giữ x2 (30-47, độc bắn vào đèn, đèn nuốt),
# e vung trượng (48-57, thả đèn ở 54), f giữ x2 (58-75, đèn bay vào bầy, nổ), g về thủ (76-85). Hướng lên: e bản 12 bỏ các khung quay mặt ra máy quay.
_E4 = [0, 1, 2, 4, 5, 6, 7, 8, 10, 12]
m.BO['kn4_den_long'] = {'east': [('a', 11, _A1), ('b', 11, _A1), ('b', 12, _A1), ('d', 11, _9), ('d', 11, _9), ('e', 12, _E4), ('f', 11, _9), ('f', 11, _9), ('g', 12, _A1)],
                        'south': [('a', 11, _A1), ('b', 11, _A1), ('b', 12, _A1), ('d', 11, _9), ('d', 11, _9), ('e', 11, _A1), ('f', 11, _9), ('f', 11, _9), ('g', 11, _A1)],
                        'north': [('a', 11, [0, 1, 3, 4, 5, 6, 7, 8, 10, 12]), ('b', 11, _A1), ('b', 12, _A1), ('d', 11, _9), ('d', 11, _9), ('e', 12, [0, 0, 0, 5, 6, 7, 8, 9, 10, 12]), ('f', 11, _9), ('f', 11, _9), ('g', 12, _A1)]}

# Hóa Bóng Nước (19/12): a hạ đầu trượng chạm đất (0-9), b xoay người vẽ vòng trận (10-20), c ôm trượng bay lên (21-30), d x4 lơ lửng (31-66, lúc này hóa nữ thần nên người ẩn), g đáp xuống (67-76).
# b hướng lên = bản 13 ghép từ b/east_11 (5,6,7,8,1,2,3,4,5: xoay từ lưng qua mặt rồi về lưng), vì bản 11/12 của hướng lên ra cây trượng khác kiểu.
m.BO['kn5_hoa_nuoc'] = {'east': [('a', 12, [0, 1, 3, 4, 5, 6, 7, 8, 10, 12]), ('b', 11, _B1), ('c', 12, _A1), ('d', 11, _9), ('d', 11, _9), ('d', 11, _9), ('d', 11, _9), ('g', 12, _A1)],
                        'south': [('a', 11, _A1), ('b', 12, _B1), ('c', 11, _A1), ('d', 11, _9), ('d', 11, _9), ('d', 11, _9), ('d', 11, _9), ('g', 12, _A1)],
                        'north': [('a', 11, _A1), ('b', 13, list(range(11))), ('c', 11, _A1), ('d', 11, _9), ('d', 11, _9), ('d', 11, _9), ('d', 11, _9), ('g', 11, [0, 0, 6, 7, 8, 9, 10, 11, 12, 12])]}

if __name__ == '__main__':
    a = sys.argv
    if a[1] == 'gen':
        don, ds = a[2], a[3].split(','); hs = a[4].split(',') if len(a) > 4 else ['east', 'south', 'north']; bs = [int(x) for x in a[5].split(',')] if len(a) > 5 else [11, 12]
        with ThreadPoolExecutor(12) as ex: list(ex.map(lambda q: m.mot(don, *q), [(d, h, b) for d in ds for h in hs for b in bs]))
    elif a[1] == 'bang': m.bang(a[2], a[3], a[4])
    elif a[1] == 'dang':
        ds = a[2].split(',')
        with ThreadPoolExecutor(6) as ex: list(ex.map(m.dang, ds))
        if len(a) > 3: m.xem_dang(ds, a[3])
    elif a[1].startswith('kn'): m.lam(a[1])
