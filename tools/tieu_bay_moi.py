"""Phi tiêu bay ra đúng cây đang đeo: trang_bi/<người>/bay_<bậc>.png, 3 hàng: cây trơn / cây + vòng lửa nhỏ (J, JJ, JJJ) / cây + lưỡi cưa lửa (K).
Lấy cây xoay sẵn trong cay_<bậc>.png (tools/lap_tay.py xuat), lửa lấy từ hình bay cũ (tools/ve_tieu4.py). Ô 144, 16 góc.
  python tools/tieu_bay_moi.py
"""
import sys; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image
import do_vao_game as dg, ve_tieu4 as v4
OX = 116; V = 'gen_ai/ket_qua/hoa/vfx/t4_cua_lua/'


def dan(nen, im): nen.alpha_composite(im, ((nen.width - im.width) // 2, (nen.height - im.height) // 2))


def giua(im):      # đặt tâm cây vào đúng giữa ô, để xoay không lắc
    a = np.array(im); ys, xs = np.nonzero(a[..., 3] > 127); return ys, xs


for ng, goc in (('hoa_tieu4', 22), ('hoa_tieu4_nam', 45)):
    B = Image.open(V + 'banh.png').convert('RGBA'); B = [B.crop((i % 4 * 144, i // 4 * 144, i % 4 * 144 + 144, i // 4 * 144 + 144)) for i in range(16)]
    lua = Image.fromarray(v4.vong_lua()).rotate(goc - 45, resample=Image.NEAREST)
    for b in range(1, 7):
        C = Image.open(f'trang_bi/{ng}/cay_{b}.png').convert('RGBA'); O = [C.crop((k % 8 * OX, k // 8 * OX, k % 8 * OX + OX, k // 8 * OX + OX)) for k in range(48)]
        # tâm xoay = trung bình tâm của các góc đối nhau
        t = np.array([[np.mean([z.min(), z.max()]) for z in giua(o)] for o in O]); r = max(max(z.max() - z.min() for z in giua(o)) for o in O); lech = np.abs(t - OX / 2).max()
        T = Image.new('RGBA', (144 * 16, 144 * 3))
        for i in range(16):
            o = O[-3 * i % 48]; L = lua.rotate(-22.5 * i, resample=Image.NEAREST, expand=True)
            for h, nen in enumerate((Image.new('RGBA', (144, 144)), Image.new('RGBA', (144, 144)), B[i].copy())):
                if h == 1: dan(nen, L)
                dan(nen, o); T.paste(nen, (144 * i, 144 * h))
        T.save(f'trang_bi/{ng}/bay_{b}.png', optimize=True); dg.nhap(f'trang_bi/{ng}/bay_{b}.png', 'texture'); print(ng, b, 'cỡ', r, 'lệch tâm', round(float(lech), 1), flush=True)
