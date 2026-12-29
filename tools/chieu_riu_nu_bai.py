"""Rìu nữ chiêu 1 bản 3 "bài rìu" (user 23/12: "phải dùng rìu múa chiêu chứ sao lại dùng thân thế"; trước đó chê quay rìu lặp với đao): cô CẦM RÌU THẬT, mỗi nhát một kiểu (bổ, móc, thúc chuôi, hất, đâm), không xoay vòng.
   PIXELLAB_KHOA=2 python tools/chieu_riu_nu_bai.py <tên> seed,seed [hướng]    -> gen_ai/don_moi/tho_riu_nu/kn1/<tên>/<hướng>_<seed>/00..40.png (192x192, giữa chân x=88, đất y=160)"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cuoi_ngua_ai as ai
from PIL import Image
from chieu_riu_nu import G, CAM, NGUOI, goi
from concurrent.futures import ThreadPoolExecutor
_S = ' Both hands stay on the shaft. The axe is rigid, always the same size and shape. She never spins around and never twirls the axe in circles. Clean sharp poses, snappy strikes, no dust, empty background.'
BAI = {
 'b1': 'A grandmaster performs an elegant axe form, every stroke different, one flowing into the next: she steps in and chops diagonally down to the right; hooks the axe beard and pulls it back low to her hip; steps and thrusts the golden pommel straight forward; '
       'sweeps the blade up in a tall rising cut; lets the raised axe sink across her shoulders, then steps deep and chops straight down in front of her into a low kneeling stance; rises calmly to her guard.',
 'b2': 'A grandmaster performs a graceful axe dance made of big crescent cuts like the horns of a bull: low stance, one long crescent cut from low left up to high right; the blade turns over at the top and falls in a crescent down to low left; second crescent cut from low up to the right again, taller, rising on her toes; '
       'she draws the axe back beside her ear, holds for a breath, and lunges very deep, thrusting the axe head straight forward like a bull charging; then returns calmly to her guard.',
 'b3': 'A grandmaster performs a refined axe form: she glides forward, pushes the flat of the axe head out to block, slides her hands along the shaft to a short grip and makes two quick short cuts, down then up; passes the axe behind her back from one hand to the other and it comes out low as a forward cut; '
       'slides back to a long grip, leans far back with the axe behind her, and snaps forward in one huge overhead chop landing in a deep lunge; rises calmly to her guard.'}

_XU = {'south': 'toward the viewer, downward in the picture,', 'north': 'away from the viewer, upward in the picture,'}
# hướng xuống / lên: cùng bài với hướng ngang (b1 + nhát hất của b2 + nhát bổ của b3)
BAI['c1'] = ('A grandmaster, always facing {f}, performs an elegant axe form striking straight ahead {f} every stroke different: raises the axe and chops down ahead; hooks and pulls the axe head back low beside her hip; sweeps it low forward across the ground; '
       'rips the blade up in one tall rising cut until the axe stands high above her head; lets it sink across her shoulders and holds for a breath; steps deep and chops straight down ahead with full force into a low lunge; rises calmly to her guard.')
BAI['c2'] = ('A grandmaster, always facing {f}, performs a powerful axe form: one huge rising crescent cut from the ground at her side up to high above her head, rising on her toes; the axe rests across her shoulders for a breath; she leans far back with the axe behind her, '
       'then snaps forward {f} in one gigantic overhead chop, landing in a deep low lunge with the axe head on the ground ahead of her; holds; rises calmly to her guard.')


def dau(h='east', n=192):
    a = Image.open(CAM + h + '.png').convert('RGBA'); b = Image.new('RGBA', (n, n)); b.paste(a, (88 - 58, 160 - 92) if h == 'east' else (96 - 58, (136 if h == 'south' else 160) - 92)); f = f'{G}tay/cam_{h}_192.png'; b.save(f); return f


def mua(ten, seeds, h='east', n=40):
    u = ai.tai_len(dau(h)); q = dict(description=(BAI[ten].replace('{f}', _XU.get(h, '')) + _S)[:1000], frame_count=n, first_frame_url=u, last_frame_url=u, direction=h, view='low top-down', subject_description=NGUOI.replace('empty-handed', 'holding a big heavy battle axe with a wide steel blade, gold ornament and long wooden shaft in both hands'))
    def mot(s): d = f'{G}kn1/{ten}/{h}_{s}'; os.makedirs(d, exist_ok=True); goi('animate_image_pixminimax', dict(q, seed=s), d + '/{:02d}.png', n + 1)
    with ThreadPoolExecutor(4) as ex: list(ex.map(mot, seeds))


if __name__ == '__main__': mua(sys.argv[1], [int(x) for x in sys.argv[2].split(',')], *sys.argv[3:4])
