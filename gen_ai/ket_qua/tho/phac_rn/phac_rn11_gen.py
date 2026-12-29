# Phác chiêu 3 rìu nam (23/12), 4 ý toàn thế rìu thật, tông vàng kim; mỗi ý một CƠ CHẾ khác chiêu 1 (bổ nặng cả vùng) và chiêu 2 (múa bốn phía): đỡ rồi phản / móc quật / rìu và chân / đánh sát đất.
# python gen_ai/ket_qua/tho/phac_rn/phac_rn11_gen.py <scratchpad> [tên ...]
import sys
exec(open('gen_ai/ket_qua/tho/phac_rn/phac_rn10_gen.py', encoding='utf8').read().split("# A. Tam Bản Phủ")[0])
C = C.replace('a crisp bright white-gold motion trail following the exact path of the axe blade', 'one big thick luminous white-gold ribbon trail, wide and sweeping, following the exact path of the axe blade').replace('He', 'He')


def ca(t, d, seed=1701):
    T[t] = dict(description=C.format(d.replace('HE', NG)), width=384, height=256, no_background=False, seed=seed, n=1,
                reference_images=[{'url': ref, 'usage': 'exact face, hair, armour, cloak, battle axe and pixel size of the warrior'}])


# A. Hai Mươi Chiêu: rìu quay thành bánh xe che thân, gạt đòn từ mọi phía, mỗi lần gạt để lại một chớp vàng; móc tước binh khí; một nhát trả nối hết các chớp
ca('q_do1', 'Four purple imps leap in from different sides stabbing with curved blades; HE spins the long axe in front of his body like a wheel and turns on his heel, every blade bouncing off the axe with a bright gold star-shaped clash spark.')
ca('q_do2', 'HE catches three curved enemy blades at once in the hooked beard under the axe blade and twists his whole body, ripping all three blades out of the imps\' hands, the blades spinning away through the air, the imps staggering empty-handed.')
ca('q_do3', 'HE answers with a single enormous horizontal counter cut, stepping deep forward with full body rotation, a huge thick crescent of white-gold light sweeping through all the disarmed imps, many small gold star sparks hanging in the air along the crescent.')
# B. Móc Quật: râu rìu móc cổ, móc chân, lấy chính con quái đập vào con khác
ca('q_moc1', 'HE hooks the beard of the axe blade behind the neck of a big purple imp and swings the imp off its feet around him in a half circle, the imp\'s body flying at the end of the axe, a thick gold ribbon behind it.')
ca('q_moc2', 'HE swings the hooked purple imp like a hammer straight into two orange monkeys, the bodies colliding in a big gold impact burst, all of them knocked down together.')
ca('q_moc3', 'HE bends forward, the axe handle over his shoulder as a lever, throwing a hooked imp over his own back in a judo shoulder throw, the imp upside down in the air about to be slammed on the ground in front of him, a tall gold arc.')
# C. Cước Phủ: chân đá vào rìu cho rìu bay nhanh hơn, tay chân phối hợp
ca('q_cuoc1', 'The axe head rests low near the ground; HE kicks the back of the axe head with his boot so the axe whips upward in a rising cut, striking an imp under the chin, a thick gold rising arc and a spark at his boot.')
ca('q_cuoc2', 'HE is in the air, holding the long axe handle planted in the ground like a pole, body horizontal, both legs kicking two monsters away on opposite sides, cloak flying, a wide gold arc.')
ca('q_cuoc3', 'HE does a spinning back kick against the end of the axe handle, making the axe whirl around at tremendous speed into three imps in front of him, a huge bright gold crescent, the imps bent double by the blow.')
# D. Địa Đường Phủ: đánh sát đất, lăn tròn, quét cổ chân, quái đổ xuống thì bật dậy hất ngược lên
ca('q_dia1', 'HE dives forward and rolls on his shoulder low along the ground hugging his axe, passing under the curved blades of two leaping imps, cloak wrapped around him, a low gold ribbon just above the ground.')
ca('q_dia2', 'HE sits spinning low on the ground, one leg stretched out, sweeping the long axe in a wide flat circle at ankle height, four monsters around him losing their footing and falling sideways, a wide flat gold ribbon just above the floor.')
ca('q_dia3', 'HE springs up from the ground with a powerful kip-up, back arched, driving the axe in a huge rising cut from the floor to the sky through the falling monsters, a towering gold crescent.')

# vẽ lại (bản đầu ở v11a/: rìu hai đầu, không ngồi thấp, không hất lên)
ca('q_do2', 'HE pulls back hard on his axe, a normal axe with ONE steel head at the far end and a plain wooden handle with a small gold pommel at the other end; the hooked beard of the blade has caught the curved blades of three imps and rips them out of their hands, three curved blades spinning through the air, the imps staggering back empty-handed, a gold ribbon along the pull.', 1733)
ca('q_dia2', 'HE is crouched extremely low, one knee bent and the other leg stretched out flat along the ground, one hand on the floor, his body close to the ground, swinging the axe in a flat sweep just above the floor that chops the ankles of three imps; the imps are falling over sideways with their feet knocked out from under them, a low flat gold ribbon hugging the floor.', 1741)
ca('q_dia3', 'HE leaps upward from the ground with his body stretched tall, both arms raised high, the axe head now high above his head at the end of a huge upward swing that began at the floor; a towering vertical gold ribbon rises from the floor to the axe head, three imps are thrown up into the air around it.', 1747)

if __name__ == '__main__':
    ds = sys.argv[2:] or list(T)
    print(ai.mcp('get_balance', {}).split('\n')[1])
    try: lam(S_ + '/rn11_x.png', ds)
    except Exception as e: print('xem loi', e)
    print(ai.mcp('get_balance', {}).split('\n')[1])
