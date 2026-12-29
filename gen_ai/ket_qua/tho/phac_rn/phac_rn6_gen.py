# l_ba3_0.png: l_ba2b dời nửa trên 6px dọc đường chém (cắt + dịch, không vẽ) để thấy cảnh tách lệch
# Phác lần 6 rìu nam (user chọn ý 1–6 ngày 22/12, ý bám truyện đã duyệt vung_tho.md: nhìn rất lâu rồi một nhát).
# python gen_ai/ket_qua/tho/phac_rn/phac_rn6_gen.py <scratchpad> [tên ...]
import sys
exec(open('gen_ai/ket_qua/tho/phac_rn/phac_rn5_gen.py', encoding='utf8').read().split("ca('k_ngoc_da1'")[0])
C = ('Pixel art screenshot of a 2.5D action RPG skill, three-quarter top-down view, small chibi characters about 64 pixels tall, the warrior large and clearly in the centre of the action. {} '
     'Around him four small monsters (dark purple imps with curved blades, little orange monkeys). Colour palette of a warm earth land: clean sandstone, ochre loess, terracotta and soft dusk light, '
     'serious, majestic and cinematic, clean readable shapes, crisp and bright, not muddy, no text, no interface, no frame or border, no ring, no circle, no spiral and no magic circle on the ground.')
T.clear()


def ca(t, d, seed=1201):
    T[t] = dict(description=C.format(d.replace('HE', NG)), width=384, height=256, no_background=False, seed=seed, n=1,
                reference_images=[{'url': ref, 'usage': 'exact face, hair, armour, cloak, battle axe and pixel size of the warrior'}])


ca('l_van1', 'On a sandstone plateau, HE stands perfectly still, axe resting on his shoulder, staring at the monsters; thin glowing pale gold lines like the grain veins of stone appear across the body of every monster, showing exactly where each will split.')
ca('l_van2', 'HE has just finished one single downward stroke, axe low; every monster is cut cleanly into two halves exactly along the glowing pale gold grain lines, the halves sliding apart, fine sand dust drifting.')
ca('l_lankha1', 'Time has stopped: the scene is faded to a pale sepia, autumn leaves and dust hang frozen in mid air, the monsters are frozen in mid leap; HE alone is in full colour, walking calmly between them with his axe.')
ca('l_lankha2', 'Time is still frozen in pale sepia with leaves hanging in the air; around every frozen monster hang several thin bright afterimage arcs of axe strokes; HE stands behind them in full colour, axe lowered, as colour starts to return.')
ca('l_thach1', 'HE has turned into a grey stone statue holding his axe, standing firm; the monsters hack at him, stone chips fly from the statue, fine warm glowing cracks spread across the stone body.')
ca('l_thach2', 'The grey stone shell bursts off HE in many fragments as he swings one massive horizontal axe strike, warm light from inside, the monsters around him thrown back.')
ca('l_gio1', 'The scene is the top of an ancient city wall on a stormy night, gale wind, slanting rain, banners and his cloak whipping; monsters climb over the parapet; a single thin faint glowing silver thread of zither music drifts through the storm and HE turns his head toward it.')
ca('l_gio2', 'On the stormy city wall at night, HE has cut once along the thin silver thread of music; the storm is split in two, the wind and rain parting left and right like a curtain, the monsters blown off the wall.')
ca('l_chan1', 'HE slams the butt of his axe into the ground; all around him pebbles, rocks, paving stones and the monsters bounce up into the air together, the ground jumping like the skin of a drum, small puffs of dust.')
ca('l_chan2', 'A stronger beat: HE slams the ground again and big slabs of earth heave up in a rhythmic wave around him, rocks and monsters tossed high into the air, dust everywhere.')
ca('l_ba1', 'The whole scene has gone dark and silent, only a single soft beam of light on HE; he stands motionless, staring at the monsters, the axe slowly raised high behind him, dust settling.')
ca('l_ba2', 'HE has just completed one huge diagonal axe stroke; a single razor thin bright white line crosses the whole scene diagonally, the world along it splitting like a cleaved stone, the monsters on the line torn apart.')

# lần 2: chan2 bản đầu thành vòng phiến đá nở như hoa quanh người (motif cấm); ba2 chưa thấy cảnh bị tách lệch
ca('l_chan2b', 'A stronger beat: HE slams the axe butt again; the ground stays flat with no crater, but every rock, pebble, broken pillar piece and all the monsters across the whole area are tossed high into the air at the same moment, hanging above their shadows, thin dust falling.', 1207)
ca('l_ba2b', 'HE has just completed one huge diagonal axe stroke; the whole picture is sliced along one straight diagonal seam of white light, and the upper half of the picture is shifted sideways relative to the lower half, misaligned like a painting cut in two, the monsters on the seam cut apart.', 1208)


if __name__ == '__main__':
    ds = sys.argv[2:] or list(T)
    print(ai.mcp('get_balance', {}).split('\n')[1])
    try: lam(S_ + '/rn6_x.png', ds)
    except Exception as e: print('xem loi', e)
    print(ai.mcp('get_balance', {}).split('\n')[1])
