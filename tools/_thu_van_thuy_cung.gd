extends SceneTree
## Đi thử Vân Thủy Cung: bến đông, sân bia, bậc lên nền điện, cổng sắt kho, xuống hồ tập, thủy tạ, bậc nam, sang Đài Tuyển Người rồi về.
## Godot --path . --rendering-driver vulkan --script tools/_thu_van_thuy_cung.gd -- <thu_muc_anh>
var gio := 0.0
var buoc := 0
var trong_buoc := 0.0
var ra := "user://"
## [tên, chỗ đặt nhân vật (null = đứng nguyên), hướng x, hướng y (âm = lên), số giây]
const VIEC := [
	["ben_dong", Vector3(37.4, 0.1, 2.4), -1, 0, 6.0],
	["ben_dong_mep_bac", Vector3(36, 0.1, 2.4), 0, -1, 1.4],
	["san_dong", Vector3(28, 0.1, 0), 0, -1, 2.4],
	["lan_can_bac_kho", Vector3(25, 0.1, -16), 0, -1, 1.6],
	["len_bac_dien", Vector3(0, 0.1, -15.6), 0, -1, 2.6],
	["nen_dien_dong", Vector3(-17, 1.5, -21), 1, 0, 8.0],
	["cong_sat", Vector3(15, 1.5, -20.2), 1, 0, 1.4],
	["cong_sat_vao", null, 0, -1, 0.8],
	["cong_sat_vao2", null, 1, 0, 1.6],
	["nen_dien_tay", Vector3(-6, 1.5, -22), -1, 0, 3.0],
	["sau_dien", Vector3(-15, 1.5, -22), 0, -1, 2.0],
	["xuong_dien", Vector3(0, 1.5, -21), 0, 1, 2.6],
	["xuong_ho_bac", Vector3(0, 0.1, -12.6), 0, 1, 2.4],
	["duoi_ho", null, 1, 1, 2.0],
	["len_ho_nam", Vector3(-1, -1.2, -2.2), 0, 1, 3.2],
	["loi_go_tay", Vector3(-29.5, 0.1, -17), 0, -1, 3.0],
	["thuy_ta", Vector3(-29.5, 0.1, -25.6), -1, 0, 4.0],
	["cong_suong_khoa", null, -1, 0, 2.0],
	["bia_tay", Vector3(-24, 0.1, -12), -1, 1, 2.4],
	["bac_nam", Vector3(-8, 0.1, 12), 0, 1, 2.6],
	["bac_nam_cuoi", null, 1, 0, 2.0],
	["bac_nam_len", null, 0, -1, 1.6],
	["cong_dong", Vector3(38.6, 0.1, 2.4), 1, 0, 2.4],
	["dai_tuyen_toi", null, 0, 0, 1.2],
	["dai_tuyen_ve", null, -1, 0, 3.8],
	["ve_lai_cung", null, 0, 0, 1.2],
]


func _initialize() -> void:
	var a := OS.get_cmdline_user_args()
	if a.size() > 0:
		ra = a[0].trim_suffix("/") + "/"
	change_scene_to_file("res://canh/thuy/van_thuy_cung/van_thuy_cung.tscn")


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
