"""Thay áo giáp cho phôi tay không (rìu nam, chiêu 1): AI mặc bộ mới lên các dáng chính trong MỘT lần vẽ, rồi AI nối các khung ở giữa.
   python tools/thay_ao.py mac <bộ> <seed>      9 dáng (7 dáng chiêu 1 nhìn ngang + dáng đứng nhìn trước, sau) -> gen_ai/trang_bi/thay_ao/<bộ>_<seed>/
   python tools/thay_ao.py noi <bộ>_<seed> a,b,c [bản]      nối đoạn của chiêu 1 bằng dáng đã mặc áo mới
   python tools/thay_ao.py bang <bộ>_<seed> <ảnh>      so dáng cũ và mới; bangn <bộ>_<seed> <ảnh>: soi các đoạn nối"""
import os, re, sys, time; sys.path.insert(0, 'tools')
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
import cuoi_ngua_ai as ai
G = 'gen_ai/don_moi/tho_riu/dang/'; T = 'gen_ai/trang_bi/thay_ao/'; O = (12, 16, 92, 96)      # khung 80x80 cắt từ dáng 112x112: đủ chỗ cho mọi dáng, một lần vẽ được 9 dáng
DANG = [('theT', 'east'), ('nhacT', 'east'), ('vaiT', 'east'), ('keoT', 'east'), ('gioT', 'east'), ('cao2T', 'east'), ('boT', 'east'), ('theT', 'south'), ('theT', 'north')]
BO = {'son_nhac': 'Re-dress this same young warrior in a new, much heavier and grander suit of armour of an ancient Vietnamese general. Keep his pose, face, eyes, skin, dark auburn hair, ponytail, body size, hands and fists exactly as they are. '
      'The cream fur collar is gone: instead a high dark iron collar with a gold rim. Two big layered square shoulder guards made of black iron plates with bright gold rims, wider than his shoulders. Black iron lamellar chest armour with one round polished gold plate in the middle. '
      'Knee-long armoured skirt of small black iron plates with gold edges. Black iron bracers and boots with gold trim. Instead of the green cloak a long heavy burnt-orange cape with a black hem. A small gold crown at the base of the ponytail instead of the headband. '
      'Only three colours: black iron, gold, burnt orange. Clean flat pixel shading with a dark outline, same style as before. No weapon, empty fists.'}
NGUOI = {'son_nhac': 'a chibi young warrior with long dark auburn hair in a high ponytail with a small gold crown, black iron armour with gold rims, big square black iron shoulder guards, burnt orange cape, empty-handed'}


def cho_job(t): j = re.search(r'job_id"?\W+([0-9a-f-]{36})', t); return j and j.group(1)


def mac(bo, seed):
    d = f'{T}{bo}_{seed}/'; os.makedirs(d, exist_ok=True); u = []
    for t, h in DANG: p = f'{d}goc_{t}_{h}.png'; Image.open(f'{G}{t}/{h}.png').convert('RGBA').crop(O).save(p); u.append(ai.tai_len(p))
    t = ai.mcp('edit_image', dict(image_urls=u, description=BO[bo], width=80, height=80, seed=int(seed), no_background=True)); j = cho_job(t)
    if not j: raise SystemExit(t[:600])
    open(d + 'job.txt', 'w').write(j); ai.cho_xong(j, d + '_{}.png', len(DANG))
    for i, (t, h) in enumerate(DANG): os.replace(f'{d}_{i}.png', f'{d}{t}_{h}.png')
    print(d, flush=True)


def bang(b, ra, K=4):
    d = f'{T}{b}/'; W = Image.new('RGB', (len(DANG) * 80 * K // 1, 2 * 80 * K), (64, 78, 60))
    for i, (t, h) in enumerate(DANG):
        for j, p in enumerate((f'{d}goc_{t}_{h}.png', f'{d}{t}_{h}.png')): a = Image.open(p).convert('RGBA').resize((80 * K, 80 * K), 0); W.paste(a, (i * 80 * K, j * 80 * K), a)
    W.save(ra)


DOAN = [('a', 11), ('b', 11), ('c', 12), ('d', 12), ('e', 11), ('f', 11), ('d', 11), ('e', 12), ('g', 11), ('h', 11), ('i', 11), ('i', 12), ('m', 11), ('m', 12)]      # các đoạn chiêu 1 nhìn ngang đang dùng (m = đoạn h của Tứ Diện: đứng dậy)

THEM = [('Jd', 11), ('Tc', 11), ('Tp', 11)]      # đánh thường mẫu: đứng -> lấy đà (jjj2 d), bung tay ra trước (Tứ Diện c), chồm tới (Từ Thạch p)
_k = lambda crt, d: {'m': (crt.DON, 'h'), 'Jd': (crt.DONJ, 'd'), 'Tc': (crt.DON, 'c'), 'Tp': (crt.DON3, 'p')}.get(d, (crt.DON1, d))


def noi(b, chon='', lech=0):      # cùng lời tả, cùng số hạt giống với bản gốc, chỉ đổi hai dáng đầu cuối sang dáng mặc áo mới; lech: đổi hạt giống khi phải vẽ lại
    import chieu_riu_tay as crt; m = crt.m; bo = b.rsplit('_', 1)[0]; d = f'{T}{b}/'; os.makedirs(d + 'khoa', exist_ok=True); U = {}
    def khoa(t):
        if t not in U:
            p = f'{d}khoa/{t}.png'; W = Image.new('RGBA', (m.O, m.O)); W.paste(Image.open(f'{d}{t}_east.png').convert('RGBA'), (m.DX + O[0], m.DY + O[1])); W.save(p); U[t] = ai.tai_len(p)
        return U[t]
    def mot(x):
        dg, ban = x; ra = f'{d}doan/{dg}_{ban}'; k = _k(crt, dg); dau, cuoi, n, mo = m.DOAN[k]; mo = m.RIENG[(*k, 'east')]
        if os.path.exists(f'{ra}/{n:02d}.png'): return
        q = dict(description=f'{mo[ban % len(mo)]} {m.MAT["east"]} {m.SACH}'.replace('olive green ', '')[:1000], frame_count=n, first_frame_url=khoa(dau), last_frame_url=khoa(cuoi), direction='east', view='low top-down', subject_description=NGUOI[bo], initial_pose='staff fighting stance', seed=300 + 7 * ban + int(lech))
        for _ in range(20):
            t = ai.mcp('animate_image_pixminimax', q); j = cho_job(t)
            if j: break
            print(t[:200], flush=True); time.sleep(15)
        os.makedirs(ra, exist_ok=True); ai.cho_xong(j, ra + '/{:02d}.png', n + 1); print(dg, ban, flush=True)
    V = [x for x in DOAN + THEM if (f'{x[0]}{x[1]}' in chon.split(',') if chon else x in DOAN)]
    for t in {t for x in V for t in m.DOAN[_k(crt, x[0])][:2]}: khoa(t)
    with ThreadPoolExecutor(13) as ex: list(ex.map(mot, V))


def bangn(b, ra, K=2):      # mỗi hàng một đoạn, trên là bản gốc, dưới là áo mới
    d = f'{T}{b}/doan/'; H = [x for x in DOAN if os.path.exists(f'{d}{x[0]}_{x[1]}/08.png')]; W = Image.new('RGB', (18 * 100 * K, (len(H) + 1) // 2 * 200 * K), (64, 78, 60))
    for j, (g, n) in enumerate(H):
        g0 = f'gen_ai/don_moi/tho_riu/' + (f'kn2_tu_dien2/doan/h/east_{n}/' if g == 'm' else f'kn1_trong_son2/doan/{g}/east_{n}/')
        for i in range(9):
            for r, q in enumerate((g0, f'{d}{g}_{n}/')): a = Image.open(f'{q}{i:02d}.png').convert('RGBA').crop((38, 40, 138, 140)).resize((100 * K, 100 * K), 0); W.paste(a, (((j % 2) * 9 + i) * 100 * K, (j // 2 * 2 + r) * 100 * K), a)
    W.save(ra); print(W.size, H)


def lam(b, ra=None, K=3, n=14):      # xếp đủ khung chiêu 1 nhìn ngang đúng thứ tự bản gốc -> <bộ>/lan30; ra: ảnh soi
    import chieu_riu_tay as crt; d = f'{T}{b}/'; os.makedirs(d + 'lan30', exist_ok=True); L = []
    for g, p in crt.BANG1['east']: q = p.split('/'); g = 'm' if g == 'm' else q[-3]; L.append(crt._nguoi(Image.open(f'{d}doan/{g}_{q[-2].split("_")[1]}/{q[-1]}').convert('RGBA')))
    L = [L[0]] + L + [L[-1]]
    for i, a in enumerate(L): a.save(f'{d}lan30/{i:03d}.png')
    if not ra: return
    W = Image.new('RGB', (n * 84 * K, -(-len(L) // n) * 84 * K), (64, 78, 60))
    for i, a in enumerate(L): a = a.crop((42, 46, 126, 130)).resize((84 * K, 84 * K), 0); W.paste(a, (i % n * 84 * K, i // n * 84 * K), a)
    for r in range(0, W.height, 84 * K * 2): W.crop((0, r, W.width, min(W.height, r + 84 * K * 2))).save(f'{ra}_{r // (84 * K * 2)}.png')
    print(len(L), W.size)


if __name__ == '__main__': globals()[sys.argv[1]](*sys.argv[2:])
