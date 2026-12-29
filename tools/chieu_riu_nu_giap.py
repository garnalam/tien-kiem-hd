"""Rìu nữ chiêu 2 "Kim Ngưu Giáp" (user 23/12: áo giáp sừng trâu vàng, buff trâu bò, đánh chiêu nào đau chiêu đấy, hồi phục). Giáp mẫu: gen_ai/ket_qua/tho/rnu2/giap/g_k2_0.png (192x192, giữa chân x=88, đất y=160)
   PIXELLAB_KHOA=2 python tools/chieu_riu_nu_giap.py <tên động tác> seed,seed | hinh  -> gen_ai/don_moi/tho_riu_nu/kn2b/<tên>/east_<seed>/00.. ; hình lớn: gen_ai/ket_qua/tho/rnu2/"""
import os, sys, re, time; sys.path[:0] = ['tools', 'gen_ai/ket_qua/tho/rnu2']
import cuoi_ngua_ai as ai, chieu_riu_nu_bai as b
from giap import job
from chieu_riu_nu import G
from concurrent.futures import ThreadPoolExecutor
R = 'gen_ai/ket_qua/tho/rnu2/'; GIAP = R + 'giap/g_k2_0.png'      # user 23/12 chê mũ sừng to (pf_b2): bỏ mũ, giữ tóc
SU = 'a small chibi woman warrior in elegant heavy golden armor with a golden buffalo-head shoulder guard, bare head with red hair in a high ponytail and yellow ribbon, crimson cape, holding a big heavy battle axe with both hands'
_S = ' No helmet, nothing on her head. The armor and axe are rigid and always keep the same size and shape. Both hands stay on the shaft. She never spins around and never twirls the axe. Clean sharp poses, snappy powerful strikes, no dust, empty background.'
D = {
 'vao': (16, 'She stamps one foot and pounds the butt of the axe on the ground with a fierce roar; blazing golden light wraps her body and thick golden armor plates snap onto her one after another: boots, scale skirt, breastplate, gauntlets, and last the golden buffalo-head shoulder guard with its horns; the crimson cape bursts open behind her and her hair blows up in the golden wind; no helmet, nothing on her head; she ends in a proud guard. No ground, empty background.'),
 'li': (24, 'An unstoppable armored juggernaut strides forward with heavy steady steps like a bull, axe held ready in front; chin up, fierce calm eyes, cape and hair swaying, unshakable, never slowing down; returns to her guard. No attacks, no slashes, nothing hits her.' + _S),
 'd1': (40, 'An armored juggernaut fights with crushing slow-then-fast heavy strikes: raises the axe high and smashes it straight down ahead with full weight; plants her feet, tears the axe up from the ground in one huge rising cut like a bull tossing its horns; hoists the axe far behind her back, holds for a breath, then one gigantic overhead chop into a deep lunge; rises proudly to her guard.' + _S),
 'd2': (40, 'An armored juggernaut fights like a charging bull with her axe: drags the axe low behind her, takes three heavy running steps, and rips the blade up from low to high in a huge rising cut; turns the blade over and rips a second rising cut; then a brutal wide horizontal cleave straight ahead with the whole body behind it, cape flying; stops, and rises proudly to her guard.' + _S)}
H = {'dau': ((248, 224), 'The colossal head and neck of a furious golden water buffalo spirit roaring, facing right in profile three-quarter view, two enormous long ribbed golden horns sweeping up and back, glowing amber eyes, steam of golden light from the nostrils, mane of golden flame dissolving at the neck. Majestic, terrifying, high quality detailed pixel art, crisp pixels, rich gold and deep red-brown shading, no body, no ground, transparent background.'),
     'hoi': ((128, 160), 'Healing life energy: several slender ribbons of emerald green and golden light rising upward and curling inward around an empty center, tiny glowing motes, tapered elegant strands, high quality pixel art, crisp pixels, no character, no ground, transparent background.'),
     'vets': ((256, 64), 'A single horizontal heavy axe slash trail texture shaped like a long buffalo horn: thick bright ivory-white hot edge on top, solid polished gold with ribbed amber bands below, deep red-brown lower rim, tapering to a sharp point at the left end, thick at the right end. High quality pixel art, crisp pixels, transparent background.')}

_N = ' The axe is held diagonally in both hands across her body exactly like in the first frame and barely moves. The armor and axe are rigid and always keep the same size and shape. No helmet. No attack, no slash, no dust, empty background. Seamless loop.'
DC = {      # hình đi lại lúc đang mặc giáp (24/12): đứng thở, đi, chạy; khung đầu = khung cuối
 'gdung': (16, 'She stands still in a proud heavy guard and breathes slowly: chest and shoulders rise and fall slightly, cape and hair sway gently in the wind. Feet planted, never step.' + _N),
 'gdi': (24, 'Walk cycle in place {f}: heavy steady armored steps, legs clearly alternating, knees lifting, body bobbing slightly, cape and hair swaying. She stays in the middle of the picture.' + _N),
 'gchay': (24, 'Run cycle in place {f}: fast powerful armored running, body leaning forward, legs clearly alternating with long strides, both feet leave the ground, cape and hair streaming behind. She stays in the middle of the picture.' + _N)}
GIAPS = {'east': GIAP, 'south': R + 'giap/h_south3_0.png', 'north': R + 'giap/h_north3_0.png'}
_K = ' She always faces {f} and stays in the middle of the picture.'
DX = {      # hướng xuống / lên: cùng bài với hướng ngang, {f} = hướng đánh
 'vao': (16, 'She raises the axe and pounds it on the ground {f} with a fierce roar; blazing golden light wraps her body and golden armor plates snap onto her one after another: boots, scale skirt, breastplate, gauntlets, and last the golden buffalo-head shoulder guards; the crimson cape bursts open and her hair blows up in the golden wind; no helmet; she ends in a proud guard. No ground, no circles, empty background.' + _K),
 'li': (24, 'An unstoppable armored juggernaut strides forward {f} with heavy steady steps, axe held ready, chin up, cape and hair swaying, unshakable, never slowing down; returns to her guard. No attacks, no slashes, she never swings the axe.' + _K + _S),
 'd1': (40, 'An armored juggernaut fights with crushing slow-then-fast heavy strikes: raises the axe high overhead and smashes it straight down in front of her {f}; plants her feet, tears the axe up from the ground at her side in one huge rising cut until it stands high above her head; hoists the axe behind her shoulder, holds for a breath, then one gigantic overhead chop {f} into a deep low lunge; rises proudly to her guard.' + _K + _S),
 'd2': (40, 'An armored juggernaut fights with her heavy axe: drags the axe low at her side and rips the blade up from low to high in a huge rising cut; then an overhead chop down {f}; then winds the axe far back to one side, holds, and unleashes a brutal wide horizontal cleave sweeping across the whole space in front of her from one side to the other, cape flying; holds the finish; rises proudly to her guard.' + _K + _S)}


def mua(ten, seeds, h='east'):
    n, d = DC[ten] if ten in DC else D[ten] if h == 'east' else DX[ten]; d = d.replace('{f}', (b._XU.get(h, '').rstrip(',') or 'to the right')); g = ai.tai_len(GIAPS[h]); f = ai.tai_len(b.dau(h)) if ten == 'vao' else g
    def mot(s): o = f'{G}kn2b/{ten}/{h}_{s}'; os.makedirs(o, exist_ok=True); job('animate_image_pixminimax', dict(description=d[:1000], frame_count=n, first_frame_url=f, last_frame_url=g, direction=h, view='low top-down', subject_description=SU if ten != 'vao' else 'a small chibi woman warrior with a long red braid holding a big heavy battle axe, who transforms into elegant golden buffalo armor without any helmet', seed=s), o + '/{:02d}.png', n + 1)
    with ThreadPoolExecutor(3) as ex: list(ex.map(mot, seeds))


if __name__ == '__main__':
    if sys.argv[1] == 'hinh':
        with ThreadPoolExecutor(8) as ex: list(ex.map(lambda v: job('create_image_pixen', dict(description=H[v[0]][1], width=H[v[0]][0][0], height=H[v[0]][0][1], no_background=True, seed=v[1]), f'{R}{v[0]}_{v[1]}_' + '{}.png'), [(k, s) for k in H for s in (1, 2, 3)]))
    else: mua(sys.argv[1], [int(x) for x in sys.argv[2].split(',')], *sys.argv[3:4])
