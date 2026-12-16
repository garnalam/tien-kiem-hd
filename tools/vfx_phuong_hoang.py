"""Phượng hoàng lửa của JJJ Đại đao nữ: xếp khung PixelLab (gen_ai/ket_qua/hoa/phuong/) thành chien_dau/phuong_hoang_<hướng>.png.
Ô 176x176, 6 cột, tâm (88, 88). Khung 0-4: lông lửa tụ lại thành phượng (bản tan chạy ngược) · 5-20: bay vỗ cánh · 21-30: tan thành lông lửa."""
from PIL import Image
D = 'gen_ai/ket_qua/hoa/phuong/'
TAN = {'ngang': ('ngang_n4', (13, 12, 11, 10, 9), (2, 3, 4, 6, 8, 10, 11, 12, 13, 14), 6), 'xuong': ('xuong_n2', (12, 10, 8, 6, 5), (4, 5, 6, 7, 8, 9, 11, 12, 13, 14), 1), 'len': ('len_n2', (11, 9, 7, 4, 2), (1, 2, 3, 5, 7, 9, 10, 11, 12, 14), 1)}


def tam():
    for h, (t, sinh, tan, vao) in TAN.items():
        F = [f'{t}/{k:02d}' for k in sinh] + [f'{h}_bay/{(vao + i - 1) % 16 + 1:02d}' for i in range(16)] + [f'{t}/{k:02d}' for k in tan]
        W = Image.new('RGBA', (6 * 176, 6 * 176))
        for i, f in enumerate(F): a = Image.open(f'{D}{f}.png').convert('RGBA'); W.paste(a, (i % 6 * 176, i // 6 * 176))
        W.save(f'chien_dau/phuong_hoang_{h}.png'); print(h, len(F))


if __name__ == '__main__': tam()
