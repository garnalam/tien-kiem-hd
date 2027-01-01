"""Mũ kiếm nam bản đẹp: mỗi mũ vẽ một lần 9 hình (5 hướng đứng + 4 dáng chạy), 10 lượt, edit_image.
   PIXELLAB_KHOA=3 python tools/mu_dep.py ve <seed> <tên,tên>   -> gen_ai/trang_bi/mu/dep/<tên>_<seed>/{goc,ve}_0..8.png
   python tools/mu_dep.py bang <ra.png> <tên_seed,...> [K]"""
import os, sys; sys.path.insert(0, 'tools')
from PIL import Image, ImageDraw
D = 'gen_ai/trang_bi/mu/dep/'; PHOI = 'gen_ai/trang_bi/phoi_chuan/kim_kiem_nam.png'; O = 144
H = {'dung': {'north': 0, 'south': 1, 'west': 2, 'south-west': 9, 'north-west': 10}, 'chay': {'north': 6, 'south': 7, 'west': 8, 'south-west': 13, 'north-west': 14}}
MAU = [('dung', h, 0) for h in ('south', 'south-west', 'west', 'north-west', 'north')] + [('chay', 'west', 4), ('chay', 'south-west', 4), ('chay', 'south', 4), ('chay', 'north', 4)]
CUA = {'south': (32, 8), 'north': (32, 8), 'south-west': (38, 8), 'west': (40, 8), 'north-west': (40, 8)}
CHUNG = (' The headwear is small, slim and refined, it hugs the head and hair closely and follows their shape, never a tall or bulky hat. Colours match his outfit: deep midnight navy, polished cool silver and soft pale gold, one tiny sky blue jewel, smooth clean shading with few colours. '
         'Beautiful, noble and restrained, like the hero of an elegant wuxia epic. The same headwear in the same size in every frame, seen from the matching direction; ribbons and tassels trail behind him, never in front of the face. '
         'The face, eyes, body, clothes, shoulder armour and pose stay exactly the same. Crisp clean pixel art with a thin dark outline. No European crown, no spikes, no horns, no animal ears, no weapon in hand, no background.')
MU = {
    'tien2': 'Remove the gold crown. The base of his high ponytail is held in a small exquisite lotus guan of white jade petals with pale gold rims and one sky blue jewel in front, as narrow as the ponytail knot. Upright behind his head floats one perfectly round slender ring of soft pale gold light, a little wider than his head, smooth and thin like a full moon halo, without any rays or spikes. Two very long soft white silk ribbons with pale gold hems flow from the knot down to his waist behind him. No horizontal hairpin, nothing hangs at the temples.',
    'tram': 'Remove the gold crown completely. His long silver white hair is tied in the same high ponytail with a narrow midnight navy silk wrap. One slender pale gold hairpin shaped like a small antique sword is thrust diagonally through the knot, and two long thin navy silk ribbons fall from the knot and flow down along the ponytail behind his back.',
    'ngach': 'Remove the gold crown completely. He wears a narrow white silver silk forehead band under his fringe with one small pale gold plum blossom in the center of the forehead; the band runs around the head and is tied behind with two very long thin white silk ribbons with gold tips that flow down his back. The high ponytail is held by a small low silver hair cuff engraved with plum blossoms.',
    'khoi': 'Replace the gold crown with a slim close fitting ancient Vietnamese and Chinese general helmet in midnight navy lacquer with thin polished silver ribs. The brow edge is a thin pale gold line that rises in the middle into a small sword shaped emblem with a sky blue jewel. The sides and the nape are covered by a smooth curtain of small navy scale armour with a thin gold hem, lying flat over the ears down to the shoulders; nothing sticks out at the ears, no pointed ear guards, no fins, no wings. From a small gold socket on top his long silver white ponytail sweeps out and flows down behind him like a horse hair plume. The whole face is open.',
    'phong': 'Replace the gold crown with a slim pale gold hair ornament in the shape of flowing wind: one long smooth curved plate like a crane wing lies flat along the side of the hair and sweeps backward under the ponytail, ending low behind the head, with a tiny sky blue jewel at the front of the knot. A narrow pale gold ring holds the ponytail. Two long soft pale blue silk ribbons stream behind him along the ponytail. Seen from behind there is only the narrow gold ring around the ponytail and the two blue ribbons, nothing pointing upward on either side.',
    'anh': 'Remove the gold crown. He wears the hood of a midnight navy cloak pulled up over his head: a deep smooth cloth hood with a thin pale gold embroidered edge that frames his face, softly pointed at the back, and a short shoulder cape of the same cloth. Long locks of his silver white hair spill out of the hood on both sides of his face and over his chest. A small pale gold sword shaped emblem is fixed at the front edge of the hood above the forehead. The face is fully visible, lit and calm. No ponytail outside the hood.',
    'tien': 'Remove the gold crown. The base of his high ponytail is held in a small exquisite lotus guan of white jade petals with pale gold rims and one sky blue jewel in front, as narrow as the ponytail knot. A fine pale gold chain with one tiny blue drop rests on the forehead under the fringe. Two very long wide soft white silk ribbons with pale gold hems flow from the knot down to his waist and lift gently in the wind behind him. No horizontal hairpin, nothing hangs at the temples.',
}


# bản 3 (29/12): user chê băng trán trùng màu tóc -> mọi món phải nổi hẳn trên tóc bạc, mảng to đọc được ở cỡ game
NOI = (' Very important: his hair is silver white, so every part of the headwear must contrast strongly with it: use only deep midnight navy, black, rich saturated gold, deep crimson red or saturated cobalt blue as described, never white, silver, grey, cream or pale blue. '
       'Use a few bold clean readable shapes that are still clear when the figure is tiny, broad ribbons at least four pixels wide with a dark outline, no thin threads, no tiny scattered details. '
       'The headwear hugs the head and flows with the hair, dynamic and heroic like the hero of a famous wuxia game, noble and cool, not cute, not funny. The same headwear in the same size in every frame, seen from the matching direction; ribbons trail behind him, never in front of the face. '
       'The face, eyes, body, clothes, shoulder armour and pose stay exactly the same. Crisp clean pixel art. No European crown, no horns, no animal ears, no weapon in hand, no background.')
MU3 = {
    'vuD': 'Replace the gold crown with a majestic raven crown: glossy black raven feathers of dark steel with bright golden spines and golden edges start at a crimson red gem above the middle of the forehead, hug both sides of the head over the hair and sweep backward toward the nape in three smooth layers, feather tips pointing back and down. The base of the high ponytail is bound with a black and gold cuff. Two broad black silk ribbons with golden hems stream behind him. Nothing points upward beside the ponytail.',
    'tranE': 'Remove the gold crown completely. A flat golden frontlet made from an old broken sword lies along the center parting of his hair, from the ponytail knot down to the middle of the forehead, following the curve of the head, its broad golden blade pointing down toward the brow like a noble crest, with a small crimson red gem at its base. Two black and gold bands run from it around the sides of the head to the back. The base of the ponytail is bound with a black and gold cuff, and two broad deep crimson red ribbons stream behind him. Nothing sticks out from the head.',
    'khanD': 'Remove the gold crown completely. He wears a deep crimson red cloth head wrap of a young wuxia warrior: the cloth is wound smoothly and tightly over the top of the head and across the hairline in two overlapping folds with a thin gold edge, his silver fringe shows below it, and it is tied in a firm knot at the back of the head with two broad long crimson tails that stream behind him. A small shard of a broken golden sword blade is fastened flat on the front of the wrap as a clasp. His high silver ponytail comes out through the top of the wrap.',
    'hacC': 'Replace the gold crown with a sleek black steel and gold crown shaped like a crouching black dragon that coils around the base of the high ponytail: its smooth black scaled body with bright golden edges wraps around the hair, its head rests low at the front above the forehead with a glowing crimson red gem in its mouth, and its long tail sweeps backward along the ponytail. Two broad black silk ribbons with golden flame hems stream behind him.',
    'nonB': 'Replace the gold crown and the ponytail with the hat of a mysterious wuxia swordsman: a wide shallow conical hat of glossy black lacquer with a bright golden rim and a small golden finial, tilted slightly back so that his whole face is clearly visible. From the back half and the sides of the rim hangs a short curtain of dark black translucent silk down to the shoulders, open wide at the front. Two crimson red tassels hang from the rim beside the temples. His long silver hair falls below the hat.',
    'matnaA': 'Remove the gold crown completely. A black lacquer mask of a calm swordsman face with golden eyebrows, golden eye lines and a crimson red mark on the forehead is worn pushed aside on the side of his head above the ear, tilted, like a second face, so his own face is fully visible. The base of his high ponytail is held by a black steel crown band with gold edges. Two broad black silk ribbons with gold hems stream behind him from the knot.',
    'luoiC': 'Remove the gold crown completely. A long curved broken golden sword blade lies flat along the side of his head above the ear and sweeps backward past the ponytail like a sleek swept back wing, its jagged broken end pointing backward, held by a wide black and gold band that binds the base of the ponytail. A narrow braid of silver hair wrapped with deep crimson red cord runs from the temple back to the band. One broad crimson red ribbon streams behind him.',
    'longB': 'Replace the gold crown and the tall ponytail with a handsome snow mountain warrior hat: a low round cap of deep midnight navy felt with a wide thick brim of dark black fur around the forehead and temples, thin gold stitching on the cap, and a broken golden sword blade shard mounted as a brooch in the middle of the fur brim. Two broad crimson red silk ribbons are tied at the back of the cap and stream behind him. His long silver hair falls freely below the hat. The face is open.',
    'docA': 'Remove the gold crown completely. The base of his high ponytail passes through the round golden guard of an old broken sword, worn like a thick ornate gold ring with a flower shaped edge seen clearly around the hair, and below the ring the hair is wrapped tightly with deep crimson red cord. From the ring hangs one long thick crimson red sword tassel with a golden knot, falling behind the shoulder and swinging back when he moves. Simple, sharp and proud, the ornament of a young swordsman.',
    'phong4': 'Replace the gold crown with a rich gold hair ornament: a broad saturated gold ring holds the base of the ponytail with a cobalt blue gem in front, and from the ring two long golden crane wings fold backward and DOWNWARD, lying flat over the hair on both sides of the head like a laurel wreath, feather tips pointing down toward the nape. Nothing points upward. Seen from behind, the two golden wings hug the back of the head below the ponytail knot, tips pointing down. Two broad saturated cobalt blue silk ribbons with gold edges stream behind him along the ponytail.',
    'anh4': 'Remove the gold crown. He wears the deep hood of a black cloak pulled up over his head: a broad golden embroidered border of curling clouds frames the opening, the inside lining is deep crimson red and visible around his face, and a small golden lotus clasp sits at the front edge above the forehead. A wide golden curling cloud pattern is embroidered along the bottom hem of the hood all the way around the back, the rest of the back is plain black cloth with soft folds. Two broad crimson red ribbons tied under the hood stream behind him. Long locks of silver hair spill out on both sides of his face. The face is fully visible and lit. No ponytail outside the hood. No cross, no sword symbol, no letters.',
    'tram3': 'Remove the gold crown completely. The base of his high ponytail is bound with a wide wrapped band of black silk with a gold edge, and a bold golden antique sword hilt with a broken blade is thrust diagonally through it as a hairpin: the big gold hilt and round pommel are clearly visible on one side, the broken gold blade on the other side. Two broad deep crimson red silk ribbons fall from the band and stream behind him along the ponytail.',
    'ngach3': 'Remove the gold crown completely. He wears a wide black silk forehead band worn over his fringe across the whole forehead and around the head, with thin gold edges and one bold golden plum blossom plaque with a red center in the middle of the forehead. The band is knotted at the back and its two broad black silk tails with crimson red ends stream down behind him. The high ponytail is held by a black and gold ring.',
    'khoi3': 'Replace the gold crown and the ponytail with an ancient Vietnamese and Chinese general war helmet in midnight navy lacquer, low and close to the skull. A broad golden phoenix with spread wings forms the brow plate and its golden wing feathers sweep backward flat along both sides of the helmet. Navy scale armour with a gold hem covers the ears and nape. From the top a thick long deep crimson red horse hair plume sweeps backward and flows down behind him like a banner. His long silver hair falls below the helmet. The face is open.',
    'phong3': 'Replace the gold crown with a rich gold hair crown made of two broad golden crane wings that wrap around the base of the ponytail and sweep backward, lying flat along both sides of the hair, tips pointing back and down, with a saturated cobalt blue gem in front. Two broad saturated cobalt blue silk ribbons with gold edges stream behind him along the ponytail.',
    'anh3': 'Remove the gold crown. He wears the deep hood of a black cloak pulled up over his head: a broad golden embroidered border frames the opening, the inside lining is deep crimson red and visible around his face, and a golden sword emblem sits at the front of the hood above the forehead. On the back of the hood is one large golden embroidered sword. Long locks of silver hair spill out on both sides of his face. The face is fully visible and lit. No ponytail outside the hood.',
    'tien3': 'Replace the gold crown with a magnificent golden lotus crown that holds the base of the high ponytail: broad layered petals of rich saturated gold with deep crimson red inner petals and one crimson gem in front, sweeping slightly backward. A bold golden flame shaped forehead ornament sits in the middle of the forehead. Two very broad deep crimson red silk ribbons with gold cloud borders flow down to his waist and billow behind him.',
    'tienb3': 'Replace the gold crown with a magnificent golden sword crown that holds the base of the high ponytail: five broad golden sword blades folded together like a half open lotus, sweeping backward, with a large saturated cobalt blue gem in front. A bold golden flame shaped ornament sits in the middle of the forehead. Two very broad saturated cobalt blue silk ribbons with gold cloud borders flow down to his waist and billow behind him.',
}
# bản 4 (29/12): user chê "ngố, buồn cười, cho nó nghiêm túc" -> thép đen, nhỏ, ít chi tiết, không đồ vật gắn lên đầu
NGHIEM = (' The mood is grave, cold, stern and dignified, like the armour of a real ancient East Asian warrior in a serious historical war epic. Understated and functional, forged black iron with crisp dark steel highlights and only one thin line of dull antique gold. '
          'No red, no jewels, no flowers, no feathers, no wings, no mask on the side of the head, no fur, no bright toy like gold, no big ornaments, nothing cute, playful, cartoonish or oversized. The headwear is compact and close to the skull, never wider than the hair and never tall. Dark iron reads clearly against his silver white hair. '
          'The same headwear in the same size in every frame, seen from the matching direction. The face, eyes, body, clothes, shoulder armour and pose stay exactly the same. Crisp clean pixel art with a thin dark outline. No European crown, no horns, no animal ears, no cross, no weapon in hand, no background.')
MU4 = {
    'thepD': 'Remove the gold crown completely. He wears a broad forged black iron forehead guard OVER his hair, the silver fringe is swept back underneath it: one smooth curved black steel plate covers the whole forehead from temple to temple and dips to a sharp point between the eyebrows, with one raised ridge in the middle like the spine of a sword blade and one thin dull gold line along its lower edge. It narrows into a black iron band above the ears and is tied behind the head with two black cloth ties three pixels wide that hang straight down. The base of the high ponytail is bound with a smooth low black iron cuff with one thin dull gold line.',
    'thepF': 'Remove the gold crown completely. The broken tip of an old sword has been reforged into his forehead guard, worn OVER his hair: a wide plain black iron band runs around the whole head across the forehead, and in its middle lies a short broad dark steel sword tip, flat against the forehead, pointing down between the eyebrows, with a thin dull gold edge. The band is tied behind the head with two black cloth ties three pixels wide that hang straight down. The base of the high ponytail is bound with a smooth low black iron cuff.',
    'thepA': 'Replace the gold crown with a small severe black iron hair crown of an ancient swordsman: a plain low box shaped black iron cuff that closes tightly around the base of the ponytail, with one thin dull gold line along its edge and one straight short plain iron pin through it that barely shows on both sides. A narrow black iron band runs straight around the head at the hairline. Two narrow black cords hang straight down behind him along the ponytail.',
    'thepB': 'Remove the gold crown completely. He wears a forged black iron forehead guard of an ancient swordsman: a smooth curved plate across the whole forehead that dips to a sharp point between the eyebrows, with one straight raised ridge in the middle like the spine of a sword blade and one thin dull gold line along the lower edge. The plate continues as a black iron band above the ears and is tied behind the head with two narrow black cords. The high ponytail is bound with a plain black leather cord wrap.',
    'thepC': 'Replace the gold crown and the ponytail with the plain iron helmet of an ancient East Asian soldier: a low smooth rounded black iron skull cap made of a few riveted plates, a straight brow band with one thin dull gold line, and a short curtain of small black iron scales covering the ears and nape. No plume, no crest. His long silver hair falls straight below the helmet. The whole face is open.',
    'bongA': 'Replace the gold crown with a low black iron hair cuff that binds the high ponytail, and cover his nose, mouth and chin with a plain matte black cloth mask of an assassin that wraps tightly around the lower face and neck, with soft folds. Only his calm cold eyes and forehead are visible between the mask and the hair. A narrow black iron band crosses the forehead. Two narrow black cloth ends hang straight down behind him.',
    'bongB': 'Replace the gold crown and the ponytail with the black war helmet of a feared ancient East Asian general of the shadows: a low sleek black steel helmet that hugs the skull, a sharp brow edge that dips to a point between the eyebrows and casts a shadow over the forehead, smooth cheek plates that frame the face, black scale armour over the nape, one thin dull gold line along the brow. From a small socket on top a long straight black horse hair plume falls backward and down behind him. His silver hair falls below the helmet. The eyes and face are open and stern.',
    'bongC': 'Replace the gold crown with a severe black steel crown of a sword master: a low smooth band of black steel around the head at the hairline that rises slightly in front into three short flat sword blade shapes lying close against the hair and pointing backward, with one thin dull gold line along the band. The high ponytail is bound with a black steel cuff. Two narrow straight black silk ribbons hang down behind him along the ponytail.',
}
CHU = {t: MU[t] + CHUNG for t in MU}; CHU.update({t: MU3[t] + NOI for t in MU3}); CHU.update({t: MU4[t] + NGHIEM for t in MU4})


def o(bo, h, c): P = Image.open(PHOI).convert('RGBA'); r = H[bo][h]; return P.crop((c * O, r * O, c * O + O, r * O + O))
def cua(a, h): x, y = CUA[h]; return a.crop((x, y, x + 80, y + 80))


def ve(seed, ten):
    import cuoi_ngua_ai as ai; from thay_ao import cho_job; from concurrent.futures import ThreadPoolExecutor
    g = D + 'goc/'; os.makedirs(g, exist_ok=True)
    for i, (bo, h, c) in enumerate(MAU): cua(o(bo, h, c), h).save(f'{g}{i}.png')
    with ThreadPoolExecutor(5) as ex: u = list(ex.map(lambda i: ai.tai_len(f'{g}{i}.png'), range(9)))
    def mot(t):
        d = f'{D}{t}_{seed}/'; os.makedirs(d, exist_ok=True)
        r = ai.mcp('edit_image', dict(image_urls=u, description=CHU[t], width=80, height=80, seed=int(seed), no_background=True)); j = cho_job(r)
        if not j: print(t, r[:300]); return
        open(d + 'job.txt', 'w').write(j); ai.cho_xong(j, d + 've_{}.png', 9); print(t, 'xong', flush=True)
    with ThreadPoolExecutor(6) as ex: list(ex.map(mot, ten.split(',')))


def bang(ra, ten, K=3):
    K = int(K); L = ten.split(','); W = Image.new('RGB', (9 * 80 * K, len(L) * 80 * K), (64, 78, 60)); d = ImageDraw.Draw(W)
    for j, t in enumerate(L):
        for i in range(9):
            p = D + ('goc/' if t == 'goc' else f'{t}/ve_') + f'{i}.png'
            if os.path.exists(p): a = Image.open(p).convert('RGBA').resize((80 * K, 80 * K), 0); W.paste(a, (i * 80 * K, j * 80 * K), a)
        d.text((4, j * 80 * K + 3), t, fill='white')
    W.save(ra)


VUNG = {'Kim': 'Bạch Kim', 'Mộc': 'Thanh Mộc', 'Thủy': 'Huyền Thủy', 'Hỏa': 'Xích Hỏa', 'Thổ': 'Hoàng Thổ', 'Trung Châu': 'Hoàng Triều', 'Hắc Vực': 'Hắc Ma'}      # user 29/12: đồ dùng chung, tên = tiền tố vùng + loại đồ, không chia theo nhánh hay nhân vật
CHON = [(t, VUNG['Kim'] + ' ' + a, b, c) for t, a, b, c in (('tramA_2', 'Trâm', 'Cấp 1', 'Trâm vàng mảnh cài búi tóc, dải lụa đỏ'), ('ngach3_2', 'Ngạch', 'Cấp 5', 'Băng trán lụa đen, đóa mai vàng nhụy đỏ'),
        ('khoi3_1', 'Khôi', 'Cấp 13', 'Mũ trận cánh phượng, ngù đỏ'), ('phong3_1', 'Mão', 'Cấp 20', 'Đôi cánh hạc vàng, dải lụa lam'),
        ('anh4_1', 'Phong Mạo', 'Cấp 30', 'Mũ trùm đen viền mây vàng, dải lụa đỏ'), ('tien3_1', 'Quan', 'Cấp 40', 'Sen vàng nhụy đỏ, hai dải lụa đỏ thêu vàng'))]
THAY = {('phong_1', 4): 'phong_3', ('phong_1', 8): 'phong_3'}      # nhìn từ sau: bản 1 có hai mẩu vàng giống sừng


def lap(t, i):      # cả người: điểm nào AI chỉ lệch màu chút ít thì lấy lại điểm gốc
    import numpy as np; from scipy import ndimage as nd
    bo, h, c = MAU[i]; P = np.array(o(bo, h, c)); x, y = CUA[h]; G = P[y:y + 80, x:x + 80].astype(int); A = np.array(Image.open(f'{D}{THAY.get((t, i), t)}/ve_{i}.png').convert('RGBA')).astype(int)
    if t.startswith('phong3') and h == 'north':      # nhìn từ sau, hai đầu cánh thành tai mèo: bỏ, chỗ giáp tóc thành viền tóc
        v = (A[..., 3] > 0) & (A[..., 0] - A[..., 2] > 25) & (np.mgrid[:80, :80][0] < 34); to_ = (A[..., 3] > 0) & ~v & (A[..., :3].mean(-1) > 110); ke = nd.binary_dilation(to_, nd.generate_binary_structure(2, 1)) & v
        A[v] = 0; A[ke] = (74, 74, 120, 255)
    A[A[..., 3] < 128] = 0; A[A[..., 3] >= 128, 3] = 255
    gan = (np.abs(A - G).max(-1) <= 48) & (G[..., 3] > 0) & (A[..., 3] > 0); khac = ~gan & ((A[..., 3] > 0) | (G[..., 3] > 0))
    l, n = nd.label(khac, np.ones((3, 3))); to = np.bincount(l.ravel(), minlength=n + 1) >= 6; to[0] = False; m = to[l]; m |= nd.binary_dilation(m, np.ones((3, 3)), 3) & khac; m |= nd.binary_closing(np.pad(m, 6), np.ones((3, 3)), 3)[6:-6, 6:-6] & (A[..., 3] > 0)      # vùng khác thật sự = mũ, tóc bị mũ che, dải lụa
    R = np.where(m[..., None], A, G); yy = np.mgrid[:80, :80][0]; sac = R[..., :3].max(-1) - R[..., :3].min(-1)
    if t.startswith('anh4'):      # vạt áo choàng thò ra ngoài dáng gốc thì bỏ, chỉ giữ mũ và dải lụa đỏ
        do = (R[..., 0] - R[..., 1] > 40) & (R[..., 3] > 0); R[(G[..., 3] == 0) & (yy >= 54) & ~nd.binary_dilation(do, np.ones((3, 3)))] = 0
    vai = m & (sac > 55) & (R[..., 3] > 0); l2, k2 = nd.label(vai[79:80]);      # dải lụa chạm đáy ô vẽ: gọt thành đuôi én
    for z in range(1, k2 + 1):
        xs = np.where(l2[0] == z)[0]; a, b = xs.min(), xs.max(); g2 = (a + b) / 2
        if b - a < 1: continue
        for x_ in range(max(a - 1, 0), min(b + 2, 80)):
            if R[70:, x_, 3].max() == 0: continue
            e = int(77 - max(0, (b - a) / 2 - abs(x_ - g2)) * .9); R[e + 1:, x_] = G[e + 1:, x_]; R[e, x_] = (70, 18, 40, 255) if R[78 if e > 78 else e, x_, 0] > R[e, x_, 2] else (28, 30, 74, 255)
    moi = (R[..., 3] > 0) & (G[..., 3] == 0); l3, k3 = nd.label(moi, np.ones((3, 3))); nho = np.bincount(l3.ravel(), minlength=k3 + 1) < 5; nho[0] = False; R[nho[l3]] = 0      # mẩu lẻ dưới 5 điểm
    sang = (R[..., :3].min(-1) > 205) & (R[..., 3] > 0) & (G[..., 3] == 0); dong = nd.convolve(((R[..., :3].min(-1) > 165) & (R[..., 3] > 0)).astype(int), np.ones((3, 3), int), mode='constant')      # chấm trắng lẻ trên viền
    for y_, x_ in zip(*np.where(sang & (dong <= 2))):
        k = [R[a, b] for a in range(max(y_ - 1, 0), min(y_ + 2, 80)) for b in range(max(x_ - 1, 0), min(x_ + 2, 80)) if (a, b) != (y_, x_) and R[a, b, 3] > 0 and R[a, b, :3].min() < 165]
        R[y_, x_] = min(k, key=lambda v: v[:3].sum()) if k else 0
    F = P.copy(); F[y:y + 80, x:x + 80] = R.astype(np.uint8); return Image.fromarray(F)


SO = lambda i: f'{i + 1}. '


def chon(ra, K=3):
    from PIL import ImageFont; K = int(K); f = lambda n, b='b': ImageFont.truetype(f'C:/Windows/Fonts/segoeui{b}.ttf', n); w, h, T = 74, 96, 74; V = (0, 1, 2, 4, 6)
    W = Image.new('RGB', (2 * 5 * w * K + 30, 3 * (h * K + T)), (50, 60, 53)); d = ImageDraw.Draw(W)
    for i, (t, ten, cap, y) in enumerate(CHON):
        X, Y = i % 2 * (5 * w * K + 30), i // 2 * (h * K + T); d.rectangle((X, Y, X + 5 * w * K - 1, Y + h * K + T - 8), fill=(62, 74, 64))
        d.text((X + 16, Y + 8), SO(i) + ten, font=f(28), fill=(255, 214, 120)); d.text((X + 30 + d.textlength(SO(i) + ten, font=f(28)), Y + 17), cap, font=f(19), fill=(165, 212, 255)); d.text((X + 17, Y + 44), y, font=f(19, ''), fill=(238, 238, 228))
        for k, j in enumerate(V): a = lap(t, j).crop((42, 12, 42 + w, 12 + h)).resize((w * K, h * K), 0); W.paste(a, (X + k * w * K, Y + T - 10), a)
    W.save(ra)


def noi():      # độ nổi của mũ so với màu tóc: phần điểm mũ khác hẳn màu tóc (ΔE > 28)
    import numpy as np; from skimage.color import rgb2lab
    for t, ten, *_ in CHON:
        R = []
        for i in range(9):
            bo, h, c = MAU[i]; x, y = CUA[h]; G = np.array(o(bo, h, c))[y:y + 80, x:x + 80].astype(int); A = np.array(lap(t, i))[y:y + 80, x:x + 80].astype(int); m = (A[..., 3] > 0) & (np.abs(A - G).max(-1) > 48)
            L = rgb2lab(A[..., :3] / 255.); toc = rgb2lab(np.array([[[186, 188, 222]]]) / 255.)[0, 0]; toi = L[..., 0] > 12; d = np.sqrt(((L - toc) ** 2).sum(-1)); R.append((int(m.sum()), round(100 * float((d[m] > 28).mean()))))
        print(f'{ten:24}', 'điểm mũ', [a for a, _ in R], '| nổi %', [b for _, b in R])


def ban_do(ra):      # đúng cỡ nhìn trong game, trên ảnh chụp bản đồ thật (người đứng giữa ảnh đã được lấp)
    from phac_riu_nu_map import nen_map
    N = nen_map().copy(); g = 122
    for i, c in enumerate(CHON):
        for v, y in ((1, 325), (6, 468), (4, 605)): N.alpha_composite(lap(c[0], v).resize((288, 288), 0), (325 + i * g - 144, y - 208))
    N.crop((225, 130, 1050, 632)).convert('RGB').resize((1650, 1004), 0).save(ra)


if __name__ == '__main__': globals()[sys.argv[1]](*sys.argv[2:])
