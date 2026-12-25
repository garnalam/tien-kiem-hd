"""Toàn cảnh Thổ: khung ChatGPT đã là lục giác, chỉ lệch chút so với Mộc. Co cảnh theo tia từ tâm cho vừa lòng lục giác,
rồi lắp khung lấy nguyên từ toàn cảnh Mộc đã chốt (nửa trái lật sang phải nên hai bên cân).

Chạy: py -I -X utf8 nan_khung_00.py                -> y_tuong/mau_00.png (ảnh mẫu gửi PixelLab) + khung_luc_giac.png
      py -I -X utf8 nan_khung_00.py <vào> <ra>     -> lắp khung chuẩn lên một bản phác đã vẽ
"""
import sys
from PIL import Image, ImageDraw
import numpy as np
B = 'D:/tien-kiem-hd/gen_ai/ban_do/'
T = B + 'tho/y_tuong/'
MOC = B + 'moc/y_tuong/00_chatgpt.png'
S = 1254
# Lòng khung (mép trong) đo trên ảnh gốc 1254: Mộc là lục giác có hai đoạn đứng ngắn ở hai bên, Thổ gần giống
BAT = [(374, 34), (882, 34), (1230, 600), (1230, 692), (910, 1212), (342, 1212), (24, 692), (24, 600)]
LUC = [(343, 33), (S - 343, 33), (S - 33, 536), (S - 33, 714), (S - 335, 1211), (335, 1211), (33, 714), (33, 536)]


def khung():
    """Khung Mộc trong suốt ở lòng, chỉ lấy nửa trái (nửa phải có cổng đè lên khung) rồi lật."""
    a = np.asarray(Image.open(MOC).convert('RGB')).copy()
    a[1200:, 560:627] = a[1200:, 470:537]              # chỗ cổng nam đè lên cạnh dưới
    n = S // 2
    a[:, n:] = a[:, :n][:, ::-1]
    m = Image.new('L', (S, S), 255)
    ImageDraw.Draw(m).polygon(LUC, fill=0)
    return Image.fromarray(np.dstack([a, np.asarray(m)]))


def bien(da_giac, goc):
    """Khoảng cách từ tâm tới mép đa giác lồi theo từng góc."""
    c = S / 2; ra = np.full(goc.shape, 1e9); dx, dy = np.cos(goc), np.sin(goc)
    for (x0, y0), (x1, y1) in zip(da_giac, da_giac[1:] + da_giac[:1]):
        ex, ey = x1 - x0, y1 - y0; nx, ny = ey, -ex
        d = nx * (x0 - c) + ny * (y0 - c)
        if d < 0: nx, ny, d = -nx, -ny, -d
        k = nx * dx + ny * dy
        ra = np.where(k > 1e-6, np.minimum(ra, d / np.maximum(k, 1e-6)), ra)
    return ra


def main():
    K = khung(); K.save(T + 'khung_luc_giac.png')
    if len(sys.argv) > 2:
        a = Image.open(sys.argv[1]).convert('RGB'); k = K.resize(a.size, Image.BOX)
        k.putalpha(k.getchannel('A').point(lambda v: 255 if v > 127 else 0))
        a.paste(k, (0, 0), k); a.save(sys.argv[2]); return
    a = np.asarray(Image.open(T + 'goc/00_chatgpt.png').convert('RGB'))
    y, x = np.mgrid[0:S, 0:S].astype(float); c = S / 2; dx, dy = x - c, y - c
    r = np.hypot(dx, dy); g = np.arctan2(dy, dx)
    t = np.clip(r / bien(LUC, g), 0, 1.02)
    k = bien(BAT, g) / bien(LUC, g)                    # tỉ lệ ở mép
    he = 1 + (k - 1) * np.clip((t - .35) / .65, 0, 1) ** 1.3   # giữa thành giữ nguyên, càng ra mép càng co
    xs = np.clip(c + dx * he, 0, S - 1).astype(int); ys = np.clip(c + dy * he, 0, S - 1).astype(int)
    b = Image.fromarray(a[ys, xs]); b.paste(K, (0, 0), K); b.save(T + 'mau_00.png')


main()
