"""Dem diem anh lat mau qua lai trong loat anh cua tools/_do_nhap_nhay.gd. py -I tools/dem_nhap_nhay.py <thu_muc>"""
import sys, glob, os, numpy as np
from PIL import Image
d = sys.argv[1]; N = {}
for f in sorted(glob.glob(d + '/*_[0-9][0-9].png')): N.setdefault(os.path.basename(f)[:-7], []).append(f)
for k, fs in N.items():
    A = np.stack([np.array(Image.open(f).convert('RGB')).astype(int) for f in fs]); D = np.abs(np.diff(A, axis=0)).max(3) > 28; n = D.sum(0); m = n >= 3
    print(f'{k:28s} {len(fs)} khung, nhap nhay {int(m.sum())} diem'); a = A[0].astype(np.uint8); a = (a * .45).astype(np.uint8); a[m] = (255, 40, 40); Image.fromarray(np.hstack([A[0].astype(np.uint8), a])[60:660]).save(f'{d}/_{k}.png')
