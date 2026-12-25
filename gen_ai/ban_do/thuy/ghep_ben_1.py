"""Bản 2 Bến Cảng: thân của ben_1_hong, hai góc nước lấy từ ben_2 (cùng bộ, sạch), thuyền nhỏ quay mũi ra khơi."""
from PIL import Image, ImageDraw
T = 'D:/tien-kiem-hd/gen_ai/ban_do/thuy/y_tuong/'
def lam(thuyen):
    a = Image.open(T + 'ben_1_hong.png').convert('RGB'); c = Image.open(T + 'ben_2_goc.png').convert('RGB')
    for x0, x1, pts in ((0, 215, [(0, 321), (158, 321), (158, 352), (176, 376), (176, 423), (0, 423)]),
                        (440, 632, [(631, 321), (456, 321), (456, 360), (450, 376), (450, 423), (631, 423)])):
        p = c.crop((x0, 340, x1, 424)).resize((x1 - x0, 103), Image.NEAREST)
        lop = a.copy(); lop.paste(p, (x0, 321)); m = Image.new('L', a.size, 0); ImageDraw.Draw(m).polygon(pts, fill=255); a = Image.composite(lop, a, m)
    nuoc = c.crop((330, 84, 366, 168))                 # nước vịnh cùng hàng ở bản 3
    a.paste(nuoc.crop((0, 0, 34, 84)), (333, 84))
    t = Image.open(T + thuyen).convert('RGBA'); t = t.crop(t.getbbox()); r = 74 / t.height; t = t.resize((round(t.width * r), 74), Image.LANCZOS)
    a.paste(t, (350 - t.width // 2, 90), t); return a
if __name__ == '__main__':
    import os, shutil
    if not os.path.exists(T + 'ben_2_goc.png'): shutil.copy(T + 'ben_2.png', T + 'ben_2_goc.png')
    lam('thuyen_b.png').save(T + 'ben_1.png')
    c = Image.open(T + 'ben_2_goc.png').convert('RGB')   # bản 3: thay thuyền nhỏ giữa vịnh cho mũi quay ra biển
    c.paste(c.crop((272, 56, 298, 116)), (301, 56))
    t = Image.open(T + 'thuyen_b.png').convert('RGBA'); t = t.crop(t.getbbox()); r = 54 / t.height; t = t.resize((round(t.width * r), 54), Image.LANCZOS)
    c.paste(t, (314 - t.width // 2, 59), t); c.save(T + 'ben_2.png')
