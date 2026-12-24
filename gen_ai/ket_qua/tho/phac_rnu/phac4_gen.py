# Phác lần 4 rìu nữ (23/12): user giữ Vá Trời + Khai Thiên, 3 chiêu kia "nghe không hợp trận đấu, thành đánh chưởng chứ không phải đấu võ". Lối riêng: VẬT + RÌU (cô thắng hội vật 3 năm). 208x140 = 6 lượt/cảnh.
# PIXELLAB_KHOA=2 python gen_ai/ket_qua/tho/phac_rnu/phac4_gen.py [tên[:seed] ...]
s = open('gen_ai/ket_qua/tho/phac_rnu/phac1_gen.py', encoding='utf8').read().replace('width=256, height=172', 'width=208, height=140').split("if __name__")
exec(s[0])
DT = 'her opponent, one chibi male swordsman of the same size in dark blue robes with a long steel sword'
C = ('Pixel art game screenshot of a close-combat martial arts duel in a 2.5D wuxia action RPG, three-quarter top-down view, chibi fighters about 44 pixels tall in the centre, bodies in contact, real martial arts technique, strong dynamic poses with weight and momentum. {} '
     'Exactly two fighters. Weapon trails are big, bold and elegant. Night, dark surroundings so the fighters and trails stand out. Serious, powerful, crisp clean pixels, no magic balls, no dust, no rubble, no text, no letters, no interface, no border.')
T.clear(); T.update({
    'sung': NG + ' lunges to the right in a low powerful wrestling shoulder charge, seen from the side, axe sweeping upward in front of her; a BIG majestic translucent golden water buffalo made of flowing light brush strokes charges in exactly the same pose wrapped around her body, its head lowered in front of her shoulder, and its two HUGE long curved horns are the bright upward trails of her axe; the horns toss ' + DT + ' high up into the air above them, his sword flying away.',
    'tan': NG + ' stands in a very low wide horse stance, unmovable, blocking a heavy sword blow with the shaft of her axe held across in both hands; at the point where the sword hits the axe a big star-shaped golden clash flash and one thin ringing ripple burst out, bright gold inlay lines light up on her axe and bracers; the blow of ' + DT + ' bounces back, his arms and sword are flung up, his chest is open.',
    'soi': 'A round festival WRESTLING RING: a circle of tall red silk banners and glowing red lanterns surrounds the two fighters, dark silhouettes of a cheering crowd behind the banners, woven golden straw mat floor; in the middle ' + NG + ' has hooked the neck of ' + DT + ' with the beard of her axe and throws him over her hip in a spectacular wrestling throw, he is upside down in the air, his sword flies away, a sweeping golden arc follows the throw.',
})
exec('if __name__' + s[1])
