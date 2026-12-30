"""Lợn rừng và chuột đồng, quái Đồi Bậc Thang (user chọn lợn mẫu 1, chuột mẫu 2 ngày 30/12/2026).   py -X utf8 tools/quai_doi_bac_thang.py [ảnh xem thử]
   Hình PixelLab gen_ai/ban_do/tho/doi_bac_thang/quai/<lon|chuot>_<cử động>_<khung>.png (168x120, chân ở hàng 113), quay mặt sang phải.
   -> chien_dau/lon_rung.png (+_khoi): ô 112x80, chân ở hàng 75. 45 cột như bò hoang: đứng 0-3, đi 4-11, lao 12-19, cào đất 20-27, hất nanh 28-35, trúng đòn 36, ngã 37-44.
   -> chien_dau/chuot_dong.png (+_khoi): ô 88x64, chân ở hàng 59. 37 cột như sói: đứng 0-3, đi 4-11, chạy 12-19, thu mình rồi vồ cắn 20-27, trúng đòn 28, ngã 29-36.
   Bù nhìn rơm ở tools/quai_bu_nhin.py."""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
sys.path.insert(0, 'tools')
from nhan_vat_kho import luu, khoi
from quai_vach_day_leo import thu, bang
Q = 'gen_ai/ban_do/tho/doi_bac_thang/quai/'
def mo(t):                                                                                   # chỉ giữ thân: bỏ vệt vung, bụi, bóng mờ hình vẽ thêm vào
    a = np.array(Image.open(f'{Q}{t}.png').convert('RGBA')); a[a[..., 3] < 128] = 0; a[a[..., 3] > 0, 3] = 255; m = a[..., :3].astype(int)
    if t.startswith('chuot_nga'): a[(np.ptp(m, -1) < 16) & (m.mean(-1) > 80) & (m.mean(-1) < 190)] = 0
    lb, n = nd.label(a[..., 3] > 0, np.ones((3, 3))); d = nd.sum(a[..., 3] > 0, lb, range(n + 1)); d[0] = 0; a[lb != d.argmax()] = 0; return a
day = lambda a: int(np.nonzero(a[..., 3].any(1))[0].max())
def bo(con, cd, ds, k, CW, CH, tam, chan):
    A = {i: mo(f'{con}_{cd}_{i}') for i in set(ds)}; y = max(day(a) for a in A.values()) if cd != 'nga' else None      # cả đoạn chung một mặt đất, giữ được nhịp nhấc khỏi đất; riêng lúc ngã thì con nào cũng chạm đất
    return [thu(A[i], k, CW, CH, (tam, y or day(A[i])), (CW // 2, chan)) for i in ds]
L8 = tuple(range(1, 9))
def lon(): f = lambda cd, *ds: bo('lon', cd, ds, .58, 112, 80, 80, 75); return f('dung', 1, 2, 3, 4) + f('di', *L8) + f('lao', *L8) + f('cao', *L8) + f('hat', 4, 5, 6, 7, 8, 8, 1, 1) + f('hat', 5) + f('nga', 2, 4, 5, 6, 7, 8, 8, 8)
def chuot(): f = lambda cd, *ds: bo('chuot', cd, ds, .5, 88, 64, 86, 59); return f('dung', 1, 2, 3, 4) + f('di', *L8) + f('chay', *L8) + f('can', *L8) + f('nga', 3) + f('nga', 3, 4, 5, 6, 7, 8, 8, 8)
if __name__ == '__main__':
    B = {}
    for t, F, w, h in (('lon_rung', lon(), 112, 80), ('chuot_dong', chuot(), 88, 64)): W = bang(F, w, h); luu(W, f'chien_dau/{t}.png'); khoi(W, f'chien_dau/{t}_khoi.png'); B[t] = (F, w, h); print(t, W.size, len(F))
    if len(sys.argv) > 1:
        nv = Image.open('nhan_vat/di_chuyen.png').convert('RGBA').crop((0, 0, 72, 72)); T = Image.new('RGB', (1344, 80 * 4 + 64 * 3), (112, 138, 74)); y = 0
        for t, (F, w, h) in B.items():
            n = 1344 // w
            for i, q in enumerate(F): T.paste(q, (i % n * w, y + i // n * h), q)
            y += -(-len(F) // n) * h; T.paste(nv, (1260, y - 78), nv)
        T.save(sys.argv[1])
