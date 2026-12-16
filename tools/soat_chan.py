"""Soát tấm đánh so với tấm đi lại: khung đầu mỗi đòn phải đứng đúng chỗ như lúc đứng yên (không nhấc khỏi đất, không lệch ngang).
Dò vị trí đầu nhân vật (giống nhau ở 2 tấm) rồi so khoảng cách tới điểm chân. In (lệch ngang, lệch dọc; dọc âm = bị nhấc lên).
  python tools/soat_chan.py [nv...]"""
import sys
import numpy as np
from PIL import Image
from scipy.signal import fftconvolve
from don_ghep import O_RIENG
NV = "kim_giao kim_giao_nu kim_kiem kim_kiem_nam moc_cung moc_cung_nu moc_gay moc_gay_nam thuy_truong thuy_truong_nu thuy_quat thuy_quat_nam hoa_dai_dao hoa_dai_dao_nu hoa_tieu4 hoa_tieu4_nam tho_dan_nam tho_dan_nu tho_riu tho_riu_nu".split()


def dau(n, hang):
    """Vùng đầu (28 điểm ảnh từ đỉnh đầu, quanh trục người) của hình đứng yên và toạ độ so với điểm chân."""
    m = Image.open(f'nhan_vat/{n}_di_chuyen.png').convert('RGBA'); o = m.height // 9
    a = np.array(m.crop((0, hang * o, o, hang * o + o))).astype(float); c = o // 2
    v = a[:, c - 13:c + 14, 3] > 127
    y0 = int(np.nonzero(v.sum(1) > 5)[0][0]); return a[y0:y0 + 30, c - 15:c + 16], -15, y0 - (c + 32)


def lech(n, hang_di, hang_danh):
    t, tx, ty = dau(n, hang_di)
    c = Image.open(f'chien_dau/{n}_combo.png').convert('RGBA')
    O, CX, CY = O_RIENG.get(n, (150, 75, 112)); a = np.array(c.crop((0, hang_danh * O, O, hang_danh * O + O))).astype(float)
    w = (t[..., 3] > 127).astype(float); A = np.where(a[..., 3:] > 127, a[..., :3], -120); s = 0
    for k in range(3):
        T = t[..., k] * w; s = s + (w * t[..., k] ** 2).sum() - 2 * fftconvolve(A[..., k], T[::-1, ::-1], 'valid') + fftconvolve(A[..., k] ** 2, w[::-1, ::-1], 'valid')
    Y, X = np.mgrid[:s.shape[0], :s.shape[1]]; s[(abs(X - CX - tx) > 24) | (abs(Y - CY - ty) > 9)] = 1e12      # chỉ dò quanh chỗ đúng, khỏi bắt nhầm vào vũ khí
    y, x = np.unravel_index(s.argmin(), s.shape); return (int(x - CX - tx), int(y - CY - ty), int((s.min() / w.sum() / 3) ** 0.5))


if __name__ == '__main__':
    for n in sys.argv[1:] or NV:
        print(f'{n:15}', *[f"{h}: " + ' '.join('%d,%d(%d)' % lech(n, d, r) for r in rs) + ' |' for h, d, rs in (('ngang', 2, (0, 1, 2, 9)), ('xuong', 1, (3, 4, 5, 10)), ('len', 0, (6, 7, 8, 11)))])
