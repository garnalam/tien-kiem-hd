# Phác chiêu 2 rìu nam = BUFF (user 23/12: "Chiêu 2 tôi muốn là 1 chiêu buff bạn ạ"). Cảnh mở dùng lại r_thao1, r_thuc1, r_quan1 của phac_rn14. Buff đã có: áo nước (quạt nữ 2), đốt máu (đao nam 3), cờ lửa (đao nữ 2), niết bàn (đao nữ 3), khiên nước (trượng nam 4).
# python gen_ai/ket_qua/tho/phac_rn/phac_rn15_gen.py <scratchpad> [tên ...]
import sys
exec(open('gen_ai/ket_qua/tho/phac_rn/phac_rn12_gen.py', encoding='utf8').read().split("# A. Chuông Báo Giặc")[0]); T.clear()
# A. Thao Thiết nhập rìu: rìu to gấp ba, có mắt và răng, chém hút máu
ca('r_nhap', 'HE is empowered: the head of his axe has transformed into a HUGE savage ancient bronze double axe three times bigger than before, dark bronze and glowing gold, each crescent blade engraved with a Taotie beast face with blazing white-gold eyes and a row of sharp fangs along the cutting edge; he swings it in a huge thick golden arc through a purple imp, and ribbons of golden life energy are sucked out of the imp into the glowing axe; a bronze-gold aura burns around his body.', 2101)
# B. Nhật thực: vành lửa mặt trời đen hạ xuống sau lưng anh, bóng đen theo mỗi nhát
ca('r_vanh', 'HE is empowered: a great black sun disc ringed with a blazing white-gold corona with long sharp streaming flares now hangs directly behind his back like a giant halo twice his height; the edges of his armour and cloak burn with a bright golden rim, his axe blades have turned jet black with a blazing white-gold cutting edge; he stands in a proud fierce fighting stance with the axe held low, the courtyard pitch dark around him, purple imps cowering far away.', 2102)
# C. Quân đất nung: ba tướng khổng lồ dựng khiên quanh anh
ca('r_tuong', 'HE is protected: three COLOSSAL terracotta generals in ancient armour with glowing golden cracks and blazing golden eyes, each three times his height, stand close behind and beside him in a half circle with towering ornate golden shields planted in front of him; the blows of purple imps burst harmlessly on the shields in sharp golden sparks; he stands proudly in the centre with the axe raised in one hand, golden light rising around him.', 2103)
# D. Bàn Cổ: người khổng lồ ánh sáng sau lưng, múa rìu theo từng động tác
ca('r_banco1', 'HE raises his axe overhead with both hands, legs wide; behind him a COLOSSAL titan warrior made of translucent blazing golden light, as tall as a building, with wild hair, bare muscular chest, two short horns and a gigantic axe of light, rises out of the ground from the waist up in exactly the same pose, filling the whole upper half of the picture; four purple imps look up in terror.', 2104)
ca('r_banco2', 'HE swings his axe in a wide horizontal slash, and behind him the COLOSSAL titan warrior made of translucent blazing golden light with wild hair and two short horns makes exactly the same horizontal slash at the same moment with a gigantic axe of light, leaving an enormous thick white-gold crescent sweeping across the whole picture, four purple imps thrown away.', 2105)

if __name__ == '__main__':
    ds = sys.argv[2:] or list(T)
    try: lam(S_ + '/rn15_x.png', ds)
    except Exception as e: print('xem loi', e)
    print(ai.mcp('get_balance', {}).split('\n')[1])
