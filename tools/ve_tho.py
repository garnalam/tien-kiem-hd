# Hinh dan nuoc Tho (chien_dau/): tho_lon (coc da lon roi tu troi), tho_nho (manh da nho), tho_khi (luong khi dat vang).
# tho_lon/tho_nho: PixelLab create_image_pro (gen_ai/ket_qua/tho/vfx_da/lon_0.png, nho_0.png).
# tho_khi: to lai kiem_khi theo do sang sang bang mau dat vang.
# Chay: ~/anaconda3/python.exe -I tools/ve_tho.py   (tu thu muc goc du an)
import numpy as np
from PIL import Image
V = 'gen_ai/ket_qua/tho/vfx_da'

def cat(p, ra):
    im = Image.open(p).convert('RGBA'); im = im.crop(im.getbbox())
    w, h = im.size; o = Image.new('RGBA', (w + w % 2, h + h % 2)); o.paste(im, (0, 0)); o.save(ra); print(ra, o.size)

cat(f'{V}/lon_0.png', 'chien_dau/tho_lon.png')
cat(f'{V}/nho_0.png', 'chien_dau/tho_nho.png')
# bang mau dat: toi -> sang
BANG = np.array([(0x3a, 0x22, 0x10), (0x7a, 0x48, 0x18), (0xc0, 0x7c, 0x28), (0xe8, 0xb0, 0x48), (0xff, 0xe0, 0x90), (0xff, 0xf8, 0xe0)], float)
x = np.array(Image.open('chien_dau/kiem_khi.png').convert('RGBA')).astype(float)
L = (x[..., 0] * 0.3 + x[..., 1] * 0.59 + x[..., 2] * 0.11) / 255.0
t = np.clip(L, 0, 1) * (len(BANG) - 1); i = np.floor(t).astype(int).clip(0, len(BANG) - 2); f = (t - i)[..., None]
x[..., :3] = BANG[i] * (1 - f) + BANG[i + 1] * f
Image.fromarray(x.astype(np.uint8)).save('chien_dau/tho_khi.png'); print('chien_dau/tho_khi.png')
