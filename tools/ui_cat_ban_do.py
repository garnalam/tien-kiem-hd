"""Ban do the gioi: chep nen da chon (A, giay co) ra ui/ban_do/nen.png va lam mat na vung ui/ban_do/vung.png
   (kenh R = so vung * 32: 1 Trung Chau, 2 Thuy, 3 Moc, 4 Hoa, 5 Kim, 6 Tho, 7 Hac Am; 0 = giay/bien).
   Vung = luc giac dau bang gan tam nhat (luoi luc giac deu), chi tinh diem anh la dat lien (khong phai mau giay)."""
import os, math
import numpy as np
from PIL import Image
G = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
a = Image.open(G + '/gen_ai/ui/ban_do/pa_giay_0.png').convert('RGB')
a.save(G + '/ui/ban_do/nen.png')
TAM = {1: (345, 190), 2: (345, 64), 3: (235, 127), 4: (455, 127), 5: (235, 253), 6: (455, 253), 7: (345, 316)}
R = 73.0
x = np.arange(a.width)[None, :].repeat(a.height, 0).astype(float)
y = np.arange(a.height)[:, None].repeat(a.width, 1).astype(float)
best = np.full(x.shape, 1e9); vung = np.zeros(x.shape, np.uint8)
for k, (cx, cy) in TAM.items():
    dx, dy = np.abs(x - cx), np.abs(y - cy)
    d = np.maximum(dy / (math.sqrt(3) / 2), dx + dy / math.sqrt(3))     # khoang cach luc giac dau bang
    m = d < best; best[m] = d[m]; vung[m] = k
vung[best > R * 1.25] = 0
p = np.array(a).astype(int)
r, g, b = p[..., 0], p[..., 1], p[..., 2]
giay = (r > 185) & (g > 160) & (b > 100) & (b < 190) & (r - b > 45) & (r - b < 110) & (np.abs(r - g) < 40)
vung[giay & (best > R * 0.75)] = 0          # giay o ria luc giac: khong phai dat
# dong co xanh sang quanh kinh thanh thuoc Trung Chau (luoi luc giac deu cat lem sang nuoc ben canh)
cx, cy = TAM[1]
dx, dy = np.abs(x - cx), np.abs(y - cy)
d1 = np.maximum(dy / (math.sqrt(3) / 2), dx + dy / math.sqrt(3))
co = (g > 140) & (g > r + 30) & (g > b + 50) & (r > 70)
vung[(vung > 1) & (vung != 3) & co & (d1 < R * 1.45)] = 1
out = np.zeros((a.height, a.width, 4), np.uint8)
out[..., 0] = vung * 32; out[..., 3] = 255
Image.fromarray(out).save(G + '/ui/ban_do/vung.png')
# anh soat: to mau tung vung len nen
MAU = {1: (255, 255, 255), 2: (60, 140, 255), 3: (40, 200, 60), 4: (255, 90, 40), 5: (255, 230, 90), 6: (200, 140, 60), 7: (170, 80, 220)}
s = np.array(a).astype(float)
for k, c in MAU.items():
    m = vung == k; s[m] = s[m] * 0.5 + np.array(c) * 0.5
Image.fromarray(s.astype(np.uint8)).resize((1376, 768), Image.NEAREST).save(G + '/gen_ai/ui/ban_do/soat_vung.png')
print('xong')
