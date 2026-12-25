extends SceneTree
## Đi thử Hoàng Thổ Cung: bậc nam, điện chính, hai gian, đỉnh kê, giá khánh, vườn đá, các mép; cổng Phố Bậc Thang hai chiều.
## Godot --path . --rendering-driver vulkan --script tools/_thu_hoang_cung.gd -- <thu_muc_anh> [bước đầu] [bước cuối]
var gio := 0.0
var buoc := 0
var trong_buoc := 0.0
var ra := "user://"
var cuoi := 999
## [tên, chỗ đặt nhân vật (null = đứng nguyên), hướng x, hướng y (âm = lên), số giây]
const VIEC := [
	["len_bac_nam", Vector3(0, 0.1, 30), 0, -1, 3.4],
	["xuong_bac_nam", Vector3(0, 0.1, 16), 0, 1, 2.6],
	["dinh_tu_nam", Vector3(0, 0.1, 12), 0, -1, 1.8],
	["dinh_tu_tay", Vector3(-7, 0.1, 4.4), 1, 0, 1.6],
	["dinh_tu_bac", Vector3(0, 0.1, -2.6), 0, 1, 1.6],
	["len_dien", Vector3(0, 0.1, -3.6), 0, -1, 3.4],
	["ghe_tay", Vector3(-4.9, 0.1, -10.6), 0, -1, 1.4],
	["ghe_dong", Vector3(4.9, 0.1, -10.6), 0, -1, 1.4],
	["hien_tay", Vector3(-6, 0.1, -10), -1, 0, 2.6],
	["hien_dong", Vector3(6, 0.1, -10), 1, 0, 2.6],
	["mep_hien_tay", Vector3(-9, 0.1, -10), 0, 1, 1.4],
	["mep_hien_dong", Vector3(9, 0.1, -10), 0, 1, 1.4],
	["goc_hien_tay", Vector3(-14.2, 0.1, -10), 0, -1, 2.0],
	["goc_hien_dong", Vector3(14.2, 0.1, -10), 0, -1, 2.0],
	["nen_dien_tu_duoi", Vector3(-8, 0.1, -5), 0, -1, 1.4],
	["vao_gian_riu", Vector3(-20, 0.1, 4.2), -1, 0, 3.4],
	["ra_gian_riu", Vector3(-29, 0.1, 4.4), 1, 0, 2.6],
	["gian_riu_mep_nam", Vector3(-31, 0.1, 5), 0, 1, 1.2],
	["gian_riu_truoc", Vector3(-31, 0.1, 8.5), 0, -1, 1.2],
	["vao_gian_dan", Vector3(20, 0.1, 4.2), 1, 0, 3.4],
	["ra_gian_dan", Vector3(29, 0.1, 4.4), -1, 0, 2.6],
	["gian_dan_mep_nam", Vector3(31, 0.1, 5), 0, 1, 1.2],
	["gian_dan_truoc", Vector3(31, 0.1, 8.5), 0, -1, 1.2],
	["sau_gian_riu", Vector3(-31, 0.1, -6), 0, 1, 1.4],
	["sau_gian_dan", Vector3(31, 0.1, -6), 0, 1, 1.4],
	["khanh", Vector3(20.6, 0.1, -10), 0, -1, 1.6],
	["sau_khanh", Vector3(27, 0.1, -17.4), -1, 0, 2.6],
	["vuon_da", Vector3(-26.8, 0.1, -13), 0, -1, 2.0],
	["goc_tay_bac", Vector3(-34, 0.1, -14), -1, -1, 2.4],
	["goc_dong_bac", Vector3(34, 0.1, -14), 1, -1, 2.4],
	["ngach_tay", Vector3(-38.4, 0.1, -4), 0, 1, 3.0],
	["ngach_dong", Vector3(38.4, 0.1, -4), 0, 1, 3.0],
	["bo_ruong_tay", Vector3(-33, 0.1, 8.2), 0, 1, 1.0],
	["bo_ruong_dong", Vector3(33, 0.1, 8.2), 0, 1, 1.0],
	["goc_nam_tay", Vector3(-22, 0.1, 14.6), -1, 1, 1.8],
	["goc_nam_dong", Vector3(22, 0.1, 14.6), 1, 1, 1.8],
	["mep_nam", Vector3(10, 0.1, 16), 0, 1, 1.4],
	["bon_cay", Vector3(-12.4, 0.1, -1), 0, -1, 1.4],
	["cong_nam", Vector3(0, 0.1, 31), 0, 1, 2.4],
	["o_pho", null, 0, 1, 1.4],
	["quay_lai", null, 0, -1, 3.0],
	["ve_cung", null, 0, -1, 2.6]
]


func _initialize() -> void:
	var a := OS.get_cmdline_user_args()
	if a.size() > 0:
		ra = a[0].trim_suffix("/") + "/"
	if a.size() > 2:
		buoc = int(a[1])
		cuoi = int(a[2])
	change_scene_to_file("res://canh/tho/hoang_tho_cung/hoang_tho_cung.tscn")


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
