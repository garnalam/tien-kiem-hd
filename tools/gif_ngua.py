"""GIF xem cuoi ngua 1 nhan vat: hang tren dung yen, hang duoi phi; cot: xuong (truoc), trai (ngang), len (sau).
   python tools/gif_ngua.py <ten> <out.gif> [phong_to]"""
import sys
from PIL import Image

ten, ra = sys.argv[1], sys.argv[2]; Z = int(sys.argv[3]) if len(sys.argv) > 3 else 2
S = Image.open(f'nhan_vat/{ten}_cuoi_ngua.png').convert('RGBA'); OW, OH = 160, 176
COT = [1, 2, 0]                       # hang trong anh: 0 len, 1 xuong, 2 trai
khung = []
for i in range(8):
    o = Image.new('RGBA', (3 * OW, 2 * OH), (72, 88, 66, 255))
    for k in range(2):
        for j, h in enumerate(COT):
            o.alpha_composite(S.crop((i * OW, (k * 3 + h) * OH, (i + 1) * OW, (k * 3 + h + 1) * OH)), (j * OW, k * OH))
    khung.append(o.resize((o.width * Z, o.height * Z), Image.NEAREST).convert('RGB'))
khung[0].save(ra, save_all=True, append_images=khung[1:], duration=100, loop=0)
