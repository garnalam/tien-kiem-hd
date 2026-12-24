"""Chọn khung 5 chiêu (phím 1-5) của Kim giáo nam. python tools/chieu_giao_nam.py [kn1_xuyen_van]
1. Long Thương Xuyên Vân (kn1_xuyen_van): múa giáo một vòng, hạ tấn lặng một nhịp, phóng người đâm thẳng một đường dài; ba vòng mây mở ra trên đường,
   mũi giáo xuyên qua vòng nào vòng đó bung thành cuộn mây (gen_ai/ket_qua/kim/xuyen_van).
2. Bách Điểm Thương Ảnh (kn2_thuong_lam): xoay giáo trên đầu, dộng cán xuống đất, đẩy một tay tới; bóng giáo mọc từ đất lên ba đợt, càng xa càng cao,
   đợt cuối tan thành bụi vàng (gen_ai/ket_qua/kim/thuong_lam). Không đâm liên hồi vì K đã là đâm liên hồi.
3. Phi Long Hồi Thương (kn3_hoi_thuong): ngả người phóng giáo như ném lao, giáo bay thẳng có dải gió quấn, tới cuối đường xoay tít trong xoáy gió
   rồi lượn vòng bay về tay (gen_ai/ket_qua/kim/giao_bay). Kiếm nữ chiêu 4 là lơ lửng điều khiển kiếm; chiêu này đứng đất, ném rồi bắt.
4. Thiên Thương Trụy (kn4_thien_truy): nhún người phóng vút khỏi màn hình, vòng ngắm hiện trên đất, rồi lao đầu xuống như sao băng, quỳ cắm giáo giữa
   vương miện lưỡi sáng (gen_ai/ket_qua/kim/thien_truy). JJJ chỉ là nhảy thấp bổ giáo.
5. Kim Long Phá Thiên (kn5_kim_long): giơ ngang giáo quá đầu gọi rồng, rồng vàng trồi lên từ vòng mây quấn quanh người, chĩa giáo thì rồng lao sát đất
   húc vào địch rồi vút lên trời, vảy vàng rơi (gen_ai/ket_qua/kim/kim_long).
Đọc khung gốc lan<n> -> ghi lan30. Python chỉ chọn khung và bỏ bụi rời."""
import sys; sys.path.insert(0, 'tools')
import chieu_kiem_nu as c
c.G = 'gen_ai/don_moi/kim_giao/'; c.NANG = {}
c.BO = {'kn1_xuyen_van': {'east': (1, [0, 1, 2, 4, 5, 6, 8, 9, 10, 11, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 0]),
                          'south': (3, [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 0]),
                          'north': (5, [0, 1, 2, 3, 4, 5, 6, 8, 9, 10, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 0])},
        'kn2_thuong_lam': {'east': (1, [*range(20), 25, 26, 27, 0]), 'south': (3, [*range(22), 25, 26, 27, 0]), 'north': (5, [*range(21), 25, 26, 27, 0])},
        'kn3_hoi_thuong': {'east': (1, [0, 1, 2, 3, 4, 5, 6, *range(8, 20), 21, 22, 23, 24, 25, 26, 27, 0]), 'south': (3, [0, 2, 3, 4, 5, 6, 7, 8, *range(10, 22), 23, 24, 25, 26, 27, 0]),
                           'north': (5, [0, 1, 2, 3, 4, 5, 6, 7, 8, *range(11, 21), 22, 23, 24, 25, 26, 27, 0])},
        'kn4_thien_truy': {'east': (1, [*range(10), *range(12, 28), 0]), 'south': (3, [*range(10), *range(13, 18), *[(4, k) for k in (14, 15, 16, 17, 18, 19, 20, 21, 22, 24, 25, 26, 27)], 0]),
                           'north': (5, [0, 1, 3, 4, 5, 6, 8, 9, 10, 11, *range(14, 19), *[(7, k) for k in (4, 5, 6, 7, 8, 9, 10, 11, 12, 15, 16, 17, 18, 19)], 0])},
        'kn5_kim_long': {'east': (2, [*range(13), *range(16, 28), 0]), 'south': (4, [*range(15), *range(16, 28), 0]), 'north': (6, [*range(12), *[('kn1_xuyen_van', 5, k) for k in (13, 15, 16, 17, 18, 19, 18, 17, 18, 19, 20, 21, 22, 23)], 0])}}
if __name__ == '__main__': c.lam((sys.argv + ['kn1_xuyen_van'])[1])
