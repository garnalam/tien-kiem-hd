"""5 chiêu (phím 1-5) của Hỏa phi tiêu nữ Nhật Sa, vũ nữ sa mạc: tạo dáng, gen chuyển động, chọn khung. Dùng máy của trượng nam (tools/chieu_truong_nam.py).
Mọi dáng TAY KHÔNG, phi tiêu gốc (chien_dau/tieu4_tran.png, tieu4_xoay.png) dán sau. Lời tả không bao giờ nhắc vũ khí, ném, chém (AI sẽ vẽ thêm).
Nhân vật gốc trên khóa phụ (PIXELLAB_KHOA=2): khong2_id.txt = nhập nguyên 8 hướng Tay_khong cũ.
   python tools/chieu_tieu_nu.py dang xoayN,thapN [ảnh xem]   |   gen kn1_luu_ly a,b [hướng] bản,bản   |   bang kn1_luu_ly a <ảnh>   |   kn1_luu_ly
1. Lưu Ly Vũ (kn1_luu_ly, user chốt bảng phác 22/12): múa xoay xuyên bầy, mỗi vòng xoay một nhát, vệt chém đông thành lưỡi thủy tinh hổ phách; giậm gót, tất cả vỡ.
2. Tứ Phương Tiếp Tiêu (kn2_tu_phuong, user chọn A 22/12; Lướt Cồn đã bỏ): ném xuyên bầy, chạy vòng bắt, ném lại, bốn lần từ bốn phía, trượt gối bắt lần cuối.
3. Ảo Ảnh Hoàng Sa (kn3_ao_anh, bảng 5 chiêu đã chốt): tung tiêu lên trời lóa nắng, múa, thành vàng ảo ảnh hiện sau bầy, quái quay lưng ngẩn ngơ; cô đi tới, bắt tiêu rơi, ném dọc lưng cả hàng, tiêu cắm cổng thành, thành sụp thành cát cháy.
4. Kính Nắng (kn4_kinh_nang, bảng 5 chiêu): vút tiêu lên cao trước mặt, cát bay theo nung thành tấm kính tròn, nắng dồn thành cột lửa; cô lướt ngang vung tay, cột quét theo; chạy tới bật đá tung tiêu khỏi kính, kính vỡ thành mảnh nắng rơi xuống bầy.
5. Vạn Thiên Kiếp Hỏa (kn5_kiep_hoa, bảng 5 chiêu): quỳ chạm cát giữa vòng vây, bão cát lửa dựng tường quanh bầy, sư tử lửa (mặt uy nghi, không dữ) xé bão lao ra; cô ném tiêu bay vòng trong cắt từng con, cô và sư tử chạy trọn một vòng; cô bật về giữa, sư tử ngẩng đầu gầm, tường bão khép vào bầy rồi tung thành hạt. Đoạn ném, chạy, bật dùng lại khung kn2_tu_phuong (b, c, d, e). (ĐÃ BỎ 22/12)
4 (mới). Kim Tiêu Vũ (kn4_kim_tieu, user chọn 22/12 thay Kính Nắng): múa cầm tiêu sát một người như múa dao: lướt tới (a), xoay chuyền tiêu qua đầu (b), cắt ngược (c), hạ thấp quét gối (d),
   lùi nhát dài (e), giơ tiêu khoe (f), về thủ (g). Một mục tiêu, không ném, không nảy.
5. Nhật Thực (kn6_nhat_thuc, chiêu buff, phác 22/12): ngửa mặt lên trời (a, b), mặt trăng che mặt trời, vùng bóng nhật thực quanh cô làm lộ bóng thật của từng kẻ; bật mắt vung tay (c), ném (kn2_tu_phuong b): một nhát trúng mọi bóng trong vùng, người thật trúng theo; về thủ (d)."""
import os, re, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chieu_truong_nam as m
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
ai = m.ai
HU = ('east', 'south', 'north')
m.DX, m.DY = 40, 64      # khung gốc 96: tâm 88, chân 144 như các nhân vật khác
m.G = G = 'gen_ai/don_moi/hoa_tieu4/'; m.GOC = open(G + 'khong2_id.txt').read().strip()[:36]; m.THE = {}; m.TU = {}
m.GIU = (' Same young woman, same face, no mask, long wavy dark auburn hair with a high bun, small golden crown, red headband and ribbon, cream fur collar, dark bodice, gold belt, '
         'red skirt panels with gold flame hem, black and gold bracers, red gold boots, same body size. Both hands are bare and empty. Empty background, no effects.')
_T = ' Proud graceful desert dancer.'
m.DANG = {
    'xoayN': 'Dance turn: balanced on the toes of one foot, the other leg bent and lifted, one arm stretched out straight at shoulder height, the other arm curved above her head, skirt and long hair opened wide by the spin.' + _T,
    'thapN': 'Low sweeping dance turn: one knee deeply bent, the other leg stretched long along the ground, one arm sweeping low and long just above the ground, the other arm lifted behind her, long hair flying.' + _T,
    'ngaN': 'Dance turn with her back arched: chest open, one arm swept high up behind her with open fingers, the other arm low, weight on the front foot, long hair whipping around in a wide curve.' + _T,
    'giamN': 'About to stamp: standing tall on one leg, the other knee lifted high in front, both arms crossed proudly in front of her chest, chin up, confident smile.' + _T,
    'dungN': 'Proud finishing pose: standing tall, feet apart, both arms crossed in front of her chest, chin up, confident smile.' + _T,
    # 2. Lướt Cồn
    'buongN': 'Low crouch: knees deeply bent, body leaning forward, one open hand reaching down to touch the ground just in front of her feet, the other arm raised up behind her, long hair falling forward.' + _T,
    'luotN': 'Wide balancing stance like a sand surfer: feet wide apart, knees bent, body low and leaning slightly back, both arms stretched out to the sides for balance, long hair and ribbons streaming back as if in a strong wind.' + _T,
    'nghiengN': 'Deep carving lean like a sand surfer in a sharp turn: knees bent very low, whole body tilted far to one side, one hand trailing down to brush the ground, the other arm raised high behind her, long hair streaming back.' + _T,
    'latN': 'In mid air in a backward somersault: body curled up, knees tucked to the chest, one hand holding her shins, long hair whirling around her.' + _T,
    # 2. Tứ Phương Tiếp Tiêu
    'keoN': 'Coiled wind-up: body twisted far away from the front, one arm swung far back behind her at shoulder height with the open hand, the other arm stretched straight forward pointing ahead, weight on the bent back leg, eyes fixed ahead.' + _T,
    'nemN': 'Follow-through of a powerful sweeping arm swing: body twisted hard forward, the swinging arm stretched far forward across in front of her with the open hand, the back heel lifted, weight on the bent front leg, hair and skirt whipping forward.' + _T,
    'chayN': 'Full speed sprint: body leaning far forward, one knee driven high, arms pumping hard with open hands, long hair and ribbons streaming straight back.' + _T,
    'batN': 'Leaping high in the air: one arm stretched straight up with the open hand reaching high above her head, the other arm out to the side for balance, both knees tucked up, hair flying up.' + _T,
    'truotN': 'Sliding low across the ground on one knee: the front leg stretched forward, body leaning far back, one arm reaching high up with the open hand, the other hand trailing on the ground behind, hair streaming forward.' + _T,
    # 4. Kính Nắng
    'vutN': 'Follow-through of a strong overhand fling upward and forward: body leaning forward, one arm stretched high forward and upward at a steep angle with the open hand, the other arm swung back low behind, back heel lifted, eyes looking up high ahead.' + _T,
    'chiN': 'Commanding stance: legs in a wide firm stance, one arm stretched straight forward and upward toward the sky with the open palm facing up, the other hand gripping that wrist, chin up, intense focused eyes, hair blowing.' + _T,
    'quetN': 'Sweeping command: body twisted far to one side in a wide low lunge, the arm with the open palm swung far out to that side at shoulder height, the other hand gripping that wrist, hair swinging, intense eyes.' + _T,
    'daN': 'Flying high kick in mid-air: one leg kicked straight up high above her head, the other leg bent under her, both arms swept down and back for balance, body arched, hair and skirt flying.' + _T,
    # 3. Ảo Ảnh Hoàng Sa
    'tungN': 'Follow-through of an upward fling: standing tall on her toes, one arm stretched straight up high above her head with the open hand, the other arm low behind her, chin up, looking up at the sky.' + _T,
    'muaN': 'Slow sensual desert dance: hips swayed far to one side, one arm curved gracefully above her head, the other hand resting at her waist, head tilted, eyes half closed, calm mysterious smile.' + _T,
    'buocN': 'Walking forward calmly and confidently in mid stride: one foot stepping forward, one hand resting on her hip, the other arm swinging loosely, chin up, a calm sly smile.' + _T,
    # 5. Nhật Thực
    'nguaN': 'Standing tall facing forward with her face tilted up to the sky, both arms lowered and opened slightly away from her body with the palms turned outward, chest lifted, eyes closed, serene and powerful, hair and skirt floating gently upward.' + _T,
    # 4 (mới). Kim Tiêu Vũ: múa cận chiến như múa dao, tay không (tiêu dán sau)
    'ngonN': 'Fast low gliding step forward: body leaning forward, knees bent, one arm reaching straight forward at chest height with the hand raised and the index finger pointing straight up, the other arm swept back behind her, eyes sharp, hair streaming back.' + _T,
    'quaDauN': 'Mid-turn on the spot: both arms raised above her head, one hand passing over her head to meet the other hand, body twisted, weight on the balls of the feet, skirt and long hair swinging around her.' + _T,
    'catNguocN': 'Sharp backhand cut follow-through: body twisted, one arm whipped across her body and stretched straight out to the side at chest height with the back of the hand leading, the other arm pulled in close, feet planted wide, hair swinging across.' + _T,
    'goiN': 'Deep low crouch on both bent knees, body low and leaning forward, one arm swept straight out across in front of her at knee height with a flat open hand, the other arm lifted behind her for balance, intense eyes.' + _T,
    'daiN': 'Long wide lunge after a long sweeping stroke: front knee bent, back leg stretched long, one arm stretched long and straight far out to the side at shoulder height with a flat open hand, the other arm drawn back, chin up, calm sharp eyes, hair and skirt still flowing.' + _T,
    'nhayN': 'Graceful leaping turn high in the air: legs split wide front and back, body turning in the air, one arm stretched up high, the other arm stretched out to the side, long hair and skirt flying in a wide swirl.' + _T,
    'xoeN': 'Proud finishing pose: standing tall, one arm raised straight up high above her head with the hand open as if showing something off, the other arm stretched out to the side, chin up, confident smile.' + _T,
    'quyN': 'Landing on one knee: one knee on the ground, one fingertip hand touching the ground, the other arm stretched out to the side, head up, confident smile, hair and skirt settling down.' + _T,
}
NGUOI = 'a chibi young woman dancer with long wavy dark auburn hair in a high bun, small golden crown, red headband, cream fur collar, dark bodice, red skirt with gold flame hem, bare empty hands'
SS = ' A smooth unarmed dance move. Bare hands, she holds nothing. Only her body, hair and clothes are drawn, nothing else, plain empty background, every frame a clean sharp pose, no motion blur, no smear, no light trails, no swoosh lines, no slash marks.'
DOAN = {'kn1_luu_ly': {
    'a': ('the', 'xoayN', 'she steps forward and rises onto the toes of one foot, opening one arm out to the side and lifting the other above her head as she starts to spin.', 8),
    'b': ('xoayN', 'thapN', 'she turns one full spin on her toes with her arm stretched out, skirt and hair opening like a flower, then sinks down into a long low lunge, one arm sweeping just above the floor.', 12),
    'c': ('thapN', 'ngaN', 'she rises out of the low lunge with one full turn, her arm sweeping from the floor up in a wide circle, ending with her back arched and the arm high behind her.', 12),
    'c2': ('thapN', 'ngaN', 'she pushes up from the floor to standing while her body turns around once on one foot; her loose hair and skirt follow the turn. She ends with her back arched, chest open, one hand raised behind her head. The air around her is completely empty.', 8),
    'd': ('ngaN', 'giamN', 'she whirls one more fast full turn with both arms opening wide, then stops dead, balanced on one leg with the other knee lifted, crossing her arms in front of her chest.', 12),
    'e': ('giamN', 'dungN', 'she stamps the lifted foot down hard on the floor, her body dropping a little with the impact, hair and skirt bouncing, arms staying crossed, then stands tall.', 8),
    'f': ('dungN', 'the', 'she calmly uncrosses her arms and relaxes into her usual standing stance.', 8)},
 'kn2_luot_con': {
    'a': ('the', 'buongN', 'she reaches one hand back over her shoulder, then drops down into a low crouch and sweeps that open hand down to the ground in front of her feet.', 8),
    'b': ('buongN', 'luotN', 'she springs up with a small light hop and lands in a wide sideways balancing stance, knees bent, arms opening out to the sides.', 8),
    'c': ('luotN', 'nghiengN', 'keeping her feet planted in the same wide stance, she sinks low and leans her whole body far to one side, one hand trailing down to brush the ground, the other arm swinging up behind her, hair streaming back.', 8),
    'd': ('nghiengN', 'luotN', 'keeping her feet planted in the same wide stance, she rises out of the deep lean and swings her arms across to balance on the other side, back to the wide balancing stance, hair streaming back.', 8),
    'e': ('luotN', 'latN', 'she crouches and springs up and backwards into a high backward somersault, curling up with her knees tucked to her chest.', 8),
    'f': ('latN', 'quyN', 'she finishes the backward somersault in the air, uncurls and lands softly on one knee with one hand touching the ground and the other arm stretched out to the side.', 8),
    'g': ('quyN', 'the', 'she rises calmly from one knee to her usual standing stance, brushing her hair back.', 8)},
 'kn2_tu_phuong': {
    'a': ('the', 'keoN', 'she twists her body away and swings one open hand far back behind her, the other arm pointing straight ahead, weight sinking onto the back leg.', 8),
    'b': ('keoN', 'nemN', 'she uncoils with a fast powerful whip of the whole body, the back arm sweeping forward across in front of her, stepping onto the front leg, hair and skirt whipping forward.', 8),
    'c': ('nemN', 'chayN', 'out of the follow-through she pushes off hard and breaks into a full speed sprint, leaning far forward.', 8),
    'd': ('chayN', 'chayN', 'she sprints at full speed, two long fast strides, arms pumping, leaning far forward, hair and ribbons streaming back, ending in the same stride as she started.', 8),
    'e': ('chayN', 'batN', 'from the sprint she leaps high into the air, one arm reaching straight up with the open hand, knees tucked, hair flying.', 8),
    'f': ('batN', 'nemN', 'high in the air she twists her whole body around and whips her raised arm forward across in front of her, then lands on the front leg in a deep follow-through.', 8),
    'g': ('chayN', 'truotN', 'from the sprint she drops onto one knee and slides far across the ground, leaning back, one arm reaching high up with the open hand.', 8),
    'h': ('truotN', 'the', 'she stops sliding, rises from her knee and settles proudly into her usual standing stance.', 8)},
 'kn3_ao_anh': {
    'a': ('the', 'tungN', 'she dips low and then springs up onto her toes, flinging one open hand straight up high to the sky, looking up.', 8),
    'b': ('tungN', 'muaN', 'still looking up, she lowers her raised arm into a graceful curve above her head and sways her hips into a slow desert dance.', 8),
    'c': ('muaN', 'muaN', 'slow sensual desert dance in place: her hips sway from one side to the other and back, her raised arm waves softly like smoke, ending exactly as she started.', 8),
    'd': ('muaN', 'buocN', 'she ends the dance with a smile and starts to walk forward calmly, one hand going to her hip.', 8),
    'e': ('buocN', 'buocN', 'she walks forward calmly and confidently, two relaxed steps, one hand on her hip, ending in the same stride as she started.', 8),
    'f': ('buocN', 'batN', 'from her walk she leaps high into the air, one arm reaching straight up with the open hand, knees tucked, hair flying.', 8),
    'g': ('batN', 'keoN', 'she lands softly and at once twists her body away, swinging one open hand far back behind her, the other arm pointing straight ahead, weight sinking onto the back leg.', 8),
    'h': ('keoN', 'nemN', 'she uncoils with a fast powerful whip of the whole body, the back arm sweeping forward across in front of her, stepping onto the front leg, hair and skirt whipping forward.', 8),
    'i': ('nemN', 'dungN', 'she slowly straightens up from the follow-through and crosses her arms proudly in front of her chest, chin up, confident smile.', 8),
    'j': ('dungN', 'the', 'she calmly uncrosses her arms and relaxes into her usual standing stance.', 8)},
 'kn4_kinh_nang': {
    'a': ('the', 'keoN', 'she twists her body away and swings one open hand far back and low behind her, the other arm pointing up ahead, weight sinking onto the back leg.', 8),
    'b': ('keoN', 'vutN', 'she uncoils with a fast powerful whip of the whole body, flinging the back arm overhand high forward and upward, stepping onto the front leg, eyes following up into the sky.', 8),
    'c': ('vutN', 'chiN', 'she pulls back into a wide firm stance and raises one open palm toward the sky ahead, the other hand gripping that wrist.', 8),
    'd': ('chiN', 'chiN', 'she holds the commanding stance, straining with focus: the raised arm trembles, her hair and skirt blow in a strong wind, ending exactly as she started.', 8),
    'e': ('chiN', 'quetN', 'still gripping her wrist she sweeps the open palm in a wide arc far out to one side, sinking into a low lunge, hair swinging.', 8),
    'f': ('quetN', 'chiN', 'she sweeps the open palm back across in a wide arc and rises again into the wide commanding stance.', 8),
    'g': ('chiN', 'chayN', 'she drops her arms and bursts forward into a fast sprint, leaning forward, hair flying back.', 8),
    'h': ('chayN', 'daN', 'from the sprint she leaps very high and kicks one leg straight up above her head in a flying high kick, body arched, hair and skirt flying.', 8),
    'i': ('daN', 'quyN', 'after the kick she tucks, falls back down and lands softly on one knee with one hand touching the ground and the other arm stretched out to the side.', 8),
    'j': ('quyN', 'the', 'she rises calmly from one knee to her usual standing stance, brushing her hair back.', 8)},
 'kn5_kiep_hoa': {
    'a': ('the', 'quyN', 'she sinks calmly down onto one knee and presses one open hand flat onto the sand, the other arm stretched out to the side, head up.', 8),
    'b': ('quyN', 'quyN', 'kneeling still with her hand pressed on the sand, a strong wind rises from the ground around her: her hair and skirt are blown upward and flutter, her eyes stay fixed ahead, ending exactly as she started.', 8),
    'c': ('quyN', 'keoN', 'she springs up from her knee and in the same motion twists her body away, swinging one open hand far back behind her, the other arm pointing ahead.', 8),
    'f': ('batN', 'dungN', 'she comes down from the leap, lands lightly on both feet, straightens up and crosses her arms proudly in front of her chest, chin up.', 8),
    'g': ('dungN', 'the', 'she calmly uncrosses her arms and relaxes into her usual standing stance.', 8)}}
DOAN['kn6_nhat_thuc'] = {
    'a': ('the', 'nguaN', 'she slowly straightens up, opens both arms a little away from her body with palms turned outward and tilts her face up to the sky, closing her eyes, her hair and skirt begin to float upward.', 8),
    'b': ('nguaN', 'nguaN', 'standing still with her face up to the sky and arms open, she takes one deep slow breath: chest rising and falling, her floating hair and skirt sway softly upward, ending exactly as she started.', 8),
    'c': ('nguaN', 'keoN', 'she snaps her eyes open, looks straight ahead and in one sharp motion twists her body away, swinging one open hand far back behind her, the other arm pointing ahead.', 8),
    'd': ('nemN', 'the', 'out of the follow-through she straightens up calmly and settles back into her usual proud standing stance, flicking her hair back.', 8)}
# 22/12 lần 2 (user: "mượt hơn, thiếu động tác, múa quanh nhảy múa giữa bầy quái"): 12 khung mỗi đoạn, thêm nhảy xoay, len lỏi qua 5 con. Bản 8 khung cũ: doan8/, lan30_8/.
DOAN['kn4_kim_tieu'] = {
    'a': ('the', 'ngonN', 'she drops forward into a fast low gliding step, one arm reaching forward with the index finger pointing up, the other arm sweeping back.', 12),
    'b': ('ngonN', 'quaDauN', 'she turns around once on the spot on her toes like a dancer, raising both hands up above her head. Her loose hair and skirt follow the turn. The air around her is completely empty.', 12),
    'c': ('quaDauN', 'catNguocN', 'she lowers one arm and stretches it straight out to the side at chest height while her feet step apart into a wide stance, hair and skirt swinging. The air around her is completely empty.', 12),
    'h': ('catNguocN', 'nhayN', 'she pushes off and springs high into a graceful leaping turn, legs splitting wide in the air, arms opening up and out, hair and skirt swirling.', 12),
    'i': ('nhayN', 'goiN', 'she comes down from the leap, lands softly and sinks straight into a deep low crouch, sweeping one flat hand across in front of her at knee height.', 12),
    'j': ('goiN', 'catNguocN', 'she pushes up from the crouch to standing while her body turns around once on one foot, then stretches one arm straight out to the side at chest height. Her loose hair and skirt follow the turn. The air around her is completely empty.', 12),
    'k': ('catNguocN', 'daiN', 'she turns around once more on one foot and steps into a long wide lunge, one arm stretched far out to the side. Her loose hair and skirt follow the turn. The air around her is completely empty.', 12),
    'f': ('daiN', 'xoeN', 'she draws her feet together, straightens up tall and raises one hand straight up high above her head, the other arm opening out to the side, confident smile.', 12),
    'g': ('xoeN', 'the', 'she lowers her raised arm and calmly settles back into her usual standing stance, flicking her hair back.', 12)}
QUAY = {'east': ' She starts and ends facing right.', 'south': ' She starts and ends facing the viewer.', 'north': ' Seen from behind at the start and the end.'}


def mot(don, doan, h, ban):
    dau, cuoi, mo, nk = DOAN[don][doan]; ra = f'{G}{don}/doan/{doan}/{h}_{ban}'
    if os.path.exists(f'{ra}/{nk:02d}.png'): return
    q = dict(description=mo + QUAY[h] + SS, frame_count=nk, first_frame_url=ai.tai_len(m.o_lon(dau, h)), last_frame_url=ai.tai_len(m.o_lon(cuoi, h)), direction=h, view='low top-down',
             subject_description=NGUOI, initial_pose='unarmed dance pose, empty hands', seed=300 + 7 * ban)
    for _ in range(40):
        t = ai.mcp('animate_image_pixminimax', q); j = re.search(r'job_id"?\W+([0-9a-f-]{36})', t)
        if j: break
        if 'validation' in t: raise SystemExit(t[:500])
        time.sleep(12)
    os.makedirs(ra, exist_ok=True); ai.cho_xong(j.group(1), ra + '/{:02d}.png', nk + 1); print(ra, flush=True)


def bang(don, doan, ra, K=2):
    d = f'{G}{don}/doan/{doan}'; ds = sorted(os.listdir(d)); n = DOAN[don][doan][3] + 1; W = Image.new('RGB', (n * 120 * K, len(ds) * 112 * K), (95, 110, 120))
    for j, x in enumerate(ds):
        for i in range(n): a = Image.open(f'{d}/{x}/{i:02d}.png').convert('RGBA').crop((28, 40, 148, 152)); a = a.resize((a.width * K, a.height * K), 0); W.paste(a, (i * 120 * K, j * 112 * K), a)
    W.save(ra); print(ra, ds)


def lam(don, bo):      # bo[h] = [(đoạn, bản, [khung])] -> lan30; thêm ảnh gốc đầu cuối
    mo_ = lambda p: Image.open(p).convert('RGBA')
    for h, b in bo.items():
        ra = f'{G}{don}/lan30/{h}'; os.makedirs(ra, exist_ok=True); [os.remove(f'{ra}/{f}') for f in os.listdir(ra)]
        L = [mo_(m.o_lon('the', h))] + [mo_(f'{G}{don}/doan/{d.split("~")[0]}/{v}/{k:02d}.png') for d, v, ks in b for k in ks] + [mo_(m.o_lon('the', h))]
        for i, a in enumerate(L): m.cn.khoi_lon(a).save(f'{ra}/{i:03d}.png')
        print(h, len(L))


BO = {}
# 1. Lưu Ly Vũ (22/12): bước lên xoay (a), xoay một vòng hạ tấn (b), đứng lên xoay (c2; bản c bị vẽ vòng đỏ), xoay vòng cuối rồi co chân khoanh tay (d), giậm gót (e), về thủ (f).
# Hướng lên: AI vẽ mặt khác khi xoay -> mượn khung xoay của hướng xuống / ngang (cùng nhân vật).
BO['kn1_luu_ly'] = {
    'east': [('a', 'east_11', [1, 2, 3, 4, 5, 6, 7, 8]), ('b', 'east_11', [1, 2, 3, 4, 5, 6, 7, 8, 10]), ('c2', 'east_12', [1, 2, 3, 4, 5, 6, 7, 8]), ('d', 'east_11', [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]), ('e', 'east_11', [1, 2, 3, 4] + [8] * 8), ('f', 'east_11', [1, 2, 3, 5, 8])],
    'south': [('a', 'south_11', [1, 2, 3, 4, 5, 6, 7, 8]), ('b', 'south_11', [1, 2, 3, 4]), ('b', 'east_11', [1]), ('b', 'south_11', [7, 8, 9, 10]), ('c2', 'south_11', [1, 2, 3, 4, 5, 6, 7, 8]), ('d', 'south_11', [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]), ('e', 'south_11', [1, 2, 3, 4] + [5, 6, 7, 8, 8, 8, 8, 8]), ('f', 'south_11', [1, 2, 3, 5, 8])],
    'north': [('a', 'north_11', [1, 2, 3, 4, 5, 6, 7, 8]), ('b', 'south_11', [4]), ('b', 'east_11', [1, 2]), ('b', 'south_11', [2]), ('b', 'north_11', [6, 7, 8, 9, 10]), ('c2', 'north_12', [1]), ('c2', 'south_11', [4, 5]), ('d', 'south_11', [6]), ('c2', 'south_11', [2]), ('c2', 'north_12', [6, 7, 8]),
              ('d', 'south_11', [6]), ('d', 'east_11', [1]), ('d', 'south_11', [1, 2, 3]), ('d', 'north_11', [6, 7, 8, 9, 10]), ('e', 'north_11', [1, 2, 3, 4, 5, 6, 7, 8, 8, 8, 8, 8]), ('f', 'north_11', [1, 2, 3, 5, 8])]}

# 2. Lướt Cồn (user chọn A 22/12): với tay ra sau rút tiêu, cúi đặt xuống cát (a), bật lên đứng lướt (b), nghiêng ôm cua hai lần (c d c d), đạp tiêu lộn ngược hai vòng (e f), quỳ đáp, đứng dậy (g).
# Hướng lên: đoạn d bị AI quay mặt lại -> dùng đoạn c chạy ngược.
_R = lambda n: list(range(1, n + 1))
BO['kn2_luot_con'] = {
    'east': [('a', 'east_11', _R(8)), ('b', 'east_11', _R(8)), ('c', 'east_11', _R(8)), ('d', 'east_11', _R(8)), ('c', 'east_11', [3, 4, 5, 6, 7, 8]), ('d', 'east_11', [2, 3, 4, 5, 6, 7, 8]),
             ('e', 'east_11', _R(8)), ('f', 'east_11', _R(8) + [8] * 4), ('g', 'east_11', _R(8))],
    'south': [('a', 'south_11', _R(8)), ('b', 'south_11', _R(8)), ('c', 'south_12', _R(8)), ('d', 'south_11', _R(8)), ('c', 'south_12', [3, 4, 5, 6, 7, 8]), ('d', 'south_11', [2, 3, 4, 5, 6, 7, 8]),
              ('e', 'south_11', _R(8)), ('f', 'south_11', _R(8) + [8] * 4), ('g', 'south_11', _R(8))],
    'north': [('a', 'north_12', _R(8)), ('b', 'north_11', _R(8)), ('c', 'north_11', _R(8)), ('c', 'north_11', [7, 6, 5, 4, 3, 2, 1, 1]), ('c', 'north_11', [3, 4, 5, 6, 7, 8]), ('c', 'north_11', [7, 6, 5, 4, 3, 2, 1]),
              ('e', 'north_11', _R(8)), ('f', 'north_11', _R(8) + [8] * 4), ('g', 'north_11', _R(8))]}

# 3. Ảo Ảnh Hoàng Sa: tung tiêu (a), múa (b c), đi tới (d e), bật bắt tiêu rơi (f), đáp vung tay ra sau (g), ném (h), khoanh tay nhìn thành sụp (i + giữ), về thủ (j).
# Bỏ: a north_11 (AI vẽ que lửa trong tay), h east_11 / south_11 (vệt cong đỏ), khung quay mặt lại ở d, h hướng lên.
_B3 = lambda h, rieng: [(d, rieng.get(d, h + '_11'), {'i': _R(8) + [8] * 4}.get(d, _R(8))) for d in 'abcdefghij']
BO['kn3_ao_anh'] = {'east': _B3('east', {'h': 'east_12'}), 'south': _B3('south', {'h': 'south_12'}), 'north': _B3('north', {'a': 'north_12', 'h': 'north_12'})}
BO['kn3_ao_anh']['north'][3] = ('d', 'north_11', [1, 2, 7, 8]); BO['kn3_ao_anh']['north'][7] = ('h', 'north_12', [1, 5, 6, 7, 8])

# 4. Kính Nắng: bỏ khung AI vẽ vệt cong ở đoạn ném (b), quét tay (e, f); a hướng lên bản 11 cô quay mặt lại nên dùng bản 12.
_C4 = {'east': {'b': ('east_11', [1, 5, 6, 7, 8]), 'e': ('east_12', _R(8)), 'f': ('east_12', _R(8))},
       'south': {'b': ('south_11', [1, 5, 6, 7, 8]), 'e': ('south_12', [1, 3, 4, 5, 6, 7, 8]), 'f': ('south_12', [1, 4, 5, 6, 7, 8])},
       'north': {'a': ('north_12', _R(8)), 'b': ('north_11', [1, 2, 5, 6, 7, 8]), 'e': ('north_12', _R(8)), 'f': ('north_12', _R(8))}}
BO['kn4_kinh_nang'] = {h: [(d,) + _C4[h].get(d, (h + '_11', _R(8))) for d in 'abcdefghij'] for h in ('east', 'south', 'north')}

# 2. Tứ Phương Tiếp Tiêu (user chọn A 22/12): không ghép thành một dải lan30 vì cô chạy vòng quanh bầy, hướng người đổi theo hướng chạy;
# chọn sẵn bản đẹp cho từng đoạn và từng hướng, ảnh động tự ghép theo nhịp. Bỏ các khung AI vẽ vệt cong (b east_12 khung 2-3, b north_11 khung 2-4, f north_11 khung 2-3).
_R8 = list(range(1, 9))
CHON2 = {'a': {'east': ('east_12', _R8), 'south': ('south_11', _R8), 'north': ('north_11', _R8)},
         'b': {'east': ('east_12', [1, 4, 5, 6, 7, 8]), 'south': ('south_12', [1, 2, 3, 5, 6, 7, 8]), 'north': ('north_11', [1, 5, 6, 7, 8])},
         'c': {h: (h + '_11', _R8) for h in HU}, 'd': {h: (h + '_11', _R8) for h in HU}, 'e': {h: (h + '_11', _R8) for h in HU},
         'f': {'east': ('east_11', _R8), 'south': ('south_12', _R8), 'north': ('north_11', [1, 4, 5, 6, 7, 8])},
         'g': {'east': ('east_11', _R8), 'south': ('south_11', _R8), 'north': ('north_12', _R8)}, 'h': {h: (h + '_11', _R8) for h in HU}}


def sach2():      # khung đã chọn -> kn2_tu_phuong/sach/<đoạn>/<hướng>/NN.png (cùng cách làm sạch như lan30), thêm the/<hướng>/00.png
    d0 = f'{G}kn2_tu_phuong/sach/'
    for doan, c in list(CHON2.items()) + [('the', {h: None for h in HU})]:
        for h, v in c.items():
            ra = f'{d0}{doan}/{h}'; os.makedirs(ra, exist_ok=True); [os.remove(f'{ra}/{f}') for f in os.listdir(ra)]
            L = [m.o_lon('the', h)] if v is None else [f'{G}kn2_tu_phuong/doan/{doan}/{v[0]}/{k:02d}.png' for k in v[1]]
            for i, p in enumerate(L): m.cn.khoi_lon(Image.open(p).convert('RGBA')).save(f'{ra}/{i:02d}.png')
    print('sach2 xong')



# 5. Vạn Thiên Kiếp Hỏa: quỳ chạm cát (a), bật dậy vung tay ra sau (c), rồi mượn đoạn ném / chạy / bật của Tứ Phương (kn2_tu_phuong/sach b c d e), đáp khoanh tay (f), về thủ (g).
# Bỏ đoạn b (gió thổi): AI vẽ thêm mây cát dính vào người.
CHON5 = {d: {h: (h + '_11', _R8) for h in HU} for d in 'acfg'}


def sach5():
    d0 = f'{G}kn5_kiep_hoa/sach/'
    for doan, c in CHON5.items():
        for h, v in c.items():
            ra = f'{d0}{doan}/{h}'; os.makedirs(ra, exist_ok=True); [os.remove(f'{ra}/{f}') for f in os.listdir(ra)]
            for i, k in enumerate(v[1]): m.cn.khoi_lon(Image.open(f'{G}kn5_kiep_hoa/doan/{doan}/{v[0]}/{k:02d}.png').convert('RGBA')).save(f'{ra}/{i:02d}.png')
    print('sach5 xong')


# 5 (mới). Nhật Thực: ngửa mặt (a), thở giữ dáng (b), bật mắt vung tay (c), ném (mượn kn2_tu_phuong/sach/b), về thủ (d).
# Hướng lên: AI cho cô quay mặt lại giữa đoạn a, c, d -> bỏ các khung đó.
CHON6 = {'a': {'east': ('east_12', _R8), 'south': ('south_11', _R8), 'north': ('north_12', [1, 2, 3, 8])},
         'b': {h: (h + '_11', _R8) for h in HU},
         'c': {'east': ('east_11', _R8), 'south': ('south_11', _R8), 'north': ('north_11', [1, 5, 6, 7, 8])},
         'd': {'east': ('east_11', _R8), 'south': ('south_11', _R8), 'north': ('north_12', [1, 5, 6, 7, 8])}}


def sach6():
    d0 = f'{G}kn6_nhat_thuc/sach/'
    for doan, c in CHON6.items():
        for h, v in c.items():
            ra = f'{d0}{doan}/{h}'; os.makedirs(ra, exist_ok=True); [os.remove(f'{ra}/{f}') for f in os.listdir(ra)]
            for i, k in enumerate(v[1]): m.cn.khoi_lon(Image.open(f'{G}kn6_nhat_thuc/doan/{doan}/{v[0]}/{k:02d}.png').convert('RGBA')).save(f'{ra}/{i:02d}.png')
    print('sach6 xong')

# 4 (mới). Kim Tiêu Vũ lần 2 (12 khung, đủ cả đoạn): b c j k dùng bản 13 (lời tả mới, không vệt chém); hướng lên a h f g bản 12 (bản 11 cô quay mặt lại), i hướng xuống bản 12 (bản 11 có vệt xanh).
_R12 = list(range(1, 13))
_K4 = {'east': {d: 'east_13' if d in 'bcjk' else 'east_11' for d in 'abchijkfg'},
       'south': {d: 'south_13' if d in 'bcjk' else ('south_12' if d == 'i' else 'south_11') for d in 'abchijkfg'},
       'north': {d: 'north_13' if d in 'bcjk' else ('north_11' if d == 'i' else 'north_12') for d in 'abchijkfg'}}
BO['kn4_kim_tieu'] = {h: [(d, _K4[h][d], _R12) for d in 'abchijkfg'] for h in HU}

if __name__ == '__main__':
    a = sys.argv
    if a[1] == 'gen':
        hs = a[4].split(',') if a[4] != 'x' else HU
        with ThreadPoolExecutor(18) as ex: list(ex.map(lambda v: mot(a[2], *v), [(d, h, int(b)) for b in a[5].split(',') for d in a[3].split(',') for h in hs]))
    elif a[1] == 'bang': bang(a[2], a[3], a[4])
    elif a[1] == 'dang':
        ds = a[2].split(',')
        with ThreadPoolExecutor(6) as ex: list(ex.map(m.dang, ds))
        if len(a) > 3: m.xem_dang(ds, a[3])
    elif a[1] == 'sach2': sach2()
    elif a[1] == 'sach5': sach5()
    elif a[1] == 'sach6': sach6()
    else: lam(a[1], BO[a[1]])
