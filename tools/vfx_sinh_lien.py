"""Hiệu ứng chiêu 3 quạt nữ Bộ Bộ Sinh Liên (20/12). gen_ai/ket_qua/thuy/sinh_lien/. user: "hoa sen to đẹp hơn chút, hiệu ứng cũng to đẹp hơn chút".
   python tools/vfx_sinh_lien.py khung [ten,...] [seed,...]   |   dong ten:anh.png[:cuoi.png] ...
   buoc = sen đỡ bước chân, no = sen nở trên người địch, canh = vòng cánh sen theo nhát quạt, luong = luồng cánh sen lúc phẩy, mua = cánh sen rơi; coc/ = con cóc trúng đòn (từ đúng hình gốc trong quai.png)"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vfx_hai_trieu as v; from concurrent.futures import ThreadPoolExecutor
ai = v.ai; v.K = K = 'gen_ai/ket_qua/thuy/sinh_lien/'; os.makedirs(K, exist_ok=True)
Y = ' Exquisite highly detailed pixel art game effect sprite, high contrast, rich light, transparent background, nothing else: no character, no object, whole shape inside the picture with empty margin.'
L = 'luminous azure water, crisp white-cyan edges, deep blue shading between the petals, petal tips blushing soft pink'
T = {'buoc': (168, 112, 4, f'One magnificent wide open lotus flower resting flat, seen from the side slightly above, like a sacred lotus throne: four rich layers of long elegant pointed petals made of {L}, glowing golden-white heart, a few droplets.'),
     'no': (168, 168, 4, f'One enormous sacred lotus in full bloom bursting with light, seen from the front slightly above: five rich layers of long graceful pointed petals made of {L}, blinding white heart sending out thin rays, loose petals and sparkles flying off the rim.'),
     'canh': (232, 120, 1, f'A grand sweeping ring of flying lotus petals seen at a low angle: a wide flat ellipse made of one thick flowing ribbon of water carrying dozens of lotus petals of different sizes made of {L}, thicker and brighter at the front, empty in the middle. The whole shape is small enough to float in the middle 70% of the picture with wide empty space on the left, right, top and bottom; it never touches the picture border.'),
     'luong': (232, 128, 1, f'A majestic stream of lotus petals rushing to the left: dozens of lotus petals of different sizes made of {L}, riding on several fine parallel silky water ribbons that flow in one elegant wave, dense and bright at the left end, thinning out to the right. The whole shape is small enough to float in the middle 70% of the picture with wide empty space on the left, right, top and bottom; it never touches the picture border.'),
     'mua': (168, 168, 4, f'About twenty five loose lotus petals made of {L}, different sizes and angles, scattered loosely over the whole picture, drifting down, tiny sparkles between them.')}
v.DONG = {'buoc': (12, 'The lotus gently folds its petals inward layer by layer until it is a small closed bud, then the bud sinks down, dissolves into droplets and vanishes completely.'),
          'buoc_lap': (8, 'The lotus keeps exactly the same shape, size and place; only soft light pulses along the petals and droplets glitter, seamless loop.'),
          'no': (14, 'The huge lotus opens even wider in a burst of white light, light rays flare, then its petals come loose one after another, float outward, turn into sparkles and vanish completely.'),
          'no_truoc': (10, 'The lotus folds its petals inward layer by layer until only a tiny glowing closed bud is left in the center.'),
          'canh': (12, 'The ring of petals rotates quickly around its center and spreads outward, then the petals scatter, fade and vanish completely.'),
          'luong': (12, 'The petals and ribbons rush quickly to the left in a flowing wave, seamless loop, same place and size.'),
          'mua': (12, 'All petals drift slowly downward, swaying and turning, getting smaller, then fade away completely.'),
          'coc_guc': (12, 'The toad is struck: it stiffens and stands frozen in pain with eyes squeezed shut, then its front legs buckle, its body sinks down, and it ends lying completely flat on its belly on the ground, unconscious with closed eyes. It stays at the same place and never leaves the ground.'),
          'coc_loa': (8, 'The toad is dazzled by a blinding light: it turns its head away and down, squeezes its eyes shut, raises one front leg to cover its eyes and shrinks back, then stays in that shielding pose. No light drawn, no marks, it stays at the same place.'),
          'coc_ngu': (12, 'The toad slowly becomes drowsy: its eyelids droop, its head sways gently and sinks lower and lower, then it lies down with its chin on the ground, fast asleep with closed eyes. No marks, no letters, it stays at the same place.'),
          'coc_xoay': (8, 'The toad is struck from behind: its body lurches, it turns its head back in alarm, loses its balance and falls forward onto its chin. No marks drawn, feet stay on the ground at the same place.'),
          'coc_khung': (8, 'The toad flinches from a blow: its head jerks back, eyes squeezed shut, whole body tense and trembling, feet stay on the ground at the same place.')}


def mot(a):
    t, s = a; w, h, n, d = T[t]; r = ai.mcp('create_image_pro', dict(description=d + Y, width=w, height=h, no_background=True, seed=s)); m = re.search(r'job_id"?\W+([0-9a-f-]{36})', r)
    if not m: print(t, r[:300]); return
    ai.cho_xong(m.group(1), f'{K}p_{t}_{s}_' + '{}.png', n); print(t, s, flush=True)


def coc_goc():
    from PIL import Image
    q = Image.open('chien_dau/quai.png').convert('RGBA'); q.crop((0, 144, 96, 216)).save(K + 'coc0.png'); q.crop((288, 144, 384, 216)).save(K + 'coc3.png')


if __name__ == '__main__':
    if sys.argv[1] == 'khung':
        ts = sys.argv[2].split(',') if len(sys.argv) > 2 else list(T); bs = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else None
        with ThreadPoolExecutor(8) as ex: list(ex.map(mot, [(t, s) for t in ts for s in (bs or ((1, 2, 3) if T[t][2] == 1 else (1, 2)))]))
    else:
        coc_goc()
        with ThreadPoolExecutor(6) as ex: list(ex.map(lambda a: v.dong(*a.split(':')), sys.argv[2:]))
