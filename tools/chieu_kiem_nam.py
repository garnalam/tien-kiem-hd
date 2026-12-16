"""Chọn khung 5 chiêu (phím 1-5) của Kim kiếm nam (làm lại từ 16/12 trên hình mới). python tools/chieu_kiem_nam.py [kn1_nhat_thiem]
1. Kim Quang Nhất Thiểm (kn1_nhat_thiem): hạ tấn, kiếm kéo hẳn ra sau, lặng một nhịp, rồi lướt dài chém ngang; tia kim quang rạch theo đường lướt, một nhịp sau vỡ thành loạt sét.
2. Mai Hoa Kiếm Vũ (kn2_mai_hoa): năm mũi đâm cao thấp liên hồi, mỗi mũi nở một đoá mai ánh kiếm lơ lửng; mũi cuối chồm dài nở đoá lớn, mọi đoá cùng rụng cánh (gen_ai/ket_qua/kim/mai_hoa).
3. Kiếm Khí Trảm (kn3_kiem_khi): vung kiếm một vòng giơ quá đầu, co một chân gồng, bổ chéo nứt đất; ba lưỡi kiếm khí toả ra (gen_ai/ket_qua/kim/kiem_khi bay, tan).
4. Ngự Kiếm Phi Tiên (kn4_ngu_kiem): phóng kiếm ra, nhảy lên đứng trên lưỡi kiếm lướt tới, đạp kiếm cắm xuống đất; cột sét dựng quanh chỗ cắm (gen_ai/ket_qua/kim/ngu_kiem no, vet).
5. Vạn Kiếm Quy Tông (kn5_van_kiem): tay kết ấn, kiếm chỉ trời cho tóc áo bay lên, rồi chém xuống chỉ địch; một thanh kiếm trời khổng lồ cắm xuống, toé sét rồi vỡ (gen_ai/ket_qua/kim/kiem_troi dung, vo, song).
Đọc khung gốc lan<n> -> ghi lan30. Python chỉ: chọn khung, đổi vệt chém AI vẽ trắng/xanh sang vàng kim, bỏ bụi rời."""
import os, json, sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
G = 'gen_ai/don_moi/kim_kiem_nam/'; T8 = np.ones((3, 3)); RA = 30
# hướng: (lần gen, [khung], {khung có vệt chém cần đổi màu})
BO = {'kn1_nhat_thiem': {'east': (1, [24, 1, 2, 3, 4, 6, 8, 10, 11, 13, 14, 15, 16, 18, 20, 21, 22, 23, 24], (11, 13)),
                         'south': (3, [24, 1, 2, 3, 4, 6, 8, 10, 11, 13, 14, 15, 16, 18, 20, 21, 22, 23, 24], (11, 13)),
                         'north': (5, [24, 3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15, 16, 18, 19, 20, 21, 22, 24], (11,))},
      # đâm liên hoàn ghép từ 2 bản gen (cùng khung đầu nên cùng chỗ đứng): (lần, khung)
      'kn2_mai_hoa': {'east': (1, [28, 1, 2, 3, 4, (2, 4), (2, 3), (2, 13), 7, 8, 9, (2, 4), (2, 12), (2, 13), 2, 3, 4, 17, 18, 19, 20, 23, 24, 25, 26, 27, 28], ()),
                      'south': (3, [28, 2, 3, 4, (4, 9), 5, 6, (4, 4), 8, 9, (4, 13), 10, 11, (4, 11), 13, 14, 15, 16, 17, 18, 21, 22, 23, 24, 25, 26, 27, 28], ()),
                      'north': (5, [28, (6, 4), 4, 5, (6, 8), 8, 9, (6, 10), 10, (6, 4), 13, 14, (6, 8), 8, 9, 15, 18, 19, 20, 21, 22, 23, 24, 25, 28], ())},
      'kn3_kiem_khi': {'east': (2, [24, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 18, 20, 21, 22, 23, 24], (12, 13)),
                       'south': (4, [24, 1, 2, 3, 4, 5, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 18, 19, 20, 21, 22, 24], (11,)),
                       'north': (6, [24, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 17, 19, 20, 21, 22, 23, 24], (10, 11))},
      'kn4_ngu_kiem': {'east': (1, [28, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28], ()),
                       'south': (3, [28, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 16, 20, 21, 22, 23, 24, 25, 26, (4, 24), (4, 25), 28], ()),
                       'north': (6, [28, (5, 1), (5, 2), 1, 2, 3, 5, 6, 8, 9, 10, 11, 12, 13, 14, 15, 16, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28], ())},
      'kn5_van_kiem': {'east': (1, [28, 1, 2, 3, 4, 5, 7, 9, 11, 13, 15, 16, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28], ()),
                       'south': (3, [28, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 13, 14, 15, 17, 18, 19, 20, 21, 23, 25, 27, 28], ()),
                       'north': (5, [28, 1, 2, 3, 4, 5, 6, 7, 9, 11, 13, 14, 15, 17, 18, 19, 20, 21, 22, 24, 26, 27, 28], ())}}
GIU = {'kn3_kiem_khi', 'kn4_ngu_kiem'}      # giữ vết nứt đất, tia lửa, đá vụn chỗ kiếm chạm đất
VANG = np.array([[176, 112, 30], [240, 176, 56], [255, 224, 120], [255, 250, 216]], float)


def lam(don):
    D = f'{G}{don}/'
    for h, (l, ks, vet) in BO[don].items():
        q = f'{D}lan{RA}/{h}/'; os.makedirs(q, exist_ok=True); [os.remove(q + f) for f in os.listdir(q)]
        doc = lambda k: np.array(Image.open(f'{D}lan{k[0] if isinstance(k, tuple) else l}/{h}/{k[1] if isinstance(k, tuple) else k:02d}.png').convert('RGBA'))
        if vet: sach = np.unique(np.concatenate([doc(k)[doc(k)[..., 3] > 0][:, :3] for k in ks if k not in vet and abs(k - 12) > 3]), axis=0).astype(int)
        for n, k in enumerate(ks):
            a = doc(k)
            if isinstance(k, tuple) and a.shape != doc(ks[0]).shape:      # hai lần gen khác cỡ khung ảnh: canh giữa
                b = np.zeros_like(doc(ks[0])); dy, dx = (b.shape[0] - a.shape[0]) // 2, (b.shape[1] - a.shape[1]) // 2; b[dy:dy + a.shape[0], dx:dx + a.shape[1]] = a; a = b
            if don == 'kn4_ngu_kiem' and h == 'north' and k in (18, 19): a[:108] = 0      # vệt rơi đen trắng trên đầu
            c = a[..., :3].astype(int)
            if k in vet:     # vệt chém = màu không có trên người, gom thành mảng lớn
                co = a[..., 3] > 0; kc = np.full(co.shape, 0); kc[co] = [abs(sach - p).sum(1).min() for p in c[co]]
                phang = np.zeros_like(co); ma = c[..., 0] * 65536 + c[..., 1] * 256 + c[..., 2]
                lb, s = nd.label(co & (kc > 6), T8); sz = nd.sum(co, lb, range(1, s + 1)); m = np.isin(lb, 1 + np.flatnonzero(sz >= 12))
                for mau in np.unique(ma[co]):      # mảng một màu lớn cũng là vệt
                    lb, s = nd.label(co & (ma == mau)); sz = nd.sum(co, lb, range(1, s + 1)); m |= np.isin(lb, 1 + np.flatnonzero(sz >= 90))
                m = nd.binary_closing(np.pad(m, 12), np.ones((11, 11)))[12:-12, 12:-12] & co if h == 'south' and k == 11 else nd.binary_closing(m, np.ones((3, 3))) & co; phang = m & (c.mean(2) > 120)
                if don == 'kn3_kiem_khi':      # nửa tối tím của vệt chém nằm ngoài người: bỏ cho vệt mảnh lại
                    X = np.arange(a.shape[1]) - a.shape[1] // 2; Y = np.arange(a.shape[0])[:, None]; tim = c[..., 2] >= c[..., 0]
                    vung = {('east', 12): (Y < 105) | ((Y < 146) & (X >= 33)) | ((Y < 130) & (X >= 16) & (abs(c - (104, 99, 148)).sum(2) < 60)), ('south', 11): X >= 50 + 0 * Y, ('north', 11): ((Y < 151) & (X < -19)) | ((Y < 105) & (X < 25)), ('north', 10): (Y < 84) & (X > -4) | ((Y < 112) & (X > 0) & (c.mean(2) < 160))}.get((h, k))
                    if vung is not None: a[vung & tim & ~phang, 3] = 0; a[vung & tim & (c.mean(2) < 200), 3] = 0
                t = np.clip((c.mean(2) - 130) / 120, 0, 1) * 3; i = np.minimum(t.astype(int), 2); f = (t - i)[..., None]
                a[..., :3][phang] = (VANG[i] * (1 - f) + VANG[i + 1] * f)[phang].round()
            if don == 'kn5_van_kiem' and h == 'north':      # bóng đổ đen dưới chân
                a[((c == (18, 14, 41)).all(2) | (c == (28, 23, 41)).all(2)) & (np.arange(a.shape[0]) >= 169)[:, None], 3] = 0
            if h == 'north':
                if k in vet:      # vệt chém: chỉ giữ mép ngoài cho mảnh, bỏ đuôi tím
                    Y, X = np.mgrid[:a.shape[0], :a.shape[1]]; a[(phang & (t < 1.6)) | ((Y < 98) & (X > 128) & (c.mean(2) < 170) & (c[..., 2] > c[..., 0])), 3] = 0
                bong = (c == (36, 31, 56)).all(2) & (np.arange(a.shape[0]) > 166)[:, None]; a[nd.binary_opening(bong, np.ones((1, 6))), 3] = 0      # mảng bóng đổ giữa hai chân
            if don == 'kn2_mai_hoa':      # bụi dính dưới kiếm / gót chân
                X = np.arange(a.shape[1]) - a.shape[1] // 2; Y = np.arange(a.shape[0])[:, None]
                if h == 'east' and k in (23, 24): a[(Y >= 162) & (X >= 24)] = 0
                if h == 'north' and k == 18: a[(Y >= 172) & (X >= 17)] = 0
            lb, s = nd.label(a[..., 3] > 0, T8); sz = nd.sum(lb > 0, lb, range(1, s + 1))
            for i in range(s):
                if don == 'kn3_kiem_khi' and k in vet and sz[i] < 40: a[lb == i + 1] = 0      # đốm vụn còn sót của vệt chém
                if sz[i] < max(sz) and don not in GIU and (k not in vet or sz[i] < 25 or h == 'north' or nd.find_objects(lb)[i][0].stop > 182 and c[lb == i + 1].std() < 60 and h == 'south' and nd.find_objects(lb)[i][1].stop < 120): a[lb == i + 1] = 0
            Image.fromarray(a).save(f'{q}{n:02d}.png')
    v = json.load(open(D + 'viec.json')); v['chon'] = {h: RA for h in BO[don]}; json.dump(v, open(D + 'viec.json', 'w'), indent=1)


if __name__ == '__main__': lam((sys.argv + ['kn1_nhat_thiem'])[1])
