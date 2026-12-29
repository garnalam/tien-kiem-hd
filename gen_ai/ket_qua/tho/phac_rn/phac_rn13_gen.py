# Phác chiêu 4 rìu nam (23/12). Chiêu 1 đè (trọng lực), 2 múa bốn nhát, 3 treo rồi đập vào nhau -> chiêu 4 phải là cơ chế khác hẳn. Khuôn 4 phần: thế rìu tạo hiệu ứng + một hình lớn + một kiểu khống chế + cú kết.
# python gen_ai/ket_qua/tho/phac_rn/phac_rn13_gen.py <scratchpad> [tên ...]
import sys
exec(open('gen_ai/ket_qua/tho/phac_rn/phac_rn12_gen.py', encoding='utf8').read().split("# A. Chuông Báo Giặc")[0]); T.clear()
# A. Trống Đồng: mặt trống đồng Đông Sơn khổng lồ trồi lên dưới chân cả bầy, chuôi rìu là dùi trống, mỗi nhịp hất cả bầy nảy lên
ca('r_trong1', 'A colossal ancient Dong Son bronze drum of shining gold, as wide as a courtyard, low and round with a flared rim, has risen out of the floor; its flat round top is engraved with a many-pointed star in the centre and rings of flying birds; four purple imps stand on the drum top off balance, and HE lands on the edge of the drum top with his axe raised.', 1901)
ca('r_trong2', 'HE strikes the flat top of the colossal golden Dong Son bronze drum with the pommel of his axe like a drumstick; the engraved star in the centre blazes white-gold and thick rings of golden sound rise from the drum skin, and four purple imps are bounced high into the air at once by the beat.', 1902)
ca('r_trong3', 'HE comes down with a full two-handed axe blow on the star in the middle of the colossal golden Dong Son bronze drum; a towering crown of golden light and dozens of engraved long-beaked birds made of gold light burst up from the drum top, four purple imps flung in the air in the light.', 1903)
# B. Khắc Vách: mỗi nhát rìu nện một con dính vào vách hổ phách khổng lồ, hóa thành phù điêu; nhát cuối vách tách làm đôi (tảng đá ba năm)
ca('r_vach1', 'Behind the fight stands a colossal polished cliff wall of glossy amber and tiger-eye crystal with flowing golden bands glowing from within; HE swings his axe and smashes a purple imp backward deep into the shining wall, golden light bursting around it.', 1911)
ca('r_vach2', 'On the colossal polished amber and tiger-eye crystal wall, four imps are now stuck fast as shining golden bas-relief carvings half sunk in the surface, in struggling poses, with carved golden cloud patterns around them; HE strides along the foot of the wall swinging his axe with a thick golden arc of light.', 1912)
ca('r_vach3', 'HE has struck one single vertical axe blow: the colossal amber crystal wall is split cleanly in two from top to bottom, the two halves leaning apart, a blinding vertical blade of white-gold light shining out of the gap, the golden imp reliefs breaking loose and falling.', 1913)
# C. Kim Giáp: các mảnh giáp vàng của đồng đội đã mất bay về, mỗi vòng rìu đón một mảnh; thành người giáp sáng, lưỡi rìu dài ra gấp nhiều lần; quái khiếp sợ quỳ rạp
ca('r_giap1', 'HE whirls his axe around his body and dozens of glowing golden armour plates, shoulder guards and helmets of light stream in from the night sky along long curling golden ribbons, locking onto his arms and chest one by one; four purple imps shrink back.', 1921)
ca('r_giap2', 'HE stands transformed in blazing radiant golden armour of light with a tall helmet crest and long golden light cape, his axe blade grown into a colossal crescent axe blade of brilliant golden light five times his size; four purple imps kneel on the ground crushed by fear.', 1922)
ca('r_giap3', 'HE in blazing golden armour of light swings the colossal golden light axe blade, several times bigger than himself, in a sweeping horizontal arc that fills the whole picture with a thick brilliant golden crescent, four purple imps cut and thrown.', 1923)
# D. Đổ Cột Trời (điển núi Bất Chu, cột chống trời gãy): cột vàng khổng lồ dựng lên, đốn ba nhát, cột đổ dọc theo hướng anh chọn, đè ghim cả bầy
ca('r_cot1', 'A colossal round pillar of heaven made of carved shining gold with spiralling cloud patterns rises far beyond the top of the picture, as thick as a house; HE chops the axe deep into its base, a huge glowing white-gold notch and golden light spraying out; four purple imps stand on the far side.', 1931)
ca('r_cot2', 'The colossal carved golden pillar of heaven, cut through at its base, is toppling over sideways like a giant felled column, leaning diagonally across the whole picture with streams of golden light falling from it; its huge shadow falls on four purple imps, HE at the glowing cut base following through his swing.', 1932)
ca('r_cot3', 'The colossal carved golden pillar has crashed down lying across the whole courtyard, pinning four purple imps underneath it; HE runs along the top of the fallen pillar dragging his axe, cutting it open lengthwise, a long line of blinding white-gold light bursting upward along the pillar.', 1933)

# vẽ lại (bản đầu ở v13a/: lưỡi rìu không dài ra, giáp không đều; vách thành thanh gờ)
ca('r_vach2', 'Behind HE towers a colossal flat vertical cliff of polished glossy amber and tiger-eye crystal filling the whole upper half of the picture, glowing from within with wavy golden bands; four horned imps have been smashed into it and are stuck as shining golden bas-relief carvings half sunk in the crystal, struggling, each surrounded by a starburst of glowing cracks; the warrior runs along its foot swinging his axe with a thick golden arc of light.', 1942)
ca('r_giap2', 'HE is now covered from head to toe in a full suit of blazing radiant golden plate armour of light with a crested general helmet and a long golden light cape, holding his axe upright in both hands; the axe head has grown into a GIGANTIC double crescent axe of pure golden light as tall as a building, towering over the whole scene, filling the upper half of the picture; four small purple imps kneel on the ground, crushed by fear.', 1952)
ca('r_giap3', 'HE, covered from head to toe in a full suit of blazing radiant golden plate armour of light with a crested general helmet and golden light cape, swings a GIGANTIC double crescent axe head of pure golden light, as big as a house, horizontally across the whole picture, leaving a thick brilliant golden trail; four small purple imps are swept away by it.', 1953)

if __name__ == '__main__':
    ds = sys.argv[2:] or list(T)
    print(ai.mcp('get_balance', {}).split('\n')[1])
    try: lam(S_ + '/rn13_x.png', ds)
    except Exception as e: print('xem loi', e)
    print(ai.mcp('get_balance', {}).split('\n')[1])
