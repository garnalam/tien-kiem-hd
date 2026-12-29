"""Cung nam/nữ: làm lại J JJ JJJ K cho MẶT nhìn dọc theo mũi tên (17/12/2026, user chê mặt lúc nào cũng hướng về phía trước).
   Dáng gốc: gen_ai/don_moi/<nv>/dang/<ten>/<huong>.png (state PixelLab). Góc ngang dùng hướng west (tay cầm cung phía người xem,
   thấy trọn mặt); don_ghep cần hướng east nên lúc lưu khung thì lật lại.
   python tools/cung_nhin.py gen <nv> <doan> [huong,..] [so_ban]  -> gen_ai/don_moi/<nv>/nhin/<doan>/<huong>_<ban>/NN.png"""
import os, re, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cuoi_ngua_ai as ai

G = 'gen_ai/don_moi/'
O, DX, DY = 144, 16, 24      # ô 144, dáng 112 đặt lệch để chừa chỗ cho tên phía trên
NGUOI = {'moc_cung': 'a chibi male archer with a wooden recurve bow, brown ponytail, green cape and a quiver on his back'}
MAT = {'west': 'His head stays in pure side profile looking to the left along the arrow the whole time, it never turns to the viewer. The bow stays upright and points left.',
       'south': 'He keeps facing the viewer and aims at the viewer the whole time; the bow stays tilted diagonally in front of his chest, his face is never covered and the arrow never points sideways.',
       'north': 'Seen from behind the whole time: only the back of his head is visible, never his face; the bow stays wide above his shoulders and the arrow points up the screen.'}
TROI = {'west': 'His head stays tilted back in side profile looking up to the left along the arrow the whole time.',
        'south': 'His head stays tipped back, chin up, looking up at the sky; the bow stays above his head.',
        'north': 'Seen from behind the whole time, only the back of his tipped-back head is visible, never his face; the bow stays above his head.'}
SACH = ('The bow stays in the left hand and keeps the same size and shape, only the string moves. The released arrow disappears at once, '
        'no flying arrow, no trail, no glow, no sparks, no leaves. Feet stay in place.')
# đoạn: (dáng đầu, dáng cuối, số khung, lời tả, bộ lời tả đầu)
DOAN = {
    'j1': ('ngamB', 'ngamB', 12, 'From full draw he releases the arrow at once: the string snaps forward, the bow arm recoils a little. The right '
           'hand reaches back over the shoulder to the quiver, takes a new arrow, nocks it and draws the string back to the cheek.', MAT),
    'j2': ('ngamB', 'ngamB', 16, 'Rapid double shot: he releases the arrow at once, quickly nocks and draws a second arrow in a short half draw and releases '
           'it too with a strong recoil leaning into the shot, then calmly takes one more arrow and draws back to full draw.', MAT),
    'k1': ('ngamB', 'troiA', 8, 'Keeping the bow at full draw he raises the bow up toward the sky, leaning back; the head tilts back together with the '
           'arrow so his eyes keep following the arrow up to the sky.', {h: t.split('.')[0].replace('looking to the left', 'looking') + '.' for h, t in MAT.items()}),
    'k2': ('troiA', 'troiA', 12, 'Aiming up at the sky he releases the arrow at once with a strong recoil, the string snaps forward and vibrates, he keeps '
           'looking up after the arrow, then takes a new arrow and draws again still aiming up at the sky.', TROI),
    'j3a': ('ngamB', 'quy', 8, 'Keeping the bow at full draw and aimed, he drops quickly down onto one knee, the cape fluttering, and steadies the aim.', MAT),
    'j3b': ('quy', 'quy', 12, 'Kneeling on one knee he holds still at full draw gathering power for a moment, then releases a powerful shot with a strong '
            'recoil, the string snaps forward, then takes a new arrow and draws again. He stays kneeling.', MAT),
}
# bản v3 (ban >= 11): động tác gọn, không với tay ra sau lưng
V3 = {
    'j1': 'He releases the arrow at once: the string snaps straight, the arrow is gone, the bow arm kicks back a little and the right hand opens beside his ear. '
          'Then the right hand puts a new arrow on the string and pulls it smoothly back to the cheek into the same full draw.',
    'j2': 'Two quick shots in a row: he releases the first arrow at once, the string snaps straight; he immediately draws a second arrow only halfway and releases it '
          'too with a bigger recoil, knees bending, cape fluttering; then he slowly draws a third arrow back to the same full draw.',
    'k1': 'Keeping full draw he raises the bow, the arrow and his head together up toward the sky, leaning back.',
    'k2': 'He releases the arrow up at the sky at once: the string snaps straight, the arrow is gone, the bow arm kicks back, the cape flutters. He keeps looking up at '
          'the sky, then pulls a new arrow smoothly back to the same full draw.',
    'j3a': 'Keeping the bow at full draw, he drops down onto one knee, the cape fluttering.',
    'j3b': 'Kneeling, he holds the full draw, trembling with power, then releases: the string snaps straight, the arrow is gone, a strong recoil pushes the bow arm and '
           'body back, the cape flutters; then he pulls a new arrow smoothly back to the same full draw, still kneeling.'}
# ban 2-10: pixminimax, tay cầm cung và đầu đứng yên hẳn
YEN = ('The left arm, the bow, the head and the legs do not move at all and never change; he never turns around and never lowers the bow. Only three small things move: ')
V2 = {
    'j2': 'The head and the aim never change direction, he never turns around, the bow stays in front of him. He releases two arrows together with a hard kick: the '
          'string snaps straight, the arrows are gone, the knees bend and the body rocks back, the cape flies up behind him; he settles, then the right hand puts new '
          'arrows on the string and slowly pulls back to full draw.',
    'j3b': YEN + 'first he holds the full draw for a moment; then the right hand opens, the string snaps straight and the arrow is gone, the cape flutters back; '
           'then the right hand puts a new arrow on the string and slowly pulls it back to the cheek.',
    'k2': YEN + 'the right hand opens, the string snaps straight and the arrow is gone, the cape and ponytail flutter; he waits looking up; then the right hand puts a '
          'new arrow on the string and slowly pulls it back to the cheek.',
    'j1': YEN + 'the right hand opens, the string snaps straight and the arrow is gone, the cape flutters; then the right hand puts a new arrow on the string and '
          'slowly pulls it back to the cheek.'}
QUY = {}      # (nv, hướng) -> tên dáng quỳ đã chọn
# cung nữ: góc nhìn thẳng cầm cung NGANG trước ngực (mặt lộ hết, khác cung nam cầm chéo) -> dáng C; hai góc còn lại dáng A
NGUOI['moc_cung_nu'] = 'a chibi female archer with a vine-wrapped wooden bow, long brown high ponytail with a feather, green leaf dress and a quiver'
DANG = {'moc_cung_nu': {(d, h): d[:-1] + ('C' if h == 'south' else 'A') for d in ('ngamB', 'quyB') for h in ('west', 'south', 'north')}}
DANG['moc_cung_nu'][('troiA', 'south')] = 'troiI'      # ngửa hẳn mặt lên trời, cung trên đầu, không gì che mặt
DANG['moc_cung_nu'][('troiA', 'north')] = 'troiN'      # khung 2 của k1/north_1: cung giơ hẳn lên trên đầu
MAT_NU = {'south': 'She faces the viewer and looks at the viewer the whole time, her face is never covered. The bow always stays flat and horizontal in front of her waist like a wide smile, never upright, never turned; the arrow never points sideways.'}
TROI_NU = {'south': 'Her head stays tipped back, chin up, eyes on the sky; the bow stays raised above her head the whole time and is never lowered or turned.'}
V2_NU = {'j3a': 'Keeping the bow, both arms and the head exactly as they are at full draw, she only lowers her body softly onto one knee; the ponytail and skirt sway.',
         'k1': 'Keeping full draw she raises the bow, the arrow and her head smoothly up toward the sky.',
         'j2': YEN + 'the right hand opens wide and two arrows are gone at once, the string snaps straight, the ponytail and skirt swing back strongly from the kick; '
                     'then the right hand puts new arrows on the string and slowly pulls it back to the cheek.'}


def nu(t, nv):
    if nv != 'moc_cung_nu': return t
    for a, b in ((r'\bHis\b', 'Her'), (r'\bhis\b', 'her'), (r'\bHe\b', 'She'), (r'\bhe\b', 'she'), ('the cape flutters back', 'the ponytail sways back'), ('cape and ponytail', 'ponytail and skirt'),
                 (r'\bcape\b', 'ponytail'), ('no leaves', 'the vine stays on the bow'), ('the bow stays tilted diagonally in front of her chest', 'the bow stays horizontal in front of her chest')):
        t = re.sub(a, b, t)
    return t


def o_lon(nv, dang, h):
    if dang == 'quy': dang = QUY.get((nv, h), 'quyB')
    dang = DANG.get(nv, {}).get((dang, h), dang)
    p = f'{G}{nv}/nhin/vao/{dang}_{h}.png'
    os.makedirs(os.path.dirname(p), exist_ok=True)
    a = Image.open(f'{G}{nv}/dang/{dang}/{h}.png').convert('RGBA'); t = Image.new('RGBA', (O, O)); t.paste(a, (DX, DY), a); t.save(p)
    return p


def mot(nv, doan, h, ban):
    dau, cuoi, n, mo, mat = DOAN[doan]
    if nv == 'moc_cung_nu': mat = {**mat, **(TROI_NU if doan == 'k2' else MAT_NU)}
    ra = f'{G}{nv}/nhin/{doan}/{h}_{ban}'
    if os.path.exists(f'{ra}/{n:02d}.png'): return ra
    q = dict(description=f'{mo} {mat[h]} {SACH}'[:1000], frame_count=n, first_frame_url=ai.tai_len(o_lon(nv, dau, h)), direction=h, view='low top-down',
             last_frame_url=ai.tai_len(o_lon(nv, cuoi, h)), subject_description=NGUOI[nv], initial_pose='aiming at full draw', seed=100 + 7 * ban)
    ten = 'animate_image_pixminimax'
    if 1 < ban <= 10: q['description'] = f'{(V2_NU if nv == "moc_cung_nu" and doan in V2_NU else V2)[doan]} {mat[h]} {SACH}'[:1000]
    if ban > 10:
        ten = 'animate_image'; q = dict(action=f'{V3[doan]} {mat[h]} {SACH}'[:1000], frame_count=n, first_frame_url=q['first_frame_url'], last_frame_url=q['last_frame_url'], seed=100 + 7 * ban)
    for k in ('description', 'action'):
        if k in q: q[k] = nu(q[k], nv)[:1000]
    for _ in range(40):
        t = ai.mcp(ten, q); m = re.search(r'job_id"?\W+([0-9a-f-]{36})', t)
        if m: break
        if 'validation' in t: raise SystemExit(t[:500])
        print('cho', t[:160].replace('\n', ' '), flush=True); time.sleep(20)
    os.makedirs(ra, exist_ok=True); ai.cho_xong(m.group(1), ra + '/{:02d}.png', n + 1)
    print(ra, flush=True); return ra


def bang(nv, doan, ra, K=2):
    d = f'{G}{nv}/nhin/{doan}'; ds = sorted(x for x in os.listdir(d) if os.path.isdir(f'{d}/{x}')); n = DOAN[doan][2] + 1
    W = Image.new('RGB', (n * 112 * K, len(ds) * 116 * K), (95, 110, 120))
    for j, x in enumerate(ds):
        for i in range(n):
            p = f'{d}/{x}/{i:02d}.png'
            if os.path.exists(p):
                a = Image.open(p).convert('RGBA').crop((16, 22, 128, 138)); a = a.resize((a.width * K, a.height * K), 0); W.paste(a, (i * 112 * K, j * 116 * K), a)
    W.save(ra); print(ra, ds, W.size)


# Khung đã chọn (soát phóng to 17/12): (đoạn, bản, [khung]). Khung có tên bay rời / tia sáng thì chỉ giữ khối người + cung.
CHON = {'moc_cung': {
    'j_nhin': {'west': [('j1', 'west_3', [0]), ('j2', 'west_11', [1]), ('j1', 'west_3', [1]), ('j1', 'west_1', [2, 3, 4, 5, 6]), ('j2', 'west_11', [4, 3, 2, 1, 0])],
               'south': [('j1', 'south_1', [0]), ('j2', 'south_2', [1]), ('j1', 'south_1', [3, 4, 5, 6, 9, 10, 11]), ('j2', 'south_2', [13, 14, 15, 16])],
               'north': [('j2', 'north_11', [0, 3, 6, 7, 8, 9, 10, 11, 12, 3, 2, 1, 16])]},
    'jj_nhin': {'west': [('j1', 'west_2', [0]), ('j2', 'west_11', [1]), ('j1', 'west_3', [1]), ('j1', 'west_2', [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])],
                'south': [('j1', 'south_1', [0]), ('j2', 'south_2', [2]), ('j1', 'south_1', [3]), ('j2', 'south_2', [7, 8, 9, 10, 11, 12, 13, 14, 15, 16])],
                'north': [('j2', 'north_11', [0, 3, 6, 7, 8, 9]), ('j2', 'north_2', [8, 11, 12, 13, 14, 15, 16])]},
    'jjj_nhin': {'west': [('j3a', 'west_1', [0, 1, 2, 3, 4, 5, 6]), ('j3b', 'west_2', [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])],
                 'south': [('j3a', 'south_11', [0, 1, 5, 6, 7, 8]), ('j3b', 'south_2', [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])],
                 'north': [('j3a', 'north_11', [0, 1, 2, 3, 4, 5, 6, 7]), ('j3b', 'north_1', [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])]},
    'k_nhin': {'west': [('k1', 'west_1', [0, 1, 2, 3, 4, 5, 6]), ('k2', 'west_12', [4, 5, 6, 7, 8, 9, 10, 11, 12])],
               'south': [('k1', 'south_11', [0, 1, 3, 4, 5, 6]), ('k2', 'south_3', [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])],
               'north': [('k1', 'north_11', [0, 1, 2, 3, 4, 5, 6]), ('k2', 'north_11', [1, 2, 4, 5, 6, 7, 8, 9, 10, 11, 12])]}}}

_r = lambda a, b: list(range(a, b + 1))
CHON['moc_cung_nu'] = {
    'j_nhin': {'west': [('j1', 'west_1', [0]), ('j2', 'west_11', [3]), ('j1', 'west_1', _r(2, 12))],
               'south': [('j1', 'south_3', [0]), ('j2', 'south_11', [3]), ('j1', 'south_3', [2, 3, 4, 6, 7, 8, 9, 10, 11, 12])],
               'north': [('j1', 'north_1', [0]), ('j2', 'north_11', [3]), ('j1', 'north_1', _r(1, 12))]},
    'jj_nhin': {'west': [('j2', 'west_11', [0, 3] + _r(6, 16))], 'south': [('j2', 'south_11', [0, 3, 4] + _r(6, 16))], 'north': [('j2', 'north_11', [0, 4] + _r(5, 16))]},
    'jjj_nhin': {'west': [('j3a', 'west_1', _r(0, 6)), ('j3b', 'west_1', _r(1, 12))],
                 'south': [('j3a', 'south_12', [0, 1, 2, 3, 7, 8]), ('j3b', 'south_3', _r(3, 12))],
                 'north': [('j3a', 'north_1', _r(0, 7)), ('j3b', 'north_1', _r(1, 12))]},
    'k_nhin': {'west': [('k1', 'west_1', _r(0, 7)), ('k2', 'west_2', _r(1, 12))],
               'south': [('k1', 'south_11', [0, 1, 3, 8]), ('k2', 'south_12', [0, 1, 3, 5, 7, 8, 9, 10, 11, 12])],
               'north': [('k1', 'north_1', [0, 3, 1, 2]), ('k2', 'north_2', [0] + _r(2, 12))]}}


def khoi_lon(a):
    import numpy as np; from scipy import ndimage
    x = np.array(a); l, n = ndimage.label(x[..., 3] > 0, structure=np.ones((3, 3)))
    if n > 1:
        z = ndimage.sum(x[..., 3] > 0, l, range(1, n + 1)); x[(l > 0) & (l != int(z.argmax()) + 1)] = 0
    return Image.fromarray(x)


def ghep(nv):
    """-> <nv>/<don>_nhin/sach/<east|south|north>/NN.png (tools/don_ghep.py đọc qua GHEP). Góc west lật lại thành east."""
    from PIL import ImageOps
    for don, hs in CHON[nv].items():
        for h, ds in hs.items():
            d = f'{G}{nv}/{don}/sach/{"east" if h == "west" else h}'; os.makedirs(d, exist_ok=True)
            for f in os.listdir(d): os.remove(f'{d}/{f}')
            i = 0
            for doan, ban, ks in ds:
                for k in ks:
                    a = khoi_lon(Image.open(f'{G}{nv}/nhin/{doan}/{ban}/{k:02d}.png').convert('RGBA'))
                    (ImageOps.mirror(a) if h == 'west' else a).save(f'{d}/{i:02d}.png'); i += 1
            print(don, h, i)


if __name__ == '__main__':
    if sys.argv[1] == 'ghep': ghep(sys.argv[2]); sys.exit()
    nv, ds = sys.argv[2], sys.argv[3].split(','); hs = sys.argv[4].split(',') if len(sys.argv) > 4 else ['west', 'south', 'north']
    bs = [int(x) for x in sys.argv[5].split(',')] if len(sys.argv) > 5 else [1, 2]
    with ThreadPoolExecutor(12) as ex: list(ex.map(lambda a: mot(nv, *a), [(d, h, b) for d in ds for h in hs for b in bs]))
