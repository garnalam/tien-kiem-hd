# Phác lần 3 rìu nam (user 22/12: "chưa được lực, rất đại trà, khảo sát lại tất cả"). Khảo sát 30 chiêu đã duyệt: chiêu đạt đều có MỘT hình biểu tượng
# rất lớn, rực sáng, màu đậm (vòng lửa, cáo lửa, Ngân Hà, thuyền nước, Hầu Vương...). Bản 1-2 rìu nam toàn bụi đá nâu, không sáng. Lần này: biểu tượng
# Thổ rực sáng vàng hổ phách (đá nứt, ánh vàng nóng chảy bên trong). python gen_ai/ket_qua/tho/phac_rn/phac_rn3_gen.py <scratchpad> [tên ...]
import sys
exec(open('gen_ai/ket_qua/tho/phac_rn/phac_rn_gen.py', encoding='utf8').read().split("P = 'seen")[0])
cao = ai.tai_len('gen_ai/ket_qua/hoa/ho_ly6/a_411_0.png')
Y3 = (' Breathtaking epic pixel art game effect, huge and majestic, glowing intensely: ancient cracked stone and earth with blazing molten gold and amber light pouring out of every crack, '
      'bright golden rim light, floating glowing rock fragments and golden embers, very high contrast and saturated, dark outlines, transparent background, nothing else, no human character, everything inside the picture with empty margin, nothing cut off.')


def h3(t, w, h, d, seed=911): T[t] = dict(description=d + Y3, width=w, height=h, no_background=True, seed=seed, n=1, reference_images=[{'url': cao, 'usage': 'only the rendering style: bold glowing saturated pixel art, bright core light, dark outlines, fiery glowing edges; recolour to molten gold and amber earth, do not draw a fox'}])


h3('g_dung', 320, 224, 'A charging phalanx of four ancient terracotta warrior statues running to the right in formation, armoured clay soldiers with long spears and halberds levelled forward, their clay bodies cracked all over with blazing gold light inside, dust kicked up behind them')
h3('g_dung_vo', 288, 224, 'A row of terracotta warrior statues bursting apart into hundreds of glowing clay shards and golden sparks, flying outward to the right, explosive')
h3('g_su', 288, 256, 'A colossal ancient stone guardian lion (Chinese foo lion with curly mane and a ball under its paw) leaping and pouncing to the right with jaws wide open roaring, carved granite body cracked with blazing gold light, eyes glowing amber')
h3('g_son_than', 320, 320, 'The colossal upper body of an ancient mountain god giant made of granite boulders and earth, armour of carved stone plates, mossy shoulders, a beard of hanging roots, glowing gold eyes, raising an enormous stone battle axe high above its head with both hands, seen from the front')
h3('g_dinh', 256, 256, 'A gigantic ancient bronze ding tripod cauldron with two handles and three legs, covered in glowing golden runes and taotie patterns, cracks of blazing gold light, heavy and sacred')
h3('g_no_vang', 320, 192, 'A massive ground impact: a wide dome shockwave of blazing gold light and amber energy bursting out from the centre along the ground, broken earth slabs and rocks thrown up, golden runes spinning in the blast, overwhelming')
h3('g_ky_lan', 320, 256, 'A mighty earth qilin charging to the right in full gallop: dragon-like head with antlers, body covered in rugged stone scales, a flowing mane and tail of blazing molten gold flames, hooves striking sparks, eyes glowing')
h3('g_dia_mach', 320, 224, 'The ground broken into huge tilted slabs and plates heaving upward, towering geysers of blazing golden light erupting from the seams between them, rocks and dust flying up, earth-shattering')
h3('g_vet_vang', 320, 256, 'An enormous crescent-shaped axe slash trail of blazing molten gold and amber energy, thick and heavy, with fractured rock fragments and golden sparks flying from its edge, sweeping from upper left to lower right')

if __name__ == '__main__':
    ds = sys.argv[2:] or [k for k in T if k.startswith('g_')]
    print(ai.mcp('get_balance', {}).split('\n')[1])
    try: lam(S_ + '/rn3_x.png', ds)
    except Exception as e: print('xem loi', e)
    print(ai.mcp('get_balance', {}).split('\n')[1])
