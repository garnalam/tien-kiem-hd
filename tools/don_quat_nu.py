"""Dọn khung J Thủy quạt nữ (j_mua) trước khi ráp: xoá nước vụn AI vẽ dưới đất, xoá vệt ở đoạn kéo quạt về, đưa vệt 3 hướng về cùng màu nước.
Đọc khung gốc lan11 (ngang), lan5 (xuống), lan8 (lên) -> ghi lan20 (chỉ giữ khung được chọn). Đầu vào không bị sửa."""
import os, json
import numpy as np
from PIL import Image
from scipy import ndimage as nd
from scipy.spatial import ConvexHull
D = 'gen_ai/don_moi/thuy_quat/j_mua/'
CHON = {'east': (11, [0, 1, 2, 3, 5, 6, 7, 8, 9, 10, 11, 12, 14, 16, 17, 18, 19, 20, 21, 24]),
        'south': (5, [0, 1, 2, 3, 5, 6, 7, 8, 9, 10, 11, 12, 13, 15, 16, 17, 18, 20]),
        'north': (8, [0, 1, 2, 3, 6, 8, 9, 10, 11, 12, 13, 15, 17, 18, 19, 20, 21, 22, 24])}
VET = {'east': range(6, 12), 'south': range(6, 12), 'north': range(8, 12)}                  # khung có vệt quạt
HOP = {('south', 11): (38, 60, 52, 68), ('north', 21): (97, 95, 107, 104), ('north', 3): (77, 161, 84, 170), ('north', 2): (122, 133, 130, 142), ('north', 22): (114, 112, 124, 126)}      # mẩu vệt còn dính quạt (x0, y0, x1, y1)
XOA = {'north': {2: lambda X, Y: (X >= 99) & (Y < 134), 3: lambda X, Y: (X > 75) & (Y > 138), 20: lambda X, Y: (Y < 96) & (X > 82), 21: lambda X, Y: X > 103, 22: lambda X, Y: X > 110, 5: lambda X, Y: Y > 150}}
SANG, XANH, DAM = (241, 244, 247), (124, 205, 245), (84, 166, 222)
MAU = {'east': {(162, 240, 238): XANH, (157, 246, 239): XANH, (140, 237, 234): XANH, (48, 139, 195): DAM, (54, 148, 204): DAM, SANG: SANG},
       'south': {(86, 167, 207): DAM, (85, 174, 229): DAM, (188, 202, 229): XANH, (214, 223, 237): XANH, SANG: SANG},
       'north': {(106, 201, 241): XANH, (124, 205, 241): XANH, (107, 188, 224): XANH, (124, 218, 205): XANH, SANG: SANG}}
near = lambda a, c, s=12: np.abs(a[..., :3] - np.array(c)).max(2) < s
T8 = np.ones((3, 3))


def lam():
    for h, (l, ks) in CHON.items():
        q = f'{D}lan20/{h}/'; os.makedirs(q, exist_ok=True); [os.remove(q + f) for f in os.listdir(q)]
        dat = np.nonzero(np.array(Image.open(f'{D}lan{l}/{h}/00.png').convert('RGBA'))[..., 3].any(1))[0].max()
        for n, k in enumerate(ks):
            a = np.array(Image.open(f'{D}lan{l}/{h}/{k:02d}.png').convert('RGBA')).astype(int); Y, X = np.mgrid[:a.shape[0], :a.shape[1]]; co = a[..., 3] > 0
            vet = np.any([near(a, c) for c in MAU[h]], 0) & co
            f = XOA.get(h, {}).get(k)
            if f:       # vệt ở đoạn kéo quạt về: xoá ngoài mặt quạt
                kem = near(a, (218, 211, 195) if h == 'north' else (251, 245, 225), 10) & co; lb, m = nd.label(kem, T8); t = lb == 1 + int(nd.sum(kem, lb, range(1, m + 1)).argmax())
                kem &= nd.binary_dilation(t, iterations=5); pt = np.argwhere(kem); hul = ConvexHull(pt); trong = (np.stack([Y, X], -1) @ hul.equations[:, :2].T + hul.equations[:, 2]).max(-1) <= (2.2 if h == 'south' else 1.2)
                a[~trong & f(X, Y) & (np.any([near(a, c, 48) for c in MAU[h]], 0)), 3] = 0; co = a[..., 3] > 0
            elif k in VET[h]:
                lb, m = nd.label(vet, T8); goc = a.copy()
                for i in range(1, m + 1):
                    o = lb == i; nuoc = sum(int((o & near(goc, c)).sum()) for c, r in MAU[h].items() if r == DAM or (h != 'south' and r == XANH))
                    if o.sum() > 100 and nuoc > 40 or (k > 8 and nuoc > 8 and not (nd.binary_dilation(o, T8) & co & ~vet).any()):
                        for c, r in MAU[h].items(): a[o & near(goc, c), :3] = r
            if h == 'east' and k in (9, 10, 11): a[nd.label(co, T8)[0] != nd.label(co, T8)[0][co & near(a, (251, 245, 225))][0]] = np.where(near(a, SANG, 20)[..., None], a, np.concatenate([np.full(a.shape[:2] + (3,), XANH), a[..., 3:]], 2))[nd.label(co, T8)[0] != nd.label(co, T8)[0][co & near(a, (251, 245, 225))][0]]   # vệt rời đang tan: cùng màu nước
            if (h, k) in HOP: x0, y0, x1, y1 = HOP[h, k]; a[y0:y1 + 1, x0:x1 + 1, 3] = 0; co = a[..., 3] > 0
            lb, m = nd.label(co, T8); sz = nd.sum(co, lb, range(1, m + 1)); to = int(sz.argmax())
            for i in range(m):
                if i == to: continue
                cy = nd.center_of_mass(lb == i + 1)[0]
                if not (k in VET[h] and sz[i] >= 12 and cy < dat - 14): a[lb == i + 1, 3] = 0
            if f or (h, k) in HOP:      # chấm 1-6 điểm còn bám chéo góc
                lb, m = nd.label(a[..., 3] > 0); sz = nd.sum(a[..., 3] > 0, lb, range(1, m + 1)); a[np.isin(lb, np.nonzero(sz < 7)[0] + 1), 3] = 0
            Image.fromarray(a.astype(np.uint8)).save(f'{q}{n:02d}.png')
    v = json.load(open(D + 'viec.json')); v['anim'].pop('20', None); v['chon'] = {h: 20 for h in CHON}; json.dump(v, open(D + 'viec.json', 'w'), indent=1)


# ---- JJ (jj_vanh): nối từ dáng vươn cao của J, xoay tròn, quạt quét vành nước quanh eo, hạ xuống thế chồm thấp đưa quạt tới trước. Khung 0 = thế đứng (canh chân).
JJ = {'east': (8, [24, 1, 2, 3, 4, 6, 7, 8, 9, 10, 11, 14, 16, 18, 20, 22, 23, 24]),
      'south': (3, [24, 1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 13, 14, 17, 19, 20, 21, 23, 24]),
      'north': (5, [24, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 14, 15, 17, 19, 21, 22, 23, 24])}
JJ_CHAN = {('east', 11): 17, ('east', 14): 18, ('north', 9): 17, ('north', 10): 17}     # khung dính nước vụn ở chân: bàn chân sau lấy từ khung sạch này (thế chồm đứng yên, trùng vị trí)


def jj():
    D2 = D.replace('j_mua', 'jj_vanh')
    for h, (l, ks) in JJ.items():
        q = f'{D2}lan20/{h}/'; os.makedirs(q, exist_ok=True); [os.remove(q + f) for f in os.listdir(q)]
        mo = lambda k: np.array(Image.open(f'{D2}lan{l}/{h}/{k:02d}.png').convert('RGBA')).astype(int)
        nen = np.concatenate([x[x[..., 3] > 0][:, :3] for x in (mo(24), mo(21), mo(1))]); nen = np.unique(nen, axis=0); dat = np.nonzero((mo(24)[..., 3] > 0).any(1))[0].max()
        for n, k in enumerate(ks):
            a = mo(k); co = a[..., 3] > 0; R, Gr, B = a[..., 0], a[..., 1], a[..., 2]
            nuoc = co & (B > 195) & (Gr > 160) & (B - R > 55) & (np.abs(a[..., None, :3] - nen).max(-1).min(-1) > 7); a[nuoc, :3] = XANH
            if h == 'south' and k in (3, 4, 5):     # vành nước lẫn màu dải lụa xanh ngọc
                g_ = co & near(a, (124, 218, 205), 25); lb, m = nd.label(g_ | (co & near(a, SANG, 25)) | nuoc, T8); sz = nd.sum(co, lb, range(1, m + 1)); a[g_ & (lb == 1 + int(sz.argmax())), :3] = XANH
            if (h, k) in JJ_CHAN:
                r = mo(JJ_CHAN[h, k]); x1 = np.nonzero((nd.label(r[..., 3] > 0, T8)[0] == 1 + int(np.argmax(nd.sum(r[..., 3] > 0, nd.label(r[..., 3] > 0, T8)[0], range(1, nd.label(r[..., 3] > 0, T8)[1] + 1))))).any(0))[0].min() + 16; a[dat - 24:, :x1] = r[dat - 24:, :x1]
            co = a[..., 3] > 0; lb, m = nd.label(co, T8); sz = nd.sum(co, lb, range(1, m + 1)); to = int(sz.argmax()); cn = nd.center_of_mass(co, lb, range(1, m + 1))
            for i in range(m):
                if i != to and not (k <= (14 if h == 'south' else 13) and sz[i] >= 4 and (h == 'south' or cn[i][0] < dat - 22)): a[lb == i + 1, 3] = 0
            Image.fromarray(a.astype(np.uint8)).save(f'{q}{n:02d}.png')
    v = json.load(open(D2 + 'viec.json')); v['chon'] = {h: 20 for h in JJ}; json.dump(v, open(D2 + 'viec.json', 'w'), indent=1)


# ---- JJJ (jjj_sen): từ thế chồm nhảy vọt lên, quạt giơ cao, rơi xuống quỳ và áp quạt xuống đất; đóa sen là tấm riêng (tools/vfx_sen_nu.py).
JJJ = {'east': (7, [24, 1, 2, 3, 5, 7, 9, 10, 11, 12, 13, 14, 15, 17, 20, 22, 23, 24]),
       'south': (9, [24, 1, 2, 4, 6, 7, 8, 10, 11, 13, 14, 15, 16, 18, 20, 22, 23, 24]),
       'north': (11, [24, 1, 2, 4, 6, 7, 8, 9, 10, 11, 12, 13, 15, 17, 20, 22, 23, 24])}

# ---- K (k_thien_nga): quạt vẽ vòng trên đầu rồi tung về trước, đứng một chân dáng thiên nga; lốc Băng Phong Toàn dùng chung với nam. Thả lốc ở khung 7.
KTN = {'east': (2, [24, 2, 3, 4, 5, 7, 9, 10, 11, 12, 13, 14, 16, 18, 20, 22, 23, 24]),
       'south': (7, [24, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 16, 18, 20, 21, 22, 23, 24]),
       'north': (6, [24, 3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14, 16, 18, 20, 21, 22, 23, 24])}


def jjj(don='jjj_sen', bo=None):
    bo = bo or JJJ; D2 = D.replace('j_mua', don)
    for h, (l, ks) in bo.items():
        q = f'{D2}lan20/{h}/'; os.makedirs(q, exist_ok=True); [os.remove(q + f) for f in os.listdir(q)]
        for n, k in enumerate(ks):
            a = np.array(Image.open(f'{D2}lan{l}/{h}/{k:02d}.png').convert('RGBA')); lb, m = nd.label(a[..., 3] > 0, T8); sz = nd.sum(lb > 0, lb, range(1, m + 1))
            for i in range(m):
                if sz[i] < 4: a[lb == i + 1, 3] = 0
            Image.fromarray(a).save(f'{q}{n:02d}.png')
    v = json.load(open(D2 + 'viec.json')); v['chon'] = {h: 20 for h in JJJ}; json.dump(v, open(D2 + 'viec.json', 'w'), indent=1)


if __name__ == '__main__':
    import sys; {'jj': jj, 'jjj': jjj, 'k': lambda: jjj('k_thien_nga', KTN)}.get((sys.argv + [''])[1], lam)()
