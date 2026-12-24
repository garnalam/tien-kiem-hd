# Phác chiêu 3 rìu nam lần 2 (23/12). User chê lần 1: "đơn điệu quá, thuần chỉ là những cái vung rìu, các phái khác rất nhiều hiệu ứng và khống chế".
# Mỗi ý phải đủ: thế rìu tạo ra hiệu ứng + MỘT hình lớn áp đảo + MỘT kiểu khống chế riêng + cú kết. Tông vàng kim, hổ phách trên nền tối; không bụi be, không gạch vụn.
# python gen_ai/ket_qua/tho/phac_rn/phac_rn12_gen.py <scratchpad> [tên ...]
import sys
exec(open('gen_ai/ket_qua/tho/phac_rn/phac_rn10_gen.py', encoding='utf8').read().split("# A. Tam Bản Phủ")[0])
C = ('Pixel art screenshot of a spectacular ultimate skill in a 2.5D wuxia action RPG, three-quarter top-down view, small chibi characters about 56 pixels tall. {} '
     'The giant golden effect is huge, several times taller than the people, dominates the picture, richly detailed, saturated and brilliant, with glowing white-gold highlights, deep amber shadows, floating gold sparks and light. '
     'The warrior is clearly visible and actively fighting with his axe in a dynamic pose. Colour palette: brilliant gold, amber, white-gold, against a very dark blue-black stone courtyard at night. '
     'Serious, majestic, crisp clean pixels, elegant shapes, no dirt, no dust clouds, no rubble, no brown mud, no letters, no text, no interface, no frame or border.')


def ca(t, d, seed=1801):
    T[t] = dict(description=C.format(d.replace('HE', NG)), width=384, height=256, no_background=False, seed=seed, n=1,
                reference_images=[{'url': ref, 'usage': 'exact face, hair, armour, cloak, battle axe and pixel size of the warrior'}])


# A. Chuông Báo Giặc: nhốt cả bầy trong quả chuông vàng, gõ chuông bằng rìu -> choáng theo từng tiếng; chuông vỡ
ca('r_chuong1', 'HE sweeps his axe upward and a colossal translucent ancient bronze temple bell made of golden light, with rows of studs and dragon loop on top, closes down over a group of four purple imps, trapping them inside; the imps are visible through the glowing bell wall.')
ca('r_chuong2', 'HE leaps beside the colossal translucent golden bell and smashes the flat of his axe against its side; thick concentric waves of golden sound ripple outward from the point of impact, the four imps trapped inside clutch their heads and shake, stunned.')
ca('r_chuong3', 'HE lands the last mighty axe blow and the colossal golden bell cracks and bursts apart into huge curved glowing golden bell fragments and a blinding wave of white-gold sound light, the imps inside blown away.')
# B. Đóng Cổng: hai cánh cổng thành vàng khép lại kẹp cứng cả bầy, chặt đứt then, cổng bung
ca('r_cong1', 'HE spins and strikes to his left and right with the axe, and two colossal ancient Chinese city gate doors made of golden light, covered with rows of round studs and lion head knockers, slide in from both sides towards four purple imps caught between them.')
ca('r_cong2', 'Two colossal golden city gate doors with round studs and lion knockers have slammed shut, squeezing four purple imps tightly in the seam between them so they cannot move; HE stands before the gate raising his axe, bright golden light leaking from the seam.')
ca('r_cong3', 'HE cuts through the great golden crossbar of the colossal gate with one mighty axe chop; the two giant studded golden doors burst wide open and a flood of blinding white-gold light pours out through the gateway, hurling the imps away.')
# C. Rót Vàng: mỗi nhát rìu vẩy ra dải vàng nóng chảy, quấn lấy quái, đông lại thành tượng vàng; nhát cuối đập vỡ tất cả
ca('r_vang1', 'HE whirls his axe and every swing throws out huge flowing ribbons of liquid molten gold, shining and splashing like water, long graceful curling streams of liquid gold sweeping through the air around him and splashing over four purple imps.')
ca('r_vang2', 'Four imps are completely covered in hardened shining polished gold, frozen as solid golden statues in mid-motion, thick curling ribbons of solid gold binding them together; HE walks between them with his axe on his shoulder, liquid gold dripping from the blade.')
ca('r_vang3', 'HE strikes and all the golden statues and huge curling gold ribbons shatter at the same instant into thousands of brilliant golden shards and drops of liquid gold spraying upward like a crown, the imps falling out.')
# D. Từ Thạch: đá nam châm, cát sắt đen óng dựng theo đường sức; quái bị hút, treo lơ lửng rồi đập vào nhau
ca('r_tu1', 'HE plants a glowing strike of his axe; masses of glossy black iron sand rise from the floor and form huge elegant curved magnetic field arcs glowing gold at the edges, like the two lobes of a giant magnet, looping over the battlefield around him and four imps.')
ca('r_tu2', 'Four imps hang helpless in the air inside huge symmetrical arcs of glossy black iron sand with glowing golden magnetic lines, their steel blades torn from their hands and stuck to the big axe head; HE holds the axe high, straining with both hands.')
ca('r_tu3', 'HE swings the axe down and the huge golden magnetic field arcs snap together; four imps slam into each other in the middle with a blinding white-gold flash, a giant flower-like burst of black iron sand needles with golden glow around them.')
# E. Lạn Kha (điển tiều phu xem tiên đánh cờ, cán rìu mục mà không hay): bàn cờ tướng vàng khóa quái vào ô, anh đi như xe, mã, pháo; thời gian chạy lại thì mọi nhát nổ cùng lúc
ca('r_co1', 'HE slams the pommel of his axe down and a colossal glowing golden Chinese chess board grid spreads over the whole dark floor with a river gap in the middle; four purple imps stand locked on the grid crossings inside tall golden cylinders of light, frozen in time; giant round golden chess pieces float around the edge.')
ca('r_co2', 'On a colossal glowing golden chess board covering the floor, HE charges in a straight line along a grid line like a chariot chess piece, axe cutting past a frozen imp, a bright gold line of light and golden afterimages of himself behind him turning at a right angle to the next frozen imp.')
ca('r_co3', 'On the colossal glowing golden chess board, time starts again: all the grid lines flash white and a huge crossing pattern of golden axe slashes explodes at every imp at the same instant, giant round golden chess pieces splitting in half, HE standing calm with his back turned and axe on his shoulder.')

# r_chuong2: có viền trắng, đã cắt rồi phóng lại 384x256. r_vang3 vẽ lại (bản đầu ở v12a/: nhầm thành tượng thần)
ca('r_vang3', 'HE follows through a mighty axe swing; four small horned imps that were coated in hard shiny gold shells are breaking free as their gold shells shatter off them all at once, thousands of brilliant golden shards and splashes of liquid gold bursting outward and upward in a huge radiant explosion, the dark purple imps thrown backward.', 1823)

if __name__ == '__main__':
    ds = sys.argv[2:] or list(T)
    print(ai.mcp('get_balance', {}).split('\n')[1])
    try: lam(S_ + '/rn12_x.png', ds)
    except Exception as e: print('xem loi', e)
    print(ai.mcp('get_balance', {}).split('\n')[1])
