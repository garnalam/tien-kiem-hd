"""Rìu nữ chiêu 1 bản 2 "múa trụ rìu" (user 23/12 chê bản quay rìu: "động tác quay rìu lặp lại quá nhiều, cả ở đao cũng có"): rìu cắm đứng yên dưới đất, cô múa quanh cán.
   PIXELLAB_KHOA=2 python tools/chieu_riu_nu_tru.py <tên> seed,seed     -> gen_ai/don_moi/tho_riu_nu/kn1/<tên>/east_<seed>/00..40.png (160x160, trục rìu x=76, đất y=140)"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cuoi_ngua_ai as ai
from chieu_riu_nu import G, NGUOI, goi
from concurrent.futures import ThreadPoolExecutor
_S = ' The axe never moves, never tilts and never turns: it stays planted upright in the ground like an iron pole at the same spot in every frame. Clean sharp full-body poses, no light arcs, no smear, no dust, empty background.'
TRU = {'t1': (40, 'A world champion acrobat performs a graceful martial routine on the planted pole, flowing without a pause: she grips the shaft with both hands, kicks off the ground and lifts her whole body out sideways, straight and horizontal in the air, driving both feet to the right in a double kick; '
              'she folds her legs up and balances upside down in a handstand on top of the shaft, legs split wide, long braid hanging down; then her straight leg swings over and comes down to the right in a powerful heel kick; she lands softly in a low crouch beside the shaft and rises, both hands on the shaft again.'),
       't2': (40, 'Smooth acrobatic kung fu around the planted pole: one hand on the shaft, she leaps and runs two steps up in the air, body leaning out horizontal, kicking right with one foot, then the other foot; tucks her knees, slides down the shaft into a very low split stance with one leg stretched to the right along the ground, '
              'pushes up again into a one-handed handstand on the shaft and snaps both legs down to the right like an axe, landing in a strong wide stance, both hands on the shaft.')}

GIAT = 'She grips the shaft of the planted axe with both hands and heaves with her legs and back: the heavy axe head tears free from the ground and swings up to the right in one single huge rising cut, the blade leading, from the ground to high in front of her, her whole body stretching up onto her toes, braid flying down behind her. She holds the raised axe for a moment, then lowers it calmly into her guard, axe held diagonally in front of her body. The axe is rigid and keeps exactly the same size and shape. Only one single upward swing, no spinning. Clean sharp poses, no light arcs, no smear, no dust, empty background.'


def giat(seeds, dau='t1/east_1/32', n=20):      # giật rìu lên khỏi đất: một nhát hất ngược
    u = ai.tai_len(f'{G}kn1/{dau}.png'); q = dict(description=GIAT[:1000], frame_count=n, first_frame_url=u, direction='east', view='low top-down', subject_description=NGUOI.replace(', empty-handed', '') + ', crouching beside her big battle axe which is planted upside down in the ground')
    def mot(s): d = f'{G}kn1/giat/east_{s}'; os.makedirs(d, exist_ok=True); goi('animate_image_pixminimax', dict(q, seed=s), d + '/{:02d}.png', n + 1)
    with ThreadPoolExecutor(4) as ex: list(ex.map(mot, seeds))


def mua(ten, seeds):
    n, loi = TRU[ten]; u = ai.tai_len(G + 'tay/cam_dat_160.png'); q = dict(description=(loi + _S)[:1000], frame_count=n, first_frame_url=u, last_frame_url=u, direction='east', view='low top-down', subject_description=NGUOI.replace(', empty-handed', '') + ', standing behind her big battle axe which is planted upside down in the ground, its shaft standing straight up like a pole')
    def mot(s): d = f'{G}kn1/{ten}/east_{s}'; os.makedirs(d, exist_ok=True); goi('animate_image_pixminimax', dict(q, seed=s), d + '/{:02d}.png', n + 1)
    with ThreadPoolExecutor(4) as ex: list(ex.map(mot, seeds))


if __name__ == '__main__': giat([int(x) for x in sys.argv[2].split(',')]) if sys.argv[1] == 'giat' else mua(sys.argv[1], [int(x) for x in sys.argv[2].split(',')])
