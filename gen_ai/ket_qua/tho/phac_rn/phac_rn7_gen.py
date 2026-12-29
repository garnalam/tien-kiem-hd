# Phác lần 7 rìu nam (user 22/12 chê bản dựng Xem Vân: "quá quê mùa so với tất cả các skill đã làm").
# Soát với 7 chiêu đã duyệt (so_sanh): chiêu nào cũng có MỘT hình lớn, rực, đậm màu, to hơn người nhiều lần, nền tối tương phản;
# Xem Vân chỉ có vạch mảnh + bụi be trên nền nâu -> đục, nhỏ, quê. Lần này mỗi hướng: một hình chữ ký lớn, phát sáng, màu sang.
# python gen_ai/ket_qua/tho/phac_rn/phac_rn7_gen.py <scratchpad> [tên ...]
import sys
exec(open('gen_ai/ket_qua/tho/phac_rn/phac_rn5_gen.py', encoding='utf8').read().split("ca('k_ngoc_da1'")[0])
C = ('Pixel art screenshot of a 2.5D action RPG skill, three-quarter top-down view, small chibi characters about 64 pixels tall, the warrior clearly in the centre of the action. {} '
     'Around him four small monsters (dark purple imps with curved blades, little orange monkeys). {} '
     'The skill effect is one huge, luminous, richly coloured signature image several times bigger than the warrior, glowing and high contrast against a dark background, '
     'epic, majestic and expensive looking like a high-end action game, crisp clean pixel shapes, not muddy, no beige dust clouds, no text, no interface, no frame or border, '
     'no ring, no circle, no spiral and no magic circle on the ground.')
T.clear()
P = {'van': 'Colour palette: near black slate ground, monsters dark, with blazing molten gold and white-hot light as the bright accent.',
     'luc': 'Colour palette: deep indigo night, dark violet gravity haze, black meteoric rock with bright white and pale gold rim light.',
     'viet': 'Colour palette: dark stormy teal background, ancient bronze with green verdigris patina, glowing gold inscriptions, white lightning-bright edges.',
     'mach': 'Colour palette: dark mossy earth at night, with glowing turquoise and white-gold light flowing like rivers of energy.'}


def ca(t, k, d, seed=1301):
    T[t] = dict(description=C.format(d.replace('HE', NG), P[k]), width=384, height=256, no_background=False, seed=seed, n=1,
                reference_images=[{'url': ref, 'usage': 'exact face, hair, armour, cloak, battle axe and pixel size of the warrior'}])


# A. Xem Vân giữ cách đánh (nhìn lâu rồi một nhát), đổi hình: vết nứt vàng nung kiểu kintsugi, đường bổ sáng xé dọc cả màn hình
ca('m_van1', 'van', 'HE stands perfectly still, staring; on every monster appear bright cracks of molten gold like kintsugi, glowing hotter and hotter, little gold sparks rising from them.')
ca('m_van2', 'van', 'HE has struck once downward; a gigantic vertical blade of white-gold light taller than the whole screen splits the scene, every monster bursts apart along its glowing gold cracks into shards of black stone and gold fire.')
# B. Trọng Sơn: rìu nặng như núi, trọng lực đè (cơ chế: nhấc lơ lửng rồi đè bẹp xuống đất)
ca('m_luc1', 'luc', 'HE raises the axe slowly; the air bends with violet gravity, black meteoric boulders and the monsters float weightlessly up around him, rims glowing white and gold.')
ca('m_luc2', 'luc', 'HE brings the axe down; a crushing column of violet gravity slams down, the floating boulders and the monsters are smashed flat into the ground, a deep dark crater rimmed with bright gold light.')
# C. Việt thanh đồng: rìu nghi lễ của bậc đế vương (cái Việt 钺, mặt thao thiết), pháp tướng rìu đồng sau lưng chém cùng
ca('m_viet1', 'viet', 'Behind HE rises a colossal ghostly ancient bronze ceremonial axe (Chinese yue axe) with a fierce taotie mask and glowing gold inscriptions, green verdigris patina, standing upright like a war banner.')
ca('m_viet2', 'viet', 'HE swings his axe and the colossal ghostly bronze ceremonial axe behind him swings with him in a huge arc, its gold inscriptions blazing, a wide crescent of white light, the monsters thrown back.')
# D. Long mạch: đọc mạch đất phong thủy, chặt đúng huyệt, cả mạng mạch sáng phun lên
ca('m_mach1', 'mach', 'HE kneels and touches the ground; branching glowing turquoise veins like a river map spread under the earth, running beneath every monster, all meeting at one bright node at his feet.')
ca('m_mach2', 'mach', 'HE chops the bright node; turquoise and white-gold light erupts upward along every vein like geysers of light, lifting and blasting the monsters standing on them.')
# lần 2: m_van1 bản đầu tự thêm sư tử vàng khổng lồ sau lưng (gọi con vật = motif cấm)
ca('m_van1b', 'van', 'HE stands perfectly still alone, staring at the monsters, axe resting in his hands; on the body of every monster appear bright cracks of molten gold like kintsugi, glowing hotter and hotter, little gold sparks rising from the cracks. No animal, no lion, no beast spirit, no giant figure behind him.', 1309)

if __name__ == '__main__':
    ds = sys.argv[2:] or list(T)
    print(ai.mcp('get_balance', {}).split('\n')[1])
    try: lam(S_ + '/rn7_x.png', ds)
    except Exception as e: print('xem loi', e)
    print(ai.mcp('get_balance', {}).split('\n')[1])
