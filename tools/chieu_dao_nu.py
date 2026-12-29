"""5 chiêu (phím 1-5) của Hỏa đại đao nữ Đan Hà: tạo dáng, gen chuyển động, chọn khung. Dùng lại máy của trượng nam (tools/chieu_truong_nam.py), chỉ đổi nhân vật, dáng, lời.
Cận chiến, oai, thanh, làm chủ lửa ("bảo cháy thì cháy, bảo tắt thì tắt"). Truyện: docs/truyen_nhan_vat/vung_hoa.md.
   python tools/chieu_dao_nu.py dang mucN,danhN [ảnh xem]   |   dang8 xoayN [ảnh xem]   |   gen kn1_hoa_sat a,b [hướng] [bản]   |   bang kn1_hoa_sat a <ảnh>   |   kn1_hoa_sat
1. Hoa Sắt (kn1_hoa_sat, user chọn phác B 20/12): nghề đánh hoa sắt: rạch đao xuống đất múc sắt nung, kiễng chân đánh lên cao cho nở vòm hoa lửa, xoay hai vòng lướt qua bầy dưới mưa sắt, đánh lên lần hai
   nở cây hoa khổng lồ, quay lưng thu đao. Đao luôn trong tay, xoay người bằng 8 hướng của dáng xoayN.
2. Cờ Lửa (kn2_co_lua, user chọn phác B 21/12): lưỡi đao bùng thành lá cờ phượng hoàng bằng lửa, quét một vòng trước mặt, vung ngược quét rộng hơn, rồi cắm đao dựng cờ: vòng lửa đẩy địch ra ngoài, cờ tự đứng lại giữ đất.
3. Niết Bàn (kn3_niet_ban, user chọn phác A của bảng tăng sức 21/12): vung đao dệt áo choàng lông phượng; gục khi còn áo thì tan thành tro, phượng hoàng bay lên, sống lại. Áo, cánh là lớp hình riêng (tools/vfx_niet_ban.py), ở đây chỉ có người.
4. Ráng Đỏ (kn4_rang_do, user chọn phác lần 2 C 21/12): giơ đao, sau lưng hiện mặt trời lặn và biển mây; bổ xuống, hất ngược, xoay quét: mỗi nhát một lưỡi đao mây bay xa; giơ đao cho mây tụ về lưỡi rồi chém xẻ đôi mặt trời. Trời mây: tools/vfx_rang_do.py.
5. Lạc Nhật (kn5_lac_nhat, user chọn 21/12, ý C của bảng phác chiêu 5 đao nam): hạ người, đao kéo sau lưng; cả cảnh thành biển hoàng hôn, người thành bóng đen; một nhát lướt qua địch; im lặng; mặt trời rơi xuống biển, vệt chém bùng lửa. Cảnh: tools/vfx_lac_nhat.py."""
import os, re, subprocess, sys; import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chieu_truong_nam as m
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
ai = m.ai
H8 = ('east', 'south-east', 'south', 'south-west', 'west', 'north-west', 'north', 'north-east'); HU = ('east', 'south', 'north')
m.G = 'gen_ai/don_moi/hoa_dai_dao_nu/'; m.GOC = open(m.G + 'cam_id.txt').read().strip()[:36]; m.THE = {}; m.TU = {}
m.GIU = (' Same young woman, same face, long wavy auburn red hair with a round top bun, small gold crown, red bows, white fur shoulders, black and red corset armour, dark red skirt with gold flame hem covering her thighs, same body size. '
         'Exactly one guandao, the same one: long dark pole, gold collar with red tassel, crimson flame-toothed blade, same length. Nothing on her back. Empty background, no fire, no effects.')
_T = ' The whole weapon from butt end to blade tip is completely inside the picture with empty margin, face uncovered, dignified.'
m.DANG = {
    'mucN': 'Scooping with the blade from the ground: deep low lunge, front knee bent, torso leaning forward, both hands holding the long pole slanted down in front of her, the crimson blade low, its tip touching the ground just ahead of her front foot, hair and skirt flowing back.' + _T,
    'danhN': 'Striking something high in the air: standing tall on the tips of her toes, back arched, both arms raised, both hands swinging the guandao up above her head, the pole steeply slanted, crimson blade at the highest point above and slightly ahead of her, chin lifted, eyes looking up at the blade, hair and skirt flying.' + _T,
    'xoayN': 'In the middle of a fast elegant spin: light on the ball of one foot, knees softly bent, both hands holding the long pole level at waist height, the guandao stretched out straight in front of her, crimson blade far forward, skirt and long hair fanning out wide around her.' + _T,
    # chiêu 2 Cờ Lửa
    'vungN': 'Winding up like the bearer of a huge heavy war banner: wide low stance, weight on the back leg, torso twisted back, both hands close together at the lower end of the long pole, the guandao resting back over her shoulder, pole slanted up and backwards, the crimson blade high behind her, skirt and hair flowing.' + _T,
    'giuongN': 'Lifting a war banner before planting it: standing tall with feet apart, both arms raised, both hands gripping the middle of the long pole held perfectly vertical in front of her shoulder, butt end lifted off the ground at knee height, crimson blade pointing straight up high above her head, chin up.' + _T,
    'camN': 'Standing tall and proud like a young commander, feet apart, the guandao planted perfectly upright on the ground right beside her, crimson blade straight up above her head, one hand holding the pole at shoulder height, the other arm stretched out pointing ahead with open palm, chin up, fierce eyes, hair and skirt flying in the wind.' + _T,
    'ketN': 'Final calm pose after the last strike: standing upright, feet close together, one hand holding the guandao slanted low behind her, the crimson blade near the ground behind her heel, the other hand resting in front of her waist, chin slightly lowered, eyes closed, hair settling.' + _T,
    'nhacN': 'The moment before planting the weapon: same stance, the same hand on the same side still holds the perfectly upright guandao, but the whole weapon is lifted high, its golden butt end hangs in the air at knee height, the holding hand is raised to head height, crimson blade straight up; the other hand is closed in a fist in front of her chest, shoulders raised.' + _T,
}
# chiêu 3 Niết Bàn
m.DANG.update({
    'goiN': 'Sweeping the weapon in a great circle above herself: light on her feet, one foot forward, the right arm raised, holding the middle of the pole above her head, the guandao lying level above her head and shoulders, the crimson blade on one side of her head and the golden butt end on the other side, the other arm stretched forward with an open palm, chest open, hair flying.' + _T,
    'khoacN': 'Opening an invisible royal cloak: standing tall and proud, chest open, chin up, feet apart, one hand holding the guandao slanted low out to the side, the blade near the ground away from her body, the other arm swept wide open to the other side with an open palm, hair flying back in a strong wind.' + _T,
    'gucN': 'Beaten: down on one knee, upper body sunk forward, head hanging low, eyes closed, one hand weakly holding the upright guandao whose butt end stands on the ground beside her for support, the other hand on the ground, long hair falling down.' + _T,
    'bayN': 'Reborn, floating in the air: body long and light, both legs straight and close together, toes pointing down, feet above the ground, one arm raised high and diagonal holding the middle of the guandao, crimson blade up, the other arm opened gracefully outward and down, chin up, eyes open and bright, hair and skirt floating upward.' + _T,
})
# chiêu 4 Ráng Đỏ
m.DANG['gioN'] = 'Calling down the evening sky with her weapon: standing tall on one leg, the other knee lifted high in front, back slightly arched, both hands gripping the pole high above her head, the guandao slanted backwards above her head, crimson blade at the upper back behind her, golden butt end pointing forward and up, chin raised, long hair and skirt flying.' + _T
# chiêu 5 Lạc Nhật
m.DANG['lacN'] = 'Gathering herself before one perfect cut: very low wide stance, front knee deeply bent, back leg stretched far behind, upper body leaning forward and twisted back, both hands on the pole at her hip, the guandao trailing far behind her, low and almost level, crimson blade furthest back near the ground, golden butt end pointing forward, head lowered, eyes closed, perfectly still.' + _T
m.DANG['catN'] = 'The frozen end of one perfect horizontal cut made while dashing forward: long low lunge, front knee bent, back leg stretched straight behind, both arms extended, the guandao swept out level and straight in front of her at chest height, crimson blade furthest forward, long hair, ribbons and skirt streaming straight behind her, eyes calm.' + _T
m.TU['nhacN'] = 'camN'
m.MAT = {'east': 'Her face stays in side profile looking to the right.', 'south': 'She faces the viewer, her face is never covered.', 'north': 'Seen from behind, her face is not visible.'}
m.NGUOI = 'a chibi young woman with long wavy auburn red hair, gold crown, white fur shoulders, black and red armour, red skirt with gold hem, holding one guandao with a crimson blade'
m.SACH = 'There is exactly one guandao, always the same length and shape. Only her body, clothes, hair and guandao exist: no fire, no light arcs, no trail, no smear, no ground, empty background.'
_N = 'She stays at the same spot in the picture, no ground is drawn, no motion lines. '
_E = {'east': ' She keeps facing right.', 'south': ' She keeps facing the viewer.', 'north': ' Seen only from behind the whole time, her face is never visible.'}
_CH = 'Slow even movement, every frame is a clean sharp pose, no swoosh. '
_D1 = {'a': ('the', 'mucN', 12, 'she sinks into a deep low lunge and lowers the guandao until its blade scrapes the ground in front of her.'),
       'b': ('mucN', 'danhN', 12, 'she scoops the blade up from the ground in one long rising swing, rising onto her toes until the blade is high above her head.'),
       'c': ('danhN', 'danhN', 8, 'she holds the raised pose on her toes, only hair, ribbons and skirt flutter.'),
       'd': ('danhN', 'xoayN', 8, 'she lowers the guandao from above until it is level in front of her at waist height, knees bending, skirt starting to fan out.'),
       'f': ('xoayN', 'danhN', 12, 'out of the spin she dips low and swings the guandao up from below, rising onto her toes until the blade is high above her head.'),
       'g': ('danhN', 'ketN', 12, 'she comes down from her toes, lowers the guandao behind her and stands calm and upright, closing her eyes.'),
       'h': ('ketN', 'ketN', 8, 'she stands still and breathes softly, only hair, ribbons and skirt sway.'),
       'i': ('ketN', 'the', 12, 'she opens her eyes and brings the guandao forward into her usual ready stance.')}
m.DOAN = {}; m.RIENG = {}
for _d, (_a, _b, _n, _x) in _D1.items():
    m.DOAN[('kn1_hoa_sat', _d)] = (_a, _b, _n, [])
    for _h in HU: m.RIENG[('kn1_hoa_sat', _d, _h)] = [_N + _x + _E[_h], _N + _CH + _x + _E[_h]]
_NH = {'east': 'right', 'south': 'the viewer', 'west': 'left', 'north': 'away'}; HD = {'e1': 'east', 'e2': 'south', 'e3': 'west', 'e4': 'north'}
for _d, _a, _b in (('e1', 'east', 'south'), ('e2', 'south', 'west'), ('e3', 'west', 'north'), ('e4', 'north', 'east')):
    m.DOAN[('kn1_hoa_sat', _d)] = (f'xoayN@{_a}', f'xoayN@{_b}', 8, [f'{_N}Graceful spin: with the guandao stretched out level in front of her, she turns her whole body smoothly from facing {_NH[_a]} to facing {_NH[_b]}, light quick steps, skirt and hair fanning out.'] * 2)
# bản 11-12 của a, b, d, f, g, i dính vệt vung do AI vẽ -> chia cú vung thành bước nhỏ (b1 xúc lên ngang, b2 ngang lên cao), lời "chậm, đều"; xoay: dùng thẳng 8 hướng của xoayN + góc giữa (x0..x7)
_C = 'Slow motion at constant slow speed, the weapon moves only a little and evenly in every frame, every frame is a clean sharp pose, no smear, no swoosh, no ring. No ground is drawn. '
_LB = 'We see only her back and the back of her head the whole time, she never turns, her face is never visible. '
for _d, _a, _b, _x, _y in (
        ('a1', 'the', 'mucN', 'she gently sinks into a deep low lunge while the guandao slowly tilts down in front of her until its blade touches the ground.', 'she gently sinks into a low lunge, her arms lowering the guandao in front of her body where it is hidden behind her.'),
        ('b1', 'mucN', 'xoayN', 'she slowly lifts the blade from the ground until the guandao is level in front of her at waist height, her body rising a little.', 'she slowly rises a little, lifting the guandao in front of her until its blade tip appears above her head.'),
        ('b2', 'xoayN', 'danhN', 'she slowly raises the level guandao upward in front of her until the blade is high above her head, rising onto her toes.', 'she slowly raises the guandao up above her head, tilting it to the right, rising onto her toes.'),
        ('g1', 'danhN', 'ketN', 'she slowly lowers the raised guandao in front of her down to her side, comes down from her toes and stands calm, closing her eyes.', 'she slowly lowers the raised guandao down to her right side and stands calm.'),
        ('i1', 'ketN', 'the', 'she slowly raises the guandao at her side and returns to her usual ready stance.', 'she slowly raises the guandao at her side and returns to her usual ready stance.')):
    m.DOAN[('kn1_hoa_sat', _d)] = (_a, _b, 8, [])
    for _h in HU: m.RIENG[('kn1_hoa_sat', _d, _h)] = [_C + (_LB + _y if _h == 'north' else _x + _E[_h])] + [_C + 'Tiny gentle steps. ' + (_LB + _y if _h == 'north' else _x + _E[_h])]
for _i, _h in enumerate(H8): m.DOAN[('kn1_hoa_sat', f'x{_i}')] = (f'xoayN@{_h}', f'xoayN@{H8[(_i + 1) % 8]}', 8, [_C + 'She turns her body and the level guandao together by a small angle, only one eighth of a turn, in one direction, short way around.'] * 2); HD[f'x{_i}'] = _h
# 2. Cờ Lửa: a lấy đà (vungN), b quét một (tới xoayN chếch trước 45 độ), quét hai = xoay ngược bằng x0..x7, d nhấc cờ, e cắm, c đứng giữ cờ, i về thủ. vungN ngang và lên đã lật gương (vungN/*_goc.png là bản gốc)
_TR = {'east': ('north-east', 'east'), 'south': ('south-east', 'south'), 'north': ('north-west', 'north')}
for _d, _a, _b, _x, _y in (
        ('a', 'the', 'vungN', 'she slowly steps into a wide low stance and brings the guandao back over her shoulder until the blade is high behind her.', 'she slowly steps into a wide low stance and brings the guandao back over her shoulder.'),
        ('b', 'vungN', 'xoayN@1', 'she slowly swings the guandao from behind her shoulder around to level in front of her at waist height, her torso untwisting.', 'she slowly lowers the guandao from her shoulder until it is level in front of her.'),
        ('d', 'xoayN@2', 'nhacN', 'she slowly pulls the level guandao back to her side while tilting it until it stands perfectly upright beside her, then lifts it.', 'she slowly pulls the guandao back to her side until it stands perfectly upright beside her, then lifts it.'),
        ('e', 'nhacN', 'camN', 'she slowly lowers the upright guandao until its butt end touches the ground, and stretches her other arm out to point ahead.', 'she slowly lowers the upright guandao until its butt end touches the ground, and stretches her other arm out to point ahead.'),
        ('c', 'camN', 'camN', 'she stands proudly still holding the planted upright guandao and pointing, only her long hair, ribbons and skirt flutter in the wind.', 'she stands proudly still holding the planted upright guandao, only her long hair, ribbons and skirt flutter in the wind.'),
        ('i', 'camN', 'the', 'she slowly lowers her pointing arm, takes the guandao off the ground and returns to her usual ready stance.', 'she slowly lowers her arm, takes the guandao off the ground and returns to her usual ready stance.')):
    m.DOAN[('kn2_co_lua', _d)] = (_a, _b, 8, [])
    for _h in HU: m.RIENG[('kn2_co_lua', _d, _h)] = [_C + (_LB + _y if _h == 'north' else _x + _E[_h])] + [_C + 'Tiny gentle movement. ' + (_LB + _y if _h == 'north' else _x + _E[_h])]
# 3. Niết Bàn: a vung đao lên, b khoác áo, c về thủ, d gục xuống, e gục hẳn, f vươn mình bay lên, g lơ lửng, i đáp xuống về thủ
for _d, _a, _b, _x, _y in (
        ('a', 'the', 'goiN', 'she slowly raises the guandao with one hand until it lies level above her head, her other arm stretching forward.', 'she slowly raises the guandao with one hand until it lies level above her head, her other arm opening.'),
        ('b', 'goiN', 'khoacN', 'she slowly lowers the guandao from above her head down to her side and sweeps the other arm wide open, chest open and proud.', 'she slowly lowers the guandao from above her head down to her side and sweeps the other arm wide open.'),
        ('c', 'khoacN', 'the', 'she slowly closes her open arm, raises the guandao and returns to her usual ready stance.', 'she slowly closes her open arm, raises the guandao and returns to her usual ready stance.'),
        ('d', 'the', 'gucN', 'exhausted, she slowly sinks down onto one knee, setting the guandao upright on the ground and leaning on it, her head dropping.', 'exhausted, she slowly sinks down onto one knee, setting the guandao upright on the ground and leaning on it, her head dropping.'),
        ('e', 'gucN', 'gucN', 'she kneels motionless, only her long hair and ribbons sway very gently.', 'she kneels motionless, only her long hair and ribbons sway very gently.'),
        ('f', 'gucN', 'bayN', 'she slowly lifts her head, rises from her knee, her body stretches long and floats up into the air, toes leaving the ground, raising the guandao high.', 'she slowly lifts her head, rises from her knee, her body stretches long and floats up into the air, raising the guandao high.'),
        ('g', 'bayN', 'bayN', 'she floats weightless in the air in the same pose, only her long hair, ribbons and skirt float gently.', 'she floats weightless in the air in the same pose, only her long hair, ribbons and skirt float gently.'),
        ('i', 'bayN', 'the', 'she slowly floats down, her feet touch the ground softly, and she lowers the guandao into her usual ready stance.', 'she slowly floats down, her feet touch the ground softly, and she lowers the guandao into her usual ready stance.')):
    m.DOAN[('kn3_niet_ban', _d)] = (_a, _b, 8, [])
    for _h in HU: m.RIENG[('kn3_niet_ban', _d, _h)] = [_C + (_LB + _y if _h == 'north' else _x + _E[_h])] + [_C + 'Tiny gentle movement. ' + (_LB + _y if _h == 'north' else _x + _E[_h])]
# 4. Ráng Đỏ: a giơ đao lên đầu, b bổ xuống ngang hông (nối b1 ngược của chiêu 1 tới sát đất), c giữ; các nhát còn lại dùng khung chiêu 1 (b1, b2, x0..x7, a1)
for _d, _a, _b, _x, _y in (
        ('a', 'the', 'gioN', 'she slowly raises the guandao with both hands above her head, blade tilting back behind her, and lifts one knee.', 'she slowly raises the guandao with both hands above her head and lifts one knee.'),
        ('b', 'gioN', 'xoayN', 'she slowly brings the guandao from above her head forward and down until it is level in front of her at waist height, her lifted foot stepping forward to the ground, knees bending.', 'she slowly brings the guandao from above her head down in front of her until only its blade tip is seen above her head, her lifted foot stepping to the ground.'),
        ('c', 'gioN', 'gioN', 'she holds the pose with the guandao above her head, only her long hair, ribbons and skirt flutter strongly in the wind.', 'she holds the pose with the guandao above her head, only her long hair, ribbons and skirt flutter strongly in the wind.')):
    m.DOAN[('kn4_rang_do', _d)] = (_a, _b, 8, [])
    for _h in HU: m.RIENG[('kn4_rang_do', _d, _h)] = [_C + (_LB + _y if _h == 'north' else _x + _E[_h])] + [_C + 'Tiny gentle movement. ' + (_LB + _y if _h == 'north' else _x + _E[_h])]
# 5. Lạc Nhật: a hạ người kéo đao, c giữ (chờ), e giữ sau nhát chém, g thu đao đứng thẳng nhắm mắt; về thủ dùng i1 của chiêu 1
for _d, _a, _b, _x, _y in (
        ('a', 'the', 'lacN', 'she slowly sinks into a very low wide stance while the guandao swings gently back until it trails low behind her, then she closes her eyes.', 'she slowly sinks into a very low wide stance while the guandao swings gently back until it trails low behind her.'),
        ('c', 'lacN', 'lacN', 'she stays perfectly still in the low stance, only her long hair, ribbons and skirt sway softly in the wind.', 'she stays perfectly still in the low stance, only her long hair, ribbons and skirt sway softly in the wind.'),
        ('e', 'catN', 'catN', 'she stays perfectly still in the long lunge with the guandao stretched out, only her long hair, ribbons and skirt slowly settle and sway.', 'she stays perfectly still in the long lunge with the guandao stretched out in front of her, only her long hair, ribbons and skirt slowly settle and sway.'),
        ('g', 'catN', 'ketN', 'she slowly rises from the lunge, her feet come together, she lowers the guandao behind her and stands calm and upright, closing her eyes.', 'she slowly rises from the lunge, her feet come together, she lowers the guandao down to her side and stands calm and upright.')):
    m.DOAN[('kn5_lac_nhat', _d)] = (_a, _b, 8, [])
    for _h in HU: m.RIENG[('kn5_lac_nhat', _d, _h)] = [_C + (_LB + _y if _h == 'north' else _x + _E[_h])] + [_C + 'Tiny gentle movement. ' + (_LB + _y if _h == 'north' else _x + _E[_h])]
_o = m.o_lon


def o_lon(ten, h):      # ten@huong: lấy dáng ở hướng khác (xoay người)
    if '@' in ten: ten, k = ten.split('@'); h = _TR[h][int(k) - 1] if k in '12' else k
    return _o(ten, h)


m.o_lon = o_lon


def dang8(ten):
    i = open(f'{m.G}dang/{ten}/id.txt').read().strip(); t = ai.mcp('get_character', dict(character_id=i, include_preview=False))
    for h in H8:
        u = re.search(r'\b' + h + r': (https://\S+)', t); subprocess.run(['curl', '-s', '-L', u.group(1), '-o', f'{m.G}dang/{ten}/{h}.png'])


def xem8(ten, ra, K=2):
    W = Image.new('RGB', (8 * 112 * K, 112 * K), (95, 110, 120))
    for i, h in enumerate(H8): a = Image.open(f'{m.G}dang/{ten}/{h}.png').convert('RGBA'); a = a.resize((a.width * K, a.height * K), 0); W.paste(a, (i * 112 * K, 0), a)
    W.save(ra)


def lam(don, bo):      # bo[h] = [(đoạn, bản, [khung])] -> lan30; thêm ảnh gốc đầu cuối
    mo_ = lambda p: Image.open(p).convert('RGBA')
    for h, b in bo.items():
        ra = f'{m.G}{don}/lan30/{h}'; os.makedirs(ra, exist_ok=True); [os.remove(f'{ra}/{f}') for f in os.listdir(ra)]
        L = [mo_(_o('the', h))] + [mo_(f'{m.G}{"kn1_hoa_sat" if d[0] == "x" or (don == "kn4_rang_do" and d in ("b1", "b2", "a1")) or (don == "kn5_lac_nhat" and d == "i1") else don}/doan/{d}/{v}/{k:02d}.png') for d, v, ks in b for k in ks] + [mo_(_o('the', h))]
        for i, a in enumerate(L): m.cn.khoi_lon(a).save(f'{ra}/{i:03d}.png')
        print(h, len(L))


# 1. Hoa Sắt (bản 2, user: "cảm giác chém chưa đã"): 0 gốc, 1-6 hạ đao, 7-11 rạch đất, 12-21 hất sắt nung lên, 22-25 giữ (vòm hoa một), 26-27 lấy đà, 28-32 BỔ XUỐNG, 33-36 khựng, 37-41 HẤT NGƯỢC, 42-45 khựng,
# 46-50 thu đao ngang, 51-82 QUÉT VÒNG hai lượt, 83-86 khựng, 87-90 chúi xuống, 91-93 dồn sức, 94-98 HẤT LỚN, 99-106 giữ (cây hoa khổng lồ), 107-112 hạ đao, 113-120 đứng lặng, 121-127 về thủ, 128 gốc
XOAY = [('x0', 'east_11', 0), ('x0', 'east_11', 5), ('x0', 'east_11', 8), ('x1', 'south-east_12', 7), ('x2', 'south_11', 0), ('x2', 'south_11', 7), ('x2', 'south_11', 8), ('x3', 'south-west_12', 4),
        ('x4', 'west_12', 0), ('x4', 'west_12', 7), ('x4', 'west_12', 8), ('x5', 'north-west_12', 6), ('x6', 'north_11', 0), ('x6', 'north_11', 3), ('x6', 'north_11', 8), ('x7', 'north-east_12', 5)]


def _bo1(h, a1, b1, b1k, b2, b2k, b2d, g1, g1k, i1, i1k, c, hh):
    k0 = {'east': 0, 'south': 4, 'north': 12}[h]; v = lambda b: f'{h}_{b}'; LEN = [('b1', v(b1), b1k), ('b2', v(b2), b2k)]; hoi = [('c', v(c), list(range(1, 9)))]
    LEN2 = [('b1', v(b1), [3, 6]), ('b2', v(b2), [3, 5, 7])]; g = lambda ks: ('c', v(c), ks)
    return [('a1', v(a1[0]), a1[1]), ('b1', v(b1), [0, 1, 1, 2, 2])] + LEN + [g([1, 2, 3, 4, 5, 6]), ('b2', v(b2), [6, 4]), ('b1', v(b1), [6, 3, 1, 0, 1, 0, 1])] + LEN2 + [g([1, 2, 3, 4]), ('b2', v(b2), b2d)] + \
        [(d, x, [k]) for d, x, k in [XOAY[(k0 + i) % 16] for i in range(32)]] + [('b2', v(b2), [0, 1, 0, 1]), ('b1', v(b1), [5, 3, 2, 0, 0, 1, 0])] + LEN2 + hoi + [('g1', v(g1), g1k), ('h', v(hh), list(range(1, 9))), ('i1', v(i1), i1k)]


BO = {'kn1_hoa_sat': {'east': _bo1('east', (13, [2, 3, 4, 5, 6, 7]), 11, [3, 4, 6], 13, [2, 3, 4, 5, 6, 7, 8], [6, 5, 4, 3, 2], 13, [2, 3, 4, 5, 6, 8], 14, [1, 2, 3, 4, 5, 6, 7], 12, 12),
                      'south': _bo1('south', (13, [1, 2, 3, 4, 6, 8]), 11, [3, 4, 6], 13, [1, 2, 3, 4, 5, 6, 8], [6, 5, 4, 3, 1], 13, [2, 3, 4, 5, 6, 8], 11, [1, 2, 3, 4, 5, 6, 7], 12, 12),
                      'north': _bo1('north', (11, [3, 4, 5, 6, 7, 8]), 11, [2, 3, 5], 11, [2, 3, 4, 5, 6, 7, 8], [6, 5, 4, 3, 2], 11, [1, 2, 3, 4, 5, 7], 11, [2, 3, 4, 5, 6, 7, 8], 12, 11)}}
# 2. Cờ Lửa (bản 2, user: "pvp thực tế làm gì có đoạn giữ cờ"): 0 gốc, 1-6 lùi thế vác đao, 7-8 ghìm (cờ bùng ra), 9 vặn người, 10-17 QUÉT MỘT (trước -112 độ tới +45), 18-21 khựng, 22-39 QUÉT HAI ngược chiều 405 độ,
# 40-42 khựng, 43-48 nhấc cờ, 49 ghìm, 50-52 CẮM, 53-55 khựng, 56-59 đứng, 60-65 rút đao về thủ (cờ lửa tự đứng lại), 66 gốc
def _bo2(h, a, d, i):
    k0 = {'east': 0, 'south': 4, 'north': 12}[h]; v = lambda b: f'{h}_{b}'; x = lambda n: (lambda q: (q[0], q[1], [q[2]]))(XOAY[(k0 + n) % 16])
    return [('a', v(a[0]), a[1]), ('a', v(a[0]), [7, 8]), ('b', v(12), [1])] + [x(n) for n in range(-5, 3)] + [x(2)] * 4 + [x(n) for n in range(1, -17, -1)] + [x(0)] * 3 + \
        [('d', v(d[0]), d[1] + [8]), ('e', v(11), [0, 1, 2, 4, 8, 8, 8]), ('c', v(11), [1, 2, 3, 4]), ('i', v(i[0]), i[1])]


BO['kn2_co_lua'] = {'east': _bo2('east', (12, [2, 3, 4, 5, 6, 7]), (11, [2, 3, 4, 5, 6, 7]), (11, [3, 4, 5, 6, 7, 8])),
                    'south': _bo2('south', (11, [1, 2, 4, 5, 6, 7]), (11, [1, 2, 3, 4, 5, 6]), (12, [2, 4, 5, 6, 7, 8])),
                    'north': _bo2('north', (12, [3, 4, 5, 6, 7, 8]), (11, [1, 2, 3, 4, 5, 6]), (12, [2, 4, 5, 6, 7, 8]))}
# 3. Niết Bàn: 0 gốc, 1-4 đưa đao lên, 5 ghìm, 6-10 hạ đao dang tay khoác áo, 11-12 đứng, 13-17 về thủ, 18 (đánh J, trúng đòn: vẽ riêng), 19-24 gục xuống, 25-32 gục (hóa tro), 33-38 vươn lên, 39-46 lơ lửng, 47-53 đáp xuống, 54 gốc
def _bo3(h, a, b, c, d, f, g, i): v = lambda k: f'{h}_{k}'; return [('a', v(a[0]), a[1]), ('b', v(b[0]), b[1] + [8, 8]), ('c', v(c[0]), c[1] + [8]), ('d', v(d[0]), d[1]), ('e', v(11), [1, 2, 3, 4, 5, 6, 7, 8]), ('f', v(f[0]), f[1]), ('g', v(g), [1, 2, 3, 4, 5, 6, 7, 8]), ('i', v(i[0]), i[1])]


BO['kn3_niet_ban'] = {'east': _bo3('east', (11, [1, 2, 3, 4, 8]), (12, [1, 2, 3, 4, 6]), (12, [1, 2, 3, 4, 6]), (12, [3, 4, 5, 6, 7, 8]), (11, [2, 3, 4, 5, 6, 8]), 12, (12, [1, 2, 3, 4, 5, 6, 8])),
                      'south': _bo3('south', (11, [1, 2, 3, 4, 8]), (11, [1, 2, 3, 4, 5]), (12, [1, 2, 3, 4, 5]), (12, [1, 2, 3, 4, 6, 8]), (11, [3, 4, 5, 6, 7, 8]), 11, (11, [1, 2, 3, 4, 5, 6, 8])),
                      'north': _bo3('north', (11, [1, 2, 3, 4, 6]), (11, [1, 2, 3, 4, 5]), (11, [3, 4, 5, 6, 7]), (11, [1, 4, 5, 6, 7, 8]), (12, [3, 4, 5, 6, 7, 8]), 12, (11, [1, 2, 3, 4, 5, 6, 8]))}
# 4. Ráng Đỏ: 0 gốc, 1-5 giơ đao, 6-7 ghìm, 8-13 BỔ XUỐNG (lưỡi mây 1 bay ở 11), 14-15 khựng, 16-20 HẤT NGƯỢC (lưỡi 2 ở 19), 21-22 khựng, 23-25 hạ ngang, 26-41 XOAY MỘT VÒNG (lưỡi 3 ở 41), 42-43 khựng,
# 44-47 lùi lại giơ đao, 48-55 ghìm (mây tụ về lưỡi), 56-61 CHÉM LỚN (59: xẻ đôi mặt trời), 62-64 khựng, 65-70 về thủ, 71 gốc
def _bo4(h, a, b1, b2, b2k, xuong, len2, a1):
    k0 = {'east': 0, 'south': 4, 'north': 12}[h]; v = lambda b: f'{h}_{b}'; x = lambda n: (lambda q: (q[0], q[1], [q[2]]))(XOAY[(k0 + n) % 16]); V1, V2 = v(b1), v(b2)
    return [('a', v(11), a), ('c', v(11), [1, 2])] + xuong + [('b1', V1, [6, 3, 1]), ('b1', V1, [0, 1]), ('b1', V1, [3, 6]), ('b2', V2, [3, 5, 7]), ('b2', V2, [8, 7]), ('b2', V2, [6, 4, 2])] + [x(n) for n in range(16)] + [('b', v(11), [8, 8])] + \
        len2 + [('c', v(11), [1, 2, 3, 4, 5, 6, 7, 8])] + xuong + [('b1', V1, [6, 3, 0]), ('b1', V1, [0, 1, 0]), ('a1', v(a1[0]), a1[1])]


BO['kn4_rang_do'] = {'east': _bo4('east', [1, 2, 3, 4, 5], 11, 13, 0, [('b2', 'east_13', [7, 5, 3])], [('b2', 'east_13', [4, 7]), ('a', 'east_11', [3, 4])], (13, [7, 6, 5, 4, 3, 2])),
                     'south': _bo4('south', [1, 2, 3, 4, 5], 11, 13, 0, [('b', 'south_11', [1]), ('b2', 'south_13', [6, 3])], [('b2', 'south_13', [4, 7]), ('a', 'south_11', [3, 4])], (13, [8, 6, 4, 3, 2, 1])),
                     'north': _bo4('north', [1, 2, 3, 4, 5], 11, 11, 0, [('b', 'north_12', [2, 4, 6])], [('b', 'north_12', [5, 3]), ('a', 'north_11', [2, 3])], (11, [8, 7, 6, 5, 4, 3]))}
# 5. Lạc Nhật: 0 gốc, 1-6 hạ người kéo đao, 7-14 chờ (mắt nhắm), 15 NHÁT CHÉM (lướt qua địch), 16-23 đứng im, 24-31 thu đao đứng dậy, 32-38 về thủ, 39 gốc
def _bo5(h, a, i1): v = lambda b: f'{h}_{b}'; N = list(range(1, 9)); return [('a', v(a[0]), a[1]), ('c', v(11), N), ('e', v(11), [0] + N), ('g', v(11), N), ('i1', v(i1[0]), i1[1])]


BO['kn5_lac_nhat'] = {'east': _bo5('east', (13, [1, 2, 3, 5, 7, 8]), (14, [1, 2, 3, 4, 5, 6, 7])), 'south': _bo5('south', (11, [1, 2, 3, 4, 6, 8]), (11, [1, 2, 3, 4, 5, 6, 7])), 'north': _bo5('north', (11, [1, 2, 3, 4, 6, 8]), (11, [2, 3, 4, 5, 6, 7, 8]))}
if __name__ == '__main__':
    a = sys.argv
    os.makedirs(m.G + 'dang/the', exist_ok=True)
    for h in HU:
        if not os.path.exists(f'{m.G}dang/the/{h}.png'): Image.open(f'{m.G}goc_{h}.png').save(f'{m.G}dang/the/{h}.png')
    if a[1] == 'gen':
        don, ds = a[2], a[3].split(','); hs = a[4].split(',') if len(a) > 4 else list(HU); bs = [int(x) for x in a[5].split(',')] if len(a) > 5 else [11, 12]; mat = m.MAT
        for nhom in ([d for d in ds if d not in HD], [d for d in ds if d in HD]):
            if not nhom: continue
            m.MAT = {h: '' for h in H8} if nhom[0] in HD else mat
            with ThreadPoolExecutor(16) as ex: list(ex.map(lambda v: m.mot(don, *v), [(d, h, b) for d in nhom for h in ([HD[d]] if d in HD else hs) for b in bs]))
    elif a[1] == 'bang': m.bang(a[2], a[3], a[4])
    elif a[1] == 'dang':
        ds = a[2].split(',')
        with ThreadPoolExecutor(6) as ex: list(ex.map(m.dang, ds))
        if len(a) > 3: m.xem_dang(ds, a[3])
    elif a[1] == 'dang8': dang8(a[2]); xem8(a[2], a[3])
    else: lam(a[1], BO[a[1]])
