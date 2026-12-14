# anh soat cuoi ngua: 6 hang x 8 khung, phong 2 (bo bot nen)
import sys
from PIL import Image
t = sys.argv[1]; S = Image.open(f'nhan_vat/{t}_cuoi_ngua.png').convert('RGBA'); o = Image.new('RGBA', (110 * 8, 140 * 6), (72, 88, 66, 255))
for r in range(6):
    for i in range(8): o.alpha_composite(S.crop((i * 160 + 25, r * 176 + 5, i * 160 + 135, r * 176 + 145)), (i * 110, r * 140))
o.save(sys.argv[2])
