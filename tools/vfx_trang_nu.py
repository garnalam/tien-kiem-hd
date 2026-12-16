"""Đạn J Thủy trượng nữ: lưỡi nước hình trăng khuyết (hình gốc trang_nu/t6.png của PixelLab pixen, lật ngang; chuyển động pixminimax khoá đầu = cuối)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
import vfx_thuy_jjj as v
v.O = O = 'gen_ai/ket_qua/thuy/trang_nu/'


def gen():
    a = Image.open(O + 't6.png').convert('RGBA').transpose(Image.FLIP_LEFT_RIGHT); W = Image.new('RGBA', (72, 72)); W.alpha_composite(a, (22, 4)); W.save(O + 'trang.png')
    j = v.gui('trang.png', 'trang.png', 8, 'the crescent water blade flies to the right: water streaks rush along the curve from the thick middle to both sharp tips, '
              'foam on the outer edge ripples, small droplets peel off and trail away to the left; the crescent keeps the same size, shape and place the whole time, seamless loop',
              'a thin crescent shaped blade of flowing water with white foam outer edge', huong='east')
    v.lay(j, 'bay', 8)


def tam():
    """chien_dau/thuy_truong_nu_trang{,_xuong,_len}.png: 4x2 ô, hướng xuống/lên là xoay đúng 90 độ (không vỡ điểm ảnh)."""
    F = [Image.open(f'{O}bay/{i:02d}.png').convert('RGBA') for i in range(8)]
    for f in F:      # bỏ chấm đen lạc AI vẽ quanh lưỡi nước
        for y in range(72):
            for x in range(72):
                c = f.getpixel((x, y))
                if c[3] and max(c[:3]) < 45: f.putpixel((x, y), (0, 0, 0, 0))
    for s, q in (('', None), ('_xuong', Image.ROTATE_270), ('_len', Image.ROTATE_90)):
        W = Image.new('RGBA', (4 * 72, 2 * 72))
        for i, f in enumerate(F): W.alpha_composite(f.transpose(q) if q is not None else f, (i % 4 * 72, i // 4 * 72))
        W.save(f'chien_dau/thuy_truong_nu_trang{s}.png')


if __name__ == '__main__': globals()[sys.argv[1]]()
