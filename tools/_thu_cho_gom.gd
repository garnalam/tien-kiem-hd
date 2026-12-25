extends SceneTree
## Đi thử Chợ Gốm: hai tầng, bậc giữa, sáu sạp, mép tường chum, cổng tây hai chiều, cổng đông khóa.
## Godot --path . --rendering-driver vulkan --script tools/_thu_cho_gom.gd -- <thu_muc_anh> [bước đầu] [bước cuối]
var gio := 0.0
var buoc := 0
var trong_buoc := 0.0
var ra := "user://"
var cuoi := 999
## [tên, chỗ đặt nhân vật (null = đứng nguyên), hướng x, hướng y (âm = lên), số giây]
const VIEC := [
	["duong_tay", Vector3(-37, 0.1, 9), 1, 0, 5.5],
	["be_tu_nam", Vector3(0, 0.1, 18), 0, -1, 2.2],
	["be_tu_tay", Vector3(-7, 0.1, 9), 1, 0, 1.6],
	["len_bac", Vector3(0, 0.1, 3.2), 0, -1, 4.4],
	["xuong_bac", Vector3(0, 0.1, -14), 0, 1, 4.4],
	["hong_bac_tren_tay", Vector3(-9, 0.1, -9.4), 1, 0, 1.4],
	["hong_bac_tren_dong", Vector3(9, 0.1, -9.0), -1, 0, 1.4],
	["mep_tren_tay", Vector3(-13, 0.1, -10), 0, 1, 1.8],
	["mep_tren_dong", Vector3(13, 0.1, -10), 0, 1, 1.8],
	["mep_tren_tay_xa", Vector3(-38, 0.1, -10), 0, 1, 1.8],
	["mep_tren_dong_xa", Vector3(38, 0.1, -9), 0, 1, 1.8],
	["vach_duoi_tay", Vector3(-14, 0.1, 2), 0, -1, 1.8],
	["vach_duoi_dong", Vector3(14, 0.1, 2), 0, -1, 1.8],
	["vach_duoi_tay_xa", Vector3(-37, 0.1, 3), 0, -1, 1.8],
	["vach_duoi_dong_xa", Vector3(37.4, 0.1, 3), 0, -1, 1.8],
	["sap_hat", Vector3(-26.5, 0.1, 4), 0, -1, 1.6],
	["sap_chao", Vector3(26.5, 0.1, 4), 0, -1, 1.6],
	["sap_bat", Vector3(-17, 0.1, -14), 0, -1, 1.6],
	["sap_tho", Vector3(17, 0.1, -14), 0, -1, 1.6],
	["sap_vai", Vector3(-23, 0.1, 25), 0, -1, 1.4],
	["sau_sap_vai", Vector3(-23, 0.1, 15.6), 0, 1, 1.6],
	["sap_binh", Vector3(23, 0.1, 25), 0, -1, 1.4],
	["sau_sap_binh", Vector3(23, 0.1, 15.6), 0, 1, 1.6],
	["chum_nuoc", Vector3(-30.6, 0.1, -14.6), 0, 1, 1.8],
	["chum_ruou", Vector3(31.9, 0.1, -14.6), 0, 1, 1.8],
	["bon_tao", Vector3(-7.4, 0.1, -15), 0, -1, 1.8],
	["bon_hong", Vector3(7.4, 0.1, -15), 0, -1, 1.8],
	["nha_hang_tay", Vector3(-35.3, 0.1, -17), 0, -1, 1.6],
	["nha_hang_dong", Vector3(35.3, 0.1, -17), 0, -1, 1.6],
	["ban_an", Vector3(33.4, 0.1, 6), 0, -1, 1.6],
	["mep_nam", Vector3(0, 0.1, 21.6), 0, 1, 1.6],
	["goc_tay_nam", Vector3(-37, 0.1, 18), -1, 1, 1.8],
	["goc_dong_nam", Vector3(37, 0.1, 18), 1, 1, 1.8],
	["goc_nam_tay", Vector3(-30, 0.1, 24), -1, 1, 1.6],
	["goc_nam_dong", Vector3(30, 0.1, 24.4), 1, 1, 1.6],
	["goc_tay_bac", Vector3(-39, 0.1, -15), -1, -1, 1.8],
	["goc_dong_bac", Vector3(39, 0.1, -15), 1, -1, 1.8],
	["goc_tay_giua", Vector3(-40, 0.1, 5), -1, -1, 1.8],
	["goc_dong_giua", Vector3(40, 0.1, 3), 1, -1, 1.8],
	["cong_dong", Vector3(38.6, 0.1, 9), 1, 0, 1.8],
	["cong_tay", Vector3(-39, 0.1, 9), -1, 0, 3.0],
	["o_pho", null, -1, 0, 1.4],
	["quay_lai", null, 1, 0, 2.6],
	["ve_cho", null, 1, 0, 2.4]
]


func _initialize() -> void:
	var a := OS.get_cmdline_user_args()
	if a.size() > 0:
		ra = a[0].trim_suffix("/") + "/"
	if a.size() > 2:
		buoc = int(a[1])
		cuoi = int(a[2])
	change_scene_to_file("res://canh/tho/cho_gom/cho_gom.tscn")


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
	return buoc >= mini(cuoi, VIEC.size())


## Đang đổi bản đồ thì chờ (mã chạy ngoài cảnh không gọi thẳng autoload được).
func ChuyenCanh_dang() -> bool:
	var c := root.get_node_or_null("ChuyenCanh")
	return c != null and c.dang
