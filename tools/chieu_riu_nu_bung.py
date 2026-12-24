"""Rìu nữ chiêu 4 "Búng Rìu", dáng người hướng xuống / lên (user duyệt bản phác hướng ngang 24/12). Hướng ngang: gen_ai/ket_qua/tho/rnu9/gen.py nguoi k_lien k_lien2 k_bung e_tan.
   PIXELLAB_KHOA=2 python tools/chieu_riu_nu_bung.py [tên:hướng:seed ..]   -> gen_ai/don_moi/tho_riu_nu/kn4/<tên>/<hướng>_<seed>/00..40.png (256x256; cô: chân x=128, đất y=184 xuống / 216 lên; đối thủ: x=128, y=208)"""
import os, sys; sys.path[:0] = ['tools', 'gen_ai/ket_qua/tho/rnu2']
from chieu_riu_nu_may import dau, F, SU, SD, ai, job, ThreadPoolExecutor
_M = ' Always faces {f}, stays in the middle of the picture. Smooth motion, every pose flows into the next, no sudden jumps. The weapon is rigid and always the same size and shape. The outfit never changes. No objects, no motion trails, no slash effects, no dust, empty background.'
B = {'k_lien': (0, 'A fierce graceful axe duel on the ground, very wide low stance, long lunging steps {f}, braid and skirt whipping: from low beside her right hip she rips the axe up in a tall rising cut; lets the weight pull her into a deep forward lunge with an overhead chop down ahead {f}; draws the axe back low to her right side, twisting her whole body; steps through with a wide sideways cut at chest height; ends in a deep crouch, axe low at her side, then returns to her guard.'),
     'k_lien2': (0, 'A fierce graceful axe duel, braid and skirt whipping: she crouches very low, axe held back at her right side, dashes {f} in one long low lunge with a hooking cut close to the ground, springs up into the air with her body arched like a bow and the axe high above her head, comes down in one huge overhead chop {f}, landing in a deep wide lunge with the axe head low on the ground ahead, holds, then rises calmly to her guard.'),
     'k_bung': (0, 'She calmly plants the golden butt of the axe on the ground at her right side so the axe stands upright beside her, its wide steel blade next to her head, one hand holding the shaft. She tilts her head, lifts her free hand and flicks the steel blade once with her finger, like testing a bell. A strong wind blows her braid and skirt. She stands still, tall and proud, for a long moment, then takes the axe back into both hands and returns to her guard.'),
     'e_day': (1, 'A tough fighter in a duel: he blocks a blow with the glaive shaft held high, is shaken, swings the glaive in one wide cut ahead {f}, is hit in the chest and staggers half a step, recovers, then braces with the glaive held across his body while an overwhelming force pushes him backward, knees bent, feet sliding, coat and hair blown back, never falling; steadies himself and returns to his guard.'),
     'e_tan': (1, 'He charges {f} with his glaive raised when he suddenly freezes in shock, his whole body shudders, his strength leaves him, he sinks down onto one knee leaning heavily on the planted glaive, head low, breathing hard for a long moment, then pushes himself up again and returns to his guard.')}


def mot(v):
    t, h, s = v; dt, d = B[t]; u = ai.tai_len(dau(dt, h)); o = f'gen_ai/don_moi/tho_riu_nu/kn4/{t}/{h}_{s}'; os.makedirs(o, exist_ok=True); job('animate_image_pixminimax', dict(description=(d + _M).replace('{f}', F[h])[:1000], frame_count=40, first_frame_url=u, last_frame_url=u, direction=h, view='low top-down', subject_description=SD if dt else SU, seed=int(s)), o + '/{:02d}.png', 41)


if __name__ == '__main__':
    V = [x.split(':') for x in sys.argv[1:]] or [(t, h, s) for t in B for h in F for s in (1, 2)]
    for t, h, _s in V: dau(B[t][0], h)
    with ThreadPoolExecutor(10) as ex: list(ex.map(mot, V))
