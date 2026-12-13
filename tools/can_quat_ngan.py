"""Rut ngan can quat sau lung cua thuy_quat_nam (13/12, user: can quat dai qua). Khong ve them diem anh nao:
   phan can bi cat lay lai diem anh than tu trang thai Khong_vu_khi (cung tu the), dau can cu (2 diem cuoi) dich len cho moi.
   python tools/can_quat_ngan.py <so diem anh cat bot o dau can> [thu_muc_ra]   (mac dinh ra gen_ai/ket_qua/thuy/nam_quat/dl/Can_ngan/rotations)"""
import os, sys
import numpy as np
from PIL import Image
from scipy import ndimage

DL = 'gen_ai/ket_qua/thuy/nam_quat/dl'


def mo(p): return np.array(Image.open(p).convert('RGBA')).astype(int)


def cat(huong, bot, dau=2):
    """Cat bot 'bot' diem anh o dau mut can (diem xa tam quat nhat), dau mut cu dich vao cho moi."""
    co, kh = mo(f'{DL}/Idle/rotations/{huong}.png'), mo(f'{DL}/Khong_vu_khi/rotations/{huong}.png')
    d = np.abs(co - kh).sum(2) > 30
    l, n = ndimage.label(d, np.ones((3, 3)))
    if not n or bot <= 0 or huong.startswith('south'): return co   # nhin truoc: can khuat sau than, diem thap nhat la la quat
    s = ndimage.sum(d, l, range(1, n + 1)); vk = l == 1 + int(np.argmax(s))
    if vk.sum() < 60: return co
    ys, xs = np.nonzero(vk); cy, cx = ys.mean(), xs.mean()
    # dau mut can: diem thap nhat (can quat cam xuong duoi)
    k = np.argmax(ys); ty, tx = ys[k], xs[k]
    v = np.array([ty - cy, tx - cx]); v /= np.linalg.norm(v)
    t = (ys - cy) * v[0] + (xs - cx) * v[1]; tm = t.max()
    o = co.copy()
    bo = np.zeros_like(vk); bo[ys[t > tm - bot], xs[t > tm - bot]] = True
    o[bo] = kh[bo]
    dy, dx = -v[0] * bot, -v[1] * bot
    for y, x in zip(ys[t > tm - dau], xs[t > tm - dau]):
        yy, xx = int(round(y + dy)), int(round(x + dx))
        if 0 <= yy < o.shape[0] and 0 <= xx < o.shape[1]: o[yy, xx] = co[y, x]
    print(huong, 'can bot', bot, 'tren', round(tm - t.min()))
    return o


if __name__ == '__main__':
    giu = int(sys.argv[1]); ra = sys.argv[2] if len(sys.argv) > 2 else f'{DL}/Can_ngan/rotations'
    os.makedirs(ra, exist_ok=True)
    for f in os.listdir(f'{DL}/Idle/rotations'):
        h = f[:-4]; Image.fromarray(cat(h, giu).astype(np.uint8)).save(f'{ra}/{f}')
