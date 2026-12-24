"""5 chiêu (phím 1-5) của Thủy quạt nữ Lam Tuyền: tạo dáng, gen chuyển động, chọn khung. Dùng lại máy của quạt nam (tools/chieu_quat_nam.py), chỉ đổi nhân vật, dáng, lời.
Quạt = CẬN CHIẾN. Cô mềm, điềm tĩnh, mượn sức địch rồi trả lại (học từ xoáy nước). Truyện: docs/truyen_nhan_vat/vung_thuy.md. Không lặp gió sợi / con thuyền của Tạ Lãng.
   python tools/chieu_quat_nu.py dang chamN,luotN [ảnh xem]   |   gen kn1_soi_bong a,b [hướng] [bản]   |   bang kn1_soi_bong a <ảnh>   |   kn1_soi_bong
1. Soi Bóng Nước (kn1_soi_bong, user chọn phác B 20/12): chạm quạt xuống đất, mặt nước như gương trải ra; cô lướt trên gương, bóng cô dưới nước cùng ra đòn (bóng = chính hình cô lật ngược lúc dựng); hất quạt, cả bầy bật khỏi mặt nước.
2. Vũ Y Nước (kn2_vu_y, user chọn 20/12, chiêu BUFF ~10 giây: nhanh hơn, mạnh hơn, quạt kèm lưỡi nước đánh xa hơn): dang tay nhón chân, nước xoắn lên quanh người, dệt thành vũ y có dải lụa nước và vương miện; lướt là là, vung quạt ra lưỡi nước.
   Dáng tên có chữ Y ở cuối là dáng ĐANG MẶC VŨ Y (tạo từ vuY nên áo giống nhau)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chieu_quat_nam as q
from concurrent.futures import ThreadPoolExecutor
m = q.m; q.VK = 'one complete round cream silk fan painted with blue waves, thin brown rim, short handle with a teal tassel'

m.G = 'gen_ai/don_moi/thuy_quat/'; m.GOC = open(m.G + 'cam_id.txt').read().strip()[:36]
m.GIU = (' Same young woman, same face, long dark navy hair with a small bun, light blue flower and teal tassel hair ornaments, same white and blue layered hanfu dress with wide white sleeves and teal sash. '
         'The fan is the same one ROUND cream silk fan painted with blue waves, thin brown rim, short brown handle with a teal tassel, same size as before. Only one fan, nothing on her back. Empty background, no effects, no water.')
m.DANG = {
    'chamN': 'Graceful low bow: she sinks down on one knee, the fan arm reaching forward and down so the edge of the round fan just touches the ground in front of her, head slightly bowed, the other arm stretched back with its long sleeve hanging, calm gentle face uncovered.',
    'luotN': 'Gliding like an ice skater: upper body leaning far forward, weight on one deeply bent leg, the other leg stretched long behind just above the ground, the fan arm stretched far forward and low with the round fan skimming at knee height as if slapping something, other arm and sleeve trailing behind, hair streaming back, calm face uncovered.',
    'luot2N': 'Gliding low like an ice skater: compact pose, upper body leaning forward, weight on one deeply bent leg, the other leg stretched behind just above the ground, the fan arm bent and held low close in front of her shin, the round fan upright on its edge near her front knee as if slapping something low, the whole fan visible, other arm and sleeve trailing behind, hair streaming back, calm face uncovered.',
    'vongN': 'End of a soft skating turn: she stands tall on the tip of one foot, the other leg lifted behind her, the fan arm stretched straight out forward at chest height with the round fan upright as if it just slapped something, the other arm stretched out behind like a bird wing, dress hem, sleeves and long hair swirling around her, calm light smile, face uncovered.',
    'hatN': 'End of a big upward scoop: she rises high on tiptoe with feet close together, back gently arched, the fan arm raised straight up high above her head holding the round fan, the other arm stretched low behind her with an open hand, chin lifted, sleeves, dress hem and long hair blown upward, serene face uncovered.',
}
# bộ vũ y nước (chiêu 2)
GIU_Y = (' Same young woman, same face, same long dark navy hair with small bun and blue flower ornament, same body size. Same ONE round cream silk fan painted with blue waves, same size. '
         'Her outfit stays the same heavenly robe of glowing azure water with the long translucent water scarves behind her shoulders and the small water crown. Empty background, no other effects, nothing drawn on the ground.')
DANG_Y = {
    'vuY': 'Her hanfu turns into a celestial robe woven of clear glowing azure water with white-cyan edges, long layered flowing skirt; one long translucent water scarf floats in a big soft loop behind her shoulders and both ends trail down beside her; a small delicate crown of thin water spikes on her hair. She hovers just above the ground, toes pointing down, the fan arm bent with the round fan upright beside her chest, calm solemn face uncovered.',
    'luotY': 'Gliding fast through the air just above the ground like a flying celestial maiden: body leaning far forward, both legs together trailing behind with pointed toes, the fan arm stretched forward, other arm swept back, skirt and water scarves streaming long behind her, calm determined face uncovered.',
    'chemY': 'End of a powerful elegant fan slash: one foot forward, front knee bent, body turned into the strike, the fan arm stretched out far in front of her at chest height with the round fan, other arm thrown back, skirt and water scarves whipping around from the swing, serious face uncovered.',
    'chem2Y': 'End of a powerful backhand fan slash upward: body twisted, rising on the front foot, the fan arm raised high and outward in front of her above head height with the round fan, other arm low behind, skirt and water scarves swirling upward with the swing, serious face uncovered.',
}
m.DANG['dangN'] = 'Rising on tiptoe, eyes gently closed, face lifted a little, both arms opening wide and upward like a dancer greeting the sky, the fan in one hand held out to the side, sleeves falling back, hair and dress hem beginning to float up, solemn and majestic.'

# Bộ Bộ Sinh Liên (chiêu 3): bước đi trên không, sen nở đỡ từng bước (sen vẽ riêng ở tools/vfx_sinh_lien.py)
m.DANG.update({
    'buocS': 'Walking calmly through the air like a celestial maiden going up invisible steps: body upright, one leg straight with pointed toes as if standing on something tiny, the other knee lifted high for the next step, the fan held upright close before her chest, other arm trailing low behind with its long sleeve floating, eyes lowered, serene noble face uncovered.',
    'xoayS': 'Peak of an elegant dance turn: she stands on the tip of one foot, the other leg bent behind, the fan arm stretched far out in front of her at chest height with the round fan upright as if it just slapped something, the other arm raised in a soft curve behind, dress hem opened wide like a flower, sleeves and long hair swirling around her, calm stern face uncovered.',
    'phayS': 'Finishing gesture of a goddess: she stands tall on tiptoe with feet together, chest open, chin lifted, eyes closed, the fan arm just flicked elegantly downward and outward to her side with the round fan low beside her hip, other hand raised in front of her chest with two fingers pointing up, hair, sleeves and dress hem billowing strongly, solemn and majestic, face uncovered.'})

m.TU['dangW'] = 'dangN'      # dangN + nước quấn quanh người: để AI vẽ nước đúng chỗ trước / sau người
m.DANG['dangW'] = 'Exactly the same pose, but now two slender ribbons of glowing translucent azure water with bright white-cyan edges spiral up from the ground around her whole body, passing in front of her and behind her, from her feet up to her shoulders. Face uncovered.'


def dang_w():
    cu, m.GIU = m.GIU, m.GIU.split('Empty background')[0] + 'Empty background, nothing else.'; m.dang('dangW'); m.GIU = cu


# Ngân Hà Vũ (chiêu 4): dải Ngân Hà tuôn từ mép quạt do AI vẽ ngay trong khung người (đúng chỗ trước / sau người); dáng tên có G ở cuối
DAI = ('one long wide silky ribbon of the Milky Way: deep indigo and azure starry night water with bright cyan edges, full of tiny white and pale gold stars')
GIU_G = (' Same young woman, same face, same long dark navy hair with small bun and blue flower ornament, same white and blue layered hanfu dress with teal sash, same body size. Same ONE round cream silk fan painted with blue waves, same size. '
         'The starry ribbon is one unbroken piece flowing out of the edge of the fan. The whole ribbon stays inside the picture. Empty background, nothing drawn on the ground.')
DANG_G = {
    'dangG': f'She stands tall on tiptoe and raises the round fan high above her head; from the edge of the fan pours {DAI}, falling in one big soft curve behind her back and around her waist to the front. Serene face uncovered.',
    'quetG': f'Low gliding dance step: front knee bent, the fan arm stretched far out in front of her at waist height after a wide sweep; the Milky Way ribbon streams from the fan back around her in one long S curve and trails far out behind her. Calm face uncovered.',
    'quet2G': 'Compact low dance step: front knee bent, body leaning forward, the fan arm bent close to her body, the whole round fan right in front of her waist, completely visible, not far from her; the starry Milky Way ribbon streams from the fan around her and trails behind her in one S curve. Calm face uncovered.',
    'xoayG': f'Peak of a ribbon dance turn: she stands on the tip of one foot, the other leg bent behind, the fan raised high to the side; the Milky Way ribbon winds around her whole body in two large loops, passing in front of her and behind her, down to her feet. Serene face uncovered.'}
m.DANG['ruG'] = ('Gently fanning a sleeping child: she stands quietly with slightly bent knees and head softly tilted down, eyes closed, tender calm face uncovered, the round fan held low in front of her at waist height, lying almost flat and tilted as if softly fanning someone lying on the ground, the other hand holding back her long sleeve.')

# Song Ngư Thái Cực (chiêu 5): cô đánh theo thế thái cực quyền: đón đòn - trả đòn - xoay - ôm cầu - ấn xuống; hai cá vẽ riêng (tools/vfx_song_ngu.py); dáng tên có C ở cuối
m.DANG.update({
    'dam3C': 'Striking forward, compact: she lunges toward where she is facing in a bow stance, front knee bent, back leg straight, the fan arm bent with the elbow near her waist, the whole round fan held upright close in front of her chest, not far from her body, completely visible; the empty hand is stretched out behind her back, sleeves, hair and dress hem blown backward, calm strong face uncovered.',
    'omD': 'Standing upright in a calm wide stance, both elbows bent, arms softly rounded and raised at the sides of her shoulders, the round fan held upright close beside her right shoulder, touching her hair, the whole fan visible and not far from her body, the other hand open with the palm up beside her left shoulder, hair and ribbons floating upward, solemn and majestic.',
    'anD': 'Sunk low in a wide deep stance with both knees strongly bent, both arms pressed straight down close to her sides, the round fan held flat close beside her right hip, touching her dress, the whole fan visible and not far from her body, the other palm facing the ground beside her left hip, sleeves, ribbons and hair thrown upward by the force.',
    'dam2C': 'Striking forward: she lunges toward where she is facing in a deep long bow stance, front knee bent, back leg straight, and thrusts the round fan straight ahead in front of her chest with the arm half stretched, the whole round fan between her and the enemy ahead, completely visible; the empty hand is stretched out behind her back, sleeves, hair and dress hem blown backward, calm strong face uncovered.',
    'omB': 'Standing upright in a calm wide stance, both arms opened wide to the left and right at shoulder height like a bird spreading its wings, elbows softly bent, the round fan held out far to her side so that the whole fan is visible beside her body, the other hand open with the palm up, long sleeves hanging down, hair and ribbons floating upward, solemn and majestic.',
    'anB': 'Sunk low in a wide deep stance with both knees strongly bent, both arms pressed down and out to the left and right at hip height, the round fan held flat far out at her side, completely visible beside her body, the other palm facing the ground, sleeves, ribbons and hair thrown upward by the force.',
    'donC': 'Tai chi deflecting posture: weight sunk on the bent back leg, body leaning softly backward and turned a little, the fan arm rounded in front of her chest with the whole round fan upright beside her shoulder as if guiding a blow past her, the other hand open in front of her waist with the palm up, long sleeves hanging in soft curves, calm eyes, face uncovered.',
    'damC': 'Tai chi push finishing posture: deep long bow stance, front knee bent, back leg straight, the fan arm pushed forward at chest height with a slightly bent elbow, the whole round fan upright and completely visible close in front of her, the other arm stretched back behind her with an open hand, sleeves, hair and dress hem blown backward, calm strong face uncovered.',
    'omC': 'Tai chi "holding the ball" posture: standing upright in a calm wide stance with softly bent knees, both arms rounded in front of her as if holding a large invisible sphere, upper hand holding the round fan flat at chest height, lower hand with the palm up at waist height, eyes closed, long hair, ribbons and sleeves floating upward, solemn and majestic, face uncovered.',
    'anC': 'Tai chi "pressing down" posture: sunk low in a wide deep horse stance with both knees strongly bent, both arms pressed straight down in front of her at knee height, the round fan flat in one hand, the other palm facing the ground, sleeves and hair thrown upward by the force, eyes open, stern calm face uncovered.'})


def dang_g(ds):
    cu, m.GIU = m.GIU, GIU_G; m.DANG.update(DANG_G); m.TU.update({'quetG': 'dangG', 'quet2G': 'dangG', 'xoayG': 'dangG'})
    if 'dangG' in ds: m.dang('dangG')
    with ThreadPoolExecutor(6) as ex: list(ex.map(m.dang, [x for x in ds if x != 'dangG']))
    m.GIU = cu


def dang_y(ds):      # vuY làm từ dáng gốc, các dáng Y khác làm từ vuY
    cu, m.GIU = m.GIU, GIU_Y; m.DANG.update(DANG_Y); m.TU.update({k: 'vuY' for k in DANG_Y if k != 'vuY'})
    if 'vuY' in ds:
        m.GIU = cu.split('same white and blue layered')[0] + 'the same ONE round cream silk fan painted with blue waves with thin brown rim, same size as before. Empty background, no other effects, nothing drawn on the ground.'; m.dang('vuY'); m.GIU = GIU_Y
    with ThreadPoolExecutor(6) as ex: list(ex.map(m.dang, [x for x in ds if x != 'vuY']))
    m.GIU = cu


m.THE = {('omC', 'north'): 'omD', ('anC', 'north'): 'anD', ('luotN', 'east'): 'luot2N', ('quetG', 'east'): 'quet2G', ('ruG', 'north'): 'ruB'}      # luotN ngang: quạt bị cắt ở mép ảnh
m.MAT = {'east': 'Her face stays in side profile looking to the right.', 'south': 'She faces the viewer, her face is never covered by the fan.', 'north': 'Seen from behind, her face is not visible.'}
m.NGUOI = 'a chibi young woman with long dark navy hair, blue flower hair ornament, white and blue hanfu dress, with one round cream silk fan painted with blue waves'
m.SACH = 'There is exactly one round fan, always the same size and colors. Only her body, clothes and the fan exist: no drawn arcs, no trail, no light, no water, empty background.'
_S = 'Clean character sprite only, plain empty background, nothing drawn in the air. '; _N = 'She stays at the same spot in the picture, no ground is drawn. '
_H = {'east': '', 'south': ' She ends facing the viewer.', 'north': ' Seen from behind, she ends with her back to the viewer.'}
m.DOAN = {}; m.RIENG = {}


def them(don, D):      # D[đoạn] = (dáng đầu, dáng cuối, số khung, nhịp, [lời bản 12, lời bản 11])
    for k, (a, b, n, nhip, ds) in D.items():
        m.DOAN[(don, k)] = (a, b, n, [])
        for h in ('east', 'south', 'north'): m.RIENG[(don, k, h)] = [_S + nhip + ': ' + _N + x + _H[h] for x in ds]


them('kn1_soi_bong', {
    'a': ('the', 'chamN', 12, 'Slow soft dance movement, no motion lines', [
        'she lowers the fan in a soft curve, sinks down onto one knee and gently touches the fan edge to the ground in front of her, sleeves settling.',
        'she bows down gracefully like a dancer, one knee bends to the ground while the fan arm glides down until the round fan touches the ground.']),
    'b': ('chamN', 'luotN', 12, 'One smooth quick glide, no motion lines', [
        'she pushes off from her knee and slides forward low like an ice skater, the fan arm sweeping forward in a low slap, hair and sleeves streaming back.',
        'from the kneeling bow she glides up into a long low skating pose, the round fan swings from the ground forward with a soft strong slap.']),
    'c': ('luotN', 'vongN', 12, 'One smooth full skating turn, no motion lines', [
        'she spins once all the way around on the gliding foot while rising up, dress and sleeves opening like a flower, and slaps the round fan forward at chest height at the end of the turn.',
        'she rises from the low glide with one soft full pirouette, the fan arm leads the turn and ends stretched forward with a slap, hair swirling around her.']),
    'd': ('vongN', 'hatN', 12, 'Soft dip, then one strong upward scoop, no motion lines', [
        'she bends her knees, the fan dips low near the ground in front of her, then she scoops it up strongly until it is high above her head and she stands on tiptoe, sleeves flying up.',
        'the fan arm sinks down in a half circle and then swings up high over her head, her whole body stretching upward onto her toes.']),
    'e': ('hatN', 'hatN', 8, 'Very slow, no motion lines', [
        'she stays still with the fan held high, only hair, sleeves, tassels and dress hem slowly float and settle.', 'the pose stays exactly the same like a statue, only hair and cloth tips sway softly.']),
    'f': ('hatN', 'the', 12, 'Slow relaxed movement, no motion lines', [
        'she lowers the round fan in a soft curve, comes down from her toes and returns to her calm stance with the fan upright in front of her.', 'the fan floats down in front of her, she settles softly into her quiet ready stance.'])})
_Y = 'She wears the same glowing water robe with long water scarves and small water crown in every frame. '
them('kn2_vu_y', {
    'a': ('the', 'dangW', 12, 'Slow solemn dance movement', [
        'she closes her eyes and opens both arms wide and upward while rising on tiptoe; two slender ribbons of glowing azure water rise from the ground and spiral up around her body.',
        'she lifts the fan out to the side, eyes closing, rising on tiptoe, and streams of clear glowing water wind around her from her feet up to her shoulders.']),
    'b': ('dangW', 'vuY', 12, 'Magical transformation', [
        'the spiralling water ribbons tighten around her and weave themselves into a glowing azure water robe with long scarves, a small water crown forms on her hair, she opens her eyes and brings the fan beside her chest.',
        'the water wraps her dress and turns it into a flowing robe of glowing water from bottom to top, then scarves unfurl behind her shoulders and a water crown appears, she calmly opens her eyes.']),
    'c': ('vuY', 'vuY', 8, 'Very gentle hovering', [_Y + 'she hovers, rising and sinking one pixel, scarves, hair and skirt waving slowly.', _Y + 'she floats calmly, only the water scarves and skirt hem flow softly.']),
    'd': ('vuY', 'luotY', 8, 'Smooth quick start', [_Y + 'she leans forward and takes off into a fast low flying glide, scarves streaming back.', _Y + 'her body tips forward softly, legs trail behind, she begins to fly low over the ground.']),
    'e': ('luotY', 'luotY', 8, 'Steady fast gliding', [_Y + 'she keeps the same flying pose, only scarves, skirt and hair wave behind her in the wind.', _Y + 'same gliding pose, cloth and hair ripple backwards.']),
    'f': ('luotY', 'chemY', 12, 'One strong fast slash, no motion lines', [_Y + 'from the glide she lands lightly on one foot, swings the fan from behind her shoulder and slashes it powerfully forward, scarves whipping around.', _Y + 'she draws the fan back over her shoulder and cuts forward with her whole body, skirt and scarves swinging.']),
    'g': ('chemY', 'chem2Y', 12, 'One strong fast backhand slash, no motion lines', [_Y + 'she turns her wrist, the fan dips low and slashes upward in a wide backhand, body rising, scarves swirling up.', _Y + 'she spins half a turn and slashes the fan diagonally upward in front of her, robe swirling.']),
    'h': ('chem2Y', 'vuY', 8, 'Slow relaxed movement, no motion lines', [_Y + 'the fan comes down in a soft curve to her chest and she returns to calm hovering.', _Y + 'she lowers her arm gently and floats upright again.'])})
them('kn3_sinh_lien', {
    'a': ('the', 'buocS', 12, 'Slow graceful start, no motion lines', [
        'she raises the fan before her chest, lowers her eyes and steps lightly up into the air, one knee lifting, sleeves and dress hem beginning to float.',
        'she rises softly from the ground onto the tip of one foot while the other knee lifts, the fan coming up to her chest.']),
    'b': ('buocS', 'buocS', 12, 'Calm floating walk, two clear steps, no motion lines', [
        'she walks on air: the lifted foot steps down, the other knee lifts, then they change again and she is back in the first pose; her legs clearly alternate, sleeves and hair trailing softly.',
        'a serene walk of two slow elegant steps, knees lifting high in turn, pointed toes, upper body still, the fan stays before her chest.']),
    'c': ('buocS', 'xoayS', 12, 'One smooth full dance turn, no motion lines', [
        'she spins once all the way around on tiptoe, dress opening like a flower, the fan arm sweeping wide with the turn and slapping the round fan forward at chest height at the end.',
        'from the step she whirls around in one full pirouette, sleeves and hair flying in a circle, and ends with the fan arm stretched forward in a firm slap.']),
    'd': ('xoayS', 'buocS', 8, 'Smooth soft movement, no motion lines', [
        'she draws the fan back to her chest and steps forward, lifting the other knee, hair and dress settling.', 'the fan arm folds in softly, she takes one light floating step.']),
    'f': ('buocS', 'phayS', 12, 'Slow breath, then one quick elegant flick, no motion lines', [
        'she brings her feet together and rises tall, raises the fan beside her face, closes her eyes, then flicks the fan down and out to her side, hair and sleeves billowing.',
        'she stops, stands tall on tiptoe, the fan rises for a moment and then sweeps down to her side in one crisp movement while two fingers of her other hand point up.']),
    'g': ('phayS', 'phayS', 8, 'Very slow, no motion lines', ['she holds the pose like a statue, only hair, sleeves and dress hem float in the wind.', 'same pose exactly, only hair and cloth wave softly.']),
    'h': ('phayS', 'the', 12, 'Slow relaxed movement, no motion lines', ['she opens her eyes, comes down softly from her toes and brings the fan upright in front of her in her calm stance.', 'she sinks gently to the ground, the fan returns in front of her, sleeves settle.'])})
_G = 'The silky starry Milky Way ribbon stays one unbroken piece attached to the fan and follows its movement. '
them('kn4_ngan_ha', {
    'a': ('the', 'dangG', 12, 'Slow solemn dance movement', [
        'she raises the fan high above her head while rising on tiptoe, and a silky ribbon of starry indigo Milky Way water pours out of the edge of the fan and unrolls in a soft curve around her.',
        'the fan rises in a wide arc above her head; from its edge a long starry night ribbon unfurls and falls softly around her body.']),
    'b': ('dangG', 'quetG', 12, 'One smooth strong sweep, no motion lines', [_G + 'she steps forward, sinks into her front knee and sweeps the fan down and forward in a wide arc, the ribbon whipping around her and streaming behind.', _G + 'the raised fan swings down in front of her in one long stroke as she glides forward, the ribbon flying behind her.']),
    'c': ('quetG', 'xoayG', 12, 'One smooth full dance turn, no motion lines', [_G + 'she rises and spins once all the way around on tiptoe, dress opening like a flower, the fan sweeping around at shoulder height and ending high above her head, the ribbon circling her.', _G + 'she whirls around in one full pirouette, hair, sleeves and the ribbon flying in a circle around her, the fan ends raised high.']),
    'd': ('xoayG', 'quetG', 8, 'One smooth strong sweep, no motion lines', [_G + 'she lands on her front foot and sweeps the fan down and forward, the ribbon whipping around.', _G + 'the fan swings down in a long stroke, the ribbon follows behind her.']),
    'e': ('xoayG', 'ruG', 12, 'Slow soft movement, no motion lines', ['she lowers the fan slowly, the starry ribbon slides off the fan, sinks to the ground and melts away; she stands quietly, tilts her head and closes her eyes, the fan low in front of her.', 'the starry ribbon dissolves softly from its end to the fan while she brings the fan down to her waist and bows her head tenderly.']),
    'g': ('ruG', 'ruG', 12, 'Very slow and gentle, no motion lines', ['like fanning a sleeping child: the hand moves the round fan gently up and down two times in front of her waist, everything else is calm, sleeves and hair sway softly.', 'she softly waves the low fan down and up, down and up, head tilted, eyes closed.']),
    'h': ('ruG', 'the', 8, 'Slow relaxed movement, no motion lines', ['she opens her eyes, lifts her head and brings the fan upright in front of her in her calm stance.', 'she straightens softly and the fan returns in front of her.'])})
them('kn5_song_ngu', {
    'a': ('the', 'hatN', 12, 'Slow solemn dance movement, no motion lines', [
        'she opens both arms, turns the fan once in a wide circle at her side and raises it slowly high above her head while rising on tiptoe, sleeves and hair lifting.',
        'the fan sweeps down to her side and up in one big slow circle until it is high above her head, she rises on her toes and looks up.']),
    'b': ('hatN', 'donC', 12, 'Smooth soft tai chi movement, no motion lines', [
        'the fan floats down in a round curve in front of her, she sinks back onto her rear leg and guides something past her shoulder with the fan.',
        'she lowers the fan in a soft spiral, weight shifting backward, arms rounding in front of her chest.']),
    'c': ('donC', 'dam3C', 8, 'One smooth strong push, no motion lines', [
        'she shifts her weight forward, steps into a long bow stance and pushes the fan forward strongly, hair and sleeves thrown back.',
        'from the back leg she drives forward and the round fan slaps out in front of her at chest height.']),
    'd': ('dam3C', 'vongN', 12, 'One smooth full dance turn, no motion lines', [
        'she rises and spins once all the way around on tiptoe, dress opening like a flower, the fan arm sweeping wide with the turn and ending stretched forward.',
        'from the bow stance she whirls around in one full pirouette, hair and sleeves flying in a circle, the fan arm ends stretched out forward.']),
    'e': ('vongN', 'omC', 12, 'Slow flowing tai chi movement, no motion lines', [
        'she lowers her lifted foot, both arms draw a big circle and come together in front of her as if holding a sphere, her eyes close.',
        'the stretched arms float down and round in front of her chest, she settles into a calm wide stance, eyes closing.']),
    'f': ('omC', 'omC', 12, 'Slow circular tai chi movement, no motion lines', [
        'both hands slowly turn around the invisible sphere in front of her one full circle: the fan hand goes down while the other hand goes up, then back again, feet do not move, hair and ribbons float upward.',
        'her rounded arms slowly roll an invisible ball in front of her chest, one full turn, and return to the same pose, hair floating.']),
    'g': ('omC', 'anC', 8, 'A short breath in, then one strong press down, no motion lines', [
        'she lifts both hands a little, then sinks deep and presses both hands strongly down to knee height, sleeves and hair flying upward.',
        'she breathes in and rises slightly, then drops into a deep stance pressing the fan and the palm down.']),
    'h': ('anC', 'the', 8, 'Slow relaxed movement, no motion lines', [
        'she rises slowly from the deep stance and brings the fan upright in front of her in her calm stance.', 'she straightens softly, sleeves settle, the fan returns in front of her.'])})
_SAU = ' The camera sees only her back and the back of her hair the whole time: she never turns around, never turns sideways, her face is never visible. The belt stays teal, no red, no crown visible from behind.'
_TRUOC = ' She faces the viewer the whole time, her body never turns to the side.'
for _d, _h, _m in (('e', 'north', ['She hovers forward away from the viewer, body still, only the two scarf ends, hair tips and skirt hem wave softly.', 'Same pose, only scarf ends and skirt ripple softly in the wind.']),
                   ('e', 'south', ['She flies toward the viewer holding the same pose, only the two water scarves, skirt hem and hair tips wave softly.', 'Same pose, only scarves and skirt ripple softly in the wind.']),
                   ('d', 'south', ['She leans gently forward toward the viewer, lowers the fan arm and lifts her feet off the ground into a glide.', 'She sinks a little, then lifts off softly toward the viewer, the fan arm going down to her side.']),
                   ('f', 'north', ['She lifts the fan arm out to the right side, then swings it strongly forward, away from the viewer, stepping forward; hair and scarves swing.', 'Short strong chop of the fan arm from upper right down in front of her, knees bending, back of her hair swaying.']),
                   ('g', 'north', ['She lowers the fan arm to her right side, then sweeps it strongly up above her head, rising on her toes, scarves lifting.', 'The fan arm dips to the right and slashes upward high, back of her hair swaying.']),
                   ('h', 'north', ['She slowly lowers the fan from above her head down to her right shoulder.', 'The raised arm comes down softly, the fan returns beside her right shoulder.'])):
    m.RIENG[('kn2_vu_y', _d, _h)] = [_Y.replace(' and small water crown', '') + x + (_SAU if _h == 'north' else _TRUOC) for x in _m]
for _d in 'abdegh':
    m.RIENG[('kn4_ngan_ha', _d, 'north')] = [x + _SAU.split(' The belt')[0] for x in m.RIENG[('kn4_ngan_ha', _d, 'north')]]
m.RIENG[('kn4_ngan_ha', 'g', 'north')] = ['Very slow and gentle: turned to the side, she softly fans the air with the round fan in front of her, small movements down and up two times. She stays turned to the side with her head bowed and eyes closed the whole time, feet do not move, hair sways softly.'] * 2
m.RIENG[('kn4_ngan_ha', 'h', 'north')] = ['Slow relaxed movement: she lifts her head, turns calmly until her back faces the viewer and holds the fan upright in front of her.'] * 2
for _d in 'bcefgh':
    m.RIENG[('kn5_song_ngu', _d, 'north')] = [x + _SAU.split(' The belt')[0] for x in m.RIENG[('kn5_song_ngu', _d, 'north')]]
m.RIENG[('kn5_song_ngu', 'e', 'north')] = [x + _SAU.split(' The belt')[0] for x in (
    'Slow soft movement: her stretched fan arm bends and comes down softly beside her right shoulder, her feet settle into a calm stance. No spin, no turn.', 'She lowers her lifted foot and draws the fan close beside her right shoulder, hair settling. She does not spin.')]
m.RIENG[('kn5_song_ngu', 'f', 'north')] = [x + _SAU.split(' The belt')[0] for x in (
    'Very slow tai chi breathing: both bent arms rise a little and sink a little at her sides, the fan moves gently up and down beside her right shoulder, hair tips and ribbons float upward. No spin, no turn.', 'She stands with her back to the viewer, the fan beside her shoulder sways softly up and down once, her long hair and ribbons wave. Feet do not move.')]
SACH_Y = ' There is exactly one round fan, always the same size and colors. Only her body, robe, scarves, fan and the described water exist: no slash arcs, no motion trail, no ground, empty background.'
_G2 = [2, 4, 6, 8, 10, 12]; _9 = list(range(9))
m.BO = {}
# Soi Bóng Nước: a quỳ chạm quạt (0-9), b lướt thấp vỗ (10-19, trúng 13), c xoay trọn vòng vỗ (20-31, trúng east 25 / south 28 / north 27), b lướt vỗ nữa (32-38, trúng 34), d múc quạt hất lên (39-47, hất 42), giữ (48-53), f về thủ (54-59)
# vòng xoay hướng lên mượn khung xoay của hướng xuống (khung tự gen đổi áo trắng)
_T = [1, 2, 3, 4, 6, 12]
m.BO['kn1_soi_bong'] = {
    'east': [('a', 32, [0, 1, 2, 3, 4, 5, 6, 8, 10, 12]), ('b', 32, [2, 3, 4, 5, 6, 7, 8, 9, 10, 12]), ('c', 32, list(range(1, 13))), ('b', 32, [3, 4, 5, 6, 7, 8, 9]), ('d', 31, [1, 2, 2, 3, 4, 5, 6, 7, 8]), ('d', 31, [9, 10, 11, 12]), ('e', 11, [1, 2]), ('f', 11, _T)],
    'south': [('a', 12, [0, 1, 2, 3, 4, 5, 7, 9, 10, 12]), ('b', 31, [2, 3, 4, 5, 6, 7, 8, 9, 10, 12]), ('c', 31, list(range(1, 13))), ('b', 31, [3, 4, 5, 6, 7, 8, 9]), ('d', 31, [1, 2, 2, 3, 4, 5, 6, 7, 8]), ('d', 31, [9, 10, 11, 12]), ('e', 11, [1, 2]), ('f', 11, _T)],
    'north': [('a', 12, [0, 1, 2, 3, 4, 5, 7, 9, 10, 12]), ('b', 32, [0, 1, 1, 6, 7, 8, 9, 10, 11, 12]), ('c', 11, [0]), ('c', 31, [5, 6, 8, 1, 2, 3], 'south'), ('c', 11, [6, 7, 8, 10, 12]), ('b', 32, [1, 1, 6, 7, 8, 9, 10]), ('d', 31, [5, 5, 5, 6, 7, 8, 9, 10, 11]), ('d', 31, [12, 12, 12, 12]), ('e', 11, [1, 2]), ('f', 11, _T)]}


# Vũ Y Nước: a dang tay, nước xoắn lên (0-12), b dệt vũ y (13-24), c lơ lửng (25-28), d cất mình (29-35), e lướt (36-43), f chưởng 1 (44-53, phóng 48), g chưởng 2 (54-63, phóng 56), f lấy đà + chưởng lớn (64-75, phóng 68),
# h về (76-80), c lơ lửng (81-88), áo tan = b rồi a chạy ngược (89-97). c/d/e lặp được; trong game áo giữ ~10 giây.
_V = list(range(1, 13)); _8 = list(range(1, 9)); _7 = list(range(1, 8)); _N = [11, 9, 7, 5, 3, 1]
m.BO['kn2_vu_y'] = {
    'east': [('a', 12, list(range(13))), ('b', 12, _V), ('c', 11, _8[:4]), ('d', 12, _7), ('e', 11, _8), ('f', 32, _V[:10]), ('g', 32, _V[:10]), ('f', 32, [2, 3, 4, 4] + _V[4:]), ('h', 11, _8[3:]), ('c', 11, _8), ('b', 12, _N), ('a', 12, [2, 1, 0])],
    'south': [('a', 12, list(range(13))), ('b', 11, _V), ('c', 11, _8[:4]), ('d', 13, _7), ('e', 14, _8), ('f', 31, [1, 2, 4, 5, 6, 7, 8, 9, 11, 12]), ('g', 32, [2, 3, 4, 5, 6, 7, 8, 9, 10, 11]), ('f', 31, [3, 4, 5, 5, 6, 7, 8, 9, 11, 12, 12, 12]),
              ('h', 11, _8[3:]), ('c', 11, _8), ('b', 11, _N), ('a', 12, [2, 1, 0])],
    'north': [('a', 12, list(range(13))), ('b', 11, _7), ('b', 12, [11]), ('c', 11, [0, 1, 2, 3]), ('c', 11, _8[:4]), ('c', 12, _7), ('e', 14, _8), ('f', 34, [1, 1, 1, 1, 4, 6, 7, 8, 9, 10]), ('g', 33, _V[:10]), ('f', 34, [1, 1, 1, 1, 4, 6, 7, 8, 9, 10, 11, 12]),
              ('h', 14, _8[3:]), ('c', 11, _8), ('b', 12, [11]), ('b', 11, [7, 6, 5, 3, 1]), ('a', 12, [2, 1, 0])]}


# Bộ Bộ Sinh Liên: a bước lên không (0-8), b hai bước (9-20), c xoay vỗ (21-32, trúng 28), d + b bước (33-41), c xoay vỗ (42-53, trúng 49), d + b bước ra khỏi bầy (54-68), f đứng lại nâng quạt rồi phẩy (69-78, phẩy 75), g giữ dáng (79-86), h hạ xuống (87-94)
# vòng xoay hướng lên mượn khung xoay của hướng xuống (khung tự gen ra mặt trắng bệch, áo trắng)
_A3 = [1, 2, 3, 4, 5, 6, 8, 10, 12]; _XN = [('c', 12, [1, 2]), ('c', 12, [6, 7, 9, 1, 2, 3], 'south'), ('c', 12, [8, 9, 10, 12])]
m.BO['kn3_sinh_lien'] = {
    'east': [('a', 12, _A3), ('b', 12, _V), ('c', 12, _V), ('d', 11, [1, 2, 3]), ('b', 12, _V[:6]), ('c', 12, _V), ('d', 11, [1, 2, 3]), ('b', 12, _V), ('f', 11, [1, 3, 4, 5, 5, 5]), ('f', 31, [6, 7]), ('f', 11, [9, 12]), ('g', 12, _8), ('h', 12, [1, 2, 3, 4, 5, 7, 9, 12])],
    'south': [('a', 11, [0, 4, 5, 6, 7, 8, 9, 10, 12]), ('b', 11, _V), ('c', 12, _V), ('d', 11, [1, 2, 3]), ('b', 11, _V[:6]), ('c', 12, _V), ('d', 11, [1, 2, 3]), ('b', 11, _V), ('f', 11, [1, 2, 4, 5, 6, 7]), ('f', 31, [10, 11]), ('f', 11, [12, 12]), ('g', 12, _8), ('h', 11, [1, 2, 3, 4, 5, 7, 9, 12])],
    'north': [('a', 11, _A3), ('b', 12, _V), *_XN, ('d', 11, [1, 2, 3]), ('b', 12, _V[:6]), *_XN, ('d', 11, [1, 2, 3]), ('b', 12, _V), ('f', 11, [1, 3, 4, 5, 6, 7]), ('f', 31, [9, 10]), ('f', 11, [11, 12]), ('g', 12, _8), ('h', 11, [1, 2, 3, 4, 5, 6, 8, 10])]}


# Ngân Hà Vũ: a dải sao tuôn ra (0-11), b quét 1 (12-21, trúng 17), c xoay (22-33, trúng 28), d quét (34-41, trúng 37), c xoay (42-52, trúng 48), e hạ quạt, dải sao tan (53-64), g phe phẩy ru 4 nhịp (65-88), h về thủ (89-96)
# vòng xoay hướng lên mượn khung của hướng xuống; đoạn g hướng lên cô nghiêng người cho thấy quạt (dáng ruB)
_A4 = [0, 1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12]; _R4 = [2, 4, 6, 8, 10, 12] * 4
m.BO['kn4_ngan_ha'] = {
    'east': [('a', 11, _A4), ('b', 12, [1, 2, 3, 4, 5, 6, 7, 8, 10, 12]), ('c', 11, _V), ('b', 12, [2, 3, 4, 5, 6, 7, 8, 10]), ('c', 11, _V[:11]), ('e', 12, [2, 3, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]), ('g', 13, _R4), ('h', 14, [1, 2, 3, 3, 5, 6, 7, 8])],
    'south': [('a', 11, [0, 1, 2, 3, 4, 5, 5, 9, 9, 10, 11, 12]), ('b', 12, [1, 2, 3, 4, 5, 6, 7, 8, 10, 12]), ('c', 11, _V), ('d', 12, _8), ('c', 11, _V[:11]), ('e', 12, [1, 1] + _V[2:]), ('g', 14, _R4), ('h', 14, _8)],
    'north': [('a', 11, [0, 1, 2, 3, 4, 5, 5, 9, 9, 10, 11, 12]), ('b', 12, [1]), ('c', 11, [5, 6], 'south'), ('b', 12, [4, 5, 6, 7, 8], 'south'), ('b', 12, [11, 12]), ('c', 11, [1]), ('c', 11, [5, 6, 8, 1, 2, 3, 4], 'south'), ('c', 11, [7, 9, 10, 12]),
              ('b', 12, [1]), ('c', 11, [5], 'south'), ('d', 12, [2, 3, 4, 5], 'south'), ('b', 12, [11, 12]), ('c', 11, [1]), ('c', 11, [5, 6, 8, 1, 2, 3, 4], 'south'), ('c', 11, [7, 9, 10]), ('e', 11, _V[:11] + [11]), ('g', 13, [1, 2, 3, 4, 5, 6] * 4), ('h', 14, [0, 0, 3, 4, 5, 6, 7, 8])]}


# Song Ngư Thái Cực: a nâng quạt (0-11), b đón đòn (12-21, cá nuốt đòn 17), c đẩy quạt (22-29, trúng 26), d xoay trọn vòng (30-41), e ôm cầu (42-53), f lăn cầu (54-77), g ấn xuống (78-85, khép 81), giữ (86-91), h về thủ (92-99)
# bản 31 / 32 = đã nhờ PixelLab xóa vệt vung; vòng xoay hướng lên mượn khung của hướng xuống
m.BO['kn5_song_ngu'] = {
    'east': [('a', 32, [0, 1, 1, 3, 4, 5, 6, 7, 8, 9, 10, 12]), ('b', 31, [1, 2, 3, 4, 5, 7, 8, 9, 10, 12]), ('c', 32, [1, 2, 2, 3, 4, 5, 6, 8]), ('d', 12, _V), ('e', 11, _V), ('f', 11, _V * 2), ('g', 32, [1, 1, 4, 5, 6, 7, 7, 8]), ('g', 32, [8] * 6), ('h', 12, _8)],
    'south': [('a', 32, [0, 1, 1, 2, 3, 4, 5, 6, 7, 9, 10, 12]), ('b', 31, [1, 2, 3, 4, 5, 6, 7, 8, 10, 12]), ('c', 32, [1, 1, 2, 3, 4, 5, 7, 8]), ('d', 12, _V), ('e', 11, [2] + _V[1:]), ('f', 11, _V * 2), ('g', 12, [1, 1, 2]), ('g', 31, [6, 7, 7, 8, 8]), ('g', 31, [8] * 6), ('h', 12, _8)],
    'north': [('a', 32, [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12]), ('b', 32, [1, 2, 3, 4, 5, 6, 7, 8, 10, 12]), ('c', 31, [1, 2, 3, 4, 5, 6, 7, 8]), ('d', 12, [1]), ('d', 12, [4, 5, 6, 7, 8, 1, 2], 'south'), ('d', 12, [8, 9, 10, 12]),
              ('e', 14, _V), ('f', 13, _V * 2), ('g', 31, [1, 2, 2, 3, 4, 5, 6, 8]), ('g', 31, [8] * 6), ('h', 11, _8)]}


def bo_trang(a):
    """Bỏ vệt vung trắng AI tự vẽ quanh người: khối gần như trắng hẳn mà dài (tóc, áo, quạt đều là mảng nhỏ hoặc màu kem), rồi bỏ mảnh vụn; dải sao giữ nguyên."""
    import numpy as np; from PIL import Image; from scipy import ndimage
    x = np.array(a); c = x[..., :3].astype(int); o = np.ones((3, 3)); w = (x[..., 3] > 0) & (c.min(2) > 205) & (c[..., 0] - c[..., 2] < 8); l, n = ndimage.label(w, o)
    for i, (p, q_) in enumerate(ndimage.find_objects(l)):
        if np.hypot(p.stop - p.start, q_.stop - q_.start) > 30 and not (p.start > 84 and q_.start > 60 and q_.stop < 116): x[l == i + 1] = 0
    l, n = ndimage.label(x[..., 3] > 0, o); z = ndimage.sum(x[..., 3] > 0, l, range(1, n + 1))
    for i in range(1, n + 1):
        if z[i - 1] < 45: x[l == i] = 0
    return Image.fromarray(x)


def lam_ngan_ha(don='kn4_ngan_ha'):
    from PIL import Image
    for h, ds in m.BO[don].items():
        d = f'{m.G}{don}/lan30/{h}'; os.makedirs(d, exist_ok=True); [os.remove(f'{d}/{f}') for f in os.listdir(d)]; i = 0
        for doan, ban, ks, *g in ds:
            for k in ks: mau_quat(bo_trang(Image.open(f'{m.G}{don}/doan/{doan}/{(g or [h])[0]}_{ban}/{k:02d}.png').convert('RGBA'))).save(f'{d}/{i:02d}.png'); i += 1
        print(don, h, i)


SACH_G = ' There is exactly one round fan, always the same size and colors, and one unbroken starry ribbon flowing from it. Only her body, clothes, fan and the starry ribbon exist: no white slash arcs, no motion lines, no ground, empty background.'


def lam_vu_y(don='kn2_vu_y'):      # đoạn a, b giữ cả dòng nước quấn quanh người; đoạn khác chỉ giữ khối người. Thắt lưng AI tô đỏ khi nhìn từ sau -> đưa về màu xanh ngọc như gốc.
    import numpy as np; from PIL import Image; from scipy import ndimage
    for h, ds in m.BO[don].items():
        d = f'{m.G}{don}/lan30/{h}'; os.makedirs(d, exist_ok=True); [os.remove(f'{d}/{f}') for f in os.listdir(d)]; i = 0
        for doan, ban, ks in ds:
            for k in ks:
                a = Image.open(f'{m.G}{don}/doan/{doan}/{h}_{ban}/{k:02d}.png').convert('RGBA'); a = mau_quat(a) if doan in 'ab' else _khoi(a)
                if h == 'north':
                    x = np.array(a); c = x[..., :3].astype(int); v = (x[..., 3] > 0) & (c[..., 0] > 95) & (c[..., 0] - c[..., 1] > 70) & (c[..., 0] - c[..., 2] > 55); L = c[v] @ [.6, .3, .1]
                    x[v, :3] = np.clip(L[:, None] * [.45, 1.15, 1.1] + [0, 25, 25], 0, 255).astype(np.uint8); a = Image.fromarray(x)
                a.save(f'{d}/{i:02d}.png' if i < 100 else f'{d}/z{i}.png'); i += 1
        print(don, h, i)


def mau_quat(a):
    """Mặt quạt AI tô lúc hồng lúc xám: đưa về đúng màu kem. Mặt quạt = khối sáng lớn nằm gọn trong vành nâu."""
    import numpy as np; from scipy import ndimage; from PIL import Image
    x = np.array(a); c = x[..., :3].astype(int); l, n = ndimage.label((x[..., 3] > 0) & (c.min(2) > 160))
    for i in range(1, n + 1):
        k = l == i; r, g, b = c[k].T
        am = (r - b > 18) & (r - g >= 5); hong = (am & (r - g > 12)).sum(); xam = (am & (r < 235)).sum()
        if k.sum() < 130 or max(hong, xam) < 40: continue
        y, z = np.nonzero(k); v = am; x[y[v], z[v], :3] = np.clip(c[k][v].mean(1)[:, None] * [1.04, 1.015, .925] * (240 / np.median(c[k][v].mean(1))), 0, 255).astype(np.uint8)
    return Image.fromarray(x)


def _khoi(a, cu=q.khoi): return mau_quat(cu(a))


m.cn.khoi_lon = _khoi

if __name__ == '__main__':
    a = sys.argv
    if len(a) > 2 and a[2] == 'kn2_vu_y': m.SACH = SACH_Y; m.NGUOI += ', transforming into a celestial robe of glowing azure water'
    if len(a) > 3 and a[2] == 'kn4_ngan_ha' and not set(a[3].split(',')) & {'g', 'h'}: m.SACH = SACH_G; m.NGUOI += ', dancing with one long silky ribbon of starry indigo Milky Way water flowing from the edge of the fan'
    if a[1] == 'gen':
        don, ds = a[2], a[3].split(','); hs = a[4].split(',') if len(a) > 4 else ['east', 'south', 'north']; bs = [int(x) for x in a[5].split(',')] if len(a) > 5 else [11, 12]
        with ThreadPoolExecutor(14) as ex: list(ex.map(lambda v: m.mot(don, *v), [(d, h, b) for d in ds for h in hs for b in bs]))
    elif a[1] == 'bang': m.bang(a[2], a[3], a[4])
    elif a[1] == 'sach': q.sach(a[2], a[3:])
    elif a[1] == 'dang':
        ds = a[2].split(',')
        with ThreadPoolExecutor(6) as ex: list(ex.map(m.dang, [x for x in ds if x[-1] not in 'YW' and x not in DANG_G]))
        if 'dangW' in ds: dang_w()
        if any(x in DANG_G for x in ds): dang_g([x for x in ds if x in DANG_G])
        if any(x[-1] == 'Y' for x in ds): dang_y([x for x in ds if x[-1] == 'Y'])
        if len(a) > 3: m.xem_dang(ds, a[3])
    elif a[1] == 'kn2_vu_y': lam_vu_y()
    elif a[1] == 'kn4_ngan_ha': lam_ngan_ha()
    elif a[1].startswith('kn'): m.lam(a[1])
