extends SceneTree
## Đi thử Đài Tuyển Người Thủy Đô: kè, nhà giám khảo, bến đò, hai nhánh vòng, đài, hai cầu, ba cổng, sang Bến Cảng rồi về.
## Godot --path . --rendering-driver vulkan --script tools/_thu_dai_tuyen_thuy.gd -- <thu_muc_anh>
var gio := 0.0
var buoc := 0
var trong_buoc := 0.0
var ra := "user://"
## [tên, chỗ đặt nhân vật (null = đứng nguyên), hướng x, hướng y (âm = lên), số giây]
const VIEC := [
	["den_noi", Vector3(0, 0.1, -31.6), 0, 0, 1.0],
	["ke_tay", Vector3(-30, 0.1, -26), -1, 0, 3.2],
	["ke_tay_mep_nam", Vector3(-32, 0.1, -25), 0, 1, 1.2],
	["sau_nha_gk", Vector3(-18, 0.1, -25.5), 0, 1, 1.2],
	["ke_bac_tay", Vector3(-20, 0.1, -33), 0, -1, 1.4],
	["ke_dong", Vector3(4, 0.1, -29.5), 1, 0, 2.4],
	["ke_dong_mep", Vector3(12.8, 0.1, -34), 1, 0, 1.2],
	["ke_dong_nam", Vector3(10, 0.1, -25), 0, 1, 1.0],
	["ke_dong_bac", Vector3(11.4, 0.1, -34), 0, -1, 1.2],
	["nen_nha_dong", Vector3(-10, 0.1, -22), 0, 1, 2.2],
	["nen_nha_mep", Vector3(-10, 0.1, -18), 1, 0, 1.0],
	["xuong_san_go", Vector3(-12, 0.1, -15.8), -1, 0, 1.6],
	["len_nha_gk", Vector3(-18, 0.1, -14), 0, -1, 1.6],
	["ban_gk", null, 0, -1, 1.0],
	["nha_gk_tay", null, -1, 0, 1.8],
	["nha_gk_mep_nam", null, 0, 1, 1.4],
	["xuong_nha_gk", Vector3(-18, 0.1, -18.2), 0, 1, 2.4],
	["ben_do", Vector3(-18, 0.1, -11.4), -1, 0, 1.6],
	["ben_do_mep", Vector3(-26, 0.1, -11.4), 0, 1, 1.0],
	["cong_tay_gan", Vector3(-26, 0.1, -9.6), -1, 0, 0.5],
	["vong_tay_vao", Vector3(-17, 0.1, -11), 0, 1, 3.0],
	["vong_tay_giua", Vector3(-20.6, 0.1, 0), 0, 1, 3.0],
	["vong_tay_mep", Vector3(-21, 0.1, 4), -1, 0, 1.0],
	["vong_tay_khan_dai", Vector3(-20.6, 0.1, 6), 1, 0, 1.0],
	["vong_tay_nam", Vector3(-14, 0.1, 19.4), 1, 1, 2.0],
	["vong_tay_vao_cau", Vector3(-8, 0.1, 22.6), 1, 0, 2.4],
	["vong_tay_trong", Vector3(-9.6, 0.1, 19.4), 0, -1, 1.0],
	["cau_bac", Vector3(0, 0.1, -20), 0, 1, 3.2],
	["cau_bac_mep", Vector3(0, 0.1, -14), 1, 0, 1.6],
	["dai_qua", null, 0, 0, 0.3],
	["dai_dong", Vector3(4, 0.1, 5), 1, 0, 2.2],
	["dai_dong_nam", Vector3(4, 0.1, 6), 1, 1, 2.0],
	["dai_tay", Vector3(-4, 0.1, 6), -1, 0, 2.2],
	["dai_bac_tay", Vector3(-4, 0.1, 4), -1, -1, 2.0],
	["dai_nam", Vector3(0, 0.1, 10), 0, 1, 3.4],
	["cau_nam_mep", Vector3(0, 0.1, 17), -1, 0, 1.4],
	["vong_dong_vao", Vector3(2, 0.1, 23), 1, 0, 2.6],
	["vong_dong_giua", Vector3(17.6, 0.1, 14.6), 1, -1, 2.0],
	["vong_dong_len", Vector3(20.8, 0.1, 6), 0, -1, 2.4],
	["vong_dong_dau", Vector3(19.6, 0.1, -6), 0, -1, 2.0],
	["vong_dong_mep", Vector3(20.8, 0.1, 2), 1, 0, 1.0],
	["vong_dong_khan_dai", Vector3(20.8, 0.1, 2), -1, 0, 1.0],
	["cau_nam_mep_dong", Vector3(0, 0.1, 30), 1, 0, 1.4],
	["cong_nam_khoa", Vector3(0, 0.1, 31), 0, 1, 1.6],
	["cong_bac", Vector3(0, 0.1, -32), 0, -1, 2.4],
	["ben_cang_toi", null, 0, 0, 1.2],
	["ben_cang_ve", null, 0, 1, 3.4],
	["ve_lai_dai", null, 0, 0, 1.2],
]


func _initialize() -> void:
	var a := OS.get_cmdline_user_args()
	if a.size() > 0:
		ra = a[0].trim_suffix("/") + "/"
	change_scene_to_file("res://canh/thuy/dai_tuyen_thuy/dai_tuyen_thuy.tscn")


func _bam(x: int, y: int) -> void:
	for t in ["ui_left", "ui_right", "ui_up", "ui_down"]:
		Input.action_release(t)
	if x < 0: Input.action_press("ui_left")
	if x > 0: Input.action_press("ui_right")
	if y < 0: Input.action_press("ui_up")
	if y > 0: Input.action_press("ui_down")


func _process(delta: float) -> bool:
	gio += delta
	if gio < 2.0:
		return false
	if ChuyenCanh_dang():
		return false
	var nv: Node3D = current_scene.get_node_or_null("NhanVat") if current_scene else null
	var v: Array = VIEC[buoc]
	if trong_buoc == 0.0 and nv:
		if v[1] != null:
			nv.position = v[1]
		_bam(v[2], v[3])
	trong_buoc += delta
	if trong_buoc >= v[4] and nv:
		root.get_texture().get_image().save_png(ra + "%s.png" % v[0])
		print("CHUP %s: %s %s" % [v[0], current_scene.name, nv.position.snapped(Vector3(0.01, 0.01, 0.01))])
		_bam(0, 0)
		buoc += 1
		trong_buoc = 0.0
	return buoc >= VIEC.size()


## Đang đổi bản đồ thì chờ (mã chạy ngoài cảnh không gọi thẳng autoload được).
func ChuyenCanh_dang() -> bool:
	var c := root.get_node_or_null("ChuyenCanh")
	return c != null and c.dang
