extends SceneTree
## Đi thử Xích Viêm Giáo: cửa tây, xuống lên lòng sân, điện thờ, phòng ở, bàn đá, bốn góc, sang Phố Đá Đỏ rồi quay lại.
## Godot --path . --rendering-driver vulkan --script tools/_thu_xich_viem_giao.gd -- <thu_muc_anh> [bước đầu] [bước cuối]
var gio := 0.0
var buoc := 0
var trong_buoc := 0.0
var ra := "user://"
var cuoi := 999
## [tên, chỗ đặt nhân vật (null = đứng nguyên), hướng x, hướng y (âm = lên), số giây]
const VIEC := [
	["vao_tu_cong_tay", Vector3(-40, 0.1, 5.1), 1, 0, 3.0],
	["xuong_long_tay", Vector3(-20, 0.1, 6), 1, 0, 3.4],
	["len_bac_dong", Vector3(6, 0.1, -1.6), 1, 0, 3.4],
	["xuong_bac_bac", Vector3(0, 0.1, -16), 0, 1, 2.6],
	["len_lai_bac", null, 0, -1, 3.4],
	["len_dien", Vector3(-1.4, 0.1, -17), 0, -1, 3.0],
	["vong_sau_chao", Vector3(3.4, 0.1, -24.6), 0, -1, 2.4],
	["cham_cua_da", Vector3(7.25, 0.1, -26.6), 0, -1, 2.0],
	["mep_dien", Vector3(7.4, 0.1, -24.6), 0, 1, 2.0],
	["xuong_dien", Vector3(3, 0.1, -25), 0, 1, 3.2],
	["phong_tay", Vector3(-22, 0.1, -15), -1, -1, 2.4],
	["phong_dong", Vector3(22, 0.1, -15), 1, -1, 2.4],
	["gia_tieu_tay", Vector3(-16.2, 0.1, -18), 0, -1, 2.0],
	["gia_tieu_dong", Vector3(16.2, 0.1, -18), 0, -1, 2.0],
	["ban_da", Vector3(28, 0.1, 1), 0, -1, 2.4],
	["goc_dong_bac", Vector3(27, 0.1, -9), 1, -1, 2.6],
	["goc_dong", Vector3(30, 0.1, 8), 1, 0, 2.0],
	["goc_dong_nam", Vector3(26, 0.1, 18), 1, 1, 3.0],
	["mep_nam", Vector3(0, 0.1, 24), 0, 1, 2.4],
	["goc_tay_nam", Vector3(-25, 0.1, 17), -1, 1, 3.0],
	["goc_tay_bac", Vector3(-26, 0.1, -7), -1, -1, 2.6],
	["vong_tay_doc", Vector3(-25, 0.1, 15), 0, -1, 4.4],
	["len_bac_nam", Vector3(0, 0.1, 10), 0, 1, 3.4],
	["cham_cot", Vector3(5, 0.1, 7), 0, 1, 2.0],
	["vanh_dong_doc", Vector3(23.5, 0.1, 14), 0, -1, 4.0],
	["khe_tru_tay", Vector3(-30.6, 0.1, 3), 0, -1, 2.0],
	["sang_pho_da_do", Vector3(-39, 0.1, 5.1), -1, 0, 4.4],
	["ve_xich_viem_giao", Vector3(0, 0.1, 29), 0, 1, 4.6]
]


func _initialize() -> void:
	var a := OS.get_cmdline_user_args()
	if a.size() > 0:
		ra = a[0].trim_suffix("/") + "/"
	if a.size() > 2:
		buoc = int(a[1])
		cuoi = int(a[2])
	change_scene_to_file("res://canh/hoa/xich_viem_giao/xich_viem_giao.tscn")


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
