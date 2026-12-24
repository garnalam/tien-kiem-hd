"""Tấm dáng trúng đòn thêm của quái: chien_dau/quai_pu.png (+_khoi), 18 cột x 3 hàng (ma, khi, coc), ô 96x72 chân (48, 64) như quai.png.
Cột: 0-1 gồng cứng · 2-4 đứng sững run rẩy · 5-9 khuỵu xuống rồi nằm rạp · 10-12 díp mắt lảo đảo · 13-17 nằm xuống ngủ. Khung vẽ ở tools/vfx_quai_pu.py, vfx_sinh_lien.py."""
import sys; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image
from scipy import ndimage as nd
from nhan_vat_kho import luu, khoi
Q = 'gen_ai/ket_qua/quai_pu/'; C = 'gen_ai/ket_qua/thuy/sinh_lien/coc_'
D = [[(Q + 'ma_khung_1', 4), (Q + 'ma_khung_1', 5)] + [(Q + 'ma_guc_1', i) for i in (4, 5, 6, 7, 8, 9, 10, 11)] + [(Q + 'ma_ngu_2', i) for i in (5, 6, 7, 8, 9, 10, 11, 12)],
     [(Q + 'khi_khung_1', 1), (Q + 'khi_khung_1', 2)] + [(Q + 'khi_guc_1', i) for i in (5, 6, 5, 7, 8, 9, 10, 11)] + [(Q + 'khi_ngu_1', i) for i in (3, 4, 5, 7, 8, 9, 10, 12)],
     [(C + 'khung', 4), (C + 'khung', 5)] + [(C + 'guc', i) for i in (4, 5, 6, 8, 9, 10, 11, 12)] + [(C + 'ngu', i) for i in (7, 8, 9, 9, 10, 11, 12)] + [(C + 'guc', 12)]]
W = Image.new('RGBA', (96 * 18, 216))
for r, ds in enumerate(D):
    for c, (d, i) in enumerate(ds):
        x = np.array(Image.open(f'{d}/{i:02}.png').convert('RGBA')); x[..., 3] = np.where(x[..., 3] > 127, 255, 0); l, n = nd.label(x[..., 3] > 0, np.ones((3, 3))); to = np.argmax(np.bincount(l.ravel())[1:]) + 1 if n else 0
        for k in range(1, n + 1):      # đốm hiệu ứng lạ AI vẽ thêm quanh con quái: bỏ
            if k != to and (l == k).sum() < 60: x[l == k] = 0
        W.paste(Image.fromarray(x), (c * 96, r * 72))
luu(W, 'chien_dau/quai_pu.png'); khoi(W, 'chien_dau/quai_pu_khoi.png')
