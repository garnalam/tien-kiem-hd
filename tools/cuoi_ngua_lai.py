"""Lam lai cuoi ngua theo hinh moi (14/12): 12 nhan vat doi vu khi/mat + 8 nhan vat Kim/Moc ve lai.
   python tools/cuoi_ngua_lai.py <ten> [buoc]     buoc: ngoi | ghep | ai | game | het (mac dinh het)
   1 ngoi : nhap 3 huong hinh hien tai (0.25/huong) -> create_character_state "Cuoi ngua" (15 luot)
            -> gen_ai/cuoi_ngua/ngoi/<ten>/{south,east,north}.png (phong theo co trong game, chan dat dung cho ban cu)
   2 ghep : ngoi + ngua -> gen_ai/cuoi_ngua/ghep/<ten>_<huong>.png
   3 ai   : tools/cuoi_ngua_ai.py ve dung/phi 3 huong tren ban KHONG vu khi (9 luot), roi gan vu khi co dinh theo nhip nhun
            (vu khi = anh ngoi co vu khi - anh ngoi khong vu khi, state thu 2 15 luot)
   4 game : tools/cuoi_ngua_game.py -> nhan_vat/<ten>_cuoi_ngua.png
   Ban cu cat vao gen_ai/cuoi_ngua/cu_1412/{ngoi,ghep,ai}/<ten>."""
import json, os, re, shutil, subprocess, sys, zipfile
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from PIL import Image, ImageOps

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cuoi_ngua as c
import cuoi_ngua_ai as a
import nhan_vat_pixellab as n
from vu_khi_7 import cho

G = a.G; CN = G + '/gen_ai/cuoi_ngua/'; CU = CN + 'cu_1412/'
NGUA = CN + 'thu/450302de/Idle/rotations'
VE_LAI = ['kim_giao', 'kim_kiem', 'moc_cung', 'moc_gay', 'kim_giao_nu', 'kim_kiem_nam', 'moc_cung_nu', 'moc_gay_nam']
VK = {'kim_kiem': 'long slender sword with a white jade hilt and long tassel', 'kim_kiem_nam': 'big broad zhanmadao sword with a gold-trimmed blade',
      'kim_giao': 'red-tasseled spear with a big leaf-shaped blade', 'kim_giao_nu': 'slender silver spear with a white tassel',
      'moc_cung': 'big curved horn bow', 'moc_cung_nu': 'wooden bow wrapped in vines with leaves and flowers',
      'moc_gay': 'bamboo staff with jade rings', 'moc_gay_nam': 'gnarled wooden staff wrapped in vines',
      'thuy_truong': 'dragon-head staff holding a pearl', 'thuy_truong_nu': 'crescent-moon staff with a crystal water drop',
      'thuy_quat': 'round silk fan painted with waves', 'thuy_quat_nam': 'iron war fan',
      'hoa_dai_dao': 'huge guandao with a big dragon-engraved blade', 'hoa_dai_dao_nu': 'big serrated flame-shaped broad blade',
      'hoa_tieu4': 'four-bladed golden crescent throwing star', 'hoa_tieu4_nam': 'four-bladed black iron throwing star with red edges',
      'tho_riu': 'huge single-bladed bronze and stone axe', 'tho_riu_nu': 'golden double-bladed axe',
      'tho_dan_nam': 'dark wooden guzheng zither with a bronze dragon carving', 'tho_dan_nu': 'red wooden guzheng zither with golden flowers'}
NGOI = ('riding pose as if mounted on a horse (no horse drawn): sitting astride, legs spread apart and bent at the knees with feet down '
        'in stirrups, both hands held forward at waist height holding reins, upright torso, the {} stays carried exactly where it is '
        'on the body and stays fully visible; keep the face, hair, outfit, colors and weapon exactly the same')
HUONG = ['south', 'east', 'north']


def hinh_hien_tai(ten):
    """3 huong (south/west/north) dung nhu trong game (ve lai Kim/Moc: chot)."""
    p = f'{G}/gen_ai/ve_lai/{ten}/chot'
    if not os.path.isdir(p):
        p = f"{G}/{n.BO[ten]['dl']}/Vu_khi_moi/rotations"
    if os.path.isdir(p):
        return {h: Image.open(f'{p}/{h}.png').convert('RGBA') for h in ('south', 'west', 'north')}
    D = Image.open(f'{G}/nhan_vat/{ten}_di_chuyen.png').convert('RGBA'); O = D.width // 16
    return {h: D.crop((0, r * O, O, (r + 1) * O)) for h, r in (('north', 0), ('south', 1), ('west', 2))}


def cat_cu(ten):
    for loai, p in (('ngoi', f'{CN}ngoi/{ten}'), ('ai', f'{CN}ai/{ten}')):
        if os.path.isdir(p) and not os.path.isdir(f'{CU}{loai}/{ten}'):
            os.makedirs(f'{CU}{loai}', exist_ok=True); shutil.copytree(p, f'{CU}{loai}/{ten}')
    for h in HUONG:
        p = f'{CN}ghep/{ten}_{h}.png'
        if os.path.exists(p) and not os.path.exists(f'{CU}ghep/{ten}_{h}.png'):
            os.makedirs(f'{CU}ghep', exist_ok=True); shutil.copy(p, f'{CU}ghep/')


KVK = ('remove the weapon from the back completely so nothing is carried on the back; keep the riding pose, face, hair, outfit, '
       'colors and size exactly the same')


def tao_state(goc, mo_ta, ten_st, file):
    if not os.path.exists(file):
        t = a.mcp('create_character_state', dict(character_id=goc, edit_description=mo_ta, state_name=ten_st))
        i = re.search(r'[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}', t)
        if not i or 'error' in t.lower()[:80]: raise RuntimeError(t[:300])
        open(file, 'w').write(i.group(0))
    sid = open(file).read().strip(); cho(sid); return sid


def tai_state(sid, ra):
    """Tai ZIP (ca nhom), tra ve thu muc rotations cua dung state sid."""
    ra = f'{ra}/st_{sid[:8]}'; os.makedirs(ra, exist_ok=True)
    subprocess.run(['curl', '-s', '-L', '-m', '300', '-H', f'Authorization: Bearer {a.TOK}',
                    f'https://api.pixellab.ai/mcp/characters/{sid}/download', '-o', ra + '/dl.zip'], check=True)
    shutil.rmtree(ra + '/dl', ignore_errors=True); zipfile.ZipFile(ra + '/dl.zip').extractall(ra + '/dl')
    m = json.load(open(ra + '/dl/metadata.json'))
    return f"{ra}/dl/{ {s['character']['id']: s['folder'] for s in m['states']}[sid]}/rotations"


def khop(co, kh, tam=4):
    """Dich anh khong vu khi cho than trung anh co vu khi (PixelLab co the lech 1-2 diem)."""
    A, B = np.array(co).astype(int), np.array(kh).astype(int); tot = None
    for dy in range(-tam, tam + 1):
        for dx in range(-tam, tam + 1):
            Bs = np.roll(np.roll(B, dy, 0), dx, 1)
            d = ((np.abs(A - Bs).sum(2) > 30) & (Bs[..., 3] > 0)).sum()
            if tot is None or d < tot[0]: tot = (d, dx, dy)
    o = Image.new('RGBA', kh.size); o.paste(kh, (tot[1], tot[2]), kh); return o


def ngoi(ten):
    ra = f'{CN}moi/{ten}'; os.makedirs(ra, exist_ok=True)
    if not os.path.exists(ra + '/goc_id.txt'):
        H = hinh_hien_tai(ten); H['east'] = ImageOps.mirror(H['west'])
        u = {}
        for h, im in H.items():
            im.save(f'{ra}/vao_{h}.png'); u[h] = a.tai_len(f'{ra}/vao_{h}.png')
        t = a.mcp('create_character', dict(mode='v3', name=f'{ten} cuoi ngua', description=f'chibi xianxia hero carrying a {VK[ten]}',
                                            reference_image_url=u['south'], direction_images={h: u[h] for h in ('east', 'west', 'north')}))
        i = re.search(r'[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}', t)
        if not i: raise RuntimeError(f'nhap loi: {t[:300]}')
        goc = i.group(0); cho(goc); open(ra + '/goc_id.txt', 'w').write(goc); print(ten, 'da nhap', goc, flush=True)
    goc = open(ra + '/goc_id.txt').read().strip()
    sid = tao_state(goc, NGOI.format(VK[ten]), 'Cuoi ngua', ra + '/state_id.txt')
    kid = tao_state(sid, KVK, 'Cuoi ngua khong vu khi', ra + '/kvk_id.txt')
    rc = tai_state(sid, ra); rk = tai_state(kid, ra)
    co_ = 1.0 if ten in VE_LAI else c.CO_NGUOI.get(ten, 1.0)
    k = co_ / c.CO_NGUOI.get(c.MAU, 1.0)
    for d in ('ngoi', 'ngoi_kvk'): os.makedirs(f'{CN}{d}/{ten}', exist_ok=True)
    for h in HUONG:
        moi = Image.open(f'{rc}/{h}.png').convert('RGBA'); kh = khop(moi, Image.open(f'{rk}/{h}.png').convert('RGBA'))
        if abs(k - 1) > .01:
            w = round(moi.width * k); moi = moi.resize((w, w), Image.NEAREST); kh = kh.resize((w, w), Image.NEAREST)
        cu = Image.open(f'{CU}ngoi/{ten}/{h}.png').convert('RGBA')        # dat chan va than dung cho ban cu (da duyet)
        bc, bm = cu.getbbox(), moi.getbbox()
        dx = round(c.giua(cu) - c.giua(kh)); dy = bc[3] - bm[3]
        for anh, d in ((moi, 'ngoi'), (kh, 'ngoi_kvk')):
            o = Image.new('RGBA', cu.size); o.paste(anh, (dx, dy), anh); o.save(f'{CN}{d}/{ten}/{h}.png')
        mat = int((np.array(moi)[..., 3] > 0).sum() - (np.array(Image.open(f'{CN}ngoi/{ten}/{h}.png'))[..., 3] > 0).sum())
        print(ten, h, 'ngoi: cao', bm[3] - bm[1], 'vs cu', bc[3] - bc[1], 'diem anh bi cat', mat, flush=True)
    lat(ten)
    d = json.load(open(CN + 'nhan_vat.json', encoding='utf8'))
    d[ten] = {'goc': goc, 'ngoi': sid, 'kvk': kid}
    json.dump(d, open(CN + 'nhan_vat.json', 'w', encoding='utf8'), indent=1)


def lech(im):
    A = np.array(im)[..., 3] > 0; ys, xs = np.nonzero(A); return float(xs.mean()) - c.giua(im)


def lat(ten):
    """Vu khi deo lung: nhin sau phai nam ben kia so voi nhin truoc (nhu --lat khi di bo). Cung ben thi lat anh north (ca 2 ban)."""
    p = f'{CN}ngoi/{ten}/north.png'; s, nb = lech(Image.open(f'{CN}ngoi/{ten}/south.png')), lech(Image.open(p))
    if s * nb > 0 and abs(s) > 1.5 and abs(nb) > 1.5:
        kp = f'{CN}ngoi_kvk/{ten}/north.png'; kh = Image.open(kp); dx = round(c.giua(kh) - c.giua(ImageOps.mirror(kh)))
        for q in (p, kp):
            im = ImageOps.mirror(Image.open(q)); o = Image.new('RGBA', im.size); o.paste(im, (dx, 0), im); o.save(q)
        print(ten, 'north: lat vu khi sang ben kia', flush=True)


def ghep_hai(ngua, co, kh, h):
    """Ghep ca ban co vu khi va khong vu khi o dung cung mot cho (tinh theo than ban khong vu khi)."""
    (dx, dy), phu = c.CHO[h]
    if h in ('south', 'north'):
        dx = round(c.giua(ngua, .3, .7) - c.giua(kh))
    ra = []
    for nguoi in (co, kh, None):
        o = Image.new('RGBA', (c.O, c.OH)); ox, oy = (c.O - 128) // 2, c.OH - 10 - 118
        if nguoi is None:                       # mat na nguoi cuoi (khong bi dau ngua che): de do nhun
            o.alpha_composite(kh, (ox + dx + (128 - 112) // 2 - 8, oy + dy))
            if phu:
                m = Image.new('RGBA', ngua.size); m.alpha_composite(ngua.crop(phu), (phu[0], phu[1]))
                o2 = Image.new('RGBA', o.size); o2.alpha_composite(m, (ox, oy)); A = np.array(o); A[np.array(o2)[..., 3] > 0] = 0; o = Image.fromarray(A)
            ra.append(o); continue
        o.alpha_composite(ngua, (ox, oy)); o.alpha_composite(nguoi, (ox + dx + (128 - 112) // 2 - 8, oy + dy))
        if phu:
            o.alpha_composite(ngua.crop(phu), (ox + phu[0], oy + phu[1]))
        ra.append(o)
    return ra


def ghep(ten):
    for d in ('ghep_kvk', 'ghep_nguoi'): os.makedirs(CN + d, exist_ok=True)
    for h in HUONG:
        co, kh, ng = ghep_hai(Image.open(f'{NGUA}/{h}.png').convert('RGBA'), Image.open(f'{CN}ngoi/{ten}/{h}.png').convert('RGBA'),
                              Image.open(f'{CN}ngoi_kvk/{ten}/{h}.png').convert('RGBA'), h)
        co.save(f'{CN}ghep/{ten}_{h}.png'); kh.save(f'{CN}ghep_kvk/{ten}_{h}.png'); ng.save(f'{CN}ghep_nguoi/{ten}_{h}.png')


def ai(ten, lai=None):
    """AI ve nguoi cuoi KHONG vu khi (ai_kvk), roi gan vu khi co dinh (gan). lai = [(kieu, huong)] chi ve lai phan do."""
    import glob
    a.VU_KHI[0] = ''; a.VAO = CN + 'ghep_kvk/'; a.RA = CN + 'ai_kvk/'
    if lai is None:
        shutil.rmtree(f'{CN}ai_kvk/{ten}', ignore_errors=True); viec = HUONG
    else:
        for k, h in lai:
            for f in glob.glob(f'{CN}ai_kvk/{ten}/{k}_{h}_*.png'): os.remove(f)
        viec = sorted({h for _, h in lai})
    with ThreadPoolExecutor(3) as ex:
        list(ex.map(lambda h: a.mot_huong(ten, h), viec))
    gan(ten)


def do_nhun(khung, kh, nguoi, giu, tam=26, truoc=(0, 0)):
    """Do dich (dx, dy) cua dau-vai nguoi cuoi so voi anh tinh (chi tinh diem cua nguoi, bo vu khi, bo dau ngua)."""
    from scipy import ndimage
    m = nguoi[..., 3] > 0; ys = np.nonzero(m.any(1))[0]
    vung = m & ~ndimage.binary_dilation(giu, iterations=2); vung[ys[0] + int((ys[-1] - ys[0]) * .6):] = False
    ys, xs = np.nonzero(vung); H, W = khung.shape[:2]; tot, kq = None, (0, 0)
    for dy in range(-tam, tam + 1):
        for dx in range(-tam, tam + 1):
            y2, x2 = ys + dy, xs + dx; ok = (y2 >= 0) & (y2 < H) & (x2 >= 0) & (x2 < W)
            a_, b_ = kh[ys[ok], xs[ok]], khung[y2[ok], x2[ok]]
            s_ = (np.abs(a_[:, :3] - b_[:, :3]).sum(1) * (b_[:, 3] > 0) + 400 * (b_[:, 3] == 0)).mean() + 2 * (abs(dx - truoc[0]) + abs(dy - truoc[1]))
            if tot is None or s_ < tot: tot, kq = s_, (dx, dy)
    return kq


def gan(ten):
    """Gan vu khi (= anh co vu khi tru anh khong vu khi) vao moi khung, dich theo nhip nhun cua nguoi cuoi."""
    import vu_khi_lung as v
    os.makedirs(f'{CN}ai/{ten}', exist_ok=True)
    for h in HUONG:
        co, kh = v.mo(f'{CN}ghep/{ten}_{h}.png'), v.mo(f'{CN}ghep_kvk/{ten}_{h}.png'); ng = v.mo(f'{CN}ghep_nguoi/{ten}_{h}.png')
        vk, giu, truoc = v.tach_vu_khi(co, kh, h)
        truoc = giu.copy()                      # cuoi ngua: phan vu khi thay duoc o anh tinh deu ve de len
        for kieu in ('dung', 'phi0', 'phi'):
            dd = []
            for i in range(9):
                f = f'{CN}ai_kvk/{ten}/{kieu}_{h}_{i}.png'
                if not os.path.exists(f): continue
                k = v.mo(f); dx, dy = do_nhun(k, kh, ng, giu, truoc=dd[-1] if dd else (0, 0)); dd.append((dx, dy))
                luu(Image.fromarray(v.gan(k, vk, truoc, dx, dy).astype(np.uint8)), f'{CN}ai/{ten}/{kieu}_{h}_{i}.png')
            print(ten, kieu, h, 'nhun:', dd, flush=True)


def luu(im, p):
    """Ghi anh, thu lai neu Windows bao loi ghi tam thoi (Errno 22)."""
    import time
    for lan in range(8):
        try:
            im.save(p); return
        except OSError:
            time.sleep(1 + lan)
    im.save(p)


def game(ten):
    import cuoi_ngua_game as g
    for lan in range(5):
        try:
            g.lam(ten); return
        except OSError as e:
            print('ghi loi, thu lai', e, flush=True); import time; time.sleep(3)
    g.lam(ten)


if __name__ == '__main__':
    ten = sys.argv[1]; b = sys.argv[2] if len(sys.argv) > 2 else 'het'
    cat_cu(ten)
    if b == 'lai':          # python tools/cuoi_ngua_lai.py <ten> lai phi0:north phi:north ...
        ai(ten, [tuple(x.split(':')) for x in sys.argv[3:]]); game(ten); sys.exit()
    for ten_b, f in (('ngoi', ngoi), ('ghep', ghep), ('ai', ai), ('gan', gan), ('game', game)):
        if b in (ten_b, 'het') and not (b == 'het' and ten_b == 'gan'):
            f(ten); print(ten, ten_b, 'xong', flush=True)
