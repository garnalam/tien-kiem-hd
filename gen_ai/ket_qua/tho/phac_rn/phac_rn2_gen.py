# Phác lần 2 rìu nam Nghiêm Thạch (user 22/12: "chiêu nào cũng chán, không có cảm xúc"): nặng, dữ, hoành tráng, bi tráng.
# python gen_ai/ket_qua/tho/phac_rn/phac_rn2_gen.py <scratchpad> [tên ...]
import sys
exec(open('gen_ai/ket_qua/tho/phac_rn/phac_rn_gen.py', encoding='utf8').read().split("P = 'seen")[0])
P = 'seen from the side facing right, '
ng('f_keo', P + 'charging forward at full run, leaning low, dragging the huge axe behind him with its blade scraping along the ground, cloak streaming back, furious eyes')
ng('f_hat', P + 'powerful rising uppercut swing just finished, the axe swung from the ground up high above in front, body stretched upward, one foot lifted, cloak whipping')
ng('f_xoay', P + 'mid full-body spin with the axe held at the very end of the haft at arm length, blade horizontal and far out, body turned, hair and cloak flung outward, wild fury')
ng('f_gam', 'facing the viewer, roaring with his head thrown back and mouth wide open, one arm raising the huge axe high to the sky, the other fist clenched, veins and tears of rage, cloak torn by wind')
ng('f_vac', 'facing the viewer, heaving the axe up over his head with both hands as if lifting a mountain, legs bent deep, straining with all his strength, teeth clenched')
ng('f_dong', P + 'slamming the butt end of the axe haft straight down into the ground, axe head pointing up, both hands on the haft, head bowed, eyes closed, solemn')
hu('binh', 128, 160, 'A translucent ghost of an ancient frontier soldier made of pale golden light and drifting dust, wearing old lamellar armour and a tattered cloak, raising a big battle axe high to strike, seen from the side facing right, solemn and heroic, glowing edges, see-through')
hu('cong', 224, 224, 'A colossal ancient fortress city gate: a stone archway with a gate tower roof, two enormous heavy wooden doors bound with bronze studs and iron bands, closed shut, dusty, weathered, imposing')
hu('cong_vo', 256, 224, 'A colossal ancient fortress gate exploding apart: huge splintered wooden planks, bronze studs, iron bands and stone blocks blasting outward toward the right in all directions with dust and sparks, violent and dramatic')
hu('cu_phu', 256, 256, 'A colossal spectral double-bladed battle axe head made of cracked sandstone rock with molten gold light glowing through the cracks, a ring of golden dust and floating pebbles around it, ancient, heavy and awe-inspiring')
hu('lo', 288, 192, 'A thundering landslide: a cascade of huge tumbling boulders, rocks and earth rolling down and to the right in a wave, thick ochre dust clouds, small stones flying, unstoppable')
hu('tang', 160, 160, 'One enormous rough sandstone boulder, round and massive, with cracks and moss, heavy')
hu('manh', 256, 160, 'A huge boulder shattered by a blow, a cone of sharp rock shards and stones blasting outward to the right at high speed with dust trails and sparks, explosive')
hu('song_dan', 288, 128, 'Flowing golden sound waves of music travelling across the air from the left: soft curved ripples of light with small glowing musical notes and plucked-string shimmer, warm and moving, see-through')
hu('tia_set', 224, 96, 'A long trail of bright orange-white sparks and glowing scraped grooves along the ground, like a heavy steel blade dragged on stone at high speed, sparks flying up and back toward the left')
hu('nung', 160, 160, 'A burst of red-hot rage: orange-red heat shimmer and glowing embers rising from an axe-shaped glow, molten edges, intense')

if __name__ == '__main__':
    ds = sys.argv[2:] or [k for k in list(D) + list(T) if k[:2] in ('f_',) or k in ('binh', 'cong', 'cong_vo', 'cu_phu', 'lo', 'tang', 'manh', 'song_dan', 'tia_set', 'nung')]
    print(ai.mcp('get_balance', {}).split('\n')[1])
    try: lam(S_ + '/rn2_x.png', ds)
    except Exception as e: print('xem loi', e)
    print(ai.mcp('get_balance', {}).split('\n')[1])
