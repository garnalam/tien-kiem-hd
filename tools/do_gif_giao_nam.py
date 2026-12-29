"""Soát GIF chiêu giáo nam: đo độ chớp, xuất khung cho dễ nhìn. python tools/do_gif_giao_nam.py <chiêu>"""
from PIL import Image, ImageDraw
import numpy as np, sys
so = sys.argv[1]; g = Image.open(f'gen_ai/tong_hop/giao_nam_b3_chieu{so}.gif'); A = []; T = []; t = 0
for i in range(g.n_frames): g.seek(i); A.append(g.convert('RGB')); T.append(t); t += g.info['duration']
L = np.array([np.asarray(a.convert('L')).mean() for a in A]); d = np.diff(L)
print(so, g.n_frames, 'khung', t / 1000, 's; sáng', L.min().round(), L.max().round(), 'đổi lớn nhất', abs(d).max().round(1), 'ở khung', int(abs(d).argmax()), 'số lần chớp:', int(((d[1:] * d[:-1] < 0) & (abs(d[1:]) > 4) & (abs(d[:-1]) > 4)).sum()), 'khung chớp', (np.where((d[1:] * d[:-1] < 0) & (abs(d[1:]) > 3) & (abs(d[:-1]) > 3))[0] + 1).tolist(), flush=True)
n = len(A); K = range(2, n - 8, 3); V = Image.new('RGB', (6 * 320, -(-len(K) // 6) * 168))
for j, k in enumerate(K): V.paste(A[k].resize((320, 168), Image.LANCZOS), (j % 6 * 320, j // 6 * 168)); ImageDraw.Draw(V).text((j % 6 * 320 + 3, j // 6 * 168 + 3), str(k), fill='red')
V.save(f'gen_ai/ket_qua/kim/lam_lai/giao_nam/tam{so}.png')
