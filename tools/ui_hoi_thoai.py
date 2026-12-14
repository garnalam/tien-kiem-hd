"""PixelLab ve do cho hop thoai NPC (ban phac gen_ai/dau_vao/ui/hoi_thoai_1.png, Lenh 6).
   python tools/ui_hoi_thoai.py khung|nut|chan_dung:<npc> ...
   khung: 688x384 (25 luot) khung hop thoai dai + bien ten.
   nut: 458x256 (15 luot) nut lua chon thuong/dang chon, mui ten tiep, bieu tuong lua chon.
   chan_dung:<npc>: create_portrait_character tu khung dung-nhin-xuong cua canh/nguoi/<npc>.png, 160 px (15 luot).
   Ra gen_ai/ui/hoi_thoai/."""
import sys, io, base64, os, re, time, subprocess, threading
sys.path.insert(0, os.path.dirname(__file__))
from cuoi_ngua_ai import mcp, tai_len, G, TOK
from PIL import Image

D = G + '/gen_ai/ui/hoi_thoai/'
os.makedirs(D, exist_ok=True)
im = Image.open(G + '/gen_ai/dau_vao/ui/hoi_thoai_1.png').convert('RGB').resize((1024, 576), Image.LANCZOS)
b = io.BytesIO(); im.save(b, 'PNG'); STYLE = base64.b64encode(b.getvalue()).decode()
MAU = 'crimson red lacquer, bronze gold, dark brown, parchment beige'

KHUNG = [
    {'id': 'hop', 'kind': 'rounded_rect', 'x': 12, 'y': 150, 'w': 488, 'h': 124},
    {'id': 'giay', 'kind': 'rounded_rect', 'x': 30, 'y': 166, 'w': 452, 'h': 92},
    {'id': 'bien_ten', 'kind': 'rounded_rect', 'x': 120, 'y': 132, 'w': 132, 'h': 26},
    {'id': 'mui_ten', 'kind': 'rounded_rect', 'x': 452, 'y': 238, 'w': 18, 'h': 14, 'label': 'down chevron'},
]
MO_TA_KHUNG = ('A long horizontal Chinese xianxia RPG dialogue box, pixel art, at the bottom of the canvas: thick red lacquered '
               'wooden frame with bronze-gold trim, small upturned golden temple-eave ornaments on the top left and top right corners, '
               'red tassels with gold beads hanging from both ends, gold meander brackets in all four corners. The inside is empty '
               'light parchment paper with faint swirling cloud patterns in the corners. A red name plaque with pointed gold ends sits '
               'on the top edge of the frame on the left. A small gold down-pointing chevron arrow near the bottom right. '
               'The top part of the canvas is empty and transparent. Crisp pixels, no text, no people.')

NUT = [
    {'id': 'nut', 'kind': 'rounded_rect', 'x': 10, 'y': 10, 'w': 240, 'h': 34},
    {'id': 'nut_chon', 'kind': 'rounded_rect', 'x': 262, 'y': 8, 'w': 240, 'h': 38, 'label': 'glowing'},
    {'id': 'bien_ten', 'kind': 'rounded_rect', 'x': 10, 'y': 62, 'w': 150, 'h': 30},
    {'id': 'mui_ten', 'kind': 'rounded_rect', 'x': 180, 'y': 62, 'w': 30, 'h': 26, 'label': 'down chevron'},
] + [{'id': f'bt{i}', 'kind': 'rounded_rect', 'x': 10 + i * 60, 'y': 110, 'w': 48, 'h': 48, 'label': t}
     for i, t in enumerate(['money bag', 'speech bubble', 'exit door arrow', 'scroll', 'crossed swords', 'gift box', 'question mark', 'cooking pot'])] + [
    {'id': 'khung_chan_dung', 'kind': 'rounded_rect', 'x': 10, 'y': 176, 'w': 150, 'h': 74, 'label': 'gold cloud ornament'},
]
MO_TA_NUT = ('Chinese xianxia RPG dialogue UI pieces, pixel art: a long dark red lacquer answer button with gold borders and pointed '
             'gold ends, empty inside; the same button brighter crimson with a glowing gold outline when selected; a red name plaque '
             'with pointed gold ends; a gold down chevron arrow; a row of eight small gold-outlined icons: a money bag with a coin '
             'symbol, a speech bubble with three dots, an exit door with an arrow, a rolled quest scroll, crossed swords, a red gift box, '
             'a gold question mark, a cooking pot; a curly golden auspicious cloud ornament. Crisp pixels, no text.')


def ui(v):
    mo_ta, manh, w, h = {'khung': (MO_TA_KHUNG, KHUNG, 688, 384), 'nut': (MO_TA_NUT, NUT, 458, 256)}[v]
    t = mcp('create_ui_asset', {'description': mo_ta, 'width': w, 'height': h, 'pieces': manh, 'color_palette': MAU,
                                'style_image_base64': STYLE, 'seed': 5, 'name': 'hoi_thoai_' + v})
    print(v, t[:200], flush=True)


def chan_dung(npc):
    a = Image.open(G + f'/canh/nguoi/{npc}.png').convert('RGBA')
    a.crop((0, 160, 160, 320)).save(D + f'vao_{npc}.png')     # hang 1: dung nhin xuong, khung 0
    ref = tai_len(D + f'vao_{npc}.png')
    t = mcp('create_portrait_character', {'image_url': 'upload:' + ref if not ref.startswith(('upload:', 'http')) else ref,
                                          'direction': 'character_to_portrait', 'result_size': 160, 'seed': 11})
    j = re.search(r'([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})', t)
    if not j:
        print(npc, 'LOI', t[:300], flush=True); return
    print(npc, 'job', j.group(1), flush=True)
    for _ in range(60):
        time.sleep(15)
        r = mcp('get_portrait_character', {'job_id': j.group(1)})
        u = re.search(r'https://\S+download\S*', r)
        if u:
            u = u.group(0).rstrip(').,"\'')
            subprocess.run(['curl', '-s', '-L', '-H', f'Authorization: Bearer {TOK}', u, '-o', D + f'cd_{npc}.png'])
            print(npc, 'xong', flush=True); return
        if re.search(r'fail|error', r, re.I) and 'progress' not in r.lower():
            print(npc, 'HONG', r[:300], flush=True); return
    print(npc, 'het gio', flush=True)


ts = []
for v in sys.argv[1:]:
    ts.append(threading.Thread(target=chan_dung, args=(v.split(':')[1],)) if v.startswith('chan_dung:') else threading.Thread(target=ui, args=(v,)))
[t.start() for t in ts]; [t.join() for t in ts]
