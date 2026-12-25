"""Nắn khung toàn cảnh vùng Thủy thành lục giác đều: góc trên phải lấy theo góc trên trái lật ngang,
cảnh ở góc đó (xoáy nước, bãi san hô, rừng ngập mặn) thu vào trong khung mới."""
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
T = 'D:/tien-kiem-hd/gen_ai/ban_do/thuy/y_tuong/'
S = 1024
a = Image.open(T + 'vung_1.png').convert('RGB').resize((S, S), Image.NEAREST); A = np.asarray(a)
TR = .4975                                             # trục đối xứng
def cheo(y): return .753 + (.992 - .753) * min(max((y - .006) / (.402 - .006), 0), 1)   # mép ngoài khung mới bên phải
def trong(y): return cheo(y) - .024
def cu(y): return .905 + (.965 - .905) * min(y / .112, 1) if y < .112 else .968          # mép trong khung cũ
B = A.copy()
for j in range(int(.026 * S), int(.41 * S)):           # thu ngang phần cảnh bên phải
    y = j / S; neo = .60 if y < .16 else .785
    n0, n1, c1 = int(neo * S), int(trong(y) * S), int(cu(y) * S)
    if n1 >= c1: continue
    xs = (n0 + (np.arange(n0, n1) - n0) * (c1 - n0) / (n1 - n0)).astype(int); B[j, n0:n1] = A[j, xs]
b = Image.fromarray(B)
def dan(nguon, dich, tl, bo, tron=True):               # chép một mảng của ảnh cũ, thu đều, mép mềm
    x0, y0, x1, y1 = [int(v * S) for v in nguon]; p = a.crop((x0, y0, x1, y1)); p = p.resize((int(p.width * tl), int(p.height * tl)), Image.LANCZOS)
    m = Image.new('L', p.size, 0); d = ImageDraw.Draw(m); e = bo
    (d.ellipse if tron else d.rectangle)((e, e, p.width - e, p.height - e), fill=255); b.paste(p, (int(dich[0] * S), int(dich[1] * S)), m.filter(ImageFilter.GaussianBlur(bo / 2)))
bien = a.crop([int(v * S) for v in (.535, .10, .56, .118)])
bien = bien.resize((bien.width, bien.height)); mau = np.asarray(a)[int(.06*S):int(.10*S), int(.655*S):int(.675*S)].reshape(-1, 3)
mau = mau[(mau[:, 2] > 120) & (mau[:, 0] < 40)]; rg = np.random.default_rng(5); bien = Image.fromarray(mau[rg.integers(0, len(mau), (bien.height // 2, bien.width // 2))].astype('uint8')).resize(bien.size, Image.NEAREST)
nen = b.copy()
for yy in np.arange(.026, .17, .016):                 # nước biển sạch dưới xoáy
    for xx in np.arange(.655, .86, .024): nen.paste(bien, (int(xx * S), int(yy * S)))
m = Image.new('L', (S, S), 0); ImageDraw.Draw(m).polygon([(x * S, y * S) for x, y in ((.665, .024), (.745, .024), (trong(.165), .165), (.80, .168), (.70, .13), (.665, .10))], fill=255)
b = Image.composite(nen, b, m.filter(ImageFilter.GaussianBlur(3)))
dan((.685, .025, .965, .165), (.640, .040), .56, 5)    # xoáy nước
dan((.795, .165, .972, .285), (.772, .186), .62, 6)    # bãi san hô
# khung: lật góc trên trái sang phải
lat = a.transpose(Image.FLIP_LEFT_RIGHT); lech = int(round((2 * TR - 1) * S)); L = Image.new('RGB', (S, S), tuple(A[4, 4])); L.paste(lat, (lech, 0))
k = Image.new('L', (S, S), 0); d = ImageDraw.Draw(k)
ngoai = [(.70, 0), (1, 0), (1, .435), (trong(.402), .435), (trong(.402), .402), (trong(.03) - .004, .026), (.70, .026)]
d.polygon([(x * S, y * S) for x, y in ngoai], fill=255)
b = Image.composite(L, b, k)
b.save(T + 'mau_00_khung.png')
