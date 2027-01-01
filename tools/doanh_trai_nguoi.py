"""Bảng hình người của Doanh Trại: lính tập đâm thương, đội trưởng, lính ngồi ăn (đổi áo nâu sang xanh thép).   py -X utf8 tools/doanh_trai_nguoi.py"""
import re, sys, os
import numpy as np
from PIL import Image
from scipy import ndimage as nd
O, CX, CY = 160, 80, 140; A = 'gen_ai/ban_do/kim/doanh_trai/ai/'
s = open('tools/nhan_vat_kho.py', encoding='utf8').read()
def imp(p, khoi=False): pass                                                       # Godot tự tạo tệp .import khi nạp
i = s.index('def luu('); exec(s[i:s.index('\ndef lam(')], globals())
guong = lambda im: im.transpose(Image.FLIP_LEFT_RIGHT)
def o_(im, gx, gy, cx=CX):
    t = Image.new('RGBA', (O, O)); dx, dy = cx - gx, CY - gy; t.alpha_composite(im, (max(0, dx), max(0, dy)), (max(0, -dx), max(0, -dy))); return t
def bang(ten, hang):
    sh = Image.new('RGBA', (8 * O, 7 * O)); [sh.paste(o, (c * O, r * O)) for r, h in enumerate(hang) for c, o in enumerate(h)]; luu(sh, f'canh/nguoi/{ten}.png'); khoi(sh, f'canh/nguoi/{ten}_khoi.png')
def chan_dung(ten, im, x=None, r=53):
    b = im.getbbox(); x = x or int(np.median(np.where(np.array(im)[b[1]:b[1] + 40, :, 3] > 127)[1])); o = Image.new('RGBA', (160, 160)); o.paste(im.crop((x - r // 2, b[1] - 3, x - r // 2 + r, b[1] - 3 + r)).resize((160, 160), 0), (0, 0)); luu(o, f'ui/hoi_thoai/cd_{ten}.png')
mo = lambda k: Image.open(A + k + '.png').convert('RGBA')
# lính tập: thương dài nên thân đứng lệch 30 điểm về bên trái ô (nguoi_cho.gd: lech bù lại)
LECH = 30; f = [mo(f'dam_{i}') for i in range(8)]; d = [o_(k, 42, 105, CX - LECH) for k in f]; yen = [d[0]] * 8; tr = [guong(d[0])] * 8
bang('linh_tap', [yen, yen, tr, yen, yen, tr, d]); chan_dung('linh_tap', f[0], 40, 49)
g = [mo(f'dt_dung_{i}') for i in range(8)]; h = [mo(f'dt_ho_{i}') for i in range(8)]; yen = [o_(k, 68, 121) for k in g]
bang('doi_truong_thuong', [yen, yen, yen, yen, yen, yen, [o_(k, 68, 121) for k in h]]); chan_dung('doi_truong_thuong', g[0], 64, 57)
# lính ngồi ăn: áo nâu, tạp dề vàng -> xanh thép
for n in ('ban_nam_ngoi', 'ban_nam_ngoi_tay'):
    a = np.array(Image.open(f'canh/nguoi/{n}.png').convert('RGBA')).astype(float); r_, g_, b_ = a[..., 0], a[..., 1], a[..., 2]; L = r_ * .3 + g_ * .59 + b_ * .11
    yy = np.mgrid[:a.shape[0], :a.shape[1]][0] % O; than = yy > (89 if n == 'ban_nam_ngoi' else 77)
    mx, mn = a[..., :3].max(2), a[..., :3].min(2); sa = (mx - mn) / np.maximum(mx, 1)      # bão hòa: da đậm màu hơn vải
    ao = than & (a[..., 3] > 0) & (r_ > b_ + 9) & (((mx < 156) & ~((sa > .58) & (mx > 118))) | ((sa < .46) & (mx < 212)))
    for i, m in enumerate((.74, .88, 1.26)): a[..., i] = np.where(ao, L * m + 6, a[..., i])
    im = Image.fromarray(a.clip(0, 255).astype(np.uint8)); t = n.replace('ban_nam_ngoi', 'linh_ngoi'); luu(im, f'canh/nguoi/{t}.png'); khoi(im, f'canh/nguoi/{t}_khoi.png')
    if n == 'ban_nam_ngoi': chan_dung('linh_ngoi', im.crop((0, O, O, 2 * O)))
