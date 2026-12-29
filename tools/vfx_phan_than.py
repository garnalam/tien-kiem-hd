"""Hiệu ứng chiêu 4 phi tiêu nam Phân Thân (21/12). gen_ai/ket_qua/hoa/phan_than/. Không tự vẽ: khung gốc create_image_pro theo nét rồng lửa đao nam,
   chuyển động animate_image (vfx_hai_trieu.dong). PIXELLAB_KHOA=2 python tools/vfx_phan_than.py dong ten:anh.png ...
giao: bốn luồng lửa từ bốn người bện thành nút giữa bầy (điểm nhấn), rã: nút tuột ra cháy hết, vet: đuôi lửa sau tiêu, tan: phân thân tan thành lửa cuộn. p_sao (đứng yên) = chớp lúc bốn tiêu gặp nhau."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vfx_hai_trieu as v; from concurrent.futures import ThreadPoolExecutor
v.K = K = 'gen_ai/ket_qua/hoa/phan_than/'; os.makedirs(K, exist_ok=True)
v.DONG = {'giao': (8, 'The four woven streams of fire burn and flow inward toward the knot in the centre, flames licking and rippling along each arm, seamless loop, the shape and size stay the same.'),
          'ra': (8, 'The knot in the centre comes undone: the four streams of fire tear apart into smaller flames and burn out into glowing embers and sparks that fade until nothing is left.'),
          'vet': (8, 'The comet of fire flies fast to the right in place, its long silky flame tail streaming and rippling behind it, seamless loop, same size and position.'),
          'tan': (8, 'The swirling column of fire rises and twists upward, breaking into flame wisps and glowing sparks that fly up and fade until nothing is left.')}

if __name__ == '__main__':
    with ThreadPoolExecutor(10) as ex: list(ex.map(lambda a: v.dong(*a.split(':')), sys.argv[2:]))
