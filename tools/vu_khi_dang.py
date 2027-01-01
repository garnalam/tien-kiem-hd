"""Vũ khí sáu bậc cho 20 người, bản mỗi bậc một dáng (29/12/2026). Người dùng chê bộ đầu (sửa từ cây gốc) na ná nhau: phôi đã tay không thì vẽ cây mới từ đầu.
   Một lần gọi ra 16 cây khác nhau (10 lượt ở ô 64, 15 lượt ở ô 85). Cây nào cũng nằm chéo, cán ở góc trái dưới, đầu ở góc phải trên.
   PIXELLAB_KHOA=3 python tools/vu_khi_dang.py ve <người,…|het> [lần]   -> gen_ai/trang_bi/vu_khi/dang/<người>_<bậc>_<lần>.png
   python tools/vu_khi_dang.py bang <ra.png> <người,…|het> [lần,…] [K]"""
import os, sys, re, base64, io; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image
D = 'gen_ai/trang_bi/vu_khi/dang/'
# mỗi bậc: (tên kiểu, lời tả). Lời tả nói DÁNG trước, màu sau. Bám truyện từng người ở docs/truyen_nhan_vat.
TK = {
 'kim_kiem_nam': ('great sword', [('Kiếm gãy mộ cổ', 'broad great sword with a snapped off jagged tip, old dull grey iron, small chipped edges, long grip wrapped in grey cloth'),
   ('Kiếm răng cưa', 'great sword with big sharp saw teeth along one whole edge, black steel with silver teeth, short silver guard'),
   ('Kiếm xà lân', 'great sword with a wide wavy snake shaped silver blade engraved with dragon scales, golden guard, crimson grip'),
   ('Kiếm hai lưỡi trắng đen', 'great sword split into two long parallel blades with an open gap between them, one blade white, one blade black, golden plum blossom guard'),
   ('Kiếm trăng khuyết', 'great sword with a very wide curved single edged blade like a crescent moon, midnight blue blade with a pale golden edge, black grip'),
   ('Kiếm vạn kiếm', 'majestic golden great sword, six small golden swords spread out from the guard like sun rays, white blade with a golden core, red gem, red tassel')]),
 'kim_kiem': ('slim sword', [('Kiếm gỗ tập', 'short blunt wooden practice sword of light wood, pale blue cloth strip on the grip'),
   ('Kiếm lá liễu', 'slim sword with a blade shaped like a long willow leaf, narrow at the base and widest in the middle, pale steel, small white fur ball at the guard'),
   ('Kiếm đuôi én', 'slim sword whose blade tip is forked into two long points like a swallow tail, dark blue guard shaped like swallow wings'),
   ('Kiếm cành mai', 'slim sword whose blade is a twisted dark plum branch with a steel edge and many small red plum blossoms along it'),
   ('Kiếm băng vỡ', 'sword made of jagged light blue ice crystals, uneven sharp crystal shards stick out on both sides of the blade'),
   ('Kiếm nguyệt luân', 'slim long white jade sword with a big round full moon ring as guard, golden edge, two long flowing white silk ribbons')]),
 'kim_giao': ('heavy spear', [('Giáo tân binh', 'plain wooden spear with a small leaf shaped iron head and a short straw tassel'),
   ('Giáo câu liêm', 'hook spear, a straight steel head with one big hooked blade curving back on its side, navy blue shaft with iron rings'),
   ('Giáo ba mũi', 'heavy war fork with three thick straight steel points, black iron shaft wrapped with dark red cord'),
   ('Phương thiên kích', 'halberd with a spear point and one big crescent moon blade joined at its side, navy blue shaft with golden rings, blue tassel'),
   ('Xà mâu trấn ải', 'spear with a very long wavy snake shaped steel head, black shaft, thick black fur collar'),
   ('Giáo rồng đuốc', 'dark iron spear with a golden dragon coiled around the shaft, a big golden flame shaped blade coming out of the dragon mouth, bright red tassel')]),
 'kim_giao_nu': ('slim spear', [('Lao trạm gác', 'thin mountain javelin of brown wood with a small needle tip and one white feather tied near the head'),
   ('Giáo nanh sói', 'spear with one big curved ivory white wolf fang as its tip, grey fur collar, dark leather wrapped shaft'),
   ('Giáo cánh ưng', 'spear whose head is one open silver eagle wing with sharp feather blades on one side, dark blue shaft'),
   ('Giáo đuôi công', 'teal spear with a golden diamond shaped head and a wide open fan of green and blue peacock feathers behind the head'),
   ('Giáo hai đầu nhạn', 'double ended spear, a slim silver blade at each end of the shaft, night blue shaft, a grey feather in the middle'),
   ('Giáo bạch hạc', 'white spear with a long silver needle head, two slim folded crane wings of white metal feathers lying close along both sides of the head, golden rings, white feather tassel with black tips')]),
 'moc_cung': ('hunting bow', [('Cung thợ săn nhỏ', 'small simple straight wooden hunter bow with its string, a plain cream cloth quiver of arrows tied behind its middle'),
   ('Cung mưa rừng', 'long thin dark wooden bow with its string, a wide round basket quiver woven of golden straw tied behind its middle, green arrow feathers'),
   ('Cung trúc', 'short thick fresh green bamboo bow strongly bent like the letter C with its string, a thick bamboo tube quiver tied behind its middle'),
   ('Cung sừng hươu', 'bow made of two big branching brown deer antlers with its string, a spotted deer skin quiver tied behind its middle'),
   ('Cung sói gió', 'silver double curved bow with a wolf head at each tip and its string, a dark green quiver with a white fur rim tied behind its middle'),
   ('Cung lá vàng', 'majestic golden bow whose limbs are wide wings of layered bright green leaves, with its string, a brown quiver with a golden rim tied behind its middle')]),
 'moc_gay_nam': ('wooden staff', [('Gậy khô', 'crooked dry dead branch staff, pale grey wood, short broken twigs, straw rope wrap'),
   ('Gậy chạc hái thuốc', 'staff whose top splits into a big fork like the letter Y, a bundle of green herbs hangs in the fork, brown wood'),
   ('Gậy gốc cây', 'heavy club staff, very thick knotted tree stump head at the top and thin at the bottom, rough dark bark, bright green vines'),
   ('Gậy bạch dương', 'white birch staff, its top opens into three curved branches with many small fresh green leaves, thin roots curl around the lower end'),
   ('Gậy hồ lô', 'polished dark red staff with a big hook shaped curl on top and a large golden gourd hanging from the hook'),
   ('Gậy thần y', 'golden staff of two roots twisted around each other in a spiral, the roots open at the top like a hand around a big glowing green jade ball')]),
 'moc_cung_nu': ('forest bow', [('Cung dây leo', 'thin crooked bow made of a knotted green vine with its string, a small brown rope net quiver tied behind its middle'),
   ('Cung bồ công anh', 'round bent cream wood bow with a fluffy white dandelion ball at each tip and its string, a brown leather pouch quiver tied behind its middle'),
   ('Cung lá phong', 'bow whose two limbs are made of big red and orange maple leaves with its string, a dark red quiver tied behind its middle'),
   ('Cung cánh bói cá', 'deep teal bow whose two limbs are open kingfisher wings with its string, an orange quiver tied behind its middle'),
   ('Cung tử đằng', 'dark brown bow with long hanging clusters of purple wisteria flowers along both limbs, a purple quiver tied behind its middle'),
   ('Cung hoa rừng', 'jade green bow curved like the letter S with golden thorns, one huge open pink flower in the middle, with its string and a petal shaped quiver')]),
 'moc_gay': ('fighting staff', [('Gậy tre', 'plain yellow brown bamboo pole with thick knots, cut straight at both ends'),
   ('Gậy băng vải', 'pale green bamboo staff, both ends neatly wrapped in white bandage cloth, loose bandage ends trailing, a small green medicine pouch tied in the middle'),
   ('Gậy ba thân trúc', 'staff made of three thin fresh green bamboo canes tied together with cord, long green bamboo leaves sprout from the upper end'),
   ('Gậy búp sen', 'dark green lacquered staff with a big pink lotus bud at each end and a pink ribbon in the middle'),
   ('Gậy ngọc đốt', 'emerald jade staff cut in five segments joined by wide golden rings, a golden ribbed melon shaped head at each end'),
   ('Gậy linh chi', 'white jade staff with a big golden red cloud shaped lingzhi mushroom on top and a golden vine with white flowers winding down')]),
 'thuy_truong': ('tall staff', [('Trượng đầu cá', 'driftwood staff with a carved wooden fish as its head and a brown fishing net wrapped below it'),
   ('Trượng sóng cuộn', 'white staff with one big curling blue sea wave with white foam as its head'),
   ('Trượng nguyệt nha', 'dark teal metal monk spade staff, a wide upward crescent blade as its head, fish scale pattern on the shaft'),
   ('Trượng ấn phán quan', 'straight black staff with a big square white jade seal block in a silver frame as its head, silver bands'),
   ('Trượng vuốt rồng', 'staff whose head is a dragon claw, four long curved turquoise talons spread wide around a very big white pearl, midnight blue shaft with silver scales'),
   ('Trượng rồng nước', 'navy blue staff with a whole golden water dragon winding up the shaft, dragon head with a turquoise mane on top, a turquoise pearl in its mouth')]),
 'thuy_quat_nam': ('folding fan', [('Quạt giấy', 'small half open folding fan of cream paper, a narrow wedge shape, bamboo ribs, short rope tassel'),
   ('Quạt lưỡi sắt', 'open folding fan made of seven separate long dark iron blades with sharp pointed tips and gaps between them'),
   ('Quạt hàm cá mập', 'open folding fan of grey shark skin with a jagged outer edge of big white shark teeth, deep blue tassel'),
   ('Quạt cánh buồm', 'open folding fan shaped like a tall ship sail with a curved edge, white cloth with a blue stripe, golden ribs, golden coin tassel'),
   ('Quạt bão khơi', 'very wide fully open half circle folding fan in storm grey, its outer edge made of big white curling clouds, turquoise tassel'),
   ('Quạt sóng vàng', 'open deep ocean blue folding fan whose outer edge is a row of big curling golden waves, coral red tassel')]),
 'thuy_truong_nu': ('slim tall staff', [('Trượng ốc biển', 'pale wooden staff with a big white spiral conch shell as its head'),
   ('Trượng đèn trăng', 'cream staff with a curved hook on top and one round pale blue silk lantern hanging from the hook'),
   ('Trượng vỏ sò', 'teal staff with a big wide open scallop shell as its head and a white pearl inside'),
   ('Trượng san hô', 'golden staff with a wide branching pink coral tree as its head and sea green gems'),
   ('Trượng nhật thực', 'black staff with a big round black disc inside a bright silver ring of thin rays as its head, like an eclipse'),
   ('Trượng trăng rằm', 'midnight indigo staff with a huge silver crescent moon as its head holding a pale yellow full moon ball, small silver stars hanging on threads')]),
 'thuy_quat': ('hand fan', [('Quạt mo', 'palm leaf hand fan with a pointed heart shape, pale straw colour, short wooden handle'),
   ('Quạt mây', 'pale blue silk hand fan with a scalloped cloud shaped edge and thin white cloud lines, slim dark handle, blue tassel'),
   ('Quạt đuôi cá', 'hand fan shaped like a wide forked fish tail covered with shining blue green scales, silver handle'),
   ('Quạt hoa sen', 'hand fan that is a wide open pink lotus flower with long petals and a green heart, green stem handle'),
   ('Quạt lông', 'hand fan made of seven long silver grey feathers spread wide, white jade handle, silver ribbon'),
   ('Quạt xoáy nước', 'round deep turquoise silk hand fan with a white sea wave sweeping across it, rim made of curling golden wave crests, dark handle, coral pink tassel')]),
 'hoa_dai_dao': ('heavy glaive', [('Đao sứt nô lệ', 'glaive with a wide rectangular rusty butcher cleaver blade full of notches, rough wooden shaft wrapped with dirty bandage, a short broken chain'),
   ('Đao năm vòng', 'heavy glaive with a broad steel blade and five big iron rings hanging along its back, brown shaft, dark red cloth'),
   ('Đao đá nứt lửa', 'glaive with a rough jagged blade of black volcanic rock with glowing orange lava cracks, black iron shaft'),
   ('Đao hai đầu', 'double ended glaive, one curved steel blade at each end of the shaft bending opposite ways, red blade backs, sand coloured cloth wraps'),
   ('Đao miệng thú', 'glaive with a golden fierce lion head whose open mouth holds a wide black crescent blade, scarlet shaft, black tassel'),
   ('Đao vô địch', 'massive champion glaive with a very broad golden blade whose back rises in big flame points, black shaft wound with a golden chain, red gem, red tassel')]),
 'hoa_tieu4_nam': ('throwing star', [('Tiêu ba cánh', 'plain three pointed iron throwing star with a round hole in the middle, dull grey'),
   ('Tiêu đá đỏ', 'thick six sided red brown stone throwing disc with short pointed corners, sand coloured cloth wound around the middle'),
   ('Tiêu vòng răng', 'open ring shaped throwing blade, black steel with eight short dark red blades around the rim, big empty hole in the middle'),
   ('Tiêu tàn lửa', 'black throwing star with five long flame shaped curved points and glowing orange ember cracks'),
   ('Tiêu mặt trời', 'round golden sun disc throwing star with sixteen short maroon flame points around it'),
   ('Tiêu bóng đêm', 'large charcoal black throwing star with four long narrow scarlet edged blades and four small golden blades between them, golden ring in the middle')]),
 'hoa_dai_dao_nu': ('slim glaive', [('Đao tập', 'slim glaive with a narrow plain straight steel blade, burnt black wooden shaft, white cloth strip'),
   ('Đao lông vũ', 'glaive whose blade is one big orange bird feather with a dark centre line, black shaft with leather wraps'),
   ('Đao trăng lửa', 'glaive with a thin bright red crescent moon blade curling far backward, golden collar, black shaft, golden tassel'),
   ('Đao dải lụa', 'glaive with a long wine red blade waving like a ribbon in the wind, golden ring, very long golden ribbon tassel'),
   ('Đao ba ngọn lửa', 'glaive whose black blade splits into three rising flame tongues with blazing orange edges, golden collar, black shaft'),
   ('Đao cánh phượng', 'glaive with a long curved golden blade whose back is a row of layered red and golden phoenix feathers, a small golden phoenix head at the base of the blade, scarlet shaft, two long thin phoenix tail feathers as tassel')]),
 'hoa_tieu4': ('throwing wheel', [('Tiêu gỗ', 'wooden throwing ring with three short dull wooden blades, beige cloth tassel'),
   ('Tiêu chong chóng', 'throwing pinwheel of five curved steel blades with turquoise enamel, orange gem in the middle'),
   ('Tiêu vòng xu', 'golden ring chakram with small golden coins all around its rim, a big open hole crossed by one dark red bar, red tassel'),
   ('Tiêu lá cọ', 'throwing wheel of six turquoise green palm leaf blades with golden edges, golden middle'),
   ('Tiêu song nguyệt', 'two deep purple crescent moon blades joined back to back with golden edges and tiny golden stars, orange gem in the middle'),
   ('Tiêu hoa sa mạc', 'throwing wheel like a blooming flower of eight white and amber curved blades, turquoise gem in a golden ring, striped red and gold tassel')]),
 'tho_riu': ('battle axe', [('Rìu đá', 'stone cutter axe with one rough grey stone wedge tied with hemp rope to a raw wooden handle'),
   ('Rìu lính cũ', 'old soldier axe with one broad crescent iron blade and a long back spike, some rust, handle with ochre cloth wraps'),
   ('Rìu phiến đá', 'giant axe whose head is one huge square slab of pale yellow sandstone with a steel edge, bound with brown ropes'),
   ('Rìu thổ cẩm', 'battle axe with two broad dark indigo steel blades of unequal size, the big one sweeping like a wing and the small one a pointed hook, red and yellow woven zigzag patterns on the blades, long handle with a red woven band'),
   ('Rìu thuyền đồng', 'ancient green bronze axe with one asymmetrical boat shaped blade, ring and bird patterns, two long feathers tied to the handle'),
   ('Rìu mặt trống', 'huge battle axe whose two terracotta red blades form a full circle around a golden bronze drum star, bright steel edge, dark handle with golden rings')]),
 'tho_dan_nam': ('long zither', [('Đàn học trò', 'flat plain rectangular board zither of pale unpainted wood, dark cloth band'),
   ('Đàn eo thắt', 'brown wooden zither with a narrow waist like an hourglass and curly white wool bands at both ends'),
   ('Đàn mũi thuyền', 'dark brown zither shaped like a long boat with high curled bronze ends and bright golden strings'),
   ('Đàn vách núi', 'black zither with one side jagged like a mountain ridge, white ink pine trees painted on it, silver strings'),
   ('Đàn lá chuối', 'slate green grey zither shaped like a long banana leaf with wavy torn edges, golden strings'),
   ('Đàn cao nguyên gió', 'majestic dark brown zither with a big golden wind swirl crest at its upper end like a flying cloud, green jade inlays, golden strings')]),
 'tho_riu_nu': ('great axe', [('Rìu chăn bò', 'farm axe with a small plain iron wedge blade on a long raw wooden handle, straw rope'),
   ('Rìu lưỡi hái', 'axe with a long hooked sickle shaped blade, bright red back, yellow festival ribbon'),
   ('Rìu cổng thành', 'heavy siege axe with one massive rectangular dark iron blade like a fortress gate, big round iron rivets, square battlement teeth along its back, bright steel edge, dark wooden handle with iron rings'),
   ('Rìu bậc thang', 'great axe whose blade grows in three curved steps like green rice terraces with golden rims, bright steel edge'),
   ('Rìu mâm đồng', 'great axe with one full round dark bronze disc blade, big round studs and short bronze spikes around the rim'),
   ('Rìu sừng trâu', 'champion great axe with a huge golden blade and two big curved dark buffalo horns sweeping up behind it, red gem, red ribbon')]),
 'tho_dan_nu': ('long zither', [('Đàn đất nung', 'small terracotta orange zither with a round clay pot shaped lower end, cream cloth band'),
   ('Đàn hoa lam', 'white porcelain zither with rounded ends and a narrow waist, blue painted lotus flowers and vines, thin blue strings'),
   ('Đàn men ngọc', 'jade green glazed zither shaped like a long pointed leaf, golden repaired cracks'),
   ('Đàn bướm đêm', 'wine red zither whose upper end opens into two dark butterfly wings with golden spots'),
   ('Đàn trăng hoàng hôn', 'zither curved like a crescent moon, fading from bright orange to deep purple, golden strings'),
   ('Đàn bướm vàng', 'golden zither with big jade green and gold butterfly wings at both ends, golden strings')])}
# Người dùng (29/12): "món nào cũng đẹp cơ". Bỏ hết kiểu mộc mạc của bậc thấp (sắt gỉ, đá thô, cành khô), món nào chưa đẹp thì thay bằng bản dưới đây.
DEP = {
 'kim_kiem_nam': {1: ('Kiếm ngân tuyết', 'broad great sword with a polished silver blade, a snow white jade line down its middle, silver guard shaped like two spread wings, navy blue grip, white silk tassel'),
   2: ('Kiếm hắc diễm', 'great sword with an elegant black steel blade with flowing silver cloud engraving, the blade edge rises in three soft flame curves near the guard, silver guard with a violet gem'),
   5: ('Kiếm dạ nguyệt', 'great sword with a long curved sabre blade, deep midnight blue with tiny golden stars and a bright golden edge, golden crescent moon guard, blue silk tassel')},
 'kim_kiem': {1: ('Kiếm bạch ngọc', 'slim straight sword of pale white jade with a thin silver edge, silver cloud shaped guard, light blue grip, light blue silk tassel'),
   2: ('Kiếm lông hạc', 'slim elegant sword with a silver leaf shaped blade, guard made of two white crane feathers, sapphire gem, white silk tassel'),
   4: ('Kiếm hồng mai', 'slim sword with a bright silver blade, a branch of red plum blossoms winding around the lower half of the blade, golden guard, red silk tassel')},
 'kim_giao': {1: ('Thương tua đỏ', 'spear with an elegant silver leaf shaped head, golden collar, full red horsehair tassel, polished dark red shaft with a golden end cap'),
   2: ('Câu liêm thương', 'spear with a long silver blade and one graceful hook curving like a crescent at its side, golden collar with a blue gem, navy blue shaft with silver bands, blue tassel'),
   3: ('Thương hỏa phách', 'spear with a broad golden edged steel head shaped like a royal flame crest, big amber gem in its centre, black shaft with red silk wrap and golden rings'),
   5: ('Xà mâu', 'spear with a wide wavy silver blade like a rising snake, black and gold snake head collar with ruby eyes, black lacquered shaft with a golden spiral band, black tassel')},
 'kim_giao_nu': {1: ('Thương lông trắng', 'slim spear with a bright silver needle head, pale blue crystal collar, two long white feathers as tassel, white shaft with silver bands'),
   2: ('Thương nanh trăng', 'slim spear with a curved white jade blade like a crescent, silver wolf head collar with blue eyes, dark blue shaft with silver rings, grey fur tassel')},
 'moc_cung': {1: ('Cung hồng mộc', 'elegant recurve bow of polished reddish wood with silver tips and green silk grip, with its string, a green leather quiver with silver trim and white arrow feathers tied behind its middle'),
   2: ('Cung hổ phách', 'elegant long bow of dark wood with amber inlays and golden curled tips, with its string, a golden brown quiver with carved leaf pattern and green arrow feathers tied behind its middle'),
   3: ('Cung trúc ngọc', 'bow of polished jade green bamboo with golden rings at every knot and curled golden tips, with its string, a jade tube quiver with golden caps tied behind its middle'),
   4: ('Cung lộc linh', 'majestic bow shaped like two graceful golden deer antlers with small green leaves, with its string, a brown quiver with golden trim tied behind its middle')},
 'moc_cung_nu': {1: ('Cung dây leo', 'graceful bow of twisted jade green vines with small white flowers and golden buds at both tips, with its string, a slim green quiver with golden trim tied behind its middle'),
   2: ('Cung bồ công anh', 'graceful cream white bow with curled golden tips and yellow dandelion flowers along both limbs, with its string, a white leather quiver with golden trim tied behind its middle'),
   5: ('Cung tử đằng', 'elegant dark purple bow with silver curled tips, lush hanging clusters of violet wisteria flowers along both limbs, with its string, a purple quiver with silver trim tied behind its middle'),
   6: ('Cung bách hoa', 'majestic jade and gold bow whose limbs are layered pink lotus petals like open wings, big pink flower with a golden heart in the middle, with its string, a golden trimmed quiver')},
 'moc_gay_nam': {1: ('Gậy vân mộc', 'elegant staff of polished wood with a flowing cloud shaped curl on top, silver bands, a small green jade bead hanging from the curl'),
   2: ('Gậy song diệp', 'staff whose top opens into two big curved green jade leaves like a crescent holding a round amber gem, polished brown wood, golden bands'),
   3: ('Gậy mộc long', 'dark brown staff carved as a wooden dragon winding upward, dragon head on top with green jade eyes and a leafy green mane'),
   4: ('Gậy bạch dương', 'white wood staff whose top opens like a crown of slim branches with bright green leaves around a big green crystal, golden rings'),
   5: ('Gậy hồ lô ngọc', 'deep red lacquered staff with a golden phoenix tail curl on top, a small jade green gourd with a golden band hanging inside the curl, golden rings')},
 'moc_gay': {1: ('Gậy trúc vàng', 'polished golden bamboo staff with carved jade green caps at both ends and a fine green silk wrap in the middle'),
   2: ('Gậy lụa trắng', 'white lacquered staff with pale green vine patterns, silver flower bud caps at both ends, two white silk ribbons'),
   3: ('Gậy trúc diệp', 'fresh green jade bamboo staff with golden rings at the knots and a small fan of green jade leaves at both ends')},
 'thuy_truong': {1: ('Trượng cá chép', 'blue lacquered staff with a leaping silver carp with flowing fins as its head, a blue pearl in its mouth, silver bands'),
   3: ('Trượng nguyệt nha', 'sea green staff with a big ornate crescent blade pointing upward as its head, golden wave engraving, turquoise gem in the middle of the crescent, golden bands'),
   4: ('Trượng song long', 'black lacquered staff whose head is two coiling silver dragons facing each other around a white jade disc, silver bands')},
 'thuy_truong_nu': {1: ('Trượng ốc ngọc', 'slim pearl white staff with a shining spiral nautilus shell in pink and gold as its head, a string of small pearls, golden bands'),
   5: ('Trượng nhật thực', 'slim black staff with a golden sun ring with fine rays around a deep violet black moon disc as its head, purple gem, golden bands')},
 'thuy_quat_nam': {1: ('Quạt sơn thủy', 'open folding fan of sky blue silk painted with white mountains, polished dark wood ribs with silver tips, white jade bead, blue tassel'),
   2: ('Quạt thép sóng', 'open folding fan with black steel ribs ending in small silver blade points, deep blue silk with a silver wave pattern, silver tassel'),
   4: ('Quạt thương thuyền', 'open folding fan of ivory silk painted with a red sailing ship on golden waves, carved golden ribs, red tassel')},
 'thuy_quat': {1: ('Quạt lam hoa', 'round hand fan of white silk painted with a blue flower branch, silver rim, white jade handle, light blue tassel'),
   2: ('Quạt vân cẩm', 'cloud shaped hand fan of pale blue and lavender silk with a silver curling cloud rim, silver handle with a blue crystal, lavender tassel')},
 'hoa_dai_dao': {1: ('Đao hỏa văn', 'heavy glaive with a wide curved polished steel blade with a red flame engraving, bronze beast collar, dark red shaft with bronze rings, red tassel'),
   2: ('Đao cửu hoàn', 'heavy glaive with a broad curved dark steel blade with a golden back and five golden rings along it, golden collar, black shaft with golden bands, red silk'),
   3: ('Đao dung nham', 'heavy glaive with a big curved obsidian black blade with bright molten orange veins and a burning orange edge, golden horned collar, black shaft with golden rings')},
 'hoa_dai_dao_nu': {1: ('Đao ngân diễm', 'slim glaive with a graceful curved silver blade with a red flame engraving, golden collar with a ruby, black lacquered shaft with golden rings, long red tassel'),
   2: ('Đao hỏa vũ', 'slim glaive with a curved blade shaped like an elegant orange and gold feather with a golden centre line, ruby collar, dark red shaft with golden rings, small orange feathers as tassel')},
 'hoa_tieu4_nam': {1: ('Tiêu tam nguyệt', 'throwing star with three elegant curved polished steel blades with silver edges, engraved golden ring with a red gem in the middle'),
   2: ('Tiêu xích tinh', 'throwing star like a flower of six ruby red crystal petals in a thin golden frame, golden ring in the middle'),
   3: ('Tiêu hắc long', 'ring shaped throwing blade that is a black dragon biting its own tail, red spikes along its back, golden claws and golden eyes')},
 'hoa_tieu4': {1: ('Tiêu đồng hoa', 'throwing wheel with four petal shaped polished bronze blades with engraved flowers, amber gem in the middle, orange tassel'),
   3: ('Tiêu kim luân', 'golden throwing ring whose rim is two golden phoenixes chasing each other, wings as sharp blades, empty round hole in the middle, red tassel')},
 'tho_riu': {1: ('Rìu hổ phách', 'battle axe with only one single blade on one side, a long bearded steel blade curving down like a hook with a big amber gem, empty other side, bronze wolf head on top of the handle, dark wooden handle with bronze rings'),
   2: ('Rìu nhật xuất', 'battle axe whose half moon blade sits across the very top of the handle like a rising sun, polished steel edge, golden sun rays engraved, ochre silk wrapped handle, golden pommel'),
   3: ('Rìu hoàng ngọc', 'heavy axe hammer, one side a big square block hammer head of polished yellow jade in a golden frame, other side a short pointed golden pick, brown handle with golden rings')},
 'tho_riu_nu': {1: ('Rìu hoa đồng', 'slender great axe with only one single graceful fan shaped steel blade on one side with a big bronze flower at its root, empty other side, polished red handle, red tassel'),
   2: ('Rìu hồng nguyệt', 'great axe with one long crimson crescent moon blade with a golden edge, golden collar with a red gem, golden ribbon, dark handle'),
   3: ('Rìu cổng thành', 'great axe with one massive dark iron blade in a golden frame with golden rivets, a golden lion face in its middle, bright steel edge, dark handle with golden rings'),
   5: ('Rìu trống đồng', 'great axe with three curved bronze blades turning like a pinwheel around a golden sun drum disc, turquoise gem in the middle, dark handle with bronze rings')},
 'tho_dan_nam': {1: ('Đàn vân mộc', 'long zither of polished light wood with fine grain, dark rosewood ends with silver inlay, white strings, green silk tassel'),
   2: ('Đàn tuyết lĩnh', 'long zither with a narrow curved waist, deep brown lacquer painted with white snow mountains, silver ends, pale blue strings'),
   4: ('Đàn thủy mặc', 'long black lacquered zither painted with golden mountains and pines, smooth curved golden ends, golden strings, black tassel'),
   5: ('Đàn phong diệp', 'long zither shaped like a flowing jade green leaf with golden veins and a curled golden tip, golden strings')},
 'tho_dan_nu': {1: ('Đàn hoa đào', 'long zither of warm rose wood painted with pink peach blossoms, golden ends, pink silk tassel'),
   3: ('Đàn men ngọc', 'long celadon jade zither with lotus petal shaped ends, fine golden vein lines, golden strings, green tassel'),
   5: ('Đàn hoàng hôn', 'long gently curved zither, lacquer fading from orange gold to deep violet, golden cloud patterns, golden curled ends, violet tassel')}}
for _n, _v in DEP.items():
    for _b, _x in _v.items(): TK[_n][1][_b - 1] = _x
TO = ['kim_giao', 'kim_giao_nu', 'hoa_dai_dao', 'hoa_dai_dao_nu', 'tho_riu', 'tho_riu_nu']; NHO = ['thuy_quat', 'thuy_quat_nam', 'hoa_tieu4', 'hoa_tieu4_nam']
def o_cua(ng): return 85 if ng in TO else 56 if ng in NHO else 64
CHUNG = 'ancient Vietnamese and Chinese wuxia fantasy weapon, each picture shows one single weapon with its own very different silhouette, the weapon lies diagonally from the lower left corner to the upper right corner, handle at the lower left, head at the upper right, seen flat from the front, crisp clean pixel art, thin dark outline, solid colours, majestic and serious, no hand, no person, no glow around it, no text'
def ds(s): return list(TK) if s == 'het' else s.split(',')


def mau(ng_ds, o):      # mẫu nét vẽ: vài cây vũ khí gốc của game, quay về cùng hướng
    R = []
    for ng, q in ng_ds:
        a = Image.open(f'gen_ai/trang_bi/phoi_chuan/vu_khi/{ng}_s.png').convert('RGBA'); a = a.crop(a.getbbox()); a = a.transpose(q) if q is not None else a
        if max(a.size) > o: continue
        W = Image.new('RGBA', (o, o)); W.paste(a, ((o - a.width) // 2, (o - a.height) // 2)); f = io.BytesIO(); W.save(f, 'PNG'); R.append({'base64': base64.b64encode(f.getvalue()).decode()})
    return R
T = Image.Transpose
MAU = {85: [('kim_giao', None), ('kim_giao_nu', None), ('hoa_dai_dao_nu', None), ('tho_riu', None), ('tho_riu_nu', None)],
       64: [('kim_kiem', T.ROTATE_180), ('moc_gay', T.FLIP_LEFT_RIGHT), ('thuy_truong', None), ('thuy_truong_nu', None), ('moc_cung', T.FLIP_LEFT_RIGHT), ('moc_cung_nu', T.FLIP_LEFT_RIGHT), ('tho_dan_nam', T.FLIP_LEFT_RIGHT), ('tho_dan_nu', None)],
       56: [('thuy_quat', None), ('thuy_quat_nam', None), ('hoa_tieu4', None), ('hoa_tieu4_nam', None)]}
def lo(s, lan=2):      # chia thành từng mẻ 16 cây cùng cỡ ô, mỗi cây vẽ 'lan' bản
    R = []
    for o in (85, 64, 56):
        L = [(n, b) for n in ds(s) if o_cua(n) == o for b in range(1, 7)] * int(lan)
        while L and len(L) % 16: L += L[:16 - len(L) % 16]
        R += [(o, L[i:i + 16]) for i in range(0, len(L), 16)]
    return R
def goi(L, o, ra, m=None):      # L: 16 món (người, bậc)
    import cuoi_ngua_ai as ai, time, subprocess
    m = m or mau(MAU[o], o); duoi = lambda n: 'seen straight from the front' if 'tieu' in n else 'lying diagonally, handle at the lower left'
    d = dict(description=CHUNG, view='sidescroller', item_descriptions=[f'{TK[n][0]}: {TK[n][1][b - 1][1]}, {duoi(n)}' for n, b in L], name='vu khi', style_images=m)
    for lan in range(8):
        t = ai.mcp('create_1_direction_object', d); j = re.search(r'([0-9a-f]{8}-[0-9a-f-]{27})', t)
        if j: break
        print('chưa nhận:', t[:300], flush=True); time.sleep(12)
    else: return ra + ' HỎNG'
    j = j.group(1); open(ra + '.txt', 'w', encoding='utf8').write(j + '\n' + repr(L)); return tai(ra)
def tai(ra):
    import cuoi_ngua_ai as ai, time, subprocess
    j, L = open(ra + '.txt', encoding='utf8').read().split('\n'); L = eval(L)
    for _ in range(90):
        t = ai.mcp('get_object', dict(object_id=j, include_preview=False)); s = re.search(r'status\W+(\w+)', t); s = s.group(1) if s else ''
        if s in ('review', 'completed', 'failed'): break
        time.sleep(8)
    if s != 'review': return f'{ra} {s} {t[:200]}'
    u = re.search(r'(https://\S+/frame_)\{i\}', t).group(1)
    for i, (n, b) in enumerate(L):
        q = f'{D}{n}_{b}_{os.path.basename(ra)[2:]}_{i}.png'
        for lan in range(6):
            r = subprocess.run(['curl', '-s', '-m', '60', '-o', q, '-w', '%{http_code}', f'{u}{i}.png'], capture_output=True, text=True).stdout
            if r.strip() == '200': break
            time.sleep(3)
    return ra + ' xong'
def ve(s, dau='a', lan=2):
    from concurrent.futures import ThreadPoolExecutor
    os.makedirs(D, exist_ok=True); L = lo(s, lan); print(len(L), 'mẻ', sum(15 if o == 85 else 10 for o, _ in L), 'lượt', flush=True)
    with ThreadPoolExecutor(12) as ex:
        for x in ex.map(lambda t: goi(t[1][1], t[1][0], f'{D}lo{dau}{t[0]}'), enumerate(L)): print(x, flush=True)
def ve_lai(dau='b'):      # vẽ lại vài cây nhìn buồn cười
    from concurrent.futures import ThreadPoolExecutor
    L = [(85, [('tho_riu', 4), ('tho_riu_nu', 3), ('hoa_dai_dao_nu', 6), ('kim_giao_nu', 6)] * 4), (64, [('moc_gay', 2), ('moc_gay_nam', 4), ('tho_dan_nu', 2), ('thuy_truong', 5)] * 4), (56, [('thuy_quat', 6), ('thuy_quat', 2)] * 8)]
    with ThreadPoolExecutor(3) as ex:
        for x in ex.map(lambda t: goi(t[1][1], t[1][0], f'{D}lo{dau}{t[0]}'), enumerate(L)): print(x, flush=True)
KHEN = 'beautiful, elegant and precious hero weapon, richly detailed engraved metal, polished surfaces with bright highlights, graceful flowing silhouette, harmonious colours, '
MAU2 = {85: ['kim_giao_6', 'hoa_dai_dao_nu_6_b', 'kim_giao_nu_6_b', 'tho_riu_nu_6', 'tho_riu_4_b', 'hoa_dai_dao_6'], 64: ['kim_kiem_nam_6_t1', 'kim_kiem_3_t1', 'thuy_truong_6', 'thuy_truong_nu_6', 'moc_gay_nam_6', 'moc_gay_5', 'tho_dan_nam_6', 'moc_cung_6'], 56: ['thuy_quat_6_b', 'thuy_quat_nam_6', 'hoa_tieu4_6', 'hoa_tieu4_nam_6']}
def ve_dep(dau='c', n85=3, n64=6, n56=2, chi=None):      # mẫu nét vẽ là chính những cây đẹp nhất vừa ra
    from concurrent.futures import ThreadPoolExecutor
    import glob; global mau, CHUNG
    CHUNG = KHEN + CHUNG; mau = lambda _, o: [{'base64': base64.b64encode(open(sorted(glob.glob(f'{D}{x}*.png'))[-1], 'rb').read()).decode()} for x in MAU2[o]]
    L = []
    for o, k in ((85, int(n85)), (64, int(n64)), (56, int(n56))):
        T1 = [(n, b) for n, v in DEP.items() if o_cua(n) == o for b in v if not chi or f'{n}:{b}' in chi.split(',')]; T1 = (T1 * 20)[:k * 16]; L += [(o, T1[i:i + 16]) for i in range(0, len(T1), 16)]
    print(len(L), 'mẻ', sum(15 if o == 85 else 10 for o, _ in L), 'lượt', flush=True)
    with ThreadPoolExecutor(12) as ex:
        for x in ex.map(lambda t: goi(t[1][1], t[1][0], f'{D}lo{dau}{t[0]}'), enumerate(L)): print(x, flush=True)
# ---- vẽ lại đúng cỡ dùng trong game (29/12, user chê to nhỏ lẫn lộn): cỡ ô = cỡ vũ khí gốc / cỡ người, không phóng, không bóp hình nào nữa ----
CO_VE = dict(kim_giao=64, kim_giao_nu=64, hoa_dai_dao=60, hoa_dai_dao_nu=60, tho_riu=56, moc_cung_nu=56, tho_riu_nu=54, kim_kiem_nam=54, moc_gay_nam=54, moc_gay=54, thuy_truong_nu=54, tho_dan_nam=54, kim_kiem=52, moc_cung=52, hoa_tieu4_nam=52, tho_dan_nu=52, thuy_truong=48, thuy_quat_nam=44, thuy_quat=40, hoa_tieu4=40)
NHO_ = ', slim natural proportions, the head of the weapon is modest in size, clear outline of one even thickness, few large clean colour areas that stay readable at this small size, every line whole and unbroken'
def nho_lai(a, o):      # mẫu cho AI nhìn theo: cây đã chọn thu về ô o
    import vu_khi_bac as vb
    a = np.array(a.crop(a.getbbox())); k = o / max(a.shape[:2]); return Image.fromarray(vb.dat_affine(a, np.eye(2) * k, np.array([(o - a.shape[1] * k) / 2 + k / 2 - .5, (o - a.shape[0] * k) / 2 + k / 2 - .5]), o, o))
GOC = [('kim_giao_nu', None), ('hoa_dai_dao_nu', None), ('tho_riu', None), ('kim_kiem_nam', T.FLIP_TOP_BOTTOM), ('kim_kiem', T.ROTATE_180), ('moc_gay', T.FLIP_LEFT_RIGHT), ('thuy_truong', None), ('thuy_truong_nu', None), ('moc_cung', T.FLIP_LEFT_RIGHT), ('tho_dan_nam', T.FLIP_LEFT_RIGHT), ('tho_dan_nu', None), ('thuy_quat', None), ('thuy_quat_nam', None), ('hoa_tieu4', None), ('hoa_tieu4_nam', None)]
SACH = 'beautiful, elegant and precious hero weapon, graceful silhouette, clean smooth shading with few colours, one bright highlight along the metal, straight even shaft three pixels thick, '
def ve_nho(dau='n', chi=None, lan=2, me=None):      # dau 'n': mẫu là cây đã chọn thu nhỏ (AI chép luôn nét vỡ); dau khác: mẫu là vũ khí gốc của game, vốn vẽ đúng cỡ nên nét sạch
    from concurrent.futures import ThreadPoolExecutor
    import vu_khi_bac as vb; global mau, CHUNG
    CHUNG = (KHEN if dau == 'n' else SACH) + CHUNG + NHO_; L = []; nhom = {}
    for n in TK:
        for b in range(1, 7):
            if not chi or f'{n}:{b}' in chi.split(','): nhom.setdefault(CO_VE[n], []).append((n, b))
    for o, T1 in nhom.items():
        k = 64 if o <= 42 else 16
        for i in range(0, len(T1), 8 if k == 16 else 99): q = T1[i:i + (8 if k == 16 else 99)]; L.append((o, (q * 64)[:k], q))
    L = [x for i, x in enumerate(L) if me is None or str(i) in me.split(',')]; print(len(L), 'mẻ', sum(15 if o <= 42 else 10 for o, *_ in L), 'lượt', flush=True)
    def mot(t):
        i, (o, V, q) = t; R = []
        if dau != 'n':
            loai = {'tieu4', 'quat'} if o <= 44 or (o == 52 and 'tieu' in V[0][0]) else {'giao', 'dai', 'riu', 'kiem', 'gay', 'truong', 'cung', 'dan'}; U = [g for g in GOC if g[0].split('_')[1] in loai]; U.sort(key=lambda g: g[0] not in [n for n, _ in q]); R = mau(U, o)[:8]
            return goi(V, o, f'{D}lo{dau}{i}', R)
        for n, b in q[:8] if o > 42 else q[::max(1, len(q) // 8)][:8]: f = io.BytesIO(); nho_lai(Image.open(vb.tep_dep(n, b)).convert('RGBA'), o).save(f, 'PNG'); R.append({'base64': base64.b64encode(f.getvalue()).decode()})
        return goi(V, o, f'{D}lo{dau}{i}', R)
    with ThreadPoolExecutor(12) as ex:
        for x in ex.map(mot, enumerate(L)): print(x, flush=True)
def me_sach(ds_=None):      # từng mẻ một loại vũ khí, mẫu là vũ khí gốc cùng loại: [(cỡ ô, món, mẫu)]
    M = lambda *n: [(x, b) for x in n for b in range(1, 7)]; R = []
    def them(o, L, mau_, bo=()): L = [x for x in L if f'{x[0]}:{x[1]}' not in bo]; R.extend((o, L[i:i + 8], mau_) for i in range(0, len(L), 8))
    them(64, M('kim_giao', 'kim_giao_nu', 'hoa_dai_dao', 'hoa_dai_dao_nu', 'tho_riu'), 'can'); them(60, M('tho_riu_nu'), 'can'); them(54, M('kim_kiem'), 'kiem'); them(54, M('moc_gay_nam', 'moc_gay', 'thuy_truong'), 'gay', ('moc_gay_nam:1', 'moc_gay_nam:2', 'moc_gay:5', 'moc_gay:6'))
    them(56, M('moc_cung', 'moc_cung_nu'), 'cung'); them(54, M('tho_dan_nam', 'tho_dan_nu'), 'dan'); them(44, M('thuy_quat'), 'quat'); them(44, M('hoa_tieu4'), 'tieu'); them(46, M('thuy_quat_nam'), 'quatnam'); them(50, M('hoa_tieu4_nam'), 'tieu'); them(60, M('kim_kiem'), 'kiem'); them(60, M('moc_gay'), 'gay', ('moc_gay:5', 'moc_gay:6')); them(60, M('kim_kiem_nam'), 'kiem'); them(60, M('tho_dan_nu'), 'dan'); R.append((60, [('moc_gay_nam', 4), ('moc_gay_nam', 6), ('thuy_truong_nu', 1), ('moc_gay', 5)], 'gay')); R.append((50, [('thuy_quat', 2), ('thuy_quat', 3), ('thuy_quat', 6), ('thuy_quat', 1)], 'quat')); R.append((50, [('hoa_tieu4', 3), ('hoa_tieu4', 1)], 'tieu')); return R
def mau_sach(loai, o):
    from do_vao_game import rut_cheo; Q = dict(GOC); Q.update({x: None for x in ('kim_giao', 'hoa_dai_dao', 'tho_riu_nu')}); Q['moc_cung_nu'] = T.FLIP_LEFT_RIGHT; Q['moc_gay_nam'] = T.FLIP_LEFT_RIGHT; R = []
    L = dict(can=['kim_giao', 'kim_giao_nu', 'hoa_dai_dao_nu', 'hoa_dai_dao', 'tho_riu', 'tho_riu_nu'], kiem=['kim_kiem', 'kim_kiem_nam', 'moc_gay'], gay=['moc_gay', 'thuy_truong', 'thuy_truong_nu', 'moc_gay_nam'], cung=['moc_cung', 'moc_cung_nu'], dan=['tho_dan_nam', 'tho_dan_nu'], quat=['thuy_quat'], quatnam=['thuy_quat_nam', 'thuy_quat'], tieu=['hoa_tieu4_nam', 'hoa_tieu4'])[loai]
    A = []
    for g in L:
        a = Image.open(f'gen_ai/trang_bi/phoi_chuan/vu_khi/{g}_s.png').convert('RGBA'); a = a.crop(a.getbbox()); a = a.transpose(Q[g]) if Q.get(g) is not None else a
        if max(a.size) > o - 1: a = Image.fromarray(rut_cheo(np.array(a), o - 2)) if loai in ('can', 'quat', 'quatnam') else a
        if max(a.size) <= o: A.append(a)
    import glob; them = dict(kiem=['kim_kiem_nam_1_p', 'kim_kiem_nam_3_p', 'kim_kiem_nam_5_p', 'thuy_truong_nu_3_p'], gay=['moc_gay_5_p', 'moc_gay_nam_2_p', 'thuy_truong_nu_2_p', 'thuy_truong_nu_4_p'], quat=['thuy_quat_nam_1_n', 'thuy_quat_nam_5_n']).get(loai, []); A += [Image.open(sorted(glob.glob(f'{D}{x}*.png'))[0]).convert('RGBA') for x in them]
    for a in A: W = Image.new('RGBA', (o, o)); W.paste(a, ((o - a.width) // 2, (o - a.height) // 2)); f = io.BytesIO(); W.save(f, 'PNG'); R.append({'base64': base64.b64encode(f.getvalue()).decode()})
    return R
def ve_sach(dau='s', chi=None):
    from concurrent.futures import ThreadPoolExecutor; global CHUNG
    CHUNG = SACH + CHUNG + NHO_ + ', the whole weapon lies completely inside the picture with a small empty margin, nothing is cut off'; L = [x for i, x in enumerate(me_sach()) if not chi or str(i) in chi.split(',')]; print(len(L), 'mẻ', 10 * len(L), 'lượt', flush=True)
    with ThreadPoolExecutor(14) as ex:
        for x in ex.map(lambda t: goi((t[1][1] * 16)[:16], t[1][0], f'{D}lo{dau}{t[0]}', mau_sach(t[1][2], t[1][0])), enumerate(L)): print(x, flush=True)
def ban(n, b): import glob; return sorted(glob.glob(f'{D}{n}_{b}_*.png'))
def bang(ra, s, K=2):
    K = int(K); L = ds(s); sb = max(len(ban(n, b)) for n in L for b in range(1, 7)); o = max(o_cua(n) for n in L) * K + 4; W = Image.new('RGB', (6 * sb * o, len(L) * o), (109, 130, 106))
    for r, n in enumerate(L):
        for b in range(1, 7):
            for k, p in enumerate(ban(n, b)): a = Image.open(p).convert('RGBA'); a = a.resize((a.width * K, a.height * K), 0); W.paste(a, (((b - 1) * sb + k) * o, r * o), a)
    W.save(ra); print(W.size, sb)
if __name__ == '__main__': globals()[sys.argv[1]](*sys.argv[2:])
