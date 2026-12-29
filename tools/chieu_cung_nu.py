"""5 chiêu (phím 1-5) của Mộc cung nữ: gen chuyển động rồi chọn khung. Chủ đề nữ = bồ công anh và gió (cung nam = linh thú rừng; bướm là của đàn nữ, đừng dùng).
   python tools/chieu_cung_nu.py gen kn1_truy_hon a,b [west,south,north] [1,2,3]   -> gen_ai/don_moi/moc_cung_nu/<don>/doan/<doan>/<huong>_<ban>/NN.png
   python tools/chieu_cung_nu.py kn1_truy_hon                                      -> .../lan30/<east|south|north>/NN.png
1. Truy Hồn Tiễn (kn1_truy_hon): lướt ngả người ra sau (dáng ngua) buông tên, rồi kiễng chân đưa hai ngón tay dẫn đường (dáng chi): mũi tên đuôi bông lượn vòng
   qua từng địch, mỗi chỗ bật lên một bông bồ công anh; tên cắm đất mọc bông khổng lồ, vẩy tay thì gió thổi bung hạt (gen_ai/ket_qua/moc/bo_cong_anh; ho_diep bỏ vì trùng đàn nữ). Nam: sói chạy thẳng.
2. Liên Châu Tiễn (kn2_lien_chau): hạ thấp (dáng xoe) rồi múa xoay, gió lá liễu tách ra 5 ảo ảnh của cô vây quanh địch, lần lượt bắn xuyên qua giữa thành hình sao;
   cô kiễng chân bắt chéo (dáng hoi) giương cung, cả sáu cùng buông tên: chong chóng lá liễu bung ra (gen_ai/ket_qua/moc/la_lieu). Nam: 5 ngọc xâu chuỗi nở hoa.
3. Quyển Diệp Tiễn (kn3_quyen_diep): bước lên chúc cung bắn xuống đất trước chân (dáng chuc), dương xỉ lá cuộn khổng lồ mọc chạy dài về phía địch thành hành lang;
   cô nâng cung kéo dây trống (dáng cang), cả hàng lá cuộn lại giữ địch; buông dây thì lá bật tung (gen_ai/ket_qua/moc/duong_xi). Nam: vòng trúc vây địch.
4. Đằng Hoa Tiễn (kn4_dang_hoa; thay Lạc Nhạn Xạ): xích đu dây hoa tử đằng thả từ trời xuống, cô nhảy lên ngồi (dáng ngoi), đung đưa bắn ba mũi, mỗi chỗ cắm buông xuống một chùm hoa;
   tới đỉnh đưa cuối thì ngả người duỗi chân (dáng tha) buông mũi lớn: cả giàn tử đằng đổ xuống rồi rã thành mưa cánh hoa (gen_ai/ket_qua/moc/tu_dang). Xích đu do mã vẽ phía sau người.
5. Vạn Diệp Triều Phong (kn5_van_diep): dựng cung khấn (dáng cau), ngửa người giương lên trời (troi5E/A; hướng xuống kéo dây trống cangC vì tên cắt ngang mắt), lá tụ thành mũi tên bay lên trời rồi rơi xuống
   mọc thành cây bạch quả trắng khổng lồ; cô hạ cung đưa tay (dáng goi), phất tay thì lá lìa cành cuốn thành bão quanh địch rồi tan (gen_ai/ket_qua/moc/bach_qua). Nam: cung thần + mưa tên.
Góc ngang gen bằng hướng west (thấy trọn mặt) rồi lật lại thành east. Khung 176, chân (88, 144)."""
import os, re, sys, json, time
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageOps
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cuoi_ngua_ai as ai
import cung_nhin as cn
G = 'gen_ai/don_moi/moc_cung_nu/'; O, DX, DY = 176, 32, 44
SACH = ('The bow stays in the left hand, same size and shape, only its string moves. No flying arrow, no trail, no glow, no sparks, no dust.')
YEN = 'The left arm, the bow, the head and the legs do not move at all and never change; she never turns and never lowers the bow. Only small things move: '
# dáng riêng từng hướng: hướng xuống cung nằm ngang (bộ C), hai hướng kia bộ A
THE = {('ngam', 'south'): 'ngamC', ('ngam', 'west'): 'ngamA', ('ngam', 'north'): 'ngamA', ('ngua', 'west'): 'nguaB', ('ngua', 'south'): 'nguaC', ('ngua', 'north'): 'nguaA',
       ('chi', 'west'): 'chiA', ('chi', 'south'): 'chiA', ('chi', 'north'): 'chiA',
       ('xoe', 'west'): 'xoeA', ('xoe', 'south'): 'xoeA', ('xoe', 'north'): 'xoeA', ('hoi', 'west'): 'hoiB', ('hoi', 'south'): 'hoiB', ('hoi', 'north'): 'hoiB',
       ('chuc', 'west'): 'chucA', ('chuc', 'south'): 'chucA', ('chuc', 'north'): 'chucA', ('cang', 'west'): 'cangA', ('cang', 'south'): 'cangC', ('cang', 'north'): 'cangA',
       ('ngoi', 'west'): 'ngoiA', ('ngoi', 'south'): 'ngoiA', ('ngoi', 'north'): 'ngoiA', ('tha', 'west'): 'thaA', ('tha', 'south'): 'thaA', ('tha', 'north'): 'thaA',
       ('cau', 'west'): 'cauC', ('cau', 'south'): 'cauC', ('cau', 'north'): 'cauC', ('troi5', 'west'): 'troi5E', ('troi5', 'south'): 'cangC', ('troi5', 'north'): 'troi5A',
       ('goi', 'west'): 'goiC', ('goi', 'south'): 'goiB', ('goi', 'north'): 'goiB'}
MAT = {'west': 'Her face stays in side profile looking to the left at the target.', 'south': 'She faces the viewer, her face is never covered.', 'north': 'Seen from behind the whole time, her face is never visible.'}
# (đòn, đoạn): (dáng đầu, dáng cuối, số khung, [lời tả])
DOAN = {('kn1_truy_hon', 'a'): ('ngam', 'ngua', 12, [
            'Keeping the bow at full draw and aimed, she glides like a dancer: a light step, the front leg slides out long with pointed toe, her body leans far back and sinks onto the bent back leg, ponytail and leaf skirt swinging. The arrow is never released.',
            'With the bow drawn the whole time she sways softly, lifts the front foot in a small curve and stretches it far forward while her body leans back low; ponytail follows in a big wave. Nothing is shot.']),
        ('kn1_truy_hon', 'b'): ('ngua', 'chi', 16, [
            'Leaning back she holds still a moment, then releases: the string snaps straight, the arrow is gone, the right hand flies open; then she rises in one flowing motion onto the tiptoes of one foot, the left hand swings the bow down behind her hip, and the right arm sweeps forward in a round arc until two fingers point at the target.',
            'She lets the arrow go at once, string straight, ponytail whipping; then she floats up onto one tiptoe, the other leg lifting behind her, lowers the bow to her hip and stretches the right hand out gracefully toward the target.']),
        ('kn1_truy_hon', 'c'): ('chi', 'chi', 12, [
            'Balanced on one tiptoe she conducts with her right hand like guiding a butterfly: the hand with two pointing fingers draws one slow round wave up, across and down in the air and comes back; her body sways with it, ponytail and skirt floating. The bow stays low behind her hip.',
            'On one tiptoe the pointing right arm rises, makes a soft circle in the air and returns to the same place, wrist bending gracefully, body swaying gently. The bow stays low behind her hip.']),
        ('kn1_truy_hon', 'd'): ('chi', 'ngam', 16, [
            'She flicks the pointing hand open sharply, palm out, and holds it a while on one tiptoe, hair blown back softly; then the lifted foot comes down, the bow swings up in front of her, she puts a new arrow on the string and draws to full draw.',
            'With one quick flick of the wrist her right hand opens like a blossom; she keeps this pose for a while; then she lowers her foot, raises the bow, nocks a new arrow and pulls the string back.']),
        # chiêu 2: a = hạ cung, xoay người xuống thấp; b = múa xoay một vòng; c = xoay lên kiễng chân, giương cung; d = buông mũi cuối, giữ dáng, về thế
        ('kn2_lien_chau', 'a'): ('ngam', 'xoe', 12, [
            'She relaxes the string, the arrow goes back into the quiver, she swings the bow out wide and low to the side and sinks into a low crossed-leg crouch, body winding up like a spring, long ponytail and leaf skirt swinging after her. Nothing is shot.',
            'In one flowing dance motion she lowers the bow, opens both arms like wings, crosses her legs and sinks down low, ponytail flying round. Nothing is shot.']),
        ('kn2_lien_chau', 'b'): ('xoe', 'xoe', 16, [
            'She whirls on the spot: one full fast pirouette through front, side, back and side view and returns to the same pose, arms spread, bow held out, long ponytail and leaf skirt flying out flat in a circle.',
            'Silk road whirling dance: she spins once completely around her own axis, rising a little onto her toes and sinking again, ponytail drawing a big ring, skirt opened like a flower, ending exactly where she began.']),
        ('kn2_lien_chau', 'c'): ('xoe', 'hoi', 12, [
            'She spirals upward out of the crouch, legs uncrossing and crossing again, up onto her tiptoes, brings the bow in front, puts one arrow on the string and draws to full draw, ponytail settling. Nothing is shot.',
            'Rising in a half turn like a dancer she stretches tall on her tiptoes with crossed feet, takes an arrow from the quiver and draws the bow fully. Nothing is shot.']),
        ('kn2_lien_chau', 'd'): ('hoi', 'ngam', 16, [
            YEN + 'on crossed tiptoes she holds the full draw a moment; then the string snaps straight, the arrow is gone, the right hand opens and stretches back elegantly, ponytail and skirt stream back in the wind for a while; at the very end her heels come down and a new arrow is drawn back to the cheek.',
            YEN + 'the string snaps straight and the arrow is gone at once, the right hand opens beside the ear, long ponytail waving; she stays tall on crossed tiptoes a long while; at the very end she steps down and draws a new arrow.']),
        # chiêu 3: a = bước lên chúc cung xuống đất; b = bắn xuống đất rồi nâng cung, kéo dây trống từ từ; c = giữ, buông dây trống, về thế
        ('kn3_quyen_diep', 'a'): ('ngam', 'chuc', 8, [
            'Nothing is shot: in every single frame the string stays pulled back and the same wooden arrow stays lying on the bow. She takes one light gliding step forward, leans over and tilts the drawn bow down until the arrow points at the ground ahead, ponytail swinging.',
            'Nothing is shot: in every single frame the string stays pulled back and the same wooden arrow stays lying on the bow. Smoothly she steps forward and bows down, aiming at the ground before her.']),
        ('kn3_quyen_diep', 'b'): ('chuc', 'cang', 16, [
            'At once the string snaps and the arrow is gone into the ground. She rises gracefully, sweeps the bow up in front of her toward the sky, then slowly pulls the empty string back with two fingers, bending the bow more and more, chest opening, leaning back, ponytail falling behind. No new arrow.',
            'The arrow is gone in the first moment. She straightens up like a dancer, lifts the bow high, shifts her weight to the back leg and draws the empty bowstring slowly and strongly all the way back behind her ear. No arrow on the bow, nothing drawn in the air.']),
        ('kn3_quyen_diep', 'c'): ('cang', 'ngam', 16, [
            YEN + 'she holds the empty drawn string a moment; then the fingers open, the string snaps straight and trembles, the right hand flies back open, ponytail and leaf skirt are blown backward by a strong wind for a while; at the very end she lowers the bow, takes an arrow and draws it.',
            YEN + 'the fingers let go of the empty string at once, the right arm sweeps back wide with open hand, hair and skirt stream backward in a gust; she stays arched and proud a long while; at the very end she lowers the bow and draws a new arrow to her cheek.']),
        # chiêu 4: a = nhún nhảy lên ngồi (xích đu vẽ riêng); b = ngồi bắn một mũi rồi lắp mũi mới; c = buông mũi cuối, ngả người duỗi chân; d = rời xích đu đáp xuống
        ('kn4_dang_hoa', 'a'): ('ngam', 'ngoi', 8, [
            'Her knees stay together and the leaf skirt always covers her thighs. Face never covered by hair. No seat, rope or swing is drawn. Nothing is shot: in every single frame the same wooden arrow stays lying on the drawn bow. She hops lightly backward and up and sits down in the air, knees bending, shins swinging, ankles crossing, ponytail floating up.',
            'Her knees stay together and the leaf skirt always covers her thighs. Face never covered by hair. No seat, rope or swing is drawn. Nothing is shot, the same arrow stays on the bow all the time. With a small graceful hop she lifts both feet and takes a seat in the air, skirt settling over her lap.']),
        ('kn4_dang_hoa', 'b'): ('ngoi', 'ngoi', 12, [
            'Her knees stay together and the leaf skirt always covers her thighs. Face never covered by hair. No seat, rope or swing is drawn. Sitting she shoots: at once the string snaps straight and the arrow is gone; right away the right hand takes a new arrow from the quiver on her back, lays it on the string and draws fully again. Shins swing forward and back, ponytail sways.',
            'Her knees stay together and the leaf skirt always covers her thighs. Face never covered by hair. No seat, rope or swing is drawn. Quick sitting archery: the arrow leaves in the first moment, hand goes to the quiver, new arrow on the string, full draw again at the end. She stays seated, legs dangling and swinging a little.']),
        ('kn4_dang_hoa', 'c'): ('ngoi', 'tha', 12, [
            'Her knees stay together and the leaf skirt always covers her thighs. Face never covered by hair. No seat, rope or swing is drawn. At once the string snaps straight and the arrow is gone; she swings her body: leans far back, stretches both legs forward together with pointed toes, right arm sweeping open behind her, ponytail streaming. No new arrow.',
            'Her knees stay together and the leaf skirt always covers her thighs. Face never covered by hair. No seat, rope or swing is drawn. She lets the arrow go in the first moment and leans back happily, legs stretching out in front, right hand opening wide behind, hair flying. The bow stays in her left hand, string straight.']),
        ('kn4_dang_hoa', 'd'): ('tha', 'ngam', 12, [
            'Her knees stay together and the leaf skirt always covers her thighs. Face never covered by hair. No seat, rope or swing is drawn. She slides off her seat, legs go down, she lands softly on her toes with bent knees, hair and skirt settling downward, stands up, takes an arrow and draws the bow level.',
            'Her knees stay together and the leaf skirt always covers her thighs. Face never covered by hair. No seat, rope or swing is drawn. She brings her legs down under her, floats down, touches the ground lightly, straightens, and at the very end draws a new arrow to her cheek.']),
        # chiêu 5: a = cất tên, dựng cung trước người khấn; b = lấy tên, ngửa người giương cung lên trời; c = buông tên, nhìn theo, hạ cung, đưa tay về phía địch; d = phất tay gọi gió, về thế
        ('kn5_van_diep', 'a'): ('ngam', 'cau', 12, [
            'Nothing is shot: she relaxes the string and puts the arrow back into the quiver, then calmly brings the bow upright in front of her like a candle, both hands at the grip, feet together, rises on her toes, head bows a little and the eyes close. Ponytail settles softly. Face never covered.',
            'Slow and solemn: string relaxed, arrow away, the bow turns upright at arm length, both hands meet on it, she stands tall with feet together and closes her eyes. Nothing is shot.']),
        ('kn5_van_diep', 'b'): ('cau', 'troi5', 12, [
            'She opens her eyes, the right hand takes one arrow from the quiver, lays it on the string, and in one flowing motion she swings the bow up toward the sky, one foot stepping, back arching, drawing fully while looking up; ponytail swings. Nothing is shot.',
            'A graceful rising motion: the bow lifts from the prayer pose up to the sky, an arrow is put on it, the string is pulled back fully, chest open, chin up. Nothing is shot.']),
        ('kn5_van_diep', 'c'): ('troi5', 'goi', 16, [
            'At once the string snaps straight and the arrow is gone into the sky. She keeps looking up for a moment with the empty bow raised, then slowly lowers the bow to her left side and stretches the right arm forward toward the target, palm up, like inviting the wind, ponytail flowing. No new arrow.',
            'The arrow is gone in the first moment, string straight. She follows it with her eyes, straightens up, the bow sinks down beside her hip, the open right hand glides forward at shoulder height. No new arrow, nothing drawn in the air.']),
        ('kn5_van_diep', 'd'): ('goi', 'ngam', 16, [
            'With the bow low at her side she flicks the stretched right hand: the wrist turns over, the arm sweeps once wide and gracefully outward like throwing silk, and holds there while hair and leaf skirt stream back in a strong wind for a while; at the very end she raises the bow, takes an arrow and draws it to her cheek.',
            'Her right hand turns palm down and sweeps sideways in one big calm arc, commanding the wind; she stays in this pose a long while, ponytail and skirt blowing; at the very end the bow comes up, a new arrow is nocked and drawn.'])}
_G = 'Nothing is shot: in every single frame the string stays pulled back and the same wooden arrow stays lying on the bow. '
_C = 'The hand never passes in front of her face or chest and draws no line. '
# lời riêng (ban > 10)
RIENG = {('kn4_dang_hoa', 'b', 'south'): [
            'The lower body is completely still in every frame: knees pressed together, ankles crossed, legs never move or open, skirt over the thighs. The bow stays horizontal in front of her waist in every frame. Only the right arm moves: the arrow is gone at once, the right hand reaches back over the shoulder to the quiver, brings one arrow down onto the string and pulls it back. Face always clear.',
            'Still lower body, knees together, crossed ankles, no leg movement at all. The bow stays level in front of the waist. The string is straight and empty first, the right hand goes to the quiver at her shoulder, returns with a new arrow, lays it on the string, draws. Face always clear, hair calm.',
            'Only her right arm and the ponytail move; legs, skirt, left arm and the horizontal bow stay frozen. Empty string, hand to the quiver, new arrow on the string, full draw. Nothing in front of the face.'],
         ('kn3_quyen_diep', 'c', 'south'): [
            'Her face looks straight at the viewer in every frame, eyes, nose and mouth always clear; no strand of hair ever crosses the face; the ponytail stays behind her back and only its end waves out to the right side. The left arm keeps the bow raised at the side. The right fingers open, the string snaps straight, the right arm opens wide to the side, leaf skirt flutters. At the very end she brings the bow level and draws an arrow.',
            'Calm face toward the viewer, fringe and side locks do not move. Only the arms move: she lets go of the empty string, it becomes straight, the right arm glides out to the side with open hand, she holds this pose; ponytail tip sways behind the shoulder; at the very end she lowers the bow level in front of the waist and draws an arrow.',
            'She releases the empty string and opens the right arm like a wing; head still, face uncovered and unchanged in every frame, hair hangs quietly behind the back, skirt leaves flutter; at the very end the bow comes down level and an arrow is drawn.'],
         ('kn3_quyen_diep', 'c', 'west'): [
            'The left arm never moves: in every single frame it stays stretched out diagonally up to the left holding the whole curved wooden bow high in front of her, far from the body. Only the right hand acts: its fingers open, the bowstring snaps back to a straight line between the bow tips, the right hand swings back behind her, ponytail blows back. Only in the last two frames she brings the bow level and draws an arrow.',
            'The big curved bow stays held up at arm length on the left side of the picture in every frame, clearly visible and whole. She releases the empty bowstring, it becomes straight, her right arm opens wide backward, hair and skirt stream to the right in the wind. She holds this proud pose almost to the end, then draws a new arrow.',
            'She keeps aiming at the sky with the bow at arm length; the string is let go and is straight; right hand open behind her shoulder; ponytail waving. Bow arm fixed, bow always fully visible. At the very end she lowers the bow level and draws an arrow.'],
         ('kn1_truy_hon', 'a', 'west'): [
            _G + 'She only moves her legs and body: the front leg slides forward long with pointed toe, the body leans back and sinks onto the bent back leg, ponytail and skirt swing.',
            _G + 'A smooth gliding step: front foot lifts a little and stretches far forward, hips sink low, body tilts back, long ponytail waves behind her.'],
         ('kn1_truy_hon', 'a', 'south'): [
            _G + 'She only moves her legs and body: she sways her hips, rises on one foot, the other leg bends behind her, ponytail and leaf skirt swing in a wave.',
            _G + 'A light dance step toward the viewer: one leg slides forward, the body sinks softly and leans back, ponytail waving behind her.'],
         ('kn1_truy_hon', 'c', 'south'): [
            _C + 'On one tiptoe she conducts with the right hand out at her side: the arm slowly rises high up beside her head, bends at the wrist, then sinks in a soft wave back to the same place; ponytail and skirt sway.',
            _C + 'The stretched right arm waves softly up and down at her side like a bird wing, fingers pointing, the body swaying; it ends where it began.'],
         ('kn1_truy_hon', 'c', 'north'): [
            _C + 'On one tiptoe she conducts with the right hand out at her side: the arm slowly rises high up beside her head, bends at the wrist, then sinks in a soft wave back to the same place; ponytail and skirt sway.',
            _C + 'The stretched right arm waves softly up and down at her side like a bird wing, fingers pointing, the body swaying; it ends where it began.']}
BO = {'kn1_truy_hon': {'west': [('a', 11, list(range(11))), ('b', 2, [2, 3, 4, 5, 6, 7, 8, 9, 10]), ('c', 1, [2, 3, 4, 6, 7, 8, 9, 11]), ('d', 2, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 14, 16])],
                       'south': [('a', 12, [0, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]), ('b', 3, [1, 2, 4, 5, 6, 7, 8]), ('c', 12, [11, 10, 9, 8, 7, 8, 9, 10, 11]), ('d', 2, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 13, 16])],
                       'north': [('a', 2, [0, 1, 2, 3, 4, 7, 8, 9, 10, 11, 12]), ('b', 3, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]), ('c', 12, [1, 2, 3, 4, 5, 6, 7, 8, 10, 12]), ('d', 2, [4, 5, 6, 7, 8, 9, 10, 11, 12, 14, 16])]},
      # 10 khung hạ thấp, 14 khung múa xoay, xoay lên giương cung, buông tên (hướng lên: lúc quay mặt ra thì mượn khung chính diện cho đúng mặt)
      'kn2_lien_chau': {'west': [('a', 3, [0, 2, 3, 4, 5, 6, 7, 8]), ('b', 1, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]), ('c', 2, [1, 2, 3, 4, 5, 7, 9]), ('d', 2, [5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16])],
                        'south': [('a', 1, [0, 4, 5, 6, 7, 8, 9, 10]), ('b', 1, [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]), ('c', 3, [7, 8, 9, 11]), ('d', 2, [1, 2, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16])],
                        'north': [('a', 1, [0, 2, 3, 4, 5, 6, 7, 8]), ('b', 1, [1, 2, 3, 4]), ('b', 1, [12, 11], 'south'), ('b', 1, [7, 8, 9, 10, 11, 12, 13, 14]), ('c', 1, [1, 2, 3, 4, 5, 8, 9]), ('d', 2, [4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 16])]},
      # 6 khung chúc cung, 14 khung bắn xuống đất rồi nâng cung kéo dây trống, buông dây (khung 20), giữ dáng, về thế
      'kn3_quyen_diep': {'west': [('a', 1, [0, 1, 2, 3, 4, 6]), ('b', 1, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 15]), ('c', 11, [3, 4, 5, 6, 7, 8, 9, 11, 12, 13, 14, 16])],
                         'south': [('a', 2, [0, 1, 2, 3, 4, 6]), ('b', 1, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 15]), ('c', 12, [2, 3, 4, 5, 6, 7, 8, 9, 10, 16])],
                         'north': [('a', 3, [0, 1, 3, 4, 5, 7]), ('b', 3, [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 16]), ('c', 2, [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 14, 16])]},
      # 8 khung nhảy lên ngồi, 3 lượt bắn × 6 khung, buông mũi cuối ngả người 8 khung, đáp xuống 6 khung
      'kn4_dang_hoa': {'west': [('a', 2, [0, 2, 3, 4, 5, 6, 7, 8])] + [('b', 2, [1, 3, 5, 7, 8, 12])] * 3 + [('c', 2, [2, 3, 4, 5, 6, 7, 8, 10]), ('d', 1, [4, 6, 7, 8, 10, 12])],
                       'south': [('a', 2, [0, 2, 3, 4, 5, 6, 7, 8])] + [('b', 13, [1, 2, 3, 5]), ('b', 12, [10, 12])] * 3 + [('c', 2, [4, 5, 6, 7, 8, 9, 10, 11]), ('d', 2, [0, 1, 2, 5, 6, 12])],
                       'north': [('a', 1, [0, 2, 3, 4, 5, 6, 7, 8])] + [('b', 1, [3, 5, 7, 9, 11, 12])] * 3 + [('c', 2, [1, 2, 3, 4, 5, 6, 8, 10]), ('d', 1, [4, 5, 6, 8, 9, 12])]},
      'kn5_van_diep': {'west': [('a', 2, [0, 1, 2, 3, 4, 5, 6, 8, 10, 12]), ('b', 12, [1, 2, 3, 5, 6, 7, 8, 10, 12]), ('c', 12, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 16]), ('d', 11, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 16])],
                       'south': [('a', 1, [0, 1, 2, 4, 6, 8, 10, 12]), ('b', 13, [1, 4, 5, 6, 7, 8, 9, 10, 11]), ('c', 14, [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 16]), ('d', 11, list(range(1, 15))), ('a', 1, [0])],
                       'north': [('a', 2, [0, 2, 3, 4, 5, 6, 7, 8, 10, 12]), ('b', 12, [0, 6, 7, 8, 9, 10, 12]), ('c', 2, [2, 3, 4, 5, 6, 7, 8, 9, 14, 15, 16]), ('d', 1, [0, 1]), ('d', 2, [4, 5, 6, 7, 8, 9, 10, 11, 12, 14, 15, 16])]}}


_S = 'Only her body, clothes and bow exist in the picture: no drawn arcs, no light, no smoke, no leaves, empty background. '
for _h in ('west', 'south', 'north'):
    RIENG[('kn5_van_diep', 'b', _h)] = [
        _S + 'She takes one arrow from the quiver on her back, lays it on the string, then raises the bow smoothly from chest height toward the sky while drawing the string back; head follows upward. The arrow always stays on the bow, nothing is shot.',
        _S + 'Slow rising movement: eyes open, hand to the quiver, one arrow on the string, the bow lifts diagonally to the sky, full draw. The arrow always stays on the bow, nothing is shot. The head keeps its direction, she does not turn around.']
    RIENG[('kn5_van_diep', 'c', _h)] = [
        _S + 'At once the string snaps straight and the arrow is gone. She stays a moment with the empty bow raised, looking up; then the bow arm sinks slowly to her left side, the right arm glides forward, palm up, ponytail flowing.',
        _S + 'The arrow is gone in the very first frame, string straight. She looks after it, then lowers the bow in one soft arc to her hip and holds out the open right hand; hair and skirt sway.']
    RIENG[('kn5_van_diep', 'd', _h)] = [
        _S + 'Her stretched right arm moves slowly and stays long: it rises to head height, the wrist turns, then it sweeps down and outward and stays stretched out at shoulder height, open hand; ponytail and skirt blow in strong wind for a while; at the very end the bow comes up and an arrow is drawn.',
        _S + 'The right arm stays stretched out the whole time, only lifting a little and sinking a little like leading music, palm turning down; ponytail and leaf skirt stream in the wind; at the very end she raises the bow, takes an arrow and draws.',
        _S + 'She waves the outstretched right hand once, slowly, from one side to the other, always at arm length, then holds it out; hair streaming; only in the last frames the bow is raised and an arrow drawn.']

# hướng xuống: kéo dây trống (tên cắt ngang mắt), tên do lá tụ lại - vẽ riêng
RIENG[('kn5_van_diep', 'b', 'south')] = [
    _S + 'No arrow anywhere. She opens her eyes, steps aside into a wide stance, sweeps the bow up to the sky at the right side of the picture and slowly draws the empty string back with two fingers, chin lifting. Her face looks at the viewer and is never covered by bow, hand or hair.',
    _S + 'No arrow anywhere. Hands part, eyes open, the bow rises high to the right side in one smooth arc, the right hand pulls the empty string back beside her chin, chest opens. The whole face stays clear in every frame.']
RIENG[('kn5_van_diep', 'c', 'south')] = [
    _S + 'No arrow anywhere. The empty string is let go and snaps straight, she holds the bow up a moment; then the bow arm sinks softly down to the side, the right hand comes forward, palm up, hair swaying behind her. Face toward the viewer, always clear.',
    _S + 'No arrow anywhere. The string is straight in the first frame. She looks up after the shot, then lowers the bow in one soft arc to her hip and holds out the open right hand to the side. The whole face stays clear in every frame.']

def o_lon(dang, h):
    dang = THE.get((dang, h), dang)
    p = f'{G}khoa/c_{dang}_{h}.png'; os.makedirs(os.path.dirname(p), exist_ok=True)
    a = Image.open(f'{G}dang/{dang}/{h}.png').convert('RGBA'); t = Image.new('RGBA', (O, O)); t.paste(a, (DX, DY), a); t.save(p); return p


def mot(don, doan, h, ban):
    dau, cuoi, n, mo = DOAN[(don, doan)]; mo = RIENG.get((don, doan, h), mo) if ban > 10 else mo; ra = f'{G}{don}/doan/{doan}/{h}_{ban}'
    if os.path.exists(f'{ra}/{n:02d}.png'): return
    q = dict(description=f'{mo[ban % len(mo)]} {MAT[h]} {SACH}'[:1000], frame_count=n, first_frame_url=ai.tai_len(o_lon(dau, h)), last_frame_url=ai.tai_len(o_lon(cuoi, h)),
             direction=h, view='low top-down', subject_description=cn.NGUOI['moc_cung_nu'], initial_pose='aiming at full draw', seed=200 + 7 * ban)
    for _ in range(40):
        t = ai.mcp('animate_image_pixminimax', q); m = re.search(r'job_id"?\W+([0-9a-f-]{36})', t)
        if m: break
        if 'validation' in t: raise SystemExit(t[:500])
        time.sleep(20)
    os.makedirs(ra, exist_ok=True); ai.cho_xong(m.group(1), ra + '/{:02d}.png', n + 1); print(ra, flush=True)


def bang(don, doan, ra, K=2):
    d = f'{G}{don}/doan/{doan}'; ds = sorted(os.listdir(d)); n = DOAN[(don, doan)][2] + 1; W = Image.new('RGB', (n * 140 * K, len(ds) * 130 * K), (95, 110, 120))
    for j, x in enumerate(ds):
        for i in range(n):
            a = Image.open(f'{d}/{x}/{i:02d}.png').convert('RGBA').crop((18, 24, 158, 154)); a = a.resize((a.width * K, a.height * K), 0); W.paste(a, (i * 140 * K, j * 130 * K), a)
    W.save(ra); print(ra, ds)


def lam(don):
    """BO[don][h] = [(đoạn, bản, [khung])] -> lan30, chỉ giữ khối người + cung."""
    for h, ds in BO[don].items():
        d = f'{G}{don}/lan30/{"east" if h == "west" else h}'; os.makedirs(d, exist_ok=True); [os.remove(f'{d}/{f}') for f in os.listdir(d)]; i = 0
        for doan, ban, ks, *g in ds:
            for k in ks:
                a = cn.khoi_lon(Image.open(f'{G}{don}/doan/{doan}/{(g or [h])[0]}_{ban}/{k:02d}.png').convert('RGBA')); (ImageOps.mirror(a) if h == 'west' else a).save(f'{d}/{i:02d}.png'); i += 1
        print(don, h, i)


if __name__ == '__main__':
    if sys.argv[1] != 'gen': lam(sys.argv[1]); sys.exit()
    don, ds = sys.argv[2], sys.argv[3].split(','); hs = sys.argv[4].split(',') if len(sys.argv) > 4 else ['west', 'south', 'north']; bs = [int(x) for x in sys.argv[5].split(',')] if len(sys.argv) > 5 else [1, 2, 3]
    with ThreadPoolExecutor(9) as ex: list(ex.map(lambda a: mot(don, *a), [(d, h, b) for d in ds for h in hs for b in bs]))
