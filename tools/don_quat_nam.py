"""Chọn khung đòn Thủy quạt nam (làm lại 15/12). Không tham số = J (j_dam): chồm thấp, quạt quét ngang về trước, dải nước mảnh theo mép quạt.
Đọc khung gốc lan<n> -> ghi lan30 (chỉ giữ khung được chọn, bỏ chấm vụn). Đầu vào không bị sửa."""
import os, json, sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
G = 'gen_ai/don_moi/thuy_quat_nam/'; T8 = np.ones((3, 3)); RA = 30
#       hướng: (lần gen, khung giữ, khung cuối còn dải nước)
BO = {'j_dam': {'east': (16, [0, 2, 3, 4, 6, 8, 9, 10, 11, 12, 13, 14, 16, 17, 18, 24], 10),
                'south': (10, [0, 3, 4, 5, 6, 7, 8, 9, 10, 12, 14, 16, 18, 19, 20, 21, 22, 24], 8),
                'north': (19, [0, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 17, 19, 21, 22, 23, 24], 13)},
      # JJ: từ thế chồm đứng vươn lên, quạt giơ quá đầu rồi bổ xuống, vành nước cong cao. Khung 0 = thế đứng (canh chân)
      'jj_bo': {'east': (2, [24, 1, 2, 3, 4, 6, 8, 9, 10, 13, 15, 17, 19, 21, 22, 23, 24], 10),
                'south': (8, [24, 1, 2, 4, 5, 9, 11, 12, 13, 15, 17, 19, 21, 22, 23, 24], 12),
                'north': (5, [24, 3, 4, 5, 7, 8, 9, 10, 11, 12, 13, 15, 17, 19, 21, 22, 23, 24], 12)},
      # JJJ: xoắn người ra sau rồi phi quạt đi, tay không chờ, quạt bay về bắt lại (quạt bay là tấm riêng, tools/vfx_quat_bay.py). Rời tay ở khung 5, bắt lại ở khung 13
      'jjj_phi': {'east': (1, [24, 1, 2, 3, 5, 7, 8, 9, 10, 12, 14, 16, 18, 22, 23, 24], -1),
                  'south': (3, [24, 3, 4, 5, 7, 10, 11, 12, 14, 16, 18, 20, 22, 23, 24], -1),
                  'north': (5, [24, 1, 2, 3, 5, 8, 9, 10, 11, 12, 14, 16, 18, 20, 21, 22, 23, 24], -1)},
      # K: vẩy quạt qua đầu, thu về hông rồi đẩy mạnh tới trước, đứng tấn thấp (lốc Băng Phong Toàn dùng chung với nữ). Thả lốc ở khung 7
      'k_day': {'east': (2, [24, 3, 4, 5, 6, 8, 10, 11, 12, 13, 14, 16, 18, 20, 21, 22, 23, 24], -1),
                'south': (8, [24, 1, 2, 3, 4, 6, 7, 8, 9, 10, 11, 12, 14, 16, 18, 20, 21, 22, 23, 24], -1),
                'north': (11, [24, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 16, 18, 20, 21, 22, 23, 24], -1)}}

# dải nước AI tô mỗi hướng một màu: đưa về cùng xanh nước với Thủy quạt nữ (chỉ đổi màu, không đổi hình)
XANH = (124, 205, 245); DAM = (84, 166, 222)
NUOC = {'j_dam': {'east': {(137, 231, 246): XANH, (164, 235, 247): XANH, (145, 245, 253): XANH, (126, 221, 240): XANH, (183, 244, 250): XANH},
                  'south': {(125, 163, 221): XANH, (148, 184, 235): XANH, (128, 172, 228): XANH},
                  'north': {(56, 194, 236): XANH, (63, 203, 242): XANH, (57, 214, 253): XANH, (104, 208, 235): XANH, (135, 215, 236): XANH, (69, 177, 211): DAM}},
        'jj_bo': {'east': {(73, 188, 249): XANH, (88, 197, 245): XANH, (78, 175, 231): XANH, (60, 164, 236): XANH, (48, 102, 211): DAM, (55, 121, 217): DAM, (69, 116, 211): DAM, (41, 94, 209): DAM},
                  'south': {(125, 214, 242): XANH, (116, 222, 251): XANH, (123, 207, 230): XANH, (154, 233, 251): XANH, (170, 230, 248): XANH, (160, 218, 231): XANH},
                  'north': {(40, 77, 243): XANH, (48, 86, 252): XANH, (46, 81, 231): XANH, (37, 77, 254): XANH, (55, 90, 242): XANH, (68, 100, 237): DAM, (90, 116, 237): DAM, (108, 129, 222): DAM, (141, 158, 239): XANH}}}


def lam(don):
    D = f'{G}{don}/'
    for h, (l, ks, het) in BO[don].items():
        q = f'{D}lan{RA}/{h}/'; os.makedirs(q, exist_ok=True); [os.remove(q + f) for f in os.listdir(q)]
        for n, k in enumerate(ks):
            a = np.array(Image.open(f'{D}lan{l}/{h}/{k:02d}.png').convert('RGBA')); lb, m = nd.label(a[..., 3] > 0, T8); sz = nd.sum(lb > 0, lb, range(1, m + 1)); to = int(sz.argmax())
            for i in range(m):
                if i != to and (k > het or sz[i] < 4): a[lb == i + 1, 3] = 0; print(don, h, k, 'bỏ mảnh', int(sz[i]))
            if 5 <= n and k <= het:
                mau = list(NUOC[don][h]); kc = np.stack([np.abs(a[..., :3].astype(int) - c).max(2) for c in mau]); m_ = (kc.min(0) < 12) & (a[..., 3] > 0); gan = kc.argmin(0)
                lb, m = nd.label(m_, T8); sz = nd.sum(m_, lb, range(1, m + 1)) if m else np.zeros(0); du = np.isin(lb, np.nonzero(sz > (60 if (don, h) == ('j_dam', 'south') else 5))[0] + 1)
                for i, c in enumerate(mau): a[du & (gan == i), :3] = NUOC[don][h][c]
            if don == 'k_day' and h == 'east' and n in (3, 4):      # dải vẩy quạt bị ngả tím/xanh ngọc -> cùng màu nước với J, JJ (chỉ trong vùng dải nước)
                y0, x0 = np.argwhere(a[..., 3] > 0).min(0); Y, X = np.ogrid[:a.shape[0], :a.shape[1]]; Y, X = Y - y0, X - x0
                vg = ((X >= 22) & (Y < 9)) | ((X >= 29) & (X < 38) & (Y < 16)) | ((X >= 54) & (Y < 17)) if n == 3 else ((X < 20) & (Y < 52)) | ((X < 25) & (Y < 12)) | ((X < 37) & (Y > 50) & (Y < 61) & (Y > 44 + X * .41))
                c = a[..., :3].astype(int); lam_ = c[..., 2] - c[..., 0] > 40; ngoc = (c[..., 1] > 175) & (c[..., 1] - c[..., 0] > 40); am = (a[..., 3] > 0) & vg & (c.max(2) > 95)
                a[am & (lam_ | ngoc | (c[..., 2] > c[..., 1])), :3] = XANH; a[am & ngoc, :3] = (196, 234, 250)
            Image.fromarray(a).save(f'{q}{n:02d}.png')
    v = json.load(open(D + 'viec.json')); v['chon'] = {h: RA for h in BO[don]}; json.dump(v, open(D + 'viec.json', 'w'), indent=1)


if __name__ == '__main__': lam((sys.argv + ['j_dam'])[1])
