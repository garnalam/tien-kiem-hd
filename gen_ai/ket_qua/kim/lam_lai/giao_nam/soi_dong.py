# python .../soi_dong.py ảnh_ra tên,tên : mỗi hàng một bản (seed), mọi khung, cỡ 1:1 sprite
import sys, os; from PIL import Image, ImageDraw
R = 'gen_ai/ket_qua/kim/lam_lai/giao_nam/net/'; L = [(t, s) for t in sys.argv[2].split(',') for s in (1, 2) if os.path.exists(f'{R}d_{t}_{s}/00.png')]; K = [0, 1, 2, 3, 4, 5, 6, 8, 10, 12, 14, 16]; S = .66; d_ = []; y = 0
for t, s in L: h = int(Image.open(f'{R}d_{t}_{s}/00.png').height * S) + 4; d_.append((t, s, y)); y += h
V = Image.new('RGB', (12 * 172, y), (132, 134, 124)); d = ImageDraw.Draw(V)
for t, s, y in d_:
    F = [k for k in range(21) if os.path.exists(f'{R}d_{t}_{s}/{k:02d}.png')]; Q = F if len(F) <= 12 else [F[round(i * (len(F) - 1) / 11)] for i in range(12)]
    for i, k in enumerate(Q): a = Image.open(f'{R}d_{t}_{s}/{k:02d}.png').convert('RGBA'); a = a.resize((int(a.width * S), int(a.height * S)), Image.LANCZOS); V.paste(a, (i * 172, y), a); d.text((i * 172 + 2, y + 2), f'{t}_{s} {k}' if i == 0 else str(k), fill='black')
V.save(sys.argv[1])
