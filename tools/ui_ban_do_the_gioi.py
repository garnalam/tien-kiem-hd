"""Ban do the gioi (Lenh 5): 3 phuong an tranh nen, create_image_pro 688x384 (25 luot moi tam).
   Bo cuc lay tu gen_ai/tham_chieu/ui/the_gioi.png (7 luc giac), net ve lay tu ban do vung Trung Chau PixelLab da ve
   (gen_ai/ban_do/trung_chau/vung/pa_pro.png). Khong co chu: ten vung game tu viet bang phong Ark Pixel.
   python tools/ui_ban_do_the_gioi.py [giay] [mau] [dem]  -> gen_ai/ui/ban_do/pa_<ten>_0.png"""
import sys, re, os, threading
sys.path.insert(0, os.path.dirname(__file__))
from cuoi_ngua_ai import mcp, cho_xong, tai_len, G

D = G + '/gen_ai/ui/ban_do/'
os.makedirs(D, exist_ok=True)


def url(p):
    r = tai_len(p)
    return r if r.startswith(('upload:', 'http')) else 'upload:' + r


BO_CUC = ('A top-down fantasy WORLD MAP of a Chinese xianxia continent, 7 hexagonal lands arranged exactly like the layout '
          'reference: one hexagon in the centre, six around it. Centre: Trung Chau, green plains with a walled golden imperial '
          'capital city and roads going out to every neighbour. Top: Water nation, blue lakes, rivers, a canal city and small '
          'islands. Upper left: Wood nation, dense deep green ancient forest with bamboo villages. Upper right: Fire nation, red '
          'sand desert, red stone city, canyons and a small lava crater. Lower left: Metal nation, white snowy mountains, an ice '
          'lake and a white jade city. Lower right: Earth nation, golden terraced hills, a mountain city and quarries. Bottom: '
          'the Dark land, withered purple-black cursed ground, a ruined demon castle and a chasm. Each land fills its hexagon, '
          'the hexagon borders are soft natural edges (mountain ridges, rivers), each land has one small walled city. '
          'No text, no labels, no letters, no UI, no frame. Pixel art, crisp hand-placed pixels, rich detail, 16:9.')
PA = {
    'giay': 'Painted on an old yellowed parchment paper map: faded warm sepia ink, the sea around the continent is aged paper with '
            'ink wave lines and a compass rose in a corner, soft watercolour tints for each land.',
    'mau': 'Bright vivid colours like a classic 16-bit RPG overworld, the continent floats in a deep blue ocean with white wave '
           'foam along the coast and a few fluffy clouds drifting over the corners.',
    'dem': 'At dusk seen from the sky: the continent sits in a sea of soft golden-pink clouds, warm sunset light from the left, '
           'long shadows, glowing lanterns in the cities, faint mist over the Dark land.',
}


def chay(ten, seed, refs):
    t = mcp('create_image_pro', {'description': BO_CUC + ' ' + PA[ten], 'width': 688, 'height': 384, 'no_background': False,
                                 'seed': seed, 'reference_images': refs})
    j = re.search(r'job_id: ([0-9a-f-]{36})', t) or re.search(r'([0-9a-f]{8}-[0-9a-f-]{27})', t)
    print(ten, j.group(1) if j else t[:300], flush=True)
    if j:
        cho_xong(j.group(1), D + 'pa_' + ten + '_{}.png', 1)
        print(ten, 'xong', flush=True)


refs = [{'url': url(G + '/gen_ai/tham_chieu/ui/the_gioi.png'), 'usage': 'layout of the 7 hexagon lands and what each land looks like'},
        {'url': url(G + '/gen_ai/ban_do/trung_chau/vung/pa_pro.png'), 'usage': 'pixel art style and how terrain and cities are drawn'}]
ts = [threading.Thread(target=chay, args=(t, 21 + i, refs)) for i, t in enumerate(sys.argv[1:] or PA)]
[t.start() for t in ts]; [t.join() for t in ts]
