# Năm người thầy đã khuất của chiêu 5: mỗi người mặt, tóc, áo riêng, cùng cỡ người chibi trong game. PIXELLAB_KHOA=2 python .../gen_thay.py [hinh|mua]
import sys, os; sys.path[:0] = ['tools', 'gen_ai/ket_qua/tho/rnu2']
import cuoi_ngua_ai as ai
from giap import job
from concurrent.futures import ThreadPoolExecutor
R = 'gen_ai/ket_qua/kim/lam_lai/kiem_nam/'; G = 'gen_ai/don_moi/kim_kiem_nam/moi/'
TH = {1: ('an old master with a long white beard, long eyebrows, hair in a small topknot, a plain long ancient Vietnamese robe', 'raises the sword straight above his head and brings down one crushing vertical cut'),
      2: ('a stern middle-aged general with a short black beard, an ancient Vietnamese lamellar armour and a red head cloth', 'draws the sword back behind his hip and unleashes one wide flat horizontal cut'),
      3: ('a graceful middle-aged woman master with a high round hair bun with a gold pin and a long flowing layered robe with wide sleeves', 'glides forward and makes one very long deep lunging thrust'),
      4: ('a lean wanderer with a conical palm-leaf hat, a short cape and wrapped sleeves, chin with stubble', 'drops very low and cuts from the ground steeply up to the sky'),
      5: ('a big broad-shouldered bald master with a thick moustache, one bare forearm bracer, a heavy robe and a wide sash', 'heaves the sword off his shoulder in one huge diagonal cut to the ground')}
if __name__ == '__main__' and sys.argv[1] == 'hinh':
    u = ai.tai_len(G + 'cam_256.png')
    with ThreadPoolExecutor(5) as ex: list(ex.map(lambda v: job('edit_image_pro_flash', dict(image_url=u, description=f'Replace the swordsman by {TH[v[0]][0]}. No crown, no ponytail, no lavender hair. Same chibi body size and proportions, same standing pose facing right, same place, same outline style, holding exactly the same huge greatsword at the same angle and size. Face clear with two simple eyes. Crisp clean pixel art, transparent background.', no_background=True, seed=v[1]), f'{R}thay/{v[0]}_{v[1]}_' + '{}.png'), [(k, s) for k in TH for s in (1, 2)]))
