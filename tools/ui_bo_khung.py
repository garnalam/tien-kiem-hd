"""PixelLab ve bo khung UI (kit) theo ban phac gen_ai/dau_vao/ui/bo_khung_1.png.
   python tools/ui_bo_khung.py <seed> ...   -> in ra ui_asset_id moi ban
   Khung ve 600x448 (4:3, 25 luot/ban). Toa do manh tren luoi 512x382."""
import sys, io, base64, json
sys.path.insert(0, __import__('os').path.dirname(__file__))
from cuoi_ngua_ai import mcp, G
from PIL import Image

im = Image.open(G + '/gen_ai/dau_vao/ui/bo_khung_1.png').convert('RGB').resize((1024, 768), Image.LANCZOS)
b = io.BytesIO(); im.save(b, 'PNG'); STYLE = base64.b64encode(b.getvalue()).decode()

MANH = [
    {'id': 'khung_lon', 'kind': 'rounded_rect', 'x': 10, 'y': 34, 'w': 290, 'h': 150},
    {'id': 'khung_nho', 'kind': 'rounded_rect', 'x': 326, 'y': 34, 'w': 176, 'h': 96},
    {'id': 'chu_thich', 'kind': 'rounded_rect', 'x': 326, 'y': 146, 'w': 176, 'h': 52},
    {'id': 'nut', 'kind': 'rounded_rect', 'x': 14, 'y': 206, 'w': 150, 'h': 30},
    {'id': 'o_tron', 'kind': 'circle', 'x': 196, 'y': 221, 'r': 17},
    {'id': 'o_chieu', 'kind': 'rounded_rect', 'x': 236, 'y': 200, 'w': 44, 'h': 44},
    {'id': 'thanh_mau', 'kind': 'rounded_rect', 'x': 14, 'y': 254, 'w': 230, 'h': 14, 'label': 'red bar'},
    {'id': 'thanh_noi_luc', 'kind': 'rounded_rect', 'x': 14, 'y': 278, 'w': 230, 'h': 14, 'label': 'blue bar'},
    {'id': 'thanh_kiem_khi', 'kind': 'rounded_rect', 'x': 14, 'y': 302, 'w': 230, 'h': 14, 'label': 'gold segments'},
    {'id': 'thanh_kinh_nghiem', 'kind': 'rounded_rect', 'x': 14, 'y': 326, 'w': 230, 'h': 8, 'label': 'green'},
    {'id': 'bang_cuon', 'kind': 'rounded_rect', 'x': 290, 'y': 262, 'w': 212, 'h': 44},
    {'id': 'gach_ngang', 'kind': 'rounded_rect', 'x': 290, 'y': 330, 'w': 212, 'h': 8},
]
MO_TA = ('Chinese xianxia fantasy RPG UI kit, pixel art. Frames of red lacquered wood with bronze-gold trim and gold '
         'cloud-scroll corner ornaments, the large and small windows topped by a small curved pagoda roof with gold '
         'finials and red tassels; aged parchment paper inside the frames with faint cloud patterns. Flat red button '
         'with gold fret corners; round dark slot with gold ring; square skill key slot with gold rim and dark inside; '
         'bars set in gold fretwork end caps; a scroll banner with wooden rollers; a thin gold divider with a knot in the middle. '
         'Crisp pixels, clean outlines, no text.')

for s in sys.argv[1:]:
    t = mcp('create_ui_asset', {'description': MO_TA, 'width': 600, 'height': 448, 'pieces': MANH,
                                'color_palette': 'crimson red lacquer, bronze gold, parchment beige, dark brown',
                                'style_image_base64': STYLE, 'seed': int(s), 'name': f'bo_khung_{s}'})
    print(s, t[:600], flush=True)
