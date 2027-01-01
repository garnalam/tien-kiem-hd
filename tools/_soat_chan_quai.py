"""Soát chân quái: "chan" trong chien_dau/quai.gd là số điểm ảnh từ GIỮA ô xuống lòng bàn chân (không phải hàng của chân). Khai lớn hơn thật thì quái lơ lửng, nhỏ hơn thì lún đất.
   py -X utf8 tools/_soat_chan_quai.py   -> in các loài lệch quá 3 điểm ảnh; loài bay, loài nấp dưới nước được bỏ qua."""
import re, sys
import numpy as np
from PIL import Image
s = open('chien_dau/quai.gd', encoding='utf8').read(); s = s[s.index('LOAI'):]; sai = n = 0
for m in re.finditer(r'^\t"(\w+)": \{(.*?)\},?\s*$', s, re.S | re.M):
    ten, b = m[1], m[2]; q = lambda k, md=None: (re.search(rf'\b{k} = ([^,}}]+)', b) or [0, md])[1]
    if '\n\t"' in b or not q('anh') or not q('chan'): continue
    im = np.array(Image.open(f"chien_dau/{q('anh').strip(chr(34))}.png").convert('RGBA'))[..., 3] > 0; cot, hang = int(q('cot')), int(q('so_hang')); h, w = im.shape[0] // hang, im.shape[1] // cot; r = int(q('hang', 0))
    ds = [int(v) for v in re.search(r'\bdung = \[([^\]]*)\]', b)[1].split(',')]; y = max(int(np.nonzero(im[r * h:(r + 1) * h, i * w:(i + 1) * w].any(1))[0].max()) for i in ds); that = y - h // 2; lech = int(q('chan')) - that; n += 1
    if abs(lech) > 3: sai += 1; print(f"{ten}: khai {q('chan')}, đo {that}, lệch {lech}" + (' (bay hoặc nấp dưới nước)' if re.search(r'\b(bay|chim|neo) = ', b) else ''))
print(f'soát {n} loài, lệch {sai}')
