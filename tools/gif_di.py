"""Anh dong duyet: dung / di / chay x truoc / ngang / sau tu nhan_vat/<ten>_di_chuyen.png.  python tools/gif_di.py <ten> <ra.gif>"""
import sys
from PIL import Image
ten, ra = sys.argv[1:3]
D = Image.open(f"nhan_vat/{ten}_di_chuyen.png"); O = D.width // 16; HU = ['north', 'south', 'west']; anh = []
for i in range(32):
    g = Image.new('RGB', (3 * O * 2, 3 * O * 2), (64, 78, 60))
    for r in range(3):
        for c, h in enumerate(['south', 'west', 'north']):
            f = D.crop((i % 16 * O, (r * 3 + HU.index(h)) * O, (i % 16 + 1) * O, (r * 3 + HU.index(h) + 1) * O)).resize((O * 2, O * 2), Image.NEAREST)
            g.paste(f, (c * O * 2, r * O * 2), f)
    anh.append(g)
anh[0].save(ra, save_all=True, append_images=anh[1:], duration=70, loop=0)
