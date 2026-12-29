# Hỏa Vực Hồ (user chọn mẫu C 21/12) cho chiêu 5 Dạ Ảnh: 3 hướng, chuyển động 16 khung. PIXELLAB_KHOA=2 python tools/vfx_hoa_vuc_ho.py hinh ten:seed ... | dong ten:anh:cuoi:seed ...
import sys, os, re, time; sys.path.insert(0, 'tools'); import cuoi_ngua_ai as ai
from concurrent.futures import ThreadPoolExecutor
K = 'gen_ai/ket_qua/hoa/ho_ly6/'; GOC = K + 'c_411_0.png'; RONG = 'gen_ai/ket_qua/hoa/rong_thuc/p_chom_1_0.png'; TAN = 'gen_ai/ket_qua/hoa/ho_ly5/p_tan_0.png'
CON = 'The exact same colossal ancient nine-tailed fox beast of living fire as in the first reference (same long swept-back pointed ears, bold black markings around narrow glowing eyes, white-gold cheeks and chest, heavy flame mane, thick crimson and orange flame tails, black claws), '
ST = ' Same thick confident flowing flame shapes, strong black outline, deep crimson shadows, orange, gold and white-gold highlights. Awe-inspiring, regal, divine guardian beast, beautiful and dignified, never cute, no gore, no person. Transparent background, everything inside the picture with empty margin, nothing cut off.'
HINH = {'s': CON + 'seen straight from the front, facing the viewer, symmetrical and imposing. Only the upper half visible: enormous head, neck, broad shoulders, two powerful clawed forepaws spread low on both sides, emerging from a sea of swirling flame that fades out at the bottom. Head slightly lowered, jaws open showing fangs, tails sweeping up on both sides behind the head like a crown.',
        'n': CON + 'seen from directly behind, facing away from the viewer, its face completely hidden. Only the back of its head with two tall ears, the thick mane flowing down the back of the neck, and the broad powerful back and shoulders are visible, emerging from a sea of swirling flame that fades out at the bottom. Nine huge tails sweep up and outward on both sides like a crown, leaving the head clearly visible in the middle.'}
CO = ' The body stays in the same place, same size, same pixel art style and colours, nothing else appears, no ball, no beam, transparent background.'
MO = {'giu': 'The giant fire fox breathes powerfully, chest and shoulders rising and falling, mane and nine flame tails flowing and coiling like fire in a strong wind, the sea of flame at its base rolling and licking upward. Smooth seamless loop.' + CO,
      'gam': 'The giant fire fox draws its head back, then thrusts its head forward in a mighty roar with jaws wide open, mane and tails whipped backward by the force, the flames at its base bursting outward, then it settles back.' + CO,
      'giu2': 'Only the nine big flame tails, the mane and the sea of flame move: every tail sways and curls in wide slow waves one after another like seaweed in a current, the mane streams backward, the chest breathes. Head, mouth and paw stay still. Smooth seamless loop.' + CO,
      'gam2': 'Seen from the back only. The back of the head stays exactly as it is, two ears laid back; the mane and all nine tails are blown outward and downward toward the viewer by a huge shock wave coming from the far side, flames at the base burst outward, then everything flows back up to where it was.' + CO,
      'gam3': 'The giant fire fox lowers its head and roars straight at the viewer, jaws opening wide with long fangs, narrow glowing eyes and black eye markings stay clearly visible above the open mouth, shoulders push forward, mane and tails flare outward, flames at its base burst outward, then it settles back.' + CO,
      'len': 'The bonfire swells and a giant nine-tailed fire fox surges up out of the flames head first, neck, chest and shoulders rising out of the fire, then its flame tails unfurl one after another on both sides until it towers at full height. Smooth powerful continuous motion. The fire stays at its base, same pixel art style and colours, transparent background.',
      'tan': 'The giant fire fox dissolves gracefully from the bottom up into streaming ribbons of flame and embers that swirl upward and burn out, until only thin scattered wisps are left. Same colours, transparent background.'}
SUB = 'a colossal nine-tailed fox beast made of living fire, upper body rising from a sea of flame'


def hinh(v):
    t, s = v.split(':'); q = dict(description=HINH[t] + ST, width=256, height=256, no_background=True, seed=int(s), reference_images=[{'url': ai.tai_len(GOC), 'usage': 'the fox beast itself: head, markings, mane, tails, colours, flame base'}, {'url': ai.tai_len(RONG), 'usage': 'pixel art style and shading only, not the creature'}])
    r = ai.mcp('create_image_pro', q); m = re.search(r'job_id"?\W+([0-9a-f-]{36})', r)
    if not m: print(v, r[:300]); return
    ai.cho_xong(m.group(1), f'{K}h_{t}_{s}_{{}}.png', 1); print(v, flush=True)


def dong(v):      # ten = giu_e / gam_s ...; ảnh đầu, ảnh cuối ('-' = không), seed
    ten, dau, cuoi, seed = v.split(':'); loai, h = ten.split('_')[:2]; ra = f'{K}{ten}_{seed}'; A = lambda a: TAN if a == 'tan' else f'{K}{a}.png'
    q = dict(description=MO[loai] + {'e': ' It keeps facing right.', 's': ' It keeps facing the viewer.', 'n': ' Seen from behind the whole time, it never turns its head, its face is never visible.'}[h], frame_count=16, first_frame_url=ai.tai_len(A(dau)), direction={'e': 'east', 's': 'south', 'n': 'north'}[h], view='low top-down', subject_description=SUB, initial_pose='upper body raised, jaws parted, tails spread' if h != 'n' else 'seen from behind, tails spread', seed=int(seed))
    if cuoi != '-': q['last_frame_url'] = ai.tai_len(A(cuoi))
    for _ in range(20):
        r = ai.mcp('animate_image_pixminimax', q); m = re.search(r'job_id"?\W+([0-9a-f-]{36})', r)
        if m: break
        if 'validation' in r: print(v, r[:300]); return
        time.sleep(10)
    os.makedirs(ra, exist_ok=True); ai.cho_xong(m.group(1), ra + '/{:02d}.png', 17); print(v, flush=True)


if __name__ == '__main__':
    with ThreadPoolExecutor(18) as ex: list(ex.map({'hinh': hinh, 'dong': dong}[sys.argv[1]], sys.argv[2:]))
