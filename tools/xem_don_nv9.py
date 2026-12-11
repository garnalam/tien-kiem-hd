"""Ảnh soát đòn: python tools/xem_don_nv9.py <hệ/thư mục> <tiền tố hoạt cảnh, vd J1_giao_nu> [ra.png]
   Ba hàng ngang/xuong/len, mọi khung (ô 144), nền xanh, số khung."""
import os, sys
from PIL import Image, ImageDraw
t, tien = sys.argv[1], sys.argv[2]; ra = sys.argv[3] if len(sys.argv) > 3 else f'gen_ai/ket_qua/{t}/soat_{tien}.png'
A = f'gen_ai/ket_qua/{t}/dl/Idle/animations'
hang = []
for h, d in (('ngang', 'west'), ('xuong', 'south'), ('len', 'north')):
    p = f'{A}/{tien}_{h}/{d}'
    if os.path.isdir(p): hang.append((h, [Image.open(f'{p}/{f}').convert('RGBA') for f in sorted(os.listdir(p))]))
S = max(max(f.width, f.height) for _, fs in hang for f in fs); n = max(len(fs) for _, fs in hang)
o = Image.new('RGBA', (n * S, len(hang) * (S + 12)), (64, 78, 60, 255)); d = ImageDraw.Draw(o)
for y, (h, fs) in enumerate(hang):
    for x, f in enumerate(fs):
        o.alpha_composite(f, (x * S + (S - f.width) // 2, y * (S + 12) + 12 + (S - f.height) // 2)); d.text((x * S + 2, y * (S + 12)), f'{h} {x}', fill='white')
o.save(ra); print(ra, o.size)
