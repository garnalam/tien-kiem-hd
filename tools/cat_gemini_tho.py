"""Cắt các tư thế trong ảnh mẫu Gemini (gen_ai/ket_qua/tho/gemini_song_dao/*.webp) thành từng khung,
bỏ nền xám, thu về cỡ nhân vật trong game (cao ~66 px), đặt chân ở cùng một điểm trên canvas 176x160.
Ra: gemini_song_dao/cat/<đòn>_<hàng>_<cột>.png  (hàng 0 = ngang, 1 = trước, 2 = sau)."""
import os
import sys
import numpy as np
from PIL import Image
from scipy import ndimage

THU = os.path.join(os.path.dirname(__file__), '..', 'gen_ai', 'ket_qua', 'tho', 'gemini_song_dao')
W, H, CHAN = 176, 160, (88, 128)
CAO = 66  # chiều cao nhân vật trong game (hình xoay)


def nen_mask(a):
    nen = np.array([217, 221, 226])
    d = np.abs(a[..., :3].astype(int) - nen).sum(-1)
    m = d > 40
    # đường kẻ mặt đất: xám nhạt, ít bão hòa, kéo dài gần hết bề ngang
    xam = (a[..., :3].max(-1).astype(int) - a[..., :3].min(-1)) < 18
    for y in range(m.shape[0]):
        if (m[y] & xam[y]).mean() > 0.3:
            m[y] &= ~xam[y]
    m = ndimage.binary_opening(m, iterations=1)
    return m


def cat(ten):
    im = np.array(Image.open(f'{THU}/{ten}.webp').convert('RGB'))
    m = nen_mask(im)
    ncot = 8 if ten == 'K' else 6
    nhan, n = ndimage.label(ndimage.binary_dilation(m, iterations=1))
    Hh, Ww = m.shape
    o = {}
    for i, sl in enumerate(ndimage.find_objects(nhan)):
        mm = nhan[sl] == i + 1
        if mm.sum() < 25 or (sl[0].stop - sl[0].start) <= 5:
            continue   # vụn, đường kẻ đất
        cy, cx = ndimage.center_of_mass(mm)
        r = min(2, int((sl[0].start + cy) / (Hh / 3)))
        c = min(ncot - 1, int((sl[1].start + cx) / (Ww / ncot)))
        o.setdefault((r, c), []).append(i + 1)
    # tỉ lệ theo tư thế đầu hàng trước
    def khoi(rc):
        mm = np.isin(nhan, o[rc])
        ys, xs = np.nonzero(mm)
        return mm, ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    _, y0, y1, _, _ = khoi((1, 0))
    k = CAO / (y1 - y0)
    hang = [[rc for rc in sorted(o) if rc[0] == r] for r in range(3)]
    os.makedirs(f'{THU}/cat', exist_ok=True)
    for r, h in enumerate(hang):
        for rc in h:
            c = rc[1]
            mm, a0, a1, b0, b1 = khoi(rc)
            rgb = im[a0:a1, b0:b1]
            mm = mm[a0:a1, b0:b1] & m[a0:a1, b0:b1]
            rgba = np.dstack([rgb, (mm * 255).astype(np.uint8)])
            p = Image.fromarray(rgba, 'RGBA')
            w2, h2 = max(1, round(p.width * k)), max(1, round(p.height * k))
            p = p.resize((w2, h2), Image.LANCZOS)
            a = np.array(p)
            a[..., 3] = np.where(a[..., 3] > 128, 255, 0)
            p = Image.fromarray(a)
            # chân: đáy hình; tâm ngang: tâm khối thân (cột có nhiều điểm nhất ở nửa dưới)
            cv = Image.new('RGBA', (W, H))
            cv.alpha_composite(p, (CHAN[0] - w2 // 2, CHAN[1] - h2))
            cv.save(f'{THU}/cat/{ten}_{r}_{c}.png')
        print(ten, 'hang', r, 'so tu the', len(h))


if __name__ == '__main__':
    for t in sys.argv[1:] or ['J1', 'J2', 'J3', 'K']:
        cat(t)
