# Nu song dao Tho, huong truoc: AI to hai dau bao dao thoi ra o hong mau hong nhat nhu luoi dao,
# trong khi nhin tu sau bao mau nau go. To lai dau bao (vung hong, mau nhat) thanh nau theo do sang.
# Chay 1 lan sau khi tai dl (tu thu muc goc du an): ~/anaconda3/python.exe -I tools/sua_bao_tho.py
import os, numpy as np
from PIL import Image
DL = 'gen_ai/ket_qua/tho/nu_song_dao/dl'
NAU = np.array([(0x2c, 0x18, 0x10), (0x4a, 0x2c, 0x1a), (0x6a, 0x42, 0x26), (0x86, 0x58, 0x34)], float)

def sua(p, y0=58):
    x = np.array(Image.open(p).convert('RGBA')).astype(float); h, w = x.shape[:2]
    r, g, b, a = x[..., 0], x[..., 1], x[..., 2], x[..., 3]
    L = r * 0.3 + g * 0.59 + b * 0.11
    cx = w / 2; yy, xx = np.mgrid[0:h, 0:w]
    hong = (yy >= y0 * h / 96) & (yy <= 76 * h / 96) & (np.abs(xx - cx) >= 10 * w / 96)
    vang = (r > 150) & (g > 110) & (b < 90)                  # chuoi, giap vang
    da = (r > 170) & (r - b > 50) & (g > 120)                # da tay
    nhat = (a > 0) & (L > 95) & ~vang & ~da
    m = hong & nhat
    t = np.clip((L - 95) / 140, 0, 1) * (len(NAU) - 1); i = np.floor(t).astype(int).clip(0, len(NAU) - 2); f = (t - i)[..., None]
    x[..., :3] = np.where(m[..., None], NAU[i] * (1 - f) + NAU[i + 1] * f, x[..., :3])
    Image.fromarray(x.astype(np.uint8)).save(p); return int(m.sum())

# ban goc giu NGOAI thu muc dl (file la trong thu muc khung se bi tool dung nhat vao)
GOC = 'gen_ai/ket_qua/tho/nu_song_dao/goc_sua/Idle/rotations/south.png'
p = f'{DL}/Idle/rotations/south.png'
os.makedirs(os.path.dirname(GOC), exist_ok=True)
if os.path.exists(p + '.goc') and not os.path.exists(GOC): os.replace(p + '.goc', GOC)   # don ban cu
if not os.path.exists(GOC): Image.open(p).save(GOC, 'PNG')
Image.open(GOC).save(p)
print('xoay south', sua(p))
