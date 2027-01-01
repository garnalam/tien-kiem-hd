"""Sáu bậc mũ + giáp cho 18 người (kiếm nam, giáo nam đã có ở giap_ve.py). Mũ và giáp cùng bậc vẽ chung MỘT lần: 9 dáng, 10 lượt (edit_image 80x80).
   Người cùng vùng chung màu, chung tên; nam nữ khác dáng.
   PIXELLAB_KHOA=3 python tools/do_vung.py ve <người,người> <bậc 1-6,...> <seed>   -> gen_ai/trang_bi/do_vung/<người>/<bậc>_<seed>/ve_0..8.png
   python tools/do_vung.py bang <ra.png> <người> <bậc_seed,...> [K]"""
import os, sys; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image
import giap_ve as g
D = 'gen_ai/trang_bi/do_vung/'; MAU = g.MAU
# người: (vùng, nữ?, tóc và mặt phải giữ)
NG = {'kim_kiem': ('Kim', 1, 'long dark purple black hair'), 'kim_giao_nu': ('Kim', 1, 'long dark brown black hair'),
      'moc_cung': ('Mộc', 0, 'messy brown hair with a short ponytail'), 'moc_gay_nam': ('Mộc', 0, 'dark green hair with a round top bun'), 'moc_cung_nu': ('Mộc', 1, 'long brown hair in a high ponytail'), 'moc_gay': ('Mộc', 1, 'very long dark brown hair with a round top bun'),
      'thuy_truong': ('Thủy', 0, 'short dark purple hair with a round top bun'), 'thuy_quat_nam': ('Thủy', 0, 'long pale silver blue hair with a small top knot'), 'thuy_truong_nu': ('Thủy', 1, 'very long wavy dark purple hair with a round top bun'), 'thuy_quat': ('Thủy', 1, 'long dark navy hair with a round top bun'),
      'hoa_dai_dao': ('Hỏa', 0, 'messy dark red brown hair with a spiky ponytail'), 'hoa_tieu4_nam': ('Hỏa', 0, 'messy fiery red brown hair with a spiky ponytail, and the black mask over his mouth'), 'hoa_dai_dao_nu': ('Hỏa', 1, 'long fiery red hair with a round top bun'), 'hoa_tieu4': ('Hỏa', 1, 'long dark red hair with a round top bun'),
      'tho_riu': ('Thổ', 0, 'messy dark red brown hair with a spiky ponytail'), 'tho_dan_nam': ('Thổ', 0, 'long dark brown hair with a round top bun'), 'tho_riu_nu': ('Thổ', 1, 'red brown hair with a round top bun and one long braid down the back'), 'tho_dan_nu': ('Thổ', 1, 'very long dark red hair with a round top bun')}
# vùng: mỗi bậc (vải hoặc giáp chính, viền, vải phụ, màu nhấn, ngọc, mũ)
MAU_V = {
 'Kim': [('ivory white', 'black', 'ivory white', 'crimson red', 'red', 'black'), ('black', 'bright gold', 'ivory white', 'crimson red', 'crimson red', 'black'), ('dark midnight steel', 'bright gold', 'dark steel', 'crimson red', 'red', 'dark midnight steel'), ('bright white', 'bright gold', 'bright white', 'cobalt blue', 'cobalt blue', 'bright gold'), ('black', 'bright gold', 'black', 'crimson red', 'red', 'black'), ('shining gold', 'bright gold', 'bright white', 'crimson red', 'crimson red', 'shining gold')],
 'Mộc': [('warm cream', 'dark forest green', 'warm cream', 'fresh leaf green', 'green', 'dark forest green'), ('dark walnut brown', 'pale gold', 'light jade green', 'leaf green', 'emerald green', 'dark walnut brown'), ('deep emerald green', 'bright gold', 'dark emerald', 'ivory white', 'amber', 'deep emerald green'), ('bright white', 'jade green and gold', 'pale mint white', 'jade green', 'emerald green', 'bright gold'), ('very dark forest green', 'bright gold', 'very dark forest green', 'bright jade green', 'emerald green', 'very dark forest green'), ('polished jade green', 'bright gold', 'bright white', 'deep emerald green', 'golden amber', 'bright gold')],
 'Thủy': [('pale pearl white', 'navy blue', 'pale pearl white', 'sky blue', 'sky blue', 'navy blue'), ('dark navy', 'bright silver', 'light ice blue', 'turquoise', 'turquoise', 'dark navy'), ('deep ocean blue', 'bright gold', 'dark ocean blue', 'bright turquoise', 'turquoise', 'deep ocean blue'), ('bright white', 'bright silver', 'bright white', 'turquoise', 'turquoise', 'bright silver'), ('midnight navy', 'bright silver', 'midnight navy', 'bright turquoise', 'turquoise', 'midnight navy'), ('shining silver white', 'pale gold', 'bright white', 'royal sapphire blue', 'sapphire blue', 'shining silver white')],
 'Hỏa': [('warm sand beige', 'dark maroon', 'warm sand beige', 'bright orange red', 'orange', 'dark maroon'), ('black', 'copper gold', 'crimson red', 'bright orange', 'glowing amber', 'black'), ('blackened steel', 'bright gold', 'black', 'blazing orange', 'orange', 'blackened steel'), ('bright scarlet red', 'bright gold', 'warm white', 'scarlet red', 'glowing amber', 'bright gold'), ('deep dark maroon', 'bright gold', 'deep dark maroon', 'blazing orange', 'amber', 'deep dark maroon'), ('flame red', 'bright gold', 'black', 'bright orange red', 'glowing amber', 'bright gold')],
 'Thổ': [('light tan cream', 'dark brown', 'light tan cream', 'ochre yellow', 'yellow', 'dark brown'), ('chestnut brown', 'bronze gold', 'warm cream', 'ochre yellow', 'jade green', 'chestnut brown'), ('polished bronze', 'bright gold', 'dark brown', 'ochre yellow', 'jade green', 'polished bronze'), ('warm cream white', 'amber gold', 'warm cream white', 'warm chestnut brown', 'jade green', 'amber gold'), ('dark chocolate brown', 'bright gold', 'dark chocolate brown', 'amber yellow', 'amber', 'dark chocolate brown'), ('polished amber bronze', 'bright gold', 'warm cream white', 'deep russet brown', 'jade green', 'bright gold')]}
AO = ({     # nam
 1: 'the simple neat cloth robe of a young martial arts student: a clean {a} cross collar robe with a wide {b} collar edge and {b} hem that ends at the knees, narrow sleeves, dark forearm wraps, a {d} silk belt with one short hanging end, dark trousers and black boots. Slim, narrow waist',
 2: 'light leather armour: a fitted {a} leather vest with {b} edges and one round {b} disc brooch with a {e} centre in the middle of the chest, small {a} leather shoulder caps with {b} rims, over a {c} robe that ends at the knees, {a} leather bracers and boots, a {d} sash at the waist',
 3: 'a battle suit of scale armour: a knee long coat of {a} scales with {b} rims, a {b} phoenix breastplate with its wings spread across the chest, rounded {b} shoulder guards that hug the shoulders, {a} bracers and boots, and a {d} cape fastened at the shoulders that falls straight down his back to the knees',
 4: 'elegant winged armour: a {a} breastplate with {b} rims and a {e} gem in the middle, shoulder guards made of layered {b} crane feathers that hug the upper arms, a {c} robe skirt with {b} edges, a wide {d} sash and a {d} cape split into two swallow tails with {b} edges',
 5: 'a grand long {a} war coat with a high collar that opens at the front, with broad {b} borders of curling clouds along every edge and {d} lining, {a} shoulder guards and bracers with {b} rims, a {b} belt, and a long {a} cape with a border of curling {b} clouds',
 6: 'supreme lotus armour: layered {a} lotus petal shoulder guards with {b} rims, a {a} breastplate with a round {e} gem inside an open lotus flower, a {b} belt, long petal shaped plates over a {c} robe skirt, {a} bracers and boots, and a {d} cape with a broad {b} embroidered hem'},
 {          # nữ: kín đáo, váy dài
 1: 'the simple neat dress of a young martial arts student: a clean {a} cross collar robe with a wide {b} collar edge, long sleeves gathered at the wrist, a high {d} silk waist belt tied with one bow, and a long {a} pleated skirt with a {b} hem that reaches her ankles, dark cloth shoes',
 2: 'light leather armour for a lady warrior: a neat {a} leather vest with {b} edges and one round {b} disc brooch with a {e} centre at the high closed collar, small {a} shoulder caps with {b} rims, long {c} sleeves with {a} leather bracers, a {d} sash, and a long {c} skirt with an {a} leather front panel',
 3: 'slim scale armour of a lady general: a neat coat of {a} scales with {b} rims and a high collar, one large round polished {b} mirror disc with a {e} centre in the middle of the chest, small rounded {b} shoulder guards that hug the shoulders, long side split scale skirts over dark trousers, {a} bracers and boots, and a {d} cape that falls straight down her back to the knees',
 4: 'elegant feather armour: a {a} bodice with {b} rims, a high collar and a {e} gem at the chest, a short shoulder cape made of layered {b} crane feathers, long narrow {c} sleeves, a wide {d} sash, and a long {c} skirt opening at the front like folded wings with {d} inner layers and {b} edges',
 5: 'a noble long {a} coat dress with a high collar and wide sleeves, with broad {b} borders of curling clouds along every edge and {d} lining, a {b} belt with a {d} sash, small {a} shoulder plates with {b} rims, the skirt reaches the ankles',
 6: 'supreme lotus armour of a lady: layered {a} lotus petal shoulder guards with {b} rims, a {a} breastplate with a high collar and a round {e} gem inside an open lotus flower, a {b} belt, a long layered {c} skirt under petal shaped {a} plates, {a} bracers, and a long {d} cape with a broad {b} embroidered hem'})
MU = ({
 1: 'his hair bun or ponytail keeps its original shape and is tied at its root by a narrow {f} cloth band with {b} edge and one slim straight golden hairpin through it, with two short {d} silk ribbon tails hanging at the back of the head',
 2: 'a clearly visible {f} forehead band that runs straight across the forehead on top of the front hair and all around the head, the whole band is visible from every side, with one round golden ornament with a {e} gem in the middle of the forehead, tied behind the head in a knot with two {f} ribbon tails',
 3: 'an ancient East Asian warrior helmet of {f} with a golden brow guard shaped like spread phoenix wings, a scale neck guard, and one {d} horsehair plume at the top that falls backwards; the helmet covers the whole top of the head, the bun and the ponytail are completely hidden inside it so that only the {d} plume is on top, the face is completely visible, no horns',
 4: 'a small crown of {f} shaped like two folded crane wings with a {e} gem in the middle, worn around the hair bun at the top of the head, with two thin {d} ribbon tails behind',
 5: 'a deep {f} cloth hood with a broad {b} border of curling clouds pulled over the whole head, the hair bun is flattened and completely hidden inside the smooth round hood and nothing sticks out of it, the face is completely visible, some front hair shows under the edge',
 6: 'a majestic open lotus crown of {f} with a {e} gem in the middle, worn around the hair bun at the top of the head, with two {d} silk ribbons with {b} ends hanging behind the ears'},
 {
 1: 'her hair is held by one slim golden hairpin with a small {d} silk flower and two short {d} ribbon tails at the back of the head',
 2: 'a clearly visible slim {f} forehead band, worn over the hair all around the head, with one {e} drop shaped gem in a golden setting in the middle of the forehead, tied at the back of the head in a neat bow with two {f} ribbon tails',
 3: 'an ancient East Asian lady general helmet of {f}: a smooth round bowl with golden ribs, a golden brow guard shaped like a flat phoenix with folded feathers lying close on the forehead, a short scale neck guard, and one {d} horsehair plume on a small golden finial at the top that falls backwards; nothing sticks out at the sides, no side wings, no horns; the helmet hides the hair bun, the long hair flows out below it, the face is completely visible',
 4: 'an elegant phoenix crown of {f} with fine upright feathers and a {e} gem in the middle, worn at the front of the hair bun, with two thin {d} ribbon tails behind',
 5: 'a soft {f} hood with a broad {b} border of curling clouds pulled over the whole head, the hair bun is completely hidden inside the hood and nothing sticks out of it, the face is completely visible, some front hair shows under the edge',
 6: 'a majestic open lotus crown of {f} with a {e} gem in the middle at the top of the head, with a short bead tassel at each side and two {d} silk ribbons with {b} ends hanging behind'})
BANG = {'Kim': ('black', 'crimson red with gold edges'), 'Mộc': ('fresh leaf green', 'ivory white with gold edges'), 'Thủy': ('bright sky blue', 'bright white with silver edges'), 'Hỏa': ('warm sand beige', 'bright gold'), 'Thổ': ('ochre yellow', 'warm cream white with gold edges')}
def loi(ng, bac):
    v, nu, toc = NG[ng]; a, b, c, d, e, f = MAU_V[v][bac - 1]; f = BANG[v][bac - 1] if bac < 3 else f; f = 'deep sapphire blue with silver edges' if ng == 'thuy_quat_nam' and bac < 3 else f; f = 'bright gold with sapphire blue edges' if ng == 'thuy_quat_nam' and bac in (4, 6) else f; m = dict(a=a, b=b, c=c, d=d, e=e, f=f); ong, cua = (('She', 'her') if nu else ('He', 'his'))
    return (f'Costume change for a small game character: the previous costume, cape, fur and hair ornaments are replaced by a complete new matching outfit, fully covered from neck to boots. {ong} wears: Clothes: {AO[nu][bac].format(**m)}. Headwear: {MU[nu][bac].format(**m)}. '
            f'{cua.capitalize()} face, eyes, skin, {toc}, {cua} pose, body size, bare hands and feet position stay exactly the same in every frame. The outfit is worn tightly on this small chibi body and bends with it, not wider than the original figure, no loose floating pieces. '
            'It is the same outfit and the same headwear with the same colours in every frame, seen from the matching side: in the frames from behind the back of the headwear and of the clothes is shown. The headwear is refined and in proportion, not oversized, and stands out clearly from the hair. '
            'Ancient Vietnamese and Chinese wuxia style, noble and serious. Bold clean shapes, smooth flat shading with few colours, thin dark outline, crisp clean pixel art, no noise, no tiny scattered dots. No weapon, no cross shape, no text.')
CAO = ('hoa_tieu4_nam', 'moc_cung_nu', 'tho_dan_nam')
def dang(ng):
    '''[(dáng, x0, y0, cỡ)] của các dáng đem vẽ'''
    if ng in CAO: M = [MAU[i] for i in (0, 1, 2, 4)]; n = 96
    else: M = MAU; n = 80
    R = []
    for m in M:
        A = np.array(g.o(ng, *m))[..., 3] > 0; cuoi = np.nonzero(A.any(1))[0][-1]; xs = np.nonzero(A.any(0))[0]
        x0 = 32 if n == 80 else int(np.clip((xs[0] + xs[-1] + 1) // 2 - 48, 0, 48))
        R.append((m, x0, 25 if ng in ('kim_kiem', 'kim_giao_nu', 'moc_cung') else int(cuoi) - n + 1, n))
    return R
def ve(ngs, bacs, seed=1, tu=None):      # tu='1_1': lấy hình đã mặc bộ đó làm gốc (váy dài kín, khỏi bị bộ lọc chặn nhầm)
    import cuoi_ngua_ai as ai; from thay_ao import cho_job; from concurrent.futures import ThreadPoolExecutor
    U = {}
    for ng in ngs.split(','):
        q = f'{D}{ng}/goc/'; os.makedirs(q, exist_ok=True); P = dang(ng)
        for i, (m, x, y, n) in enumerate(P): g.o(ng, *m).crop((x, y, x + n, y + n)).save(f'{q}{i}.png')
        with ThreadPoolExecutor(5) as ex: U[ng] = list(ex.map(lambda i: ai.tai_len(f'{D}{ng}/{tu}/ve_{i}.png' if tu else f'{q}{i}.png'), range(len(P))))
    def mot(x):
        ng, b = x; d = f'{D}{ng}/{b}_{seed}/'; os.makedirs(d, exist_ok=True)
        n = len(U[ng]); c = 96 if ng in CAO else 80
        if os.path.exists(d + f've_{n - 1}.png'): return
        import time
        for lan in range(5):       # bị bộ lọc nhầm hoặc hàng đợi đầy thì thử lại, hỏng không mất lượt
            t = loi(ng, b); assert len(t) < 2000, (ng, b, len(t)); j = cho_job(ai.mcp('edit_image', dict(image_urls=U[ng], description=t, width=c, height=c, seed=int(seed) + 50 * lan, no_background=True)))
            if not j: time.sleep(20); continue
            open(d + 'job.txt', 'w').write(j)
            try: ai.cho_xong(j, d + 've_{}.png', n); print(ng, b, 'xong', flush=True); return
            except Exception as e: print(ng, b, 'lại:', str(e)[-160:], flush=True)
    with ThreadPoolExecutor(8) as ex: list(ex.map(mot, [(ng, int(b)) for ng in ngs.split(',') for b in bacs.split(',')]))
def mu_giao(bacs='1,2,3,4,5,6'):      # giáo nam đã có giáp, chỉ thêm mũ cùng bậc
    import cuoi_ngua_ai as ai; from thay_ao import cho_job; from concurrent.futures import ThreadPoolExecutor; import time
    def mot(b):
        d = f'{D}kim_giao/{b}_mu/'; q = f'{D}kim_giao/{b}_goc/'; os.makedirs(d, exist_ok=True); os.makedirs(q, exist_ok=True)
        if os.path.exists(d + 've_8.png'): return
        U = []
        for i in range(9): Image.fromarray(g.mac('kim_giao', g.CHON[b - 1][1], i)[25:105, 32:112]).save(f'{q}{i}.png'); U.append(ai.tai_len(f'{q}{i}.png'))
        a_, b_, c_, d_, e_, f_ = MAU_V['Kim'][b - 1]; f_ = {1: 'crimson red silk', 2: BANG['Kim'][1]}.get(b, f_); m = MU[0][b].format(b='golden', d=d_, e=e_, f=f_)
        if b in (1, 4, 6): m = m.replace('his hair bun or ponytail is held by', 'his black hair is gathered on top in one small neat black topknot that is held by').replace('worn around the hair bun at the top of the head', 'worn around one small neat black topknot at the top of the head')
        t = ('Take off his old golden crown and the big white plume completely in every frame, nothing white remains above or behind the head. New headwear: ' + m + '. His face, eyes, skin, messy short black hair, pose, body and all of his armour, clothes, cape and boots stay exactly the same in every frame. '
             'It is the same headwear with the same colours in every frame, seen from the matching side. The headwear is refined and in proportion, not oversized, and stands out clearly from the black hair. Ancient Vietnamese and Chinese wuxia style, noble and serious, smooth flat shading, thin dark outline, crisp clean pixel art, no noise, no text.')
        for lan in range(5):
            j = cho_job(ai.mcp('edit_image', dict(image_urls=U, description=t, width=80, height=80, seed=1 + 50 * lan, no_background=True)))
            if not j: time.sleep(20); continue
            try: ai.cho_xong(j, d + 've_{}.png', 9); print('mũ', b, 'xong', flush=True); return
            except Exception as e: print('mũ', b, 'lại:', str(e)[-160:], flush=True)
    with ThreadPoolExecutor(6) as ex: list(ex.map(mot, [int(b) for b in bacs.split(',')]))
def bang(ra, ng, ten, K=3):
    K = int(K); T = ['goc'] + ten.split(','); c = 96 if ng in CAO else 80; W = Image.new('RGB', (len(dang(ng)) * c * K, len(T) * c * K), (109, 130, 106))
    for j, t in enumerate(T):
        for i in range(9):
            p = f'{D}{ng}/{t}/{"" if t == "goc" else "ve_"}{i}.png'
            if os.path.exists(p): a = Image.open(p).convert('RGBA'); a = a.resize((a.width * K, a.height * K), 0); W.paste(a, (i * a.width, j * a.height), a)
    W.save(ra)
# bản chọn: seed của từng (người, bậc); không khai thì lấy seed 1
CHON = {('kim_kiem', 2): 2, ('kim_kiem', 3): 2, ('kim_giao_nu', 2): 3, ('moc_cung', 2): 3, ('thuy_truong', 2): 3, ('thuy_quat_nam', 2): 3, ('thuy_truong_nu', 2): 3, ('thuy_quat', 2): 3, ('thuy_truong', 3): 2, ('thuy_quat_nam', 3): 2, ('thuy_truong_nu', 3): 2, ('thuy_quat', 3): 2, ('thuy_truong_nu', 1): 2, ('hoa_tieu4', 5): 2, ('hoa_tieu4_nam', 1): 2, ('tho_riu', 3): 2, ('thuy_truong', 5): 2, ('tho_riu_nu', 3): 7}
TEN_V = {'Kim': 'Bạch Kim', 'Mộc': 'Thanh Mộc', 'Thủy': 'Huyền Thủy', 'Hỏa': 'Xích Hỏa', 'Thổ': 'Hoàng Thổ'}
BAC = [('Bố Y', 'Trâm', 'Cấp 1'), ('Bì Giáp', 'Ngạch', 'Cấp 5'), ('Lân Giáp', 'Khôi', 'Cấp 13'), ('Vũ Giáp', 'Mão', 'Cấp 20'), ('Vân Giáp', 'Phong Mạo', 'Cấp 30'), ('Liên Giáp', 'Quan', 'Cấp 40')]
HET = {'Kim': ['kim_kiem_nam', 'kim_giao', 'kim_kiem', 'kim_giao_nu'], 'Mộc': ['moc_cung', 'moc_gay_nam', 'moc_cung_nu', 'moc_gay'], 'Thủy': ['thuy_truong', 'thuy_quat_nam', 'thuy_truong_nu', 'thuy_quat'],
       'Hỏa': ['hoa_dai_dao', 'hoa_tieu4_nam', 'hoa_dai_dao_nu', 'hoa_tieu4'], 'Thổ': ['tho_riu', 'tho_dan_nam', 'tho_riu_nu', 'tho_dan_nu']}
def mac(ng, bac, i, seed=None):      # ô 144: người mặc bộ bậc `bac` ở dáng thứ i của dang(ng); chỗ AI chỉ lệch màu chút ít thì lấy lại điểm gốc (mặt, tay, tóc)
    from scipy import ndimage as nd
    m, x, y, n = dang(ng)[i]; P = np.array(g.o(ng, *m)); A = np.array(Image.open(f'{D}{ng}/{bac}_{seed or CHON.get((ng, bac), 1)}/ve_{i}.png').convert('RGBA')).astype(int)
    A[A[..., 3] < 128] = 0; A[A[..., 3] >= 128, 3] = 255; F = np.zeros((144 + 60, 144 + 60, 4), int); F[y:y + n, x:x + n] = A; F = F[:144, :144]
    G = P.astype(int); gan = (np.abs(F - G).max(-1) <= 14) & (G[..., 3] > 0) & (F[..., 3] > 0) & (np.mgrid[:144, :144][0] < 62); F = np.where((gan & (bac not in (3, 5)))[..., None], G, F).astype(np.uint8)      # khôi và mũ trùm: tóc cũ tối màu dễ lẫn vào vải
    l, k = nd.label(F[..., 3] > 0, np.ones((3, 3))); z = np.bincount(l.ravel()); z[0] = 0; F[z[l] < 6] = 0
    if ng == 'tho_riu' and m[1] in ('north', 'north-west'):      # vài chấm trắng lẻ cạnh tai: chép điểm tối kề bên
        sang = (F[..., :3].min(-1) > 170) & (F[..., 3] > 0) & (np.mgrid[:144, :144][0] < 70); l, k = nd.label(sang, np.ones((3, 3))); z = np.bincount(l.ravel()); z[0] = 0
        for yy, xx in zip(*np.nonzero((z[l] > 0) & (z[l] <= 3))):
            Q = F[yy - 1:yy + 2, xx - 1:xx + 2].reshape(-1, 4); Q = Q[Q[:, 3] > 0]; F[yy, xx] = Q[Q[:, :3].sum(-1).argmin()]
    return F
def hinh(ng, bac, huong):      # 'south-west' hoặc 'north', lúc đứng
    if ng in ('kim_kiem_nam', 'kim_giao'):
        i = {'south-west': 1, 'north': 4}[huong]; p = f'{D}kim_giao/{bac}_mu/ve_{i}.png'
        if ng == 'kim_giao' and os.path.exists(p): F = np.zeros((144, 144, 4), np.uint8); F[25:105, 32:112] = np.array(Image.open(p).convert('RGBA')); return Image.fromarray(F)
        return g.day_du(ng, bac - 1, i, False)
    i = [m[1] for m, *_ in dang(ng)].index(huong); return Image.fromarray(mac(ng, bac, i))
def co(ng):
    import re; s = open('nhan_vat/nhan_vat.gd', encoding='utf8').read(); s = s[s.index('const CO_NGUOI'):]; m = re.search(rf'"{ng}": ([\d.]+)', s[:s.index('}')]); return float(m[1]) if m else 1.0
def phong(a, ng, K):      # phóng K lần theo cỡ người trong game, nét vẫn gọn
    k = co(ng); return a.resize((a.width * K, a.height * K), 0) if k == 1 else a.resize((a.width * K * 4, a.height * K * 4), 0).resize((round(a.width * K * k), round(a.height * K * k)), Image.BOX)
def vung(ra, v, K=3):
    from PIL import ImageDraw, ImageFont; f = lambda n, b='b': ImageFont.truetype(f'C:/Windows/Fonts/segoeui{b}.ttf', n); K = int(K); w, h, T, G = 82, 96, 60, 24
    W = Image.new('RGB', (3 * 4 * w * K + 2 * G, 2 * (2 * h * K + T) + G), (50, 60, 53)); d = ImageDraw.Draw(W)
    for j, (giap, mu, cap) in enumerate(BAC):
        X, Y = j % 3 * (4 * w * K + G), j // 3 * (2 * h * K + T + G); d.rectangle((X, Y, X + 4 * w * K - 1, Y + 2 * h * K + T - 1), fill=(84, 98, 84)); t = f'{j + 1}. {TEN_V[v]} {giap}, {mu}'
        d.text((X + 16, Y + 10), t, font=f(29), fill=(255, 214, 120)); d.text((X + 32 + d.textlength(t, font=f(29)), Y + 19), cap, font=f(20), fill=(165, 212, 255))
        for k, ng in enumerate(HET[v]):
            for r, hg in enumerate(('south-west', 'north')):
                a = phong(hinh(ng, j + 1, hg), ng, K); c = co(ng); px = X + k * w * K + w * K // 2 - round(72 * K * c); py = Y + T + (r + 1) * h * K - 12 - round(105 * K * c); W.paste(a, (px, py), a)
    W.save(ra); print(ra, W.size)
def ban_do(ra, bac=6):      # cả 20 người mặc cùng bậc, đúng cỡ trong game, có vũ khí trên lưng, trên ảnh chụp bản đồ thật
    import chot_phoi as cp; from phac_riu_nu_map import nen_map; W = nen_map().copy(); bac = int(bac); T = [n for v in HET for n in HET[v]]
    for k, ng in enumerate(T):
        N, V, D_ = cp.nap(ng); N = N.copy(); r = cp.HANG.index(('dung', 'south-west')); N[r * 144:r * 144 + 144, :144] = np.array(hinh(ng, bac, 'south-west')); a = cp.ghep(N, V, D_, 'dung', 'south-west', 0)
        a = phong(a if isinstance(a, Image.Image) else Image.fromarray(a), ng, 2); h = k // 7; q = k % 7; c = co(ng); x = 205 + q * 122 + (61 if h == 2 else 0); y = (278, 412, 560)[h]; W.alpha_composite(a, (x - round(144 * c), y - round(208 * c)))
    W.crop((135, 100, 1010, 592)).convert('RGB').resize((1750, 984), 0).save(ra); print(ra)
if __name__ == '__main__': globals()[sys.argv[1]](*sys.argv[2:])
