"""Hiệu ứng chiêu 5 quạt nam Trận Trên Boong (19/12). gen_ai/ket_qua/thuy/thuyen/. Không tự vẽ: create_image_pixen + animate_image.
Thuyền nước là SÀN ĐẤU: boong phải trống, rộng; cột buồm ở đuôi. ngang = mũi quay phải, xuong = mũi về phía người xem, len = mũi lên trên (nhìn từ đuôi).
   python tools/vfx_thuyen.py khung [ten,...] [seed,...]   |   dong ten:anh.png[:cuoi.png] ..."""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vfx_hai_trieu as v
v.K = 'gen_ai/ket_qua/thuy/thuyen/'; os.makedirs(v.K, exist_ok=True)
v.Y = ' Beautiful clean detailed pixel art game sprite, transparent background, nothing else. No people, no cargo, no land, no text.'
_B = ' The whole boat is made of magical sea water: glossy deep blue and turquoise flowing water shaped into planks, bright white foam edges on the rails, small glints of light. Only a little white foam touches the bottom of the hull.'
v.KHUNG = {
    'ngang': (384, 168, 'Side view seen slightly from above of a long low Chinese pirate junk boat, the bow pointing right. The deck is long, flat, wide and completely EMPTY like a stage, clearly visible from above between the far rail and the low near rail. One short mast with one ribbed battened sail stands at the very back end on the left.' + _B),
    'xuong': (208, 312, 'Game boat seen from a high three-quarter camera, the boat points straight DOWN toward the viewer: the pointed carved bow is at the bottom of the picture, the stern at the top. A long Chinese pirate junk boat with a long flat wide completely EMPTY deck like a stage, low rails on the left and right side. One short mast with one ribbed battened sail stands at the stern at the very top.' + _B),
    'len': (208, 312, 'Game boat seen from a high three-quarter camera from behind, the boat points straight UP away from the viewer: the pointed bow is at the top of the picture, the flat carved stern at the bottom. A long Chinese pirate junk boat with a long flat wide completely EMPTY deck like a stage, low rails on the left and right side. No mast and no sail.' + _B),
    'toe': (320, 144, 'A wide ring-shaped splash of sea water bursting up from the ground, many thin water crowns and white foam drops thrown up and outward, low and wide, hollow in the middle.'),
}
_L = 'The boat stays in exactly the same place, size and shape, the deck stays empty; only the water it is made of shimmers and flows along the planks, white foam ripples at the hull{}, seamless loop.'
v.DONG = {'ngang': (8, _L.format(' and the sail flutters softly')), 'xuong': (8, _L.format(' and the sail flutters softly')), 'len': (8, _L.format('')),      # chọn ngang_12, xuong_12, len_11 (cùng bộ xanh)
          'toe': (8, 'The splash bursts up quickly, the water crowns rise, curl over and fall apart into drops, then everything fades away completely.')}
v.KHUNG['toe2'] = (256, 144, v.KHUNG['toe'][2] + ' Water only, no square background, no flat sea surface.'); v.DONG['toe2'] = v.DONG['toe']; v.DONG['quat'] = (8, 'The giant water fan sweeps and then breaks apart: its water leaf bursts into splashes, drops and white foam flying to the right, until everything fades away completely.'); v.DONG['quat2'] = v.DONG['quat']      # chọn quat_202: nan đen giống quạt thật
for _t in ('ngang', 'xuong', 'len'): v.DONG[_t + '_tan'] = (8, 'The magical water boat collapses: its planks, rails and deck turn back into splashing sea water, the shape breaks into bright splashes, drops and white foam that spread outward and fall, until everything fades away completely and the picture is empty.')
v.DONG['ngang_tan2'] = (8, 'Everything in the picture at once bursts into sea water: the sail, the mast, the cabin, the rails, the hull and the deck all explode into big white foam splashes and bright turquoise drops flying outward, no solid planks remain, then the drops fall and fade until the picture is completely empty.')      # bản ngang_tan: nửa đuôi không tan
_V = ' Flat deep blue and turquoise rushing sea water with many thin white foam streaks, ragged open foam edge that dissolves into small drops, no boat, no waves standing up, no round ripple rings, no ground.'      # mặt nước dưới thân thuyền
v.KHUNG['vung'] = (384, 168, 'A long flat patch of shallow sea water lying on the ground, seen from a high three-quarter camera, stretched from left to right, pointed at the right end like the bow wave of a ship and trailing off into foam streaks at the left end.' + _V)
v.KHUNG['vungd'] = (208, 312, 'A long flat patch of shallow sea water lying on the ground, seen from a high three-quarter camera, stretched from top to bottom, pointed at the bottom end like the bow wave of a ship and trailing off into foam streaks at the top end.' + _V)
v.DONG['vung'] = (8, 'The water keeps exactly the same place and outline while its white foam streaks rush quickly to the left, seamless loop.'); v.DONG['vungd'] = (8, 'The water keeps exactly the same place and outline while its white foam streaks rush quickly upward, seamless loop.')

def dong2(ten, anh):
    """Ảnh lớn hơn 256: cho chạy hai nửa chồng nhau rồi trộn lấm tấm ở đoạn chồng."""
    import numpy as np; from PIL import Image; from concurrent.futures import ThreadPoolExecutor
    a = Image.open(v.K + anh).convert('RGBA'); W, H = a.size; doc = H > W; L = max(W, H); V = []
    for i, d in enumerate((0, L - 256)):
        t = f'{ten}_n{i}'; a.crop((0, d, W, d + 256) if doc else (d, 0, d + 256, H)).save(f'{v.K}{t}.png'); v.DONG[t] = v.DONG[ten]; V.append((t, t + '.png', t + '.png') if ten in ('ngang', 'xuong', 'len', 'vung') else (t, t + '.png'))
    def nua(q):
        for _ in range(40):      # máy vẽ nhận tối đa 20 việc: đầy thì đợi rồi thử lại
            if os.path.exists(f'{v.K}{q[0]}/{v.DONG[ten][0]:02d}.png'): return
            v.dong(*q); time.sleep(0 if os.path.exists(f'{v.K}{q[0]}/{v.DONG[ten][0]:02d}.png') else 12)
    with ThreadPoolExecutor(2) as ex: list(ex.map(nua, V))
    g0, g1 = L - 256, 256; r = np.random.RandomState(3).uniform(0, 1, (H, W)); k = np.arange(L); m = np.clip((k - (g0 + g1) / 2) / 48 + .5, 0, 1); m = m[:, None] if doc else m[None, :]; sau = r < m
    os.makedirs(v.K + ten, exist_ok=True)
    from scipy import ndimage; vien = ndimage.binary_dilation(np.array(a)[..., 3] > 0, iterations=3) if ten in ('ngang', 'xuong', 'len', 'vung') else np.ones((H, W), bool)      # chỉ giữ trong viền thuyền gốc: bỏ vệt trắng lạc
    for f in range(v.DONG[ten][0] + 1):
        o = []
        for i, d in enumerate((0, L - 256)): b = Image.new('RGBA', (W, H)); b.paste(Image.open(f'{v.K}{ten}_n{i}/{f:02d}.png').convert('RGBA'), (0, d) if doc else (d, 0)); o.append(np.array(b))
        z = np.where(sau[..., None], o[1], o[0]); z[~vien] = 0; Image.fromarray(z).save(f'{v.K}{ten}/{f:02d}.png')
    print(ten, 'ghép xong', flush=True)


if __name__ == '__main__':
    from concurrent.futures import ThreadPoolExecutor
    if sys.argv[1] == 'khung':
        ts = sys.argv[2].split(',') if len(sys.argv) > 2 else list(v.KHUNG); bs = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else [11, 12, 13, 14]
        with ThreadPoolExecutor(8) as ex: list(ex.map(lambda a: v.khung(*a), [(t, s) for t in ts for s in bs]))
    elif sys.argv[1] == 'dong2':
        with ThreadPoolExecutor(3) as ex: list(ex.map(lambda a: dong2(*a.split(':')), sys.argv[2:]))
    else:
        with ThreadPoolExecutor(7) as ex: list(ex.map(lambda a: v.dong(*a.split(':')), sys.argv[2:]))
