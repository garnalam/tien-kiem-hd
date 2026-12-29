"""Hiệu ứng chiêu 2 trượng nữ "Sóng Đóng Băng" (gen_ai/ket_qua/thuy/song_bang/). Không tự vẽ: khung bằng create_image_pixen, chuyển động bằng animate_image.
Sóng riêng mỗi hướng (bài học rồng trượng nam: không xoay/uốn ảnh nhìn ngang thành hướng khác). Mỗi hướng: cuộn (nước), đông (nước -> băng, giữ nguyên dáng), vỡ (từ khung băng cuối).
   python tools/vfx_song_bang.py khung [ten,...]          -> <ten>_<seed>.png
   python tools/vfx_song_bang.py dong ten:anh[:cuoi] ...  -> <ten>/NN.png"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vfx_hai_trieu as v
from concurrent.futures import ThreadPoolExecutor
v.K = K = 'gen_ai/ket_qua/thuy/song_bang/'; os.makedirs(K, exist_ok=True)
v.Y = ' Beautiful detailed pixel art game spell effect, layered, clear blue, cyan and white water with white foam, glowing highlights, no ground, no sea surface, no rocks, transparent background, nothing else.'
v.KHUNG = {
    'ngang': (208, 144, 'Side view of one big tall curling wave shaped like a crescent moon, rolling and crashing to the right, thick curling crest of white foam on top bending forward, spray flying.'),
    'truoc': (224, 144, 'Front view of one wide tall curling wave rushing toward the viewer, a wide curved wall of water bending forward like a crescent, white foam crest curling down toward the viewer, spray flying, seen slightly from above.'),
    'sau': (224, 144, 'Back view of one wide tall wave rushing away from the viewer, its smooth glossy back slope of water rising, white foam crest at the top curling forward away from the viewer, spray flying back, seen slightly from above.'),
}
_D = 'The wave freezes solid: starting from the bottom, clear pale blue ice with white frost spreads up through the whole wave until every part is frozen glassy ice with hanging icicles; the wave keeps exactly the same shape and place.'
_C = 'The wave stays in the same place and size; the water churns and rolls forward, the foam crest curls and sprays, seamless loop.'
_V = 'The frozen ice wave cracks all over with bright lines, then shatters into many sharp glittering ice shards that fly outward and fall, frost mist puffs, everything fades away.'
v.DONG = {}
for _h in ('ngang', 'truoc', 'sau'): v.DONG.update({_h + '_cuon': (8, _C), _h + '_dong': (12, _D), _h + '_vo': (10, _V)})
# lần 2 (19/12): _dong/_vo lần 1 chỉ thẫm màu / tan thành nước. Ảnh băng cùng dáng làm bằng tools/song_huong.py bang -> bang_<h>_0.png
_D2 = 'The water wave freezes into ice: white frost and pale ice spread quickly from the bottom up through the wave, icicles grow from the crest, ending exactly as the frozen ice wave of the last frame.'
_V2 = 'The frozen ice wave cracks with bright white lines all over, then bursts apart into many sharp glittering pale ice shards and ice chunks flying outward, frost dust puffs, the shards fall and fade away. Only ice, no water.'
for _h in ('ngang', 'truoc', 'sau'): v.DONG.update({_h + '_dong2': (12, _D2), _h + '_vo2': (10, _V2)})
# lần 3 (19/12, user chọn sóng kiểu 3 to hơn): k3_<h>.png (nước), bang_k3_<h>_0 / bang_k3_truocs14_0 (băng). animate_image nhận tối đa 256x256 mỗi khung -> thu nhỏ vừa 256 (<ten>_256.png), GIF phóng lại
for _h in ('ngang', 'truoc', 'sau'): v.DONG.update({'k3_' + _h + '_cuon': (8, _C), 'k3_' + _h + '_dong': (10, _D2), 'k3_' + _h + '_vo': (10, _V2)})

if __name__ == '__main__':
    if sys.argv[1] == 'khung':
        ts = sys.argv[2].split(',') if len(sys.argv) > 2 else list(v.KHUNG)
        with ThreadPoolExecutor(14) as ex: list(ex.map(lambda a: v.khung(*a), [(t, s) for t in ts for s in (51, 52)]))
    else:
        with ThreadPoolExecutor(8) as ex: list(ex.map(lambda a: v.dong(*a.split(':')), sys.argv[2:]))
