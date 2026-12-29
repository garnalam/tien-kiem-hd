# Kiếm nữ: tách hiệu ứng của các cảnh phác đã chọn ra nền đen, rồi cho chuyển động. PIXELLAB_KHOA=2 python .../gen_sang.py tach [tên,..] | dong [tên,..]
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
R = 'gen_ai/ket_qua/kim/lam_lai/kiem_nu/'; os.makedirs(R + 'vet', exist_ok=True)
BO = ' Erase the courtyard, the pavement, the buildings, ALL people, their shadows and every weapon carried by people completely. The whole background becomes flat pure black #000000. Same position, same size, same colours, complete where people covered it. Crisp detailed pixel art.'
T = {'en': ('a3_4_0', 'Keep only the ONE giant swallow with deep indigo body, forked tail and long open wings made of white-gold sword slashes with violet glow, complete.'),
     'vong': ('f1_2_0', 'Keep only the ONE large upright ornate engraved GOLD RING seen at an angle, a complete closed hoop, engraved outer band at the left, pale silver inner band at the right, white-hot edge; the middle of the ring is empty black. No arcs, no trails, no second ring.'),
     'luoi': ('k2_2_0', 'Keep only the ONE biggest standing crescent blade of light at the right: tall, upright, complete from the top point to the bottom point, white-hot outer edge, champagne gold and violet, fine engraving. No other crescents, no sparks.'),
     'dai': ('k3_2_0', 'Keep only the ONE colossal diagonal crescent slash of layered white, champagne gold and deep violet razor edges, complete.'),
     'lua1': ('d2_6_0', 'Keep only the long winding golden silk ribbon with deep violet back side that spirals in three wide loops around an empty middle, complete.'),
     'lua2': ('d3_4_0', 'Keep only the great fan of wide billowing golden silk banners with deep violet back side, all starting from the lower left and spreading to the upper right, complete.'),
     'nu': ('e1_4_0', 'Keep only the tall closed bud made of many upright silver swords curving together at the top, with the golden lotus outline of light on the ground, complete and symmetrical, empty inside.'),
     'sen': ('e2_1_0', 'Keep only the open lotus made of large silver sword blades spreading outwards like petals, complete and symmetrical. NO thin line, NO ring, NO light string around it.'),
     'no': ('e3_2_0', 'Keep only the great burst: bright vertical column, fan of white and violet light petals, many flying silver swords in all directions and the light ring on the ground, complete and symmetrical.')}
_D = ' On a flat pure black background. Smooth even motion, no smoke, no dust, no people. The picture never moves or zooms.'
A = {'en_mo': ('den2', 'en', 'A thin crossing pair of white slashes appears, unfolds into the wings of a giant indigo swallow that spreads its wings wide with full power.' + _D),
     'en_bay': ('en', 'den2', 'The giant swallow of light beats its wings down once and soars up to the upper right, its wings break into long slim white and violet light feathers that fly outward, thin out and vanish into pure black.' + _D),
     'vong_ve': ('den', 'vong', 'A white-hot point of light draws a large upright hoop in one quick turn around, the drawn line cools and becomes a solid engraved golden ring, complete at the end.' + _D),
     'vong_vo': ('vong', 'den', 'The golden ring flashes white-hot, bursts outward into large curved golden arcs and slivers that spin and fly outward in all directions, grow thin and vanish into pure black.' + _D),
     'luoi_song': ('luoi', 'luoi', 'The standing crescent of light hangs still; only light runs along its engraved lines from bottom to top and its edge shimmers softly.' + _D),
     'dai_tan': ('dai', 'den', 'The colossal crescent slash flashes, its layered razor edges slide apart along their own curve towards the upper right, become thin long curved light threads and vanish into pure black.' + _D),
     'lua1_xoay': ('lua1', 'lua1', 'The long golden silk ribbon with violet back flows continuously along its own spiral path around the empty middle, folds travel along the cloth.' + _D),
     'lua1_vao': ('den', 'lua1', 'A long golden silk ribbon with violet back flies in from the left and winds itself quickly round and round upward in three wide loops around the empty middle.' + _D),
     'lua2_bung': ('lua2', 'den', 'The great fan of golden silk banners snaps outward to the upper right, the wide cloths wave strongly, split into narrow flying ribbons, fly away to the upper right and vanish into pure black.' + _D),
     'nu_moc': ('den', 'nu', 'Many silver swords shoot up out of the ground one after another in a circle and curve together into a tall closed bud, a golden lotus outline lights up on the ground.' + _D),
     'nu_no': ('nu', 'sen', 'The closed bud of silver swords opens like a lotus: the swords lean outwards slowly and evenly until they form a wide open flower.' + _D),
     'no_tan': ('no', 'den', 'Explosion: the column and the light petals burst at full power, silver swords fly far outward in all directions, everything thins out and vanishes into pure black.' + _D)}
if __name__ == '__main__':
    ten = sys.argv[2].split(',') if len(sys.argv) > 2 else None; ss = [int(v) for v in sys.argv[3].split(',')] if len(sys.argv) > 3 else (1, 2)
    if sys.argv[1] == 'tach':
        with ThreadPoolExecutor(16) as ex: list(ex.map(lambda v: job('edit_image_pro_flash', dict(image_url=ai.tai_len(f'{R}{T[v[0]][0]}.png'), description=T[v[0]][1] + BO, no_background=False, seed=v[1]), f'{R}vet/t_{v[0]}_{v[1]}_' + '{}.png'), [(k, s) for k in ten or T for s in ss]))
    if sys.argv[1] == 'dong':
        from PIL import Image; Image.new('RGB', (256, 172)).save(R + 'vet/k_den.png'); U = {n: ai.tai_len(f'{R}vet/k_{n}.png') for n in {v for t in ten or A for v in A[t][:2]}}      # k_<tên>.png = bản đã chọn
        def mot(v): a, b, m = A[v[0]]; d = f'{R}vet/d_{v[0]}_{v[1]}'; os.makedirs(d, exist_ok=True); job('animate_image_pixminimax', dict(description=m, frame_count=20, first_frame_url=U[a], last_frame_url=U[b], direction='east', view='side', subject_description='light effect on black background', seed=v[1]), d + '/{:02d}.png', 21)
        with ThreadPoolExecutor(16) as ex: list(ex.map(mot, [(k, s) for k in ten or A for s in ss]))
