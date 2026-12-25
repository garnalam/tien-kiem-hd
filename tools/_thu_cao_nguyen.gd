extends SceneTree
## Đi thử Cao Nguyên Gió: hai tầng, mũi đá, sàn tròn, mép vách, cổng nam nối hai chiều, cổng tây khóa.
## Godot --path . --rendering-driver vulkan --script tools/_thu_cao_nguyen.gd -- <thu_muc_anh> [bước đầu] [bước cuối]
var gio := 0.0
var buoc := 0
var trong_buoc := 0.0
var ra := "user://"
var cuoi := 999
## [tên, chỗ đặt nhân vật (null = đứng nguyên), hướng x, hướng y (âm = lên), số giây]
const VIEC := [
	["len_bac_lon", Vector3(-7.5, 0.1, 3), 0, -1, 3.4],
	["mep_tren_tay", Vector3(-20, 0.1, -14), 0, 1, 1.6],
	["mep_tren_dong", Vector3(10, 0.1, -14), 0, 1, 1.6],
	["ra_mui_da", Vector3(14, 0.1, -24), 1, 0, 2.6],
	["mep_mui", Vector3(27, 0.1, -21.5), 1, 1, 1.8],
	["sau_ban_dan", Vector3(25.2, 0.1, -28.6), 0, 1, 1.4],
	["bac_map", Vector3(-20, 0.1, -35), 0, -1, 1.6],
	["goc_tay_bac", Vector3(-40, 0.1, -34), -1, -1, 1.8],
	["xuong_bac_lon", Vector3(-7.5, 0.1, -13), 0, 1, 3.4],
	["vach_chan", Vector3(-14, 0.1, -5), 0, -1, 1.8],
	["hong_bac", Vector3(-13, 0.1, -6), 1, 0, 1.6],
	["cua_nha_tay", Vector3(-36, 0.1, 8), 0, -1, 1.6],
	["giua_hai_nha", Vector3(-28.2, 0.1, 7), 0, -1, 2.8],
	["sau_nha", Vector3(-26, 0.1, -9), 1, 0, 2.4],
	["len_san", Vector3(-20, 0.1, 12), 1, 0, 2.4],
	["mep_dong", Vector3(17, 0.1, 10), 1, 0, 2],
	["gia_day", Vector3(17, 0.1, 9.4), 0, -1, 1.6],
	["goc_dong_nam", Vector3(18, 0.1, 22), 1, 1, 1.8],
	["mep_nam_tay", Vector3(-34, 0.1, 22), 0, 1, 1.8],
	["mep_nam_dong", Vector3(3, 0.1, 22), 0, 1, 1.8],
	["lan_bac_nam", Vector3(-7.5, 0.1, 28.5), 1, 0, 1.6],
	["cong_tay", Vector3(-38, 0.1, 12), -1, 0, 1.8],
	["xuong_bac_nam", Vector3(-7.5, 0.1, 24), 0, 1, 4.6],
	["bai_duoi_dong", Vector3(-7.5, 0.1, 40), 1, 0, 3.2],
	["bai_duoi_bac", Vector3(-20, 0.1, 37), 0, -1, 2.8],
	["bai_duoi_nam", Vector3(-20, 0.1, 40), 0, 1, 1.6],
	["cong_nam", Vector3(-22, 0.1, 38.3), -1, 0, 2.0],
	["ve_lai", null, 1, 0, 3.0],
	["di_tiep_toi_bac", null, 1, 0, 3.4],
	["len_bac_nam", Vector3(-7.5, 0.1, 38), 0, -1, 4.4]
]


func _initialize() -> void:
	var a := OS.get_cmdline_user_args()
	if a.size() > 0:
		ra = a[0].trim_suffix("/") + "/"
	if a.size() > 2:
		buoc = int(a[1])
		cuoi = int(a[2])
	change_scene_to_file("res://canh/tho/cao_nguyen_gio/cao_nguyen_gio.tscn")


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
