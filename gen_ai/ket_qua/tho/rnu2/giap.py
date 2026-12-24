# mẫu giáp vàng sừng trâu cho chiêu 2 rìu nữ (user 23/12: "bộ áo giáp sừng trâu vàng, buff trâu bò, hồi phục"). PIXELLAB_KHOA=2 python .../giap.py
import re, sys, os, time; sys.path.insert(0, 'tools'); import cuoi_ngua_ai as ai, chieu_riu_nu_bai as b
from concurrent.futures import ThreadPoolExecutor
R = 'gen_ai/ket_qua/tho/rnu2/giap/'
_ = ' Keep exactly the same pose, same body size and position, same face, same long red braid, and the same big battle axe in both hands. Keep the pixel art style and black outline.'
M = {'a': 'Dress her in a majestic heavy golden plate armor: a golden war helmet with two HUGE long curved ivory buffalo horns sweeping up and outward, open face; massive golden pauldrons, breastplate, gauntlets and greaves with dark red trim.',
 'b': 'Dress her in heavy golden buffalo armor: a golden crown-helmet with two HUGE thick ribbed buffalo horns curving upward, golden buffalo-head shaped shoulder guard, layered golden scale skirt, golden greaves, and a short torn crimson cape behind.',
 'c': 'Dress her in glowing divine armor of solid polished gold with burning amber glowing seams: two GIANT golden crescent buffalo horns rising from the helmet, thick rounded shoulder plates each with a small horn, heavy gauntlets and boots, eyes glowing gold.'}


def job(tool, q, ra, n=1):
    for _i in range(12):
        t = ai.mcp(tool, q); j = re.search(r'job_id"?\W+([0-9a-f-]{36})', t)
        if j: ai.cho_xong(j.group(1), ra, n); print(ra, flush=True); return
        if 'rate limit' not in t: print(ra, t[:300]); return
        time.sleep(10)


if __name__ == '__main__':
    u = ai.tai_len(b.dau('east')); V = [('edit_image_pro_flash', k, s, 'pf') for k in M for s in (1, 2)] + [('edit_image_pixen', k, s, 'px') for k in M for s in (1, 2)]
    with ThreadPoolExecutor(12) as ex: list(ex.map(lambda v: job(v[0], dict(image_url=u, description=M[v[1]] + _, no_background=True, seed=v[2]), f'{R}{v[3]}_{v[1]}{v[2]}_' + '{}.png'), V))
