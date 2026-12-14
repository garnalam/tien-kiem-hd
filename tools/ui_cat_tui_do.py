"""Cat do PixelLab cua cua so Nhan vat + Tui do (tools/ui_tui_do.py) vao ui/tui_do/.
   khung.png -> cua_so.png (bo dai o vach ca ro day duoi); o.png -> tung o/nut; bieu_tuong.png -> 40 bieu tuong bt_XX.png (cat sat, can giua o 52x52)."""
import os
from PIL import Image
G = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = G + '/gen_ai/ui/tui_do/'
R = G + '/ui/tui_do/'
os.makedirs(R, exist_ok=True)

def sat(im):
    return im.crop(im.getbbox())

k = Image.open(V + 'khung.png').convert('RGBA')
k.crop((133, 64, 556, 302)).save(R + 'cua_so.png')

o = Image.open(V + 'o.png').convert('RGBA')
HOP = {'o_trang_bi': (4, 4, 60, 60), 'o_do_chon': (66, 7, 54, 54), 'o_do': (124, 7, 53, 54), 'tab': (183, 16, 85, 34),
       'tab_chon': (270, 16, 86, 34), 'vang': (358, 16, 96, 34), 'chu_thich': (1, 69, 194, 114), 'bien_ten': (199, 73, 141, 34),
       'bien_canh_gioi': (199, 113, 186, 32), 'dong': (401, 77, 43, 43), 'khung_chi_so': (4, 183, 244, 70),
       'thanh_tu_vi': (256, 163, 195, 23), 'be_nguoi': (323, 185, 70, 70)}
for t, (x, y, w, h) in HOP.items():
    c = sat(o.crop((x, y, x + w, y + h)))
    c.save(R + t + '.png')
    print(t, c.size)

b = Image.open(V + 'bieu_tuong.png').convert('RGBA')
TEN = ['thuoc_do', 'thuoc_xanh', 'thuoc_tim', 'la_thuoc', 'qua_do', 'nhan_sam', 'quang_lam', 'quang_sat', 'quang_vang',
       'thach_anh_tim', 'ngoc_bich', 'giay_vang', 'sach_lam', 'sach_tim', 'thu_tin', 'ban_do', 'thuong', 'kiem', 'cung',
       'gay', 'truong_thuy', 'quat', 'dai_dao', 'tieu_4', 'riu', 'dan_tranh', 'mu', 'giap', 'dai_lung', 'giay',
       'ngoc_boi', 'nhan', 'tim', 'giot_nuoc', 'kiem_cheo', 'khien', 'bao_kich', 'canh', 'vang', 'linh_thach']
for i, t in enumerate(TEN):
    x, y = (i % 8) * 57.1, [0, 50, 100, 151, 201][i // 8]
    c = b.crop((round(x), max(0, y - 4), round(x + 57), y + 56))
    # bo vun tu o hang tren/duoi lan sang: chi giu cum diem anh lon (>= 15 diem) gan giua o
    import numpy as np
    from scipy import ndimage
    a = np.array(c)
    lab, n = ndimage.label(a[..., 3] > 0, structure=np.ones((3, 3)))
    giu = np.zeros_like(lab, bool)
    for k, sl in enumerate(ndimage.find_objects(lab), 1):
        cy = (sl[0].start + sl[0].stop) / 2
        if (lab[sl] == k).sum() >= 15 and 4 <= cy <= a.shape[0] - 4 and (sl[0].start > 1 or sl[0].stop > 12) and (sl[0].stop < a.shape[0] - 1 or sl[0].start < a.shape[0] - 12):
            giu |= lab == k
    a[~giu] = 0
    c = Image.fromarray(a)
    bb = c.getbbox()
    c = c.crop(bb)
    n = Image.new('RGBA', (52, 52))
    s = min(1.0, 50 / max(c.size))
    if s < 1.0:
        c = c.resize((max(1, round(c.width * s)), max(1, round(c.height * s))), Image.NEAREST)
    n.alpha_composite(c, ((52 - c.width) // 2, (52 - c.height) // 2))
    n.save(R + 'bt_' + t + '.png')
    if bb[0] == 0 or bb[2] == 57:
        print('cham mep:', t, bb)
print('xong')
