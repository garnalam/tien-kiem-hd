"""Gió cho chiêu 2 quạt nam, bản làm lại 19/12 (user chê sóng biển). gen_ai/ket_qua/thuy/gio_quat/. Không tự vẽ: create_image_pixen + animate_image.
Nhiều sợi gió nhỏ bay liên tục theo đường quái bị kéo, thay cho một hình lớn đứng yên.
   python tools/vfx_gio_quat.py khung [ten,...] [seed,...]   |   dong ten:anh[:cuoi] ..."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vfx_hai_trieu as v
v.K = 'gen_ai/ket_qua/thuy/gio_quat/'; os.makedirs(v.K, exist_ok=True)
v.Y = ' Beautiful clean pixel art game effect sprite of moving AIR only, transparent background, nothing else. No water, no waves, no foam, no object, no character, no ground.'
_T = ' It moves to the right: the tail at the left is hair-thin, the front at the right is a little brighter.'
v.KHUNG = {
    'soi': (128, 48, 'One elegant streak of wind: two or three very thin long smooth parallel lines, soft white and pale silver blue, gently curved, one of them making a small open loop.' + _T),
    'vut': (128, 32, 'Fast straight gust streaks: a few very thin sharp horizontal speed lines of different lengths, white and pale silver blue.' + _T),
    'suong': (112, 64, 'A soft wisp of pale silver white mist blown by wind, round soft front and a long thin tapering smoky tail, semi-transparent, cool pale blue shading.' + _T),
    'quat': (176, 144, 'A large ghostly open folding hand fan made only of thin glowing pale silver blue light lines and a faint transparent leaf, seen flat from the front as a half circle opening to the right, its pivot point at the left center, thin ribs radiating to the right, fine wind line patterns on the leaf, elegant.'),
    'cum': (96, 96, 'A round soft burst of wind seen from the side: thin white and pale silver blue curved lines bursting outward from the center with a soft puff of mist.'),
    'mu': (144, 64, 'A long horizontal band of thin drifting fog pushed by wind, feathery ragged soft edges like brushed cotton, several thin wispy layers, silver white with cool pale blue shading, semi-transparent, both ends fade to nothing, no round ball, no head.'),
    'phong': (176, 128, 'A wide cone-shaped burst of wind blowing to the right from one point at the left center: many long thin smooth curved lines of different lengths in white and pale silver blue fanning out, a few of them ending in small open loops, light and airy with a lot of empty space.'),
    'phong_mu': (176, 128, 'A wide cone-shaped burst of thin fog blowing to the right from one point at the left center: feathery soft layered wisps of silver white and pale blue mist fanning out with ragged soft tips, semi-transparent, light and airy.'),
}
v.DONG = {'soi': (8, 'The thin wind lines flow quickly to the right, the small loop rolls forward along the line, smooth, seamless loop.'), 'vut': (8, 'The thin lines shoot to the right, flickering in length, seamless loop.'),
          'suong': (8, 'The wisp of mist rolls softly to the right, its smoky tail waving, seamless loop.'), 'quat': (8, 'The ghostly light fan shimmers, the fine wind lines on its leaf stream outward to the right, it keeps the same shape and size, seamless loop.'),
          'cum': (8, 'The burst of wind expands outward, the lines get thinner and the mist fades away completely.')}
v.DONG.update({'mu': (8, 'The band of fog streams softly to the right, its feathery edges waving, seamless loop.'), 'phong': (12, 'The wind lines shoot outward to the right, streaming along themselves, the small loops roll forward, then all lines get thinner and shorter from the left and fade away completely.'),
               'phong_mu': (12, 'The fog streams outward to the right, rolling softly, then thins out from the left and fades away completely.')})
v.KHUNG['quatL'] = (232, 248, 'A very large open folding hand fan made of wind and light, seen flat from the front, a half circle opening to the right with its pivot point at the left center. The leaf is filled with soft semi-transparent pale silver blue, painted with thin white swirling wind lines, thin glowing white ribs radiate to the right, the outer curved edge is brighter and dissolves into small wind strands, elegant and ghostly.')
for _k in '124': v.DONG['soi' + _k] = v.DONG['soi']
v.DONG['quat2'] = v.DONG['quat']; v.DONG['phong'] = v.DONG['phong_mu'] = (12, 'The wind lines shoot outward to the right, streaming along themselves, then all lines get thinner and shorter from the left and fade away completely.')
v.DONG['quatL'] = (8, 'The ghostly fan keeps exactly the same shape, size and place; only the thin white wind strands at its curved edge and the swirling lines on its leaf flow and wave to the right, seamless loop.')
if __name__ == '__main__':
    from concurrent.futures import ThreadPoolExecutor
    if sys.argv[1] == 'khung':
        ts = sys.argv[2].split(',') if len(sys.argv) > 2 else list(v.KHUNG); bs = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else [11, 12, 13, 14]
        with ThreadPoolExecutor(12) as ex: list(ex.map(lambda a: v.khung(*a), [(t, s) for t in ts for s in bs]))
    else:
        with ThreadPoolExecutor(7) as ex: list(ex.map(lambda a: v.dong(*a.split(':')), sys.argv[2:]))
