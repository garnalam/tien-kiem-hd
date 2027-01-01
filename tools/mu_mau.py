"""Phác các kiểu mũ lên kiếm nam để user chọn. PIXELLAB_KHOA=3 python tools/mu_mau.py phac <seed,seed> [tên,tên]   (1 lượt mỗi hình)
   -> gen_ai/trang_bi/mu/mau/<tên>_<seed>.png ; python tools/mu_mau.py bang <ra.png>"""
import os, sys; sys.path.insert(0, 'tools')
from PIL import Image
D = 'gen_ai/trang_bi/mu/mau/'; PHOI = 'gen_ai/trang_bi/phoi_chuan/kim_kiem_nam.png'; O = 144
BO = 'Replace the small gold crown and the white topknot ponytail on top of his head with new headwear: '
GIU = (' It sits snugly on the head and is centred. The face, the eyes, the long silver white hair falling at the sides and back, the clothes, the armour and the pose stay exactly the same. '
       'Ancient East Asian wuxia style, crisp clean pixel art with a dark outline. No horns, no animal ears, no weapon, no background.')
MU = {
    'khan': 'a deep navy blue cloth headband wrapped twice around the forehead, with a small silver plate in the middle and a knot at the back whose two long cloth tails hang down behind his shoulder. His silver hair is tied in a simple low bun on top with the same navy cloth.',
    'non': 'a wide shallow conical woven bamboo traveller hat, warm straw brown with a thin navy rim, tied under the chin with a navy ribbon. The brim is wider than his shoulders and tilted up so that his whole face is clearly visible.',
    'mao_bac': 'a compact ornate silver guan of a young sword sect disciple: one broad curved silver plate shaped like an upright lotus petal with cloud engraving and a small blue gem, wrapped closely around a small neat round topknot, with one thin horizontal silver hairpin through it and two narrow navy silk ribbons hanging behind the head. The guan is low, about as tall as his forehead is wide.',
    'mu_tran_ma': 'a heavy dark steel general battle helmet: a rounded dome with gold ribs, a pointed spike on top with a short full red horsehair tassel, a gold brow plate, and layered scale-armour flaps with gold trim hanging over the ears and nape. The face is open.',
    'mao_nhat_thuc': 'one single headpiece shaped like a solar eclipse: a large upright round disc, solid matte black in the middle with a thick bright gold ring edge and twelve short triangular gold rays, fixed upright behind the top of his smooth silver hair like a rising sun. On the forehead is a narrow plain gold band with one small black gem. There is only smooth silver hair in front of the disc, no cap, no hat, no second crown.',
    'mao_van_kiem': 'one single imperial golden crown sitting low on the forehead: a broad gold band engraved with clouds and one large blue gem in the center, and from the top edge of this band rise five broad flat silver sword blades pointing straight up like a fan, wide double edged blades with sharp tips and a bright highlight, the middle blade the tallest and widest, the outer ones shorter. No second crown, no hair band, no pins, no round knobs.',
}


def goc(p): P = Image.open(PHOI).convert('RGBA'); P.crop((32, 9 * O + 10, 112, 9 * O + 90)).save(p)      # nhìn chéo trước, nửa người trên


def phac(seeds, ten=None):
    import cuoi_ngua_ai as ai; from thay_ao import cho_job; from concurrent.futures import ThreadPoolExecutor
    os.makedirs(D, exist_ok=True); goc(D + 'goc.png'); u = ai.tai_len(D + 'goc.png')
    def mot(v):
        t, s = v; r = ai.mcp('edit_image_pixen', dict(image_url=u, description=BO + MU[t] + GIU, width=80, height=80, seed=int(s), no_background=True)); j = cho_job(r)
        if not j: print(t, s, r[:200]); return
        ai.cho_xong(j, f'{D}_{t}_{s}_' + '{}.png', 1); os.replace(f'{D}_{t}_{s}_0.png', f'{D}{t}_{s}.png'); print(t, s, flush=True)
    with ThreadPoolExecutor(8) as ex: list(ex.map(mot, [(t, s) for t in (ten.split(',') if ten else MU) for s in seeds.split(',')]))


def bang(ra, K=4):
    K = int(K)
    L = [t for t in MU]; S = sorted({f[:-4].rsplit('_', 1)[1] for f in os.listdir(D) if f[0] != '_' and '_' in f and f[:-4].rsplit('_', 1)[0] in MU}, key=int)
    W = Image.new('RGB', ((len(L) + 1) * 80 * K, len(S) * 80 * K), (64, 78, 60))
    for i, t in enumerate(['goc'] + L):
        for j, s in enumerate(S):
            p = D + ('goc.png' if t == 'goc' else f'{t}_{s}.png')
            if os.path.exists(p): a = Image.open(p).convert('RGBA').resize((80 * K, 80 * K), 0); W.paste(a, (i * 80 * K, j * 80 * K), a)
    W.save(ra); print(L, S)


if __name__ == '__main__': globals()[sys.argv[1]](*sys.argv[2:])
