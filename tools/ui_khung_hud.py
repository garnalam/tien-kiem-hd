"""PixelLab ve cac khung rieng cua HUD theo ban phac gen_ai/dau_vao/ui/hud_1.png (16:9 688x384, 25 luot/ban).
   python tools/ui_khung_hud.py <seed> ...  -> in ui_asset_id. Toa do manh tren luoi 512x286."""
import sys, io, base64, os
sys.path.insert(0, os.path.dirname(__file__))
from cuoi_ngua_ai import mcp, G
from PIL import Image

im = Image.open(G + '/gen_ai/dau_vao/ui/hud_1.png').convert('RGB').resize((1024, 576), Image.LANCZOS)
b = io.BytesIO(); im.save(b, 'PNG'); STYLE = base64.b64encode(b.getvalue()).decode()

MANH = [
    {'id': 'o_mat', 'kind': 'circle', 'x': 44, 'y': 52, 'r': 36},
    {'id': 'bien_ten', 'kind': 'rounded_rect', 'x': 86, 'y': 14, 'w': 120, 'h': 24},
    {'id': 'ban_do_nho', 'kind': 'circle', 'x': 452, 'y': 74, 'r': 46},
    {'id': 'bien_ban_do', 'kind': 'rounded_rect', 'x': 404, 'y': 6, 'w': 96, 'h': 20},
    {'id': 'huy_hieu_quai', 'kind': 'circle', 'x': 232, 'y': 34, 'r': 18},
    {'id': 'thanh_quai', 'kind': 'rounded_rect', 'x': 254, 'y': 26, 'w': 120, 'h': 16},
    {'id': 'bang_nhiem_vu', 'kind': 'rounded_rect', 'x': 330, 'y': 134, 'w': 172, 'h': 64},
    {'id': 'bang_tin', 'kind': 'rounded_rect', 'x': 8, 'y': 150, 'w': 150, 'h': 56},
    {'id': 'khay_chieu', 'kind': 'rounded_rect', 'x': 120, 'y': 222, 'w': 262, 'h': 52},
    {'id': 'nut_tui', 'kind': 'circle', 'x': 412, 'y': 254, 'r': 15, 'label': 'bag icon'},
    {'id': 'nut_nguoi', 'kind': 'circle', 'x': 444, 'y': 254, 'r': 15, 'label': 'person icon'},
    {'id': 'nut_ban_do', 'kind': 'circle', 'x': 476, 'y': 254, 'r': 15, 'label': 'map icon'},
    {'id': 'nut_cai_dat', 'kind': 'circle', 'x': 412, 'y': 214, 'r': 15, 'label': 'gear icon'},
]
MO_TA = ('In-game HUD frames for a Chinese xianxia pixel art RPG, red lacquered wood and bronze-gold trim with small cloud '
         'scroll ornaments. A round gold medallion portrait frame with cloud flourishes and an empty dark inside; a red name '
         'plaque with gold ends; a round gold minimap frame with an empty inside and a small title plaque on top; a boss health '
         'bar frame with a round emblem at its left end; a dark brown translucent quest panel with gold border; a dark chat log '
         'panel with thin gold border; a long red lacquer skill tray with gold corners and an empty dark inside; four round gold '
         'menu buttons with simple icons. Crisp pixels, clean outlines, no text.')

for s in sys.argv[1:]:
    t = mcp('create_ui_asset', {'description': MO_TA, 'width': 688, 'height': 384, 'pieces': MANH,
                                'color_palette': 'crimson red lacquer, bronze gold, dark brown, parchment beige',
                                'style_image_base64': STYLE, 'seed': int(s), 'name': f'khung_hud_{s}'})
    print(s, t[:120], flush=True)
