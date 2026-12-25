extends "res://tools/_thu_cong_do.gd"
## Đi thử Tiền Điện: hai bậc, sân, giá lưỡi hái, chậu lửa, thềm điện, nhà phụ, bậc kín, các mép, ba cổng.
## Godot --path . --rendering-driver vulkan --script tools/_thu_tien_dien.gd -- <thu_muc_anh> [bước đầu] [bước cuối]
const TD := [
	["len_san", Vector3(0, 0.1, 26), 0, -1, 3.0],
	["xuong_san", Vector3(4, 0.1, 12), 0, 1, 2.6],
	["len_san_lech", Vector3(7.8, 0.1, 25), 0, -1, 2.6],
	["len_dien", Vector3(0, 0.1, -14), 0, -1, 3.6],
	["xuong_dien", Vector3(5, 0.1, -28.6), 0, 1, 3.2],
	["len_dien_lech", Vector3(-8.2, 0.1, -14), 0, -1, 3.2],
	["thu_cua_dong", Vector3(0, 0.1, -30.4), 0, -1, 1.4],
	["them_tay", Vector3(-8, 0.1, -28.8), -1, 0, 3.4],
	["them_dong", Vector3(8, 0.1, -28.8), 1, 0, 3.4],
	["sau_cot_hien", Vector3(-12, 0.1, -29.0), 0, -1, 1.6],
	["chau_lua_tay", Vector3(-19.4, 0.1, 1.6), 0, -1, 1.4],
	["giua_chau_gia_tay", Vector3(-22.6, 0.1, 4), 0, -1, 3.0],
	["gia_tay_nam", Vector3(-27.4, 0.1, 11.6), 0, -1, 1.4],
	["sau_gia_tay", Vector3(-31, 0.1, 12), 0, -1, 4.0],
	["giua_chau_gia_dong", Vector3(22.8, 0.1, 4), 0, -1, 2.4],
	["gia_dong_nam", Vector3(27.4, 0.1, 11.6), 0, -1, 1.4],
	["sau_gia_dong", Vector3(31, 0.1, 12), 0, -1, 4.0],
	["nha_phu_tay", Vector3(-31, 0.1, -9), -1, 0, 1.6],
	["nha_phu_dong", Vector3(31, 0.1, -9), 1, 0, 1.6],
	["duoi_them_tay", Vector3(-11.6, 0.1, -20), 0, -1, 1.4],
	["co_tay", Vector3(-20, 0.1, -21), -1, -1, 1.8],
	["goc_bac_tay", Vector3(-31.4, 0.1, -24), 0, -1, 2.4],
	["goc_bac_dong", Vector3(31.4, 0.1, -24), 0, -1, 2.4],
	["sau_nha_tay", Vector3(-36, 0.1, -24), -1, 0, 2.0],
	["mep_tay_san", Vector3(-36, 0.1, 6), -1, 0, 1.8],
	["mep_dong_san", Vector3(36, 0.1, 5), 1, 0, 1.8],
	["lan_can_nam_tay", Vector3(-20, 0.1, 12), 0, 1, 1.4],
	["lan_can_nam_dong", Vector3(20, 0.1, 12), 0, 1, 1.4],
	["vao_bac_kin", Vector3(-25, 0.1, 27), -1, 0, 2.6],
	["thu_cua_ham", Vector3(-34.5, 0.1, 22), 0, -1, 1.4],
	["binh_phong_dong", Vector3(-26, 0.1, 22), -1, 0, 1.4],
	["chan_tuong_dong", Vector3(20, 0.1, 20), 0, -1, 1.4],
	["xuong_quy", Vector3(25, 0.1, 24), 1, 0, 1.6],
	["mep_tay_nam", Vector3(-31, 0.1, 30), -1, 1, 2.0],
	["mep_dong_nam", Vector3(31, 0.1, 30), 1, 1, 2.0],
	["mep_nam_tay", Vector3(-14, 0.1, 33), 0, 1, 1.6],
	["mep_nam_dong", Vector3(14, 0.1, 33), 0, 1, 1.6],
	["canh_bac_nam", Vector3(-12, 0.1, 18.6), 1, 0, 1.4],
	["cong_nam", Vector3(0, 0.1, 33.6), 0, 1, 2.4],
	["te_dan_len_lai", null, 0, -1, 3.2]
]


func _initialize() -> void:
	VIEC_ = TD
	super()
	change_scene_to_file("res://canh/hac_vuc/tien_dien/tien_dien.tscn")
