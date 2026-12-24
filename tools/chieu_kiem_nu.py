"""Chọn khung 5 chiêu (phím 1-5) của Kim kiếm nữ. python tools/chieu_kiem_nu.py [kn1_nhat_thiem]
1. Kim Quang Nhất Thiểm (kn1_nhat_thiem): nhón chân xoay một vòng, bật cao, bay ngang thân đâm tới như chim én, đáp bằng mũi chân;
   dải lụa vàng bện uốn theo đường bay, một nhịp sau tan ra thành đàn én vàng (gen_ai/ket_qua/kim/lua_kim). Nam: lướt thấp chém ngang, tia sét thẳng.
2. Mai Hoa Kiếm Vũ (kn2_mai_hoa): hạ thấp người quét kiếm sát đất, xoay dần lên, đứng một chân giơ kiếm lên trời, vẩy kiếm xuống;
   vòng hoa mai trắng viền vàng mọc theo đường kiếm, xoáy quanh người rồi bung (gen_ai/ket_qua/kim/mai_vu). Nam: năm nhát đâm nở năm đóa mai trước mặt.
3. Kiếm Khí Trảm (kn3_kiem_khi): bật nhẹ ra sau, chém chéo hai nhát trên không; hai lưỡi kiếm khí mảnh lượn hai bên rồi cắt chéo nhau ở
   mục tiêu, nở chữ X (gen_ai/ket_qua/kim/trang_doi). Nam: bổ một nhát nặng, ba lưỡi tỏa ra.
4. Ngự Kiếm Phi Tiên (kn4_ngu_kiem): phóng kiếm đi, tay không bắt quyết, người lơ lửng điều khiển; kiếm tự lượn xuyên địch 3 lượt rồi về tay
   (gen_ai/ket_qua/kim/kiem_bay). Nam: đứng lên kiếm lướt tới rồi cắm kiếm xuống đất.
5. Vạn Kiếm Quy Tông (kn5_van_kiem): dựng kiếm trước mặt, vuốt lưỡi kiếm tụ khí, rồi hất kiếm từ dưới lên trời; vòng sen vẽ trên đất ở chỗ địch,
   đóa sen khổng lồ cánh là lưỡi kiếm mọc lên, nở bung rồi vỡ (gen_ai/ket_qua/kim/sen_kiem). Nam: chỉ kiếm lên trời, chém xuống, kiếm trời rơi.
Đọc khung gốc lan<n> (vệt vung AI vẽ thêm đã nhờ PixelLab xoá: xoa_vet.py / xoa_vet_cat.py) -> ghi lan30. Python chỉ chọn khung và bỏ bụi rời."""
import os, json, sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
G = 'gen_ai/don_moi/kim_kiem/'; T8 = np.ones((3, 3)); RA = 30
BO = {'kn1_nhat_thiem': {'east': (1, [24, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 17, 18, 19, 20, 21, 22, 23, 24]),
                         'south': (3, [24, 1, 2, 3, 4, 6, 7, 8, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 24]),
                         'north': (5, [24, 1, 2, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24])},
      'kn2_mai_hoa': {'east': (1, [28, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 20, 21, 22, 23, 24, 25, 26, 27, 28]),
                      'south': (3, [28, 1, 3, 5, 6, 7, 8, 9, 10, 11, 12, 14, 16, 17, 18, 19, 20, 22, 23, 24, 25, 26, 27, 28]),
                      'north': (5, [28, 1, 5, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 20, 22, 23, 25, 26, 27, 28])},
      'kn3_kiem_khi': {'east': (1, [24, 1, 2, 3, 4, 5, 6, 8, 10, 11, 12, 13, 16, 17, 18, 19, 20, 21, 22, 23, 24]),
                       'south': (3, [24, 1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 16, 17, 18, 19, 20, 21, 22, 24]),
                       'north': (5, [24, 1, 2, 3, 4, 5, 6, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24])},
      'kn4_ngu_kiem': {'east': (2, [0, 1, 2, 3, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 25, 0]),
                       'south': (4, [0, 1, 3, 5, 6, 7, 8, 9, 11, 12, 13, 14, 15, 16, 20, 21, 22, 23, 24, 26, 27, 0]),
                       'north': (6, [0, 1, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 21, 22, 23, 24, 25, 1, 0])},
      'kn5_van_kiem': {'east': (1, [0, 1, 2, 4, 6, 8, 10, 11, 12, 13, 14, 15, 16, 17, 20, 21, 22, 23, 24, 25, 26, 27, 0]),
                       'south': (3, [0, 1, 2, 3, 4, 7, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 21, 22, 23, 24, 25, 26, 27, 0]),
                       'north': (5, [0, 1, 2, 3, 4, 5, 6, 7, 8, 13, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 0])}}
NANG = {('kn4_ngu_kiem', 'north'): [0, 0, 1, 3, 6, 8, 9, 10, 10, 9, 9, 8, 7, 6, 5, 3, 1, 0, 0]}      # nhấc người lơ lửng (hai hướng kia AI đã vẽ lơ lửng)


def lam(don):
    D = f'{G}{don}/'
    for h, (l, ks) in BO[don].items():
        q = f'{D}lan{RA}/{h}/'; os.makedirs(q, exist_ok=True); [os.remove(q + f) for f in os.listdir(q)]
        for n, k in enumerate(ks):
            dk, lk, k = (don, l, k) if isinstance(k, int) else (don, *k) if len(k) == 2 else k      # (lần, khung) hoặc (đòn, lần, khung) = mượn khung chỗ khác
            im = Image.open(f'{G}{dk}/lan{lk}/{h}/{k:02d}.png').convert('RGBA')
            if n == 0: co = im.size
            if im.size != co: W = Image.new('RGBA', co); W.paste(im, ((co[0] - im.width) // 2, (co[1] - im.height) // 2)); im = W      # hai lần khác cỡ khung: canh giữa cho khớp chỗ chân
            a = np.array(im); lb, s = nd.label(a[..., 3] > 0, T8); sz = nd.sum(lb > 0, lb, range(1, s + 1))
            for i in range(s):
                if sz[i] < max(sz): a[lb == i + 1] = 0
            a = np.roll(a, -NANG.get((don, h), [0] * 99)[n], 0)
            Image.fromarray(a).save(f'{q}{n:02d}.png')
    v = json.load(open(D + 'viec.json')); v['chon'] = {h: RA for h in BO[don]}; json.dump(v, open(D + 'viec.json', 'w'), indent=1)


if __name__ == '__main__': lam((sys.argv + ['kn1_nhat_thiem'])[1])
