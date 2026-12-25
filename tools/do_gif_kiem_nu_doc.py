"""Soát GIF hướng xuống / lên của kiếm nữ: đo độ chớp từng nửa, xuất khung dễ nhìn. python tools/do_gif_kiem_nu_doc.py <chiêu>"""
from PIL import Image, ImageDraw
import numpy as np, sys
so = sys.argv[1]; g = Image.open(f'gen_ai/tong_hop/kiem_nu_b3_chieu{so}_doc.gif'); A = []
for i in range(g.n_frames): g.seek(i); A.append(g.convert('RGB').copy())
for ten, x in (('xuống', 0), ('lên', 486)):
    L = np.array([np.asarray(a.crop((x, 0, x + 480, 626)).convert('L')).mean() for a in A]); d = np.diff(L); print(so, ten, len(A), 'khung; sáng', L.min().round(), L.max().round(), 'đổi lớn nhất', abs(d).max().round(1), 'ở', int(abs(d).argmax()), 'khung chớp', (np.where((d[1:] * d[:-1] < 0) & (abs(d[1:]) > 3) & (abs(d[:-1]) > 3))[0] + 1).tolist(), flush=True)
K = list(range(3, len(A) - 6, max(1, len(A) // 18)))[:18]; V = Image.new('RGB', (6 * 330, 3 * 214))
for j, k in enumerate(K): V.paste(A[k].resize((330, 214), Image.LANCZOS), (j % 6 * 330, j // 6 * 214)); ImageDraw.Draw(V).text((j % 6 * 330 + 3, j // 6 * 214 + 3), str(k), fill='red')
V.save(f'gen_ai/ket_qua/kim/lam_lai/kiem_nu/tam{so}_doc.png')
