extends SceneTree
## Đi thử Chợ Sa Mạc: ba cổng, bảy sạp, sân lạc đà, sang Phố Đá Đỏ rồi quay lại.
## Godot --path . --rendering-driver vulkan --script tools/_thu_cho_sa_mac.gd -- <thu_muc_anh> [bước đầu] [bước cuối]
var gio := 0.0
var buoc := 0
var trong_buoc := 0.0
var ra := "user://"
var cuoi := 999
## [tên, chỗ đặt nhân vật (null = đứng nguyên), hướng x, hướng y (âm = lên), số giây]
const VIEC := [
	["vao_tu_dong", Vector3(33, 0.1, 0), -1, 0, 3.0],
	["duong_giua", null, -1, 0, 4.0],
	["ra_cong_tay", Vector3(-34, 0.1, 0), -1, 0, 3.0],
	["cong_bac_khoa", Vector3(-9, 0.1, -14), 0, -1, 4.0],
	["truoc_tham", Vector3(1.6, 0.1, -8), 0, -1, 2.0],
	["khe_tham_gia_vi", Vector3(7.4, 0.1, -9), 0, -1, 3.0],
	["truoc_den", Vector3(23, 0.1, -8), 0, -1, 2.0],
	["khe_den_dao", Vector3(28.2, 0.1, -9), 0, -1, 2.0],
	["goc_dong_bac", Vector3(38, 0.1, -7), 0, -1, 3.0],
	["sau_sap_bac", Vector3(5, 0.1, -18), 1, 0, 4.0],
	["mang_bac", Vector3(-33, 0.1, -6), 0, -1, 2.0],
	["san_bac", Vector3(-28, 0.1, -12), -1, -1, 3.0],
	["goc_tay_bac", Vector3(-37, 0.1, -15), 0, -1, 2.0],
	["sau_sap_lua", Vector3(-5.6, 0.1, 8), 0, 1, 3.0],
	["khe_lua_dua", Vector3(1.9, 0.1, 8), 0, 1, 4.0],
	["truoc_dua", Vector3(9.4, 0.1, 20), 0, -1, 2.0],
	["truoc_nuoc", Vector3(26, 0.1, 20), 0, -1, 2.0],
	["khe_nuoc", Vector3(15.6, 0.1, 9), 0, 1, 4.0],
	["san_lac_da", Vector3(-15, 0.1, 13), -1, 0, 4.0],
	["giua_yen", Vector3(-26.8, 0.1, 17), 0, 1, 3.0],
	["goc_tay_nam", Vector3(-37, 0.1, 18), 0, 1, 3.0],
	["goc_dong_nam", Vector3(36, 0.1, 16), 1, 1, 3.0],
	["mep_nam", Vector3(-12, 0.1, 23.5), 1, 0, 4.0],
	["mang_nam", Vector3(-22, 0.1, 12), 0, -1, 2.0],
	["sang_pho_da_do", Vector3(36, 0.1, 0), 1, 0, 4.6],
	["ve_cho", Vector3(-36, 0.1, 0), -1, 0, 4.8],
]


func _initialize() -> void:
	var a := OS.get_cmdline_user_args()
	if a.size() > 0:
		ra = a[0].trim_suffix("/") + "/"
	if a.size() > 2:
		buoc = int(a[1])
		cuoi = int(a[2])
	change_scene_to_file("res://canh/hoa/cho_sa_mac/cho_sa_mac.tscn")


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
