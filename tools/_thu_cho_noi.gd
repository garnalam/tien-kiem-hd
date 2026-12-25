extends SceneTree
## Đi thử Chợ Nổi: sàn bát giác, bốn cầu, sàn trà lâu, sáu thuyền hàng, cầu phao, bến đò, hai cổng, sang Phố Kênh rồi về.
## Godot --path . --rendering-driver vulkan --script tools/_thu_cho_noi.gd -- <thu_muc_anh>
var gio := 0.0
var buoc := 0
var trong_buoc := 0.0
var ra := "user://"
## [tên, chỗ đặt nhân vật (null = đứng nguyên), hướng x, hướng y (âm = lên), số giây]
const VIEC := [
	["cau_dong_bac", Vector3(34, 0.1, -1), -1, -1, 2.0],
	["cau_dong_nam", Vector3(26, 0.1, -1), 0, 1, 1.4],
	["mua_ca", Vector3(20.6, 0.1, -1), 0, -1, 1.6],
	["san_dong_bac", Vector3(6, 0.1, -2), 1, -1, 2.4],
	["san_dong_nam", Vector3(6, 0.1, 2), 1, 1, 2.4],
	["san_tay_nam", Vector3(-6, 0.1, 2), -1, 1, 2.4],
	["san_tay_bac", Vector3(-5, 0.1, -3), -1, -1, 2.4],
	["giua_san", Vector3(0, 0.1, 4), 0, -1, 1.8],
	["len_tra_lau", Vector3(0, 0.1, -11), 0, -1, 2.6],
	["vao_hien", null, 0, -1, 1.2],
	["san_tra_tay", Vector3(-4, 0.6, -19.5), -1, 0, 2.2],
	["lan_can_tra", Vector3(-8, 0.6, -19), 0, 1, 1.2],
	["san_tra_dong", Vector3(1, 0.6, -19.7), 1, 0, 2.6],
	["goc_dong_tra", null, 1, 1, 1.6],
	["xuong_bac", Vector3(0, 0.6, -18.6), 0, 1, 2.2],
	["loi_bac_mep", Vector3(0, 0.1, -13), 1, 0, 1.4],
	["mua_qua", Vector3(-20.6, 0.1, -1), 0, -1, 1.6],
	["cau_phao_tay", Vector3(-32, 0.1, 0), 0, 1, 3.0],
	["cau_phao_tay_goc", null, 1, 1, 2.0],
	["mua_gom", Vector3(-23.4, 0.1, 13.6), 0, -1, 1.2],
	["cau_phao_tay_cut", Vector3(-20, 0.1, 13.8), 1, 0, 1.4],
	["loi_nam", Vector3(0, 0.1, 8), 0, 1, 3.0],
	["ben_mep", Vector3(0, 0.1, 22), 0, 1, 1.6],
	["ben_tay", Vector3(0, 0.1, 22.6), -1, 0, 1.6],
	["mua_gia_vi", Vector3(-5, 0.1, 20.4), -1, 0, 1.6],
	["cau_phao_nam_cut", Vector3(-13, 0.1, 21.2), -1, 0, 1.4],
	["mua_den", Vector3(10.6, 0.1, 20.4), 0, -1, 1.2],
	["cau_phao_dong", Vector3(32, 0.1, 1), 0, 1, 3.0],
	["mua_vai", Vector3(23.4, 0.1, 13.6), 0, -1, 1.2],
	["cong_tay_khoa", Vector3(-37.6, 0.1, -1), -1, 0, 1.8],
	["cong_dong", Vector3(38.4, 0.1, -1), 1, 0, 2.4],
	["pho_kenh_toi", null, 0, 0, 1.2],
	["pho_kenh_ve", null, -1, 0, 3.0],
	["ve_lai_cho", null, 0, 0, 1.2],
]


func _initialize() -> void:
	var a := OS.get_cmdline_user_args()
	if a.size() > 0:
		ra = a[0].trim_suffix("/") + "/"
	change_scene_to_file("res://canh/thuy/cho_noi/cho_noi.tscn")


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
