"""Mỗi người một kiểu dáng đồ RIÊNG (user chê 29/12: "ai cũng mũ trùm áo choàng, giống y nhau"). Tên vẫn theo vùng, chỉ kiểu dáng khác.
   Bản phác: edit_image_pixen, 1 lượt một hình, ô 112x112 (cắt từ 16,0 của ô 144).
   PIXELLAB_KHOA=3 python tools/do_rieng.py phac <người,...|het> <bậc,...> <seed>   -> gen_ai/trang_bi/do_rieng/<người>/<bậc>_<seed>.png
   python tools/do_rieng.py bang <ra.png> <bậc> <seed> [K]"""
import os, sys; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image
import do_vung as d, giap_ve as g
D = 'gen_ai/trang_bi/do_rieng/'; HET = [n for v in d.HET for n in d.HET[v]]; X0, C = 16, 112
# người: {bậc: (mũ, áo)}
R = {      # bậc 6: (mũ, áo)
 'kim_giao': {6: ('a pointed steel war helmet with golden ribs, a thin spike and a red tassel on top, a neck guard of small steel plates', 'bulky square lamellar armour of dark gunmetal plates laced with red cords, flat square shoulder plates, a golden lion face belt buckle, two broad armour flaps to the shins, no cape')},
 'kim_kiem': {6: ('a neat fan of slim golden sword shaped hairpins spread like sun rays behind the hair bun', 'pure white silk with thin pale gold lines, slim high collar bodice, long flowing skirt, one long airy white silk scarf that floats in an arch behind her back and winds around both arms, no armour, no cape')},
 'kim_giao_nu': {6: ('a small golden phoenix crown with two long thin striped pheasant tail feathers that curve far backwards', 'crimson armour of a lady general with golden scales, a golden cloud shaped collar on the shoulders, a broad golden belt, hanging crimson armour panels, crimson trousers in white boots, no cape')},
 'moc_cung': {6: ('a dark green cloth band tied around his messy hair with one long golden pheasant feather at the side', 'forest hunter clothes: a short shaggy shoulder cape of layered green leaves that ends at the elbows, a brown leather vest with golden studs and a diagonal chest strap, baggy brown trousers tied with cords at the shins')},
 'moc_gay_nam': {6: ('a wide shallow round hat woven from golden bamboo with a green jade disc on top', 'wandering martial monk clothes: a tea brown robe under a deep green sash cloth with golden lines draped diagonally over one shoulder, a long necklace of big round wooden beads, white shin wraps')},
 'moc_cung_nu': {6: ('a round wreath of pink and white blossoms with green leaves on her head', 'a short fitted jade green jacket with a pink collar, a knee long skirt of layered green petals with pink tips, dark green leggings, embroidered green boots, no cape')},
 'moc_gay': {6: ('a slim emerald green Vietnamese turban ring with golden edges, close around the head', 'a slim Vietnamese ao dai: a long emerald silk tunic with a high collar and side slits, golden lotus embroidery climbing up from the hem, over wide white silk trousers')},
 'thuy_truong': {6: ('a small golden king crown with a flat dark blue board on top and short strings of white pearls at the front and the back', 'the robe of a young sea king: deep navy blue silk with a big golden dragon curling over the chest, enormous wide sleeves with turquoise wave borders, a broad white jade belt, no armour, no cape')},
 'thuy_quat_nam': {6: ('a slim upright sapphire blue and silver plate crown around the top knot with two very long thin blue ribbons', 'a slim pure white robe under a long open sleeveless ice blue overcoat, a dark blue ink painting of mountains along the hem, a jade pendant with a long blue tassel at the belt, no armour')},
 'thuy_truong_nu': {6: ('one large thin silver ring like a full moon standing upright behind the head, fixed to the hair bun, with small hanging pearls', 'a moon priestess gown: a midnight indigo bell shaped dress with silver stars, a short pointed silver shoulder capelet, long bell shaped sleeves')},
 'thuy_quat': {6: ('one big open coral pink peony blossom at the side of the hair bun with long strings of pearls hanging behind the ear', 'a court dancer dress: an aqua turquoise high waisted gown with a coral pink sash and extremely long white water sleeves hanging from both hands almost to the ground')},
 'hoa_dai_dao': {6: ('a broad scarlet cloth band wrapped around his forehead with an iron plate, the spiky hair stands out above it, two torn tails', 'a bandit king outfit: orange tiger fur with black stripes worn diagonally over one shoulder and around the waist, black plate armour on one arm only, a golden beast face belt buckle, black baggy trousers')},
 'hoa_tieu4_nam': {6: ('a wide low conical black straw hat with a red cord, the eyes stay visible under the brim, the black mask stays', 'a masked assassin outfit: a narrow charcoal black suit crossed by brown leather belts with golden buckles and pouches, dark red shin wraps, one very long scarlet scarf flying far behind the neck')},
 'hoa_dai_dao_nu': {6: ('a golden war diadem shaped like one upright blazing flame above the forehead with a ruby', 'a fire captain uniform: a fitted scarlet long coat with a high collar and golden buttons, one big golden shoulder guard on one side only, coat tails with flame shaped tips, black trousers, high black boots, no cape')},
 'hoa_tieu4': {6: ('a sheer amber orange veil over the back of her hair down to the waist, held by a row of golden coins across the forehead', 'a desert dancer noble: a long sleeved amber silk tunic, wide puffy wine red trousers gathered at the ankles, a belt of golden coins, a broad turquoise jewel collar')},
 'tho_riu': {6: ('a bronze head band with an upright fan of cream and brown bird feathers behind it, his front hair stays visible', 'an ancient Vietnamese Dong Son warrior: a round bronze chest plate like a bronze drum face with a star in the middle and rings, terracotta red cloth, bronze arm rings, a kilt of terracotta strips with bronze bells')},
 'tho_dan_nam': {6: ('a slim jade and gold hairpin through the bun wrapped in black silk with two long black silk tails', 'a wandering music master: loose layered cream robes under a long open ink brown coat that hangs from the shoulders, a golden mountain landscape painted along the hem, a jade pendant, no armour')},
 'tho_riu_nu': {6: ('a broad bronze diadem on the forehead with short flat rays standing up like a rising sun', 'massive rounded bronze armour like a tortoise shell: two very big round shoulder shells, a thick round chest plate, a wide skirt of six sided bronze plates with ochre edges, heavy gauntlets, no cape')},
 'tho_dan_nu': {6: ('a golden phoenix court crown with jade green enamel and long bead strings hanging down to the shoulders on both sides', 'an imperial court gown: golden yellow silk with jade green borders, a very wide bell shaped skirt to the ground, a big layered cloud shaped collar, two long embroidered front panels, very wide sleeves')},
}
def loi(ng, b):
    mu, ao = R[ng][b]; nu = g is None or ng in ('kim_kiem', 'kim_giao_nu', 'moc_cung_nu', 'moc_gay', 'thuy_truong_nu', 'thuy_quat', 'hoa_dai_dao_nu', 'hoa_tieu4', 'tho_riu_nu', 'tho_dan_nu'); O, c = ('She', 'her') if nu else ('He', 'his')
    t = (f'Costume change of this chibi character. The big round chibi head, {c} face, big eyes, bangs, side hair, {TOC(ng)}, skin, short small body, height, pose and three quarter viewing angle stay exactly the same as in the image, the head keeps being almost half of the body height. '
         f'Only the clothes and the hair ornament change. New headwear on top of the hair: {mu}. New clothes, fully covered: {ao}. Remove the old crown, ribbons, fur and old costume. Ancient Vietnamese and Chinese wuxia style, noble and serious. '
         'Crisp clean pixel art, bold clear shapes, smooth flat shading with few colours, thin dark outline, no noise, no weapon, no text.'); assert len(t) < 2000; return t
# Bản theo TRUYỆN VÙNG (user 29/12: "mỗi thiết kế trang phục phải theo cốt truyện ở khu vực đó"; docs/truyen_nhan_vat/vung_<x>.md)
GIU = 'his present headwear and ribbons stay exactly as they are'
T = {
 # Kim. Kiếm nam: người giữ Kiếm Trủng (bóng kiếm vàng); mũ đã duyệt giữ nguyên, Lân Giáp bậc 3 giữ nguyên
 'kim_kiem_nam': {1: (GIU, 'a grave keeper robe: plain light grey cloth to the shins with a worn dark hem, a black sash, a short dark grey scarf around the neck, no cape'),
  2: (GIU, 'a black padded vest with light grey fur edges and a silver sword shaped clasp over a white robe to the shins, black bracers, no cape'),
  4: (GIU, 'a long straight robe split in two colours, the left half pure white and the right half deep black, with one golden plum blossom branch embroidered across the chest and the hem, a golden belt, no cape, no armour'),
  5: (GIU, 'a long deep black robe with pale golden shadows of upright swords standing all along the hem, wide straight sleeves, a high golden collar, no cape'),
  6: (GIU, 'a long black war robe with a mountain of golden swords embroidered rising from the hem, a chest guard and shoulder guards made of overlapping narrow golden sword blades, crimson lining, long split coat tails, no cape')},
 # Kiếm nữ: Băng Hồ, chim én, hồng mai, băng gương, sen kiếm
 'kim_kiem': {1: ('a simple white silk ribbon bow with a tiny golden pin at the hair bun', 'a plain white practice dress with a pale blue sash and narrow sleeves, no cape'),
  2: ('a slim silver forehead chain with one ice blue drop gem', 'a short white jacket with fluffy white fur edges over a long pale blue skirt, a silver belt, no cape'),
  3: ('a silver swallow shaped hairpin with two long thin forked tails', 'a light silver breastplate with a high collar over an ice blue dress, a long white coat back that ends in two pointed swallow tails, no cape'),
  4: ('a small golden branch with red plum blossoms at the hair bun', 'a snow white gown with a big red plum blossom branch embroidered up the skirt, a red sash and red inner sleeves, golden edges, no armour, no cape'),
  5: ('a small upright crown of clear pale blue ice crystals', 'a gown like a cracked ice mirror: pale blue and white facets, shoulder guards of sharp clear ice crystals, a long pointed skirt with silver edges, no cape'),
  6: R['kim_kiem'][6]},
 # Giáo nam: lính Thành Lũy, tua đỏ, cờ thêu rồng, đuốc trên tường
 'kim_giao': {1: ('a rough red cloth band around the forehead', 'a new soldier outfit: a thick padded grey brown jacket, a straw rope belt, baggy trousers with leg wraps, cloth shoes, no cape'),
  2: ('a small round iron soldier hat with a narrow brim and a short red tassel on top', 'a navy blue padded soldier coat with a white fur collar and one square iron chest plate held by leather straps, dark boots, no cape'),
  3: ('a pointed dark iron helmet with a red tassel on top and a neck guard of small iron plates', 'a heavy coat of small dark iron plates laced with red cords, flat square shoulder plates, a broad leather belt, no cape'),
  4: ('an open steel helmet with a golden brow plate and a tall stiff red horsehair brush', 'polished steel plate armour with a navy blue war banner with a golden dragon wrapped around the waist like a long skirt, golden belt, no cape'),
  5: ('a thick black fur hat with a golden plate in front', 'a commander coat for the snow wall: a long heavy navy blue coat with a very thick black fur collar and fur cuffs, a round steel mirror plate on the chest, a red belt, no cape'),
  6: ('a golden war helmet with a small dragon head crest in front and a tall flowing red plume', 'dark iron armour with one long golden dragon coiled around the chest and over one shoulder, big square golden edged shoulder plates, a row of eight red tassels hanging from the belt, no cape')},
 # Giáo nữ: trạm gác Tuyết Lĩnh, học võ từ hạc, ưng, công, nhạn
 'kim_giao_nu': {1: ('one white crane feather tied to the hair bun with a blue cord', 'a mountain guard outfit: a short brown sheepskin coat with white wool edges, a long blue scarf, thick trousers and snow boots, no skirt'),
  2: ('a white fur head band', 'a grey wolf fur vest over a dark blue wrapped tunic, leather bracers, trousers, tall white fur boots, no skirt, no cape'),
  3: ('a silver brow guard shaped like a flying eagle with one long grey feather', 'dark blue light armour with shoulder guards of big silver feathers like folded eagle wings, silver bracers, trousers, tall boots, no skirt, no cape'),
  4: ('three upright peacock feathers behind the hair bun with a golden clasp', 'teal and royal blue armour with golden edges and a long train of peacock feathers hanging from the back of the belt, trousers, boots, no cape'),
  5: ('a slim silver crescent crown with small flying geese', 'a night blue long coat with a line of white wild geese flying across the hem, a collar of soft grey feathers, a silver belt, white trousers, boots, no cape'),
  6: ('a silver crane crown with one red jewel and two long white crane plumes swept far backwards', 'a mantle of long white crane feathers with black tips on the shoulders like folded wings, a silver breastplate, a deep blue tunic, a coat tail of white feathers, white trousers and silver boots')},
 # Mộc: rừng già. Cung = nhà trên cây, gió như bầy sói; Côn = thung lũng thuốc
 'moc_cung': {6: ('a dark green cloth band around his messy hair with one long golden pheasant feather', 'a forest ranger lord outfit: a short shoulder mantle of layered bright green leaves with golden veins over a white wolf fur collar, a brown leather breastplate with a golden running wolf, baggy brown trousers tied with cords, no long cape')},
 'moc_cung_nu': {6: R['moc_cung_nu'][6]},
 'moc_gay_nam': {6: ('a wide shallow round hat woven from golden bamboo with a green jade disc on top', 'a wandering medicine master outfit: a tea brown robe under a deep green sash cloth with golden lines draped over one shoulder, a long necklace of big wooden beads, a golden medicine gourd and bundles of fresh green herbs hanging from the belt, white shin wraps')},
 'moc_gay': {6: ('a neat row of slim golden healing needles in the hair bun with two white blossoms', 'a healer lady ao dai: a slim long pale jade silk tunic with a high collar and side slits, white medicine flowers with golden stems embroidered climbing up from the hem, a small herb pouch at the waist, wide white silk trousers')},
 # Thủy: hồ và biển. Trượng = cung điện giữ luật, tập dưới đáy hồ, trăng kéo thủy triều; Quạt = dân thuyền, xoáy nước
 'thuy_truong': {6: ('a slim silver crown shaped like a curling water dragon around the top knot with one turquoise pearl', 'the robe of the lake law keeper: deep navy blue silk with a big golden water dragon curling over the chest, enormous wide sleeves with turquoise wave borders, a broad white jade belt, no armour, no cape')},
 'thuy_truong_nu': {6: R['thuy_truong_nu'][6]},
 'thuy_quat_nam': {6: ('a dark sapphire blue silk head band with a silver wave ornament and two long tails', 'a sea captain outfit: a long open sleeveless ocean blue coat with a high collar and white wave patterns, a white wrapped shirt, a coral red sash with a ship rope and hanging silver coins, loose white trousers in dark blue boots')},
 'thuy_quat': {6: ('a white mother of pearl shell ornament at the side of the hair bun with long strings of pearls hanging behind the ear', 'a gown like a whirlpool: turquoise and white bands that spiral around the wide skirt, a coral pink sash, and long white water sleeves hanging from both hands almost to the ground')},
 # Hỏa: sa mạc. Đao = Đấu Trường và biển lửa phượng hoàng; Tiêu = thạch lâm trong đêm và đoàn buôn lạc đà
 'hoa_dai_dao': {6: ('a broad scarlet cloth band around his forehead with a golden plate, the spiky hair stands out above it', 'an arena champion outfit: a big round golden champion belt with a flame, a heavy broken iron chain wound across the chest and around one forearm, black plate armour on the other arm only, a torn scarlet sash, black baggy trousers with leg wraps')},
 'hoa_tieu4_nam': {6: R['hoa_tieu4_nam'][6]},
 'hoa_dai_dao_nu': {6: ('a golden ring crown with one upright flame above the forehead and a ruby', 'a phoenix commander outfit: a fitted scarlet coat with a high collar, one golden phoenix wing as shoulder guard on one side only, a long back tail of red orange and gold phoenix feathers, black trousers, golden boots, no cape')},
 'hoa_tieu4': {6: ('a golden crescent moon hair crown holding a short thin amber veil at the back of the head', 'a silk road caravan lady, fully covered: a short amber silk jacket with turquoise borders and long sleeves, a broad belt of golden coins with a long striped sash, wide wine red trousers gathered at the ankles, golden boots')},
 # Thổ: cao nguyên. Rìu = Trường Thành, lính đất nung, hội vật mùa gặt; Đàn = cao nguyên gió, chợ gốm
 'tho_riu': {6: ('a bronze head band with an upright fan of cream and brown eagle feathers behind it, his front hair stays visible', 'a guardian outfit like the clay soldiers of an old tomb: reddish terracotta square plates, a round bronze chest plate with a drum star, one big grey stone shoulder guard, a thick rope belt, a kilt of terracotta strips')},
 'tho_riu_nu': {6: ('a crown of golden wheat ears around her head', 'a harvest wrestling champion outfit: big round bronze shoulder guards and a thick bronze chest plate with golden inlay, a very broad ochre champion belt with a round golden buckle, a red brown skirt with golden wheat along the hem, heavy bronze boots, no cape')},
 'tho_dan_nam': {6: ('a slim golden and jade hairpin through the bun wrapped in black silk with two long black silk tails blown backwards', 'a master of the windy plateau: layered cream robes under a long open dark brown coat with golden wind swirls, a light grey fur collar, and long narrow cloth strips at the back that fly in the wind, a jade pendant, no armour')},
 'tho_dan_nu': {6: ('a crown of golden butterflies with long bead strings hanging down to the shoulders on both sides', 'a gown glazed like fine pottery: golden yellow silk with jade green glaze patterns, wide sleeves shaped like butterfly wings, a wide bell shaped skirt to the ground, a layered jade green collar')},
}
R = {**R, **T}
# vẽ lại sau khi soi (tránh dáng Tây, sừng, râu)
for (n, b), v in {
 ('kim_kiem', 2): ('a slim silver hair band with small round light blue beads', 'a short white jacket with fluffy white fur edges and long sleeves over a long pale blue skirt, a silver belt, no cape'),
 ('kim_kiem', 5): ('a small silver hair crown with three slim upright ice crystals', 'a cross collar hanfu gown with long wide sleeves, white with pale blue facets like a cracked ice mirror, small clear ice crystal plates on the shoulders, a wide silver blue belt, a long layered skirt, neck and arms fully covered, no cape'),
 ('kim_giao', 2): ('a low cone shaped red lacquered soldier hat with a small bronze tip and a chin cord', 'a navy blue padded soldier coat with a white fur collar and one square iron chest plate held by leather straps, dark boots, no cape'),
 ('kim_giao', 4): ('a silver helmet with an upturned golden brow guard, ear guards and a tall red horsehair tuft', 'ancient Chinese general armour of small silver scales with two round polished chest mirrors, tiger face shoulder guards, a navy blue war banner with a golden dragon wrapped around the waist like a long skirt, golden belt, no cape'),
 ('kim_giao_nu', 5): ('a thin silver hairpin shaped like one flying white goose at the hair bun with two short night blue ribbons', 'a night blue long coat with a line of white wild geese flying across the hem, a collar of soft grey feathers, a silver belt, white trousers, boots, no cape'),
 ('kim_giao_nu', 6): ('a small silver crown with one red jewel in front and a thick bundle of long white crane feathers with black tips hanging down backwards behind the hair bun', 'a mantle of long white crane feathers with black tips on the shoulders like folded wings, a silver breastplate, a deep blue tunic, a coat tail of white feathers, white trousers and silver boots'),
 ('tho_riu', 6): ('a low bronze war cap with grey stone studs and a terracotta red cloth edge, his spiky ponytail comes out at the top', 'guardian of the long wall: a knee long coat of reddish terracotta square plates like the clay soldiers of an old Chinese tomb, a round bronze drum star plate on the chest, one big grey stone shoulder guard, a thick rope belt, dark brown trousers, heavy boots'),
 ('tho_riu_nu', 6): ('an ochre yellow silk cloth tied around the hair bun with three golden wheat ears standing behind it', 'a harvest wrestling champion outfit in ancient Vietnamese style: a red brown cross collar tunic with round bronze shoulder plates, a very broad ochre champion sash with a big round golden buckle and long hanging ends, wide dark brown trousers with golden wheat along the hem, bronze bracers and boots'),
}.items(): R[n][b] = v
for (n, b), v in {
 ('tho_riu', 6): ('a broad bronze forehead plate with a golden drum star, his spiky ponytail is tied high with a thick bronze ring and short terracotta red cords', 'guardian of the long wall: a knee long coat of reddish terracotta square plates with golden edges like the clay soldiers of an old Chinese tomb, a big round bronze drum star plate on the chest, one massive grey stone shoulder guard with a glowing amber crack, a thick rope belt, dark brown trousers, heavy boots'),
 ('kim_kiem', 1): ('two thin white silk ribbons hanging from the hair bun with one small golden pin', 'a plain white practice dress with a pale blue sash and narrow sleeves, no cape'),
 ('kim_giao', 5): ('a black fur head band with a golden dragon plate in front, his messy hair stays visible on top', 'a commander coat for the snow wall: a long heavy navy blue coat with a very thick black fur collar and fur cuffs, a round steel mirror plate on the chest, a red belt, no cape'),
 ('hoa_dai_dao', 6): ('a scarlet cloth band around his forehead with a golden flame plate, the spiky hair stands out above it', 'an arena champion outfit: a very big round golden champion belt with a flame, a heavy golden chain wound across the bare tanned chest over a black sleeveless vest, a massive black and gold plate armour on one arm only, a long scarlet sash with flame patterns hanging from the waist, black baggy trousers, golden shin guards'),
}.items(): R[n][b] = v
import do_rieng_mau as mau
for n, L in mau.M.items():
    for i, (_, mu_, ao_) in enumerate(L): R[n].setdefault(i + 1, (mu_, ao_))
for (n, b), v in mau.SUA.items(): R[n][b] = v
def nhom():      # 20 nhóm: mỗi nhóm bốn người của bốn vùng khác nhau, cùng bậc
    V = [d.HET[v] for v in ('Mộc', 'Thủy', 'Hỏa', 'Thổ')]; return [(','.join(V[j][(k + j) % 4] for j in range(4)), b) for b in range(1, 6) for k in range(4)]
def ve_nhom(a, b, seed=3):
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(10) as ex: list(ex.map(lambda x: gop(x[0], x[1], seed) if not all(os.path.exists(f'{D}{n}/{x[1]}_g{seed}.png') for n in x[0].split(',')) else None, nhom()[int(a):int(b)]))
def TOC(ng): return d.NG[ng][2] if ng in d.NG else 'messy short black hair'
def gop(ngs, b, seed=1):      # 4 người một lượt gọi edit_image (10 lượt), mỗi khung một bộ khác nhau, giữ mặt tốt hơn
    import cuoi_ngua_ai as ai; from thay_ao import cho_job; import time; N = [(x + ':' + str(b)).split(':')[:2] for x in ngs.split(',')]; U = []; T = []      # người:bậc nếu khác bậc chung
    for i, (ng, b) in enumerate(N):
        b = int(b); q = f'{D}{ng}/'; os.makedirs(q, exist_ok=True); goc(ng, b=b).save(q + f'goc_{b}.png'); U.append(ai.tai_len(q + f'goc_{b}.png')); mu, ao = R[ng][b]; T.append(f'Image {i + 1}: {mu}; {ao}.')
    t = ('The images show different characters. Each one gets a completely different new headwear and outfit that replaces the old costume, crown, ribbons and fur. ' + ' '.join(T) +
         ' Every face, eyes, hair, bangs, skin, big chibi head, body size, pose and feet stay exactly the same. Fully covered, noble ancient Vietnamese and Chinese wuxia style, crisp pixel art, flat shading, thin dark outline, no weapon, no text.')
    print(len(t)); assert len(t) < 2000
    for lan in range(5):
        r = ai.mcp('edit_image', dict(image_urls=U, description=t, width=C, height=C, seed=int(seed) + 50 * lan, no_background=True)); j = cho_job(r)
        if not j: print(r[:160], flush=True); time.sleep(12); continue
        try:
            os.makedirs(D + '_tam', exist_ok=True); ai.cho_xong(j, D + '_tam/' + j[:8] + '_{}.png', len(N))
            for i, (ng, b) in enumerate(N): os.replace(f'{D}_tam/{j[:8]}_{i}.png', f'{D}{ng}/{b}_g{seed}.png')
            print(ngs, 'xong', flush=True); return
        except Exception as e: print('lại:', str(e)[-160:], flush=True)
def goc(ng, h='south-west', b=0):      # kiếm nam: lấy hình đang đội mũ đã duyệt của bậc đó
    a = d.hinh(ng, b, h) if ng == 'kim_kiem_nam' and b else g.o(ng, 'dung', h, 0); return a.crop((X0, 0, X0 + C, C))
def phac(ngs, bacs, seed=1):
    import cuoi_ngua_ai as ai; from thay_ao import cho_job; from concurrent.futures import ThreadPoolExecutor; import time
    V = [(ng, int(b)) for ng in (list(R) if ngs == 'het' else ngs.split(',')) for b in bacs.split(',') if int(b) in R[ng]]
    def mot(x):
        ng, b = x; q = f'{D}{ng}/'; os.makedirs(q, exist_ok=True); ra = f'{q}{b}_{seed}.png'
        if os.path.exists(ra): return
        goc(ng).save(q + 'goc.png'); u = ai.tai_len(q + 'goc.png')
        for lan in range(5):
            t = ai.mcp('edit_image_pixen', dict(image_url=u, description=loi(ng, b), seed=int(seed) + 50 * lan, no_background=True)); j = cho_job(t)
            if not j: print(ng, t[:160], flush=True); time.sleep(12); continue
            try: ai.cho_xong(j, ra.replace('{', '').replace('.png', '_{}.png'), 1); os.replace(ra.replace('.png', '_0.png'), ra); print(ng, b, 'xong', flush=True); return
            except Exception as e: print(ng, b, 'lại:', str(e)[-160:], flush=True)
    with ThreadPoolExecutor(8) as ex: list(ex.map(mot, V))
CHON = {('kim_kiem', 2): 4, ('kim_kiem', 5): 4, ('kim_giao', 2): 4, ('kim_giao', 4): 4, ('kim_giao_nu', 5): 4, ('kim_giao_nu', 6): 4, ('tho_riu_nu', 6): 4, ('tho_riu', 6): 5, ('kim_kiem', 1): 5, ('kim_giao', 5): 5, ('hoa_dai_dao', 6): 5,
        ('moc_cung_nu', 6): 1, ('thuy_truong_nu', 6): 1, ('hoa_tieu4_nam', 6): 1}      # không khai thì _g3
CHON.update({k: 6 for k in mau.SUA})
# (tên phái + giới, chất liệu truyện, [sáu bậc])
TA = {'kim_kiem_nam': ('Kiếm nam', 'Người giữ Kiếm Trủng', ['Áo quét tuyết', 'Áo canh mộ đêm', 'Lân Giáp', 'Áo hàn mai hai màu', 'Áo bóng kiếm vàng', 'Giáp vạn kiếm']),
 'kim_kiem': ('Kiếm nữ', 'Múa kiếm trên Băng Hồ', ['Áo tập Băng Hồ', 'Áo lông tuyết', 'Giáp đuôi én', 'Áo hồng mai', 'Áo băng gương', 'Áo lụa sen kiếm']),
 'kim_giao': ('Giáo nam', 'Lính giữ Thành Lũy', ['Áo tân binh', 'Áo lính gác, nón sơn đỏ', 'Giáp sắt giữ hàng', 'Giáp quấn cờ rồng', 'Áo lông trấn ải', 'Giáp rồng đuốc']),
 'kim_giao_nu': ('Giáo nữ', 'Học võ từ chim ở Tuyết Lĩnh', ['Áo trạm gác, lông hạc', 'Áo lông sói', 'Giáp cánh ưng', 'Giáp đuôi công', 'Áo đàn nhạn', 'Giáp bạch hạc']),
 'moc_cung': ('Cung nam', 'Sống trong nhà cây'), 'moc_gay_nam': ('Côn nam', 'Thầy thuốc đi rừng'), 'moc_cung_nu': ('Cung nữ', 'Cô gái Vách Dây Leo'), 'moc_gay': ('Côn nữ', 'Người chữa bệnh Thung Lũng Hoa'),
 'thuy_truong': ('Trượng nam', 'Người giữ luật trên hồ'), 'thuy_quat_nam': ('Quạt nam', 'Thuyền trưởng săn cướp biển'), 'thuy_truong_nu': ('Trượng nữ', 'Trăng kéo thủy triều'), 'thuy_quat': ('Quạt nữ', 'Xoáy nước ngoài Vân Đảo'),
 'hoa_dai_dao': ('Đao nam', 'Nhà vô địch Đấu Trường'), 'hoa_tieu4_nam': ('Tiêu nam', 'Bóng đêm Thạch Lâm Đỏ'), 'hoa_dai_dao_nu': ('Đao nữ', 'Phượng hoàng qua biển lửa'), 'hoa_tieu4': ('Tiêu nữ', 'Dẫn đoàn buôn sa mạc'),
 'tho_riu': ('Rìu nam', 'Lính đất nung Trường Thành'), 'tho_dan_nam': ('Đàn nam', 'Gảy đàn trên Cao Nguyên Gió'), 'tho_riu_nu': ('Rìu nữ', 'Vô địch hội vật mùa gặt'), 'tho_dan_nu': ('Đàn nữ', 'Bướm vàng ở Chợ Gốm')}
CAO_NHAT = {'moc_cung': 'Giáp lá sói vàng', 'moc_gay_nam': 'Áo thần y, nón tre', 'moc_cung_nu': 'Váy hoa rừng', 'moc_gay': 'Áo dài hoa thuốc', 'thuy_truong': 'Áo rồng nước', 'thuy_quat_nam': 'Áo thuyền trưởng', 'thuy_truong_nu': 'Váy đêm trăng', 'thuy_quat': 'Váy xoáy nước',
 'hoa_dai_dao': 'Áo vô địch', 'hoa_tieu4_nam': 'Áo bóng đêm, nón đen', 'hoa_dai_dao_nu': 'Áo đuôi phượng', 'hoa_tieu4': 'Áo trăng sa mạc', 'tho_riu': 'Giáp lính đất nung', 'tho_dan_nam': 'Áo cao nguyên gió', 'tho_riu_nu': 'Áo vô địch mùa gặt', 'tho_dan_nu': 'Áo bướm vàng'}
for n, L in mau.M.items(): TA[n] = (*TA[n][:2], [x[0] for x in L] + [CAO_NHAT[n]])
# chép điểm bên cạnh để xóa hình giống chữ thập: (y, x, y nguồn, x nguồn)
XOA = {('kim_kiem_nam', 5): [(91, 61, 91, 60), (91, 63, 91, 64), (92, 61, 92, 60), (92, 65, 92, 64), (92, 67, 92, 68), (91, 73, 91, 72), (93, 73, 93, 72), (93, 75, 93, 76)],
       ('thuy_truong_nu', 6): [(97, 65, 97, 66), (98, 64, 98, 67), (98, 66, 98, 67), (99, 65, 99, 66)], ('tho_riu', 6): [(71, 55, 70, 56), (71, 57, 70, 56)]}
# chấm trắng lẻ cạnh mặt và gấu áo
XOA.update({('hoa_tieu4', 6): [(72, 62, 71, 61), (73, 62, 71, 61)], ('hoa_dai_dao_nu', 5): [(67, 59, 67, 58), (67, 60, 67, 58)], ('tho_riu_nu', 5): [(71, 58, 70, 58)], ('tho_riu', 1): [(68, 75, 69, 75)],
            ('kim_kiem_nam', 4): [(79, 74, 78, 74), (80, 74, 78, 74), (79, 83, 78, 83), (80, 83, 78, 83), (81, 83, 78, 83)], ('thuy_quat_nam', 3): [(60, 83, 59, 83)]})
def hinh(ng, b=6):      # ô 144
    from scipy import ndimage as nd
    if ng == 'kim_kiem_nam' and b == 3: return d.hinh(ng, 3, 'south-west')
    F = np.zeros((144, 144, 4), np.uint8); F[0:C, X0:X0 + C] = np.array(Image.open(f'{D}{ng}/{b}_g{CHON.get((ng, b), 3)}.png').convert('RGBA')); F[..., 3] = np.where(F[..., 3] >= 128, 255, 0); F[107:] = 0; F[F[..., 3] == 0] = 0
    for y, x, v, u in XOA.get((ng, b), []): F[y, x] = F[v, u]
    l, k = nd.label(F[..., 3] > 0, np.ones((3, 3))); z = np.bincount(l.ravel()); z[0] = 0; F[z[l] < 6] = 0; return Image.fromarray(F)
def _chu(n, dam=True):
    from PIL import ImageFont; return ImageFont.truetype(f"C:/Windows/Fonts/segoeui{'b' if dam else ''}.ttf", n)
def _dat(W, a, ng, K, x, y): a = d.phong(a, ng, K); c = d.co(ng); W.paste(a, (x - round(72 * K * c), y - round(105 * K * c)), a)
def sau_bac(ra, v='Kim', K=3):      # một vùng: 4 người x 6 bậc
    from PIL import ImageDraw; K = int(K); w, h, tr, T = 92 * K, 100 * K, 330, 64; N = d.HET[v]; W = Image.new('RGB', (tr + 6 * w, T + 4 * (h + 44)), (84, 98, 84)); r = ImageDraw.Draw(W); r.rectangle((0, 0, W.width, T), fill=(50, 60, 53))
    for b in range(6): r.text((tr + b * w + w // 2, T // 2), f'Bậc {b + 1}, {d.BAC[b][2].lower()}', font=_chu(25), fill=(255, 214, 120), anchor='mm')
    for j, ng in enumerate(N):
        Y = T + j * (h + 44); r.rectangle((0, Y, W.width, Y + h + 43), fill=(84, 98, 84) if j % 2 == 0 else (76, 90, 77)); ten, ch, B = TA[ng]
        r.text((24, Y + h // 2 - 26), ten, font=_chu(38), fill=(255, 255, 255), anchor='lm'); r.multiline_text((24, Y + h // 2 + 6), ch.replace(' ở ', '\nở ').replace(' trên ', '\ntrên ').replace('bệnh Thung', 'bệnh\nThung').replace('trưởng săn', 'trưởng\nsăn').replace('nung Trường', 'nung\nTrường').replace('hoàng qua', 'hoàng\nqua').replace('nước ngoài', 'nước\nngoài'), font=_chu(23, False), fill=(190, 222, 255))
        for b in range(6): _dat(W, hinh(ng, b + 1), ng, K, tr + b * w + w // 2, Y + h - 4); r.text((tr + b * w + w // 2, Y + h + 20), B[b], font=_chu(20), fill=(236, 240, 232), anchor='mm')
    W.save(ra); print(ra, W.size)
def tat_ca(ra, K=3):      # 20 người, bậc cao nhất, mỗi hàng một vùng
    from PIL import ImageDraw; K = int(K); w, h, tr = 118 * K, 100 * K, 250; W = Image.new('RGB', (tr + 4 * w, 5 * (h + 78)), (84, 98, 84)); r = ImageDraw.Draw(W); M = {'Kim': 'núi tuyết', 'Mộc': 'rừng già', 'Thủy': 'hồ và biển', 'Hỏa': 'sa mạc', 'Thổ': 'cao nguyên'}
    for j, v in enumerate(d.HET):
        Y = j * (h + 78); r.rectangle((0, Y, W.width, Y + h + 77), fill=(84, 98, 84) if j % 2 == 0 else (76, 90, 77)); r.text((24, Y + h // 2 - 20), 'Vùng ' + v, font=_chu(40), fill=(255, 214, 120), anchor='lm'); r.text((24, Y + h // 2 + 26), M[v], font=_chu(25, False), fill=(236, 240, 232), anchor='lm')
        for k, ng in enumerate(d.HET[v]): x = tr + k * w + w // 2; _dat(W, hinh(ng), ng, K, x, Y + h - 4); r.text((x, Y + h + 16), TA[ng][0], font=_chu(25), fill=(255, 255, 255), anchor='mm'); r.text((x, Y + h + 47), TA[ng][1], font=_chu(21, False), fill=(190, 222, 255), anchor='mm')
    W.save(ra); print(ra, W.size)
def ban_do(ra):      # bậc cao nhất, vũ khí trên lưng, bản đồ thật
    import chot_phoi as cp; from phac_riu_nu_map import nen_map; W = nen_map().copy(); L = [n for v in d.HET for n in d.HET[v]]
    for k, ng in enumerate(L):
        N, V, D_ = cp.nap(ng); N = N.copy(); r = cp.HANG.index(('dung', 'south-west')); N[r * 144:r * 144 + 144, :144] = np.array(hinh(ng)); a = cp.ghep(N, V, D_, 'dung', 'south-west', 0)
        a = d.phong(a if isinstance(a, Image.Image) else Image.fromarray(a), ng, 2); h = k // 7; q = k % 7; c = d.co(ng); x = 205 + q * 122 + (61 if h == 2 else 0); y = (278, 412, 560)[h]; W.alpha_composite(a, (x - round(144 * c), y - round(208 * c)))
    W.crop((135, 100, 1010, 592)).convert('RGB').resize((1750, 984), 0).save(ra); print(ra)
if __name__ == '__main__': globals()[sys.argv[1]](*sys.argv[2:])
