"""Đòn đánh thường (J, JJ, JJJ + hất, đâm) hướng chéo xuống / chéo lên.
   py -X utf8 tools/don_cheo.py <nv> nhap | gen j1,j2,j3 [south-west,north-west] ["lời thêm"] | tai | xem | game
   Hình gốc: thế CẦM vũ khí 8 hướng gen_ai/don_moi/<nv>/st_<cam_id>/dl/Cam*/rotations. Khung ra ở gen_ai/don_moi/<nv>/cheo/."""
import glob, json, os, re, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import di_cheo as dc          # đặt sẵn khóa tài khoản phụ
import don_gen as dg
a, d8, UUID = dc.a, dc.d8, dc.UUID
G = dc.G + '/gen_ai/don_moi/'
HUONG = ['south-west', 'north-west']
NHIN = {'south-west': 'Three-quarter front view: body, face and attack all point diagonally toward the LOWER LEFT corner of the picture, toward the viewer and to the left.',
        'north-west': 'Three-quarter back view, seen from behind, face hidden: body and attack all point diagonally toward the UPPER LEFT corner of the picture, away from the viewer and to the left.'}
CHUNG = ('The {vk} is one rigid straight object, same length in every frame, gripped in both hands. He stays in place, same body size, view angle never changes. '
         'Crisp solid spear in every frame: no trail, no arc, no blur, no glow, no sparks, no dust.')
DON = {'kim_giao': {
  'j1': (12, 'One fast straight spear thrust: from the ready stance he pulls the spear back, then steps into a deep lunge with the front knee bent and stabs the spearhead straight out {toi} at full arm length, holds the stab, then draws back to the ready stance.'),
  'j2': (12, 'Wide horizontal spear sweep: he winds the spear back to one side, then swings the whole spear in one wide flat arc at waist height across the front {toi} to the other side, hips and cape turning with it, then returns to the ready stance.'),
  'j3': (16, 'Leaping spear slam: he crouches, leaps up raising the spear high overhead with both hands, comes down and slams the spearhead onto the ground {toi} in a low crouch, holds the impact pose, then rises back to the ready stance.')}}
TOI = {'south-west': 'toward the lower left', 'north-west': 'toward the upper left'}


TU = {'hoa_tieu4': 'Cam_tieu_to', 'moc_cung': 'Giuong_cung', 'moc_cung_nu': 'Giuong_cung'}     # phi tieu to; cung thu bat dau tu the giuong cung


def o(nv): return dl.CU[nv][1] if nv in dl.CU else 160


def loi(nv, don, h, them=''):
    if nv in DON: return DON[nv][don][0], f'{NHIN[h]} {DON[nv][don][1].format(toi=TOI[h])} {them} {CHUNG.format(vk=dg.VK[nv])}'
    ho, _, vk = dl.CU[nv]; n, mo = dl.MO[nv][don]
    if them.startswith('!'): them = them[1:]; vk = vk.replace(dl.KHONG, '')      # '!': không nhắc gì tới vệt (nhắc 'không vệt' nhiều khi lại ra vệt)
    nh = NHIN[h].split(':')
    t = f'{nh[0]}: body, face and attack point diagonally toward the {"LOWER LEFT, toward the viewer" if h == "south-west" else "UPPER LEFT, away from the viewer"}. {mo.format(toi=TOI[h])} {them} {vk} {ho} stays in place, same body size, view angle never changes.'
    assert len(t) <= 1000, (nv, don, h, len(t)); return n, t.replace('  ', ' ')


def cam(nv):
    st = open(f'{G}{nv}/cam_id.txt').read().strip()[:8]; return next(p for p in glob.glob(f'{G}{nv}/st_{st}/dl/{TU.get(nv, "Cam*")}/rotations'))


BAN = os.environ.get('BAN', '')      # ban nhap thu may (moi ban ve rieng, chay song song duoc)
import don_cheo_loi as dl
O = 160                               # khung anh rong cho giao khoi cut o mep


def nhap(nv):
    from PIL import Image
    ra = f'{G}{nv}/cheo'; os.makedirs(ra + '/goc', exist_ok=True); f = f'{ra}/id{BAN}.txt'
    if os.path.exists(f): return open(f).read().strip()
    r = cam(nv); u = {}
    for x in sorted(os.listdir(r)):
        im = Image.open(f'{r}/{x}').convert('RGBA'); K = o(nv); t = Image.new('RGBA', (K, K)); t.paste(im, ((K - im.width) // 2, (K - im.height) // 2 + (6 if K <= 160 else K // 8))); t.save(f'{ra}/goc/{x}'); u[x[:-4]] = a.tai_len(f'{ra}/goc/{x}')
    s = u.pop('south')
    for _ in range(20):
        t = a.mcp('create_character', dict(mode='v3', name=f'{nv} don cheo', description='chibi xianxia hero holding his weapon in both hands', view='low top-down', reference_image_url=s, direction_images=u))
        m = re.search(UUID, t)
        if m: break
        print('cho', t[:200], flush=True); time.sleep(20)
    i = m.group(1); d8.doi_xong(i); open(f, 'w').write(i); print('da nhap', i, flush=True); return i


def gen(nv, dons, hs=HUONG, them='', mode='pixminimax', cho=True):
    i = nhap(nv); f = f'{G}{nv}/cheo/viec{BAN}.json'; v = json.load(open(f)) if os.path.exists(f) else {}
    for don in dons:
        lan = 1 + max([int(k.split('_')[1]) for k in v if k.startswith(don + '_')] or [0]); ten = f'{don}_{lan}'
        cau = {h: loi(nv, don, h, them)[1] for h in hs}; n = loi(nv, don, hs[0])[0]
        for _ in range(40):
            t = a.mcp('animate_character', dict(character_id=i, mode=mode, frame_count=n, directions=hs, animation_name=ten, action_description=cau[hs[0]],
                                                direction_prompts={h: cau.get(h, cau[hs[0]]) for h in dc.TAM}))
            if re.search(UUID, t) and 'error' not in t.lower()[:60]: break
            if 'validation error' in t: raise SystemExit('LOI: ' + t[:400])
            print('cho', ten, t[:200], flush=True); time.sleep(20)
        v[ten] = hs; json.dump(v, open(f, 'w'), indent=1); print(nv, ten, hs, re.findall(r'(?im)^.*cost.*$', t)[:1], flush=True)
    if cho: d8.doi_xong(i); tai(nv)


def tai(nv):
    import io, subprocess, zipfile
    b = subprocess.run(['curl', '-s', '-L', '-m', '300', '-H', f'Authorization: Bearer {a.TOK}', f'https://api.pixellab.ai/mcp/characters/{nhap(nv)}/download'], capture_output=True).stdout
    zipfile.ZipFile(io.BytesIO(b)).extractall(f'{G}{nv}/cheo/dl{BAN}'); print(nv, 'da tai', flush=True)


def khung(nv, ten, h):
    """Khung goc cua mot lan ve, vd khung('kim_giao', 'j1_1', 'south-west')."""
    from PIL import Image
    p = glob.glob(f'{G}{nv}/cheo/dl{BAN}/*/animations/{ten}/{h}')[0]; return [Image.open(f).convert('RGBA') for f in sorted(glob.glob(p + '/*.png'))]


def bu(nv):
    """Vẽ bù các hướng máy chủ bỏ sót; tên lần vẽ mới, trả {(đòn, hướng): tên}."""
    f = f'{G}{nv}/cheo/viec{BAN}.json'; v = json.load(open(f)); thieu = [(t, h) for t in v for h in v[t] if not glob.glob(f'{G}{nv}/cheo/dl{BAN}/*/animations/{t}/{h}/*.png')]
    for t, h in thieu: v[t] = [x for x in v[t] if x != h]
    json.dump({t: h for t, h in v.items() if h}, open(f, 'w'), indent=1); print(nv, 'thieu', thieu, flush=True)
    for t, h in thieu: gen(nv, [t.split('_')[0]], [h], cho=False)
    if thieu: d8.doi_xong(nhap(nv)); tai(nv)


def xem(nv, tens, ra, K=2):
    from PIL import Image, ImageDraw
    v = json.load(open(f'{G}{nv}/cheo/viec{BAN}.json')); H = [(t, h) for t in tens for h in v[t]]; F = {k: khung(nv, *k) for k in H}
    n = max(len(f) for f in F.values()); C = 118; W = Image.new('RGB', (n * C, len(H) * C), (90, 120, 110)); d = ImageDraw.Draw(W)
    for j, k in enumerate(H):
        b = F[k][0].getbbox(); cx, cy = (b[0] + b[2]) // 2, b[3]
        for i, im in enumerate(F[k]): W.paste(im, (i * C + C // 2 - cx, j * C + C - 14 - cy), im); d.text((i * C + 3, j * C + 1), f'{k[0]} {k[1][:5]} {i}', fill=(255, 255, 0))
    W = W.resize((W.width * K, W.height * K), 0) if K > 1 else W; W.save(ra); print(ra, W.size, {k: len(f) for k, f in F.items()})


# Khung dùng trong game: (đòn, hướng) -> [(bản nhập, lần vẽ, [khung])...], khung trúng. Bỏ các khung AI vẽ chớp sáng / vệt trắng.
R12 = list(range(13))
CHON = {'kim_giao': {
    ('j1', 'south-west'): ([('2', 'j1_1', R12)], 4),
    ('j1', 'north-west'): ([('2', 'j1_1', [0, 1, 2, 3]), ('', 'j1_1', [4, 5, 6, 7, 8, 9, 10, 11, 12])], 4),     # bản 2 vẽ ống chân xanh lam lúc chồm
    ('j2', 'south-west'): ([('2', 'j2_1', R12)], 6),
    ('j2', 'north-west'): ([('2', 'j2_2', R12)], 6),
    ('j3', 'south-west'): ([('1', 'j3_1', [0, 1, 2, 3, 4, 5, 6]), ('', 'j3_1', [8, 9, 10]), ('1', 'j3_1', [11, 12, 13, 14, 15])], 7),
    ('j3', 'north-west'): ([('1', 'j3_1', [0, 1, 2, 3, 4, 6, 7, 8, 9, 10, 11, 12, 13, 14])], 5),
    }}
O_TO = {}                         # cỡ ô lúc ghép (mặc định 208), ghép xong tự thu ô vừa khít cho nhẹ bộ nhớ đồ họa; chân luôn cách tâm ô 37 điểm ảnh nên game không phải dời hình
GIU_ROI = {}                      # (nv, đòn, hướng) -> {khung: cỡ tối thiểu của mảnh rời được giữ}; mặc định bỏ mảnh rời dưới 30 điểm
VUN = 30


def khop_dung(nv, h, im, CW, rong=12):
    """Dời khung đầu đòn cho trùng dáng đứng chéo trong tấm đi lại (game đặt tâm hình đòn cao hơn tâm hình đi 0,306 m = 7 điểm ảnh). Trả (x, y) để dán im vào ô."""
    import numpy as np
    from PIL import Image
    from don_ghep import chan
    T = Image.open(f'{dc.G}/nhan_vat/{nv}_di_chuyen_8h.png').convert('RGBA'); o = T.height // 15; k = 9 + HUONG.index(h)
    g = Image.new('RGBA', (CW, CW)); g.paste(T.crop((0, k * o, o, k * o + o)), (CW // 2 - o // 2, CW // 2 + 7 - o // 2)); g = np.array(g).astype(int)
    gx, _, gX, gY = Image.fromarray(g.astype(np.uint8)).getbbox(); b = im.getbbox(); a = np.array(im).astype(int); x0, y0 = CW // 2 - (b[0] + b[2]) // 2, gY - b[3]; tot = None
    g = np.pad(g, ((60, 60), (60, 60), (0, 0))); X, Y = x0 + b[0] - 24 + 60, y0 + b[1] - 8 + 60; w, h_ = b[2] - b[0], b[3] - b[1]
    g = g[Y:Y + h_ + 17, X:X + w + 49]; m = a[b[1]:b[3], b[0]:b[2]]; ma = m[..., 3] > 0; het = int((g[..., 3] > 0).sum())      # chỉ so quanh người cho nhanh
    for dy in range(-8, 9):
        for dx in range(-24, 25):
            c = g[dy + 8:dy + 8 + h_, dx + 24:dx + 24 + w]; mc = c[..., 3] > 0; hai = ma & mc; k = int(hai.sum()); d = np.abs(m - c)[..., :3].sum(2)[hai].sum() + (int(ma.sum()) + het - 2 * k) * 200
            if tot is None or d < tot[0]: tot = (int(d), x0 + dx, y0 + dy)
    return tot[1:]


def sach_roi(nv, don, h, k, im):
    """Bỏ mảnh rời (đá vụn, tia lửa AI vẽ thêm); vệt lửa, nước lớn vẫn giữ."""
    import numpy as np
    from PIL import Image
    from scipy import ndimage as nd
    a = np.array(im); lb, m = nd.label(a[..., 3] > 0, np.ones((3, 3))); sz = nd.sum(lb > 0, lb, range(1, m + 1)); to = int(sz.argmax()); nho = GIU_ROI.get((nv, don, h), {}).get(k, VUN_NV.get(nv, VUN)); bo = 0
    for i in range(m):
        c = a[lb == i + 1][:, :3].astype(int); da = nv.startswith('hoa_dai') and (c.max(1) < 130).mean() > .7
        if i != to and (sz[i] < nho or da): a[lb == i + 1] = 0; bo += int(sz[i])
    return Image.fromarray(a), bo


def bo_khung(nv, h, CW):
    """{đòn: ([ảnh ô CW], khung trúng)} đã canh chân và lọc vụn."""
    global BAN
    import numpy as np
    from PIL import Image
    from don_ghep import chan
    C0 = CHON[nv]; b0, t0, _ = C0[('j1', h)][0][0]; BAN = b0; goc = khung(nv, t0, h)[0]; gx, gy = chan(goc); px, py = khop_dung(nv, h, goc, CW); B = {}
    for don in ('j1', 'j2', 'j3'):
        r = []
        for b, ten, ks in C0[(don, h)][0]:
            BAN = b; f = khung(nv, ten, h); x0, y0 = chan(f[0])
            for k in ks:
                im, bo = sach_roi(nv, don, h, k, SUA_KHUNG[(nv, don, h)](k, f)) if (nv, don, h) in SUA_KHUNG else sach_roi(nv, don, h, k, f[k])
                t = Image.new('RGBA', (CW, CW)); t.paste(im, (px + gx - x0, py + gy - y0)); mat = int((np.array(im)[..., 3] > 0).sum() - (np.array(t)[..., 3] > 0).sum())
                if mat: print('  CAT', nv, don, h, k, mat)
                if bo > 60: print('  bo vun', nv, don, h, k, bo)
                r.append(t)
        B[don] = (r, C0[(don, h)][1])
    return B


SUA_KHUNG = {}


def _r(bo, cat=()): return [k for k in range(bo) if k not in cat]


SW, NW = HUONG
CHON['tho_riu'] = {
    ('j1', SW): ([('1', 'j1_1', _r(13, (5,)))], 5), ('j1', NW): ([('1', 'j1_1', _r(13))], 5),
    ('j2', SW): ([('1', 'j2_1', _r(13, (2, 7)))], 6), ('j2', NW): ([('1', 'j2_1', _r(13, (2, 3, 7)))], 5),
    ('j3', SW): ([('1', 'j3_1', _r(16, (5, 6, 7)))], 5), ('j3', NW): ([('1', 'j3_1', _r(16, (6, 7)))], 6)}
CHON['hoa_dai_dao'] = {
    ('j1', SW): ([('1', 'j1_2', _r(17, (3,)))], 6), ('j1', NW): ([('1', 'j1_2', _r(17))], 6),
    ('j2', SW): ([('1', 'j2_2', _r(17))], 4), ('j2', NW): ([('1', 'j2_2', _r(17, (2, 3)))], 2),
    ('j3', SW): ([('1', 'j3_2', _r(17))], 7), ('j3', NW): ([('1', 'j3_2', _r(17))], 7)}
CHON['hoa_dai_dao_nu'] = {
    ('j1', SW): ([('1', 'j1_1', _r(17))], 5), ('j1', NW): ([('1', 'j1_1', _r(17, (4,)))], 5),
    ('j2', SW): ([('1', 'j2_1', _r(17))], 6), ('j2', NW): ([('1', 'j2_1', _r(17, (4,)))], 7),
    ('j3', SW): ([('1', 'j3_1', _r(17))], 4), ('j3', NW): ([('1', 'j3_1', _r(17))], 4)}
CHON['tho_riu_nu'] = {
    ('j1', SW): ([('1', 'j1_1', _r(13, (4, 10)))], 4), ('j1', NW): ([('1', 'j1_1', _r(13, (4, 5)))], 4),
    ('j2', SW): ([('1', 'j2_2', _r(13, (5, 6, 11)))], 5), ('j2', NW): ([('1', 'j2_1', _r(13, (5,)))], 5),
    ('j3', SW): ([('1', 'j3_1', _r(16, (5, 6)))], 5), ('j3', NW): ([('1', 'j3_1', _r(17, (5,)))], 5)}
CHON['kim_kiem_nam'] = {
    ('j1', SW): ([('1', 'j1_1', _r(13, (5,)))], 5), ('j1', NW): ([('1', 'j1_1', _r(13, (4, 6)))], 5),
    ('j2', SW): ([('1', 'j2_1', _r(12, (5, 6, 7)))], 5), ('j2', NW): ([('1', 'j2_1', _r(13, (5,)))], 5),
    ('j3', SW): ([('1', 'j3_1', _r(17, (7,)))], 7), ('j3', NW): ([('1', 'j3_1', _r(17, (4, 5, 6, 7)))], 4)}
CHON['kim_kiem'] = {
    ('j1', SW): ([('1', 'j1_1', _r(13, (3, 7)))], 6), ('j1', NW): ([('1', 'j1_1', _r(13, (4, 5)))], 4),
    ('j2', SW): ([('1', 'j2_1', _r(13, (6, 7)))], 6), ('j2', NW): ([('1', 'j2_2', _r(13, (5, 6, 7)))], 5),
    ('j3', SW): ([('1', 'j3_1', _r(17, (7,)))], 7), ('j3', NW): ([('1', 'j3_2', _r(17, (1, 9)))], 8)}
CHON['kim_giao_nu'] = {
    ('j1', SW): ([('1', 'j1_1', _r(13))], 5), ('j1', NW): ([('1', 'j1_2', _r(13))], 4),
    ('j2', SW): ([('1', 'j2_1', _r(12))], 6), ('j2', NW): ([('1', 'j2_1', _r(13, (7,)))], 7),
    ('j3', SW): ([('1', 'j3_1', _r(16))], 8), ('j3', NW): ([('1', 'j3_1', _r(16))], 5)}
CHON['moc_gay'] = {
    ('j1', SW): ([('1', 'j1_1', _r(13))], 4), ('j1', NW): ([('1', 'j1_1', _r(13))], 6),
    ('j2', SW): ([('1', 'j2_3', _r(13, (2, 3, 6)))], 4), ('j2', NW): ([('1', 'j2_2', _r(13, (5, 6, 7, 8)))], 5),
    ('j3', SW): ([('1', 'j3_1', _r(16, (7, 8)))], 7), ('j3', NW): ([('1', 'j3_2', _r(16, (6,)))], 6)}
CHON['moc_gay_nam'] = {
    ('j1', SW): ([('1', 'j1_1', _r(13, (5,)))], 5), ('j1', NW): ([('1', 'j1_1', _r(12))], 5),
    ('j2', SW): ([('1', 'j2_3', _r(13, (5, 6, 7)))], 5), ('j2', NW): ([('1', 'j1_1', _r(5)), ('1', 'j2_4', [7, 8, 9, 10, 11, 12])], 5),
    ('j3', SW): ([('1', 'j3_1', _r(16, (5, 6)))], 5), ('j3', NW): ([('1', 'j3_2', _r(17, (2, 3)))], 6)}
CHON['thuy_quat'] = {
    ('j1', SW): ([('1', 'j1_1', _r(17, (4,)))], 5), ('j1', NW): ([('1', 'j1_2', _r(17))], 5),
    ('j2', SW): ([('1', 'j2_2', _r(17, (5,)))], 6), ('j2', NW): ([('1', 'j2_1', _r(17))], 6),
    ('j3', SW): ([('1', 'j3_1', _r(17, (4,)))], 7), ('j3', NW): ([('1', 'j3_3', _r(17))], 5)}
CHON['thuy_quat_nam'] = {
    ('j1', SW): ([('1', 'j1_1', _r(17))], 5), ('j1', NW): ([('1', 'j1_2', _r(17))], 4),
    ('j2', SW): ([('1', 'j2_1', _r(17))], 6), ('j2', NW): ([('1', 'j2_2', _r(17, (4, 5)))], 6),
    ('j3', SW): ([('1', 'j3_2', _r(17))], 7), ('j3', NW): ([('1', 'j3_1', _r(17, (5, 6)))], 5)}
CHON['thuy_truong'] = {
    ('j1', SW): ([('1', 'j1_1', _r(17))], 5), ('j1', NW): ([('1', 'j1_1', _r(17, (6,)))], 6),
    ('j2', SW): ([('1', 'j2_1', _r(17, (7,)))], 7), ('j2', NW): ([('1', 'j2_1', _r(17, (4, 5)))], 4),
    ('j3', SW): ([('1', 'j3_1', _r(17, (5,)))], 5), ('j3', NW): ([('1', 'j3_1', _r(17))], 6)}
CHON['thuy_truong_nu'] = {
    ('j1', SW): ([('1', 'j1_1', _r(17))], 7), ('j1', NW): ([('2', 'j1_2', _r(17))], 4),
    ('j2', SW): ([('1', 'j2_1', _r(16, (2, 7)))], 5), ('j2', NW): ([('2', 'j2_1', _r(16))], 5),
    ('j3', SW): ([('1', 'j3_1', _r(17))], 5), ('j3', NW): ([('1', 'j3_1', _r(17, (5,)))], 5)}
CHON['tho_dan_nam'] = {
    ('j1', SW): ([('1', 'j1_1', _r(17))], 5), ('j1', NW): ([('1', 'j1_1', _r(17))], 7),
    ('j2', SW): ([('1', 'j2_1', _r(16, (6, 7, 8)))], 6), ('j2', NW): ([('1', 'j2_1', _r(16, (6, 7)))], 6),
    ('j3', SW): ([('1', 'j3_1', _r(17))], 7), ('j3', NW): ([('1', 'j3_1', _r(17))], 7)}
CHON['tho_dan_nu'] = {
    ('j1', SW): ([('1', 'j1_1', _r(16))], 6), ('j1', NW): ([('1', 'j1_1', _r(16))], 5),
    ('j2', SW): ([('1', 'j2_1', _r(16))], 6), ('j2', NW): ([('1', 'j2_1', _r(17))], 5),
    ('j3', SW): ([('1', 'j3_1', _r(17))], 5), ('j3', NW): ([('1', 'j3_1', _r(17))], 4)}
CHON['hoa_tieu4_nam'] = {
    ('j1', SW): ([('1', 'j1_2', _r(13, (5,)))], 5), ('j1', NW): ([('1', 'j1_1', _r(13))], 5),
    ('j2', SW): ([('1', 'j2_1', _r(13, (7,)))], 7), ('j2', NW): ([('1', 'j2_1', _r(13, (7,)))], 7),
    ('j3', SW): ([('1', 'j3_1', _r(17, (9,)))], 9), ('j3', NW): ([('1', 'j3_1', _r(17))], 6)}
CHON['hoa_tieu4'] = {
    ('j1', SW): ([('1', 'j1_2', _r(13))], 6), ('j1', NW): ([('1', 'j1_2', _r(13))], 4),
    ('j2', SW): ([('2', 'j2_1', _r(13, (7,)))], 7), ('j2', NW): ([('1', 'j2_1', _r(13, (7,)))], 7),
    ('j3', SW): ([('2', 'j3_1', _r(17, (9, 10, 11)))], 8), ('j3', NW): ([('1', 'j3_1', _r(17))], 10)}
CHON['moc_cung'] = {
    ('j1', SW): ([('1', 'j1_2', _r(13))], 1), ('j1', NW): ([('1', 'j1_1', _r(13))], 1),
    ('j2', SW): ([('1', 'j2_1', _r(13, (10, 11)))], 1), ('j2', NW): ([('1', 'j2_1', _r(13))], 1),
    ('j3', SW): ([('1', 'j3_2', _r(17, (9, 10, 11, 12, 13)))], 7), ('j3', NW): ([('1', 'j3_1', _r(17))], 8)}
CHON['moc_cung_nu'] = {
    ('j1', SW): ([('1', 'j1_2', _r(9)), ('1', 'j1_1', [11, 12])], 1), ('j1', NW): ([('1', 'j1_1', _r(13))], 1),
    ('j2', SW): ([('1', 'j2_1', _r(13))], 1), ('j2', NW): ([('1', 'j2_1', _r(13))], 1),
    ('j3', SW): ([('1', 'j3_1', _r(17))], 8), ('j3', NW): ([('1', 'j3_1', _r(17))], 9)}
O_TO.update(tho_riu=208, tho_riu_nu=208, hoa_dai_dao=264, hoa_dai_dao_nu=264, kim_kiem_nam=208, thuy_quat=232, thuy_quat_nam=232, thuy_truong=200, thuy_truong_nu=264, tho_dan_nam=200)
BAT = {'thuy_quat_nam': (15, 12)}     # JJJ phi quạt: khung quạt về tay (chéo xuống, chéo lên)
VUN_NV = {'tho_dan_nu': 9999, 'tho_dan_nam': 9999, 'hoa_tieu4': 9999, 'hoa_tieu4_nam': 9999, 'moc_cung': 9999, 'moc_cung_nu': 9999, 'thuy_truong': 9999}     # hoa, bướm, phi tiêu, tên rời tay: game tự vẽ


def game(nv):
    from PIL import Image
    from don_ghep import gio, TRUNG
    from nhan_vat_kho import luu, khoi
    C0 = CHON[nv]; hang = []; CW = O_TO.get(nv, 208); T = TRUNG[nv]
    for h in HUONG:
        B = bo_khung(nv, h, CW); hang += [B['j1'], B['j2'], B['j3']]
        # hất, đâm: cùng đòn nguồn và cùng số khung lấy đà / thu về như tấm ngang
        g, a_ = T['hat']; tr = B[g][1]; a_ = max(0, tr - (T[g]['east'] - a_['east'])); hang.append((B[g][0][a_:], tr - a_))
        g, (x, y) = T['dam'][0], T['dam'][1]['east']; tr = B[g][1]; a_ = max(0, tr - min(4, T[g]['east'] - x)); hang.append((B[g][0][a_:min(len(B[g][0]), a_ + y - x + 1)], tr - a_))
    hang = [(f + [f[-1]] * max(0, tr + 4 - len(f)), tr) for f, tr in hang]
    r = 60                                            # thu ô vừa khít hình xa tâm nhất
    for f, _ in hang:
        for im in f: b = im.getbbox(); r = max(r, CW // 2 - b[0], b[2] - CW // 2, CW // 2 - b[1], b[3] - CW // 2)
    r = min(r + 1, CW // 2); m = CW // 2 - r; hang = [([im.crop((m, m, m + 2 * r, m + 2 * r)) for im in f], tr) for f, tr in hang]; CW = 2 * r
    COT = max(len(f) for f, _ in hang); C = Image.new('RGBA', (COT * CW, len(hang) * CW)); dong = []
    for j, (f, tr) in enumerate(hang):
        for i, im in enumerate(f): C.alpha_composite(im, (i * CW, j * CW))
        dong.append('\t{gio = %s, trung = %d, gong = [0, 1], vao_gong = %d, vao_phan = 0%s},' % (gio(len(f), tr), tr, max(0, min(1, tr - 1)), ', bat = %d' % BAT[nv][j // 5] if nv in BAT and j % 5 == 2 else ''))
    luu(C, f'{dc.G}/chien_dau/{nv}_combo_cheo.png'); khoi(C, f'{dc.G}/chien_dau/{nv}_combo_cheo_khoi.png')
    open(f'{dc.G}/chien_dau/{nv}_combo_cheo.gd', 'w', encoding='utf8', newline='\n').write(
        f'extends RefCounted\n## Do tools/don_cheo.py tu tao: don danh thuong huong cheo cua "{nv}".\n'
        '## Hang: (cheo xuong, cheo len) x (J, JJ, JJJ, hat tung, dam). Mat quay trai, cheo phai la lat guong.\n\n'
        f'const COT := {COT}\nconst HANG := {len(hang)}\n\nconst DON := [\n' + '\n'.join(dong) + '\n]\n')
    print('xong', nv, C.size, [(len(f), t) for f, t in hang])


def xem_game(nv, ra):
    """Tấm đã ghép (6 hàng J, JJ, JJJ x 2 hướng) xếp cho dễ soát."""
    from PIL import Image, ImageDraw
    s = open(f'{dc.G}/chien_dau/{nv}_combo_cheo.gd', encoding='utf8').read(); C = int(re.search(r'COT := (\d+)', s)[1]); tr = [int(x) for x in re.findall(r'trung = (\d+)', s)]; n = [len(x.split(',')) for x in re.findall(r'gio = \[([^\]]*)\]', s)]
    im = Image.open(f'{dc.G}/chien_dau/{nv}_combo_cheo.png').convert('RGBA'); w = im.width // C; A, B = min(w, 200), 1; J = [0, 1, 2, 5, 6, 7]; W = Image.new('RGBA', (C * 120, 6 * 150), (90, 120, 110, 255)); d = ImageDraw.Draw(W)
    for y, j in enumerate(J):
        for k in range(n[j]):
            o = im.crop((k * w, j * w, k * w + w, j * w + w)); W.alpha_composite(o.crop((w // 2 - 75, w // 2 + 37 - 130, w // 2 + 75, w // 2 + 37 + 20)).crop((8, 0, 142, 150)), (min(k * 120, W.width - 134), y * 150)); d.text((k * 120 + 2, y * 150 + 1), f'{j}.{k}' + ('*' if k == tr[j] else ''), fill=(255, 255, 0))
    W.convert('RGB').save(ra)


if __name__ == '__main__':
    nv, viec, *k = sys.argv[1:]
    if viec == 'nhap': nhap(nv)
    if viec == 'gen': gen(nv, k[0].split(','), k[1].split(',') if len(k) > 1 and k[1] else HUONG, k[2] if len(k) > 2 else '')
    if viec == 'tai': tai(nv)
    if viec == 'xem': xem(nv, k[0].split(','), k[1], int(k[2]) if len(k) > 2 else 1)
    if viec == 'game': game(nv)
    if viec == 'xg': xem_game(nv, k[0])
    if viec == 'bu': bu(nv)
