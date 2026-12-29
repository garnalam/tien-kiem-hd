"""Nối phần sóng bị cắt ở mép khung (19/12, user không muốn mép cắt thẳng): mở rộng khung, để PixelLab inpaint_image vẽ tiếp vào phần mới.
python tools/song_noi.py <ảnh trong song_bang/> <thêm trái> <thêm phải> <thêm trên> <thêm dưới> <tên ra>"""
import os, re, sys
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cuoi_ngua_ai import mcp, tai_len, cho_xong
K = 'gen_ai/ket_qua/thuy/song_bang/'; T = 'gen_ai/ket_qua/thuy/song_bang/noi/'; os.makedirs(T, exist_ok=True)
MO = ('Continue this wave naturally into the empty area: complete the cut-off part of the wave so it ends by itself, the small front wave finishes its curl and its end breaks into white foam and spray, '
      'the edges taper into foam and droplets. Match the existing pixel art style, colours and pixel scale exactly. Transparent background.')
if __name__ == '__main__':
    ten, l, r, t, b, ra = sys.argv[1], *map(int, sys.argv[2:6]), sys.argv[6]
    a = Image.open(K + ten).convert('RGBA'); W, H = a.width + l + r, a.height + t + b
    im = Image.new('RGBA', (W, H)); im.paste(a, (l, t)); im.save(T + ra + '_vao.png')
    m = Image.new('L', (W, H), 255); ch = 14      # trắng = vẽ lại: phần mới + một dải chồng vào mép cũ
    m.paste(0, (l + (ch if l else 0), t + (ch if t else 0), l + a.width - (ch if r else 0), t + a.height - (ch if b else 0))); m.convert('RGB').save(T + ra + '_mat.png')
    q = mcp('inpaint_image', {'image_url': tai_len(T + ra + '_vao.png'), 'mask_image_url': tai_len(T + ra + '_mat.png'), 'description': MO, 'no_background': True})
    j = re.search(r'job_id"?\W+([0-9a-f-]{36})', q)
    if not j: print(q[:500]); raise SystemExit
    cho_xong(j.group(1), K + ra + '_{}.png', 1); print(ra, Image.open(K + ra + '_0.png').size, Image.open(K + ra + '_0.png').getbbox())
