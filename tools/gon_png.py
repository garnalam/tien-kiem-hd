"""Nén lại ảnh PNG cho nhẹ, không đổi một điểm ảnh nào (kể cả màu nằm dưới điểm trong suốt, kể cả có / không kênh trong suốt).
  python tools/gon_png.py            các ảnh mới hoặc vừa sửa (theo git)
  python tools/gon_png.py a.png ...  đúng những ảnh này
Thử nhiều kiểu nén rồi lấy cái nhẹ nhất; mở lại so từng điểm ảnh trước khi ghi đè."""
import io, os, struct, subprocess, sys, zlib
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from PIL import Image

Image.MAX_IMAGE_PIXELS = None
DAU = b'\x89PNG\r\n\x1a\n'


def doan(b):
    i, r = 8, []
    while i < len(b):
        n, = struct.unpack('>I', b[i:i + 4])
        r.append(b[i + 4:i + 8])
        i += 12 + n
    return r


def khuc(t, d):
    return struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d))


def loc(a, f):
    h, n = a.shape[0], a.shape[2]
    x = a.reshape(h, -1)
    l = np.zeros_like(x); l[:, n:] = x[:, :-n]
    u = np.zeros_like(x); u[1:] = x[:-1]
    if f == 0: y = x
    elif f == 1: y = x - l
    elif f == 2: y = x - u
    else:
        c = np.zeros_like(x); c[1:, n:] = x[:-1, :-n]
        L, U, C = (k.astype(np.int16) for k in (l, u, c))
        p, q, r = abs(U - C), abs(L - C), abs(L + U - 2 * C)
        y = x - np.where((p <= q) & (p <= r), l, np.where(q <= r, u, c))
    o = np.empty((h, x.shape[1] + 1), np.uint8)
    o[:, 0] = f
    o[:, 1:] = y
    return o.tobytes()


def viet(a, kieu, them=b'', ds=(0, 1, 2, 4)):
    z = min((zlib.compress(loc(a, f), 9) for f in ds), key=len)
    return DAU + khuc(b'IHDR', struct.pack('>IIBBBBB', a.shape[1], a.shape[0], 8, kieu, 0, 0, 0)) + them + khuc(b'IDAT', z) + khuc(b'IEND', b'')


def lam(p):
    with open(p, 'rb') as f:
        b = f.read()
    cu = len(b)
    bo = (p, cu, cu)
    if b[:8] != DAU:
        return bo
    ck = set(doan(b))
    if ck & {b'gAMA', b'cHRM', b'iCCP', b'sRGB', b'acTL'} or b[24] == 16 or b[25] not in (2, 3, 6) or b[25] == 2 and b'tRNS' in ck:
        return bo
    trong = b[25] == 6 or b'tRNS' in ck
    a = np.asarray(Image.open(io.BytesIO(b)).convert('RGBA'))
    u = a.reshape(-1, 4).copy().view(np.uint32).ravel()
    moi = None
    if np.unique(u[::max(1, u.size // 20000)]).size <= 256:
        m, so = np.unique(u, return_inverse=True)
        if m.size <= 256:
            c = m.view(np.uint8).reshape(-1, 4)
            them = khuc(b'PLTE', c[:, :3].tobytes()) + (khuc(b'tRNS', c[:, 3].tobytes()) if trong else b'')
            moi = viet(so.reshape(a.shape[0], a.shape[1], 1).astype(np.uint8), 3, them)
    if moi is None:
        moi = viet(a if trong else a[:, :, :3].copy(), 6 if trong else 2)
    if len(moi) >= cu * 0.98:
        return bo
    y = Image.open(io.BytesIO(moi))
    if not np.array_equal(np.asarray(y.convert('RGBA')), a):
        raise SystemExit('LỆCH, không ghi: ' + p)
    with open(p + '.tmp', 'wb') as f:
        f.write(moi)
    os.replace(p + '.tmp', p)
    return p, cu, len(moi)


if __name__ == '__main__':
    ds = sys.argv[1:] or sorted({x for x in subprocess.run(
        ['git', 'ls-files', '-o', '-m', '--exclude-standard', '-z', '*.png'], capture_output=True).stdout.decode().split('\0')
        if x and os.path.isfile(x)})
    with ProcessPoolExecutor(4) as e:
        kq = list(e.map(lam, ds, chunksize=2))
    print(len(kq), 'ảnh', round(sum(k[1] for k in kq) / 1e6, 1), 'MB ->', round(sum(k[2] for k in kq) / 1e6, 1), 'MB')
