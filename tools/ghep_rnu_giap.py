"""Bộ hình rìu nữ lúc đang mặc Kim Ngưu Giáp (chiêu 2): đứng, đi, chạy, lướt, J / JJ / JJJ / K. Khung người và vệt rìu sừng trâu đúng như ảnh động chiêu 2 đã duyệt (tools/gif_chieu_riu_nu_giap.py), hình đi lại: tools/chieu_riu_nu_giap.py gdung, gdi, gchay.
python tools/ghep_rnu_giap.py  -> nhan_vat/tho_riu_nu_giap_di_chuyen.png, chien_dau/tho_riu_nu_giap_combo.png (+ _khoi, .gd)"""
import sys, glob; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image, ImageOps
from nhan_vat_kho import luu, khoi
import gif_chieu_riu_nu_giap as gg, gif_chieu_riu_nu_bai as g
N = gg.N; CH = {'east': (88, 160), 'south': (96, 136), 'north': (96, 160)}; HU = ('east', 'south', 'north'); g.CHON[0] = 'C'
def kh(t, h, s, k):
    a = g.khung_nguoi(f'{N}{t}/{h}_{s}/', k)[0]
    if t[0] != 'g': return a
    from scipy import ndimage as nd      # hình đi lại: chỉ giữ người và rìu, bỏ mẩu vệt trắng rời
    a = np.array(a); M = a[..., 3] > 0; a[M & ~nd.binary_opening(M, np.ones((3, 3))) & (a[..., :3].min(-1) > 150)] = 0      # mẩu vệt trắng mỏng còn dính ở mép lưỡi rìu
    L, _ = nd.label(a[..., 3] > 0, np.ones((3, 3))); z = np.bincount(L.ravel()); z[0] = 0; a[L != z.argmax()] = 0; return Image.fromarray(a)


def dat(a, h, w, H, cx, cy, vet=None, truoc=True):      # đặt chân vào (cx, cy) của ô; ngang thì soi gương (tấm game quay trái)
    x, y = CH[h]; o = Image.new('RGBA', (w, H)); L = [(a, 0), (vet, 24)] if truoc else [(vet, 24), (a, 0)]
    for im, l in L:
        if im is None: continue
        if h == 'east': im = ImageOps.mirror(im); px = cx - (im.width - 1 - x - l)
        else: px = cx - x - l
        t = Image.new('RGBA', (w, H)); t.paste(im, (px, cy - y - l)); b = im.getbbox(); assert not b or (px + b[0] >= 0 and px + b[2] <= w and cy - y - l + b[1] >= 0 and cy - y - l + b[3] <= H), ('tràn ô', h, b, px, cy - y - l); o.alpha_composite(t)
    return o


def di():
    B = {'dung': {'len': ('gdung', 'north', 1, 0, 16), 'xuong': ('gdung', 'south', 1, 0, 16), 'trai': ('gdung', 'east', 1, 0, 16)},
         'di': {'len': ('gdi', 'north', 2, 8, 8), 'xuong': ('gdi', 'south', 1, 8, 8), 'trai': ('gdi', 'east', 2, 1, 8)}, 'chay': {'len': ('gchay', 'north', 2, 6, 7), 'xuong': ('gchay', 'south', 1, 5, 8), 'trai': ('gchay', 'east', 2, 9, 8)}}
    O = 160; T = Image.new('RGBA', (O * 16, O * 9))
    for r, (k, h) in enumerate((k, h) for k in ('dung', 'di', 'chay') for h in ('len', 'xuong', 'trai')):
        t, hh, s, k0, P = B[k][h]
        for c in range(16): T.paste(dat(kh(t, hh, s, k0 + (c if P == 16 else c * P // 16)), hh, O, O, 80, 112), (c * O, r * O))
    luu(T, 'nhan_vat/tho_riu_nu_giap_di_chuyen.png'); khoi(T, 'nhan_vat/tho_riu_nu_giap_di_chuyen_khoi.png')


def bai(h):      # mỗi đòn: (khung trước lúc trúng), khung trúng, (khung sau), số vệt; khung = (đoạn, hạt, số khung, giây)
    d1, d2 = 'd1', 'd2'
    if h == 'east':
        J = ([(d1, 1, 2, .04), (d1, 1, 3, .04), (d1, 1, 4, .06), (d1, 1, 5, .05)], [(d1, 1, 10, .06), (d1, 1, 11, .06), (d1, 1, 12, .06), (d1, 1, 13, .08), (d1, 1, 30, .07), (d1, 1, 31, .07), (d1, 1, 32, .06), (d1, 1, 33, .06), (d1, 1, 34, .06), (d1, 1, 35, .08)], 0)
        JJ = ([(d2, 1, 2, .035), (d2, 1, 3, .035), (d2, 1, 5, .05), (d2, 1, 8, .05), (d2, 1, 9, .04)], [(d2, 1, 12, .07), (d2, 1, 13, .06), (d2, 1, 14, .05), (d2, 1, 15, .05), (d2, 1, 16, .06), (d2, 1, 34, .06), (d2, 1, 35, .06), (d2, 1, 36, .08)], 3)
        JJJ = ([(d2, 1, 20, .05), (d2, 1, 21, .05), (d2, 1, 22, .09), (d2, 1, 23, .03)], [(d2, 1, 25, .07), (d2, 1, 26, .06), (d2, 1, 27, .08), (d2, 1, 28, .1), (d2, 1, 29, .09), (d2, 1, 30, .07), (d2, 1, 31, .06), (d2, 1, 33, .06), (d2, 1, 34, .06), (d2, 1, 35, .08)], 2)
        K = ([(d1, 2, 2, .04), (d1, 2, 3, .04), (d1, 2, 4, .05), (d1, 2, 5, .07), (d1, 2, 6, .07)], [(d1, 2, 11, .08), (d1, 2, 12, .08), (d1, 2, 32, .09), (d1, 2, 33, .09), (d1, 2, 34, .08), (d1, 2, 35, .06), (d1, 2, 36, .06), (d1, 2, 37, .08)], 4)
    elif h == 'south':
        J = ([(d1, 1, 1, .04), (d1, 1, 2, .05), (d1, 1, 3, .1)], [(d1, 1, 6, .06), (d1, 1, 7, .06), (d1, 1, 8, .06), (d1, 1, 9, .08), (d1, 1, 11, .07), (d1, 1, 31, .07), (d1, 1, 32, .06), (d1, 1, 33, .06), (d1, 1, 34, .08)], 0)
        JJ = ([(d2, 2, 2, .035), (d2, 2, 3, .035), (d2, 2, 5, .05), (d2, 2, 7, .09)], [(d2, 2, 10, .07), (d2, 2, 11, .07), (d2, 2, 11, .05), (d1, 2, 1, .07), (d2, 2, 35, .06), (d2, 2, 36, .06), (d2, 2, 37, .08)], 3)
        JJJ = ([(d2, 1, 20, .05), (d2, 1, 21, .05), (d2, 1, 22, .12)], [(d2, 1, 25, .07), (d2, 1, 26, .06), (d2, 1, 27, .08), (d2, 1, 28, .1), (d2, 1, 29, .09), (d2, 1, 30, .07), (d2, 1, 31, .06), (d2, 1, 32, .06), (d2, 1, 33, .06), (d2, 1, 35, .08)], 2)
        K = ([(d1, 2, 1, .04), (d1, 2, 2, .05), (d1, 2, 26, .07), (d1, 2, 27, .1)], [(d1, 2, 30, .08), (d1, 2, 31, .08), (d1, 2, 32, .09), (d1, 2, 33, .09), (d1, 2, 34, .08), (d1, 2, 35, .06), (d1, 2, 36, .06), (d1, 2, 37, .08)], 4)
    else:
        J = ([(d1, 2, 21, .05), (d1, 2, 25, .05), (d1, 2, 26, .06), (d1, 2, 27, .05)], [(d1, 2, 30, .06), (d1, 2, 31, .06), (d1, 2, 32, .06), (d1, 2, 33, .07), (d1, 2, 34, .07), (d1, 2, 35, .07), (d1, 2, 36, .06), (d1, 2, 37, .08)], 4)
        JJ = ([(d2, 1, 2, .035), (d2, 1, 3, .035), (d2, 1, 5, .05), (d2, 1, 7, .09)], [(d2, 1, 10, .07), (d1, 2, 18, .07), (d1, 2, 19, .06), (d1, 2, 3, .06), (d1, 2, 2, .06), (d1, 2, 1, .08)], 3)
        JJJ = ([(d2, 2, 20, .04), (d2, 2, 21, .05), (d2, 2, 22, .05), (d2, 2, 23, .05), (d2, 2, 24, .05)], [(d2, 2, 27, .07), (d2, 2, 28, .06), (d2, 2, 29, .08), (d2, 2, 30, .1), (d2, 2, 31, .09), (d2, 2, 32, .07), (d2, 2, 33, .06), (d2, 2, 34, .06), (d2, 2, 35, .06), (d2, 2, 36, .08)], 2)
        K = ([(d1, 2, 2, .04), (d1, 2, 3, .04), (d1, 2, 26, .07), (d1, 2, 27, .1)], [(d1, 2, 30, .08), (d1, 2, 31, .08), (d1, 2, 32, .09), (d1, 2, 33, .09), (d1, 2, 34, .08), (d1, 2, 35, .06), (d1, 2, 36, .06), (d1, 2, 37, .08)], 4)
    HAT = (JJ[0][-3:], JJ[1], 3); DAM = (JJJ[0][-2:], JJJ[1], 2); return J, JJ, JJJ, K, HAT, DAM


def dan():
    O, X, Y = 264, 132, 202; T = Image.new('RGBA', (O * 20, O * 20)); R = {}
    for h in HU:
        g.HH[0] = 'giap' if h == 'east' else 'giap_' + h; r0 = HU.index(h)
        for i, (tr, sau, m) in enumerate(bai(h)):
            r = (r0 * 3 + i) if i < 3 else 9 + 3 * (i - 3) + r0; tr = tr[:-1] + [(*tr[-1][:3], max(.03, tr[-1][3] - .03)), (*tr[-1][:3], .03)]; fs = []; vet = {len(tr) - 1: (.62, 0)}      # nhịp cuối trước lúc trúng: vệt đang kéo tới
            sau = [(*sau[0][:3], .03), (*sau[0][:3], max(.03, sau[0][3] - .03))] + [q for (t, s, k, z) in sau[1:3] for q in ((t, s, k, round(z / 2, 3)),) * 2] + list(sau[3:]); w = 0.
            for j, q in enumerate(sau):
                d = 0 if w < .05 else float(g.em((w - .05) / (.3 if m == 2 else .22))); w += q[3]
                if d < .86: vet[len(tr) + j] = (1, d)
            fs = list(tr) + list(sau); assert len(fs) <= 20, (h, i, len(fs)); truoc = h != 'north' or m == 2
            for c, (t, s, k, z) in enumerate(fs): T.paste(dat(kh(t, h, s, k), h, O, O, X, Y, g.vet_riu(m, *vet[c]) if c in vet else None, truoc), (c * O, r * O))
            R[r] = ([q[3] for q in fs], len(tr))
        for c in range(4): T.paste(dat(kh('gchay', h, {'east': 2, 'south': 1, 'north': 2}[h], {'east': 11, 'south': 7, 'north': 8}[h] + c % 2), h, O, O, X, Y), ((r0 * 4 + c) * O, 19 * O))
    for c, (t, k) in enumerate((('d1', 9), ('d1', 13), ('d1', 13), ('d1', 13))): T.paste(dat(kh(t, 'east', 1, k), 'east', O, O, X, Y), (c * O, 18 * O))
    luu(T, 'chien_dau/tho_riu_nu_giap_combo.png'); khoi(T, 'chien_dau/tho_riu_nu_giap_combo_khoi.png')
    o = ['extends RefCounted', '## Do tools/ghep_rnu_giap.py tự tạo: bộ đòn rìu nữ lúc đang mặc Kim Ngưu Giáp. Cùng thứ tự hàng với combo.gd; vệt rìu sừng trâu in sẵn trong khung.', '']
    o += [f'const {k} := {v}' for k, v in (('COT', 20), ('HANG', 20), ('O_LECH', 31), ('HANG_VET', 18), ('HANG_NGA', 18), ('HANG_LUOT', 19), ('CHI_NGANG', 'false'), ('KHI', '"tho_khi"'), ('ROI', '"tho"'), ('CHIEU', '"khai_son"'), ('MAU', 'Color(1.4, 1.0, 0.45)'))] + ['', 'const DON := [']
    for r in range(18): gio, tg = R[r]; o.append('\t{gio = [%s], vet = [%s], truoc = true, trung = %d, gong = [0, 1], vao_gong = 1, vao_phan = 0},' % (', '.join(f'{v:g}' for v in gio), ', '.join(['false'] * len(gio)), tg)); print(r, len(gio), 'trúng', tg, 'giây', round(sum(gio[:tg]), 2), 'cả', round(sum(gio), 2))
    open('chien_dau/tho_riu_nu_giap_combo.gd', 'w', encoding='utf8', newline='\n').write('\n'.join(o + [']']) + '\n')


if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(2) as ex: [f.result() for f in (ex.submit(di), ex.submit(dan))]
