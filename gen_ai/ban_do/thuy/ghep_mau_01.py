"""Ảnh mẫu Bến Cảng cho bản 2: bỏ hai nhà lớn ở góc dưới (che người chơi), thay bằng nước sen và bồn hoa thấp."""
from PIL import Image, ImageDraw, ImageFilter
T = 'D:/tien-kiem-hd/gen_ai/ban_do/thuy/y_tuong/'
a = Image.open(T + 'goc/01_ben_cang.png').convert('RGB'); k = a.width / 1400
def cat(*h): return a.crop([int(v * k) for v in h])
sen, nuoc = cat(0, 570, 128, 690), cat(812, 215, 868, 285)
def phu(b, pts, gh):
    lop = b.copy()
    for yy in range(0, 240, 68):
        for xx in range(0, 400, 54): lop.paste(nuoc, (int((gh[0] + xx) * k), int((gh[1] + yy) * k)))
    m = Image.new('L', a.size, 0); ImageDraw.Draw(m).polygon([(x * k, y * k) for x, y in pts], fill=255)
    return Image.composite(lop, b, m.filter(ImageFilter.GaussianBlur(2)))
b = phu(a, [(0, 722), (330, 712), (385, 800), (385, 933), (0, 933)], (0, 700))
b = phu(b, [(1030, 712), (1400, 700), (1400, 933), (1010, 933), (1010, 800)], (1010, 700))
for x, y in ((10, 735), (170, 800), (1080, 740), (1250, 800)): b.paste(sen, (int(x * k), int(y * k)))
b.save(T + 'mau_01.png'); b.resize((1200, 800)).save('D:/Claude/temp/claude/s/084327994814/scratchpad/mau_01.png')
