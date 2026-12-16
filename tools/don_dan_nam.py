"""Chọn khung đòn đàn nam (làm lại 16/12). python tools/don_dan_nam.py [j_quet_day]
J (j_quet_day): ôm đàn xoay người lấy đà, dậm chân rồi chém bàn tay qua hết dây đàn như chém kiếm, phóng ra một lưỡi sóng âm.
JJ (jj_dung_dan): dựng đứng cây đàn xuống đất, giơ tay cao rồi vuốt mạnh từ trên xuống, phóng lưỡi sóng lớn cao gần bằng người.
JJJ (jjj_nhay_dap): ôm đàn nhảy vọt lên, đáp xuống tấn rộng, đập cả hai tay vào dây, phóng lốc dây đàn xoắn.
K (k_thien_am): bay lên ngồi xếp bằng giữa không trung, gảy dồn dập, rồi vung hai tay lên trời; đàn trời giáng xuống chỗ địch.
Đọc khung gốc lan<n> -> ghi lan30. Khung gốc không bị sửa. Python chỉ: chọn khung, đổi vệt tay trắng/xanh sang vàng hổ phách, bỏ bụi dưới chân."""
import os, json, sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
G = 'gen_ai/don_moi/tho_dan_nam/'; T8 = np.ones((3, 3)); RA = 30
# đòn -> hướng -> (lần gen, [khung], {khung có vệt tay cần đổi màu}, {khung có bụi}, khung sạch cùng dáng để lấy lại bàn chân, từ hàng y)
BO = {'j_quet_day': {'east': (2, [24, 2, 3, 4, 6, 7, 8, 9, 10, 11, 12, 14, 16, 18, 20, 21, 22, 23, 24], {9}, (), 0, 0),
                     'south': (4, [24, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 14, 15, 16, 17, 18, 19, 20, 24], {8, 9}, {9, 10, 11, 12, 13}, 14, 152),
                     'north': (6, [24, 4, 5, 6, 7, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 24], {10}, (), 0, 0)},
      'jj_dung_dan': {'east': (7, [24, 1, 2, 3, 5, 7, 8, 9, 10, 12, 13, 15, 17, 18, 20, 21, 22, 23, 24], {8, 9, 10}, (), 0, 0),
                      'south': (3, [24, 1, 2, 3, 7, 9, 11, 12, 13, 14, 15, 16, 17, 18, 20, 21, 22, 23, 24], (), {12, 13, 14, 15, 16, 17, 18}, 19, 149),
                      'north': (10, [24, 1, 4, 5, 6, 8, 10, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 23, 24], {12}, (), 0, 0)},
      'jjj_nhay_dap': {'east': (1, [24, 1, 2, 3, 5, 7, 8, 9, 10, 11, 12, 14, 16, 18, 20, 21, 22, 23, 24], (), (), 0, 0),
                       'south': (3, [24, 1, 2, 3, 5, 6, 7, 8, 9, 10, 11, 12, 13, 15, 17, 20, 22, 23, 24], (), {8}, 12, 153),
                       'north': (5, [24, 1, 2, 6, 7, 8, 10, 11, 12, 13, 14, 15, 16, 17, 19, 21, 22, 23, 24], (), {11, 12, 13}, 14, 147)},
      'k_thien_am': {'east': (1, [28, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 20, 21, 22, 23, 24, 25, 26, 27, 28], (), (), 0, 0),
                     'south': (3, [28, 1, 2, 3, 4, 6, 8, 9, 10, 12, 14, 16, 17, 18, 19, 21, 22, 23, 24, 25, 26, 27, 28], (), (), 0, 0),
                     'north': (5, [28, 1, 5, 6, 8, 9, 13, 14, 15, 16, 8, 9, 13, 14, 19, 20, 22, 23, 24, 25, 26, 27, 28], (), (), 0, 0)}}
KEM = {('jj_dung_dan', 'east'): 120}     # vệt tay màu kem, trùng màu áo choàng: chỉ đổi màu bên phải cột này
VANG = np.array([[120, 62, 18], [206, 122, 30], [250, 186, 66], [255, 240, 178]], float)     # dải màu của sóng âm


def lam(don):
    D = f'{G}{don}/'
    for h, (l, ks, vet, bui, sach, y0) in BO[don].items():
        q = f'{D}lan{RA}/{h}/'; os.makedirs(q, exist_ok=True); [os.remove(q + f) for f in os.listdir(q)]
        doc = lambda k: np.array(Image.open(f'{D}lan{l}/{h}/{k:02d}.png').convert('RGBA'))
        for n, k in enumerate(ks):
            a = doc(k)
            if k in bui:
                b = doc(sach); x1 = 114 if don == 'jj_dung_dan' else a.shape[1]; a[y0:, :x1] = b[y0:, :x1]
            c = a[..., :3].astype(int); hi, lo = c.max(2), c.min(2)
            if k in vet:
                m = (a[..., 3] > 0) & (((lo > 120) & (hi - lo < 60) & (abs(c[..., 1] - c[..., 2]) < 20)) | ((c[..., 2] > c[..., 0] + 25) & (c[..., 2] > 90)))
                lb, s = nd.label(m, T8); sz = nd.sum(m, lb, range(1, s + 1)); m &= np.isin(lb, 1 + np.flatnonzero(sz >= 6))
                if (don, h) in KEM: m = (a[..., 3] > 0) & (lo > 110) & (c[..., 1] - c[..., 2] < 80) & (c[..., 0] - c[..., 1] < 45) & ((np.arange(a.shape[1]) >= KEM[don, h]) | ((np.arange(a.shape[0]) < 83)[:, None] & (np.arange(a.shape[1]) >= 100)))
                t = np.clip((c.mean(2) - 110) / 140, 0, 1) * 3
                if (don, h) in KEM: t = np.clip(1.1 + 1.9 * np.cumsum(m, 1) / np.maximum(m.sum(1, keepdims=True), 1), 0, 3)     # mép ngoài sáng, phía trong đậm
                i = np.minimum(t.astype(int), 2); f = (t - i)[..., None]
                a[..., :3][m] = (VANG[i] * (1 - f) + VANG[i + 1] * f)[m].round()
            if don == 'k_thien_am':     # bỏ đốm lạ rời người; hướng lên: tay bị vẽ vàng khè -> màu da như hai hướng kia
                lb, s = nd.label(a[..., 3] > 0, T8); sz = nd.sum(lb > 0, lb, range(1, s + 1)); a[lb != 1 + np.argmax(sz)] = 0
                if h == 'north':
                    m = (a[..., 3] > 0) & (c[..., 0] > 195) & (c[..., 1] > 140) & (c[..., 0] - c[..., 2] > 85)
                    m = nd.binary_dilation(nd.binary_opening(m, np.ones((2, 2))), T8) & m
                    k2 = np.where(c.mean(2) > 165, 1, 0)[..., None]; a[..., :3] = np.where(m[..., None], np.where(k2, (248, 200, 160), (214, 150, 112)), a[..., :3])
            if don == 'jjj_nhay_dap':     # bụi lúc đáp đất: bỏ điểm trắng và mọi thứ nằm ngoài hai đầu đàn ở gần mặt đất, chỉ giữ khối người + đàn
                if h != 'east' and 7 <= n <= 12:
                    X = np.arange(a.shape[1]) - a.shape[1] // 2; duoi = np.arange(a.shape[0])[:, None] >= 135
                    a[duoi & ((X < -38) | (X > 39))] = 0; a[duoi & (lo > 150) & (hi - lo < 28) & (np.arange(a.shape[0])[:, None] < (y0 or 999))] = 0
                if h == 'east' and n == 7:     # vệt kem dưới đàn -> vàng
                    X = np.arange(a.shape[1]) - a.shape[1] // 2; Y = np.arange(a.shape[0])[:, None]
                    a[(a[..., 3] > 0) & (lo > 130) & ((X >= 52) | ((Y >= 147) & (X >= 20))), :3] = VANG[2].astype(int)
                lb, s = nd.label(a[..., 3] > 0, T8); sz = nd.sum(lb > 0, lb, range(1, s + 1)); a[lb != 1 + np.argmax(sz)] = 0
                if sorted(sz)[:-1] and max(sorted(sz)[:-1]) > 20: print(h, n, 'bỏ', [int(x) for x in sorted(sz)[:-1] if x > 20])
            lb, s = nd.label(a[..., 3] > 0, T8); sz = nd.sum(lb > 0, lb, range(1, s + 1))
            for i in range(s):
                if sz[i] < (90 if k in bui and k not in vet else 4): a[lb == i + 1] = 0
            Image.fromarray(a).save(f'{q}{n:02d}.png')
    v = json.load(open(D + 'viec.json')); v['chon'] = {h: RA for h in BO[don]}; json.dump(v, open(D + 'viec.json', 'w'), indent=1)



def loc():
    """Lốc dây đàn của JJJ: kéo màu cam về vàng hổ phách, bỏ khung chớp trắng lúc tan. loc_bay, loc_tan -> loc_vang_bay (16), loc_vang_tan"""
    D = 'gen_ai/ket_qua/tho/am_nhan/'
    for vao, ks in (('loc_bay', range(16)), ('loc_tan', [1, 2, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13])):
        ra = D + vao.replace('loc_', 'loc_vang_'); os.makedirs(ra, exist_ok=True); fs = sorted(os.listdir(D + vao))
        for n, k in enumerate(ks):
            a = np.array(Image.open(f'{D}{vao}/{fs[k]}').convert('RGBA')); c = a[..., :3].astype(float)
            m = (a[..., 3] > 0) & (c[..., 0] > 150) & (c[..., 0] - c[..., 2] > 60)
            c[..., 1] = np.where(m, c[..., 1] + .3 * np.maximum(c[..., 0] - c[..., 1], 0), c[..., 1]); a[..., :3] = c.clip(0, 255).round()
            Image.fromarray(a).save(f'{ra}/{n:02d}.png')


def no_dat():
    """Nổ đất của K: vòng sóng ngoài cùng bị mép ảnh cắt thẳng -> bỏ phần cung nằm ngoài hình bầu dục trọn vẹn. no_tan -> no_tron"""
    D = 'gen_ai/ket_qua/tho/thien_am/'; os.makedirs(D + 'no_tron', exist_ok=True)
    for n, f in enumerate(sorted(os.listdir(D + 'no_tan'))[:12]):
        a = np.array(Image.open(D + 'no_tan/' + f).convert('RGBA')); Y, X = np.mgrid[:a.shape[0], :a.shape[1]]
        ngoai = (a[..., 3] > 0) & (((X - 104) / 94) ** 2 + ((Y - 106) / 50) ** 2 > 1) & ~((abs(X - 104) < 48) & (Y < (60 if n < 5 else 50)))
        lb, s = nd.label(ngoai, T8)
        for i, o in enumerate(nd.find_objects(lb)):
            h, w = o[0].stop - o[0].start, o[1].stop - o[1].start; day = (lb[o] == i + 1).mean()
            if (day < .45 or w > 2.2 * h or max(w, h) <= 3 or o[1].start <= 9 or o[1].stop >= 199) and o[0].stop > 48: a[lb == i + 1] = 0
        Image.fromarray(a).save(f'{D}no_tron/{n:02d}.png')


if __name__ == '__main__': loc() if 'loc' in sys.argv else no_dat() if 'no' in sys.argv else lam((sys.argv + ['j_quet_day'])[1])
