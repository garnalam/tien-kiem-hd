extends SceneTree
## Đi thử Thạch Sơn Phái: hai tầng, nhà chính, bậc lên rừng, mặt tường, cổng tây nối hai chiều.
## Godot --path . --rendering-driver vulkan --script tools/_thu_thach_son.gd -- <thu_muc_anh> [bước đầu] [bước cuối]
var gio := 0.0
var buoc := 0
var trong_buoc := 0.0
var ra := "user://"
var cuoi := 999
## [tên, chỗ đặt nhân vật (null = đứng nguyên), hướng x, hướng y (âm = lên), số giây]
const VIEC := [
	["len_bac_lon", Vector3(0, 0.1, 3), 0, -1, 3.4],
	["vao_nha", Vector3(0, 0.1, -14), 0, -1, 2.4],
	["hien_trai", Vector3(0, 0.1, -20.2), -1, 0, 2.4],
	["mep_them_tay", Vector3(-20, 0.1, -10), 0, 1, 1.8],
	["mep_them_dong", Vector3(40, 0.1, -10), 0, 1, 1.8],
	["vach_sau", Vector3(-30, 0.1, -20), 0, -1, 2.4],
	["hong_nha", Vector3(-11, 0.1, -22), 0, -1, 2.4],
	["len_rung", Vector3(18, 0.1, -24), 0, -1, 4.0],
	["ven_rung", Vector3(18, 0.1, -32), 1, 0, 1.4],
	["xuong_bac", Vector3(0, 0.1, -13), 0, 1, 3.6],
	["cua_hang", Vector3(-20.6, 0.1, 0), 0, -1, 1.8],
	["ben_bac", Vector3(8.4, 0.1, -4.4), -1, 0, 1.6],
	["chan_vach_dong", Vector3(37.4, 0.1, 0), 0, -1, 1.8],
	["duong_dong", Vector3(30, 0.1, 1.9), 1, 0, 3.0],
	["gia_riu", Vector3(-33.5, 0.1, 14), 0, -1, 1.6],
	["bo_cui", Vector3(-26, 0.1, 15), -1, 1, 2.6],
	["ruong", Vector3(-20, 0.1, 20), 0, 1, 1.8],
	["ruong_dong", Vector3(0, 0.1, 30), -1, 0, 1.8],
	["nam", Vector3(4, 0.1, 28), 0, 1, 1.8],
	["chan_tuong", Vector3(6, 0.1, 26), 1, 1, 2.6],
	["len_tuong", Vector3(19.2, 0.1, 20.6), 1, 1, 2.6],
	["tuong_mep_ngoai", Vector3(27, 0.1, 29), 0, 1, 1.8],
	["tuong_thap", Vector3(27, 0.1, 29), 1, -1, 2.2],
	["tuong_tay", Vector3(27, 0.1, 29), -1, 0, 2.2],
	["xuong_tuong", Vector3(24.7, 0.1, 29.0), -1, -1, 2.8],
	["tang_da", Vector3(13, 0.1, 20), 0, -1, 1.8],
	["quanh_da", Vector3(19, 0.1, 18), 0, -1, 2.2],
	["sau_da", Vector3(13, 0.1, 7), 0, 1, 1.6],
	["ban_an", Vector3(-5.7, 0.1, 22), 0, -1, 1.6],
	["bai_co", Vector3(26, 0.1, 14), 1, 0, 1.8],
	["cong_tay", Vector3(-38, 0.1, 1.9), -1, 0, 4.0],
	["ve_lai", null, 1, 0, 4.5]
]


func _initialize() -> void:
	var a := OS.get_cmdline_user_args()
	if a.size() > 0:
		ra = a[0].trim_suffix("/") + "/"
	if a.size() > 2:
		buoc = int(a[1])
		cuoi = int(a[2])
	change_scene_to_file("res://canh/tho/thach_son_phai/thach_son_phai.tscn")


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
