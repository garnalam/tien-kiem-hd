"""Rìu nữ Kiều Mãn: thân người TAY KHÔNG (pixminimax), rìu thật xoay bằng gif_chieu_riu_nu.py. Chạy với PIXELLAB_KHOA=2.
   python tools/chieu_riu_nu.py tach [seed,..]     tách cô tay không / cây rìu từ Cam_riu/east (pixen, 1 lượt mỗi ảnh)
   python tools/chieu_riu_nu.py mua <tên> [seed,..] [hướng]     đoạn múa liền (MUA[tên])
Chiêu 1 (user 23/12: "kiểu múa rìu đẳng cấp mượt mà, nhanh gọn đẹp, nhưng không quá ngắn")."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cuoi_ngua_ai as ai
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
G = 'gen_ai/don_moi/tho_riu_nu/'; CAM = G + 'st_0dede935/dl/Cam_riu/rotations/'; T = G + 'tay/'; os.makedirs(T, exist_ok=True)
TACH = {'the': 'Remove the axe completely: no blade, no handle, no pommel. The woman stays exactly the same, same pose, same face, same red braid, same yellow ribbons, same gold and brown armour, both small hands are empty closed fists in front of her body. Transparent background.',
        'riu': 'Remove the woman completely, keep only the big axe exactly as it is, same place, same angle, same colours: the wide steel blade with spikes, gold ornament, gold rings, the whole straight dark brown wooden handle unbroken from the head to the gold pommel. Transparent background, no hands.'}


def goi(tool, q, ra, n=1):
    t = ai.mcp(tool, q); j = re.search(r'job_id"?\W+([0-9a-f-]{36})', t)
    if not j: print(ra, t[:400]); return
    ai.cho_xong(j.group(1), ra, n); print(ra, 'xong', flush=True)


def tach(seeds):
    u = ai.tai_len(CAM + 'east.png')
    with ThreadPoolExecutor(6) as ex: list(ex.map(lambda v: goi('edit_image_pixen', dict(image_url=u, description=TACH[v[0]], no_background=True, seed=v[1]), f'{T}{v[0]}_{v[1]}_' + '{}.png'), [(k, s) for k in TACH for s in seeds]))


NGUOI = 'a chibi young woman warrior with red hair in a bun and one long thick red braid, yellow ribbons, white fur shoulders, golden and brown armour, empty-handed'
_S = ' Both small closed fists always stay together as if gripping one long heavy pole. Every frame is a clean sharp full-body pose. Only her body, clothes and hair exist: no weapon, no light arcs, no trail, no smear, no dust, no ground, empty background.'
MUA = {      # tên: (số khung, lời)
    'm1': (40, 'One continuous graceful martial arts dance like a world champion of wushu, never stopping, every move flows into the next: she glides one long step forward and swings both fists around in a wide circle, turns a full spin on one foot with her arms stretched out and her braid flying in a circle, '
               'sinks into a very low spinning crouch with one leg sweeping along the ground, rises spinning into a light twirling leap with both feet off the ground, lands softly in a deep lunge with both arms thrust forward, then stands up into her guard again.'),
    'm2': (40, 'Beautiful fluid spear dance of a kung fu master, constant smooth rotation: she rolls both fists over her head and around her back, whirls her whole body around twice while stepping forward, long braid and ribbons drawing circles, dips low to the ground in a wide stance, '
               'then uncoils upward in a high spinning jump and comes down in a strong wide lunge facing right, and calmly rises to her guard.')}


def lon(p, n=128):      # đặt ảnh 112 vào khung 128, giữ chân
    a = Image.open(p).convert('RGBA'); b = Image.new('RGBA', (n, n)); b.paste(a, ((n - a.width) // 2 + 8, n - a.height - 4)); f = p[:-4] + f'_l{n}.png'; b.save(f); return f


def mua(ten, seeds, h='east', dau='the_1_0', cuoi='the_1_0'):
    n, loi = MUA[ten]; q = dict(description=(loi + _S)[:1000], frame_count=n, first_frame_url=ai.tai_len(lon(f'{T}{dau}.png')), direction=h, view='low top-down', subject_description=NGUOI)
    if cuoi: q['last_frame_url'] = ai.tai_len(lon(f'{T}{cuoi}.png'))
    def mot(s): d = f'{G}kn1/{ten}/{h}_{s}'; os.makedirs(d, exist_ok=True); goi('animate_image_pixminimax', dict(q, seed=s), d + '/{:02d}.png', n + 1)
    with ThreadPoolExecutor(4) as ex: list(ex.map(mot, seeds))


def xem(d, ra, cot=10, K=2):
    fs = sorted(f for f in os.listdir(d) if f.endswith('.png')); a0 = Image.open(f'{d}/{fs[0]}'); w, h = a0.width * K, a0.height * K; W = Image.new('RGB', (cot * w, -(-len(fs) // cot) * h), (64, 78, 60))
    from PIL import ImageDraw
    for i, f in enumerate(fs): a = Image.open(f'{d}/{f}').convert('RGBA').resize((w, h), 0); W.paste(a, (i % cot * w, i // cot * h), a); ImageDraw.Draw(W).text((i % cot * w + 4, i // cot * h + 2), str(i), fill=(255, 255, 120))
    W.save(ra); print(ra, W.size)


if __name__ == '__main__':
    a = sys.argv
    if a[1] == 'tach': tach([int(x) for x in a[2].split(',')])
    elif a[1] == 'mua': mua(a[2], [int(x) for x in a[3].split(',')], *a[4:])
    elif a[1] == 'xem': xem(a[2], a[3])
