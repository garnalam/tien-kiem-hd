extends SceneTree
## Đi thử Cổng Đổ: bậc thang, vòm cổng, cánh cửa đổ, trạm gác, hai đống gạch, tháp đổ, xương quỷ, các mép, ba cổng còn khóa.
## Godot --path . --rendering-driver vulkan --script tools/_thu_cong_do.gd -- <thu_muc_anh> [bước đầu] [bước cuối]
var gio := 0.0
var buoc := 0
var trong_buoc := 0.0
var ra := "user://"
var cuoi := 999
## [tên, chỗ đặt nhân vật (null = đứng nguyên), hướng x, hướng y (âm = lên), số giây]
const VIEC := [
	["len_bac", Vector3(0, 0.1, 6), 0, -1, 4.2],
	["xuong_bac", Vector3(0, 0.1, -12), 0, 1, 4.2],
	["toi_vom", Vector3(0, 0.1, -18), 0, -1, 2.4],
	["tuong_tay_vom", Vector3(-3, 0.1, -20), -1, -1, 1.8],
	["canh_cua", Vector3(8.4, 0.1, -17.6), 0, -1, 1.6],
	["canh_cua_ben", Vector3(3.2, 0.1, -21.6), 1, 0, 1.4],
	["gio_tay", Vector3(-10.4, 0.1, -9.9), 0, -1, 1.2],
	["gio_dong", Vector3(7.6, 0.1, -12.8), 1, 0, 1.2],
	["mep_ke_tay", Vector3(-24, 0.1, -12), 0, 1, 1.4],
	["mep_ke_dong", Vector3(24, 0.1, -12), 0, 1, 1.4],
	["vao_tram", Vector3(-21.4, 0.1, -11.6), 0, -1, 1.6],
	["sau_tram", Vector3(-21.4, 0.1, -20.4), 0, 1, 1.2],
	["gia_thuong", Vector3(-29.2, 0.1, -13.4), 0, -1, 1.2],
	["lao_xep", Vector3(-32.6, 0.1, -17.6), 0, -1, 1.6],
	["dong_gach_tay", Vector3(-26, 0.1, -17.4), 0, -1, 1.8],
	["dong_gach_dong", Vector3(28, 0.1, -16.6), 0, -1, 1.8],
	["ke_moi", Vector3(19.4, 0.1, -18.2), 1, 0, 2.0],
	["goc_tay_bac", Vector3(-39.5, 0.1, -20), -1, -1, 2.0],
	["goc_dong_bac", Vector3(39.5, 0.1, -20), 1, -1, 2.0],
	["mep_dong_tren", Vector3(39, 0.1, -13), 1, 1, 1.6],
	["chan_ke_tay", Vector3(-18, 0.1, -3), 0, -1, 1.6],
	["chan_ke_dong", Vector3(18, 0.1, -4), 0, -1, 1.4],
	["ma_bac_tay", Vector3(-11, 0.1, -3), 1, 0, 1.4],
	["ma_bac_dong", Vector3(11, 0.1, -3), -1, 0, 1.4],
	["cay_tay", Vector3(-38, 0.1, 1.4), 0, -1, 1.4],
	["thap_tu_nam", Vector3(22, 0.1, 19), 0, -1, 1.6],
	["thap_tu_tay", Vector3(10.4, 0.1, 9.4), 1, 0, 1.6],
	["thap_tu_bac", Vector3(21, 0.1, -1.6), 0, 1, 1.6],
	["thap_tu_dong", Vector3(35.6, 0.1, 9), -1, 0, 1.6],
	["xuong_tu_nam", Vector3(-28, 0.1, 26), 0, -1, 1.4],
	["xuong_tu_bac", Vector3(-29.4, 0.1, 15.6), 0, 1, 1.2],
	["cong_tay", Vector3(-36, 0.1, 9), -1, 0, 2.0],
	["mep_tay_duoi", Vector3(-38, 0.1, 22), -1, 0, 1.6],
	["mep_dong", Vector3(38.6, 0.1, 12), 1, 0, 1.4],
	["goc_nam_tay", Vector3(-35, 0.1, 27), -1, 1, 2.0],
	["goc_nam_dong", Vector3(35, 0.1, 25), 1, 1, 2.0],
	["mep_nam", Vector3(14, 0.1, 30), 0, 1, 1.6],
	["cong_nam", Vector3(0, 0.1, 29), 0, 1, 1.8],
	["cong_bac", Vector3(0, 0.1, -23.4), 0, -1, 2.0]
]

var VIEC_: Array = VIEC          # tệp đi thử khác kế thừa thì thay danh sách này


func _initialize() -> void:
	var a := OS.get_cmdline_user_args()
	if a.size() > 0:
		ra = a[0].trim_suffix("/") + "/"
	if a.size() > 2:
		buoc = int(a[1])
		cuoi = int(a[2])
	change_scene_to_file("res://canh/hac_vuc/cong_do/cong_do.tscn")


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
	var v: Array = VIEC_[buoc]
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
	return buoc >= mini(cuoi, VIEC_.size())


## Đang đổi bản đồ thì chờ (mã chạy ngoài cảnh không gọi thẳng autoload được).
func ChuyenCanh_dang() -> bool:
	var c := root.get_node_or_null("ChuyenCanh")
	return c != null and c.dang
