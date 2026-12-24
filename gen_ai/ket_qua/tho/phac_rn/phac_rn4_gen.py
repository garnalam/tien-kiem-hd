# Phác lần 4 rìu nam (user 22/12 chê bảng 3: màu vàng nâu đục, hình to thô như dán, ý không hay, người lép vế; chuẩn = Ngân Hà quạt nữ + Lạc Nhật đao nữ;
# màu = đá ngọc, pha lê xanh). Gen NGUYÊN CẢNH mỗi ý (người + quái + hiệu ứng cùng một ánh sáng), anh ở trung tâm.
# Lần chạy đầu (v4a/) dùng ảnh Ngân Hà làm mẫu nên cảnh nào cũng có vòng xoáy dưới đất (trùng quạt nữ) -> bỏ mẫu đó.
# python gen_ai/ket_qua/tho/phac_rn/phac_rn4_gen.py <scratchpad> [tên ...]
import sys
exec(open('gen_ai/ket_qua/tho/phac_rn/phac_rn_gen.py', encoding='utf8').read().split("P = 'seen")[0])
nh = ai.tai_len(R + 'ref_ngan_ha.png')
NG = ('this exact young warrior (long dark auburn hair in a high ponytail, gold headband, thick cream fur collar, golden plate armour with brown leather, olive green soldier cloak) '
      'holding his huge double-bladed steel battle axe with a long dark wooden haft')
C = ('Pixel art screenshot of a 2.5D action RPG skill, three-quarter top-down view, small chibi characters about 64 pixels tall, the warrior large and clearly in the centre of the action. {} '
     'Around him four small monsters (dark purple imps with curved blades, little orange monkeys). Colour palette only deep emerald, jade green, mint and white crystal light over a dark night slate ground, '
     'harmonious, elegant and poetic like a painting, clean readable shapes, soft glow and sparkles, no brown, no yellow, no text, no interface, no frame or border. The ground is plain dark stone except for what is described: no ring, no circle, no spiral and no magic circle on the ground.')


def ca(t, d, seed=1013):
    T[t] = dict(description=C.format(d.replace('HE', NG)), width=384, height=256, no_background=False, seed=seed, n=1,
                reference_images=[{'url': ref, 'usage': 'exact face, hair, armour, cloak, battle axe and pixel size of the warrior'},
                                  ])


ca('h_ngoc_hoa1', 'HE swings the axe in a wide graceful arc, the blade leaving a ribbon of glowing jade light; the monsters touched by the ribbon start turning into translucent green jade from the feet up.')
ca('h_ngoc_hoa2', 'All the monsters have become glowing translucent jade statues frozen in place; HE brings the axe down in one strike and the jade statues shatter into thousands of sparkling green crystal shards drifting down like snow.')
ca('h_long_nui1', 'The whole battlefield is enclosed inside a giant glowing geode cave: walls of emerald and white quartz crystals all around, prismatic green light; HE stands in the centre with the axe planted, the monsters look around afraid.')
ca('h_long_nui2', 'Inside the giant emerald crystal geode cave, HE slams the axe into the ground; every crystal rings and flashes bright, and a shower of green crystal light rains down onto the monsters.')
ca('h_mach_ngoc1', 'Under the whole group the ground turns into a wide translucent dark jade disc with glowing green veins flowing in a slow spiral like rivers of light, sparkles rising; HE drags the axe along the disc.')
ca('h_mach_ngoc2', 'HE slams the axe into the centre of a glowing jade disc on the ground; all the green veins flash bright at once and every monster is lifted high in a thin pillar of mint green light.')
ca('h_riu_pha_le1', 'The blade of his axe has grown into a huge clear green crystal blade glowing from inside; HE spins in a dance-like swing, leaving a curved trail of floating crystal shards hanging in the air through the monsters.')
ca('h_riu_pha_le2', 'HE finishes with a powerful overhead strike of his giant green crystal axe; all the floating crystal shards around the monsters burst at once into bright green sparkles and light.')
ca('h_nguyet1', 'Night. A giant carved round jade bi disc with a hole in the centre rises behind him like a green moon, casting soft green moonlight; the shadows of the monsters on the ground turn into jade and pin them still; HE stands calm with the axe on his shoulder.')
ca('h_nguyet2', 'Under the green jade moon disc, HE strides through the frozen monsters striking each one, every cut leaving a thin bright line of green light hanging in the air.')

if __name__ == '__main__':
    ds = sys.argv[2:] or [k for k in T if k.startswith('h_')]
    print(ai.mcp('get_balance', {}).split('\n')[1])
    try: lam(S_ + '/rn4_x.png', ds)
    except Exception as e: print('xem loi', e)
    print(ai.mcp('get_balance', {}).split('\n')[1])
