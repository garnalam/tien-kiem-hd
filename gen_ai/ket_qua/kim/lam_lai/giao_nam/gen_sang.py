# Giáo nam: tách hiệu ứng của các cảnh phác đã chọn ra nền đen, rồi cho chuyển động. PIXELLAB_KHOA=2 python .../gen_sang.py tach [tên,..] | dong [tên,..]
import sys, os; sys.path[:0] = ['tools', 'gen_ai/ket_qua/tho/rnu2']
import cuoi_ngua_ai as ai
from concurrent.futures import ThreadPoolExecutor
def job(tool, q, ra, n=1):      # như giap.job nhưng chờ khi đủ 20 lượt chạy cùng lúc; đã có ảnh thì bỏ qua
    import re, time
    if os.path.exists(ra.format(0)): return
    for _i in range(60):
        t = ai.mcp(tool, q); j = re.search(r'job_id"?\W+([0-9a-f-]{36})', t)
        if j: ai.cho_xong(j.group(1), ra, n); print(ra, flush=True); return
        if 'rate limit' not in t and 'concurrent' not in t: print(ra, t[:300], flush=True); return
        time.sleep(12)
R = 'gen_ai/ket_qua/kim/lam_lai/giao_nam/'; os.makedirs(R + 'vet', exist_ok=True)
BO = ' Erase the courtyard, the pavement, the buildings, ALL people, their shadows and every weapon carried by people completely. The whole background becomes flat pure black #000000. Same position, same size, same colours, complete where people covered it. Crisp detailed pixel art.'
T = {'mui': ('a2_4_0', 'Keep only the ONE long slender horizontal spearhead of light pointing right with its cone of torn white wind streaks at the base, complete and symmetrical, a clean sharp point at the right.'),
     'may': ('a3_8_0', 'Keep only the ONE huge upright round ring of thick curly white and pale blue-grey cloud with burning golden inner rim, a complete closed ring, empty black in the middle. No line of light, no splinters.'),
     'thuong': ('b2_2_0', 'Keep only ONE single horizontal spear in the middle of the picture, twice as long as in the picture: big silver leaf-shaped blade at the right end, RED TASSEL under the blade, straight golden shaft going left, butt cap at the left end, clear dark outline. Remove all the other spears and all light.'),
     'thuongd': ('b1_2_0', 'Keep only ONE single upright spear in the middle of the picture: big silver leaf-shaped blade at the top, red tassel under it, straight golden shaft down to the ground, clear dark outline. Remove all the other spears, the ring and all light.'),
     'vongd': ('b1_2_0', 'Keep only the flat golden ring of light that lies on the ground, seen in perspective as a wide ellipse, complete and closed, detailed glowing engraved line pattern, empty black in the middle. No spears.'),
     'tua': ('c2_2_0', 'Keep only the ONE huge scarlet whirl made of hundreds of long fine crimson threads, complete and round, dark empty centre. No star, no white flash.'),
     'nodo': ('c3_1_0', 'Keep only the big round sunburst of crimson silk threads with a white-hot silver centre and the loose curling red ribbons around it, complete and round, moved to the middle of the picture.'),
     'day': ('c3_1_0', 'Keep only the slender silver-white piercing beam with two crimson ribbons twisting around it like a rope, laid exactly horizontal in the middle of the picture, long, from the left to a sharp point at the right. No sunburst.'),
     'set': ('d2_2_0', 'Keep only the ONE huge forked lightning bolt coming down from the top edge to the lower middle with its side branches, white-hot core, golden edges, ice-blue glow, complete where the man covered it. No ring on the ground.'),
     'cot': ('d3_2_0', 'Keep only the ONE colossal vertical pillar of lightning, white-hot core, golden edges and ice-blue glow, thin forks winding around it, from the top edge to the ground, in the middle of the picture. No branches on the ground.'),
     'mang': ('d3_1_0', 'Keep only the big flat web of branching golden and ice-blue lightning veins that spreads over the ground in all directions from one white-hot point in the middle, seen in perspective as a wide ellipse, complete at every side. No vertical pillar.'),
     'duoc': ('e1_1_0', 'Keep only ONE single torch in the middle of the picture, four times bigger: a short dark wooden handle with a bronze cup and one tall golden-orange flame, clear dark outline. No dragon, nothing else.'),
     'rong': ('e2_2_0', 'Stretch the golden dragon out: ONE long East Asian golden dragon in strict side view, its body perfectly STRAIGHT and horizontal like a ruler across the whole width of the picture, head with antlers, whiskers and open mouth at the right end looking right, thin tail tip at the left end, solid polished gold scales, pale belly, orange torch flames burning along its whole back as a mane, two pairs of short clawed legs, clear dark outline.'),
     'dau': ('e3_1_0', 'Keep only the colossal golden dragon head with antlers, whiskers, open jaws, white-hot eyes, mane of orange flames and the thick scaled neck that leaves the picture at the left edge, complete where the man covered it. No burst of light, no sparks.')}
_D = ' On a flat pure black background. Smooth even motion, no smoke, no dust, no people. The picture never moves or zooms.'
A = {'mui_ra': ('den', 'mui', 'A long spearhead of white-gold light shoots out from the left to the right in one straight horizontal thrust, wind streaks tearing off its base.' + _D),
     'mui_tan': ('mui', 'den', 'The long spearhead of light keeps piercing to the right, gets thinner and thinner, breaks into long straight golden and white streaks flying right and vanishes into pure black.' + _D),
     'may_bung': ('den', 'may', 'A small white flash in the centre, then a ring of thick curly cloud bursts open outward like the shock ring of something piercing the sky, its inner rim burning gold, growing to a huge upright ring.' + _D),
     'may_tan': ('may', 'den', 'The huge upright cloud ring keeps expanding, its cloud curls spin outward, the golden rim cools, the cloud tears into thin wisps and vanishes into pure black.' + _D),
     'vongd_lan': ('den', 'vongd', 'A flat ellipse ring of golden light spreads out quickly on the ground from one point in the middle until it is wide.' + _D),
     'tua_mo': ('den', 'tua', 'Long fine crimson threads whirl out from the centre and open into one huge spinning scarlet vortex, rotating clockwise.' + _D),
     'tua_xoay': ('tua', 'tua', 'The huge scarlet vortex of fine crimson threads keeps spinning clockwise at an even speed around its dark centre.' + _D),
     'tua_tan': ('tua', 'den', 'The scarlet vortex spins faster, its crimson threads are flung outward to all sides, get thin and vanish into pure black.' + _D),
     'nodo_no': ('nodo', 'den', 'Explosion: the crimson silk threads shoot outward from the white-hot centre in all directions, the loose red ribbons fly away curling, everything gets thin and vanishes into pure black.' + _D),
     'set_danh': ('den', 'set', 'A huge forked lightning bolt strikes down from the top edge to the lower middle in an instant, side branches spreading, golden edges and ice-blue glow.' + _D),
     'set_tan': ('set', 'den', 'The huge lightning bolt gets thinner and thinner, breaks into short golden and ice-blue arcs that crackle and vanish into pure black.' + _D),
     'cot_no': ('set', 'cot', 'The lightning bolt hits the ground and swells into a thick pillar of lightning, golden and ice-blue veins race outward over the ground in all directions.' + _D),
     'cot_song': ('cot', 'cot', 'The thick pillar of lightning flows downward with steady power, golden and ice-blue veins crawl over the ground like living roots.' + _D),
     'cot_tan': ('cot', 'den', 'The pillar of lightning gets thinner and vanishes upward, the golden and ice-blue veins on the ground race outward, break into small arcs and vanish into pure black.' + _D),
     'duoc_chay': ('duoc', 'duoc', 'The flame of the torch burns and flickers softly in the wind, the wooden handle never moves.' + _D),
     'rong_chay': ('rong', 'rong', 'The golden dragon stays perfectly straight and in the same place; only the orange flames along its back wave in the wind and its whiskers sway, light glides over its golden scales.' + _D),
     'dau_gam': ('dau', 'dau', 'The colossal golden dragon head rushes forward: its mane of flames and whiskers stream back to the left, jaws open a little wider and roar; the head stays in the same place.' + _D),
     'dau_tan': ('dau', 'den', 'The golden dragon head bursts forward to the right and breaks up into hundreds of golden scales, sparks and orange torch flames that fly to the right, thin out and vanish into pure black.' + _D)}
if __name__ == '__main__':
    ten = sys.argv[2].split(',') if len(sys.argv) > 2 else None; ss = [int(v) for v in sys.argv[3].split(',')] if len(sys.argv) > 3 else (1, 2)
    if sys.argv[1] == 'tach':
        with ThreadPoolExecutor(16) as ex: list(ex.map(lambda v: job('edit_image_pro_flash', dict(image_url=ai.tai_len(f'{R}{T[v[0]][0]}.png'), description=T[v[0]][1] + BO, no_background=False, seed=v[1]), f'{R}vet/t_{v[0]}_{v[1]}_' + '{}.png'), [(k, s) for k in ten or T for s in ss]))
    if sys.argv[1] == 'dong':
        from PIL import Image; Image.new('RGB', (256, 172)).save(R + 'vet/k_den.png'); U = {n: ai.tai_len(f'{R}vet/k_{n}.png') for n in {v for t in ten or A for v in A[t][:2]} if os.path.exists(f'{R}vet/k_{n}.png')}      # k_<tên>.png = bản đã chọn
        def mot(v): a, b, m = A[v[0]]; d = f'{R}vet/d_{v[0]}_{v[1]}'; os.makedirs(d, exist_ok=True); job('animate_image_pixminimax', dict(description=m, frame_count=20, first_frame_url=U[a], last_frame_url=U[b], direction='east', view='side', subject_description='light effect on black background', seed=v[1]), d + '/{:02d}.png', 21)
        with ThreadPoolExecutor(16) as ex: list(ex.map(mot, [(k, s) for k in ten or A for s in ss]))
