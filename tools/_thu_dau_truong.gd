extends SceneTree
## Đi thử Đấu Trường: hai cổng, lên xuống võ đài, khán đài, hầm, góc tường, gốc cây.
## Godot --path . --rendering-driver vulkan --script tools/_thu_dau_truong.gd -- <thu_muc_anh> [bước đầu] [bước cuối]
var gio := 0.0
var buoc := 0
var trong_buoc := 0.0
var ra := "user://"
var cuoi := 999
## [tên, chỗ đặt nhân vật (null = đứng nguyên), hướng x, hướng y (âm = lên), số giây]
const VIEC := [
	["cong_nam_vao", Vector3(0, 0.1, 31), 0, -1, 4.6],
	["len_dai", null, 0, -1, 3.0],
	["xuong_dai_bac", null, 0, -1, 4.0],
	["vom_bac_khoa", Vector3(0, 0.1, -16), 0, -1, 2.6],
	["len_dai_cheo", Vector3(-14, 0.1, 15), 1, -1, 3.4],
	["bac_kd_tay", Vector3(-22, 0.1, -3), 0, -1, 1.6],
	["bac_kd_dong", Vector3(22, 0.1, -3), 0, -1, 1.6],
	["sau_kd_tay", Vector3(-36, 0.1, -3), 0, -1, 3.0],
	["goc_tay_bac", Vector3(-24, 0.1, -17), -1, -1, 2.4],
	["goc_dong_bac", Vector3(24, 0.1, -17), 1, -1, 2.4],
	["truoc_ham", Vector3(-30, 0.1, 20), 0, -1, 1.6],
	["sau_ham", Vector3(-30, 0.1, 8), 0, 1, 1.4],
	["tuong_nam", Vector3(-20, 0.1, 19), 0, 1, 2.0],
	["bon_cay", Vector3(28.4, 0.1, 18), 0, -1, 1.6],
	["dong_bia", Vector3(30, 0.1, 21.5), 1, 0, 2.4],
	["tuong_dong", Vector3(30, 0.1, 2), 1, 0, 2.6],
	["pho_nam_tay", Vector3(-24, 0.1, 31), -1, 0, 4.0],
	["cong_nam_khoa", Vector3(0, 0.1, 31), 0, 1, 2.4],
]


func _initialize() -> void:
	var a := OS.get_cmdline_user_args()
	if a.size() > 0:
		ra = a[0].trim_suffix("/") + "/"
	if a.size() > 2:
		buoc = int(a[1])
		cuoi = int(a[2])
	change_scene_to_file("res://canh/hoa/dau_truong/dau_truong.tscn")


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
