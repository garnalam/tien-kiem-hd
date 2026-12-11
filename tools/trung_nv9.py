"""Uoc luong khung trung cho bo don 9 nhan vat moi (tools/bo_nv9.py) va ve anh soat.
   python tools/trung_nv9.py [ten ...] [--ra thu_muc_anh]
   -> tools/bo_nv9_trung.json  {ten: {don: {huong: khung PixelLab}}}  (giu so da sua tay: khoa 'tay')
   -> <ra>/trung_<ten>.png: moi hang mot don x huong, o trung vien do.
Khung trung = khung mui vu khi xa than nhat (khong qua 4 khung cuoi). Don xa: khung lon nhat cung duoc, soat lai bang mat."""
import json
import os
import sys

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bo_nv9 import NV9  # noqa: E402

GOC = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
TEP = os.path.join(GOC, 'tools', 'bo_nv9_trung.json')
DON = ('j1', 'j2', 'j3', 'chieu')


def khung(B, a, h, k, sach):
    p = f"{GOC}/gen_ai/ket_qua/{B['thu']}/dl/Idle/animations/{a}/{h}"
    fs = sorted(os.listdir(p)); x = np.array(Image.open(f'{p}/{fs[k]}').convert('RGBA'))
    if sach:
        l, n = nd.label(x[..., 3] > 0, np.ones((3, 3)))
        if n > 1:
            s = nd.sum(x[..., 3] > 0, l, range(1, n + 1)); x[l != np.argmax(s) + 1] = 0
    return Image.fromarray(x)


def xa(im, h):
    """do xa mui vu khi so voi tam than: huong trai lay diem xa nhat ve phia truoc (ben trai), huong khac lay diem xa nhat."""
    A = np.array(im)[..., 3] > 127
    ys, xs = np.nonzero(A)
    if len(xs) == 0:
        return 0
    cx, cy = np.median(xs), np.median(ys)
    if h == 'west':
        return float(cx - xs.min())
    return float(np.max(np.hypot(xs - cx, ys - cy)))


def co_sach(B, a):
    s = B.get('sach', ())
    return s == '*' or a in s


def lam(ten, ra):
    B = NV9[ten]; T = json.load(open(TEP)) if os.path.exists(TEP) else {}
    tay = T.get('tay', {}).get(ten, {})
    kq = T.setdefault(ten, {}); hang = []
    for d in DON:
        ten_a, ks = B[d]
        for h in ('west', 'south', 'north'):
            a = ten_a[h]; ims = [khung(B, a, h, k, co_sach(B, a)) for k in ks[h]]
            n = len(ims); lo = (2 if h == 'west' else int(n * 0.3)) if d != 'chieu' else n // 2
            dd = [xa(im, h) for im in ims]
            i = max(range(min(lo, n - 4), n - 3), key=lambda j: dd[j])
            kt = tay.get(d, {}).get(h, ks[h][i])
            kq.setdefault(d, {})[h] = kt
            hang.append((f'{d} {h} {a}', ims, ks[h], kt))
    json.dump(T, open(TEP, 'w'), indent=1)
    W = max(max(im.width, im.height) for _, ims, _, _ in hang for im in ims); n = max(len(x[1]) for x in hang)
    o = Image.new('RGBA', (n * W, len(hang) * (W + 12)), (64, 78, 60, 255)); dr = ImageDraw.Draw(o)
    for y, (nhan, ims, ks, kt) in enumerate(hang):
        for x, (im, k) in enumerate(zip(ims, ks)):
            X, Y = x * W, y * (W + 12) + 12
            o.alpha_composite(im, (X + (W - im.width) // 2, Y + (W - im.height) // 2))
            dr.text((X + 2, Y - 11), f'{k}', fill='white')
            if k == kt:
                dr.rectangle((X, Y, X + W - 1, Y + W - 1), outline='red', width=3)
        dr.text((2, y * (W + 12) + W), nhan, fill='yellow')
    os.makedirs(ra, exist_ok=True); o.save(f'{ra}/trung_{ten}.png'); print(ten, kq)


if __name__ == '__main__':
    ag = sys.argv[1:]; ra = os.path.join(GOC, 'gen_ai', 'ket_qua', 'tong_hop')
    if '--ra' in ag:
        i = ag.index('--ra'); ra = ag[i + 1]; ag = ag[:i] + ag[i + 2:]
    for t in ag or NV9:
        lam(t, ra)
