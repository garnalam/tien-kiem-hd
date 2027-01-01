"""Mũ kiếm nam (Thẩm Dạ) theo từng chặng truyện đã duyệt (docs/truyen_nhan_vat/vung_kim.md).
   PIXELLAB_KHOA=3 python tools/mu_truyen.py phac <pixen|pro> <seed,seed> [tên,tên]  -> gen_ai/trang_bi/mu/truyen/<tên>_<pixen|pro><seed>.png   (pixen 1 lượt, pro 5 lượt)
   python tools/mu_truyen.py bang <ra.png> [tên,tên]"""
import os, sys; sys.path.insert(0, 'tools')
from PIL import Image, ImageDraw
from mu_mau import goc
D = 'gen_ai/trang_bi/mu/truyen/'
DAU = 'Replace only the small gold crown on top of his head with a new, more luxurious hair crown. '
TOC = 'Keep his tall flowing silver white ponytail rising out of the crown and falling behind him, and keep his fringe. '
GIU = ('Solemn, noble and elegant, refined masterwork jewellery of an ancient East Asian sword immortal, slender proportions, graceful curves, rich metal shading from dark bronze to bright highlights, clean dark outline. '
       'The face, eyes, hair, clothes, shoulder armour and pose stay exactly the same. Crisp clean pixel art, no text, no extra ornaments floating around, no comical shapes, no European king crown, no horns, no animal ears, no background.')
MU = {
    'tram_kiem_lua': (DAU + TOC + 'Instead of a metal crown the base of the ponytail is wrapped neatly with a broad deep navy blue silk band embroidered with silver snow patterns, tied into a flat elegant knot whose two silk ends fall softly behind him. Thrust through the silk, slightly tilted, is one golden hairpin made from an old broken sword: a beautiful small golden sword hilt with a round pommel and curved guard on the left, and on the right a flat shiny golden blade ending in a jagged broken edge. '),
    'tram_kiem_gay': (DAU + TOC + 'The crown is a delicate antique silver guan with three softly curved overlapping petal plates like folded snow feathers, bright silver with cool blue shading and a small blue gem, hugging the base of the ponytail. Through it, slightly tilted, passes one golden hairpin made from an old broken sword: a small ornate golden hilt with a round pommel on the left, and on the right a flat shiny golden blade that ends in a jagged broken edge. A short dark blue silk tassel hangs from the hilt. '),
    'mao_han_mai': (DAU + TOC + 'The crown is a low compact silver and dark bronze circlet of woven plum branches that hugs the base of the ponytail closely, completely covered in front with a rich cluster of golden plum blossoms: one large five petal flower in the center, two medium flowers beside it and small buds at the ends, with pale shining centers and tiny red stamens. One short branch with two small flowers curves down along the hair toward the ear. No branch and no stem sticks up into the air. '),
    'khoi_kiem_trung': ('Replace the small gold crown with an elegant ancient Chinese and Vietnamese general war helmet for the night he defends the tomb of swords. The helmet is a smooth rounded bowl of white silver steel that sits above his eyebrows and hugs his head, with a wide golden brow band shaped like a curling cloud, one small upright golden sword emblem at the front center, thin golden ribs running up the bowl to a small golden lotus finial. Rows of small white silver scale armour plates with a gold hem hang down behind the ears to the nape only. The whole face stays open: no nose guard, no cheek guards, no wings. His silver white ponytail flows out of the golden finial like a long plume behind him. '),
    'mao_phi_van': (DAU + TOC + 'The crown is sculpted golden clouds: one compact crest made of layered curling auspicious cloud scrolls, highest in the middle and lower on both sides like a mountain of clouds, with fine bright rims and a pale blue jade in the front center, hugging the base of the ponytail. It has no wings, no feathers and no long spikes. Two soft pale blue silk ribbons are tied behind the crown and flow backward behind his back on the right side only. '),
    'mao_anh_kiem': (DAU + TOC + 'The crown is the shadow of a sword: a crest of black midnight steel in front of the ponytail, shaped like one broad short sword blade with a glowing golden edge, no taller than the ponytail, flanked on each side by two shorter black blades with golden edges that fold close around it like a half open black lotus, with an amber gem at the base and a thin black and gold band lying low on the forehead. '),
    'mao_kiem_tien': (DAU + TOC + 'The crown of the Sword Immortal: a low open golden lotus crown with white jade petals and one sapphire in front holds the base of the ponytail. Behind his head stands a sacred golden halo made of nine broad golden sword blades spread evenly like an open folding fan or a rising sun, blades joined together at the base, tips pointing outward, each blade with a bright edge and a dark center line. A thin gold band with a small sapphire lies on his forehead under the fringe. Nothing stands on top of the lotus. '),
}


def phac(may, seeds, ten=None):
    import cuoi_ngua_ai as ai; from thay_ao import cho_job; from concurrent.futures import ThreadPoolExecutor
    os.makedirs(D, exist_ok=True); goc(D + 'goc.png'); u = ai.tai_len(D + 'goc.png')
    def mot(v):
        t, s = v; k = dict(image_url=u, description=MU[t] + GIU, seed=int(s), no_background=True)
        r = ai.mcp('edit_image_pixen', dict(k, width=80, height=80)) if may == 'pixen' else ai.mcp('edit_image_pro_flash', k); j = cho_job(r)
        if not j: print(t, s, r[:200]); return
        ai.cho_xong(j, f'{D}_{t}_{may}{s}_' + '{}.png', 1); os.replace(f'{D}_{t}_{may}{s}_0.png', f'{D}{t}_{may}{s}.png')
    with ThreadPoolExecutor(12) as ex: list(ex.map(mot, [(t, s) for t in (ten.split(',') if ten else MU) for s in seeds.split(',')]))


def bang(ra, ten=None, K=4):
    K = int(K); L = ten.split(',') if ten else list(MU); B = {t: sorted(f for f in os.listdir(D) if f.startswith(t + '_')) for t in L}; n = max(map(len, B.values()))
    W = Image.new('RGB', (n * 80 * K, len(L) * 64 * K), (64, 78, 60)); d = ImageDraw.Draw(W)
    for j, t in enumerate(L):
        for i, f in enumerate(B[t]): a = Image.open(D + f).convert('RGBA').crop((0, 0, 80, 64)).resize((80 * K, 64 * K), 0); W.paste(a, (i * 80 * K, j * 64 * K), a); d.text((i * 80 * K + 5, j * 64 * K + 3), f[:-4], fill='white')
    W.save(ra)


CHON = [('tram_kiem_gay', 'pixen33', 'Trâm Kiếm Gãy', 'Cấp 1', 'Thanh kiếm gãy anh nhặt năm tám tuổi'), ('mao_han_mai', 'pixen42', 'Mão Hàn Mai', 'Cấp 5', 'Mai Hoa Kiếm Vũ, năm nhát trong một hơi thở'),
        ('khoi_kiem_trung', 'pixen24', 'Khôi Kiếm Trủng', 'Cấp 13', 'Đêm giữ mộ kiếm, thắng từng người thầy'), ('mao_phi_van', 'pixen43', 'Mão Phi Vân', 'Cấp 20', 'Đạp kiếm lướt qua những đảo đá trên mây'),
        ('mao_anh_kiem', 'pixen22', 'Mão Ảnh Kiếm', 'Cấp 30, nhánh Ảnh Kiếm', 'Cái bóng do chính anh tạo ra'), ('mao_kiem_tien', 'pixen22', 'Mão Kiếm Tiên', 'Cấp 30, nhánh Kiếm Tiên', 'Kiếm của những người thầy đi theo sau lưng')]


def lap(t, ma):      # mũ của bản vẽ + mặt, áo của hình gốc -> cả người 144x144
    import numpy as np; from scipy import ndimage as nd
    P = np.array(Image.open('gen_ai/trang_bi/phoi_chuan/kim_kiem_nam.png').convert('RGBA'))[9 * 144:10 * 144, :144]; G = P[10:90, 32:112]; A = np.array(Image.open(f'{D}{t}_{ma}.png').convert('RGBA')); R = A.copy()
    khoi = t.startswith('khoi'); y0 = 57 if khoi else 38; yy, xx = np.mgrid[:80, :80]
    if khoi: m = (yy >= 57)      # mũ trận che trán, tai: chỉ trả thân áo
    else: m = (yy >= dict(mao_han_mai=37, mao_kiem_tien=35, mao_anh_kiem=34).get(t, y0)) & (xx < (54 if t == "mao_han_mai" else 47)) | (yy >= 57)
    goc_ = G[..., 3] > 0; moi = (A[..., 3] > 0) & ~goc_
    l, n = nd.label(moi, np.ones((3, 3))); to = np.bincount(l.ravel(), minlength=n + 1) >= 10; to[0] = False
    R[m] = np.where((to[l] & moi)[..., None], A, G)[m]
    F = P.copy(); F[10:90, 32:112] = R; return Image.fromarray(F)


def chon(ra, K=4):
    from PIL import ImageFont; K = int(K); f = lambda n, b='b': ImageFont.truetype(f'C:/Windows/Fonts/segoeui{b}.ttf', n); w, h = 104, 100; W = Image.new('RGB', (3 * w * K, 2 * (h * K + 92)), (52, 62, 54)); d = ImageDraw.Draw(W)
    for i, (t, ma, ten, cap, y) in enumerate(CHON):
        a = lap(t, ma).crop((20, 8, 124, 108)).resize((w * K, h * K), 0); X, Y = i % 3 * w * K, i // 3 * (h * K + 92); W.paste(a, (X, Y), a)
        for dy, s, c, p in ((0, f'{i + 1}. {ten}', (255, 214, 120), f(24)), (32, cap, (170, 215, 255), f(16)), (54, y, (235, 235, 225), f(16, ''))): d.text((X + w * K // 2, Y + h * K + dy), s, font=p, fill=c, anchor='ma')
    W.save(ra)


if __name__ == '__main__': globals()[sys.argv[1]](*sys.argv[2:])
