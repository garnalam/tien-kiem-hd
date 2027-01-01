"""Vũ khí sáu bậc cho 20 người (29/12/2026). PixelLab vẽ lại đúng cây vũ khí đang đeo, một lần gọi ra đủ sáu bậc của một người (10 lượt); máy lo phần đặt lên lưng, đổi hướng.
   python tools/vu_khi_bac.py ve <người,…|het> [seed] [số luồng]     -> gen_ai/trang_bi/vu_khi/<người>/<bậc>_<seed>.png (ô 80x80)
   python tools/vu_khi_bac.py bang <ra.png> <người,…|het> [seed] [K]"""
import os, sys; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image
D = 'gen_ai/trang_bi/vu_khi/'; VK = 'gen_ai/trang_bi/phoi_chuan/vu_khi/'; C = 80
# mỗi bậc: (tên kiểu, lời tả cho AI); chất liệu bám theo bộ đồ cùng bậc và truyện của người đó
TK = {
 'kim_kiem_nam': ('great sword', [('Kiếm sắt quét tuyết', 'an old plain iron great sword, dull grey wide blade with small nicks, simple dark iron guard, grip wrapped in grey cloth, a short grey cloth strip instead of the tassel, no gold'), ('Kiếm canh mộ đêm', 'a black steel great sword with bright silver edges, a silver guard, black leather grip, white tassel'), ('Kiếm vảy tua đỏ', 'a wide silver blade engraved with rows of dragon scales, golden guard, crimson grip, crimson tassel'), ('Kiếm hàn mai hai màu', 'a great sword whose blade is pure white on one half and deep black on the other half along its length, a golden plum blossom on the guard, golden tassel'), ('Kiếm bóng vàng', 'a great sword with a pale golden shining blade and a black core line, a black and gold guard swept up like wings, golden tassel'), ('Kiếm vạn kiếm', 'the king of swords, a broad golden blade with many small sword blades fanned out behind the guard like feathers, a crimson jewel and a crimson line in the middle, a crimson tassel')]),
 'kim_kiem': ('slim long sword', [('Kiếm gỗ tập', 'a plain wooden practice sword of light wood, pale blue cloth strip instead of the tassel'), ('Kiếm lông tuyết', 'a slim steel blade with a pale blue shine, a small white fur puff at the guard, pale blue tassel'), ('Kiếm đuôi én', 'a slim silver blade, a dark blue guard shaped like a swallow with a forked tail, dark blue tassel'), ('Kiếm hồng mai', 'a slim silver blade, a guard made of a big red plum blossom, red grip, red tassel'), ('Kiếm băng gương', 'a slim blade of clear light blue ice crystal with sharp facets, a guard of ice crystals, silver tassel'), ('Kiếm sen lụa', 'a slim white jade blade with pale golden edges, a guard shaped like an open golden lotus flower, a long white silk ribbon')]),
 'kim_giao': ('long spear', [('Giáo tân binh', 'a recruit spear, plain light wooden shaft, small simple iron spear head, a short straw coloured tassel'), ('Giáo lính gác', 'a navy blue shaft with iron rings, a leaf shaped iron head, a white fur tassel'), ('Giáo sắt giữ hàng', 'a black iron shaft wrapped with red cord, a broad heavy steel head, a dark red tassel'), ('Giáo cờ rồng', 'a navy blue shaft with golden rings, a silver head coming out of a golden dragon mouth, a navy blue tassel with golden ends'), ('Giáo trấn ải', 'a black shaft with steel rings, a long wide steel head with two side hooks, a thick black fur tassel with a red band'), ('Giáo rồng đuốc', 'a dark iron shaft with a golden dragon coiled around its upper part, a big golden flame shaped head, a long bright red tassel')]),
 'kim_giao_nu': ('slim long spear', [('Giáo trạm gác', 'a mountain guard spear, plain brown wooden shaft, small steel tip, one white feather instead of the tassel'), ('Giáo nanh sói', 'a dark grey shaft with leather wraps, a tip like a white wolf fang, a grey wolf fur tassel'), ('Giáo cánh ưng', 'a dark blue shaft, a broad silver head shaped like a folded eagle wing, silver feathers as tassel'), ('Giáo đuôi công', 'a teal shaft with golden rings, a golden head with a blue gem, long green and blue peacock feathers as tassel'), ('Giáo đàn nhạn', 'a night blue shaft with silver lines, a slim silver head with two small curved side blades like goose wings, a soft grey feather tassel'), ('Giáo bạch hạc', 'a white shaft with golden rings, a long shining silver head between two spread white crane wings, white feathers with black tips as tassel')]),
 'moc_cung': ('bow with its quiver of arrows', [('Cung thợ săn nhỏ', 'a small hunter bow of light raw wood, a plain cream cloth quiver with a few arrows'), ('Cung rơm mưa rừng', 'a dark wooden bow with straw wraps, a quiver woven of golden straw, green arrow feathers'), ('Cung trúc', 'a bow of fresh green bamboo with visible knots, a bamboo tube quiver, white arrow feathers'), ('Cung sừng hươu', 'a bow with light brown deer antler tips, a quiver of spotted deer skin with a golden leaf clasp, white arrow feathers'), ('Cung sói gió', 'a silver grey bow with wolf heads at both tips, a dark green leather quiver with silver wind swirls and a white wolf fur rim'), ('Cung lá sói vàng', 'a majestic golden bow with layered bright green leaves along both limbs, a brown quiver with a golden running wolf and a white fur rim')]),
 'moc_gay_nam': ('wooden staff with a curled top', [('Gậy khô', 'a dry pale grey dead wood staff wrapped with straw rope, no leaves'), ('Gậy hái thuốc', 'a brown staff with a big bundle of green herbs tied under the curl and a cream cloth wrap'), ('Gậy vỏ cây', 'a thick staff covered with rough dark bark plates, tied with bright green vines'), ('Gậy cổ thụ', 'a white birch wood staff, the curled top grows a small round green tree crown, small roots at the lower end'), ('Gậy thầy thuốc', 'a polished dark red brown staff with golden rings, a small golden gourd hanging inside the curl'), ('Gậy thần y', 'a golden staff shaped like a curled root, a glowing green jade ball held inside the curl, fresh green leaves with golden veins')]),
 'moc_cung_nu': ('bow with its quiver of arrows', [('Cung dây leo', 'a bow made of a plain green vine branch, a quiver of brown rope, no flowers'), ('Cung bồ công anh', 'a cream wood bow with yellow dandelion flowers, a brown leather quiver'), ('Cung lá phong', 'a dark brown bow with red and orange maple leaves along both limbs, a dark red quiver'), ('Cung chim bói cá', 'a deep teal blue bow with limbs shaped like kingfisher wings, orange wraps, a teal quiver with an orange rim'), ('Cung tử đằng', 'a dark green bow with hanging purple wisteria blossoms along both limbs, a purple quiver'), ('Cung hoa rừng', 'a jade green bow with golden edges and big pink flowers at both tips, a quiver made of green petals with pink tips')]),
 'moc_gay': ('straight bamboo staff', [('Gậy tre khô', 'an old dry yellow brown bamboo staff with a brown cloth wrap in the middle'), ('Gậy băng vải trắng', 'a pale green staff with clean white bandage wraps and white cloth caps at both ends'), ('Gậy nan trúc', 'a staff woven from fresh green bamboo strips with small green bamboo leaves at both ends'), ('Gậy sen hồng', 'a dark green lacquered staff with a pink lotus bud at both ends and a pink ribbon'), ('Gậy ngọc bích', 'an emerald jade staff with carved golden caps at both ends and rings of five colours'), ('Gậy hoa thuốc', 'a white jade staff with a golden vine winding around it and white flowers with golden hearts at both ends')]),
 'thuy_truong': ('staff with a dragon head on top', [('Trượng gỗ bến cảng', 'a driftwood staff with a simple carved wooden fish head on top and a blue cloth strip'), ('Trượng Bích Thủy', 'a white staff with a sea blue curling wave on top that holds a small blue ball'), ('Trượng vảy lặn', 'a dark teal metal staff covered with fish scales, a fish head with big spiky fins on top'), ('Trượng phán quan', 'a straight black staff with silver bands, a silver dragon head on top holding a white jade ball'), ('Trượng đáy hồ', 'a staff that fades from midnight blue to bright turquoise, a turquoise dragon head on top holding a big white pearl'), ('Trượng rồng nước', 'a navy blue staff with golden rings, a majestic golden water dragon head with a turquoise mane on top holding a shining turquoise pearl')]),
 'thuy_quat_nam': ('open folding fan', [('Quạt giấy', 'a plain cream paper fan with bamboo ribs and a rope tassel'), ('Quạt lưới', 'a dark blue fan with a brown fishing net pattern, iron ribs, an iron hook as tassel'), ('Quạt da cá mập', 'a grey shark skin fan with a jagged outer edge of white shark teeth, silver ribs, a deep blue tassel'), ('Quạt thương thuyền', 'a white silk fan painted with a blue sailing ship, golden ribs and golden edge, a golden coin tassel'), ('Quạt bão khơi', 'a dark storm grey fan with big white curling clouds, sharp silver blade tips along the outer edge, a turquoise tassel'), ('Quạt thuyền trưởng', 'a deep ocean blue fan with a big golden wave, golden ribs and a golden pointed edge, a coral red tassel')]),
 'thuy_truong_nu': ('slim staff with a crescent moon on top', [('Trượng vỏ ốc', 'a pale wooden staff with a small white sea shell on top and a white rope'), ('Trượng triều dâng', 'a cream staff with a deep blue curling wave with white foam on top, a blue water drop'), ('Trượng vỏ trai', 'a teal staff with an open mother of pearl shell on top that holds a white pearl'), ('Trượng san hô', 'a golden staff with branching coral pink coral on top and a sea green gem'), ('Trượng nhật thực', 'a black staff with a round black disc with a bright silver ring on top like an eclipse, a silver pendant'), ('Trượng đêm trăng', 'a midnight indigo staff with silver rings, a big shining silver full moon ring with a crescent and small stars on top, a pale yellow moon pearl in the middle')]),
 'thuy_quat': ('round hand fan', [('Quạt nan', 'a plain round fan woven of pale straw with a sky blue cloth edge'), ('Quạt mây', 'a pale blue fan with a white cloud shaped scalloped edge'), ('Quạt vảy cá', 'a round fan covered with shining blue green fish scales, a silver rim'), ('Quạt đầm sen', 'a fan shaped like an open lotus flower with pink petals around the edge and a green heart, a green handle'), ('Quạt sương mưa', 'a silver grey silk fan with white swirls and a wavy silver rim, long silver ribbons as tassel'), ('Quạt xoáy nước', 'a fan painted with a turquoise and white whirlpool spiral, a golden rim with small wave points, a coral pink tassel')]),
 'hoa_dai_dao': ('heavy glaive', [('Đao sứt nô lệ', 'a chipped rusty iron blade on a rough wooden shaft wrapped with dirty bandage, a short broken chain instead of the tassel'), ('Đao võ sĩ', 'a plain dark steel blade, a brown shaft with leather wraps, a dark red cloth strip'), ('Đao nứt lửa', 'a coal black blade full of bright glowing orange lava cracks, a black iron shaft with iron rings, an orange tassel'), ('Đao gió cát', 'a wide curved steel blade with a flame red back, a sand brown shaft, a white cloth strip'), ('Đao mặt thú', 'a scarlet shaft, a golden fierce beast head whose mouth holds a black blade with red flame patterns, a black tassel'), ('Đao vô địch', 'a massive champion glaive, a broad shining golden blade with a flame shaped back, a black shaft wound with a golden chain, a red gem, a red tassel')]),
 'hoa_tieu4_nam': ('four pointed throwing star', [('Tiêu sắt tập', 'a plain dull grey iron star with a hole in the middle, no glow'), ('Tiêu đá đỏ', 'a red brown stone star with rough edges and sand coloured cloth wound around the middle'), ('Tiêu vảy đêm', 'a black star with a scale pattern, dark red edges and a round golden middle'), ('Tiêu tàn lửa', 'a black star with curved hooked points and glowing orange ember cracks'), ('Tiêu tế lửa', 'a deep maroon star with black points and a big golden sun flame disc in the middle'), ('Tiêu bóng đêm', 'a charcoal black star with long narrow scarlet edged blades and four small golden blades between them, a golden ring in the middle')]),
 'hoa_dai_dao_nu': ('slim glaive', [('Đao tập biển lửa', 'a training glaive, a plain narrow steel blade, a burnt black wooden shaft, a white cloth strip'), ('Đao đệ tử Phượng Hoàng', 'an orange blade shaped like a feather, a black shaft with brown leather wraps, a black tassel'), ('Đao vảy đỏ', 'a bright red blade with a scale pattern and a golden back, a black shaft with golden rings, a golden tassel'), ('Đao múa', 'a wine red blade waving like a ribbon, a golden shaft ring, a wine red shaft, a very long golden ribbon as tassel'), ('Đao lửa đêm', 'a black blade with a blazing orange flame edge, a golden collar, a black shaft, an orange tassel'), ('Đao đuôi phượng', 'a big blade made of golden and red phoenix wing feathers, a golden phoenix head at its base, a scarlet shaft with golden rings, long phoenix feathers as tassel')]),
 'hoa_tieu4': ('throwing wheel with four curved blades', [('Tiêu gỗ lạc đà', 'a plain brown wooden wheel with four dull curved blades, a beige cloth tassel, no gem'), ('Tiêu chợ phiên', 'four curved steel blades with turquoise enamel, a turquoise gem, an orange tassel'), ('Tiêu đồng vàng', 'four broad golden blades covered with small round coins, a dark red round middle, a dark red tassel'), ('Tiêu ốc đảo', 'four turquoise green blades shaped like palm leaves with golden edges, a golden middle, a white tassel'), ('Tiêu đêm sa mạc', 'four deep purple blades with golden edges and tiny golden stars, an orange gem, a purple tassel'), ('Tiêu trăng sa mạc', 'four shining silver white crescent moon blades with amber golden backs, a turquoise gem in a golden ring, a striped red and gold tassel')]),
 'tho_riu': ('double headed battle axe', [('Rìu bổ đá', 'a stone cutter axe, two rough grey stone heads tied with hemp rope to a raw wooden handle, no gold'), ('Rìu lính cũ', 'two old dark iron heads with rust, a dark handle with ochre cloth wraps'), ('Rìu phiến đá', 'two thick pale yellow sandstone heads with steel edges bound with brown ropes'), ('Rìu thổ cẩm', 'two dark indigo iron heads with red and yellow zigzag patterns, a handle with a red and yellow woven band'), ('Rìu trống đồng', 'two green bronze heads with ring patterns, a big round bronze drum face with a star between them'), ('Rìu lính đất nung', 'two huge reddish terracotta and golden heads with bright steel edges, a big golden drum star between them, a dark handle with golden rings')]),
 'tho_dan_nam': ('long zither', [('Đàn học trò', 'a plain unpainted pale wooden zither with a cloth band'), ('Đàn chăn cừu', 'a brown wooden zither with curly white wool bands at both ends'), ('Đàn dây vàng', 'a dark brown zither with bronze end caps and seven bright golden strings'), ('Đàn vách núi', 'a black lacquered zither painted with white ink cliffs and pine trees, silver end caps'), ('Đàn giông gió', 'a slate grey zither with white wind lines, golden edges and curled golden end caps'), ('Đàn cao nguyên gió', 'a majestic dark brown zither with big golden wind swirls, green jade inlays, and tall curled golden ends like clouds')]),
 'tho_riu_nu': ('battle axe with one big blade', [('Rìu chăn bò', 'a farm axe, a plain grey iron blade, a raw wooden handle wrapped with straw rope, no gold, no spikes'), ('Rìu hội mùa', 'an iron blade with a bright red painted back and yellow edges, a red festival ribbon, a brown handle'), ('Rìu cổng thành', 'a heavy square iron blade with a back of thick wooden planks, iron bands and big iron nails'), ('Rìu ruộng bậc thang', 'a big blade with curved green and golden stripes like rice terraces and a bright steel edge, golden fittings'), ('Rìu đinh đồng', 'a dark bronze blade covered with big round bronze studs, short bronze spikes, a dark handle with bronze rings'), ('Rìu vô địch mùa gặt', 'a champion axe, a huge shining golden blade with a bronze drum star, two curved golden buffalo horns at the back, a big red gem, a red and ochre ribbon')]),
 'tho_dan_nu': ('long zither', [('Đàn chợ gốm', 'a plain terracotta orange wooden zither with a cream cloth band'), ('Đàn hoa lam', 'a white porcelain zither painted with blue flowers and vines'), ('Đàn men ngọc', 'a smooth jade green glazed zither with golden repaired cracks'), ('Đàn bướm đêm', 'a wine red zither with golden butterflies and black end caps'), ('Đàn hoàng hôn', 'a zither that fades from bright orange to deep purple with thin golden wave lines, golden end caps'), ('Đàn bướm vàng', 'a golden yellow zither with jade green glaze patterns, both ends shaped like golden butterfly wings')])}
def ds(s): return list(TK) if s == 'het' else s.split(',')
TO = {'hoa_dai_dao': 96}      # cây to sát mép ô 80 thì vẽ trong ô 96, mỗi lần gọi 3 bậc
def khung(ng):      # góc trái trên của ô 80x80 trong ô 80x100, vũ khí nằm giữa
    x0, y0, x1, y1 = Image.open(f'{VK}{ng}_s.png').convert('RGBA').getbbox(); return (x0 + x1) // 2 - 40, min(max((y0 + y1) // 2 - 40, 0), 20)
def goc(ng): x, y = khung(ng); q = (TO.get(ng, C) - C) // 2; return Image.open(f'{VK}{ng}_s.png').convert('RGBA').crop((x - q, y - q, x + C + q, y + C + q))


def loi(ng, B=range(6)):
    loai, L = TK[ng]; L = [L[b] for b in B]; t = f'The images show the same {loai}. Turn each image into a different {loai}. ' + ' '.join(f'Image {i + 1}: {x}.' for i, (_, x) in enumerate(L)) + ' In every image the weapon keeps exactly the same place, angle, length and handle position; the whole weapon stays inside the picture. Noble ancient Vietnamese and Chinese wuxia style, crisp clean pixel art, flat shading, thin dark outline, solid colours, no hand, no person, no text, no loose dots, no light around it.'
    assert len(t) < 2000, (ng, len(t)); return t
def ve1(ng, seed):
    import cuoi_ngua_ai as ai, time; from thay_ao import cho_job
    r = f'{D}{ng}/'; os.makedirs(r, exist_ok=True)
    if os.path.exists(f'{r}6_{seed}.png'): return f'{ng} có rồi'
    if ng in TO: return ' '.join([goi(ng, seed, range(3)), goi(ng, seed, range(3, 6))])
    return goi(ng, seed, range(6))
def goi(ng, seed, B):
    import cuoi_ngua_ai as ai, time; from thay_ao import cho_job
    r = f'{D}{ng}/'; c = TO.get(ng, C); n = len(B); goc(ng).save(r + 'goc.png'); u = ai.tai_len(r + 'goc.png')
    for lan in range(4):
        s = ai.mcp('edit_image', dict(image_urls=[u] * n, description=loi(ng, B), width=c, height=c, seed=int(seed) + 50 * lan, no_background=True)); j = cho_job(s)
        if not j: print(ng, s[:200], flush=True); time.sleep(12); continue
        open(f'{r}job_{seed}_{B[0]}.txt', 'w').write(j)
        try: ai.cho_xong(j, f'{r}t{seed}_{B[0]}_{{}}.png', n)
        except Exception as e: print(ng, 'lại:', str(e)[-200:], flush=True); continue
        for i, b in enumerate(B): os.replace(f'{r}t{seed}_{B[0]}_{i}.png', f'{r}{b + 1}_{seed}.png')
        return f'{ng} xong'
    return f'{ng} HỎNG'
def ve(s, seed=1, n=6):
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(int(n)) as ex:
        for x in ex.map(lambda g: ve1(g, seed), ds(s)): print(x, flush=True)


def bang(ra, s, seed=1, K=3):
    K = int(K); L = ds(s); W = Image.new('RGB', (7 * C * K, len(L) * C * K), (109, 130, 106))
    for r, ng in enumerate(L):
        for b in range(7):
            p = f'{D}{ng}/{b}_{seed}.png'; a = goc(ng) if b == 0 else Image.open(p).convert('RGBA') if os.path.exists(p) else None
            if a: q = (a.width - C) // 2; a = a.crop((q, q, q + C, q + C)).resize((C * K, C * K), 0); W.paste(a, (b * C * K, r * C * K), a)
    W.save(ra)



# ---- chốt hình: mỗi cây một ô 100x120 (ô gốc 80x100 thêm lề 10); hàng s | c | w là nhìn thẳng, chéo, ngang; cột 0 = cây môn phái, 1..6 = sáu bậc (tools/vu_khi_dang.py vẽ) ----
OW, OH = 100, 120; K3 = np.ones((3, 3)); T_ = Image.Transpose
MAU_DEP = dict(kim_kiem_nam='w1 w1 w1 w1 w0 w1', kim_kiem='c0 c1 t1 c0 t1 t1', kim_giao='c1 c2 c1 a2 c1 a1', kim_giao_nu='c2 c0 a1 a0 a0 b2', moc_cung='c0 c0 c2 c0 a0 a0', moc_cung_nu='c2 c1 a0 a0 c2 c1', moc_gay_nam='p0 p0 s1 w2 s1 w0',
            moc_gay='v0 v0 v0 v0 w1 p0', thuy_truong='c1 t0 c2 c1 b1 a0', thuy_truong_nu='w1 p0 p0 p0 p0 p0', thuy_quat_nam='c1 c1 a0 c1 a0 a1', thuy_quat='s0 w1 s0 s0 s0 w0', hoa_dai_dao='c1 c2 c1 a1 a1 a0', hoa_dai_dao_nu='c1 c1 a0 a0 a0 b1',
            hoa_tieu4_nam='c1 d0 c1 a0 a1 a0', hoa_tieu4='s1 s1 w1 s0 s0 s0', tho_riu='d0 d1 d2 b2 a1 a1', tho_riu_nu='d2 c0 c0 a1 d1 a1', tho_dan_nam='c1 c1 a1 c0 c1 a1', tho_dan_nu='w0 w1 w1 w1 w0 w0')      # mẻ vẽ (a, b, c, d, t) + bản thứ mấy trong mẻ
QUAY = {'kim_kiem_nam': T_.FLIP_TOP_BOTTOM, 'kim_kiem': T_.ROTATE_180, 'moc_cung': T_.FLIP_LEFT_RIGHT, 'moc_cung_nu': T_.FLIP_LEFT_RIGHT, 'moc_gay_nam': T_.FLIP_LEFT_RIGHT, 'moc_gay': T_.FLIP_LEFT_RIGHT, 'tho_dan_nam': T_.FLIP_LEFT_RIGHT}
def dem(a, dx=10, dy=10): W = np.zeros((OH, OW, 4), np.uint8); W[dy:dy + a.shape[0], dx:dx + a.shape[1]] = a; return W
def sach(a, n=26):
    from scipy import ndimage as nd
    a = a.copy(); a[a[..., 3] < 128] = 0; a[a[..., 3] > 0, 3] = 255; l, _ = nd.label(a[..., 3] > 0, K3); z = np.bincount(l.ravel()); a[(z[l] < n) & (l > 0)] = 0; return a
def tep_dep(ng, b): import glob; m, *i = MAU_DEP[ng].split()[b - 1]; return sorted(glob.glob(f'{D}dang/{ng}_{b}_{m}*.png'))[int(''.join(i))]
# bản cuối, vẽ đúng cỡ dùng (vu_khi_dang.ve_sach): mẻ + bản thứ mấy
CHON = dict(kim_kiem_nam='w1 w1 w1 w1 w0 w1', kim_kiem='v0 v0 v0 v0 v0 v0', kim_giao='s0 s0 s1 s0 s0 s1', kim_giao_nu='s1 s1 s1 s0 s0 s1', moc_cung='s1 s1 s1 s0 s0 s0', moc_cung_nu='s0 s1 s0 s0 s0 s0', moc_gay_nam='p0 p0 s1 w2 s1 w0', moc_gay='v0 v0 v0 v0 w1 p0',
            thuy_truong='s1 s1 s0 s0 s0 s0', thuy_truong_nu='w1 p0 p0 p0 p0 p0', thuy_quat_nam='u0 u0 u0 u0 u0 u0', thuy_quat='s0 w1 s0 s0 s0 w0', hoa_dai_dao='s0 s0 s0 s0 s0 s1', hoa_dai_dao_nu='s0 s1 s0 s0 s0 s0', hoa_tieu4_nam='u0 u0 u0 u0 u0 u0', hoa_tieu4='s1 s1 w1 s0 s0 s0',
            tho_riu='s1 s1 s0 s0 s0 s0', tho_riu_nu='s0 s0 s0 s0 s1 s0', tho_dan_nam='s0 s0 s0 s0 s0 s0', tho_dan_nu='w0 w1 w1 w1 w0 w0')
def tep(ng, b):
    import glob, re; m, *i = CHON[ng].split()[b - 1]; return sorted(glob.glob(f'{D}dang/{ng}_{b}_{m}[0-9]*.png'), key=lambda p: [int(x) for x in re.findall(r'\d+', os.path.basename(p))])[int(''.join(i))]
def truc(a, ng):      # (đầu cán, giữa, đầu kia) dọc trục 45 độ và chỗ cán theo bề ngang
    y, x = np.nonzero(a[..., 3] > 0); d = 1 if ng in QUAY and ng != 'kim_kiem' else -1; t = (x + d * y) / 2 ** .5; p = (y - d * x) / 2 ** .5; q = np.bincount(np.round(p + 200).astype(int), minlength=500); w = np.convolve(q, np.ones(5), 'same'); return t.min(), t.max(), float(w.argmax() - 200), d
def cay(ng, b):      # hình nhìn thẳng của bậc b, đặt trùng chỗ cây gốc: trùng đường cán, giữa trùng giữa (kiếm thì trùng chuôi)
    g = dem(np.array(Image.open(f'{VK}{ng}_s.png').convert('RGBA')))
    if b == 0: return g
    a = Image.open(tep(ng, b)).convert('RGBA'); a = sach(np.array(a.transpose(QUAY[ng]) if ng in QUAY else a)); a = np.array(Image.fromarray(a).crop(Image.fromarray(a).getbbox())); h, w = a.shape[:2]
    if 'tieu' in ng: ys, xs = np.nonzero(g[..., 3]); dx, dy = round((xs.min() + xs.max() + 1 - w) / 2), round((ys.min() + ys.max() + 1 - h) / 2)
    else:
        A, B, d = truc(g, ng), truc(a, ng), truc(g, ng)[3]; dp = A[2] - B[2]; dt = (A[0] - B[0] if ng == 'kim_kiem_nam' else A[1] - B[1] if ng == 'kim_kiem' else (A[0] + A[1] - B[0] - B[1]) / 2)      # chuôi: kiếm nam ở góc trái trên, kiếm nữ ở góc phải trên
        dx, dy = round((dt - d * dp) / 2 ** .5), round((d * dt + dp) / 2 ** .5)
    dx, dy = min(max(dx, 0), OW - w), min(max(dy, 0), OH - h); return dem(a, dx, dy)


def lon4(A):      # phóng 4 lần kiểu EPX hai lượt: nét xoay không răng cưa mà không sinh màu mới
    for _ in range(2):
        H, W = A.shape[:2]; P = np.pad(A, ((1, 1), (1, 1), (0, 0)), 'edge'); eq = lambda x, y: (x == y).all(-1); a, b, c, d, p = P[:-2, 1:-1], P[1:-1, 2:], P[1:-1, :-2], P[2:, 1:-1], A; R = np.zeros((2 * H, 2 * W, 4), A.dtype); f = lambda t, v: np.where(t[..., None], v, p)
        R[::2, ::2] = f(eq(c, a) & ~eq(c, d) & ~eq(a, b), a); R[::2, 1::2] = f(eq(a, b) & ~eq(a, c) & ~eq(b, d), b); R[1::2, ::2] = f(eq(d, c) & ~eq(d, b) & ~eq(c, a), c); R[1::2, 1::2] = f(eq(b, d) & ~eq(b, a) & ~eq(d, c), d); A = R
    return A
def dat_affine(A, M, t, W, H, s=5, nguong=.5):      # vẽ A theo q -> M q + t; mỗi điểm lấy màu chiếm nhiều nhất trong ô vuông của nó
    B = lon4(A); N = np.linalg.inv(M); g = (np.arange(s) + .5) / s - .5; yy, xx = np.mgrid[:H, :W]; S = []
    for dy in g:
        for dx in g:
            X, Y = xx + dx - t[0], yy + dy - t[1]; u, v = N[0, 0] * X + N[0, 1] * Y, N[1, 0] * X + N[1, 1] * Y; iu, iv = np.floor((u + .5) * 4).astype(int), np.floor((v + .5) * 4).astype(int); o = (iu >= 0) & (iv >= 0) & (iu < B.shape[1]) & (iv < B.shape[0]); c = np.zeros((H, W, 4), np.int64); c[o] = B[iv[o], iu[o]]; S.append(np.where(c[..., 3] > 127, c[..., 0] << 16 | c[..., 1] << 8 | c[..., 2], -1))
    S = np.stack(S, -1); co = (S >= 0).sum(-1); R = np.zeros((H, W, 4), np.uint8)
    for y, x in np.argwhere(co >= nguong * s * s): v, n = np.unique(S[y, x][S[y, x] >= 0], return_counts=True); c = int(v[n.argmax()]); R[y, x] = (c >> 16, c >> 8 & 255, c & 255, 255)
    return R


def tim_affine(ng, k):      # cây gốc nhìn thẳng -> cây gốc nhìn hướng k: (M, t) trong ô 80x100
    f = f'{D}{ng}/affine_{k}.npy'
    if os.path.exists(f): q = np.load(f); return q[:4].reshape(2, 2), q[4:]
    from scipy.optimize import minimize; import do_vu_khi as dv
    G = dv.mau_goc(ng); F = np.array(Image.open(f'{VK}{ng}_{k}.png').convert('RGBA')); P = G['st'] @ G['R'] + G['q0']; B = np.where(dv.ban(F, G) == 1, 1., np.where(F[None, ..., 3] > 127, .25, -1.)).astype(np.float32); from scipy import ndimage as nd
    B = np.stack([nd.gaussian_filter(np.pad(b, 20, constant_values=-1.), .7) for b in B])
    def diem(p, tru=0): M = p[:4].reshape(2, 2); q = P @ M.T + p[4:]; return -(sum(nd.map_coordinates(B[i], (q[G['k'] == i, 1] + 20, q[G['k'] == i, 0] + 20), order=1, mode='nearest').sum() for i in range(dv.NHOM)) / len(P) * abs(np.linalg.det(M)) ** .5)
    fy, fx = np.nonzero(F[..., 3] > 127); T = []; r = dv.khung(F, G, G['st'][::7], G['k'][::7])
    for M in [np.array([[np.cos(g) * a, -np.sin(g) * b], [np.sin(g) * a, np.cos(g) * b]]) @ G['R'] for _, _, _, g, a, b in r[:4]]: q = P @ M.T; t = np.array([(fx.min() + fx.max()) / 2 - (q[:, 0].min() + q[:, 0].max()) / 2, (fy.min() + fy.max()) / 2 - (q[:, 1].min() + q[:, 1].max()) / 2]); o = minimize(diem, np.r_[M.ravel(), t], method='Powell', options=dict(maxiter=12, xtol=.002)); T.append((o.fun, o.x))
    p = min(T, key=lambda z: z[0])[1]; np.save(f, p); return p[:4].reshape(2, 2), p[4:]
EP = {('thuy_quat', 'c'): .78, ('thuy_quat_nam', 'c'): .78, ('thuy_quat', 'w'): .36, ('thuy_quat_nam', 'w'): .36, ('hoa_tieu4', 'c'): .78, ('hoa_tieu4_nam', 'c'): .78, ('hoa_tieu4', 'w'): .42, ('hoa_tieu4_nam', 'w'): .42}      # quạt, tiêu nhìn nghiêng: ép bề ngang mà giữ viền
def chot(ng):
    from vu_khi_deo import nghieng
    os.makedirs(D + 'chot', exist_ok=True); W = np.zeros((3 * OH, 7 * OW, 4), np.uint8); o = lambda r, b: np.s_[r * OH:r * OH + OH, b * OW:b * OW + OW]
    for b in range(7): W[o(0, b)] = cay(ng, b)
    for r, k in ((1, 'c'), (2, 'w')):      # nhìn chéo, nhìn ngang: vẫn đúng hình nhìn thẳng, chỉ lật cho cùng chiều nghiêng rồi dời tâm về chỗ cây gốc. Không bóp, không xoay điểm ảnh nào (user chê vỡ nét 29/12)
        if not os.path.exists(f'{VK}{ng}_{k}.png') or (k == 'w' and 'dan' in ng): continue
        g = dem(np.array(Image.open(f'{VK}{ng}_{k}.png').convert('RGBA'))); W[o(r, 0)] = g; h = lambda a: (lambda y, x: np.sign(((y - y.mean()) * (x - x.mean())).sum()))(*np.nonzero(a[..., 3])); tam = lambda a: (lambda q: ((q[0] + q[2]) / 2, (q[1] + q[3]) / 2))(Image.fromarray(a).getbbox()); lat = 'tieu' not in ng and k == 'c' and h(g) != h(W[o(0, 0)]); cx, cy = tam(g)
        for b in range(1, 7):
            a = W[o(0, b)]; a = a[:, ::-1] if lat else a; q = Image.fromarray(a).getbbox(); a = a[q[1]:q[3], q[0]:q[2]]; W[o(r, b)] = dem(a, min(max(round(cx - a.shape[1] / 2), 0), OW - a.shape[1]), min(max(round(cy - a.shape[0] / 2), 0), OH - a.shape[0]))
    Image.fromarray(W).save(f'{D}chot/{ng}.png'); return ng
def chot_het(s, n=8):
    from multiprocessing import Pool
    with Pool(int(n)) as p:
        for x in p.imap_unordered(chot, ds(s)): print(x, end=' ', flush=True)


DEO = {('thuy_quat', 'west'): (-7, 0), ('thuy_quat_nam', 'west'): (-1, 0), ('hoa_tieu4_nam', 'west'): (-3, 0), ('hoa_tieu4', 'west'): (-3, 0), ('moc_cung', 'west'): (-8, 0)}      # chỉnh tay cho bậc 1..6: (người, hướng) -> (dời x, dời y)
SAU_NGANG = {'thuy_quat_nam', 'hoa_tieu4_nam', 'hoa_tieu4', 'thuy_quat'}      # quạt, tiêu: nhìn ngang thì nằm sau lưng, ló nửa cái ra sau, không bóp dẹt
def cho_deo(ng, h, b):      # (hàng hình, lật, x, y, trước thân, cắt trái)
    import json; k, lat, x, y, tr, ngan, cat = json.load(open(VK + 'dat.json', encoding='utf8'))[ng][h]
    if b: dx, dy = DEO.get((ng, h), DEO.get(('*', h), (0, 0))); x, y = x + dx, y + dy; tr = 0 if h == 'west' else tr; x += 0
    return k, lat, x, y, tr, cat
def tam_deo(ng, b):      # tấm vũ khí đeo lưng của bậc b: 5 hướng x (sau thân | trước thân), ô 144, đúng chỗ như chot_phoi.vk_nguyen
    import json, chot_phoi as cp; O = cp.O; V = np.zeros((2 * O, 5 * O, 4), np.uint8)
    if b == 0: return cp.tam(f'{cp.RA}{ng}_vk.png')
    C = np.array(Image.open(f'{D}chot/{ng}.png'))
    for j, h in enumerate(cp.HUONG):
        k, lat, x, y, tr, cat = cho_deo(ng, h, b); r = 'scw'.index(k); a = C[r * OH:r * OH + OH, b * OW:b * OW + OW]; a = a[:, ::-1] if lat else a; W = np.zeros((O + 80, O + 80, 4), np.uint8); W[30 + y:30 + y + OH, 30 + x:30 + x + OW] = a; W[:, :40 + cat] = 0; V[tr * O:tr * O + O, j * O:j * O + O] = W[40:40 + O, 40:40 + O]
    return V
def bang_deo(ra, s, K=2):      # người mặc áo bậc b đeo vũ khí bậc b, năm hướng đứng yên
    import chot_phoi as cp; K = int(K); L = ds(s); O = cp.O; w, h_ = 84, 100; W = Image.new('RGB', (7 * 5 * w * K, len(L) * h_ * K), (109, 130, 106))
    for i, ng in enumerate(L):
        N, _, J = cp.nap(ng)
        for b in range(7):
            A = N if b == 0 else np.array(Image.open(f'gen_ai/trang_bi/mac_do/{ng}/ao_{b}.png').convert('RGBA')) if os.path.exists(f'gen_ai/trang_bi/mac_do/{ng}/ao_{b}.png') else N; V = tam_deo(ng, b)
            for j, h in enumerate(cp.HUONG): f = Image.fromarray(cp.ghep(A, V, J, 'dung', h, 0)).crop((30, 14, 30 + w, 14 + h_)).resize((w * K, h_ * K), 0); W.paste(f, ((b * 5 + j) * w * K, i * h_ * K), f)
    W.save(ra); print(W.size)


if __name__ == '__main__': globals()[sys.argv[1]](*sys.argv[2:])
