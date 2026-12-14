"""Mat na canh gan (cay dao, vach da) cua nen tieu de: PixelLab remove_background tung goc, ghep lai thanh 1 mat na co nen.
   Ra gen_ai/ui/tieu_de/mat_na_gan.png (trang = canh gan, dung cho shader gio lay)."""
import sys, re, os
sys.path.insert(0, os.path.dirname(__file__))
from cuoi_ngua_ai import mcp, tai_len, cho_xong, G
from PIL import Image
D = G + '/gen_ai/ui/tieu_de/'
nen = Image.open(G + '/gen_ai/dau_vao/ui/nen_tieu_de_sua.png').convert('RGB')
VUNG = {'trai_tren': ((0, 0, 540, 300), 'a pink cherry blossom tree branch'),
        'trai_duoi': ((0, 520, 520, 941), 'a pink cherry blossom tree on a rocky cliff edge'),
        'phai_duoi': ((1320, 630, 1672, 941), 'a pink cherry blossom tree on a rocky cliff edge')}
mn = Image.new('L', nen.size, 0)
for ten, (h, mo_ta) in VUNG.items():
    c = nen.crop(h); w, hh = c.size
    k = min(1.0, (160000 / (w * hh)) ** 0.5); nho = c.resize((int(w * k) // 2 * 2, int(hh * k) // 2 * 2), Image.LANCZOS)
    nho.save(D + f'gan_{ten}.png')
    if not os.path.exists(D + f'gan_{ten}_tach_0.png'):
        t = mcp('remove_background', {'image': tai_len(D + f'gan_{ten}.png'), 'background_removal_task': 'remove_simple_background', 'description': mo_ta, 'seed': 1})
        j = re.search(r'[0-9a-f]{8}-[0-9a-f-]{27}', t)
        if not j: sys.exit(ten + ': ' + t[:300])
        cho_xong(j.group(0), D + f'gan_{ten}_tach_{{}}.png', 1)
    a = Image.open(D + f'gan_{ten}_tach_0.png').convert('RGBA').getchannel('A').resize(c.size, Image.BILINEAR)
    mn.paste(a, h[:2], a)
    print(ten, 'xong', flush=True)
mn.save(D + 'mat_na_gan.png')
