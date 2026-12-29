"""5 chiêu (phím 1-5) của Thổ rìu nam Nghiêm Thạch: tạo dáng, gen chuyển động, chọn khung. Dùng lại máy của trượng nam (tools/chieu_truong_nam.py), chỉ đổi nhân vật, dáng, lời.
Truyện: docs/truyen_nhan_vat/vung_tho.md: mỗi ngày chỉ được bổ một nhát, nên anh đứng nhìn rất lâu rồi mới bổ. Ý chiêu: gen_ai/tong_hop/riu_nam_bo5_phac6.png (user chọn ý 1-6 ngày 22/12).
   python tools/chieu_riu_nam.py dang nhinN,gioN,boN [ảnh xem]   |   gen kn1_xem_van a,b [hướng] [bản]   |   bang kn1_xem_van a <ảnh>   |   kn1_xem_van
1. Xem Vân (kn1_xem_van, user "Làm 1 trước đi" 22/12): gỡ rìu sau lưng chống đầu rìu xuống đất, hai tay chồng lên đầu cán, đứng nhìn rất lâu (vân sáng hiện dần trên thân từng con quái),
   rồi giơ rìu lên một nhát bổ thẳng xuống đất trước mặt: con nào cũng tách đôi theo đường vân của nó. dang/the = Cam_riu (st_2fb29f72/dl/Cam_riu/rotations), không phải goc_* (goc đeo rìu sau lưng).
   Bản dựng Xem Vân bị chê "quá quê mùa" 22/12 -> phác lần 7 (riu_nam_bo5_phac7.png), user chọn B Trọng Sơn.
1. Trọng Sơn (kn1_trong_son, 22/12): từ từ nâng rìu như nâng cả quả núi (a), giữ trên cao, tóc và áo choàng nổi lên vì trọng lực đảo (b); đá thiên thạch và cả bầy quái nổi lơ lửng;
   rồi nện rìu xuống (c = đoạn d của Xem Vân), giữ thế (d = e cũ), đứng dậy (e = f cũ): cột trọng lực tím ập xuống đè bẹp tất cả.
Chạy với PIXELLAB_KHOA=2."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chieu_truong_nam as m
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
ai = m.ai; HU = ('east', 'south', 'north')
m.G = 'gen_ai/don_moi/tho_riu/'; m.GOC = open(m.G + 'riu2_id.txt').read().strip()[:36]      # nhân vật trên khóa phụ: nhập nguyên 8 hướng Cam_riu (đứng cầm rìu chéo trước người, dáng đầu các đòn J); m.THE = {}; m.TU = {}
m.GIU = (' Same young man, same face, long dark auburn hair in a high ponytail, gold headband, thick cream fur collar, golden and brown plate armour, olive green soldier cloak, same body size. '
         'Exactly one battle axe, the same one: long dark wooden handle with gold bands and a gold pommel, one big double-bladed steel head with an engraved centre, same size as before. Nothing on his back. Empty background, no effects.')
_T = (' The axe is big and heavy exactly like when he holds it across his body: the handle is as long as he is tall and the double-bladed steel head is as wide as his shoulders.'
      ' The whole axe from pommel to blades is completely inside the picture with empty margin, face uncovered, calm and dignified.')      # bản 1 (dang/*_v1): rìu lúc chống nhỏ hẳn đi, bổ ngang không chạm đất, giơ rìu che mặt
m.DANG = {
    'nhinN': 'Standing perfectly still and patient like a stone cutter studying a rock: feet apart and firmly planted, the big double-bladed axe standing upright in front of him with its steel head resting on the ground between his feet, '
             'both hands stacked on top of the end of the long handle at chest height, chin slightly lowered, eyes narrowed and focused far ahead, cloak hanging still.' + _T,
    'gioN': 'Raising the axe for one single overhead chop: standing tall, feet apart, weight on the back leg, both hands gripping the end of the long handle above his right shoulder, '
            'the double-bladed axe head high up behind his head and shoulder, his arms and the handle never in front of his face, his face fully visible, eyes fixed forward, cloak lifting.' + _T,
    'boN': 'The frozen end of one single mighty downward chop that split the ground: deep low lunge, front knee bent, back leg straight, upper body bent forward, both arms extended down in front of him holding the long handle, '
           'the handle slants steeply down from his hands to the ground, the double-bladed axe head buried in the ground just ahead of his front foot, lower than his knees, head lowered, ponytail and cloak swinging forward.' + _T,
}
# chiêu 2 Tứ Diện Phủ (user chọn 23/12, bảng riu_nam_chieu2_phac3.png): dùng đủ bốn phần cây rìu vào bốn con quanh mình
_D = {'thuc': 'Ramming the metal pommel at the end of the long axe handle straight BACKWARD behind him without turning around: both hands on the middle of the handle, the axe head pointing forward and up in front of him, '
              'the handle end jabbing out behind his back hip, elbows driving back, eyes still looking forward, strong stable stance.',
      'tat': 'Swinging the axe sideways like a shield bash: body twisted hard toward his left side, both hands on the handle, the broad FLAT side of the double steel blade swung out to his left at head height, facing outward like a slap, '
             'front foot stepping left, face visible, cloak swinging.',
      'moc': 'Hooking low to his right side: deep crouch on bent knees, body turned to his right, reaching the axe out low near the ground to his right, the hooked lower corner of the blade at ankle height, '
             'both arms pulling the handle back toward himself as if yanking something off its feet, face visible.'}
m.DANG.update({k + 'S': v + _T for k, v in _D.items()}); m.DANG.update({k + 'S2': 'Powerful martial arts move. ' + v + _T for k, v in _D.items()})
m.MAT = {'east': 'His face stays in side profile looking to the right.', 'south': 'He faces the viewer, his face is never covered.', 'north': 'Seen from behind, his face is not visible.'}
m.NGUOI = 'a chibi young warrior with long dark auburn hair in a high ponytail, gold headband, cream fur collar, golden armour, olive green cloak, holding one big double-bladed battle axe'
m.SACH = 'There is exactly one axe, always the same size and shape. Only his body, clothes, hair and axe exist: no light arcs, no trail, no smear, no dust, no ground, empty background.'
_N = 'He stays at the same spot in the picture, no ground is drawn, no motion lines. '
_E = {'east': ' He keeps facing right.', 'south': ' He keeps facing the viewer.', 'north': ' Seen only from behind the whole time, his face is never visible.'}
_C = 'Slow motion at constant slow speed, the axe moves only a little and evenly in every frame, every frame is a clean sharp pose, no smear, no swoosh. '
m.DOAN = {}; m.RIENG = {}
_D1 = {'a': ('the', 'nhinN', 12, 'he lowers the axe he holds across his body and sets it down upright in front of him, its steel head resting on the ground between his feet, both hands stacked on top of the handle.'),
       'b': ('nhinN', 'nhinN', 8, 'he stands perfectly still like a statue, staring ahead and breathing slowly; only his ponytail and the hem of his cloak sway softly in the wind.'),
       'c': ('nhinN', 'gioN', 8, 'he slowly lifts the axe from the ground and raises it with both hands high above and behind his head, shifting his weight onto the back leg.'),
       'd': ('gioN', 'boN', 8, 'he brings the raised axe down in one single straight downward chop in front of him, stepping into a deep lunge, until the axe head meets the ground before his front foot.'),
       'e': ('boN', 'boN', 8, 'he stays perfectly still in the low lunge with the axe head on the ground, only his ponytail and cloak settle and sway.'),
       'f': ('boN', 'the', 12, 'he slowly straightens up from the lunge, lifts the axe from the ground and returns to his ready stance holding the axe diagonally across his body.')}
for _d, (_a, _b, _n, _x) in _D1.items():
    m.DOAN[('kn1_xem_van', _d)] = (_a, _b, _n, [])
    for _h in HU: m.RIENG[('kn1_xem_van', _d, _h)] = [_N + _x + _E[_h], _N + _C + _x + _E[_h]]
_D2 = {'a': ('the', 'gioN', 12, 'very slowly and with great effort he raises the axe from across his body up high above and behind his head with both hands, as if lifting something as heavy as a mountain, steady and even.'),
       'b': ('gioN', 'gioN', 8, 'he holds the axe high above his head perfectly still, as heavy as a mountain, his arms trembling very slightly; his ponytail and the hem of his cloak slowly float upward as if gravity had turned upside down.')}
for _d, (_a, _b, _n, _x) in _D2.items():
    m.DOAN[('kn1_trong_son', _d)] = (_a, _b, _n, [])
    for _h in HU: m.RIENG[('kn1_trong_son', _d, _h)] = [_N + _x + _E[_h], _N + _C + _x + _E[_h]]
for _d, _c in (('c', 'd'), ('d', 'e'), ('e', 'f')): m.DOAN[('kn1_trong_son', _d)] = m.DOAN[('kn1_xem_van', _c)]      # nện, giữ, đứng dậy: dùng lại đoạn của Xem Vân (chép thư mục)
# Tứ Diện Phủ: dáng chọn thucS, tatS, mocS (bộ 1, đúng phía cả ba hướng); chặt, giữ, đứng dậy dùng lại đoạn d, e, f của Xem Vân
_D3 = {'a': ('the', 'thucS', 8, 'quick and sharp: he flips the axe so its head points forward and rams the metal pommel at the end of the handle straight backward behind him without turning around.'),
       'b': ('thucS', 'tatS', 8, 'he spins the long axe in his hands and swings the broad flat side of the blade hard to his left side like a slap.'),
       'c': ('tatS', 'mocS', 8, 'he drops into a deep crouch and sweeps the axe low to his right side, hooking with the lower corner of the blade at ankle height and yanking it back toward himself.'),
       'd': ('mocS', 'gioN', 8, 'he springs up from the crouch and lifts the axe high above and behind his head with both hands, ready for one chop.')}
for _d, (_a, _b, _n, _x) in _D3.items():
    m.DOAN[('kn2_tu_dien', _d)] = (_a, _b, _n, [])
    for _h in HU: m.RIENG[('kn2_tu_dien', _d, _h)] = [_N + _x + _E[_h], _N + _C + _x + _E[_h]]
for _d, _c in (('e', 'd'), ('f', 'e'), ('g', 'f')): m.DOAN[('kn2_tu_dien', _d)] = m.DOAN[('kn1_xem_van', _c)]


def lam(don, bo):      # bo[h] = [(đoạn, bản, [khung])] -> lan30; thêm ảnh gốc đầu cuối
    mo_ = lambda p: Image.open(p).convert('RGBA')
    for h, b in bo.items():
        ra = f'{m.G}{don}/lan30/{h}'; os.makedirs(ra, exist_ok=True); [os.remove(f'{ra}/{f}') for f in os.listdir(ra)]
        L = [mo_(m.o_lon('the', h))] + [mo_(f'{m.G}{don}/doan/{d}/{v}/{k:02d}.png') for d, v, ks in b for k in ks] + [mo_(m.o_lon('the', h))]
        for i, a in enumerate(L): m.cn.khoi_lon(a).save(f'{ra}/{i:03d}.png')
        print(h, len(L))


BO = {}
# Xem Vân (22/12): b hướng lên bản 11 quay ngang -> 12; e hướng lên cả hai bản quay ngang -> giữ khung cuối đoạn d; e hướng xuống bản 11 quay ngang -> 12. Bỏ khung AI vẽ vòng/vệt vung (a 11-12 khung 1-3 có vòng trắng, d khung 2 vệt cung, f khung 1-3 vệt vàng)
_G = list(range(9))
BO['kn1_xem_van'] = {'east': [('a', 'east_11', [1, 2, 4, 5, 7, 9]), ('b', 'east_11', _G + _G[::-1] + _G), ('c', 'east_11', [1, 2, 3, 4, 5, 6, 7, 8]), ('d', 'east_11', [1, 3, 4, 5, 6, 7, 8]),
                                ('e', 'east_11', _G), ('f', 'east_11', [2, 4, 6, 7, 8, 10, 12])],
                     'south': [('a', 'south_11', [1, 2, 3, 4, 6, 8]), ('b', 'south_11', _G + _G[::-1] + _G), ('c', 'south_11', [1, 2, 3, 4, 5, 6, 7, 8]), ('d', 'south_11', [1, 2, 3, 5, 6, 7, 8]),
                               ('e', 'south_12', _G), ('f', 'south_11', [4, 5, 6, 7, 8, 10, 12])],
                     'north': [('a', 'north_11', [1, 3, 4, 5, 7, 9]), ('b', 'north_12', _G + _G[::-1] + _G), ('c', 'north_11', [1, 2, 3, 4, 5, 6, 7, 8]), ('d', 'north_11', [1, 3, 4, 5, 6, 7, 8]),
                               ('d', 'north_11', [6, 7, 8, 8, 8, 8, 8, 8, 8]), ('f', 'north_11', [3, 5, 7, 8, 9, 10, 12])]}
# Trọng Sơn (22/12): đoạn a, b mọi bản đều sạch; c d e chọn như Xem Vân (d, e, f cũ)
_X = BO['kn1_xem_van']
BO['kn1_trong_son'] = {h: [('a', h + '_11', list(range(1, 13))), ('b', h + '_11', _G[1:] + _G[::-1][1:])] + [(n, v, ks) for n, (_, v, ks) in zip('cde', _X[h][3:])] for h in HU}
# Tứ Diện Phủ (23/12): bỏ khung AI vẽ vệt vung trắng/vàng, vòng, bụi, và khung hướng lên lộ mặt; chỗ vung có vệt vàng riêng (vfx_tu_dien) phủ lên. e f g = chặt, giữ, đứng dậy như Xem Vân d e f
BO['kn2_tu_dien'] = {'east': [('a', 'east_11', [1, 2, 6, 7, 8]), ('b', 'east_12', [1, 5, 6, 7, 8]), ('c', 'east_11', [5, 6, 7, 8]), ('d', 'east_11', [1, 4, 5, 6, 7, 8])],
                     'south': [('a', 'south_11', [1, 2, 3, 7, 8]), ('b', 'south_11', [1, 2, 6, 7, 8]), ('c', 'south_11', [1, 2, 6, 7, 8]), ('d', 'south_11', [4, 5, 6, 7, 8])],
                     'north': [('a', 'north_12', [4, 5, 6, 7, 8]), ('b', 'north_12', [1, 5, 6, 7, 8]), ('c', 'north_11', [1, 7, 8]), ('d', 'north_12', [4, 5, 6, 7, 8])]}
for _h in HU: BO['kn2_tu_dien'][_h] += [('e',) + _X[_h][3][1:], ('f', _X[_h][4][1], _X[_h][4][2]) if _h != 'north' else ('e', 'north_11', [6, 7, 8, 8, 8, 8, 8, 8, 8]), ('g',) + _X[_h][5][1:]]
if __name__ == '__main__':
    a = sys.argv
    if a[1] == 'gen':
        don, ds = a[2], a[3].split(','); hs = a[4].split(',') if len(a) > 4 else list(HU); bs = [int(x) for x in a[5].split(',')] if len(a) > 5 else [11, 12]
        with ThreadPoolExecutor(16) as ex: list(ex.map(lambda v: m.mot(don, *v), [(d, h, b) for d in ds for h in hs for b in bs]))
    elif a[1] == 'bang': m.bang(a[2], a[3], a[4])
    elif a[1] == 'dang':
        ds = a[2].split(',')
        with ThreadPoolExecutor(6) as ex: list(ex.map(m.dang, ds))
        if len(a) > 3: m.xem_dang(ds, a[3])
    else: lam(a[1], BO[a[1]])
