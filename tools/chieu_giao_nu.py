"""Chọn khung 5 chiêu (phím 1-5) của Kim giáo nữ. python tools/chieu_giao_nu.py [kn1_xuyen_van]
1. Long Thương Xuyên Vân (kn1_xuyen_van): chống giáo tung người lộn ngược lên không, lộn nghiêng một vòng, dang đôi cánh hạc lượn một nhịp rồi lao xuống
   quỳ đâm; cánh đập một cái quạt gió, rã thành lông vũ (gen_ai/ket_qua/kim/canh_hac). Nam: hạ tấn phóng thẳng sát đất xuyên ba vòng mây.
2. Bách Điểm Thương Ảnh (kn2_thuong_lam): múa giáo quanh người rồi gác ngang vai, đuôi công lông giáo bạc xòe sau lưng; vung giáo một vòng thì lông công
   bắn tỏa ra trước thành hình quạt (gen_ai/ket_qua/kim/long_cong). Nam: dộng cán xuống đất, bóng giáo mọc từ đất lên.
3. Phi Long Hồi Thương (kn3_hoi_thuong): hồi mã thương, giả lui rồi xoay người đâm ngược; ưng bạc lao ra từ mũi giáo cào hai lượt, rồi ưng nhỏ bay về đậu tay
   (gen_ai/ket_qua/kim/ung_bac). Nam: phóng giáo hóa rồng bay đi rồi về. lan21/east/08 = lan1 bỏ vệt thẳng sau cán.
4. Thiên Thương Trụy (kn4_thien_truy): hất giáo xoay bằng chân rồi đứng một chân chỉ giáo lên trời gọi đàn nhạn; nhạn bạc bay thành chữ V, chém giáo xuống thì
   từng con khép cánh hóa thành giáo rơi cắm xuống đất, rồi vỡ thành lông vũ (gen_ai/ket_qua/kim/lac_nhan). Nam: tự mình bay lên trời rồi lao xuống.
5. Kim Phượng Phá Thiên (kn5_kim_phuong): hạ thấp người, ngửa lòng bàn tay lên trời; lông vũ xoáy lên tụ thành phượng hoàng vàng vỗ cánh trên đầu, phóng giáo thì phượng
   bổ xuống, khép cánh rồi bung cánh ánh sáng, vỡ thành mưa lông vũ (gen_ai/ket_qua/kim/kim_phuong). Nam: rồng trồi từ đất, húc rồi vút lên trời.
Đọc khung gốc lan<n> -> ghi lan30. Python chỉ chọn khung và bỏ bụi rời."""
import sys; sys.path.insert(0, 'tools')
import chieu_kiem_nu as c
c.G = 'gen_ai/don_moi/kim_giao_nu/'; c.NANG = {}
c.BO = {'kn1_xuyen_van': {'east': (2, [*range(14), 15, 16, 17, 18, 19, 20, 24, 25, 26, 27, 0]),
                          'south': (4, [0, 1, 2, 3, 4, 5, 6, 7, *[(12, k) for k in (1, 2, 3, 4, 5, 6)], (8, 7), (8, 8), (8, 9), (8, 10), 16, 17, 18, 19, 24, 25, 26, 27, 0]),
                          'north': (6, [0, 1, 2, 4, 5, 6, 7, *[(13, k) for k in (3, 4, 5, 6, 7, 8)], 11, 12, 13, 14, 15, 16, 17, 24, 25, 26, 27, 0])},
        'kn2_thuong_lam': {'east': (1, [*range(27), 27, 0]),
                           'south': (4, [*range(10), *[(10, k) for k in range(1, 13)], *[(11, k) for k in range(1, 8)], (7, 18), (7, 19), 0]),
                           'north': (6, [0, *range(4, 18), *[(13, k) for k in range(1, 9)], (5, 25), (5, 26), 0])},
        'kn3_hoi_thuong': {'east': (1, [*range(7), (21, 8), *range(9, 28), 0]),
                           'south': (4, [*range(6), *range(7, 14), *range(15, 27), 0]),
                           'north': (6, [*range(4), (5, 8), *range(6, 28), 0])},
        'kn4_thien_truy': {'east': (1, [*range(28), 0]),
                           'south': (3, [0, 1, 3, 4, 5, 6, *range(8, 28), 0]),
                           'north': (5, [*range(28), 0])},
        'kn5_kim_phuong': {'east': (1, [*range(12), *range(13, 28), 0]), 'south': (3, [*range(28), 0]), 'north': (5, [*range(28), 0])}}
if __name__ == '__main__': c.lam((sys.argv + ['kn1_xuyen_van'])[1])
