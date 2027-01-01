"""Vẽ lại đòn đánh thường nhìn thẳng xuống / lên cho nhóm bị chìa vũ khí sang ngang, rồi thay vào chien_dau/<nv>_combo.png.
   py -X utf8 tools/don_doc.py <nv> gen d1,d2,d3 [south,north] ["lời thêm"] | bu | xem d1_1,.. <ra.png> [K] | game
   Dùng chung nhân vật đã nhập với tools/don_cheo.py (bản 1)."""
import os, re, sys
os.environ['BAN'] = os.environ.get('BAN') or '1'
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import don_cheo as c
from PIL import Image as _I; c.Image = _I
import don_cheo_loi as dl
S, N = 'south', 'north'; HUONG = [S, N]
NHIN = {S: 'Straight front view: body and face look straight at the viewer.', N: 'Straight back view: we see only the back of the head and the back, face hidden in every frame, never turns around.'}
DAI = 'long hair flowing'
# đòn thẳng theo kiểu vũ khí: {vk} tên vũ khí, {mui} đầu đánh, {b} vai / hông
DAM = {S: 'One fast straight thrust at the viewer: pulls the {vk} back to the hip, steps forward with one knee bent and stabs it DOWN toward the bottom edge of the picture; the {vk} points straight down the picture and looks short, its back end stays beside the shoulder, the {mui} low in front of the feet; holds, then returns to the ready stance.',
       N: 'One fast straight thrust away from the viewer: pulls the {vk} back to the hip, steps forward and stabs it UP toward the top edge of the picture with both arms stretched; the {vk} stands straight up in the picture, the {mui} clearly visible above the head; holds, then returns to the ready stance.'}
CHEM = {S: 'One strong overhead cut at the viewer: raises the {vk} high above the head, steps forward and cuts straight DOWN toward the bottom edge of the picture; the {vk} ends pointing straight down the picture, the {mui} low in front of the feet; holds, then returns to the ready stance.',
        N: 'One strong forward cut away from the viewer: pulls the {vk} back over the shoulder, steps forward and cuts UP the picture with both arms stretched far forward; the {vk} ends pointing straight at the top edge of the picture, the {mui} clearly visible above the head; holds, then returns to the ready stance.'}
QUET = {S: 'One wide flat sweep in front: winds the {vk} to the left side of the picture, then swings it across the front of the body, passing low and pointing at the viewer in the middle of the swing, and ends stretched out on the right side, hips turning; then returns to the ready stance.',
        N: 'One wide flat sweep on the far side of the body: winds the {vk} to the right side of the picture, then swings it in front of the hidden face, pointing at the top edge of the picture in the middle of the swing with the {mui} visible above the head, and ends stretched out on the left side; then returns to the ready stance.'}
BO = {S: 'Leaping slam at the viewer: crouches, leaps up raising the {vk} straight above the head with both hands, comes down and slams the {mui} on the ground right in front of the feet at the bottom of the picture in a deep crouch; the {vk} points straight down the picture; holds, rises, then returns to the ready stance.',
      N: 'Leaping slam away from the viewer: crouches, leaps up raising the {vk} straight above the head with both hands, lands in a crouch with both arms stretched forward, the {vk} lying straight ahead pointing at the top edge of the picture, the {mui} clearly visible above the head; holds, rises, then returns to the ready stance.'}
CUNG = {S: 'Kneeling power shot at the viewer: drops onto one knee, still facing the viewer, the bow held upright in front of the chest and seen edge-on, the arrow pointing straight at the viewer; holds the aim, then releases; the arrow is gone, the string hand flies back beside the ear; keeps kneeling, then stands up at full draw again, bow still in front of the chest. Never turns to the side.'}
VK = {'kim_giao': ('spear', 'spearhead'), 'kim_giao_nu': ('spear', 'spear tip'), 'kim_kiem': ('sword', 'sword tip'), 'kim_kiem_nam': ('greatsword', 'blade tip'), 'moc_gay': ('bamboo staff', 'far end'),
      'moc_gay_nam': ('wooden staff', 'curled top'), 'tho_riu': ('great axe', 'double axe blades'), 'tho_riu_nu': ('big axe', 'axe blade')}
DON = {n: {'d1': (12, CHEM if 'kiem' in n or 'riu' in n else DAM), 'd2': (12, QUET), 'd3': (16, BO)} for n in VK}
for n in ('moc_cung', 'moc_cung_nu'): DON[n] = {'d3': (16, CUNG)}
dl.CU.setdefault('kim_giao', ('He', 160, 'The long spear with a silver spearhead and a red tassel is one rigid thin straight line, same length in every frame, gripped in both hands. The tall white plume stays on his head. ' + dl.KHONG))


def loi(nv, don, h, them=''):
    n, m = DON[nv][don]; ho, _, vk = dl.CU[nv]; a, b = VK.get(nv, ('', ''))
    if them.startswith('!'): them = them[1:]; vk = vk.replace(dl.KHONG, '')
    t = f'{NHIN[h]} {m[h].format(vk=a, mui=b)} {them} {vk} {ho} stays in place, same body size, view angle never changes.'.replace('  ', ' ')
    assert len(t) <= 1000, (nv, don, h, len(t)); return n, t


c.loi = loi
c.VUN_NV['kim_kiem_nam'] = 80      # tia trắng lúc chạm đất
def _r(bo, cat=()): return [k for k in range(bo) if k not in cat]


# khung dùng trong game: (đòn, hướng) -> ([(lần vẽ, [khung])...], khung trúng trong dãy đã chọn)
CHON = {
 'kim_giao': {('d1', S): ([('d1_2', _r(13, (3,)))], 3), ('d1', N): ([('d1_1', _r(13))], 3), ('d2', S): ([('d2_1', _r(13))], 5), ('d2', N): ([('d2_1', _r(13, (4,)))], 4), ('d3', S): ([('d3_1', _r(17, (6,)))], 6), ('d3', N): ([('d3_1', _r(17))], 5)},
 'kim_giao_nu': {('d1', S): ([('d1_2', _r(13))], 2), ('d1', N): ([('d1_1', [0, 11, 10, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])], 3), ('d2', S): ([('d2_1', _r(13))], 5), ('d2', N): ([('d2_1', _r(13))], 4), ('d3', S): ([('d3_1', _r(17))], 6), ('d3', N): ([('d3_2', _r(17))], 5)},
 'kim_kiem': {('d2', S): ([('d2_3', _r(13, (2, 5)))], 3), ('d1', S): ([('d1_1', _r(13, (3,)))], 3), ('d1', N): ([('d1_1', _r(13, (1,)))], 2), ('d2', N): ([('d2_1', _r(13, (4,)))], 4), ('d3', S): ([('d3_1', _r(17, (5, 6)))], 5), ('d3', N): ([('d3_1', _r(17))], 6)},
 'kim_kiem_nam': {('d2', S): ([('d2_2', _r(13))], 4), ('d2', N): ([('d2_4', _r(13))], 5), ('d1', S): ([('d1_1', _r(13, (3,)))], 3), ('d1', N): ([('d1_1', _r(13, (3,)))], 3), ('d3', S): ([('d3_1', _r(17, (6,)))], 6), ('d3', N): ([('d3_1', _r(17))], 5)},
 'moc_gay': {('d2', S): ([('d2_2', _r(13))], 5), ('d1', S): ([('d1_1', _r(13, (3,)))], 3), ('d1', N): ([('d1_1', _r(13))], 3), ('d2', N): ([('d2_1', _r(13))], 6), ('d3', S): ([('d3_1', _r(17, (6,)))], 6), ('d3', N): ([('d3_1', _r(17))], 5)},
 'moc_gay_nam': {('d1', S): ([('d1_1', _r(13))], 3), ('d1', N): ([('d1_1', _r(13))], 4), ('d2', S): ([('d2_1', _r(13))], 5), ('d2', N): ([('d2_1', _r(13, (5,)))], 5), ('d3', S): ([('d3_1', _r(17, (5, 6)))], 5), ('d3', N): ([('d3_1', _r(17))], 4)},
 'tho_riu': {('d1', S): ([('d1_1', _r(13, (2, 3)))], 2), ('d1', N): ([('d1_2', [0, 11, 10, 4, 5, 6, 7, 8, 9, 10, 11, 12])], 3), ('d2', S): ([('d2_1', _r(13))], 5), ('d2', N): ([('d2_1', _r(13))], 4), ('d3', S): ([('d3_1', _r(17))], 6), ('d3', N): ([('d3_1', _r(17))], 6)},
 'tho_riu_nu': {('d1', S): ([('d1_1', _r(13, (3,)))], 3), ('d1', N): ([('d1_1', _r(13, (3,)))], 3), ('d2', S): ([('d2_1', _r(13, (4,)))], 4), ('d2', N): ([('d2_1', _r(13))], 4), ('d3', S): ([('d3_1', _r(17, (7,)))], 7), ('d3', N): ([('d3_1', _r(17))], 4)},
 'moc_cung': {('d3', S): ([('d3_1', _r(17))], 10)}, 'moc_cung_nu': {('d3', S): ([('d3_1', _r(17))], 10)}}
HANG = {('d1', S): 3, ('d2', S): 4, ('d3', S): 5, ('d1', N): 6, ('d2', N): 7, ('d3', N): 8}


KHONG_KHOP = {('kim_kiem_nam', N)}      # tấm cũ vốn đứng lệch trái 8 điểm so với bóng: canh theo chân


def khop(a, b, cx, cy, tx, ty):
    """Dời hình a (chân ước ở cx, cy) cho trùng nhất với hình b (chân ở tx, ty): trả (x, y) của điểm trong a ứng với chân. Tua kiếm, chuôi gậy thấp hơn chân nên không tin hàng điểm thấp nhất."""
    import numpy as np
    def o(im, x, y):
        t = c.Image.new('RGBA', (240, 240)); t.paste(im, (120 - x, 170 - y)); return np.array(t).astype(int)
    B = o(b, tx, ty); mb = B[..., 3] > 0; A = o(a, cx, cy); F = np.fft.fft2
    k = np.fft.ifft2(F(mb) * np.conj(F(A[..., 3] > 0))).real; g = max((k[y, x], y, x) for y in range(-16, 17) for x in range(-32, 33)); tot = None      # chồng bóng khớp nhất rồi mới so màu quanh đó
    for dy in range(g[1] - 3, g[1] + 4):
        for dx in range(g[2] - 3, g[2] + 4):
            r = np.roll(A, (dy, dx), (0, 1)); m = r[..., 3] > 0; h = m & mb; d = np.abs(r - B)[..., :3].sum(2)[h].sum() + (int(m.sum()) + int(mb.sum()) - 2 * int(h.sum())) * 200
            if tot is None or d < tot[0]: tot = (int(d), dx, dy)
    return cx - tot[1], cy - tot[2]


def game(nv):
    """Thay hàng J / JJ / JJJ xuống, lên (và hất, đâm lấy từ JJ, J) trong chien_dau/<nv>_combo.png + .gd; các hàng khác giữ nguyên."""
    import numpy as np
    from PIL import Image
    from don_ghep import gio, TRUNG, chan
    from nhan_vat_kho import luu, khoi
    p = f'{c.dc.G}/chien_dau/{nv}_combo'; A = Image.open(p + '.png').convert('RGBA'); s = open(p + '.gd', encoding='utf8').read(); W = A.height // 20; cot = A.width // W
    le = int((re.search(r'O_LECH := (-?\d+)', s) or [0, 0])[1]); cy0 = W // 2 + 37 + le        # chân đứng ở (W // 2, cy0) trong ô
    R = 320; RY = 230; T = TRUNG[nv]; doi = {}                                               # ghép trên ô rộng rồi mới tính cỡ ô cần
    for (d, h), (nguon, tr) in CHON[nv].items():
        fs = []
        for ten, ks in nguon:
            f = c.khung(nv, ten, h); cx, cy = chan(f[0]); j = HANG[(d, h)]; x_, y_ = (cx, cy) if (nv, h) in KHONG_KHOP else khop(f[0], A.crop((0, j * W, W, j * W + W)), cx, cy, W // 2, cy0)
            if (x_, y_) != (cx, cy): print('  canh lai', nv, d, h, ten, cx - x_, cy - y_)
            cx, cy = x_, y_
            for k in ks:
                im, bo = c.sach_roi(nv, d, h, k, f[k]); t = Image.new('RGBA', (R, R)); t.paste(im, (R // 2 - cx, RY - cy)); fs.append(t)
                if bo > 60: print('  bo vun', nv, d, h, k, bo)
        doi[HANG[(d, h)]] = (fs, tr); ha = [S, N].index(h)
        if 'j' + d[1] == T['hat'][0]: a = max(0, tr - (T[T['hat'][0]][h] - T['hat'][1][h])); doi[13 + ha] = (fs[a:], tr - a)
        if 'j' + d[1] == T['dam'][0]: x, y = T['dam'][1][h]; a = max(0, tr - (T[T['dam'][0]][h] - x)); doi[16 + ha] = (fs[a:min(len(fs), a + y - x + 1)], tr - a)
    B = [im.getbbox() for f, _ in doi.values() for im in f]; len_ = max(cy0, max(RY - b[1] for b in B) + 2); xuong = max(W - cy0, max(b[3] - RY for b in B) + 2); ngang = max(W // 2, max(max(R // 2 - b[0], b[2] - R // 2) for b in B) + 1)
    W2 = max(W, len_ + xuong, 2 * ngang); W2 += W2 % 2
    if W2 > W:                                                                                # nới ô cho khỏi cụt vũ khí, chân vẫn ở giữa ô
        A2 = Image.new('RGBA', (cot * W2, 20 * W2))
        for j in range(20):
            for i in range(cot): A2.paste(A.crop((i * W, j * W, i * W + W, j * W + W)), (i * W2 + W2 // 2 - W // 2, j * W2 + len_ - cy0))
        print('  noi o', nv, W, '->', W2); A, W, cy0 = A2, W2, len_
        s = re.sub(r'const O_LECH := -?\d+\n', '', s).replace('const HANG := 20\n', f'const HANG := 20\nconst O_LECH := {cy0 - W // 2 - 37}\n', 1); assert 'O_LECH' in s
    dau, than = s.split('const DON := [\n'); dong, duoi = than.split('\n]', 1); dong = dong.split('\n')
    x0, y0 = R // 2 - W // 2, RY - cy0; doi = {j: ([im.crop((x0, y0, x0 + W, y0 + W)) for im in f], t) for j, (f, t) in doi.items()}
    for j, (fs, tr) in doi.items():
        fs = fs + [fs[-1]] * max(0, tr + 4 - len(fs)); assert len(fs) <= cot, (nv, j, len(fs)); A.paste((0, 0, 0, 0), (0, j * W, A.width, j * W + W))
        for i, im in enumerate(fs): A.paste(im, (i * W, j * W))
        dong[j] = '\t{gio = %s, vet = %s, truoc = true, trung = %d, gong = [0, 1], vao_gong = %d, vao_phan = 0},' % (gio(len(fs), tr), str([False] * len(fs)).lower(), tr, min(1, tr - 1))
    luu(A, p + '.png'); khoi(A, p + '_khoi.png'); open(p + '.gd', 'w', encoding='utf8', newline='\n').write(dau + 'const DON := [\n' + '\n'.join(dong) + '\n]' + duoi)
    print('xong', nv, A.size, {j: (len(f), t) for j, (f, t) in sorted(doi.items())})


if __name__ == '__main__':
    nv, viec, *k = sys.argv[1:]
    if viec == 'loi': [print(d, h, len(loi(nv, d, h)[1])) for d in DON[nv] for h in HUONG if h in DON[nv][d][1]]
    if viec == 'gen': c.gen(nv, k[0].split(','), k[1].split(',') if len(k) > 1 and k[1] else HUONG, k[2] if len(k) > 2 else ''); c.bu(nv)
    if viec == 'bu': c.bu(nv)
    if viec == 'game':
        if 'DANH_8_HUONG := false' in open(f'{c.dc.G}/chien_dau/cong_tac.gd', encoding='utf8').read(): sys.exit('Đang tắt đánh 8 hướng: chạy tools/danh_8_huong.py bat trước, kẻo ghi đè tấm cũ')
        game(nv)
    if viec == 'xem': c.xem(nv, k[0].split(','), k[1], int(k[2]) if len(k) > 2 else 1)
