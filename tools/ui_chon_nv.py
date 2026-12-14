"""PixelLab cho man chon nhan vat (ban phac gen_ai/dau_vao/ui/chon_nhan_vat_1.png):
   nen 640x360 (create_image_pro, 25 luot) phong x2 = 1280x720 net; an 5 he + khung the (create_ui_asset 458x256, 15 luot).
   He Kim = SAM SET (user 14/12). Ra gen_ai/ui/chon_nv/"""
import sys, io, base64, os, re
sys.path.insert(0, os.path.dirname(__file__))
from cuoi_ngua_ai import mcp, tai_len, cho_xong, G
from PIL import Image
D = G + '/gen_ai/ui/chon_nv/'
phac = G + '/gen_ai/dau_vao/ui/chon_nhan_vat_1.png'
im = Image.open(phac).convert('RGB').resize((1024, 576), Image.LANCZOS); im.save(D + 'phac_1024.png')
b = io.BytesIO(); im.save(b, 'PNG'); STYLE = base64.b64encode(b.getvalue()).decode()
ref = tai_len(D + 'phac_1024.png')
viec = sys.argv[1:] or ['nen', 'an']
if 'nen' in viec:
    t = mcp('create_image_pro', {
        'description': ('Pixel art background for a character select screen of a xianxia RPG, 16:9, seen from slightly above: '
                        'a grand round stone platform with carved circular rings in the exact centre, empty, on a stone terrace '
                        'with white stone balustrades, two glowing stone lanterns beside the platform, a wide paved circular plaza '
                        'in the foreground; behind: misty mountain cliffs with temples and waterfalls, sea of clouds, purple-pink dusk '
                        'sky with soft golden light; pink cherry blossom trees and rocks in the left and right corners. '
                        'No characters, no people, no text, no UI panels, no buttons.'),
        'width': 640, 'height': 360, 'no_background': False, 'style_image_url': ref,
        'reference_images': [{'url': ref, 'usage': 'scene layout and mood only: terrace, round platform, lanterns, cliffs, cherry trees; ignore every UI panel, button, card and character'}],
        'seed': 5})
    j = re.search(r'job_id: ([0-9a-f-]{36})', t) or re.search(r'([0-9a-f]{8}-[0-9a-f-]{27})', t)
    print('nen', t[:300] if not j else j.group(1), flush=True)
    if j:
        cho_xong(j.group(1), D + 'nen_{}.png', 1); print('nen xong', flush=True)
if 'an' in viec:
    MANH = [{'id': f'an{i}', 'kind': 'circle', 'x': 56 + i * 100, 'y': 52, 'r': 30, 'label': l} for i, l in enumerate(
        ['yellow lightning bolt icon', 'green leaf sprout icon', 'blue water swirl icon', 'red flame icon', 'brown mountain icon'])]
    MANH += [{'id': 'the1', 'kind': 'rounded_rect', 'x': 40, 'y': 116, 'w': 112, 'h': 150},
             {'id': 'the2', 'kind': 'rounded_rect', 'x': 180, 'y': 116, 'w': 112, 'h': 150},
             {'id': 'nut_gioi', 'kind': 'rounded_rect', 'x': 330, 'y': 150, 'w': 150, 'h': 40}]
    t = mcp('create_ui_asset', {
        'description': ('Chinese xianxia RPG character select UI pieces, pixel art: five round bronze-gold medallion emblems with a '
                        'dark inner disc, each holding one element symbol; two portrait card frames of gold trim with cloud corners '
                        'and an empty dark brown inside with a small name plate at the bottom; a two-part red and gold toggle button. '
                        'Crisp pixels, no text.'),
        'width': 458, 'height': 256, 'pieces': MANH, 'style_image_base64': STYLE,
        'color_palette': 'bronze gold, crimson red, dark brown', 'seed': 3, 'name': 'chon_nv_an'})
    print('an', t[:200], flush=True)
