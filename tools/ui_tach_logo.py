"""Tach logo TIEN KIEM tu ban phac tieu_de_1.png: PixelLab remove_background o co nho (<=400x400 dien tich),
   phong mat na len co goc roi cat. Ra gen_ai/ui/tieu_de/logo.png"""
import sys, re, os
sys.path.insert(0, os.path.dirname(__file__))
from cuoi_ngua_ai import mcp, tai_len, cho_xong, G
from PIL import Image, ImageFilter
D = G + '/gen_ai/ui/tieu_de/'
# cat rong: dau chuoi kiem len toi y~10, chop mai cong trai ~x384, phai ~x1286 cua ban phac (14/12 cat hep bi mat)
goc = Image.open(G + '/gen_ai/dau_vao/ui/tieu_de_1.png').convert('RGB').crop((372, 0, 1298, 390)); goc.save(D + 'logo_cat.png')
nho = goc.resize((614, 258), Image.LANCZOS); nho.save(D + 'logo_nho.png')
MODE = sys.argv[1] if len(sys.argv) > 1 else 'remove_complex_background'
ref = tai_len(D + 'logo_nho.png')
t = mcp('remove_background', {'image': ref, 'background_removal_task': MODE,
        'description': 'a game logo sign: red lacquered wooden signboard with gold trim and pagoda roof corners, a sword with red tassel across it, red tassels hanging on the sides, an HD plaque below', 'seed': 4})
job = re.search(r'[0-9a-f]{8}-[0-9a-f-]{27}', t)
if not job: sys.exit('khong co job: ' + t[:400])
cho_xong(job.group(0), D + 'logo_nho_tach_{}.png', 1)
a = Image.open(D + 'logo_nho_tach_0.png').convert('RGBA').getchannel('A').resize(goc.size, Image.BILINEAR)
a = a.point(lambda v: 255 if v > 127 else 0)
ra = goc.convert('RGBA'); ra.putalpha(a); ra.save(D + f'logo_{MODE[7:10]}.png'); print('xong', job.group(0))
