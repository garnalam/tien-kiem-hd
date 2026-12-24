"""Thổ rìu nam: dựng lại sach/ từ khung GỐC PixelLab (lan1), thay cho bước lọc màu của don_gen.xem (bước đó xoá luôn thép sáng nên lưỡi rìu vỡ).
   Khung gốc sạch thì giữ nguyên từng điểm. Khung có vệt / tia sáng: chỉ chỗ bị che mới lấy lại điểm ảnh của khung sạch kề bên cùng thế (tự khớp vị trí).
   python tools/sua_riu_nam.py   rồi   python tools/don_ghep.py tho_riu"""
import os
import numpy as np
from PIL import Image
from scipy import ndimage
G = 'gen_ai/don_moi/tho_riu/'; O8 = np.ones((3, 3), bool)

# (đòn, hướng) -> danh sách khung ra; mỗi khung = (khung gốc, khung sạch để mượn) ; khung viết 'k9' = lấy ở đòn k
BANG = {
 ('j1', 'east'): {7: ['9'], 8: ['9'], 9: ['10']},
 ('j1', 'south'): {3: [], 4: [], 5: [], 6: [], 7: [], 8: ['11'], 9: ['11'], 10: ['11'], 11: []},
 ('j1', 'north'): {6: ['5'], 7: ['5'], 8: ['11'], 9: ['11'], 10: ['11']},
 ('j2', 'south'): {9: ['10']},
 ('j3', 'east'): {11: ['13'], 12: ['13']},
 ('j3', 'south'): {6: ['5'], 8: ['14'], 9: ['14'], 10: ['14'], 11: ['14'], 12: ['14'], 13: ['14']},
 ('k', 'east'): {10: ['15'], 11: ['12', '15'], 12: ['15'], 13: ['15'], 14: ['15']},
 ('k', 'south'): {11: ['10', '15'], 12: ['10', '15'], 13: ['15'], 14: ['15']},
 ('k', 'north'): {12: ['15'], 13: ['15'], 14: ['15']}}
# vùng hỏng nặng (vệt đè lên mép lưỡi, lưỡi thủng ngay từ khung gốc): lấy cả vùng (x0, y0, x1, y1) từ khung sạch, tự khớp vị trí
_P = (94, 60, 140, 140)
HOP = {('j1', 'south'): {4: [((0, 28, 52, 92, 54, 0.66), ['k:5', 'k:4', 'k:6', 'j2:3'])], 5: [((0, 28, 50, 112), ['j2:5', 'j2:4'])], 6: [((0, 28, 50, 112), ['j2:5', 'j2:4'])],
                         7: [((0, 28, 46, 114), ['j2:5', 'j2:4'])], **{k: [(_P, ['j2:10', 'j2:11'])] for k in (8, 9, 10, 11)}},
       ('k', 'north'): {k: [((88, 90, 140, 140), ['15'])] for k in (11, 12, 13)},
       ('k', 'south'): {11: [((97, 66, 140, 140), ['10'])], 12: [((97, 66, 140, 140), ['15'])]},
       ('k', 'east'): {10: [((91, 60, 140, 130), ['j3:7', 'j1:8', '11'])]},
       ('j3', 'south'): {k: [((0, 0, 44, 140), ['14']), ((108, 98, 124, 116), ['14'])] for k in range(8, 14)}}
# móc vàng AI vẽ thừa dưới đuôi cán: xoá vùng
XOA = {('k', 'north'): {11: (0, 88, 51, 140)},
       ('j3', 'south'): {14: (0, 97, 43, 140), 15: (0, 98, 43, 140), 16: (0, 99, 43, 140)}}
# vụn trắng còn sót cạnh lưỡi / giữa hai chân: xoá điểm sáng trong vùng
VUN = {('j1', 'south'): {3: (76, 31, 82, 36), 4: (18, 56, 30, 66), 8: (60, 96, 90, 118), 9: (60, 96, 90, 118), 10: (60, 96, 90, 118)}}
# thứ tự khung ra (mặc định: đủ khung gốc)
THU_TU = {('j2', 'east'): [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
          ('j2', 'south'): [0, 1, 2, 3, 4, 5, 6, 7, 9, 10, 10, 11, 12],                       # 8: tia xanh che gần hết lưỡi
          ('j3', 'south'): [0, 1, 2, 3, 4, 5, 6, 8, 8, 9, 10, 11, 12, 13, 14, 15, 16],               # 7: chớp trắng che cả người
          ('k', 'north'): [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 9, 11, 12, 13, 14, 15, 16],                    # 10: giống hệt 9 nhưng có vệt
          ('j3', 'east'): [0, 1, 2, 3, 4, 5, 6, 7, 11, 12, 13, 14, 15, 16],
          # lên: khung gốc j3 vẽ cụt lưỡi (giơ lên cụt đầu, bổ xuống cụt đáy + cạnh phải) -> dùng đoạn giơ / bổ của K cùng hướng, lưỡi đủ
          ('j3', 'north'): [0, 1] + [('k', i) for i in (8, 8, 9, 9, 9, 11, 12, 12, 13, 13, 14, 14, 15, 15, 16)]}


def mo(d, h, i): return np.array(Image.open(f'{G}{d}/lan1/{h}/{i:02d}.png').convert('RGBA')).astype(int)


def sang(x, t=226):
    """điểm nghi là vệt trắng / tia xanh"""
    v = x[..., 3] > 0; lo = x[..., :3].min(2); hi = x[..., :3].max(2)
    return v & (((lo >= t) & (hi - lo < 22)) | ((x[..., 2] > x[..., 0] + 28) & (hi > 120)) | (x[..., 3] < 200))


def muon(x, e, ds, ten):
    """e: mặt nạ hiệu ứng. Từng mảng: khớp khung sạch theo phần còn nguyên quanh mảng rồi lấy điểm ảnh thay."""
    ra = x.copy(); lb, n = ndimage.label(ndimage.binary_dilation(e, O8, 2)); H, W = e.shape
    for k in range(1, n + 1):
        c = (lb == k) & e; ys, xs = np.nonzero(c); y0, y1, x0, x1 = max(ys.min() - 14, 0), min(ys.max() + 15, H), max(xs.min() - 14, 0), min(xs.max() + 15, W)
        tot = (1e9,)
        for di, d in enumerate(ds):
            P = np.pad(d, ((16, 16), (16, 16), (0, 0))); A = x[y0:y1, x0:x1]; m = ~ndimage.binary_dilation(e, O8)[y0:y1, x0:x1]
            for dy in range(-14, 15):
                for dx in range(-14, 15):
                    B = P[y0 + 16 + dy:y1 + 16 + dy, x0 + 16 + dx:x1 + 16 + dx]
                    a, b = A[..., 3] > 0, B[..., 3] > 0; s = np.abs(A[..., :3] - B[..., :3]).sum(2) * (a & b) + 300 * (a ^ b)
                    s = (s * m).sum() / max(m.sum(), 1) + (abs(dx) + abs(dy)) * .05 + di * .5
                    if s < tot[0]: tot = (s, di, dx, dy)
        s, di, dx, dy = tot; P = np.pad(ds[di], ((16, 16), (16, 16), (0, 0))); B = P[16 + dy:H + 16 + dy, 16 + dx:W + 16 + dx]
        khac = (np.abs(x[..., :3] - B[..., :3]).max(2) > 26) | ((x[..., 3] > 0) != (B[..., 3] > 0))
        t = c & khac
        for _ in range(2):      # quầng nhạt sát mảng: sáng / xanh hơn khung sạch thì cũng thay
            q = ndimage.binary_dilation(t, O8) & ~t & khac & (x[..., 3] > 0) & (x[..., :3].min(2) > 60) & (x[..., :3].max(2) - x[..., :3].min(2) < 60)
            t |= q
        ra[t] = B[t]
        if c.sum() > 12: print(f'  {ten} mảng {c.sum():4d} mượn {di} lệch {dx},{dy} sai {s:.1f}')
    return ra


def bo_roi(x):
    """bỏ mảnh rời khỏi người + rìu"""
    l, n = ndimage.label(x[..., 3] > 0, O8)
    if n > 1: x[l != np.argmax(np.bincount(l.ravel())[1:]) + 1] = 0
    return x


def bo_vet(x):
    """vệt trắng ngoài người, không mượn: vệt là mảng đều màu (>=226), kèm bóng nhạt mép vệt"""
    e = sang(x); l, n = ndimage.label(e, O8); z = np.bincount(l.ravel()); z[0] = 0; e = z[l] >= 10
    for _ in range(2):
        nen = ndimage.binary_dilation(x[..., 3] == 0, O8) | ndimage.binary_dilation(e, O8)
        e |= ndimage.binary_dilation(e, O8) & nen & (x[..., 3] > 0) & (x[..., :3].min(2) >= 205) & ~ndimage.binary_dilation(x[..., :3].max(2) < 90, O8)
    x[e] = 0; return x


_nho = {}


def nguon(d, h, s): return khung(*(s.split(':')[0], h, int(s.split(':')[1])) if ':' in s else (d, h, int(s)))


def xam(x): return (x[..., 3] > 0) & (x[..., :3].max(2) - x[..., :3].min(2) < 26) & (x[..., :3].max(2) > 70)


def chi_riu(x):
    """chỉ giữ rìu của khung cho mượn: bỏ mảnh áo choàng xanh rêu (và viền tối của nó) dính cạnh lưỡi"""
    x = x.copy(); r, g, b = x[..., 0], x[..., 1], x[..., 2]; v = x[..., 3] > 0
    vang = v & (r > g + 14) & (r > 60); reu = v & ~vang & (g > b + 12) & (r < 150)
    x[reu] = 0; tot = ndimage.binary_dilation(xam(x) | vang, O8); x[(x[..., 3] > 0) & (x[..., :3].max(2) <= 70) & ~tot] = 0
    return x


def thay_hop(x, hop, ds, ten):
    cheo = hop[4:]; x0, y0, x1, y1 = hop[:4]; H, W = x.shape[:2]; x1, y1 = min(x1, W), min(y1, H); tot = (1e9,)
    X0, Y0, X1, Y1 = max(x0 - 6, 0), max(y0 - 6, 0), min(x1 + 6, W), min(y1 + 6, H); A = x[Y0:Y1, X0:X1]; m = ~ndimage.binary_dilation(sang(x), O8)[Y0:Y1, X0:X1]
    for di, d in enumerate(ds):
        P = np.pad(d, ((24, 24), (24, 24), (0, 0)))
        for dy in range(-22, 23):
            for dx in range(-22, 23):
                B = P[Y0 + 24 + dy:Y1 + 24 + dy, X0 + 24 + dx:X1 + 24 + dx]; a, b = A[..., 3] > 0, B[..., 3] > 0
                s = ((np.abs(A[..., :3] - B[..., :3]).sum(2) * (a & b) + 300 * (a ^ b)) * m).sum() / m.sum() + (abs(dx) + abs(dy)) * .02
                if s < tot[0]: tot = (s, di, dx, dy)
    s, di, dx, dy = tot; P = np.pad(ds[di], ((24, 24), (24, 24), (0, 0))); x = x.copy()
    B = chi_riu(P)[24 + dy:24 + dy + H, 24 + dx:24 + dx + W] if ten.startswith(('j1 south', 'k south')) else P[24 + dy:24 + dy + H, 24 + dx:24 + dx + W]
    Y, X = np.mgrid[:H, :W]; m = (X >= x0) & (X < x1) & (Y >= y0) & (Y < y1)
    if cheo: m &= Y < cheo[0] + (X - 26) * cheo[1]      # chỉ lấy nửa lưỡi phía trên cán
    if not ten.startswith('j1 south 4'): giu = np.zeros_like(m)
    else: giu = m & ~xam(x) & ~sang(x) & (x[..., 3] > 0) & (X > 48)      # tóc của khung này
    m &= ~giu; x[m] = B[m]; print(f'  {ten} vùng {hop} lấy {di} lệch {dx},{dy} sai {s:.1f}'); return x


def khung(d, h, i):
    if (d, h, i) in _nho: return _nho[d, h, i]
    x = mo(d, h, i); t = f'{d} {h} {i}'; ds = BANG.get((d, h), {}).get(i)
    if (d, h) in XOA and i in XOA[d, h]: x0, y0, x1, y1 = XOA[d, h][i]; x[y0:y1, x0:x1] = 0
    if ds is not None: x = muon(x, sang(x), [nguon(d, h, s) for s in ds], t) if ds else bo_vet(x)
    for hop, ds in HOP.get((d, h), {}).get(i, []): x = thay_hop(x, hop, [nguon(d, h, s) for s in ds], t)
    if i in VUN.get((d, h), {}):
        x0, y0, x1, y1 = VUN[d, h][i]; o = x[y0:y1, x0:x1]; lo = o[..., :3].min(2); o[lo >= 150] = 0
    x = bo_roi(x)
    for y_, x_ in zip(*np.nonzero((x[..., 3] > 0) & (x[..., 2] > x[..., 0] + 28))):      # chấm xanh lẻ còn sót trên thép: màu trung vị quanh nó
        v = x[y_ - 1:y_ + 2, x_ - 1:x_ + 2].reshape(-1, 4); v = v[(v[:, 3] > 0) & (v[:, 2] <= v[:, 0] + 28)]
        if len(v): x[y_, x_, :3] = np.median(v[:, :3], 0)
    l, n = ndimage.label(x[..., 3] == 0)      # lỗ thủng 1-3 điểm trong người / rìu: màu trung vị quanh lỗ
    for k in np.nonzero(np.bincount(l.ravel()) <= 3)[0]:
        for y_, x_ in zip(*np.nonzero(l == k)) if k else ():
            v = x[max(y_ - 1, 0):y_ + 2, max(x_ - 1, 0):x_ + 2].reshape(-1, 4); v = v[v[:, 3] > 0]
            if len(v) >= 6: x[y_, x_] = [*np.median(v[:, :3], 0), 255]
    _nho[d, h, i] = x; return x


if __name__ == '__main__':
    for d in ('k',):      # J, JJ, JJJ nay do tools/don_riu_nam.py vẽ (23/12)
        for h in ('east', 'south', 'north'):
            n = len([f for f in os.listdir(f'{G}{d}/lan1/{h}') if f.endswith('.png')]); q = f'{G}{d}/sach/{h}'; os.makedirs(q, exist_ok=True)
            for f in os.listdir(q): os.remove(f'{q}/{f}')
            for k, s in enumerate(THU_TU.get((d, h), range(n))):
                x = khung(s[0], h, s[1]) if isinstance(s, tuple) else khung(d, h, s)
                Image.fromarray(x.astype(np.uint8)).save(f'{q}/{k:02d}.png')
            print(d, h, k + 1)
