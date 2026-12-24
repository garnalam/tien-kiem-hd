"""Hiệu ứng chiêu 5 đao nam Thiết Kỵ Lửa (20/12): vệt chém lưỡi liềm, sóng lửa giậm vó; ngựa tan thành lửa (tools/ngua_lua.py đã có hình ngựa). gen_ai/ket_qua/hoa/thiet_ky/
   python tools/vfx_thiet_ky.py khung ten:seed,...   |   dong ten:anh.png ..."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ngua_lua as n; from concurrent.futures import ThreadPoolExecutor
from PIL import Image
ai = n.ai; K = 'gen_ai/ket_qua/hoa/thiet_ky/'; os.makedirs(K, exist_ok=True)
Y = ' Exquisite clean pixel art game effect, crisp pixels, cream white core, golden yellow, bright orange, thin vermilion red edges, calligraphic like a traditional East Asian painting of flames. Transparent background, nothing else in the picture: no character, no weapon, no ground. Completely inside the picture with empty margin on all sides.'
T = {'quet': (300, 168, 'One huge elegant crescent slash of fire seen at a low angle, lying almost flat like a wide half ellipse open to the top, thick and bright in the middle, tapering to very thin sharp points at both ends, small flame tongues and sparks peeling off its outer edge.'),
     'bo': (200, 224, 'One huge elegant vertical crescent slash of fire, like a tall half moon curving to the right, thick and bright in the middle, tapering to very thin sharp points at the top left and the bottom left, small flame tongues and sparks peeling off its outer right edge.'),
     'song': (344, 176, 'A shock wave of fire on the ground seen at a low angle: one wide flat elliptical ring of rolling flame waves, the crests of the waves curl outward all around like ocean waves made of fire, the inside of the ring is empty, small sparks above.')}
DONG = {'quet': (10, 'the crescent slash of fire keeps its place, its flame tongues whip outward, then it becomes thinner and thinner, breaks into short curved wisps and sparks and vanishes; empty picture at the end'),
        'bo': (10, 'the crescent slash of fire keeps its place, its flame tongues whip outward, then it becomes thinner and thinner, breaks into short curved wisps and sparks and vanishes; empty picture at the end'),
        'song': (8, 'the ring of fire waves rolls outward a little, the curling crests break and sink down, the ring becomes low and thin, breaks into small flames and sparks and vanishes; empty picture at the end')}


def khung(v):
    t, s = v; w, h, d = T[t]; j = n.viec('create_image_pro', dict(description=d + Y, width=w, height=h, no_background=True, seed=s)); ai.cho_xong(j, f'{K}p_{t}_{s}_' + '{}.png', 1); print(t, s, flush=True)


def dong(v):      # ảnh to quá 256 thì thu lại trước
    t, f = v; a = Image.open(K + f).convert('RGBA'); r = min(1, 256 / a.width, 208 / a.height); a = a.resize((round(a.width * r) // 4 * 4, round(a.height * r) // 4 * 4), 0); os.makedirs(K + t, exist_ok=True); a.save(f'{K}{t}/_vao.png'); k, m = DONG[t]
    j = n.viec('animate_image', dict(first_frame_url=ai.tai_len(f'{K}{t}/_vao.png'), action=m, frame_count=k, no_background=True, seed=3)); ai.cho_xong(j, f'{K}{t}/' + '{:02d}.png', k + 1); os.remove(f'{K}{t}/_vao.png'); print(t, a.size, flush=True)


def ngua(v):      # ngựa không người tan thành lửa: tu_ (đang phi, chiếu ngược lại thành ngựa tụ từ dòng lửa), tan_ (đứng yên, tan đi)
    loai, h, s = v; d = f'{K}{loai}_{h}_{s}'; os.makedirs(d, exist_ok=True); n.o('khongP' if loai == 'tu' else 'khong', h).save(d + '/_vao.png')
    m = {'tu': 'the galloping fire horse dissolves backward into a long streaming ribbon of flames: first the tail and hind legs, then the body, then the head turn into flowing fire that gets thinner and breaks into sparks; empty picture at the end',
         'tan': 'the fire horse calmly dissolves from its hooves upward into soft rising flames, golden ribbons of fire and glowing embers drift up and vanish; empty picture at the end'}[loai]
    j = n.viec('animate_image', dict(first_frame_url=ai.tai_len(d + '/_vao.png'), action=m, frame_count=8, no_background=True, seed=s)); ai.cho_xong(j, d + '/{:02d}.png', 9); os.remove(d + '/_vao.png'); print(d, flush=True)


if __name__ == '__main__':
    fn = {'khung': khung, 'dong': dong, 'ngua': ngua}[sys.argv[1]]
    if fn is ngua: L = [(l, h, s) for l in ('tu', 'tan') for h in ('east', 'south', 'north') for s in (1, 2)]
    else: L = [(x.split(':')[0], int(x.split(':')[1]) if fn is khung else x.split(':')[1]) for x in sys.argv[2].split(',')]
    with ThreadPoolExecutor(6) as ex: list(ex.map(fn, L))
