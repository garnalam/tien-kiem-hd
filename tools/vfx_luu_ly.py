"""Hiệu ứng chiêu 1 phi tiêu nữ Lưu Ly Vũ (22/12). gen_ai/ket_qua/hoa/luu_ly/. Không tự vẽ: khung create_image_pro / edit_image, chuyển động animate_image (vfx_hai_trieu.dong).
   PIXELLAB_KHOA=2 python tools/vfx_luu_ly.py khung [ten,...] [seed,...]   |   dong ten:anh.png[:cuoi.png] ...
p_lieng: lưỡi thủy tinh hổ phách (cắt từ bảng phác), p_nong: cùng lưỡi ấy lúc còn là thủy tinh chảy trắng rực. hinh: nguội từ chảy thành thủy tinh, lap: ánh sáng chạy dọc mép,
vo: nứt rồi vỡ tung, no: cú vỡ lớn giữa bầy, cat: dải cát nung chảy trên đất, dam: vòng cát bật lên dưới gót."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vfx_hai_trieu as v; from concurrent.futures import ThreadPoolExecutor
ai = v.ai; v.K = K = 'gen_ai/ket_qua/hoa/luu_ly/'; os.makedirs(K, exist_ok=True)
Y = (' Exquisite highly detailed pixel art game effect sprite, colors of molten amber glass and burning desert sand: white-gold, honey gold, amber, orange, deep brown red outline, crisp pixels, '
     'high contrast, transparent background, nothing else: no person, no weapon, no text. The whole shape floats in the middle with wide empty margin around it, nothing cut off.')
T = {'cat': (256, 48, 'A long straight narrow strip of molten glowing sand lying on the ground from the far left edge to the far right edge, seen from a low side angle: white-gold liquid glass in the middle, orange edges, small golden flames and sparks of sand rising along it, slender.'),
     'dam': (224, 112, 'A low flat ring of golden sand bursting outwards along the ground from one stamped heel, seen from a low top-down angle as a wide flat ellipse: crisp crest of sand with bright white-gold edge, small grains flying up, empty centre.'),
     'no': (256, 256, 'A burst of shattering amber glass: many long sharp translucent golden amber glass shards flying outwards from the centre in all directions, a white-hot star flash in the centre, each shard with a white glint, fine glowing golden sand between them.'),
     'no_tan': (256, 256, 'Only a few tiny amber glass splinters and fine golden sand grains, spread far apart in a wide loose circle, almost gone, the centre completely empty.'),
     'vo_tan': (192, 192, 'Only a few tiny amber glass splinters and fine golden sand grains, spread far apart, almost gone, the centre completely empty.')}
v.DONG = {'hinh': (8, 'The white-hot liquid glass crescent cools down: the glow fades from white to honey amber, the surface hardens into clear faceted glass, last drops of molten glass fall off. The crescent stays exactly in place.'),
          'lap': (8, 'The glass crescent hangs perfectly still in the air while one bright white glint travels slowly along its sharp inner edge from the top tip to the bottom tip, tiny golden sand grains drift. Seamless loop.'),
          'vo': (10, 'Bright cracks run through the glass crescent, then it shatters: long sharp amber glass shards fly outwards fast in all directions, getting smaller, and vanish.'),
          'no': (8, 'The glass shards shoot outwards from the centre very fast in all directions, spinning and glinting, getting thinner and smaller, the flash in the centre disappears, until only tiny grains are left.'),
          'cat': (10, 'The molten sand strip lights up from the left end to the right end, small flames flare up, then it cools into dark amber glass, crumbles into sand and vanishes completely.'),
          'dam': (8, 'The ring of sand spreads outwards along the ground, getting wider and lower, then breaks into falling grains and vanishes completely.')}


def mot(a):
    t, s = a; w, h, d = T[t]; r = ai.mcp('create_image_pro', dict(description=d + Y, width=w, height=h, no_background=True, seed=s)); m = re.search(r'job_id"?\W+([0-9a-f-]{36})', r)
    if not m: print(t, r[:300]); return
    ai.cho_xong(m.group(1), f'{K}p_{t}_{s}_' + '{}.png', 1); print(t, s, flush=True)


def nong():      # lưỡi thủy tinh lúc còn chảy
    r = ai.mcp('edit_image', dict(image_urls=[ai.tai_len(K + 'p_lieng.png')], description='Same crescent, same size and place, but now it is still liquid: white-hot molten glass glowing almost pure white with a golden orange rim, soft drips of molten glass hanging from its lower edge, no facets.', seed=3))
    m = re.search(r'job_id"?\W+([0-9a-f-]{36})', r); print(r[:200]) if not m else ai.cho_xong(m.group(1), K + 'p_nong_{}.png', 1)


if __name__ == '__main__':
    if sys.argv[1] == 'khung':
        ts = sys.argv[2].split(',') if len(sys.argv) > 2 else list(T); bs = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else (1, 2)
        with ThreadPoolExecutor(14) as ex: list(ex.map(mot, [(t, s) for t in ts for s in bs]))
    elif sys.argv[1] == 'nong': nong()
    else:
        with ThreadPoolExecutor(10) as ex: list(ex.map(lambda a: v.dong(*a.split(':')), sys.argv[2:]))
