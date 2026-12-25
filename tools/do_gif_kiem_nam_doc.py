"""Soát GIF hướng xuống / lên của kiếm nam: đo độ chớp từng nửa, và độ nhảy chỗ đứng của người (lấy từ bài dựng). python tools/do_gif_kiem_nam_doc.py <chiêu>"""
import sys; sys.path.insert(0, 'tools')
from PIL import Image
import numpy as np, gif_kiem_nam_huong as gd
so = int(sys.argv[1]); g = Image.open(f'gen_ai/tong_hop/kiem_nam_b3_chieu{so}_doc.gif'); L = [[], []]; W = gd.CATD[2] - gd.CATD[0]
for i in range(g.n_frames):
    g.seek(i); a = np.asarray(g.convert('L').reduce(4)).astype(float); L[0].append(a[:, :W // 4].mean()); L[1].append(a[:, W // 4 + 2:].mean())
for h, l in zip(('south', 'north'), L):
    l = np.array(l); d = np.diff(l); chop = (np.where((d[1:] * d[:-1] < 0) & (abs(d[1:]) > 3) & (abs(d[:-1]) > 3))[0] + 1).tolist(); z = gd.BaiD(so, h); P = np.array([z.cho(gd.rn._warp(k * gd.DT, z.PA)[0])[:2] for k in range(g.n_frames)]); b = np.hypot(*np.diff(P, axis=0).T); D = [z.khung(gd.rn._warp(k * gd.DT, z.PA)[0])[1:3] for k in range(g.n_frames)]; lau = max(len(list(v)) for _, v in __import__('itertools').groupby(D[:int(z.that(z.T[-1]) / gd.DT)]))
    print(so, h, g.n_frames, 'khung; sáng', l.min().round(), l.max().round(), 'khung chớp', chop, '| bước lớn nhất', b.max().round(), 'px ở', int(b.argmax()), '| đứng một dáng lâu nhất trước đòn cuối', lau, 'nhịp')
