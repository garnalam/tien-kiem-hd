extends SceneTree
## Đi thử Vân Đảo: bến đông, bậc lên gò, đình, xưởng, bãi cát, lối nam, các mép, sang Bến Cảng rồi về.
## Godot --path . --rendering-driver vulkan --script tools/_thu_van_dao.gd -- <thu_muc_anh> [bước đầu] [bước cuối]
var gio := 0.0
var buoc := 0
var trong_buoc := 0.0
var ra := "user://"
var cuoi := 999
## [tên, chỗ đặt nhân vật (null = đứng nguyên), hướng x, hướng y (âm = lên), số giây]
const VIEC := [
	["ben_dong", Vector3(36.2, -1.6, -8.5), -1, 0, 3.4],
	["len_bac_dong", null, -1, 0, 2.6],
	["mep_dong_bac", Vector3(22, 0.1, -14), 1, -1, 2.4],
	["duoi_vong", Vector3(14.3, 0.1, -18.2), 0, -1, 1.4],
	["vach_bac", Vector3(4, 0.1, -17), 0, -1, 2.0],
	["bac_da_len", Vector3(-10.6, 0.1, -8.6), -1, -1, 4.0],
	["vao_dinh", Vector3(-18.6, 2.1, -15.0), 0, -1, 1.6],
	["sau_dinh", Vector3(-8.0, 2.1, -20), 0, -1, 2.6],
	["go_tay", Vector3(-22, 2.1, -13.6), -1, 0, 3.4],
	["bac_da_xuong", Vector3(-14.4, 2.1, -16.0), 1, 1, 4.0],
	["vach_go", Vector3(-22, 0.1, -7), 0, -1, 1.6],
	["duoi_mai_xuong", Vector3(-22, 0.1, -3), -1, 0, 2.4],
	["bac_cat_xuong", Vector3(-9.6, 0.1, 6.0), -1, 1, 3.6],
	["bai_cat_nam", null, 0, 1, 3.0],
	["bai_cat_sau_thuyen", Vector3(-15.6, -1.6, 10.6), -1, -1, 2.2],
	["bac_cat_len", Vector3(-15.6, -1.6, 10.4), 1, -1, 3.6],
	["mep_nam", Vector3(4, 0.1, 13), 0, 1, 2.0],
	["mep_dong", Vector3(28, 0.1, 6), 1, 0, 2.4],
	["bac_nam", Vector3(25.4, 0.1, 12), 0, 1, 3.4],
	["loi_nam", null, 0, 1, 3.4],
	["cong_nam_khoa", null, 0, 1, 2.6],
	["bac_nam_len", Vector3(25.4, -1.4, 21), 0, -1, 3.4],
	["cong_xoay_nuoc", Vector3(36.2, -1.6, -8.5), 0, 1, 1.4],
	["cong_dong", Vector3(36.2, -1.6, -8.5), 0, -1, 1.6],
	["ben_cang_toi", null, 0, 0, 1.2],
	["ben_cang_ve", null, 0, -1, 2.0],
	["ve_lai_dao", null, 0, 0, 1.2],
]


func _initialize() -> void:
	var a := OS.get_cmdline_user_args()
	if a.size() > 0:
		ra = a[0].trim_suffix("/") + "/"
	if a.size() > 2:
		buoc = int(a[1])
		cuoi = int(a[2])
	change_scene_to_file("res://canh/thuy/van_dao/van_dao.tscn")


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
