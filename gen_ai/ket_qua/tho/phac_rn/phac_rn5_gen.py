# Phác lần 5 rìu nam (user 22/12: hướng ngọc pha lê "cũng hay nhưng không hợp vùng Thổ lắm"). Cảnh + chất liệu Thổ (đá cát, đất nung, ruộng bậc thang,
# Trường Thành, Lăng Đất Nung), màu ấm nhưng trong; ngọc xanh nằm BÊN TRONG đá (điển Biện Hòa / Hòa Thị Bích: đá thô có ngọc, nói thật không ai tin).
# python gen_ai/ket_qua/tho/phac_rn/phac_rn5_gen.py <scratchpad> [tên ...]
import sys
exec(open('gen_ai/ket_qua/tho/phac_rn/phac_rn4_gen.py', encoding='utf8').read().split("ca('h_ngoc_hoa1'")[0])
C = ('Pixel art screenshot of a 2.5D action RPG skill, three-quarter top-down view, small chibi characters about 64 pixels tall, the warrior large and clearly in the centre of the action. {} '
     'Around him four small monsters (dark purple imps with curved blades, little orange monkeys). Colour palette: warm clean sandstone, terracotta red, pale ochre loess earth and a deep teal night sky, '
     'with glowing jade green light as the only bright accent; harmonious, elegant and poetic like a painting, clean readable shapes, crisp and bright, not muddy, no text, no interface, no frame or border, '
     'no ring, no circle, no spiral and no magic circle on the ground.')
T.clear()


def ca(t, d, seed=1101):
    T[t] = dict(description=C.format(d.replace('HE', NG)), width=384, height=256, no_background=False, seed=seed, n=1,
                reference_images=[{'url': ref, 'usage': 'exact face, hair, armour, cloak, battle axe and pixel size of the warrior'}])


ca('k_ngoc_da1', 'On a sandstone plateau at dusk, HE swings the axe in a wide arc; every monster hit is encased in a shell of rough cracked sandstone and stands frozen like a rock.')
ca('k_ngoc_da2', 'HE strikes down; the rough sandstone shells around the monsters split open and brilliant jade green light bursts out from inside the rocks, glowing jade shards flying, the monsters thrown back.')
ca('k_ruong1', 'The scene becomes moonlit rice terraces stepping down a mountainside, ripe rice glowing pale gold and silver-green in the wind; HE stands on a terrace edge raising the axe.')
ca('k_ruong2', 'On the moonlit rice terraces HE sweeps the axe in a huge horizontal swing; the whole rice field ripples in a giant wave, thousands of glowing jade rice grains fly up like fireflies and sweep the monsters away.')
ca('k_tuong1', 'An ancient rammed-earth great wall with crenellations and small jade green lanterns rises around the monsters in a half circle, trapping them; HE stands at the open side with the axe ready.')
ca('k_tuong2', 'HE strikes the ground; the great wall around the monsters collapses inward in an avalanche of sandstone bricks and dust, jade lantern light spilling out between the falling stones.')
ca('k_lang1', 'Inside a vast dim underground tomb hall lit by small jade green lanterns, rows of terracotta warrior statues stand in formation behind him; their eyes begin to glow jade; HE plants the axe.')
ca('k_lang2', 'HE charges forward with his axe raised, and the terracotta warriors march with him in formation, spears levelled, cracks of jade light running through their clay bodies, crashing into the monsters.')
ca('k_hem1', 'The scene becomes a narrow red sandstone canyon with layered strata walls under a teal night sky; HE raises the axe high above his head in the canyon floor, the monsters in front.')
ca('k_hem2', 'In the red sandstone canyon, HE brings the axe down; a straight crack of jade green light races along the canyon floor through the monsters, and the layered canyon walls on both sides slide and tumble.')

if __name__ == '__main__':
    ds = sys.argv[2:] or list(T)
    print(ai.mcp('get_balance', {}).split('\n')[1])
    try: lam(S_ + '/rn5_x.png', ds)
    except Exception as e: print('xem loi', e)
    print(ai.mcp('get_balance', {}).split('\n')[1])
