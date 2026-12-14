"""Cat do PixelLab cua hop thoai (gen_ai/ui/hoi_thoai/) ra ui/hoi_thoai/."""
import os, shutil
from PIL import Image
G = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V, R = G + '/gen_ai/ui/hoi_thoai/', G + '/ui/hoi_thoai/'
os.makedirs(R, exist_ok=True)
k = Image.open(V + 'khung.png').convert('RGBA').crop((40, 261, 648, 365))
k.paste(k.crop((506, 68, 534, 91)), (546, 68))           # bo mui ten ve san (game ve mui ten nhun rieng)
k.save(R + 'khung.png')
n = Image.open(V + 'nut.png').convert('RGBA')
for ten, h in {'nut': (114, 65, 113, 18), 'nut_chon': (231, 65, 114, 18), 'bien_ten': (114, 89, 75, 16),
               'mui_ten': (193, 89, 15, 14), 'may': (113, 143, 74, 35)}.items():
    n.crop((h[0], h[1], h[0] + h[2], h[1] + h[3])).save(R + ten + '.png')
for i, ten in enumerate(['tui_tien', 'noi_chuyen', 'tam_biet', 'nhiem_vu', 'ti_thi', 'tang_qua', 'hoi', 'nau_an']):
    x = [113, 141, 169, 197, 226, 254, 282, 310][i]
    n.crop((x + 2, 114, x + 22, 134)).save(R + 'bt_' + ten + '.png')
for f in os.listdir(V):
    if f.startswith('cd_'):
        shutil.copy(V + f, R + f)
print('xong', len(os.listdir(R)))
