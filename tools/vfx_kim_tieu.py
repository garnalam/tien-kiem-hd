"""Hiệu ứng chiêu 4 phi tiêu nữ Kim Tiêu Vũ (user chọn 22/12). gen_ai/ket_qua/hoa/kim_tieu/. Không tự vẽ: khung create_image_pro, chuyển động animate_image (vfx_hai_trieu.dong).
   PIXELLAB_KHOA=2 python tools/vfx_kim_tieu.py khung [ten,...] [seed,...]   |   dong ten:anh.png[:cuoi.png] ...
vet_cung: vệt vàng cong mảnh của một nhát múa; vet_tron: vệt vòng tròn khi chuyền tiêu qua đầu; vet_dai: nhát cuối thật dài; chop: lóe sáng chỗ trúng; vong: vòng sáng quanh tiêu xoay trên ngón tay."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vfx_hai_trieu as v; from concurrent.futures import ThreadPoolExecutor
ai = v.ai; v.K = K = 'gen_ai/ket_qua/hoa/kim_tieu/'; os.makedirs(K, exist_ok=True)
Y = (' Exquisite elegant pixel art game effect, refined and graceful, crisp pixels, strong contrast, transparent background, nothing else: no person, no weapon, no text. Everything inside the picture with empty margin, nothing cut off.')
T = {'vet_cung': (192, 128, 'One single thin elegant slash trail of golden light shaped like a smooth shallow crescent arc sweeping from left to right: a very fine brilliant white-gold edge line, '
                  'a soft amber glow along it, tapering to needle-thin points at both ends, a few tiny golden sparks drifting off the outer edge. Slender, graceful, like a stroke of calligraphy'),
     'vet_tron': (160, 160, 'One single thin elegant trail of golden light curving around in an almost complete circle, open at one side: a very fine brilliant white-gold edge line with a soft amber glow, '
                  'thick and bright at the head, tapering to a needle-thin fading tail, a few tiny golden sparks. Slender and graceful'),
     'vet_dai': (256, 128, 'One single very long thin slash trail of golden light sweeping in a long shallow arc across the whole picture from left to right: a razor-fine brilliant white-gold edge, '
                 'a soft amber glow, tapering to needle-thin points at both ends, a fine line of tiny golden sparks trailing under it. Slender, elegant, decisive'),
     'chop': (96, 96, 'A small sharp gleam of golden light where a fine blade touches: a bright white-gold four-pointed star glint with long thin rays, a tiny burst of amber sparks, crisp and sharp'),
     'vong': (96, 96, 'A small thin ring of golden light seen slightly from above, like the blur of something spinning very fast: a fine bright white-gold ellipse line with a soft amber glow and a few tiny sparks flung off its edge')}
v.DONG.update({
    'cung': (8, 'The thin golden slash trail is drawn very fast from its tail to its head along the arc, flashes bright white-gold, then slowly fades from the tail, leaving fine golden sparks that drift and vanish.'),
    'tron': (8, 'The thin golden trail is drawn fast around the circle from its tail to its head, flashes bright, then fades from the tail into tiny drifting golden sparks.'),
    'dai': (8, 'The long thin golden slash trail is drawn very fast across from left to right, flashes brilliant white-gold, then fades slowly, leaving a fine line of golden sparks that drift and vanish.'),
    'chop': (8, 'The golden star glint flashes open very fast, its long thin rays stretch out, then it shrinks and fades while tiny amber sparks scatter.'),
    'vong': (8, 'The thin ring of golden light spins very fast, flickering, sparks flung off its edge. Seamless loop.')})
v.DONG['cung2'] = v.DONG['cung']      # bản vệt cong thứ hai (vet_cung_1): nhát hất chéo
# chọn 22/12: chop_2, vet_cung_2 (cung), vet_cung_1 (cung2), vet_dai_2, vet_tron_1, vong_1


def mot(a):
    t, s = a; w, h, d = T[t]
    ref = [{'url': ai.tai_len('gen_ai/ket_qua/hoa/phac_tnu/vet_bay_0.png'), 'usage': 'same pixel art style and the same white-gold and amber colours as this golden trail; do not copy its shape'}]
    q = dict(description=d + Y, width=w, height=h, no_background=True, seed=s, reference_images=ref)
    r = ai.mcp('create_image_pro', q); m = re.search(r'job_id"?\W+([0-9a-f-]{36})', r)
    if not m: print(t, r[:300]); return
    ai.cho_xong(m.group(1), f'{K}p_{t}_{s}_' + '{}.png', 1); print(t, s, flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'khung':
        ts = sys.argv[2].split(',') if len(sys.argv) > 2 else list(T); bs = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else (1, 2)
        with ThreadPoolExecutor(10) as ex: list(ex.map(mot, [(t, s) for t in ts for s in bs]))
    else:
        with ThreadPoolExecutor(6) as ex: list(ex.map(lambda a: v.dong(*a.split(':')), sys.argv[2:]))
