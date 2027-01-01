"""Giáp theo bậc, tên chung theo vùng: AI mặc bộ mới lên phôi, mỗi bộ một lần vẽ 9 dáng (5 hướng đứng + 4 dáng chạy), 10 lượt, edit_image.
   PIXELLAB_KHOA=3 python tools/giap_ve.py ve <người> <seed> <bộ,bộ>   -> gen_ai/trang_bi/giap/<người>/<bộ>_<seed>/ve_0..8.png
   python tools/giap_ve.py bang <ra.png> <người> <bộ_seed,...> [K]     so hình gốc với các bộ"""
import os, sys; sys.path.insert(0, 'tools')
from PIL import Image
D = 'gen_ai/trang_bi/giap/'; PH = 'gen_ai/trang_bi/phoi_chuan/'; O = 144; X0, Y0 = 32, 27      # khung 80x80 trong ô 144
H = {'dung': {'north': 0, 'south': 1, 'west': 2, 'south-west': 9, 'north-west': 10}, 'chay': {'north': 6, 'south': 7, 'west': 8, 'south-west': 13, 'north-west': 14}}
MAU = [('dung', h, 0) for h in ('south', 'south-west', 'west', 'north-west', 'north')] + [('chay', 'west', 4), ('chay', 'south-west', 4), ('chay', 'south', 4), ('chay', 'north', 4)]
DAU = {'kim_kiem_nam': 'long silver white hair in a high ponytail with the gold crown', 'kim_giao': 'short messy black hair with the small gold crown and the white horse hair plume'}
CHUNG = (' Change only his clothes from the neck down. His face, eyes, skin, {dau}, his pose, body size, bare hands and feet position stay exactly the same in every frame. '
         'The outfit is worn tightly on this small chibi body and bends with it, no part is wider than the original shoulders by more than two pixels, no loose floating pieces. It is the same outfit with the same colours in every frame, seen from the matching direction. '
         'Ancient Vietnamese and Chinese wuxia style, noble and serious. Bold clean readable shapes that are clear when the figure is tiny, smooth flat shading with few colours, thin dark outline, crisp clean pixel art, no noise, no tiny scattered dots. No weapon, empty hands, no European plate armour, no spikes, no skulls, no background.')
BO = {      # đi cùng sáu bậc mũ: Trâm, Ngạch, Khôi, Mão, Phong Mạo, Quan
    'bo': 'Take off all of his armour, shoulder guards, bracers and cape. He now wears the simple neat cloth robe of a young martial arts student: a clean off white cross collar robe with a wide black collar edge and black hem that ends at the knees, narrow sleeves tied with black cloth wraps at the forearms, a broad crimson red cloth belt with a short knot at the front and two short ends, black trousers and black cloth boots. No metal at all, no shoulder guards, slim light silhouette.',
    'bi': 'Take off his metal armour, the gold shoulder guards and the cape. He now wears light leather armour: a fitted black leather vest with golden edges and one golden plum blossom clasp with a small red centre in the middle of the chest, over an off white robe whose split skirt reaches the knees. Small round black leather shoulder caps with a thin gold rim, black leather bracers, a black leather belt, and a black silk sash with crimson red ends hanging at the back. Black trousers and black boots. Light and agile silhouette, no cape.',
    'lan': 'Replace his armour with a battle suit of scale armour: a knee long coat of dark midnight steel scales with bright golden rims, a golden phoenix breastplate with its wings spread across the chest, golden shoulder guards shaped like folded phoenix wings lying flat and pointing down over the upper arms, golden bracers, dark steel boots with gold edges, and a short crimson red cape that ends at the hips. Strong armoured warrior silhouette.',
    'vu': 'Replace his armour with an elegant winged armour: a bright white and gold breastplate with a saturated cobalt blue gem in the middle, shoulder guards made of three layered golden crane feathers sweeping down over the upper arms, a white robe skirt with golden feather shaped plates at the hips, a broad saturated cobalt blue silk sash around the waist, and a long flowing cobalt blue cape with a golden hem that is split into two long swallow tail ends reaching the calves. White boots with gold edges. Light, flying, graceful silhouette.',
    'van': 'Replace his armour with a grand black war coat: a long black coat with a high collar that reaches down to the ankles and opens at the front, with broad golden borders of curling clouds along every edge and deep crimson red lining, black steel shoulder plates with golden cloud rims, a black steel chest plate with one golden cloud emblem, a wide gold belt, black bracers and black boots with golden trim. From the back the coat is one long plain black cape with a broad golden cloud border at the bottom hem. Dark, long, imposing silhouette.',
    'lien': 'Replace his armour with the supreme golden lotus armour: large layered golden lotus petal shoulder guards, a shining golden breastplate with a round crimson red gem inside an open lotus flower, a golden belt, long golden petal shaped plates over a pure white robe skirt, golden bracers and golden boots, and a long wide crimson red cape down to the ankles with a broad golden embroidered hem. The richest and most majestic armour, a legendary hero, radiant gold, white and crimson only.',
}
BO['bi2'] = BO['bi'].replace('one golden plum blossom clasp with a small red centre in the middle of the chest', 'one round golden disc brooch, shaped like a full moon with a crimson red centre, in the middle of the chest, nothing hanging from it') + ' No cross shape anywhere, no pendant, no necklace.'
BO['lan2'] = BO['lan'].replace('and a short crimson red cape that ends at the hips', 'and a crimson red cape fastened at the shoulders that falls straight down his back to the knees') + ' The crimson cape must be clearly visible in every frame: seen from behind and from the back diagonal the whole lower back below his hair is covered by the crimson red cape, the scale skirt shows only at its sides.'
BO['bo2'] = BO['bo'] + ' He is slim and athletic: narrow waist drawn in by the belt, the robe falls in two straight split panels open at the sides so that the black trousers show between them, the sleeves are narrow. Not fat, not round, no barrel shape.'


def o(ng, bo, h, c): r = H[bo][h]; return Image.open(f'{PH}{ng}.png').convert('RGBA').crop((c * O, r * O, c * O + O, r * O + O))
def ve(ng, seed, ten):
    import cuoi_ngua_ai as ai; from thay_ao import cho_job; from concurrent.futures import ThreadPoolExecutor
    g = f'{D}{ng}/goc/'; os.makedirs(g, exist_ok=True)
    for i, m in enumerate(MAU): o(ng, *m).crop((X0, Y0, X0 + 80, Y0 + 80)).save(f'{g}{i}.png')
    with ThreadPoolExecutor(5) as ex: u = list(ex.map(lambda i: ai.tai_len(f'{g}{i}.png'), range(9)))
    def mot(t):
        d = f'{D}{ng}/{t}_{seed}/'; os.makedirs(d, exist_ok=True)
        if os.path.exists(d + 've_8.png'): return
        r = ai.mcp('edit_image', dict(image_urls=u, description=BO[t] + CHUNG.format(dau=DAU[ng]), width=80, height=80, seed=int(seed), no_background=True)); j = cho_job(r)
        if not j: print(t, r[:300], flush=True); return
        open(d + 'job.txt', 'w').write(j); ai.cho_xong(j, d + 've_{}.png', 9); print(ng, t, 'xong', flush=True)
    with ThreadPoolExecutor(6) as ex: list(ex.map(mot, ten.split(',')))
def bang(ra, ng, ten, K=3):
    K = int(K); T = ['goc'] + ten.split(','); W = Image.new('RGB', (9 * 80 * K, len(T) * 80 * K), (109, 130, 106))
    for j, t in enumerate(T):
        for i in range(9):
            p = f'{D}{ng}/{t}/{"" if t == "goc" else "ve_"}{i}.png'
            if os.path.exists(p): a = Image.open(p).convert('RGBA').resize((80 * K, 80 * K), 0); W.paste(a, (i * 80 * K, j * 80 * K), a)
    W.save(ra)


# ---- bản chọn: tên chung theo vùng (docs/ten_trang_bi.md), mũ cùng bậc cho kiếm nam ----
CHON = [('bo_1', 'bo2_1', 'Bố Y', 'Cấp 1', 'Áo vải trắng cổ chéo, đai lụa đỏ', 'tramA_2'), ('bi2_1', 'bi2_1', 'Bì Giáp', 'Cấp 5', 'Giáp da đen viền vàng, khóa ngực tròn', 'ngach3_2'),
        ('lan2_1', 'lan_1', 'Lân Giáp', 'Cấp 13', 'Giáp vảy thép, phượng vàng trước ngực, áo choàng đỏ', 'khoi3_1'), ('vu_1', 'vu_1', 'Vũ Giáp', 'Cấp 20', 'Giáp trắng cánh hạc vàng, áo choàng lam xẻ đuôi én', 'phong3_1'),
        ('van_1', 'van_1', 'Vân Giáp', 'Cấp 30', 'Chiến bào đen viền mây vàng, lót đỏ', 'anh4_1'), ('lien_1', 'lien_1', 'Liên Giáp', 'Cấp 40', 'Giáp vàng cánh sen, áo choàng đỏ thêu vàng', 'tien3_1')]
def mac(ng, b, i):      # một ô 144: người mặc bộ b ở dáng i; điểm nào AI chỉ lệch màu chút ít thì lấy lại điểm gốc
    import numpy as np; from scipy import ndimage as nd
    P = np.array(o(ng, *MAU[i])); G = P[Y0:Y0 + 80, X0:X0 + 80].astype(int); A = np.array(Image.open(f'{D}{ng}/{b}/ve_{i}.png').convert('RGBA')).astype(int); A[A[..., 3] < 128] = 0; A[A[..., 3] >= 128, 3] = 255
    yy = np.mgrid[:80, :80][0]; gan = (np.abs(A - G).max(-1) <= np.where(yy < 40, 40, 12)) & (G[..., 3] > 0) & (A[..., 3] > 0); R = np.where(gan[..., None], G, A)
    R[yy < 26] = G[yy < 26]      # tóc, mão: giữ hình gốc
    l, n = nd.label(R[..., 3] > 0, np.ones((3, 3))); z = np.bincount(l.ravel()); z[0] = 0; R[z[l] < 12] = 0; F = P.copy(); F[Y0:Y0 + 80, X0:X0 + 80] = R.astype(np.uint8); l, n = nd.label(F[..., 3] > 0, np.ones((3, 3))); z = np.bincount(l.ravel()); z[0] = 0; F[z[l] < 12] = 0; l, n = nd.label(F[..., 3] > 0); z = np.bincount(l.ravel()); z[0] = 0; le = z[l] < 4; le[45:] = False; F[le] = 0; return F      # chấm lẻ quanh chùm lông
def day_du(ng, j, i, vk=True):      # bộ thứ j ở dáng i, có mũ cùng bậc (kiếm nam), có vũ khí trên lưng
    import numpy as np, chot_phoi as cp; F = mac(ng, CHON[j][0 if ng == 'kim_kiem_nam' else 1], i); bo, h, c = MAU[i]
    if ng == 'kim_kiem_nam':
        import mu_dong as M; M.mot(CHON[j][5], bo, h, c, 0, False); M.mot(CHON[j][5], 'dung', h, 0, 0, False); cu = M.o_; M.o_ = lambda b_, h_, c_: F if (b_, h_, c_) == (bo, h, c) else cu(b_, h_, c_)
        try: F = np.asarray(M.mot(CHON[j][5], bo, h, c, 0, False))
        finally: M.o_ = cu
    if not vk: return Image.fromarray(F)
    N, V, D_ = cp.nap(ng); N = N.copy(); r = cp.HANG.index((bo, h)); N[r * O:r * O + O, c * O:c * O + O] = F; W = cp.ghep(N, V, D_, bo, h, c); return W if isinstance(W, Image.Image) else Image.fromarray(W)
def bang_chon(ra, K=3):
    from PIL import ImageDraw, ImageFont; from mu_dep import VUNG; f = lambda n, b='b': ImageFont.truetype(f'C:/Windows/Fonts/segoeui{b}.ttf', n); w, h, T = 78, 94, 74; V = (0, 1, 2, 3, 4, 6); K = int(K)
    W = Image.new('RGB', (2 * 6 * w * K + 30, 3 * (2 * h * K + T)), (50, 60, 53)); d = ImageDraw.Draw(W)
    for j, x in enumerate(CHON):
        X, Y = j % 2 * (6 * w * K + 30), j // 2 * (2 * h * K + T); d.rectangle((X, Y, X + 6 * w * K - 1, Y + 2 * h * K + T - 8), fill=(84, 98, 84)); ten = f'{j + 1}. {VUNG["Kim"]} {x[2]}'
        d.text((X + 16, Y + 8), ten, font=f(28), fill=(255, 214, 120)); d.text((X + 30 + d.textlength(ten, font=f(28)), Y + 17), x[3], font=f(19), fill=(165, 212, 255)); d.text((X + 17, Y + 44), x[4], font=f(19, ''), fill=(238, 238, 228))
        for r, ng in enumerate(('kim_kiem_nam', 'kim_giao')):
            for k, i in enumerate(V): a = day_du(ng, j, i, False).crop((34, 14, 34 + w, 14 + h)).resize((w * K, h * K), 0); W.paste(a, (X + k * w * K, Y + T - 8 + r * h * K), a)
    W.save(ra); print(ra, W.size)
def ban_do(ra):      # đúng cỡ trong game, trên ảnh chụp bản đồ thật, có vũ khí trên lưng
    from phac_riu_nu_map import nen_map; N = nen_map().copy(); g = 122
    for y, ng, i in ((292, 'kim_kiem_nam', 1), (450, 'kim_giao', 1), (610, 'kim_kiem_nam', 6)):
        for j in range(6): N.alpha_composite(day_du(ng, j, i).resize((288, 288), 0), (325 + j * g - 144, y - 208))
    N.crop((225, 112, 1050, 632)).convert('RGB').resize((1650, 1040), 0).save(ra); print(ra)


if __name__ == '__main__': globals()[sys.argv[1]](*sys.argv[2:])
