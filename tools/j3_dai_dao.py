"""Hỏa nam đại đao, đòn JJJ (nhảy bổ đao xuống đất) và chiêu K (giơ đao tụ lửa, chém xuống): chép khung AI sang Ghep,
dọn hạt bụi/tia sáng AI vẽ thừa.
- bỏ các mảng rời nhỏ (< NHO điểm ảnh) không dính vào người/đao
- XOA: {khung: [(x0,y0,x1,y1), ...]} xoá thủ công vùng còn hiệu ứng AI dính sát người
Kết quả: nam_dai_dao/dl/Ghep/animations/<J3|K>_dd_<ten>/<huong>.   Chạy: python tools/j3_dai_dao.py"""
import os, shutil, sys
import numpy as np
from PIL import Image
from scipy import ndimage
DL = 'gen_ai/ket_qua/hoa/nam_dai_dao/dl'
NHO = 40
DON = {  # ten ra: (nguon, huong, {khung: [hop xoa]}, khung xoa tia vang chanh, khung xoa vet xanh lam)
    'J3_dd_ngang': ('J3_dd_ngang', 'west', {7: [(29, 112, 40, 130), (67, 119, 86, 130)]}, (), ()),
    'J3_dd_xuong': ('J3_dd_xuong', 'south', {8: [(96, 143, 108, 152)]}, (), ()),
    'J3_dd_len':   ('J3_dd_len_v3', 'north', {}, (7, 8, 9, 10), ()),
    'K_dd_ngang':  ('K_dd_ngang', 'west', {13: [(28, 103, 41, 122), (77, 112, 88, 120)]}, (), ()),
    'K_dd_xuong':  ('K_dd_xuong', 'south', {12: [(57, 137, 97, 144)]}, (), ()),
    'K_dd_len':    ('K_dd_len_v3', 'north', {}, (), (13, 14, 15)),
}
def xanh(x):
    r, g, b = (x[..., i].astype(int) for i in range(3))
    return (g > 170) & (b > 170) & (r < 0.75 * b)
def chanh(x):
    """tia sáng vàng chanh AI vẽ: G gần bằng R, B thấp (khác vàng kim của đao/giáp, G/R ~0.7-0.8)"""
    r, g, b = (x[..., i].astype(int) for i in range(3))
    return (r > 140) & (g > 0.9 * r) & (b < 0.5 * r)
def don(im, xoa, vang=False, xl=False):
    x = np.array(im.convert('RGBA'))
    for x0, y0, x1, y1 in xoa:
        x[y0:y1, x0:x1, 3] = 0
    if vang:
        x[chanh(x), 3] = 0
    if xl:
        x[xanh(x), 3] = 0
    nhan, n = ndimage.label(x[..., 3] > 0, structure=np.ones((3, 3)))
    if n:
        co = ndimage.sum(np.ones_like(nhan), nhan, range(1, n + 1))
        for i, c in enumerate(co, 1):
            if c < NHO:
                x[nhan == i, 3] = 0
    return Image.fromarray(x)
def lam(ten):
    a, h, xoa, vang, xl = DON[ten]
    src = f'{DL}/Dao_sau_lung/animations/{a}/{h}'; ra = f'{DL}/Ghep/animations/{ten}/{h}'
    if os.path.isdir(ra): shutil.rmtree(ra)
    os.makedirs(ra)
    for f in sorted(os.listdir(src)):
        don(Image.open(f'{src}/{f}'), xoa.get(int(f[6:9]), []), int(f[6:9]) in vang, int(f[6:9]) in xl).save(f'{ra}/{f}')
    print(ten, '->', ra)
if __name__ == '__main__':
    for t in DON:
        if not sys.argv[1:] or t.split('_')[0] in sys.argv[1:]: lam(t)
