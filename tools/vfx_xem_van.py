"""Hiệu ứng chiêu 1 rìu nam Xem Vân (bảng phác lần 6, user "Làm 1 trước đi" 22/12). gen_ai/ket_qua/tho/xem_van/. Không tự vẽ: khung create_image_pro, chuyển động animate_image (vfx_hai_trieu.dong).
   PIXELLAB_KHOA=2 python tools/vfx_xem_van.py khung [ten,...] [seed,...]   |   dong ten:anh.png[:cuoi.png] ...
van: đường vân đá sáng mảnh (hiện dần trên thân quái, rồi chớp lên lúc tách); tach: vệt sáng mảnh lóe dọc chỗ tách; bui: bụi cát + đá vụn bung lên lúc rìu chạm đất."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vfx_hai_trieu as v; from concurrent.futures import ThreadPoolExecutor
ai = v.ai; v.K = K = 'gen_ai/ket_qua/tho/xem_van/'; os.makedirs(K, exist_ok=True)
Y = (' Exquisite highly detailed pixel art game effect, elegant and serious, colors of sunlit stone: white gold, pale gold, warm cream, soft amber, thin warm brown outline only where needed, crisp pixels, '
     'transparent background, nothing else: no person, no monster, no weapon, no text. Everything inside the picture with empty margin, nothing cut off.')
Y2 = (' Exquisite highly detailed pixel art game effect, colors of dry earth: sand, ochre, warm beige, light tan dust, a few small grey brown stone chips, crisp pixels, soft shading, '
      'transparent background, nothing else: no person, no weapon, no text. Everything inside the picture with empty margin, nothing cut off.')
T = {'van': (64, 128, 'A single thin jagged crack line of glowing light running from the top to the bottom, like the natural grain vein inside a split stone: a hair thin bright white-gold core line with a soft warm golden glow around it, '
                      'two or three tiny branching hairlines, slightly zigzag, vertical, very slender'),
     'tach': (96, 160, 'A tall razor thin vertical sliver of blinding white-gold light, like light shining out through a fresh clean crack: a very thin bright core line, a soft narrow golden glow, a few tiny sparkling fragments of light beside it'),
     'bui': (192, 112, 'A low wide burst of sand dust and small stone chips kicked up from dry ground by a heavy axe strike, seen from a low three-quarter angle: soft billowing sand-colored dust clouds spreading low to both sides, '
                       'a few small rock chips flying up, the dust thin and airy at the edges')}
v.DONG.update({
    'van_sang': (8, 'The thin crack line of light glows and shimmers: brightness travels slowly along the line from top to bottom, tiny sparkles twinkle along it. The line itself does not move or change shape. Seamless loop.'),
    'tach': (8, 'The thin sliver of light flashes: it brightens sharply and becomes a little wider for a moment, then quickly thins out and breaks into tiny sparkles of light that drift apart and fade away.'),
    'bui': (8, 'The dust bursts outward low along the ground: the sand clouds billow out wider to both sides and rise a little, the stone chips fly out and fall, then the dust thins out and slowly fades away.')})


def mot(a):
    t, s = a; w, h, d = T[t]; q = dict(description=d + (Y2 if t == 'bui' else Y), width=w, height=h, no_background=True, seed=s,
                                       reference_images=[{'url': ai.tai_len('gen_ai/ket_qua/tho/phac_rn/l_van1_0.png'), 'usage': 'only the warm pixel art rendering style and palette; do not draw any character or scene'}])
    r = ai.mcp('create_image_pro', q); m = re.search(r'job_id"?\W+([0-9a-f-]{36})', r)
    if not m: print(t, r[:300]); return
    ai.cho_xong(m.group(1), f'{K}p_{t}_{s}_' + '{}.png', 1); print(t, s, flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'khung':
        ts = sys.argv[2].split(',') if len(sys.argv) > 2 else list(T); bs = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else (1, 2)
        with ThreadPoolExecutor(14) as ex: list(ex.map(mot, [(t, s) for t in ts for s in bs]))
    else:
        with ThreadPoolExecutor(10) as ex: list(ex.map(lambda a: v.dong(*a.split(':')), sys.argv[2:]))
