# Phác chiêu 2 rìu nam (23/12, sau khi user duyệt chiêu 1 Trọng Sơn). Giữ chung tông của chiêu 1: đêm chàm, ánh trọng lực tím, pha lê vỏ chai đen bóng, viền trắng vàng; sạch, sáng, không bụi đất.
# Ý lấy lại từ bảng 6 (đã bám truyện vung_tho.md), đổi hình cho sang; cơ chế phải khác chiêu 1 (nhấc lên rồi đè bẹp) và K Khai Sơn Phủ (nhảy bổ + khe nứt hình quạt).
# python gen_ai/ket_qua/tho/phac_rn/phac_rn8_gen.py <scratchpad> [tên ...]
import sys
exec(open('gen_ai/ket_qua/tho/phac_rn/phac_rn5_gen.py', encoding='utf8').read().split("ca('k_ngoc_da1'")[0])
C = ('Pixel art screenshot of a 2.5D action RPG skill, three-quarter top-down view, small chibi characters about 64 pixels tall, the warrior clearly in the centre of the action. {} '
     'Around him four small monsters (dark purple imps with curved blades, little orange monkeys). Colour palette: deep indigo night, glowing violet energy, polished black obsidian crystal, bright white and pale gold rim light. '
     'The skill effect is one huge, luminous signature image much bigger than the warrior, glowing and high contrast against a dark background, epic, majestic and expensive looking, '
     'clean and crisp, no dust, no dirt, no rubble, no text, no interface, no frame or border, no ring, no circle, no spiral and no magic circle on the ground.')
T.clear()


def ca(t, d, seed=1401):
    T[t] = dict(description=C.format(d.replace('HE', NG)), width=384, height=256, no_background=False, seed=seed, n=1,
                reference_images=[{'url': ref, 'usage': 'exact face, hair, armour, cloak, battle axe and pixel size of the warrior'}])


ca('n_kha1', 'Time has stopped: the whole scene is frozen under a cold pale violet glass-like tint, glittering obsidian shards and drops hang motionless in the air, the monsters frozen in mid leap; HE alone is in full warm colour, walking calmly between them with his axe.')
ca('n_kha2', 'Time is still frozen under the pale violet tint; around every frozen monster hang several thin bright white-gold arcs of axe strokes like cuts drawn in the air; HE stands behind them, axe lowered, and the frozen tint is cracking like glass.')
ca('n_giap1', 'HE stands firm with his axe; glossy black obsidian crystal plates grow over his shoulders, arms and chest like a crystal armour, violet light glowing in the seams; the monsters hack at him and their blades bounce off with bright gold sparks.')
ca('n_giap2', 'The obsidian crystal armour bursts off HE into a storm of glittering black and violet crystal shards as he swings one huge horizontal axe sweep, a wide bright white-gold arc, the monsters blasted back.')
ca('n_gio1', 'The scene becomes the top of an ancient city wall on a stormy night under deep indigo sky, slanting silver rain and violet lightning, banners whipping; monsters climb over the parapet; a single thin glowing white-gold thread of zither music drifts through the storm and HE turns his head toward it.')
ca('n_gio2', 'On the stormy city wall at night, HE has cut once along the glowing thread of music; the curtain of silver rain is sliced in two and parts left and right like a split curtain, a bright white-gold line where it was cut, the monsters swept off the wall.')
# n_kha1b_0.png có viền trắng, đã cắt viền rồi phóng lại 384x256 (cắt + co giãn, không vẽ)
# lần 2: kha1 bản đầu mọc vòng gai pha lê quanh người (motif cấm), kha2 thêm rìu khổng lồ trên trời, giap1 vẽ chiến thần tím sau lưng thay vì giáp trên người
_K = ' Nothing grows from the ground, no crystal spikes, no giant weapon, no giant figure, no spirit behind him.'
ca('n_kha1b', 'Time has stopped: the whole picture is tinted a cold pale lavender grey like a faded frozen photograph, raindrops and small glittering obsidian shards hang motionless in mid air, the monsters frozen in mid leap with their blades raised; HE alone keeps full warm colour, walking calmly between the frozen monsters, axe on his shoulder.' + _K, 1411)
ca('n_kha2b', 'The picture is still tinted cold pale lavender grey and frozen; beside every frozen monster hang two or three thin bright white-gold slash lines like axe cuts drawn in the air; HE stands among them in full colour, axe lowered, and thin bright cracks spread across the whole picture as if the frozen moment were glass about to shatter.' + _K, 1412)
ca('n_giap1b', 'HE himself is now wearing armour made of glossy black obsidian crystal plates that grew over his own shoulders, arms and chest, violet light glowing in the seams between the plates, same size as him; the monsters around him hack at him and their blades bounce off his crystal armour with bright gold sparks.' + _K, 1413)

if __name__ == '__main__':
    ds = sys.argv[2:] or list(T)
    print(ai.mcp('get_balance', {}).split('\n')[1])
    try: lam(S_ + '/rn8_x.png', ds)
    except Exception as e: print('xem loi', e)
    print(ai.mcp('get_balance', {}).split('\n')[1])
