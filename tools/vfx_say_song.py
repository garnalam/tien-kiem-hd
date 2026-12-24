"""Hiệu ứng chiêu 3 quạt nam Say Sóng (19/12). gen_ai/ket_qua/thuy/say_song/. Không tự vẽ: create_image_pixen + animate_image. Cùng chất gió trắng bạc với chiêu 2 (user thích gió sợi mảnh, ghét sóng biển).
   python tools/vfx_say_song.py khung [ten,...] [seed,...]   |   dong ten:anh[:cuoi] ..."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vfx_hai_trieu as v
v.K = 'gen_ai/ket_qua/thuy/say_song/'; os.makedirs(v.K, exist_ok=True)
v.Y = ' Beautiful clean pixel art game effect sprite, white and pale silver blue, transparent background, nothing else. No sea, no waves, no foam crest, no object, no character, no weapon, no ground.'
v.KHUNG = {
    'vat': (176, 144, 'A crisp crescent slash of wind seen from the side, bulging to the right like a closing bracket, made of many thin parallel curved lines of different lengths, thick and bright in the middle and hair-thin at both tips, a few tiny curls breaking off its outer edge.'),
    'vatD': (176, 112, 'A wide crescent slash of wind bulging downward like a smile, made of many thin parallel curved lines of different lengths, thick and bright in the middle and hair-thin at both tips, a few tiny curls breaking off its lower outer edge.'),
    'da': (144, 176, 'A tall crescent slash of wind rising upward like a letter J turned into an upward kick, curving from the lower left up along the right side to the top, made of many thin parallel curved lines, bright in the middle, hair-thin at the tips.'),
    'no': (128, 128, 'A small sharp hit spark: a bright white star burst in the center with short thin pale blue rays of different lengths shooting outward in all directions and a few tiny round air puffs at their tips.'),
}
_M = ' Only separate thin hair lines with empty space between them, NOT a solid shape, NOT a moon, NOT a crescent moon, NOT a circle.'      # bản đầu ra trăng khuyết, trùng trượng nữ
v.KHUNG['vat2'] = (160, 128, 'Comic swipe lines of a quick open-hand slap going to the right: seven long thin curved speed lines side by side, all bending the same way like brush bristles, starting hair-thin at the left, thicker and bright white at the right end, the ends of different lengths, two of them finishing in a small open curl.' + _M)
v.KHUNG['vatD2'] = (176, 96, 'Comic swipe lines of a quick wide slap from left to right passing in front of the viewer: seven long thin curved speed lines stacked closely, all sagging gently in the middle like a hanging rope, hair-thin at the left, thicker and bright white toward the right, ends of different lengths, two of them finishing in a small open curl.' + _M)
v.KHUNG['da2'] = (112, 160, 'Comic swipe lines of a fast upward kick: six long thin curved speed lines side by side rising from the lower left, bending up to the top right, hair-thin at the bottom, thicker and bright white at the top, ends of different lengths, two of them finishing in a small open curl.' + _M)
v.KHUNG['no2'] = (112, 112, 'A soft comic impact puff of air: a small bright white four-pointed flash in the center, around it an open ring of eight short thick tapered white strokes pointing outward, and three tiny curled air puffs.')
v.DONG = {'vat': (8, 'The crescent of wind sweeps quickly to the right and gets thinner, its lines break into small curls and fade away completely.'), 'vatD': (8, 'The crescent of wind sweeps quickly downward and gets thinner, its lines break into small curls and fade away completely.'),
          'da': (8, 'The crescent of wind shoots upward and gets thinner, its lines break into small curls and fade away completely.'), 'no': (8, 'The star burst flashes, the rays shoot outward and get thinner, the center empties and everything fades away completely.')}
v.DONG.update({'vat2': v.DONG['vat'], 'vatD2': v.DONG['vatD'], 'da2': v.DONG['da'], 'no2': v.DONG['no']})
if __name__ == '__main__':
    from concurrent.futures import ThreadPoolExecutor
    if sys.argv[1] == 'khung':
        ts = sys.argv[2].split(',') if len(sys.argv) > 2 else list(v.KHUNG); bs = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else [11, 12, 13, 14]
        with ThreadPoolExecutor(12) as ex: list(ex.map(lambda a: v.khung(*a), [(t, s) for t in ts for s in bs]))
    else:
        with ThreadPoolExecutor(7) as ex: list(ex.map(lambda a: v.dong(*a.split(':')), sys.argv[2:]))
