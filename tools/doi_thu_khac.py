"""Đối thủ phụ cho ảnh động nhiều địch: lấy khung thật trong game của nhân vật bất kỳ (combo, di chuyển, trung2, nga2). khung(ten, kieu, k) -> ảnh nhìn TRÁI, (x giữa chân, y chân)"""
import numpy as np
from PIL import Image
from scipy import ndimage as nd
_h = {}
def _chan(c):      # y chân thấp nhất và x giữa hai bàn chân
    a = np.array(c)[..., 3] > 0; w = a.shape[1]; g = a[:, w // 2 - 14:w // 2 + 14]; y = int(np.nonzero(g.any(1))[0][-1]); return y + 1
def _to(a): L, n = nd.label(a[..., 3] > 0, np.ones((3, 3))); v = np.bincount(L.ravel(), minlength=n + 1); v[0] = 0; a[L != v.argmax()] = 0; return a
def khung(ten, kieu, k):
    q = (ten, kieu, k)
    if q in _h: return _h[q]
    if kieu in ('j1', 'dau'):
        a = _h.get((ten, 'c')) or _h.setdefault((ten, 'c'), Image.open(f'chien_dau/{ten}_combo.png').convert('RGBA')); w = a.height // 20; r = 18 * w if kieu == 'dau' else 0; c = a.crop((k * w, r, k * w + w, r + w)); p = (w // 2, _chan(a.crop((0, 0, w, w))))
    elif kieu == 'chay':
        m = _h.get((ten, 'm')) or _h.setdefault((ten, 'm'), Image.open(f'nhan_vat/{ten}_di_chuyen.png').convert('RGBA')); c = m.crop((k % 16 * 112, 896, k % 16 * 112 + 112, 1008)); p = (56, _chan(m.crop((0, 896, 112, 1008))))
    else:
        doc = lambda i: np.array(Image.open(f'gen_ai/don_moi/{ten}/{kieu}/lan1/east/{i:02d}.png').convert('RGBA')); z = doc(0); y = int(np.nonzero(z[..., 3].any(1))[0][-1]); x = np.nonzero(z[y - 5:y + 1, :, 3].any(0))[0]; c = Image.fromarray(_to(doc(k))).transpose(Image.FLIP_LEFT_RIGHT); p = (c.width - int((x[0] + x[-1]) / 2), y + 1)
    _h[q] = (c, p); return _h[q]
def khung_doc(ten, kieu, k, hh):      # như trên nhưng nhìn xuống / lên ('south' / 'north'); chỉ có 'j1' và 'chay' ('dau' chỉ có hình nhìn ngang)
    if kieu == 'dau': return khung(ten, kieu, k)
    q = (ten, kieu, k, hh)
    if q not in _h:
        r = {'south': 1, 'north': 2}[hh]
        if kieu == 'j1': khung(ten, 'j1', 0); a = _h[(ten, 'c')]; w = a.height // 20; _h[q] = (a.crop((k * w, r * 3 * w, k * w + w, (r * 3 + 1) * w)), khung(ten, 'j1', 0)[1])
        else: khung(ten, 'chay', 0); m = _h[(ten, 'm')]; y = {1: 7, 2: 6}[r] * 112; _h[q] = (m.crop((k % 16 * 112, y, k % 16 * 112 + 112, y + 112)), khung(ten, 'chay', 0)[1])
    return _h[q]
if __name__ == '__main__':
    from PIL import ImageDraw
    T = ['hoa_dai_dao', 'hoa_dai_dao_nu', 'thuy_quat_nam', 'hoa_tieu4_nam']; Q = [('chay', 0), ('chay', 5), ('j1', 0), ('j1', 3), ('j1', 6), ('j1', 9), ('trung2', 3), ('trung2', 5), ('trung2', 9), ('nga2', 3), ('nga2', 5), ('nga2', 7), ('nga2', 9)]
    V = Image.new('RGB', (len(Q) * 150, len(T) * 150), (120, 124, 116)); d = ImageDraw.Draw(V)
    for i, t in enumerate(T):
        for j, (a, b) in enumerate(Q): c, p = khung(t, a, b); V.paste(c, (j * 150 + 75 - p[0], i * 150 + 125 - p[1]), c); d.line((j * 150, i * 150 + 125, j * 150 + 149, i * 150 + 125), fill='gray'); d.text((j * 150 + 3, i * 150 + 3), f'{a}{b}', fill='yellow')
    V.save('gen_ai/ket_qua/kim/lam_lai/giao_nam/soi_dich.png')
