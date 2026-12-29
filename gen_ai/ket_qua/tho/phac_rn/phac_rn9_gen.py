# Phác chiêu 2 rìu nam lần 2 (23/12). User: "con này màu vàng thổ mà tông tím không hợp tông, 1 chiêu tím thôi là đủ".
# Cùng 3 ý của phac_rn8 (Lạn Kha, Hắc Diệu Giáp -> Hổ Nhãn Giáp, Đêm Gió Tường Tây), đổi sang tông hợp nhân vật giáp vàng: vàng kim nung, hổ phách ấm, đá mắt hổ nâu vàng óng, trắng vàng; nền tối nâu ấm; sạch sáng.
# python gen_ai/ket_qua/tho/phac_rn/phac_rn9_gen.py <scratchpad> [tên ...]
import sys
exec(open('gen_ai/ket_qua/tho/phac_rn/phac_rn5_gen.py', encoding='utf8').read().split("ca('k_ngoc_da1'")[0])
C = ('Pixel art screenshot of a 2.5D action RPG skill, three-quarter top-down view, small chibi characters about 64 pixels tall, the warrior clearly in the centre of the action. {} '
     'Around him four small monsters (dark purple imps with curved blades, little orange monkeys). Colour palette matching the warrior\'s golden armour: radiant molten gold, warm amber light, '
     'polished golden-brown tiger\'s eye stone with silky shimmering bands, white-gold highlights, against deep warm dark brown and charcoal shadows. Absolutely no purple, no violet, no blue light. '
     'The skill effect is one huge, luminous signature image much bigger than the warrior, glowing and high contrast, epic, majestic and expensive looking, clean and crisp, '
     'no dust clouds, no dirt, no rubble, no text, no interface, no frame or border, no ring, no circle, no spiral and no magic circle on the ground.'
     ' Nothing grows from the ground, no crystal spikes, no giant weapon, no giant figure, no spirit behind him.')
T.clear()


def ca(t, d, seed=1501):
    T[t] = dict(description=C.format(d.replace('HE', NG)), width=384, height=256, no_background=False, seed=seed, n=1,
                reference_images=[{'url': ref, 'usage': 'exact face, hair, armour, cloak, battle axe and pixel size of the warrior'}])


ca('o_kha1', 'Time has stopped: the whole picture is tinted a faded old sepia gold like an ancient painting, glittering gold motes and falling leaves hang motionless in mid air, the monsters frozen in mid leap with blades raised; HE alone keeps full vivid colour, walking calmly between the frozen monsters, axe on his shoulder.')
ca('o_kha2', 'The picture is still frozen in faded sepia gold; beside every frozen monster hang two or three thin blazing white-gold slash lines like axe cuts drawn in the air; HE stands among them in full colour, axe lowered, and thin bright golden cracks spread across the whole picture as if the frozen moment were glass about to shatter.')
ca('o_giap1', 'HE himself now wears armour of polished golden-brown tiger\'s eye stone plates that grew over his own shoulders, arms and chest, molten gold light glowing in the seams between the plates; the monsters around him hack at him and their blades bounce off the stone armour with bright gold sparks.')
ca('o_giap2', 'The tiger\'s eye stone armour bursts off HE into a storm of glittering golden-brown stone shards and gold light as he swings one huge horizontal axe sweep, a wide blazing white-gold arc, the monsters blasted back.')
ca('o_gio1', 'The scene becomes the top of an ancient sandstone city wall on a stormy night, slanting rain lit gold by lantern light, amber lightning, banners whipping; monsters climb over the parapet; a single thin glowing white-gold thread of zither music drifts through the storm and HE turns his head toward it.')
ca('o_gio2', 'On the stormy city wall at night, HE has cut once along the glowing thread of music; the curtain of golden lantern-lit rain is sliced in two and parts left and right like a split curtain, a blazing white-gold line where it was cut, the monsters swept off the wall.')
# o_kha2_0.png, o_gio1_0.png có viền trắng: đã cắt viền rồi phóng lại 384x256 (cắt + co giãn, không vẽ)

if __name__ == '__main__':
    ds = sys.argv[2:] or list(T)
    print(ai.mcp('get_balance', {}).split('\n')[1])
    try: lam(S_ + '/rn9_x.png', ds)
    except Exception as e: print('xem loi', e)
    print(ai.mcp('get_balance', {}).split('\n')[1])
