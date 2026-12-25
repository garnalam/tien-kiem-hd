extends SceneTree
## Đi thử Đài Tuyển Người vùng Thổ: sàn đấu, bậc đất, lầu, bậc núi, tường thành, bốn cổng.
## Godot --path . --rendering-driver vulkan --script tools/_thu_dai_tuyen_tho.gd -- <thu_muc_anh> [bước đầu] [bước cuối]
var gio := 0.0
var buoc := 0
var trong_buoc := 0.0
var ra := "user://"
var cuoi := 999
## [tên, chỗ đặt nhân vật (null = đứng nguyên), hướng x, hướng y (âm = lên), số giây]
const VIEC := [
	["vao_nam", Vector3(3, 0.1, 30), 0, -1, 2.6],
	["canh_bac_san", Vector3(-3, 0.1, 15.6), 0, -1, 2.0],
	["len_san", Vector3(3, 0.1, 16), 0, -1, 3.6],
	["mep_san_tay", Vector3(3, 0.1, 4), -1, 0, 2.6],
	["mep_san_dong", Vector3(3, 0.1, 4), 1, 0, 2.6],
	["xuong_san", Vector3(3, 0.1, 4), 0, 1, 2.8],
	["len_bac_dat", Vector3(3, 0.1, -11), 0, -1, 3.4],
	["vao_lau", Vector3(3, 0.1, -22), 0, -1, 2.6],
	["trong_lau_trai", Vector3(3, 0.1, -25.6), -1, 0, 2.4],
	["hong_lau", Vector3(-7, 0.1, -23), 0, -1, 2.6],
	["len_bac_nui", Vector3(18.6, 0.1, -19), 0, -1, 3.6],
	["ven_bac_nui", Vector3(19.4, 0.1, -25.4), 1, 0, 2.0],
	["ruong_dong", Vector3(30, 0.1, -8), 1, 0, 2.4],
	["mep_doi_dong", Vector3(34, 0.1, -3), 0, 1, 2.4],
	["cong_dong", Vector3(36, 0.1, 5.5), 1, 0, 2.6],
	["bo_dat_dong", Vector3(34, 0.1, 8), 0, 1, 2.2],
	["goc_dong_nam", Vector3(18, 0.1, 22), 1, 0, 2.8],
	["goc_tay_nam", Vector3(-20, 0.1, 21), -1, 1, 3.0],
	["chan_tuong", Vector3(-20, 0.1, 10), -1, 0, 3.0],
	["vao_khe", Vector3(-17, 0.1, -4), -1, -1, 3.0],
	["len_tuong", Vector3(-15, 0.1, -3.2), -1, 0, 4.0],
	["cua_thap", Vector3(-31, 0.1, -7), 0, -1, 2.4],
	["tuong_nam", Vector3(-31, 0.1, -3), 0, 1, 3.4],
	["tuong_mep_tay", Vector3(-33, 0.1, 6), -1, 0, 2.0],
	["tuong_mep_dong", Vector3(-34, 0.1, 12), 1, 0, 2.0],
	["tuong_cuoi", Vector3(-36, 0.1, 24), 0, 1, 3.0],
	["xuong_tuong", Vector3(-30, 0.1, -3.2), 1, 0, 4.0],
	["dau_bac_dat", Vector3(-13, 0.1, -3), 0, -1, 2.4],
	["khan_gia_tay", Vector3(-13, 0.1, -9), -1, -1, 2.4],
	["qua_trong", Vector3(16, 0.1, 1), 0, -1, 2.0],
	["gia_dan", Vector3(20.4, 0.1, 17.4), 0, -1, 2.0],
	["dau_bac_dong", Vector3(26, 0.1, 4), 0, -1, 2.2],
	["sau_ghe", Vector3(6, 0.1, -24), 0, -1, 2.6]
]


func _initialize() -> void:
	var a := OS.get_cmdline_user_args()
	if a.size() > 0:
		ra = a[0].trim_suffix("/") + "/"
	if a.size() > 2:
		buoc = int(a[1])
		cuoi = int(a[2])
	change_scene_to_file("res://canh/tho/dai_tuyen_tho/dai_tuyen_tho.tscn")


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
