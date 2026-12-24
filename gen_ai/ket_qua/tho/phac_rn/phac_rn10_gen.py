# Phác chiêu 2 rìu nam lần 3 (23/12). User: "quê mùa quá, không thể hiện được các tuyệt kỹ của người cầm đao, bắt buộc trong các skill phải có động tác sử dụng rìu điêu luyện, game võ thuật không phải game chưởng".
# Mỗi ý = một chuỗi thế rìu thật, vẽ 3 khung động tác; hiệu ứng chỉ là vệt vàng theo lưỡi rìu + tia va chạm. Tông vàng hợp giáp. Tránh J (chém chéo), JJ (quét ngang), JJJ (nhảy nện), K (cọc đá hình quạt).
# python gen_ai/ket_qua/tho/phac_rn/phac_rn10_gen.py <scratchpad> [tên ...]
import sys
exec(open('gen_ai/ket_qua/tho/phac_rn/phac_rn5_gen.py', encoding='utf8').read().split("ca('k_ngoc_da1'")[0])
C = ('Pixel art screenshot of a 2.5D martial arts action RPG, three-quarter top-down view, small chibi characters about 64 pixels tall, close-up on the fight. {} '
     'The axe technique itself is the star: a dynamic, skilled, acrobatic martial arts pose caught mid-move, strong body twist and footwork, the double-bladed battle axe clearly visible. '
     'The only effects are a crisp bright white-gold motion trail following the exact path of the axe blade and small bright gold impact sparks where it hits. '
     'No magic, no energy blast, no beam, no aura, no glowing symbols. Colour palette: warm golden light, white-gold trails, against a dark warm stone courtyard floor at dusk. '
     'Serious and majestic, crisp clean pixels, no dust clouds, no text, no interface, no frame or border, no ring and no circle on the ground.')
T.clear()


def ca(t, d, seed=1601):
    T[t] = dict(description=C.format(d.replace('HE', NG)), width=384, height=256, no_background=False, seed=seed, n=1,
                reference_images=[{'url': ref, 'usage': 'exact face, hair, armour, cloak, battle axe and pixel size of the warrior'}])


# A. Tam Bản Phủ: ba búa của Trình Giảo Kim (móc tai, ma xỉa răng, bổ đầu), mỗi búa một con, bước tới con kế
ca('p_tam1', 'First strike "hook the ear": HE steps in and swings the axe sideways at head height, the hooked beard of the axe blade catching a purple imp by the side of the head and yanking it off balance, a short curved gold trail.')
ca('p_tam2', 'Second strike "ghost picks its teeth": HE flips the axe and drives it straight forward like a spear thrust, both hands on the long handle, the top point of the axe head ramming into an orange monkey\'s chest, a straight gold streak.')
ca('p_tam3', 'Third strike "split the skull": HE, feet planted wide on the ground, brings the axe straight down from high overhead onto the last imp with full body weight, a tall vertical gold trail, gold sparks bursting at the impact.')
# B. Tứ Diện Phủ: dùng đủ bốn phần của rìu vào bốn con quanh mình (chuôi, bản lưỡi, râu móc, lưỡi)
ca('p_tu1', 'Monsters surround HE on all sides; without looking he rams the metal pommel at the end of the long handle backward into the imp behind him, while turning his shoulders, a short gold streak at the pommel.')
ca('p_tu2', 'HE spins the axe in his hands and slaps a monkey on his left with the flat side of the broad steel blade like a shield bash, the monkey dazed with stars, while the hooked lower edge of the other blade catches the ankle of an imp on his right and trips it.')
ca('p_tu3', 'HE finishes with one clean chop of the axe edge down onto the monster in front of him, the three other monsters reeling around him, a crisp gold trail along the blade.')
# C. Hai Mươi Chiêu: dựng bản lưỡi kép làm khiên đỡ liên tiếp, móc tuột binh khí quái, xoay người phản một nhát
ca('p_do1', 'HE holds the axe upright in front of him and uses the wide double steel blade like a shield, blocking several curved blades from three imps at once, bright gold sparks bursting at each clash, his stance low and steady.')
ca('p_do2', 'HE hooks the curved blade of an imp with the beard of his axe and twists, ripping the weapon out of its hand so it flies spinning into the air, a curved gold trail.')
ca('p_do3', 'HE spins his whole body around and delivers one counter chop that cuts across the disarmed imps, cloak flaring, a long crescent gold trail following the axe edge.')
# D. Chống Rìu Đu Người: cắm rìu làm trụ, đu người quanh cán đá vòng, rồi giật rìu hất ngược lên
ca('p_du1', 'HE plants the axe head into the ground and grips the top of the long handle with both hands, swinging his whole body around the planted axe like a gymnast on a pole, both legs extended in a flying kick into a monkey.')
ca('p_du2', 'Still swinging around the planted axe handle, HE kicks a second monster with both feet, his body horizontal in the air, cloak trailing, a gold curve showing the path of his feet.')
ca('p_du3', 'HE lands and rips the axe out of the ground in one rising upward cut that launches an imp into the air, a tall rising gold trail along the axe edge.')
# p_tu1_0.png có viền trắng: đã cắt viền rồi phóng lại 384x256 (cắt + co giãn, không vẽ)

if __name__ == '__main__':
    ds = sys.argv[2:] or list(T)
    print(ai.mcp('get_balance', {}).split('\n')[1])
    try: lam(S_ + '/rn10_x.png', ds)
    except Exception as e: print('xem loi', e)
    print(ai.mcp('get_balance', {}).split('\n')[1])
