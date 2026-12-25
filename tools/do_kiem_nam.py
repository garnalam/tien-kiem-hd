"""Dò lưỡi kiếm của kiếm nam ở từng khung: khớp mẫu kiếm xoay từng 3 độ. python tools/do_kiem_nam.py tên/seed,... -> gen_ai/don_moi/kim_kiem_nam/moi/<tên>/east_<seed>/kiem.json: [gốc x,y, mũi x,y, điểm khớp] mỗi khung"""
import sys, os, json, math
import numpy as np
from scipy import fft as sf
from PIL import Image
G = 'gen_ai/don_moi/kim_kiem_nam/moi/'
def mau():      # kiếm dựng đứng cắt từ chiêu 5: ô 27x60, chắn tay ở đáy, mũi ở đỉnh, trục x=13
    f = Image.open('gen_ai/don_moi/kim_kiem_nam/moi/mau_kiem_kn5.png').convert('RGBA').crop((3 * 194, 0, 4 * 194, 144)).transpose(Image.FLIP_LEFT_RIGHT); return f.crop((121 - 13, 4, 121 + 14, 60))
def xoay(m, g):      # trả ảnh vuông 128, tâm = chắn tay
    b = Image.new('RGBA', (130, 130)); b.paste(m, (65 - 13, 65 - 55)); return b.resize((1040, 1040), 0).rotate(-g, Image.NEAREST).resize((130, 130), 0)
M = mau(); XO = {g: np.array(xoay(M, g)) for g in range(0, 360, 3)}
SZ = (360, 392); _F = {}
def _mau_fft():
    for g, t in XO.items(): k = (t[..., 3] > 0).astype(np.float32); T = t[..., :3].astype(np.float32) * k[..., None]; _F[g] = (np.conj(sf.rfft2(k, SZ)), np.conj(sf.rfft2(T, SZ, axes=(0, 1))), float((T ** 2).sum()), float(k.sum()))
def do(f):      # sai khác bình phương trong mặt nạ kiếm, tính bằng FFT
    if not _F: _mau_fft()
    a = np.array(Image.open(f).convert('RGBA')).astype(np.float32); h, w = a.shape[:2]; A = np.zeros((h + 130, w + 130, 3), np.float32); A[:] = (0, 255, 0); al = a[..., 3:] / 255; A[65:65 + h, 65:65 + w] = a[..., :3] * al + np.array((0, 255, 0)) * (1 - al)
    F2, FA = sf.rfft2((A ** 2).sum(-1), SZ), sf.rfft2(A, SZ, axes=(0, 1)); best = (1e9,)
    for g, (K, T, tt, n) in _F.items():
        r = (sf.irfft2(F2 * K - 2 * (FA * T).sum(-1), SZ)[:h, :w] + tt) / n; i = np.unravel_index(np.argmin(r), r.shape)
        if r[i] < best[0]: best = (float(r[i]), g, i[1], i[0])
    s, g, x, y = best; q = math.radians(g); u = (math.sin(q), -math.cos(q)); return [round(float(x) + 4 * u[0], 1), round(float(y) + 4 * u[1], 1), round(float(x) + 55 * u[0], 1), round(float(y) + 55 * u[1], 1), round(max(s, 0) ** .5, 1), g]
def mot(v): d = G + v.replace('/', '/east_') + '/'; o = [do(f'{d}{k:02d}.png') for k in range(41) if os.path.exists(f"{d}{k:02d}.png")]; json.dump(o, open(d + 'kiem.json', 'w')); return v, [(k, q[5], q[4]) for k, q in enumerate(o)]
if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(8) as ex:
        for v, o in ex.map(mot, sys.argv[1].split(',')): print(v, ' '.join(f'{k}:{g}/{s:.0f}' for k, g, s in o))
