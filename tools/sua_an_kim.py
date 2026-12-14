# Sua an ngu hanh tren nen tieu de: o tren cung (nui trung voi Tho) ve lai thanh bieu tuong he Kim bang PixelLab inpaint
# 14/12 lan 1: chu 金 (ra kim_*). Lan 2 user: he Kim phai la hinh SAM SET -> ra sam_*
import sys, re
sys.path.insert(0, 'tools')
from cuoi_ngua_ai import mcp, tai_len, cho_xong
from PIL import Image, ImageDraw
D = 'gen_ai/ui/an_ngu_hanh'
a = Image.open('gen_ai/dau_vao/ui/nen_tieu_de_chot.png').convert('RGB')
CX, CY = 840, 59
x0, y0 = CX - 48, CY - 48
nguon = a.crop((x0, y0, x0 + 96, y0 + 96)); nguon.save(f'{D}/nguon.png')
nen = Image.new('RGB', (288, 288)); nen.paste(a.crop((x0 - 96, max(0, y0 - 96), x0 + 192, y0 + 192)), (0, 96 - (y0 - max(0, y0 - 96))))
nen.save(f'{D}/xung_quanh.png'); by = 96
m = Image.new('RGB', (96, 96), 'black'); ImageDraw.Draw(m).ellipse((48 - 29, 48 - 29, 48 + 29, 48 + 29), fill='white'); m.save(f'{D}/mat_na.png')
u_n, u_m, u_c = tai_len(f'{D}/nguon.png'), tai_len(f'{D}/mat_na.png'), tai_len(f'{D}/xung_quanh.png')
for seed in (1, 2):
    t = mcp('inpaint_image_pro_flash', {
        'description': 'inside the glowing round medallion: a single bold zigzag lightning bolt symbol, glowing pale-gold and white, flat simple icon shape, centred, same soft glowing line-art style as the other element icons of the sigil, dark blue night sky behind it, the medallion ring stays',
        'image_url': u_n, 'mask_image_url': u_m,
        'context_image': {'url': u_c}, 'bounding_box': {'x': 96, 'y': by, 'width': 96, 'height': 96},
        'no_background': False, 'seed': seed})
    m_ = re.search(r'[0-9a-f]{8}-[0-9a-f-]{27}', t)
    if not m_: print(t[:500]); break
    job = m_.group(0); print(seed, job, flush=True)
    cho_xong(job, f'{D}/sam_{seed}_' + '{}.png', 1)
