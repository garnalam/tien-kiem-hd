extends SceneTree
## Đi thử Phố Kênh: phố bắc, ba bậc nước, ba cầu, đảo soát thuyền, vòng hồ, vườn, bốn cổng, sang Đài Tuyển Người rồi về.
## Godot --path . --rendering-driver vulkan --script tools/_thu_pho_kenh.gd -- <thu_muc_anh>
var gio := 0.0
var buoc := 0
var trong_buoc := 0.0
var ra := "user://"
## [tên, chỗ đặt nhân vật (null = đứng nguyên), hướng x, hướng y (âm = lên), số giây]
const VIEC := [
	["duong_bac", Vector3(0, 0.1, -28), 0, 1, 3.0],
	["vuon_bac", Vector3(0, 0.1, -22), 1, 0, 1.6],
	["tiem_den", Vector3(-14, 0.1, -14), 0, -1, 1.8],
	["ban_tra", Vector3(13.6, 0.1, -13), 0, -1, 1.8],
	["tiem_thuoc", Vector3(27, 0.1, -12), 0, -1, 1.6],
	["lan_can_bac", Vector3(-6, 0.1, -13), 0, 1, 1.8],
	["bac0_xuong", Vector3(-9.6, 0.1, -13), 0, 1, 2.6],
	["bac0_len", null, 0, -1, 2.4],
	["bac1_xuong", Vector3(14.6, 0.1, -11), 0, 1, 2.6],
	["bac1_len", null, 0, -1, 2.6],
	["bac2_xuong", Vector3(-18.6, 0.1, 10.4), 1, -1, 2.0],
	["bac2_len", null, -1, 1, 2.2],
	["cau_tay_len", Vector3(-36, 0.1, -15), 1, 0, 1.8],
	["cau_tay_qua", null, 1, 0, 2.6],
	["cau_tay_mep_nam", Vector3(-26.9, 2, -15), 0, 1, 1.2],
	["cau_tay_mep_bac", Vector3(-28, 2, -16), 0, -1, 1.2],
	["cong_tay", Vector3(-38, 0.1, -13), -1, 0, 2.4],
	["cho_noi_toi", null, 0, 0, 1.2],
	["cho_noi_ve", null, 1, 0, 3.4],
	["ve_pho_tu_cho", null, 0, 0, 1.2],
	["bo_tay_xuong", Vector3(-31, 0.1, -9), 0, 1, 2.2],
	["bo_tay_vuon", Vector3(-27, 0.1, 2), -1, 0, 1.6],
	["vong_nam_tay", Vector3(-17, 0.1, 13), 1, 1, 2.0],
	["vong_nam_lan_can", Vector3(-8, 0.1, 15), 0, -1, 1.6],
	["cau_nho", Vector3(0, 0.1, 15), 0, -1, 2.6],
	["cau_nho_mep", Vector3(0, 0.1, 9), 1, 0, 1.0],
	["dao_tay", Vector3(0, 0.1, 3), -1, 0, 1.6],
	["dao_dong", Vector3(0, 0.1, 3), 1, 0, 1.8],
	["choi_len", Vector3(0, 0.1, 3), 0, -1, 1.6],
	["dao_bac", Vector3(-4, 0.1, 1), 0, -1, 1.4],
	["vong_nam_dong", Vector3(6, 0.1, 16), 1, 0, 2.6],
	["cau_dong_len", Vector3(28, 0.1, 12.5), 0, -1, 2.2],
	["cau_dong_qua", null, 0, -1, 2.6],
	["cau_dong_mep", Vector3(28, 2.4, 4), 1, 0, 1.4],
	["bo_dong", Vector3(34, 0.1, -4), 0, 1, 1.6],
	["cong_dong_khoa", Vector3(37.6, 0.1, -7), 1, 0, 1.8],
	["bo_nam_dong", Vector3(31, 0.1, 10.8), 1, 0, 1.6],
	["loi_nam_vuon", Vector3(0, 0.1, 22), -1, 0, 1.6],
	["cong_nam_khoa", Vector3(0, 0.1, 27), 0, 1, 1.8],
	["cong_bac", Vector3(0, 0.1, -29.4), 0, -1, 2.0],
	["dai_tuyen_toi", null, 0, 0, 1.2],
	["dai_tuyen_ve", null, 0, 1, 3.4],
	["ve_lai_pho", null, 0, 0, 1.2],
]


func _initialize() -> void:
	var a := OS.get_cmdline_user_args()
	if a.size() > 0:
		ra = a[0].trim_suffix("/") + "/"
	change_scene_to_file("res://canh/thuy/pho_kenh/pho_kenh.tscn")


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
