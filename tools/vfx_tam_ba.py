"""Hiệu ứng chiêu 3 phi tiêu nam Tam Ba Hỏa Ấn (21/12). gen_ai/ket_qua/hoa/tam_ba/. Không tự vẽ: khung gốc là hình bảng phác đã duyệt
   (gen_ai/ket_qua/hoa/phac_c3b, create_image_pro theo nét rồng lửa đao nam), chuyển động animate_image (vfx_hai_trieu.dong).
   python tools/vfx_tam_ba.py dong ten:anh.png ...
tomoe: một dấu phẩy lửa (mỗi nhát chém để lại một), tam_ba: ấn ba dấu phẩy khổng lồ (quay bằng xoay hình trong GIF), tan: ấn vỡ thành tàn lửa."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vfx_hai_trieu as v; from concurrent.futures import ThreadPoolExecutor
v.K = K = 'gen_ai/ket_qua/hoa/tam_ba/'; os.makedirs(K, exist_ok=True)
v.DONG = {'tomoe': (8, 'The comma shaped swirl of fire burns and flickers in place, its flame tail curling and rippling, seamless loop, the shape and size stay the same.'),
          'tam_ba': (8, 'The three comma flames of fire flicker and ripple in place, flames licking along their curling tails, glowing cores pulsing softly, seamless loop, the round shape and size stay the same.'),
          'tan': (8, 'The fire emblem bursts apart: the three flames tear loose from the circle and fly outward in curling streams, breaking into smaller flames.'),
          'tan2': (8, 'The scattered flames fly further outward and burn out, thinning into many small glowing embers and sparks that fade until nothing is left.')}

if __name__ == '__main__':
    with ThreadPoolExecutor(10) as ex: list(ex.map(lambda a: v.dong(*a.split(':')), sys.argv[2:]))
