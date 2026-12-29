# Phác bộ 5 chiêu cho Thổ rìu nam Nghiêm Thạch (truyện docs/truyen_nhan_vat/vung_tho.md): đứng nhìn rất lâu rồi một nhát; giữ trong lòng chuyện tiếng đàn.
# Dáng người cầm rìu (ảnh gốc làm mẫu) + hiệu ứng rời. python gen_ai/ket_qua/tho/phac_rn/phac_rn_gen.py <scratchpad> [tên ...]
import re, sys
S_ = sys.argv[1]; exec(open('gen_ai/ket_qua/hoa/phac_tnu/phac_tn_base.py', encoding='utf8').read())
R = 'gen_ai/ket_qua/tho/phac_rn/'
ref = ai.tai_len('gen_ai/don_moi/tho_riu/goc_south.png'); coc = ai.tai_len(R + 'ref_coc.png')
N = ('This exact young man (same face, serious calm eyes, long dark auburn hair tied in a high ponytail, gold headband, thick cream fur collar, golden plate armour with brown leather, olive green soldier cloak, gold and brown boots), same chibi pixel art style, same body size about 64 pixels tall, full body from head to feet, {}. '
     'His weapon is the same huge double-bladed battle axe: two big polished steel crescent blades with engraved patterns, long dark wooden haft with gold bands, same size as in the reference, held firmly. Heavy, grounded, patient and powerful warrior. Whole picture fits inside with empty margin. Transparent background, nothing else.')
Y = ' Exquisite highly detailed pixel art game effect, majestic, earthy, high contrast, transparent background, nothing else, no character, no weapon, everything inside the picture with empty margin, nothing cut off.'


def ng(t, d, seed=811): D[t] = dict(description=N.format(d), width=192, height=160, no_background=True, seed=seed, n=2, reference_images=[{'url': ref, 'usage': 'face, hair, armour, cloak, battle axe, colours, size and pixel art style of the man'}])
def hu(t, w, h, d, seed=811): T[t] = dict(description=d + Y, width=w, height=h, no_background=True, seed=seed, n=1, reference_images=[{'url': coc, 'usage': 'only the pixel art rendering style: dark outlines, warm ochre and sandstone shading; do not draw these rocks'}])


P = 'seen from the side facing right, '
# 1 Đọc Vân: đứng nhìn, mắt hẹp lại; một bước, một nhát nhẹ
ng('a_nhin', P + 'standing perfectly still, the axe head resting on the ground beside his front foot, both hands stacked on the top of the haft, eyes narrowed studying the enemy ahead, cloak hanging still')
ng('a_cat', P + 'one calm step forward, a single light precise diagonal stroke just finished, the axe blade low in front after cutting from high left to low right, body relaxed, face calm')
hu('van', 160, 160, 'A network of thin glowing golden veins like the veining in a slab of marble or sandstone: one long main seam running diagonally with fine branching hair-thin cracks of molten gold light, delicate and precise, floating in the air, see-through')
# 2 Hai Mươi Chiêu: dựng rìu đỡ, mỗi đòn đỡ một tia lửa; nhả một nhát quét ngang cực rộng
ng('b_do', P + 'defensive braced stance, feet wide apart, holding the axe horizontally in front of his chest with both hands like a wall, the broad flat of the blade facing forward as a shield, gritting teeth, unmoved')
ng('b_quet', P + 'end of an enormous wide horizontal sweep, body twisted fully round, both arms extended, the axe swung far around at waist height, cloak flaring out, powerful wide stance')
hu('vet_tang', 256, 128, 'A wide curved horizontal slash trail shaped like a crescent band, made of layered stripes of earth like the rock strata of a canyon wall: bands of ochre, rust red, cream sandstone and dark brown, crumbling dust and small pebbles breaking off its edges, heavy and solid')
# 3 Tường Còn Nhà Còn: cắm rìu, bụi đất tụ thành một đoạn Trường Thành che sau lưng
ng('c_cam', 'facing the viewer, the axe planted upright into the ground in front of him, both hands resting on the top of the haft, chin up, solemn guardian standing firm, cloak blowing back')
hu('tuong', 256, 160, 'A section of an ancient rammed-earth great wall with crenellated battlements and visible horizontal layers of packed earth, condensing out of swirling ochre dust: the top is solid and the bottom dissolves into drifting dust, glowing faint golden seams between the layers, see-through, majestic and protective')
# 4 Đình Phủ: vung nhát lớn rồi dừng ngay trên đầu địch; sức ép đè địch quỳ xuống
ng('d_gio', P + 'huge overhead strike stopped in mid air: the axe held high above in front, arms locked, the blade frozen just above head height of an enemy in front, every muscle tense, eyes fierce, perfectly still')
hu('ap', 192, 160, 'A heavy invisible pressure pushing straight down, shown as a downward cone of compressed air and dust with sharp straight streaks pressing toward the ground, a shallow round dent of cracked pressed earth at the bottom with dust squeezed outward sideways, oppressive and heavy')
# 5 Bá Phủ: đứng nhìn suốt một ngày (bóng xoay quanh chân), rồi một nhát chéo xẻ đôi cả cảnh
ng('e_dung', 'facing the viewer, standing still with the axe resting on one shoulder, feet apart, looking ahead with a calm steady gaze, waiting patiently')
ng('e_cheo', P + 'end of one decisive diagonal downward strike from high right to low left across his body, the axe finishing low behind his front foot, knees bent, head down, totally still, cloak settling')
hu('duong_cat', 320, 96, 'One perfectly straight razor-thin line of white-gold light across the picture, fine streams of golden dust and tiny pebbles pouring down from the line, a few small sparks at the line, quiet and absolute')
hu('bui', 160, 112, 'A heavy burst of ochre earth dust rolling outward low along the ground with small pebbles and dirt clumps, thick round billows, warm sandstone colours')

if __name__ == '__main__':
    print(ai.mcp('get_balance', {}).split('\n')[1]); lam(S_ + '/rn_x.png', sys.argv[2:] or None); print(ai.mcp('get_balance', {}).split('\n')[1])
