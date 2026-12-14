"""PixelLab ve do cho cua so Nhan vat + Tui do (ban phac gen_ai/dau_vao/ui/nhan_vat_tui_do_1.png, Lenh 4).
   python tools/ui_tui_do.py khung|o|bieu_tuong ...  -> in ui_asset_id (xem bang get_ui_asset).
   khung: 688x384 (25 luot) cua so 2 trang co mai, ve o 510x309 roi phong x2 trong game.
   o: 458x256 (15 luot) o trang bi, o do, tab, bien vang, khung chu thich, bien ten, bien canh gioi, khung chi so, thanh tu vi, nut dong.
   bieu_tuong: 458x256 (15 luot) 40 bieu tuong vat pham + chi so, luoi 8x5.
   Toa do manh tren luoi ao 512x286."""
import sys, io, base64, os
sys.path.insert(0, os.path.dirname(__file__))
from cuoi_ngua_ai import mcp, G
from PIL import Image

im = Image.open(G + '/gen_ai/dau_vao/ui/nhan_vat_tui_do_1.png').convert('RGB').resize((1024, 576), Image.LANCZOS)
b = io.BytesIO(); im.save(b, 'PNG'); STYLE = base64.b64encode(b.getvalue()).decode()
MAU = 'crimson red lacquer, bronze gold, dark brown, parchment beige'

KHUNG = [
    {'id': 'cua_so', 'kind': 'rounded_rect', 'x': 66, 'y': 28, 'w': 380, 'h': 230},
    {'id': 'trang_trai', 'kind': 'rounded_rect', 'x': 82, 'y': 64, 'w': 168, 'h': 182},
    {'id': 'trang_phai', 'kind': 'rounded_rect', 'x': 262, 'y': 64, 'w': 168, 'h': 182},
    {'id': 'bien_1', 'kind': 'rounded_rect', 'x': 112, 'y': 40, 'w': 108, 'h': 22},
    {'id': 'bien_2', 'kind': 'rounded_rect', 'x': 292, 'y': 40, 'w': 108, 'h': 22},
    {'id': 'dong', 'kind': 'circle', 'x': 432, 'y': 50, 'r': 10, 'label': 'close X icon'},
]
MO_TA_KHUNG = ('A large Chinese xianxia RPG character and inventory window, pixel art: red lacquered wooden frame with bronze-gold '
               'trim, a curved temple roof along the top edge with upturned golden eaves and a gold flower medallion in the middle, '
               'red tassels hanging from both sides, gold meander corner brackets. Inside two pages side by side: the left page is '
               'empty light parchment with faint cloud patterns, the right page is empty dark brown wood. Two empty red name plaques '
               'with gold ends on top of the pages, a small square gold close button at the top right. Crisp pixels, no text.')

O = [
    {'id': 'o_trang_bi', 'kind': 'rounded_rect', 'x': 10, 'y': 10, 'w': 56, 'h': 56},
    {'id': 'o_do', 'kind': 'rounded_rect', 'x': 78, 'y': 12, 'w': 52, 'h': 52},
    {'id': 'o_do_chon', 'kind': 'rounded_rect', 'x': 142, 'y': 12, 'w': 52, 'h': 52, 'label': 'glowing slot'},
    {'id': 'tab', 'kind': 'rounded_rect', 'x': 208, 'y': 22, 'w': 88, 'h': 30},
    {'id': 'tab_chon', 'kind': 'rounded_rect', 'x': 306, 'y': 22, 'w': 88, 'h': 30, 'label': 'red tab'},
    {'id': 'vang', 'kind': 'rounded_rect', 'x': 404, 'y': 22, 'w': 100, 'h': 30, 'label': 'coin icon'},
    {'id': 'chu_thich', 'kind': 'rounded_rect', 'x': 10, 'y': 86, 'w': 200, 'h': 110},
    {'id': 'bien_ten', 'kind': 'rounded_rect', 'x': 226, 'y': 86, 'w': 150, 'h': 30},
    {'id': 'bien_canh_gioi', 'kind': 'rounded_rect', 'x': 226, 'y': 130, 'w': 200, 'h': 28},
    {'id': 'dong', 'kind': 'rounded_rect', 'x': 452, 'y': 90, 'w': 40, 'h': 40, 'label': 'X icon'},
    {'id': 'khung_chi_so', 'kind': 'rounded_rect', 'x': 10, 'y': 210, 'w': 262, 'h': 68},
    {'id': 'thanh_tu_vi', 'kind': 'rounded_rect', 'x': 290, 'y': 186, 'w': 210, 'h': 18},
    {'id': 'be_nguoi', 'kind': 'circle', 'x': 400, 'y': 246, 'r': 34, 'label': 'round carved disc'},
]
MO_TA_O = ('Chinese xianxia RPG inventory UI pieces, pixel art, red lacquer and bronze-gold trim: a square gold-framed '
           'equipment slot with an empty dark inside; a square dark item slot with thin bronze border; the same slot glowing '
           'purple when selected; a dark brown tab button with gold border; an active bright red tab button; a gold coin '
           'counter bar with a small coin icon at the left; a dark tooltip box with gold corners; a red name plaque with gold '
           'ends; a long brown plaque with gold cloud ornaments at both ends; a square gold close button with an X; a thin '
           'parchment stats box with gold border; a long empty progress bar frame; a faint round carved stone disc. Crisp pixels, no text.')

TEN = ['red health potion bottle', 'blue mana potion bottle', 'purple elixir bottle', 'green herb leaves', 'red berries',
       'ginseng root', 'blue ore chunk', 'grey iron ore', 'gold ore nuggets', 'purple amethyst crystal',
       'green jade crystal', 'yellow paper scroll', 'blue book', 'purple book', 'sealed letter',
       'rolled map scroll', 'spear', 'flying sword', 'long bow', 'wooden staff',
       'blue water staff', 'folding fan', 'great guandao blade', 'four-blade shuriken', 'battle axe',
       'zither guqin', 'gold helmet', 'gold armour', 'belt', 'boots',
       'jade pendant', 'silver ring', 'red heart', 'blue water drop', 'crossed swords',
       'round shield', 'golden burst star', 'golden wing', 'gold coin pile', 'spirit stone']
BIEU = [{'id': f'b{i:02d}', 'kind': 'rounded_rect', 'x': 4 + (i % 8) * 63.5, 'y': 3 + (i // 8) * 56.5,
         'w': 56, 'h': 52, 'label': t.split()[-1] + ' icon'} for i, t in enumerate(TEN)]
MO_TA_BIEU = ('A sheet of 40 small pixel art item icons for a Chinese xianxia RPG, each alone in its own cell, bold dark outline, '
              'bright readable colours, no frames, no slots, no text. In order, left to right, top to bottom: ' + ', '.join(TEN) + '.')

VIEC = {'khung': (MO_TA_KHUNG, KHUNG, 688, 384, 'tui_khung'), 'o': (MO_TA_O, O, 458, 256, 'tui_o'),
        'bieu_tuong': (MO_TA_BIEU, BIEU, 458, 256, 'tui_bieu_tuong')}
for v in sys.argv[1:]:
    mo_ta, manh, w, h, ten = VIEC[v]
    t = mcp('create_ui_asset', {'description': mo_ta, 'width': w, 'height': h, 'pieces': manh, 'color_palette': MAU,
                                'style_image_base64': STYLE, 'seed': 3, 'name': ten})
    print(v, t[:160], flush=True)
