"""Chim ưng và hạc Tuyết Lĩnh (user chọn mẫu 1 cho cả hai, 29/12/2026).   python -X utf8 tools/quai_tuyet_linh.py [ảnh xem thử]   (ở thư mục project)
   Hình PixelLab gen_ai/ban_do/kim/tuyet_linh/quai/chim_ung/<bay|danh|dau|nga|dap|yen>_<khung>.png (144x144, vuốt ở hàng 128), hac/<dung|ria>_<khung>.png (112x128).
   -> chien_dau/chim_ung.png (+_khoi): ô 104x88, vuốt ở hàng 78. 38 cột: vỗ cánh 0-7, giương vuốt 8-9, sà xuống quắp 10-15, kêu 16, trúng đòn 17, rơi xuống 18-25, đáp xuống gập cánh 26-33 (chạy ngược là cất cánh), đậu ngoái đầu 34-37.
   -> canh/kim/tuyet_linh/hac.png: hạc trắng trên đá, ô 72x80, chân ở hàng 74. 12 cột: đứng 0-3, rỉa lông 4-11."""
import sys, os
import numpy as np
from PIL import Image
from scipy import ndimage as nd
sys.path.insert(0, 'tools')
from nhan_vat_kho import luu, khoi
import quai_bang_ho as qb
qb.G = 'gen_ai/ban_do/kim/tuyet_linh/quai/'; mo, thu, ghep = qb.mo, qb.thu, qb.ghep
KU, KH = .56, .60; O_U, O_H = (104, 88, 78), (72, 80, 74)
D_U = [(f'bay_{i}', 0) for i in range(1, 9)] + [('danh_1', -2), ('danh_2', -3), ('danh_3', 0), ('danh_4', 2), ('danh_5', 3), ('danh_6', 2), ('danh_7', 1), ('danh_8', 0), ('dau_4', 0), ('dau_2', -3)] + [(f'nga_{i}', 0) for i in range(1, 9)] + [(f'dap_{i}', 0) for i in range(1, 9)] + [(f'yen_{i}', 0) for i in range(1, 5)]
D_H = [f'dung_{i}' for i in range(1, 5)] + [f'ria_{i}' for i in range(1, 9)]
def chim(): return ghep([thu(mo('chim_ung', t), KU, O_U, dx, 0, (72, 128)) for t, dx in D_U])
def hac(): return ghep([thu(mo('hac', t), KH, O_H, 0, 0, (56, 124)) for t in D_H])
if __name__ == '__main__':
    os.makedirs('canh/kim/tuyet_linh', exist_ok=True); c, h = chim(), hac(); luu(c, 'chien_dau/chim_ung.png'); khoi(c, 'chien_dau/chim_ung_khoi.png'); luu(h, 'canh/kim/tuyet_linh/hac.png'); khoi(h, 'canh/kim/tuyet_linh/hac_khoi.png'); print(c.size, c.width / 104, h.size, h.width / 72)
    if len(sys.argv) > 1:
        T = Image.new('RGB', (1352, 88 * 3 + 80 + 90), (120, 152, 200))
        for i in range(38): q = c.crop((i * 104, 0, i * 104 + 104, 88)); T.paste(q, (i % 13 * 104, i // 13 * 88), q)
        T.paste(h, (0, 268), h); x = 10
        for f, w, hh, s in (('cuop', 98, 76, 0), ('quai_tuyet', 112, 80, 0)): q = Image.open(f'chien_dau/{f}.png').convert('RGBA').crop((0, 0, w, hh)); T.paste(q, (x, 350), q); x += 120
        q = c.crop((0, 0, 104, 88)); T.paste(q, (x, 344), q); q = c.crop((33 * 104, 0, 34 * 104, 88)); T.paste(q, (x + 200, 344), q); q = h.crop((0, 0, 72, 80)); T.paste(q, (x + 110, 348), q); T.resize((T.width, T.height), 0).save(sys.argv[1])
