"""5 chiêu (phím 1-5) của Mộc côn nam: tạo dáng, gen chuyển động, chọn khung. Chủ đề = gỗ già trong rừng: vân gỗ, tùng, trụ gỗ, bạch viên (rễ cây và cột sáng là của K, đừng dùng).
   python tools/chieu_con_nam.py dang quetA,quetB                         -> gen_ai/don_moi/moc_gay_nam/dang/<ten>/<huong>.png
   python tools/chieu_con_nam.py gen kn1_tao_dia a,b [east,south,north] [1,2]  -> .../<don>/doan/<doan>/<huong>_<ban>/NN.png
   python tools/chieu_con_nam.py kn1_tao_dia                              -> .../lan30/<huong>/NN.png
1. Bàn Căn Tảo Địa (kn1_tao_dia): hạ thấp quét côn hai vòng sát đất, đứng dậy giấu côn sau lưng, đẩy một chưởng: vân gỗ (vòng tuổi cây) loang ra trên đất từng vòng rồi hất lên.
2. Phong Ba Loạn Côn (kn2_phong_ba): vung côn ba nhịp, mỗi nhịp một cành tùng mực lớn dần quét theo, nhịp ba cành khổng lồ rã thành bão lá kim; kết thế kim kê gác côn sau vai.
3. Đạp Mộc Thăng Thiên (kn3_dap_moc; tên cũ Thăng Long Côn, rồng là của giáo nam): cọc gỗ mai hoa thung trồi lên dưới chân, anh đạp cọc chạy vút lên, hất côn cho cả trận cọc phóng lên.
4. Bạch Viên Phi Cước (kn4_bach_vien; tên cũ Thanh Long Bật Côn): chống côn bật người bay tới đá song cước, vượn trắng khổng lồ bằng nét mực đá cùng một nhịp; đáp xuống thế hầu quyền.
4 (bản 3). Thái Sơn Áp Đỉnh (kn4_thai_son): lướt tới hất địch tung lên bằng cột mực, nhảy giơ côn kéo núi thủy mặc từ trời, bổ xuống thì núi giáng đè (choáng diện rộng). Bỏ: kn4_thien_anh (quạt vô dụng), kn4_chu_son (viết chữ, thanh mảnh quá, ít tác dụng PvP).
Khung 176, chân (88, 144)."""
import os, re, sys, subprocess, time
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cuoi_ngua_ai as ai
import cung_nhin as cn
G = 'gen_ai/don_moi/moc_gay_nam/'; GOC = open(G + 'cam_id.txt').read().strip(); O, DX, DY = 176, 32, 44
GIU = (' Same young man, same face, dark green hair with top bun and wooden hairpin, cream and green robe, wooden bead necklace. The staff is the same rigid straight gnarled wooden staff with the '
       'spiral curled head and a thin green vine, same length as before, held in his hands. Empty background, no effects.')
DANG = {
    'quetA': 'Staff fighting pose, very low sweep: he crouches deep on one bent leg, the other leg stretched out long to the side along the ground, body low and leaning forward, both hands swing the long staff flat and horizontal just above the ground.',
    'quetB': 'Kung fu low crouch stance (pu bu): hips almost on the heel of one bent leg, other leg straight and long on the ground, the long staff held horizontally near the ankles with both hands, robe spread on the ground, eyes looking forward.',
    'lungA': 'Proud kung fu finishing pose: standing in a firm lunge, the right hand holds the long staff tucked diagonally behind his back, spiral head showing above the shoulder, the left arm stretched straight forward with an open palm pushing toward the enemy.',
    'lungB': 'Calm monk finishing pose: standing wide and stable, the staff hidden behind his back along the right arm, diagonal, its spiral head above the shoulder, the left open palm pushed forward at chest height, robe swaying.',
    'phaiA': 'Staff swing wind-up: wide low stance, upper body twisted strongly to his own right side, both hands grip the lower end of the long staff and hold it out flat and level at waist height, pointing far away to his own right side, face looking forward over the left shoulder.',
    'phaiB': 'Like a batter loading a swing at waist level: knees bent, hips turned to his right, both hands together at his right hip, the long staff stretched out horizontally far to his right, the spiral head farthest from the body.',
    'traiA': 'Follow-through of a wide staff swing: wide low stance, upper body twisted strongly to his own left side, both hands grip the lower end of the long staff and hold it out flat and level at waist height, pointing far away to his own left side, face looking forward.',
    'traiB': 'End of a big horizontal swing: knees bent, hips turned to his left, both hands together at his left hip, the long staff stretched out horizontally far to his left, the spiral head farthest from the body, robe flying.',
    'hacA': 'Golden rooster stance: standing tall on one straight leg, the other knee lifted high in front, the right hand holds the long staff upright beside him with the spiral head up, the left hand in a one-handed Buddhist prayer salute in front of the chest, calm face.',
    'hacB': 'Monk balance pose: one knee raised, standing on one leg, the long staff resting level across the back of his shoulders behind the neck, one arm draped on it, the other palm held upright at the chest in prayer, calm.',
    'thapA': 'Deep coiled crouch before a jump: both knees strongly bent, hips low, body leaning forward, both hands hold the long staff pointing forward and down so its spiral head touches the ground in front of him, eyes looking up.',
    'thapB': 'Very low squat ready to spring up, heels lifted, the long staff held low with both hands, spiral head down near the ground in front of his feet, face clearly visible.',
    'caoA': 'Triumphant rising pose: standing stretched tall on tiptoe, the right arm raised straight up holding the long staff pointing up to the sky with the spiral head highest, the left arm spread out low to the side, chin up, robe and sleeves flying upward.',
    'caoB': 'End of a big upward staff flick: body stretched long, back slightly arched, both hands high beside the head lifting the long staff diagonally up to the sky, spiral head highest, one foot on tiptoe, face uncovered.',
    'nhayA': 'Mid-air leap: both feet off the ground, knees tucked up, body light, the long staff held out level to the side in the right hand like a balance pole, left arm spread, robe fluttering, face uncovered.',
    'nhayB': 'Light kung fu jump in the air: one knee high in front, the other leg trailing bent behind, arms open like wings, the right hand holds the long staff diagonally behind him, robe fluttering upward, face uncovered.',
    'dapD': 'Only the legs change: he now lands lightly on one foot, the standing knee softly bent with pointed toes, the other leg bent up behind him, hips a little lower. Arms, hands, head and the staff stay exactly as they are.',
    'dapE': 'Only the legs change: he balances on the toes of both feet close together on one small spot, knees bent, body a little lower. Arms, hands, head and the staff stay exactly as they are.',
    'dapA': 'Light landing on one foot: balancing on the toes of one bent leg, the other leg bent behind, body leaning forward as if running, the right hand holds the long staff diagonally behind him, left palm forward, face uncovered.',
    'dapB': 'Balancing on tiptoe on the top of a narrow post: knees softly bent, both feet close together on one small spot, arms spread, the right hand holds the long staff out to the side, face uncovered.',
    'chongA': 'Start of a pole vault: he leans forward on the toes of one foot, the other knee rising, both hands grip the upper half of the long staff which is planted upright on the ground right in front of him, spiral head at the top above his hands, eyes forward, face uncovered.',
    'chongB': 'Running step into a vault: the long staff stands almost vertical with its lower tip pressed on the ground ahead, both hands hold it high near the spiral head, his body leans into it, back leg pushing off, face clearly visible beside the staff.',
    'cuocA': 'Flying double side kick in mid air: his body is stretched out almost horizontal, leaning back, both legs together and straight, the soles of both feet thrust forward at the enemy, the right hand trails the long staff diagonally behind his back with the spiral head up, left arm bent at the chest, robe streaming, face uncovered.',
    'cuocB': 'Drop kick in the air: hips high, both knees just straightened, two feet side by side pushing forward at chest height, torso leaning back, both hands hold the long staff behind him, spiral head up above the shoulder, hair and robe flying, face uncovered.',
    'vuonA': 'Monkey style landing: he squats low on one bent leg with the other leg stretched to the side, the right hand holds the long staff diagonally behind his back with the spiral head up above the shoulder, the left hand shades his brow like a monkey king looking far, calm smile, face uncovered.',
    'vuonB': 'Low ape stance after landing: deep crouch on both bent legs, the long staff held diagonally behind his back by the right hand with the spiral head up above the shoulder, left hand with curled fingers hanging relaxed in front of the knee, eyes forward, face uncovered.',
    'chongC': 'Start of a pole vault: he leans forward on the toes of one foot, the other knee rising, both hands grip the upper half of the long staff which is planted upright on the ground close to his left side, spiral head at the top above his hands, face uncovered.',
    'vongA': 'Only the body and legs change: the hands keep holding the planted upright staff at the same place, both feet have left the ground, his body swings up beside the staff, knees tucked together in front of the belly, robe flying, like the middle of a pole vault. The staff stays exactly as it is.',
    'vongC': 'Only the body and legs change: the hands keep holding the planted upright staff at the same place, both feet have left the ground, his body swings up beside the staff, knees tucked together, boots off the ground, robe flying, like the middle of a pole vault. The staff stays exactly as it is.',
    'haA': 'Only the legs and hips change: he has landed on the ground in a deep low crouch, both knees bent wide, same cream trousers and same brown boots, boots flat on the ground, robe settling around him. Arms, hands, head and the staff behind his back stay exactly as they are.',
    'haB': 'Only the legs and hips change: he lands in a low lunge, one knee bent deep, the other leg stretched out to the side on the ground, same cream trousers and same brown boots. Arms, hands, head and the staff behind his back stay exactly as they are.',
    'vietA': 'Gliding along the ground like a skater while writing with a giant brush: low graceful lunge, knees bent, body leaning forward, both hands hold the long staff at his right side pointing down and backward, so the spiral curled head drags on the ground far behind him like a huge brush, robe and sleeves streaming back, calm face uncovered.',
    'vietB': 'Low flowing step of a calligrapher: one leg stretched forward, the long staff held in the right hand like a giant writing brush, slanting down so its spiral head touches the ground beside and slightly behind him, left arm spread out elegantly for balance, sleeves streaming, calm face uncovered.',
    'hatA': 'Powerful rising upswing that launches an enemy into the air: he has risen out of the low lunge onto the front foot, rear leg stretched behind, both hands grip the rear end of the long staff at hip height and the staff points forward and steeply up so the spiral head is high in front of him above head level, torso leaning slightly back, face uncovered, determined look.',
    'phiA': 'Only the legs and robe change: he has leapt high into the air, both feet off the ground, knees pulled up, boots below the robe, robe hem flying upward. Head, arms, hands and the staff raised above his head stay exactly as they are.',
    'phiB': 'Only the legs and robe change: he is flying in mid air, one knee high in front, the other leg bent behind him, robe spread like wings. Head, arms, hands and the staff raised above his head stay exactly as they are.',
    'trieuA': 'Summoning pose: standing upright and calm with feet together, the right hand holds the long staff planted vertically on the ground at his right side, spiral head high above his shoulder, the left palm held upright in front of the chest in a one-handed Buddhist prayer, robe hem floating, face uncovered.',
    'trieuB': 'Calm monk in a steady wide stance, the staff stands vertical on the ground far out at his right side in an outstretched right arm, the left hand makes a prayer palm at the chest, chin up, face uncovered.',
    'gioA': 'Wind-up of a mighty overhead strike: wide stance on bent knees, chest open, both arms raised high above his head, both hands grip the lower part of the long staff which points up and backward behind his head, spiral head highest and behind, face uncovered.',
    'gioB': 'About to chop down: one foot stepping forward, body stretched tall, both hands together above the forehead holding the long staff up diagonal over his right shoulder pointing to the sky, sleeves falling back, face uncovered.',
    'boA': 'End of a mighty downward staff strike: deep forward lunge, both arms stretched straight forward and down, both hands grip the rear end of the long staff, the staff points forward and down so the spiral head hits the ground far in front of him, robe flying up behind, face uncovered.',
    'boB': 'Staff slammed to the ground: low wide lunge, torso leaning forward, the long staff lies almost flat pointing straight at the enemy with the spiral head touching the ground far ahead, both hands at the hip end of the staff, eyes forward, face uncovered.',
}

TU = {'vongA': 'chongA', 'vongC': 'chongC', 'haA': 'cuocB', 'haB': 'cuocB', 'dapD': 'nhayB', 'dapE': 'nhayB', 'phiA': 'gioA', 'phiB': 'gioA', 'hatA': 'vietB'}      # dáng tạo từ một dáng khác để côn giữ nguyên phía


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


THE = {(a, h): b for a, b in (('phai', 'phaiA'), ('trai', 'traiB'), ('hac', 'hacB'), ('thap', 'thapB'), ('cao', 'caoB'), ('nhay', 'nhayB'), ('dap', 'dapD'), ('chong', 'chongC'), ('vong', 'vongC'), ('cuoc', 'cuocB'), ('ha', 'haB'), ('trieu', 'trieuB'), ('gio', 'gioA'), ('bo', 'boA'), ('phi', 'phiA'), ('viet', 'vietB'), ('hat', 'hatA')) for h in ('east', 'south', 'north')}; THE[('bo', 'north')] = 'boB'      # (dáng, hướng) -> dáng thay
MAT = {'east': 'His face stays in side profile looking to the right, except while he spins.', 'south': 'He faces the viewer, his face is never covered by the staff or a hand.', 'north': 'Seen from behind, his face is not visible.'}
NGUOI = 'a chibi young monk with dark green hair in a top bun, cream and green robe, wooden bead necklace, holding a long gnarled wooden staff with a spiral curled head and a thin vine'
SACH = 'The staff is one rigid straight piece, always the same length and shape with its spiral head. Only his body, clothes and staff exist: no drawn arcs, no trail, no light, no dust, no leaves, empty background.'
# (đòn, đoạn): (dáng đầu, dáng cuối, số khung, [lời tả])
DOAN = {
    ('kn1_tao_dia', 'a'): ('the', 'quetA', 12, [
        'He twirls the staff once in front of him with both hands like a windmill, steps wide, then drops his hips and sinks into a very low crouch with one leg stretched out, staff swinging down flat near the ground.',
        'Fluid staff kung fu: the staff makes one big circle over his head while he turns his hips, then he sinks down deep onto one bent leg, the other leg slides out long, and the staff comes down flat beside his ankles.']),
    ('kn1_tao_dia', 'b'): ('quetA', 'quetA', 16, [
        'Iron broom sweep: staying very low in the crouch he spins his whole body once completely around through front, side, back and side view, the stretched leg and the flat staff sweeping a wide circle just above the ground, robe flaring out; he ends exactly in the starting pose.',
        'Staying low he whirls around his own axis one full turn, the long staff held flat near the ground cutting a full circle, robe opening like a flower, head level, ending exactly where he began.']),
    ('kn1_tao_dia', 'c'): ('quetA', 'lungA', 12, [
        'He rises out of the crouch in one flowing motion, rolls the staff behind his back where it rests diagonally, steps firmly into a lunge and slowly pushes the open left palm forward.',
        'He stands up turning his hips, the staff swings up and slides behind his back under the right arm, the foot stamps down, the open left palm pushes out with calm power.']),
    ('kn1_tao_dia', 'd'): ('lungA', 'the', 12, [
        'He holds the open palm pose still for a while, robe and hair swaying in the wind; then he draws the hand back, the staff comes out from behind his back into both hands and he returns to his guard stance.',
        'He stays firm with the palm pushed forward, only robe and hair move; at the end he brings the staff around to the front, takes it with both hands and stands in guard.']),
    # chiêu 2: a = lấy đà bên phải; b = vung sang trái; c = vung về phải; d = vung nhịp ba rồi gác côn sau vai, co một chân; e = đứng yên rồi về thế
    ('kn2_phong_ba', 'a'): ('the', 'phai', 8, []), ('kn2_phong_ba', 'b'): ('phai', 'trai', 8, []), ('kn2_phong_ba', 'c'): ('trai', 'phai', 8, []), ('kn2_phong_ba', 'd'): ('phai', 'hac', 16, []), ('kn2_phong_ba', 'e'): ('hac', 'the', 12, []), ('kn2_phong_ba', 'f'): ('trai', 'hac', 8, []),
    # chiêu 3: a = thu người; b = bật lên; c = một bước đạp cọc (duỗi chân đáp, khuỵu, bật lên lại); e = đứng trên cọc cao nhất hất côn lên trời; f = giữ dáng, hạ côn về thế
    ('kn3_dap_moc', 'a'): ('the', 'thap', 8, []), ('kn3_dap_moc', 'b'): ('thap', 'nhay', 8, []), ('kn3_dap_moc', 'c'): ('nhay', 'nhay', 12, []),
    ('kn3_dap_moc', 'e'): ('nhay', 'cao', 8, []), ('kn3_dap_moc', 'f'): ('cao', 'the', 12, []),
    # chiêu 4: a = chống côn xuống đất; b = đu người lên; c = bung hai chân đá; d = giữ dáng đá lướt đi; e = đáp xuống thế thấp; f = giữ thế rồi về thủ
    ('kn4_bach_vien', 'a'): ('the', 'chong', 8, []), ('kn4_bach_vien', 'b'): ('chong', 'vong', 4, []), ('kn4_bach_vien', 'c'): ('vong', 'cuoc', 8, []),
    ('kn4_bach_vien', 'd'): ('cuoc', 'cuoc', 8, []), ('kn4_bach_vien', 'e'): ('cuoc', 'ha', 8, []), ('kn4_bach_vien', 'f'): ('ha', 'the', 12, []),
    # chiêu 4 mới (Thiên Ảnh Phách Sơn): a = giơ côn, quạt bóng côn xòe; d = bổ xuống; g = nhấc côn lên lại; h = nhảy vọt; i = từ trên không bổ xuống; e = giữ dáng; f = về thủ
    # chiêu 4 bản cuối (Nhất Tự Thành Sơn): a = hạ côn thành bút; b = lướt đi rê bút; c = nhảy lên giơ côn; d = bổ xuống đóng ấn; e = giữ; f = về thủ (d, e, f lấy của kn4_thien_anh)
    # chiêu 4 bản 3 (Thái Sơn Áp Đỉnh): a, b của kn4_chu_son (hạ thấp, lướt tới); c = hất côn lên; d = nhảy lên giơ côn qua đầu; i, e, f của kn4_thien_anh (bổ xuống, giữ, về thủ)
    # chiêu 5 Đại Thánh Náo Thiên: a, b của kn5_hoi_xuan (bắt ấn gọi, giữ ấn); c = nhổ côn giơ qua đầu; h, i, e, f, g của kn4_thien_anh (nhảy, bổ, giữ, về thủ)
    ('kn5_dai_thanh', 'a'): ('the', 'trieu', 8, []), ('kn5_dai_thanh', 'b'): ('trieu', 'trieu', 8, []),
    ('kn5_dai_thanh', 'c'): ('trieu', 'gio', 8, []),
    ('kn4_thai_son', 'c'): ('viet', 'hat', 8, []), ('kn4_thai_son', 'd'): ('hat', 'phi', 8, []),
    ('kn4_chu_son', 'a'): ('the', 'viet', 8, []), ('kn4_chu_son', 'b'): ('viet', 'viet', 8, []), ('kn4_chu_son', 'c'): ('viet', 'phi', 8, []),
    ('kn4_thien_anh', 'a'): ('the', 'gio', 8, []), ('kn4_thien_anh', 'b'): ('gio', 'gio', 8, []), ('kn4_thien_anh', 'd'): ('gio', 'bo', 8, []), ('kn4_thien_anh', 'g'): ('bo', 'gio', 8, []),
    ('kn4_thien_anh', 'h'): ('gio', 'phi', 4, []), ('kn4_thien_anh', 'i'): ('phi', 'bo', 8, []), ('kn4_thien_anh', 'e'): ('bo', 'bo', 8, []), ('kn4_thien_anh', 'f'): ('bo', 'the', 8, [])}
RIENG = {}
# lời chậm kiểu thái cực (ban > 10): tả nhanh mạnh thì máy tự vẽ vệt cung quanh côn
_S = 'Clean character sprite only, plain empty background, nothing drawn in the air. '
for _h in ('east', 'south', 'north'):
    RIENG[('kn1_tao_dia', 'a', _h)] = [
        _S + 'Very slow tai chi movement: he lifts the staff up over his head with both hands, opens his legs into a wide stance, then gently bends one knee and sinks low while the staff is lowered beside his ankles.',
        _S + 'Slow and calm: the staff is raised high and level above his head, one foot slides out to the side, the hips sink down low, the staff comes down softly to the ground side. No spinning.']
    RIENG[('kn1_tao_dia', 'b', _h)] = [
        _S + 'Slow motion turntable: the crouching man together with his staff rotates around the vertical axis one full turn at constant speed, we see front, side, back, side; knees stay bent, the staff stays level at shin height, robe hem opens a little.',
        _S + 'Very slow tai chi turn: staying crouched he turns around on the spot step by step one whole turn, carrying the staff low and level at shin height, seen from all sides, and stops as he began.']
    RIENG[('kn1_tao_dia', 'c', _h)] = [
        _S + 'Very slow tai chi movement: he stands up from the crouch, passes the staff behind his back and lets it rest there diagonally, then the open left palm glides forward and stops.',
        _S + 'Slow and calm: he straightens his knees, the staff is tucked under the right arm behind the back, the left hand draws in to the chest and then extends forward with open palm.']
    RIENG[('kn1_tao_dia', 'd', _h)] = [
        _S + 'He stays in the palm pose for a long time, only the robe hem and hair tips sway; then he lowers the hand, brings the staff to the front and holds it with both hands. He does not turn around.',
        _S + 'Breathing calmly with the palm out, only cloth moves; at the end the arm folds back, the staff slides forward into both hands, he stands in guard. He does not turn around.']

for _h in ('east', 'south', 'north'):
    RIENG[('kn2_phong_ba', 'a', _h)] = [
        _S + 'Slow tai chi movement: he opens into a wide low stance and draws the staff back to his right side at waist height, twisting the waist, robe swaying.',
        _S + 'Slow and calm: knees bend, feet slide apart, both hands carry the level staff around to his right side.']
    RIENG[('kn2_phong_ba', 'b', _h)] = [
        _S + 'Slow tai chi movement: the waist turns and both arms carry the level staff in a wide half circle in front of the belly from his right side to his left side, always at waist height, robe following.',
        _S + 'Slow motion: hips lead, the staff travels flat at belt height across the front of the body to the other side, feet step once. The staff never goes above the chest.']
    RIENG[('kn2_phong_ba', 'c', _h)] = [
        _S + 'Slow tai chi movement: the waist turns back and both arms carry the level staff in a wide half circle in front of the belly from his left side to his right side, always at waist height, robe following.',
        _S + 'Slow motion: hips lead, the staff travels flat at belt height across the front of the body back to his right side, feet step once. The staff never goes above the chest.']
    RIENG[('kn2_phong_ba', 'd', _h)] = [
        _S + 'Slow tai chi movement: the staff travels flat at belt height across the front from his right to his left side in a wide half circle, then he lifts it behind his neck and lays it level across both shoulders, raises one knee and stands still on one leg, one palm in prayer at the chest.',
        _S + 'Slow motion: a wide flat swing of the staff at waist height to his left side, the staff glides on behind his back up onto the shoulders, he rises tall, lifts one knee, balances on one leg with a praying palm.']
    RIENG[('kn2_phong_ba', 'f', _h)] = [
        _S + 'Very slow tai chi movement: he straightens up, lifts the staff a little and lays it level across both shoulders behind the neck, then raises one knee and stands still on one leg with one palm upright at the chest. The staff never spins.',
        _S + 'Slow and calm: arms carry the staff softly over the shoulder to rest behind his neck, the weight shifts to one leg, the other knee comes up, a palm rises in prayer. He does not turn around, the staff never spins.']
    RIENG[('kn2_phong_ba', 'e', _h)] = [
        _S + 'He balances on one leg without moving for a long time, only robe hem and hair tips sway; then he lowers the foot, takes the staff from the shoulders to the front with both hands and stands in guard. He does not turn around.',
        _S + 'Breathing calmly on one leg, only cloth moves; at the end the foot comes down softly and the staff slides forward into both hands. He does not turn around.']

_N = 'He stays at the same spot in the picture, no ground is drawn. The staff never spins. '
for _h in ('east', 'south', 'north'):
    for _d, _m in (('a', ['he bends both knees deeply and lowers the staff head toward the ground in front, gathering strength, robe settling.', 'he sinks straight down into a squat while the staff tips forward and down.']),
                   ('b', ['he springs up from the squat, legs unfold, one knee rises, arms open like wings, the staff comes up behind him, robe lifting.', 'the body stretches up and floats, feet leave the ground, arms open, staff carried behind.']),
                   ('c', ['Only the legs and cloth move, the arms and the staff keep the same position: the lower leg stretches down and touches with the toes, both knees bend softly and the body dips, then the leg pushes off and the knee rises again, robe and sleeves flapping like wings.', 'One light bounding step on the spot, arms open and staff fixed behind the shoulders: the raised knee comes down, toes touch, the body dips low, then floats up again with the knee high.']),
                   ('e', ['both feet come together and the body stretches tall on tiptoe while both hands take the staff and push it straight up above the head, the staff keeps its diagonal direction the whole time, sleeves flying upward.', 'the legs stretch, the arms lift the diagonal staff from behind the shoulders to above the head, the staff only moves upward and never turns.']),
                   ('f', ['he holds the raised staff still for a long time, only robe, sleeves and hair tips flutter; then he lowers the staff calmly in front of him and stands in guard. He does not turn around.', 'he stays stretched with the staff to the sky, cloth waving; at the end arms sink and the staff rests in both hands in guard. He does not turn around.'])):
        RIENG[('kn3_dap_moc', _d, _h)] = [_S + 'Very slow motion: ' + _N + x for x in _m]

    for _d, _m in (('a', ['he steps forward and brings the staff upright beside him, setting its lower tip on the ground, body leaning forward, one knee rising.', 'the staff turns calmly upright in his hand and stands on the ground, he leans into it on the toes of one foot.']),
                   ('b', ['holding the upright staff he pushes off, both feet leave the ground and the knees draw up, robe lifting. The staff does not move.', 'his weight hangs on the planted staff, legs fold up under him.']),
                   ('c', ['he lets the staff glide behind his back, leans back in the air and both legs stretch out together straight forward.', 'in the air the knees unfold and both feet push forward side by side while the staff settles diagonally behind his back.']),
                   ('d', ['he glides through the air holding exactly the same kicking pose, legs, arms, head and staff still, only robe, sleeves and hair stream in the wind.', 'the pose does not change at all, only cloth and hair tips wave backwards.']),
                   ('e', ['the legs come down, one foot touches the ground, he sinks softly into a low lunge with one leg stretched out. Arms and staff behind the back keep the same position.', 'he lands lightly, knees bend to absorb the weight, robe settles. The staff stays behind his back.']),
                   ('f', ['he stays in the low stance without moving for a long time, only robe and hair sway; then he rises and brings the staff from behind to the front and stands in guard. He does not turn around.', 'breathing calmly in the low stance; at the end he stands up and the staff comes to rest in both hands in guard. He does not turn around.'])):
        RIENG[('kn4_bach_vien', _d, _h)] = [_S + 'Very slow tai chi movement: ' + _N + x for x in _m]

    for _d, _m in (('a', ['both hands raise the staff slowly from in front of him up above his head, it tilts over the shoulder, feet slide apart, knees bend.', 'he lifts the staff overhead with both hands in one calm motion and settles into a wide stance.']),
                   ('b', ['he holds the raised staff still, only robe hem, sleeves and hair tips float.', 'the pose stays exactly the same, only cloth and hair sway.']),
                   ('g', ['he pushes up from the lunge, takes one step forward and both arms lift the staff from the ground up above his head again.', 'the staff rises from the front up over the shoulder while the legs straighten and step.']),
                   ('h', ['both feet leave the ground, knees draw up, robe lifts; arms and staff do not move.', 'he floats up, legs fold under him, arms and raised staff stay the same.']),
                   ('i', ['in the air he swings both arms down so the staff comes from above the head to the front, legs reach for the ground and he sinks into a deep lunge with the spiral head on the ground.', 'he descends, arms lower the staff in front, feet land wide, knees bend deep.']),
                   ('d', ['he steps forward and both arms lower the staff in front of him until its spiral head touches the ground, knees bending deep.', 'the arms come down together, the staff sinks from above the head down to the front, body leans forward into a low lunge.']),
                   ('e', ['he holds the low lunge without moving, only robe, sleeves and hair stream upward softly as in a breeze.', 'the pose stays exactly the same, only cloth and hair tips wave.']),
                   ('f', ['he rises from the lunge, lifts the staff from the ground and holds it in guard in front of him. He does not turn around.', 'he straightens calmly, feet come closer, the staff returns to both hands in guard. He does not turn around.'])):
        RIENG[('kn4_thien_anh', _d, _h)] = [_S + 'Very slow tai chi movement: ' + _N + x for x in _m]

    for _d, _m in (('a', ['he lowers the staff to his side, one hand lets go and opens out to the other side for balance, he steps into a long flowing stance with the spiral head on the ground.', 'calmly the staff head sinks to the ground beside him while the free arm spreads and one leg glides forward.']),
                   ('b', ['he glides with exactly the same pose, body, arms, legs and staff do not move at all, only robe, sleeves and hair tips stream backward.', 'the pose stays the same like a statue on ice, only cloth and hair sway.']),
                   ('c', ['he leaves the ground, the knees draw up, the staff rises from the side and both hands lift it up above his head.', 'he jumps up softly, the free hand takes the staff and both arms raise it overhead while the legs fold under him.'])):
        RIENG[('kn4_chu_son', _d, _h)] = [_S + 'Very slow tai chi movement: ' + _N + x for x in _m]

    for _d, _m in (('c', ['from the low gliding stance he rises onto the front foot and both hands swing the staff from low behind him forward and steeply upward in front, the spiral head rising high above his head, torso leaning back a little.', 'the staff head comes up from the ground in front of him in one strong scooping lift until it points high to the sky ahead, he rises with it on the front foot.']),
                   ('d', ['he jumps high: both feet leave the ground and the knees draw up, while both hands bring the raised staff further back over his head for a mighty overhead strike.', 'he springs up into the air following the staff, legs folding under him, the staff passes above his head to behind it, held with both hands.'])):
        RIENG[('kn4_thai_son', _d, _h)] = [_S + 'Very slow tai chi movement: ' + _N + x for x in _m]

    RIENG[('kn5_dai_thanh', 'c', _h)] = [_S + 'Very slow tai chi movement: ' + _N + x for x in (
        'the left prayer hand comes down, he pulls the planted staff up, both hands take it and raise it high above and behind his head for a mighty strike, the stance opens wide.',
        'calmly he lifts the vertical staff off the ground, swings it up with both hands until it lies high over his head pointing backward, knees bend into a wide stance.')]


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


# 7 khung nâng côn rồi hạ thấp, vòng quét 1 (12 khung), vòng quét 2 (10 khung), đứng dậy đẩy chưởng (8, chưởng ở khung 33), giữ dáng về thế (8)
BO = {'kn1_tao_dia': {'east': [('a', 11, [0, 1, 2, 3, 4]), ('a', 12, [8, 10]), ('b', 12, [1, 2, 3, 4, 5, 6, 8, 9, 10, 12, 13, 14]), ('b', 12, [0, 1, 3, 4, 6, 7, 9, 10, 12, 14]), ('c', 12, [1, 2, 3, 4, 5, 6, 8, 10]), ('d', 12, [2, 4, 6, 7, 8, 9, 10, 12])],
                      'south': [('a', 11, [0, 1, 2, 3, 4]), ('a', 12, [5, 6]), ('b', 12, [1, 2, 3, 4, 5, 6, 8, 9, 10, 12, 13, 14]), ('b', 12, [0, 1, 3, 4, 6, 7, 9, 10, 12, 14]), ('c', 13, [1, 2, 3, 5, 6, 7, 8, 10]), ('d', 12, [2, 4, 6, 7, 8, 9, 10, 12])],
                      # xoay: mượn vòng quay của hướng xuống, bắt đầu từ lưng, để mặt và tóc giống hệt nhau
                      'north': [('a', 12, [0, 1, 2, 3, 4, 5, 6]), ('b', 12, [9, 10, 11, 12, 13, 14, 0, 1, 2, 3, 5, 6], 'south'), ('b', 12, [8, 9, 11, 12, 14, 0, 2, 3, 5, 6], 'south'), ('c', 13, [1, 2, 3, 4, 5, 6, 7, 8]), ('d', 12, [2, 4, 6, 7, 8, 9, 10, 12])]},
      # 5 khung lấy đà, vung 1 (6), vung 2 (6), vung 3 (6), gác côn co chân (6), đứng yên rồi về thế (12)
      'kn2_phong_ba': {'east': [('a', 12, [0, 1, 2, 3, 5]), ('b', 12, [1, 2, 3, 4, 5, 6]), ('c', 12, [1, 2, 3, 4, 6, 7]), ('b', 12, [1, 2, 3, 4, 5, 6]), ('f', 14, [1, 2, 3, 4, 5, 6]), ('e', 12, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])],
                       'south': [('a', 11, [0, 1, 2, 3, 5]), ('c', 11, [5, 4, 3, 2, 1, 0]), ('c', 11, [1, 2, 3, 4, 5, 6]), ('c', 11, [5, 4, 3, 2, 1, 0]), ('f', 12, [1, 2, 3, 4, 5, 6]), ('e', 12, [1, 2, 3, 4, 5, 6, 7, 8]), ('e', 11, [8, 9, 10, 12])],
                       'north': [('a', 11, [0]), ('c', 11, [1, 2, 3, 5]), ('b', 11, [1, 2, 3, 4, 5, 6]), ('c', 11, [1, 2, 3, 4, 5, 6]), ('b', 11, [1, 2, 3, 4, 5, 6]), ('f', 14, [1, 2]), ('d', 11, [5, 6, 7, 8]), ('e', 12, [1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 12])]},
      # 4 khung thu người, bật lên (6), ba bước đạp cọc (9 × 3: bay, đáp khuỵu, đẩy), hất côn lên trời (3), giữ dáng rồi theo cọc hạ xuống (12)
      'kn3_dap_moc': {'east': [('a', 32, [0]), ('b', 32, [2]), ('a', 32, [6, 8]), ('b', 32, [1, 2, 3, 4, 7, 8])] + [('c', 14, [9, 10, 11, 1, 2, 3, 4, 5, 6])] * 3 + [('e', 12, [1, 2, 4]), ('f', 12, list(range(1, 13)))],
                      'south': [('a', 32, [0, 1, 5, 6]), ('b', 31, [1]), ('a', 32, [1]), ('b', 31, [5, 6, 7, 8])] + [('c', 14, [10, 11, 1, 4, 5, 6, 7, 8, 9])] * 3 + [('e', 12, [3, 4, 5]), ('f', 12, [1, 2, 3, 4, 5, 6, 7, 7, 8, 10, 11, 12])],
                      'north': [('a', 31, [0]), ('a', 32, [1]), ('a', 12, [4]), ('a', 31, [8]), ('b', 31, [1, 2, 2, 6, 7, 8])] + [('c', 12, [10, 11, 1, 4, 5, 6, 7, 8, 9])] * 3 + [('e', 12, [3, 4, 5]), ('f', 12, list(range(1, 13)))]},
      # chống côn (5), bật lên (4), bung hai chân (6), lướt đá (6), đáp thế thấp (8), giữ thế rồi về thủ (11)
      'kn4_bach_vien': {'east': [('a', 12, [0, 1, 4, 6, 8]), ('b', 12, [0, 4]), ('c', 11, [1, 2, 3, 4, 5, 6, 7, 8]), ('d', 11, [8, 7, 6, 5, 6, 7]), ('e', 12, [1, 2, 3, 4, 5, 6, 7, 8]), ('f', 12, [1, 2, 3, 4, 5, 6, 7]), ('f', 11, [9, 10, 11, 12])],
                        'south': [('a', 11, [0]), ('a', 12, [3]), ('a', 11, [4, 6, 8]), ('b', 11, [1, 2, 3, 4]), ('c', 11, [1, 3, 4, 5, 6, 8]), ('d', 11, [1, 2, 3, 4, 5, 6]), ('e', 12, [1, 2, 3, 4, 5, 6, 7, 8]), ('f', 12, [1, 2, 3, 4, 5, 6, 7]), ('e', 12, [2]), ('f', 11, [11, 12, 12])],
                        'north': [('a', 11, [0, 3, 4, 6, 8]), ('b', 12, [1, 2, 3, 4]), ('c', 11, [1, 4, 5, 6, 7, 8]), ('d', 11, [1, 2, 3, 4, 5, 6]), ('e', 12, [1, 2, 2, 5, 6, 7, 8, 8]), ('f', 12, [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])]},
      # chiêu 5 Đại Thánh Náo Thiên: bắt ấn (5), giữ ấn trong lúc Hầu Vương hiện, thổi lông, phân thân đánh (24), giơ côn (6-7), nhảy (4), lơ lửng (1), bổ (4-5), chạm (3), giữ (6), về thủ
      'kn5_dai_thanh': {'east': [('a', 11, [0, 1, 4, 6, 8])] + [('b', 12, [1, 2, 3, 4, 5, 6, 7, 8])] * 4 + [('c', 11, [0, 2, 3, 4, 5, 7, 8]), ('h', 12, [1, 2, 3, 4]), ('h', 12, [4]), ('i', 11, [1]), ('g', 11, [2, 1]), ('i', 12, [4, 5]), ('i', 12, [6, 7, 8]), ('e', 11, [0, 1, 2, 2, 1, 0]), ('g', 11, [1, 2]), ('f', 11, [4, 5, 6, 7, 8, 8])],
                        'south': [('a', 11, [0, 1, 3, 5, 8])] + [('b', 12, [1, 2, 3, 4, 5, 6, 7, 8])] * 4 + [('c', 12, [0, 2, 3, 4, 5, 7, 8]), ('h', 12, [1, 2, 3, 4]), ('h', 12, [4]), ('i', 12, [1, 3, 4, 5]), ('i', 12, [6, 7, 8]), ('e', 11, [1, 2, 3, 4, 5, 6]), ('g', 11, [1]), ('f', 11, [4, 5, 6, 7, 8, 8, 8])],
                        'north': [('a', 11, [0, 1, 4, 6, 8])] + [('b', 12, [1, 2, 3, 4, 5, 6, 7, 8])] * 4 + [('c', 11, [0, 2, 4, 5, 6, 8]), ('h', 11, [1, 2, 3, 4]), ('h', 11, [4]), ('i', 11, [1, 1, 3, 5]), ('i', 11, [6, 7, 8]), ('e', 12, [1, 2, 3, 3, 2, 1]), ('g', 12, [1, 2]), ('f', 11, [5, 6, 7, 8])]},
      # chiêu 4 bản 3 Thái Sơn Áp Đỉnh: hạ thấp (2), lướt tới (6), hất côn (5-7), khựng (1-2), nhảy giơ côn (6-7), lơ lửng (2), bổ xuống (4-5), chạm đất (3), giữ (6), về thủ
      'kn4_thai_son': {'east': [('a', 12, [0, 1]), ('b', 11, [1, 2, 3, 4, 5, 6]), ('c', 11, [0, 3, 5, 7, 8]), ('c', 11, [8, 8]), ('d', 12, [0, 1, 2, 3, 4, 6, 8]), ('d', 12, [8, 8]), ('i', 11, [1]), ('g', 11, [2, 1]), ('i', 12, [4, 5]), ('i', 12, [6, 7, 8]), ('e', 11, [0, 1, 2, 2, 1, 0]), ('g', 11, [1, 2]), ('f', 11, [4, 5, 6, 7, 8, 8])],
                       'south': [('a', 11, [0, 1]), ('b', 12, [1, 2, 3, 4, 5, 6]), ('c', 12, [0, 1, 2, 3, 5, 7, 8]), ('c', 12, [8]), ('d', 12, [0, 1, 2, 3, 5, 7, 8]), ('d', 12, [8, 8]), ('i', 12, [1, 3]), ('i', 12, [4, 5]), ('i', 12, [6, 7, 8]), ('e', 11, [1, 2, 3, 4, 5, 6]), ('g', 11, [1]), ('f', 11, [4, 5, 6, 7, 8, 8, 8])],
                       'north': [('a', 11, [0]), ('a', 12, [1]), ('b', 12, [1, 2, 3, 4, 5, 6]), ('c', 11, [0, 1, 4, 6, 8]), ('c', 11, [8, 8]), ('d', 12, [0, 2, 3, 5, 7, 8]), ('d', 12, [8, 8]), ('i', 11, [1]), ('i', 11, [1]), ('i', 11, [3, 5]), ('i', 11, [6, 7, 8]), ('e', 12, [1, 2, 3, 3, 2, 1]), ('g', 12, [1, 2]), ('a', 11, [2, 1]), ('f', 11, [5, 6, 7, 8])]},
      # chiêu 4 bản cuối: hạ bút (3), nhảy tới (3), nét 1 (4), nhấc bút (3), nét 2 xuống (2) rồi ngang (5), nhấc bút (3), nét 3 (4), nhảy vọt (9), đóng ấn (2, khung 36), giữ (9), về thủ (8)
      'kn4_chu_son': {h: dau + [('b', 12, [2, 3, 4], 'south'), ('b', 12, [5, 6, 7, 8], 'south'), ('b', 12, [1, 2, 3], 'south'), ('b', 12, [4, 5], 'south'), ('b', 11, [8, 7, 6, 7, 8], 'east'), ('b', 12, [6, 7, 8], 'south'), ('b', 12, [1, 2, 3, 4], 'south')] + cuoi for h, dau, cuoi in (
          ('east', [('a', 12, [0, 1]), ('b', 12, [1], 'south')], [('c', 11, [3, 4, 5, 6], 'south'), ('h', 12, [3, 4]), ('i', 11, [1]), ('g', 11, [2, 1]), ('i', 12, [4, 5]), ('i', 12, [6, 7, 8]), ('e', 11, [0, 1, 2, 2, 1, 0]), ('g', 11, [1, 2]), ('f', 11, [4, 5, 6, 7, 8, 8])]),
          ('south', [('a', 11, [0, 1]), ('b', 12, [1])], [('c', 11, [3, 4, 5, 6, 7, 8, 8]), ('i', 12, [1, 3]), ('i', 12, [4, 5]), ('i', 12, [6, 7, 8]), ('e', 11, [1, 2, 3, 4, 5, 6]), ('g', 11, [1]), ('f', 11, [4, 5, 6, 7, 8, 8, 8])]),
          ('north', [('a', 11, [0]), ('a', 12, [1]), ('b', 12, [1], 'south')], [('c', 11, [3, 4], 'south'), ('c', 11, [5, 6, 7]), ('h', 11, [4, 4]), ('i', 11, [1]), ('d', 12, [2]), ('i', 11, [3, 5]), ('i', 11, [6, 7, 8]), ('e', 12, [1, 2, 3, 3, 2, 1]), ('g', 12, [1, 2]), ('a', 11, [2, 1]), ('f', 11, [5, 6, 7, 8])]))},
      # giơ côn (5), giữ thế cho quạt xòe (8), bổ 1 (5), nhấc côn (4), bổ 2 (5), nhấc côn nhảy vọt (7), bổ 3 từ trên không (5), giữ dáng (9), về thủ (8)
      'kn4_thien_anh': {'east': [('a', 12, [0, 1, 2, 3, 5]), ('b', 12, [0, 1, 2, 3, 3, 2, 1, 0]), ('g', 11, [3, 2, 1]), ('d', 12, [4, 6]), ('g', 12, [3, 4, 6, 7]), ('g', 11, [3, 2, 1]), ('d', 12, [4, 6]), ('g', 12, [4, 6, 7]), ('h', 12, [1, 2, 3, 4]), ('i', 11, [1]), ('g', 11, [2, 1]), ('i', 12, [4, 5]), ('i', 12, [6, 7, 8]), ('e', 11, [0, 1, 2, 2, 1, 0]), ('g', 11, [1, 2]), ('f', 11, [4, 5, 6, 7, 8, 8])],
                        'south': [('a', 12, [0, 1, 4, 5, 6]), ('b', 12, [1, 2, 3, 4, 5, 6, 7, 8]), ('d', 12, [0]), ('i', 12, [1]), ('d', 11, [3, 4, 6]), ('g', 11, [1]), ('g', 12, [3]), ('g', 11, [4, 5]), ('d', 12, [0]), ('i', 12, [1]), ('d', 11, [3, 4, 6]), ('g', 11, [1, 4, 5]), ('h', 12, [1, 2, 3, 4]), ('h', 12, [4]), ('i', 12, [1, 3, 4, 5]), ('i', 12, [6, 7, 8]), ('e', 11, [1, 2, 3, 4, 5, 6]), ('g', 11, [1]), ('f', 11, [4, 5, 6, 7, 8, 8, 8])],
                        'north': [('a', 12, [0, 1, 2, 3, 4]), ('b', 11, [1, 2, 3, 4, 5, 6, 7, 8]), ('d', 12, [1, 2, 3, 4, 5]), ('g', 12, [2, 4, 5, 6]), ('d', 12, [1, 2, 3, 4, 5]), ('g', 12, [3, 5, 6]), ('h', 11, [1, 2, 3, 4]), ('h', 11, [4]), ('i', 11, [1]), ('d', 12, [2]), ('i', 11, [3, 5]), ('i', 11, [6, 7, 8]), ('e', 12, [1, 2, 3, 3, 2, 1]), ('g', 12, [1, 2]), ('a', 11, [2, 1]), ('f', 11, [5, 6, 7, 8])]}}

CAT = {('kn2_phong_ba', 'b', 'east', 12, 2): 137}      # khung dính một nét kẻ dưới chân: bỏ từ hàng này xuống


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
        don, ds = sys.argv[2], sys.argv[3].split(','); hs = sys.argv[4].split(',') if len(sys.argv) > 4 else ['east', 'south', 'north']; bs = [int(x) for x in sys.argv[5].split(',')] if len(sys.argv) > 5 else [1, 2]
        with ThreadPoolExecutor(12) as ex: list(ex.map(lambda a: mot(don, *a), [(d, h, b) for d in ds for h in hs for b in bs]))
    elif sys.argv[1].startswith('kn'): lam(sys.argv[1])
    if sys.argv[1] == 'dang':
        ds = sys.argv[2].split(',')
        with ThreadPoolExecutor(5) as ex: list(ex.map(dang, ds))
        if len(sys.argv) > 3: xem_dang(ds, sys.argv[3])
