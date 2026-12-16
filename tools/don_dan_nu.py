"""Chọn khung đòn đàn nữ (làm lại 16/12). python tools/don_dan_nu.py [j_phan_dan]
J (j_phan_dan): dáng "phản đàn" như tranh Đôn Hoàng: nâng đàn vắt ra sau vai, đứng một chân, búng dây rồi xoè tay phóng ra đoá hoa âm (gen_ai/ket_qua/tho/hoa_am/hoa_bay, hoa_tan).
JJ (jj_xoay_quy): từ thế một chân xoay tròn một vòng, đàn lượn quanh người, quỳ xuống đặt đàn lên đùi rồi hất hai tay qua dây, phóng đoá hoa lớn (hoa_bay, tan thành vòng cánh hoa hoa_tan2).
JJJ (jjj_phi_thien): từ thế quỳ bay vút lên, nằm lướt giữa không trung như tiên nữ phi thiên, gảy đàn rồi dang tay thả con bướm vàng (gen_ai/ket_qua/tho/buom_am/bay3, tan).
K (k_ty_ba + k_vung): dựng đàn ôm như tỳ bà, nhón chân gảy dồn cho tóc tà bay lên, rồi vung tay lên trời gọi đàn trời (hiệu ứng thien_am dùng chung với nam).
Đọc khung gốc lan<n> -> ghi lan30. Python chỉ: chọn khung, bỏ bụi rời dưới chân, trả màu da cho tay ở hướng lên (AI vẽ vàng như dải lụa)."""
import os, json, sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
G = 'gen_ai/don_moi/tho_dan_nu/'; T8 = np.ones((3, 3)); RA = 30
BO = {'j_phan_dan': {'east': (1, [24, 1, 3, 4, 6, 8, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 24]),
                     'south': (4, [24, 1, 2, 5, 7, 8, 9, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 24]),
                     'north': (7, [24, 3, 4, 6, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 24])},
      'jj_xoay_quy': {'east': (1, [24, 1, 2, 3, 4, 5, 6, 8, 16, 17, 18, 19, 19, 20, 20, 21, 22, 23, 24]),
                      'south': (3, [24, 2, 3, 4, 6, 7, 8, 10, 11, 12, 14, 16, 18, 19, 20, 21, 22, 23, 24]),
                      'north': (5, [24, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 15, 17, 19, 21, 22, 23, 24])},
      'jjj_phi_thien': {'east': (1, [24, 1, 2, 3, 4, 5, 7, 8, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 24]),
                        'south': (4, [24, 1, 2, 3, 4, 5, 8, 9, 10, 11, 12, 13, 14, 16, 18, 19, 20, 21, 22, 23, 24]),
                        'north': (5, [24, 1, 2, 3, 4, 5, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 22, 24])},
      'k_ty_ba': {'east': (1, [28, 2, 3, 4, 5, 6, 7, 8, 10, 12, 14, 16, 17, 18] + [('k_vung', 1, k) for k in (1, 2, 3, 5, 7, 8, 14, 15, 16)]),
                  'south': (3, [28, 1, 2, 3, 4, 5, 6, 7, 8, 10, 12, 14, 15, 16, 17] + [('k_vung', 3, k) for k in (9, 10, 11, 12, 13, 14, 15, 16)]),
                  'north': (5, [28, 1, 2, 3, 4, 5, 6, 8, 9, 11, 12, 14, 16, 18, 19, 20, 21, 22, 23, 24, 25, 26, 28])}}
TAY = {'j_phan_dan': range(3, 22), 'k_ty_ba': range(3, 26)}                     # khung hướng lên có tay vẽ vàng
DA = [((245, 197, 86), (245, 190, 159)), ((236, 182, 83), (238, 178, 148)), ((226, 166, 78), (225, 159, 139)), ((209, 144, 71), (205, 138, 118)), ((187, 122, 63), (180, 110, 95))]


def mau_da(a, k, don):
    c = a[..., :3].astype(int); X = np.arange(a.shape[1]) - a.shape[1] // 2; Y = np.arange(a.shape[0])[:, None]
    dinh = np.nonzero((a[..., 3] > 0)[:, a.shape[1] // 2 - 3:a.shape[1] // 2 + 4].any(1) & (np.arange(a.shape[0]) > 84))[0][0]
    m = (a[..., 3] > 0) & (c[..., 0] > 170) & (c[..., 1] > 105) & (c[..., 0] - c[..., 2] > 60)
    lb, s = nd.label(m, T8); da = np.zeros_like(m)
    for i in range(s):
        p = lb == i + 1; y, x = np.nonzero(p); x = x - a.shape[1] // 2
        if p.sum() < 6: continue
        if x.mean() > 12 or y.mean() > dinh + 21: da |= p              # tay phải, bàn tay trái dưới thấp
        elif x.min() < -15: da |= p & (X < -13)                        # tay trái dính vào nơ
    if don == 'k_ty_ba':                                               # tay trái ôm đàn dựng: nằm giữa nơ và hoa vàng đầu đàn
        phai = np.isin(lb, np.unique(lb[m & (X > 13)])) & (X > 6)      # cả cánh tay phải, không lấy đuôi nơ
        da = m & (phai | ((X < -11) & (Y > dinh + 17) & (Y < dinh + 37))) & (Y < dinh + 50)
        lb, s = nd.label(da, T8); sz = nd.sum(da, lb, range(1, s + 1)); da = np.isin(lb, 1 + np.flatnonzero(sz >= 8))
    elif k == 3: da &= abs(X) < 20                                       # hoa vàng ở đầu đàn giữ nguyên
    for tu, den in DA: a[da & (abs(c - tu).sum(2) < 14), :3] = den
    if don == 'k_ty_ba':
        kc = np.stack([abs(c - tu).sum(2) for tu, _ in DA]); i = kc.argmin(0); con = da & (kc.min(0) >= 14); a[con, :3] = np.array([d for _, d in DA])[i][con]
        ung = (a[..., 3] > 0) & (Y > dinh + 58) & (abs(X + 1) < 17) & (c[..., 0] > 140) & (c[..., 1] > 75) & (c[..., 1] < 150)      # ủng ngả cam -> nâu như lúc đứng
        a[ung, :3] = (c[ung] * (.62, .5, .55)).astype(int)
    return a


def lam(don):
    D = f'{G}{don}/'
    for h, (l, ks) in BO[don].items():
        q = f'{D}lan{RA}/{h}/'; os.makedirs(q, exist_ok=True); [os.remove(q + f) for f in os.listdir(q)]
        for n, k in enumerate(ks):
            d_, l_, k = k if isinstance(k, tuple) else (don, l, k)      # khung lấy từ đoạn vẽ riêng (cùng khung ảnh)
            a = np.array(Image.open(f'{G}{d_}/lan{l_}/{h}/{k:02d}.png').convert('RGBA'))
            if h == 'north' and k in TAY.get(don, ()): a = mau_da(a, k, don)
            if (don, h) == ('jjj_phi_thien', 'south') and k in (5, 8):      # vệt quét đỏ trắng ngoài hai đầu đàn
                X = np.arange(a.shape[1]) - a.shape[1] // 2; a[90:, (X > 28) | (X < -29)] = 0
                c = a[..., :3].astype(int); a[(c[..., 0] > 205) & (c[..., 1] < 110) & (abs(X) > 14), :3] = (158, 42, 48)
            lb, s = nd.label(a[..., 3] > 0, T8); sz = nd.sum(lb > 0, lb, range(1, s + 1)); a[lb != 1 + np.argmax(sz)] = 0
            if sum(sz) - max(sz) > 3: print(h, n, 'bỏ', int(sum(sz) - max(sz)), 'điểm rời')
            Image.fromarray(a).save(f'{q}{n:02d}.png')
    v = json.load(open(D + 'viec.json')); v['chon'] = {h: RA for h in BO[don]}; json.dump(v, open(D + 'viec.json', 'w'), indent=1)


if __name__ == '__main__': lam((sys.argv + ['j_phan_dan'])[1])
