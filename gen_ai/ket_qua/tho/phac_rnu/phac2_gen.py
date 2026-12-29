# Phác lần 2 rìu nữ (23/12): user chỉ muốn trâu vàng ở MỘT chiêu, 4 chiêu kia mỗi chiêu một hình tượng riêng. 208x140 = 6 lượt/cảnh.
# PIXELLAB_KHOA=2 python gen_ai/ket_qua/tho/phac_rnu/phac2_gen.py [tên[:seed] ...]
s = open('gen_ai/ket_qua/tho/phac_rnu/phac1_gen.py', encoding='utf8').read().replace('width=256, height=172', 'width=208, height=140').split("if __name__")
exec(s[0])
C = ('Pixel art game screenshot of a spectacular skill in a 2.5D wuxia action RPG, three-quarter top-down view, small chibi people about 36 pixels tall. {} '
     'The main effect is COLOSSAL, many times taller than the people, richly detailed, and dominates the picture. The axe woman is clearly visible, in a dynamic martial arts pose. No animals. '
     'Dark night surroundings so the light stands out. Serious, majestic, elegant, crisp clean pixels, no dust clouds, no rubble, no mud, no text, no letters, no interface, no border.')
T.clear(); T.update({
    'tinh': NG + ' finishes a fast wide sweeping axe strike; along the whole path of the blade a COLOSSAL crescent-shaped wave of brilliant golden citrine crystals hangs in the air, sharp faceted translucent gems glowing honey yellow and white-gold; four small dark purple imps are half covered with clusters of the same crystals growing on their bodies, one of them bursting into glittering shards.',
    'kham': NG + ' stands in the centre with the axe planted beside her, awakening; shining gold inlay patterns, elegant ancient cloud and angular scroll lines like gold inlaid in dark bronze, flow from her axe over her armour and arms and spread behind her into a COLOSSAL round halo of floating engraved bronze armour plates filled with glowing gold lines; small dark purple imps strike from both sides and their blades spark off the lines.',
    'cong': 'TWO COLOSSAL ancient Chinese-style fortress gate doors of deep red lacquer and dark bronze, covered with rows of round golden studs and big bronze ring handles, slam shut from left and right with a vertical blazing line of white-gold light between them, trapping five small dark purple imps in front of them; ' + NG + ' charges in front of the doors swinging her axe at the trapped imps.',
    'gat': 'The whole battlefield has turned into curved TERRACED RICE FIELDS of ripe glowing golden rice on many levels under a deep blue starry night, water between the terraces mirrors the stars; ' + NG + ' in the centre sweeps her axe in a full wide circle and one COLOSSAL ring-shaped wave of golden light runs outward through the rice, thousands of glowing golden grains fly up like fireflies, small dark purple imps are cut down by the wave.',
})
exec('if __name__' + s[1])
