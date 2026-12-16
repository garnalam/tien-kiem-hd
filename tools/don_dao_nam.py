"""Chọn khung đòn Đại đao nam (làm lại 15/12). python tools/don_dao_nam.py [j_quet]
J (j_quet): kéo đao thấp ra sau, dồn cả người quét ngang một vòng rộng, dải lửa mảnh theo lưỡi đao.
Đọc khung gốc lan<n> -> ghi lan30 (khung được chọn, bỏ vụn rời). Khung gốc không bị sửa."""
import os, json, sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
G = 'gen_ai/don_moi/hoa_dai_dao/'; T8 = np.ones((3, 3)); RA = 30
# đòn -> hướng -> (lần gen, [khung], khung cuối còn được có lửa rời). Khung 0 = thế đứng (canh chân)
BO = {'j_quet': {'east': (2, [24, 1, 2, 3, 5, 6, 7, 8, 9, 10, 11, 12, 14, 17, 20, 21, 22, 23, 24], 9),
                 'south': (4, [24, 1, 2, 3, 5, 6, 7, 8, 9, 10, 11, 12, 13, 15, 17, 20, 21, 22, 23, 24], 10),
                 'north': (10, [24, 2, 4, 6, 7, 9, 12, 13, 14, 15, 16, 17, 18, 20, 21, 22, 23, 24], 14)},
      # JJ: từ thế đao chĩa ra của J xoay trọn một vòng rồi hất đao từ dưới đất lên cao. Khung 0 = thế đứng
      'jj_hat': {'east': (1, [24, 2, 3, 4, 5, 6, 7, 9, 10, 12, 13, 14, 15, 16, 18, 20, 21, 22, 23, 24], 13),
                 'south': (3, [24, 1, 2, 3, 4, 6, 8, 10, 13, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24], 17),
                 'north': (5, [24, 3, 4, 5, 6, 8, 10, 11, 13, 14, 15, 17, 18, 19, 20, 21, 22, 23, 24], 15)},
      # JJJ: từ thế đao giơ cao nhảy vọt lên rồi bổ cả người xuống, lưỡi đao cắm đất. Lửa nứt đất là tấm riêng (tools/vfx_nut_dat.py)
      'jjj_bo': {'east': (1, [24, 1, 2, 3, 4, 6, 8, 9, 10, 11, 12, 13, 14, 16, 18, 20, 21, 22, 23, 24], 13),
                 'south': (3, [24, 1, 2, 3, 4, 6, 7, 8, 9, 10, 11, 12, 13, 15, 17, 19, 22, 23, 24], 7),
                 'north': (5, [24, 1, 2, 3, 4, 5, 7, 8, 9, 10, 11, 12, 14, 16, 18, 20, 21, 22, 23, 24], 9)},
      # K (Hỏa long trảm, hiệu ứng rồng lửa chung nam nữ): xoay đao trên đầu tụ một vòng lửa mảnh, thu đao về hông rồi lao tới đâm thẳng
      'k_dam': {'east': (7, [24, 1, 2, 3, 5, 6, 8, 11, 12, 13, 14, 15, 17, 19, 20, 21, 22, 23, 24], 15),
                'south': (3, [24, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 13, 15, 17, 19, 20, 21, 22, 23, 24], 12),
                'north': (13, [24, 2, 3, 4, 5, 7, 9, 11, 13, 14, 15, 16, 17, 19, 20, 21, 22, 23, 24], 15)}}
# đòn, hướng -> (từ hàng y, tới cột x, {khung}): xoá cụm bụi đất màu be AI vẽ thêm (điểm ít màu sắc), giữ lửa
BUI = {('jj_hat', 'south'): (193, 999, {13, 15, 16, 17}), ('jj_hat', 'north'): (172, 118, {11, 13, 14, 15})}


def lam(don):
    D = f'{G}{don}/'
    for h, (l, ks, het) in BO[don].items():
        q = f'{D}lan{RA}/{h}/'; os.makedirs(q, exist_ok=True); [os.remove(q + f) for f in os.listdir(q)]
        for n, k in enumerate(ks):
            a = np.array(Image.open(f'{D}lan{l}/{h}/{k:02d}.png').convert('RGBA'))
            if k in BUI.get((don, h), (0, 0, ()))[2]:
                y, x, _ = BUI[don, h]; c = a[y:, :x, :3].astype(int); a[y:, :x, 3][c.max(2) - c.min(2) < 125] = 0
            if (don, h) == ('jjj_bo', 'south') and 7 <= k <= 12:   # lưỡi đao đã cắm yên: lấy lại từ khung 13 cho mất bụi đất
                b = np.array(Image.open(f'{D}lan{l}/{h}/13.png').convert('RGBA')); M = np.zeros(a.shape[:2], bool); M[208:, 152:] = True
                if k > 7: M[198:208, 160:170] = M[198:208, 196:] = True
                a[M] = b[M]
            lb, m = nd.label(a[..., 3] > 0, T8)
            sz = nd.sum(lb > 0, lb, range(1, m + 1)); to = int(sz.argmax())
            for i in range(m):
                if i != to and (k > het or sz[i] < 4): a[lb == i + 1, 3] = 0
            Image.fromarray(a).save(f'{q}{n:02d}.png')
    v = json.load(open(D + 'viec.json')); v['chon'] = {h: RA for h in BO[don]}; json.dump(v, open(D + 'viec.json', 'w'), indent=1)


if __name__ == '__main__': lam((sys.argv + ['j_quet'])[1])
