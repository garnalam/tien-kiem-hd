# phác động chiêu 2 rìu nữ (23/12): A Giữ Cổng (đỡ + phản), B Cướp Đất (bẩy đất nghiêng), C Trăm Rìu (vọng đòn). PIXELLAB_KHOA=2 python .../gen.py hinh <tên> | dong <tên>
import re, sys, os, time; sys.path.insert(0, 'tools'); import cuoi_ngua_ai as ai, chieu_riu_nu_bai as b
from concurrent.futures import ThreadPoolExecutor
R = 'gen_ai/ket_qua/tho/rnu2/'
_ = ' High quality detailed pixel art, crisp pixels, rich shading, low top-down game view, clean, luminous, no dust, no rubble, no people, transparent background.'
H = {
 'cong': ((208, 240), 'A colossal ancient bronze fortress gate, two tall doors SHUT tight, jade-green patina bronze with rows of big golden studs, two golden lion-head door knockers, heavy golden crossbar, glowing gold seams, standing alone, seen in three-quarter view so that its front faces right.' + _),
 'dat': ((256, 192), 'A gigantic thick slab of palace courtyard floor levered up out of the ground, tilted like a steep ramp: its LEFT end low, its RIGHT end lifted very high in the air. The top surface is dark teal jade stone tiles carved with golden cloud patterns, clean cut thick edge glowing gold underneath, side view.' + _),
 'quan': ((320, 160), 'A long dense battle line of about ten ancient Chinese axe warriors, ghostly translucent moonlit silver-blue spirits with gold trim armor, all facing right in profile, all raising big battle axes high above their heads in unison, shoulder to shoulder. Majestic. High quality detailed pixel art, crisp pixels, low top-down game view, no ground, transparent background.'),
 'quan5': ((248, 176), 'Exactly five ancient armored axe soldiers standing in one row side by side, whole bodies fully visible with empty margin on every side, all facing right in profile, each raising one big golden battle axe high overhead with both hands, in perfect unison. Spirit soldiers of glowing deep blue armor with bright gold trim and gold axes. Majestic, powerful. High quality detailed pixel art, crisp pixels, low top-down game view, no ground, transparent background.')}
D = {
 'd_cong': 'A fortress guardian performs a block and counter: she sinks into a very deep wide low stance and thrusts the axe out upright in front of her with both hands as a barrier; a heavy blow jolts the axe but her feet never move; a second blow jolts it, she stays rooted, eyes fierce; then she shoves the shaft forward, heaves the axe high overhead and chops straight down ahead with full body weight into a deep lunge; rises calmly to her guard.',
 'd_dat': 'A mighty warrior uses the axe as a lever: she chops the axe head low into the ground in front of her and hooks it under; crouches, then heaves the shaft with her legs and back, straining, prying something enormous upward until the axe comes free high above her head; takes one step forward and chops straight down ahead with full weight into a deep lunge; rises calmly to her guard.',
 'd_quan': 'A battle commander: she stands the axe upright and pounds the butt of the shaft on the ground once, twice, three times in a proud marching rhythm; then swings the axe up and cuts down ahead; steps in with a strong horizontal cut to the right; steps deep with a final heavy overhead chop straight ahead into a lunge; rises calmly to her guard.'}


def job(tool, q, ra, n):
    for _i in range(12):
        t = ai.mcp(tool, q); j = re.search(r'job_id"?\W+([0-9a-f-]{36})', t)
        if j: ai.cho_xong(j.group(1), ra, n); print(ra, flush=True); return
        if 'rate limit' not in t: print(ra, t[:300]); return
        time.sleep(12)


k, ten = sys.argv[1:3]
if k == 'hinh':
    (w, h), d = H[ten]
    with ThreadPoolExecutor(3) as ex: list(ex.map(lambda s: job('create_image_pixen', dict(description=d, width=w, height=h, no_background=True, seed=s), f'{R}{ten}_{s}_' + '{}.png', 1), (1, 2, 3)))
else: b.BAI[ten] = D[ten]; b.mua(ten, [1, 2], 'east')
