extends SceneTree
## Đi thử Bến Cảng: ra đầu bốn cầu, vòng quanh hải đăng, bến đò, bãi cát, phố nam, đâm mép kè và bốn lối đang khóa.
## Godot --path . --rendering-driver vulkan --script tools/_thu_ben_cang.gd -- <thu_muc_anh>
var gio := 0.0
var buoc := 0
var trong_buoc := 0.0
var ra := "user://"
## [tên, chỗ đặt nhân vật (null = đứng nguyên), hướng x, hướng y (âm = lên), số giây]
const VIEC := [
	["toi_noi", Vector3(0.6, 0.1, 6.6), 0, 0, 1.0],
	["phai_ben", null, 1, 0, 3.4],
	["ra_bai_cat", Vector3(28, 0.1, 0.6), 1, 0, 2.6],
	["cong_dong_khoa", null, 1, 0, 2.2],
	["bai_len_bac", Vector3(36.4, 0.1, -1), 0, -1, 2.0],
	["bai_xuong_nam", Vector3(39.2, 0.1, 2), 0, 1, 1.6],
	["cau_4_len", Vector3(29.8, 0.1, -6), 0, -1, 4.4],
	["vao_hai_dang", null, 1, -1, 1.6],
	["quanh_hd_nam", Vector3(34, 0.1, -22.4), 1, 0, 1.6],
	["quanh_hd_dong", Vector3(37.8, 0.1, -25.4), 0, -1, 1.8],
	["quanh_hd_bac", Vector3(34, 0.1, -30.2), -1, 0, 1.8],
	["ve_cau_4", Vector3(30.4, 0.1, -25.0), 0, 1, 1.8],
	["cau_3_dau", Vector3(13, 0.1, -8), 0, -1, 4.4],
	["cau_3_mep", null, 1, 0, 1.0],
	["cau_2_bac_khoa", Vector3(-0.4, 0.1, -8), 0, -1, 5.0],
	["cau_1_dau", Vector3(-10.6, 0.1, -8), 0, -1, 4.4],
	["cau_1_mep_tay", null, -1, 0, 1.0],
	["kho_mep_bac", Vector3(8, 0.1, -5), 0, -1, 1.0],
	["nha_ben", Vector3(-29.3, 0.1, -6), 0, -1, 1.4],
	["nha_ben_tay", Vector3(-34, 0.1, -8), -1, 0, 2.4],
	["goc_tay_ben", Vector3(-28.6, 0.1, 1), -1, 1, 1.0],
	["ben_do_vao", Vector3(-28, 0.1, 3.2), -1, 0, 3.2],
	["ben_do_khoa", null, 0, 0, 1.0],
	["sap_truoc", Vector3(-20.5, 0.1, 6.8), 0, -1, 0.8],
	["sap_sau", Vector3(-21.4, 0.1, -1), 0, 1, 0.8],
	["gian_luoi", Vector3(-12.6, 0.1, 9), 0, -1, 1.0],
	["mep_nam_tay", Vector3(-20, 0.1, 8.4), 0, 1, 1.2],
	["mep_nam_dong", Vector3(20, 0.1, 8.4), 0, 1, 1.2],
	["xuong_pho", Vector3(0.6, 0.1, 9), 0, 1, 3.6],
	["mep_pho_tay", Vector3(-7, 0.1, 18.6), -1, 0, 1.0],
	["mep_pho_dong", Vector3(8, 0.1, 18.6), 1, 0, 1.0],
	["kenh_tay", Vector3(-8, 0.1, 27), -1, 0, 5.6],
	["kenh_dong", Vector3(9, 0.1, 26.6), 1, 0, 5.6],
	["kenh_dong_het", null, 1, 0, 2.0],
	["pho_nam", Vector3(0.6, 0.1, 29), 0, 1, 1.4],
	["cong_nam_khoa", null, 0, 1, 1.0],
	["dam_bon_sen", Vector3(-7, 0.1, 18), 0, -1, 1.0],
]


func _initialize() -> void:
	var a := OS.get_cmdline_user_args()
	if a.size() > 0:
		ra = a[0].trim_suffix("/") + "/"
	change_scene_to_file("res://canh/thuy/ben_cang/ben_cang.tscn")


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
