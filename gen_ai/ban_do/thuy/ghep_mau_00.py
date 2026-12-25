"""Ảnh mẫu cho toàn cảnh vùng Thủy: góc đông nam thành sa mạc Hỏa, Cầu Cổng Đông bắc ngang kênh từ thành sang sa mạc."""
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
T = 'D:/tien-kiem-hd/gen_ai/ban_do/thuy/y_tuong/'
a = Image.open(T + 'goc/00_toan_canh.png').convert('RGB'); k = a.width / 1000
def P(*p): return [(x * k, y * k) for x, y in p]
def mat_na(pts, mo=2):
    m = Image.new('L', a.size, 0); ImageDraw.Draw(m).polygon(P(*pts), fill=255); return m.filter(ImageFilter.GaussianBlur(mo))
# 1. bờ đông nam: ép mọi màu xanh lá về cát
v = np.asarray(a.convert('HSV')).astype(float).copy(); h, s, g = v[..., 0], v[..., 1], v[..., 2]
xanh = (h > 34) & (h < 105); h[xanh] = 24; s[xanh] = np.clip(s[xanh] * .75, 70, 170); g[xanh] = np.clip(g[xanh] * 1.12 + 18, 0, 240)
cat = Image.fromarray(np.stack([h, s, g], -1).astype('uint8'), 'HSV').convert('RGB')
b = Image.composite(cat, a, mat_na([(878, 728), (850, 800), (748, 957), (640, 957), (630, 905), (700, 830), (790, 785), (850, 735)]))
# 2. cất đoạn cầu chạy dọc sông, lấp bằng nước cùng sông
cau = a.crop([int(i * k) for i in (655, 655, 840, 815)])
nuoc = a.crop([int(i * k) for i in (330, 515, 530, 560)])
lop = b.copy()
for y in range(640, 840, 40):
    for x in range(600, 900, 190): lop.paste(nuoc, (int(x * k), int(y * k)))
b = Image.composite(lop, b, mat_na([(648, 790), (720, 735), (838, 690), (845, 722), (800, 748), (735, 775), (660, 822)]))
# 3. lật ngang cầu, đặt bắc qua kênh: đầu tây ở thành, đầu đông ở bờ cát
cau = cau.transpose(Image.FLIP_LEFT_RIGHT); cau = cau.resize((int(cau.width * .66), int(cau.height * .72)), Image.NEAREST); w, hh = cau.size
m = Image.new('L', cau.size, 0); ImageDraw.Draw(m).polygon([(0, hh * .14), (w * .1, hh * .2), (w * .42, hh * .38), (w * .58, hh * .28), (w * .7, hh * .5), (w, hh * .76), (w, hh * .98), (w * .62, hh * .82), (w * .3, hh * .6), (0, hh * .42)], fill=255)
b.paste(cau, (int(672 * k), int(690 * k)), m.filter(ImageFilter.GaussianBlur(1.5)))
b.save(T + 'mau_00.png'); b.crop([int(i * k) for i in (420, 560, 1000, 1000)]).save('D:/Claude/temp/claude/s/084327994814/scratchpad/mau_cat.png')
