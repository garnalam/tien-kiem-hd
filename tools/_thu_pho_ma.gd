extends "res://tools/_thu_cong_do.gd"
## Đi thử Phố Ma: sân giếng, bốn nhà, hầm, bậc bắc, đống gạch, các mép, bốn cổng.
## Godot --path . --rendering-driver vulkan --script tools/_thu_pho_ma.gd -- <thu_muc_anh> [bước đầu] [bước cuối]
const PM := [
	["gieng_nam", Vector3(0, 0.1, 5), 0, -1, 1.4],
	["gieng_tay", Vector3(-6, 0.1, -1), 1, 0, 1.4],
	["len_bac", Vector3(0, 0.1, -20), 0, -1, 3.4],
	["xuong_bac", Vector3(0, 0.1, -32.4), 0, 1, 3.0],
	["nen_bac_tay", Vector3(-3, 0.1, -33), -1, 0, 1.6],
	["ma_bac_dong", Vector3(11, 0.1, -27), -1, 0, 1.4],
	["chan_ke", Vector3(18, 0.1, -26.6), 0, -1, 1.4],
	["xuong_ham", Vector3(-26, 0.1, -1), -1, 0, 2.6],
	["ham_len", Vector3(-35, 0.1, -1), 1, 0, 2.0],
	["canh_cong_bac", Vector3(-28.6, 0.1, -2.6), 0, -1, 1.2],
	["canh_cong_nam", Vector3(-28.6, 0.1, 0.8), 0, 1, 1.2],
	["xuong_quy", Vector3(-32, 0.1, -11.6), 0, 1, 1.2],
	["nha_hoang", Vector3(-27, 0.1, -9.6), 0, -1, 1.6],
	["sau_nha_hoang", Vector3(-18, 0.1, -22.6), -1, 0, 3.0],
	["quay_thuoc", Vector3(26, 0.1, -7.6), 0, -1, 1.6],
	["quay_thuoc_ben", Vector3(31, 0.1, -10.8), -1, 0, 1.4],
	["sau_tiem_thuoc", Vector3(17, 0.1, -22.4), 1, 0, 3.2],
	["chum_dong", Vector3(33.6, 0.1, -8), 0, -1, 1.2],
	["tho_mai", Vector3(-25.6, 0.1, 27), 0, -1, 1.4],
	["coi_da", Vector3(-28.4, 0.1, 25.6), 0, -1, 1.2],
	["sau_tiem_mai", Vector3(-34.6, 0.1, 12.0), 1, 0, 2.4],
	["ba_bua", Vector3(28.4, 0.1, 26), 0, -1, 1.4],
	["ban_bua", Vector3(26, 0.1, 25.6), 0, -1, 1.4],
	["sau_nha_bua", Vector3(34, 0.1, 12.0), -1, 0, 2.4],
	["bon_cay", Vector3(-11.4, 0.1, 27), 0, -1, 1.4],
	["cua_thanh", Vector3(-9.6, 0.1, 29), 0, 1, 1.2],
	["cong_dong", Vector3(36, 0.1, -1), 1, 0, 1.8],
	["mep_tay_bac", Vector3(-36, 0.1, -26), -1, 0, 1.6],
	["mep_dong_bac", Vector3(36, 0.1, -26.6), 1, 0, 1.6],
	["mep_tay_nam", Vector3(-36, 0.1, 15), -1, 1, 2.2],
	["mep_dong_nam", Vector3(36, 0.1, 15), 1, 1, 2.2],
	["mep_nam_tay", Vector3(-22, 0.1, 28), 0, 1, 1.4],
	["mep_nam_dong", Vector3(22, 0.1, 28), 0, 1, 1.4],
	["den_tim", Vector3(12.4, 0.1, 10), 0, -1, 1.2],
	["cong_bac", Vector3(0, 0.1, -32.6), 0, -1, 1.4],
	["cong_nam_ve", Vector3(0, 0.1, 31), 0, 1, 3.2],
	["cong_do_sang", null, 0, -1, 3.6]
]


func _initialize() -> void:
	VIEC_ = PM
	super()
	change_scene_to_file("res://canh/hac_vuc/pho_ma/pho_ma.tscn")
