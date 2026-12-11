"""Gắn vũ khí sau lưng (tools/vu_khi_lung.py) cho dung8/di16/chay16/trung_don2 rồi làm ảnh soát + GIF xem trước.
   python tools/xem_di_chuyen_nv9.py <hệ/thư mục> [<hệ/thư mục> ...]   -> <dl>/Ghep, <thư mục>/duyet_di_chuyen.png|.gif"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vu_khi_lung as vk
from PIL import Image, ImageDraw
NEN = (64, 78, 60, 255)
def khung(d): return [Image.open(f'{d}/{f}').convert('RGBA') for f in sorted(os.listdir(d)) if f.endswith('.png')]
def neo(im):   # đặt vào ô 136, chân ở giữa dưới (căn theo đáy ô gốc như PixelLab: chân cách đáy cố định)
    c = Image.new('RGBA', (136, 136)); c.alpha_composite(im, ((136 - im.width) // 2, 136 - im.height - (136 - im.height) // 2 + (im.height - 112) // 2 if im.height > 112 else 12)); return c
for t in sys.argv[1:]:
    dl = f'gen_ai/ket_qua/{t}/dl'; co = f'{dl}/Idle/rotations'; kh = f'{dl}/Khong_vu_khi'
    hang = []
    for a in ('dung8', 'di16', 'chay16', 'chay_mau', 'trung_don2'):
        for h in ('south', 'west', 'north'):
            src = f'{kh}/animations/{a}/{h}'
            if not os.path.isdir(src): continue
            ra = f'{dl}/Ghep/animations/{a}/{h}'; vk.lam_thu_muc(co, f'{kh}/rotations', src, h, ra)
            hang.append((f'{a} {h}', khung(ra)))
    hang.append(('nga west (co vu khi)', khung(f'{dl}/Idle/animations/nga/west')))
    # ảnh soát: tối đa 8 khung mỗi hàng
    S = 136; o = Image.new('RGBA', (8 * S + 120, len(hang) * S), NEN); d = ImageDraw.Draw(o)
    for y, (ten, fs) in enumerate(hang):
        d.text((4, y * S + 60), ten, fill='white')
        bu = max(1, len(fs) // 8)
        for x, f in enumerate(fs[::bu][:8]): o.alpha_composite(neo(f), (120 + x * S, y * S))
    o.save(f'gen_ai/ket_qua/{t}/duyet_di_chuyen.png')
    # GIF: lưới 3 cột (trước / ngang / sau) cho đứng, đi, chạy + trúng đòn, ngã; phóng 2
    n = 32; Z = 2; cot = 3; dong = (len(hang) + cot - 1) // cot; anh = []
    for i in range(n):
        g = Image.new('RGBA', (cot * S * Z, dong * (S * Z + 16)), NEN); dg = ImageDraw.Draw(g)
        for k, (ten, fs) in enumerate(hang):
            f = neo(fs[i % len(fs)]).resize((S * Z, S * Z), Image.NEAREST); x = (k % cot) * S * Z; y = (k // cot) * (S * Z + 16)
            g.alpha_composite(f, (x, y + 16)); dg.text((x + 6, y + 2), ten, fill='white')
        anh.append(g.convert('RGB'))
    anh[0].save(f'gen_ai/ket_qua/{t}/duyet_di_chuyen.gif', save_all=True, append_images=anh[1:], duration=70, loop=0)
    print(t, len(hang), 'hang')
