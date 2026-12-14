"""Nen man chon nhan vat, lan 2 (14/12): user che nen cu 'bi lap' (doi xung trai-phai, 2 tang san tron, giong man tieu de:
   hoa dao + hoang hon tim). 3 phuong an KHONG doi xung, khong hoa dao, khac han man tieu de; be da o giua, trai/phai de trong
   cho bang. create_image_pro 640x360 (25 luot moi tam). Ra gen_ai/ui/chon_nv/nen2_<ten>_0.png"""
import sys, re, os, threading
sys.path.insert(0, os.path.dirname(__file__))
from cuoi_ngua_ai import mcp, cho_xong, G
D = G + '/gen_ai/ui/chon_nv/'
CHUNG = (' Pixel art, crisp hand-placed pixels, rich detail, 16:9 game menu background seen from slightly above. '
         'One single round stone altar platform with carved rings in the exact centre, empty, standing on the ground (only ONE platform, no second plaza). '
         'Composition must be asymmetric and NOT mirrored: left side and right side completely different. '
         'Keep the left third and right third calm and darker so UI panels can sit on top. '
         'No cherry blossoms, no pink sky, no characters, no people, no text, no UI.')
PA = {
    'dien': ('Inside a vast ancient xianxia sect hall at night: tall dark red lacquered pillars only on the right side, '
             'five hanging silk banners of the five elements (gold, green, blue, red, brown) on the left, a giant round moon window behind the altar '
             'showing a night sky with stars, warm candle light and incense smoke, polished dark stone floor with reflections.'),
    'dinh': ('A windswept mountain summit sword tomb at clear sunrise: hundreds of old swords stuck in the rocks around the altar, one huge '
             'twisted ancient pine tree leaning in from the left, a sheer cliff edge and a sea of clouds on the right, distant blue peaks, '
             'golden morning light from the right, cool blue shadows.'),
    'ho': ('A five-element shrine on a dark lake at night under a starry sky and aurora: the altar sits on stepping stones in the water, '
           'a single tall stone pagoda on the left far behind, giant glowing lotus leaves and reeds in the right foreground, '
           'fireflies, moonlight reflections on the calm water, deep blue and teal palette with warm lantern accents.'),
}
def chay(ten, seed):
    t = mcp('create_image_pro', {'description': PA[ten] + CHUNG, 'width': 640, 'height': 360, 'no_background': False, 'seed': seed})
    j = re.search(r'job_id: ([0-9a-f-]{36})', t) or re.search(r'([0-9a-f]{8}-[0-9a-f-]{27})', t)
    print(ten, j.group(1) if j else t[:300], flush=True)
    if j:
        cho_xong(j.group(1), D + 'nen2_' + ten + '_{}.png', 1); print(ten, 'xong', flush=True)
ts = [threading.Thread(target=chay, args=(t, 7 + i)) for i, t in enumerate(sys.argv[1:] or PA)]
[t.start() for t in ts]; [t.join() for t in ts]
