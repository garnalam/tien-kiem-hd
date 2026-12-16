"""Chọn khung đòn Đại đao nữ (làm lại 15/12). python tools/don_dao_nu.py [j_lien]
J (j_lien): xoay đao một vòng lửa mảnh bên người rồi nhảy tới chém chéo từ cao xuống thấp (nam thì quét ngang).
JJ (jj_quet_dat): từ thế đao thấp của J hạ người xoay trọn một vòng, đao quét sát đất, vòng lửa nhỏ cháy quanh chân (nam thì vươn cao hất lên).
Đọc khung gốc lan<n> -> ghi lan30 (khung được chọn, bỏ vụn rời, bỏ bụi đất). Khung gốc không bị sửa."""
import os, json, sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
G = 'gen_ai/don_moi/hoa_dai_dao_nu/'; T8 = np.ones((3, 3)); RA = 30; O = 300
# đòn -> hướng -> (lần gen, [khung hoặc (lần gen khác, khung[, 1 = bỏ mọi mảnh rời])], khung cuối còn được có lửa rời, cỡ vụn bị bỏ). Khung 0 = thế đứng (canh chân)
BO = {'j_lien': {'east': (1, [24, 2, 3, 4, 5, 6, 8, 10, 11, 12, 13, 14, 15, 16, 18, 20, 21, 22, 23, 24], 14, 8),
                 'south': (3, [24, 1, 2, 3, 4, 9, 10, 11, 12, 13, 14, 15, 16, 18, 20, 21, 22, 23, 24], 11, 8),
                 'north': (10, [24, 3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15, 16, 18, 19, 20, 21, 22, 23, 24], 12, 8)},
      # hướng lên: đoạn đầu là các đoạn nối nhìn lưng (lan14 phải -> trái, lan15/16 trái -> phải), bản gốc lan12 quay mặt ra
      'jj_quet_dat': {'east': (8, [24, 2, 3, 4, 5, 6, 8, 10, 11, 12, 13, 14, 15, 16, 17, 18, 20, 21, 22, 23, 24], 17, 3),
                      'south': (10, [24, 1, 2, 3, 4, 5, 7, 8, 9, 10, 11, 12, 13, 14, 16, 18, 20, 21, 22, 23, 24], 12, 3),
                      'north': (12, [24, (14, 1), (14, 2), (14, 3), (14, 4), (16, 2), (15, 3), (16, 4), 5, 6, 7, 8, 9, 10, 11, 12, 14, 16, 18, 20, 21, 22, 23, 24], 10, 3)},
      # JJJ: bật lên không trung vung đao thả phượng hoàng lửa (chien_dau/phuong_hoang.png, tấm riêng); khúc đáp đất lấy của lần gen không có bụi dính chân
      'jjj_phuong': {'east': (1, [24, 2, 3, 4, 5, 6, 7, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, (2, 14, 1), (2, 18, 1), 22, 23, 24], 11, 3),
                     'south': (3, [24, 1, 2, 3, 5, 6, 7, 9, 10, 11, 12, 13, 14, 15, 16, 18, 19, 20, (4, 13, 1), (4, 18, 1), (4, 19, 1), (4, 22, 1), (4, 23, 1), 24], 18, 3),
                     'north': (5, [24, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24], 13, 3)},
      # K: xoay gót múa đao một vòng rồi quỳ cắm lưỡi đao xuống đất, Hỏa long (chung với nam) chạy ra từ mũi đao; lửa nhỏ cháy trên lưỡi đao lúc giữ dáng
      'k_cam_dao': {'east': (1, [24, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 19, 20, 22, 23, 24], 20, 3),
                    'south': (3, [24, 1, 2, 3, 4, 5, 6, 7, 9, 10, 11, 12, 13, 14, 15, 17, 22, 23, 24], 16, 3),
                    'north': (6, [24, (5, 2), (5, 3), (5, 4), 1, 2, 3, 4, 5, 7, 8, 9, 11, 13, 15, 17, 22, 23, 24], 5, 3)}}
# đòn, hướng -> (khung sạch, {khung có đá bụi AI vẽ thừa quanh lưỡi đao}, góc x, y của vùng, cả vùng hay chỉ điểm đá): vùng đó lấy lại y hệt khung sạch cùng lần gen (dáng đứng yên)
DA = {('k_cam_dao', 'east'): [(21, {8, 9, 10, 11, 12}, 138, 170, False)], ('k_cam_dao', 'south'): [(16, {9, 10, 11, 12}, 138, 178, False)],
      ('k_cam_dao', 'north'): [(12, {7, 8, 9, 10, 11}, 152, 214, True), (12, {5}, 177, 225, True)]}
# đòn có nối nhiều lần gen: ảnh khoá đầu của từng lần (để biết ảnh trả về bị nới lề bao nhiêu)
KHOA = {('jj_quet_dat', 'north'): {12: 'dau_', 14: 'dau_', 15: 'trai_', 16: 'trai_'}, ('k_cam_dao', 'north'): {5: '', 6: ''}}
# đòn, hướng -> (từ hàng y, {khung}, vùng giữ x0, x1, y1 = lõi lửa trắng): xoá bụi đất xám trắng AI vẽ thêm (điểm gần như không màu)
BUI = {('j_lien', 'south'): (184, {11, 12, 13, 14}, 148, 172, 197)}


def lay(D, don, h, l, k):
    a = Image.open(f'{D}lan{l}/{h}/{k:02d}.png').convert('RGBA')
    if (don, h) in KHOA:
        b = Image.open(f'{D}lan{l}/{h}/00.png').convert('RGBA').getbbox(); c = Image.open(f'{G}khoa/{don}_{KHOA[don, h][l]}{h}.png').getbbox()
        assert b[2] - b[0] == c[2] - c[0] and b[3] - b[1] == c[3] - c[1], (l, b, c)
        W = Image.new('RGBA', (O, O)); W.paste(a, (30 + c[0] - b[0], 30 + c[1] - b[1])); a = W
    return np.array(a)


def lam(don):
    D = f'{G}{don}/'
    for h, (l, ks, het, vun) in BO[don].items():
        q = f'{D}lan{RA}/{h}/'; os.makedirs(q, exist_ok=True); [os.remove(q + f) for f in os.listdir(q)]
        for n, k in enumerate(ks):
            roi = isinstance(k, tuple)
            a = lay(D, don, h, *(k[:2] if roi else (l, k)))
            if not roi and k in BUI.get((don, h), (0, ()))[1]:
                y, _, x0, x1, y1 = BUI[don, h]; c = a[y:, :, :3].astype(int); m_ = (c.max(2) - c.min(2) < 40) & (c.min(2) > 110); m_[:y1 - y, x0:x1] = False; a[y:, :, 3][m_] = 0
            for ks_, kk, x0, y0, ca in DA.get((don, h), ()):
                if roi or k not in kk: continue
                b = lay(D, don, h, l, ks_); c = a[..., :3].astype(int); v_ = np.zeros(a.shape[:2], bool); v_[y0:, x0:] = True
                d_ = (c.max(2) - c.min(2) < 45) & (c.min(2) > 70) & ((h != 'south') | (c.max(2) < 215)) & (a[..., 3] > 0) & v_
                d_ |= nd.binary_dilation(d_, T8, 3) & v_ & (c.max(2) < 75)
                if ca: d_ = v_
                a[d_] = b[d_]
            lb, m = nd.label(a[..., 3] > 0, T8)
            sz = nd.sum(lb > 0, lb, range(1, m + 1)); to = int(sz.argmax())
            for i in range(m):
                if i != to and ((len(k) > 2 if roi else k > het) or sz[i] < vun): a[lb == i + 1, 3] = 0
            Image.fromarray(a).save(f'{q}{n:02d}.png')
    v = json.load(open(D + 'viec.json')); v['chon'] = {h: RA for h in BO[don]}; json.dump(v, open(D + 'viec.json', 'w'), indent=1)


if __name__ == '__main__': lam((sys.argv + ['j_lien'])[1])
