extends SceneTree
## Đi thử Phố Bậc Thang: ba tầng, ba lượt bậc, Cổng Đá, bậc nam nối hai chiều, ba cổng khóa.
## Godot --path . --rendering-driver vulkan --script tools/_thu_cao_nguyen.gd -- <thu_muc_anh> [bước đầu] [bước cuối]
var gio := 0.0
var buoc := 0
var trong_buoc := 0.0
var ra := "user://"
var cuoi := 999
## [tên, chỗ đặt nhân vật (null = đứng nguyên), hướng x, hướng y (âm = lên), số giây]
const VIEC := [
	["qua_cong_da", Vector3(0, 0.1, 33), 0, -1, 3.2],
	["trong_cong_lech", Vector3(0, 0.1, 28.6), 1, 0, 1.2],
	["len_bac_1", Vector3(24, 0.1, 17), 0, -1, 4.6],
	["mep_tang1_tay", Vector3(-20, 0.1, 3), 0, 1, 1.6],
	["mep_tang1_dong", Vector3(10, 0.1, 4), 0, 1, 1.6],
	["hong_bac_1", Vector3(17, 0.1, 5), 1, 0, 1.6],
	["len_bac_2", Vector3(-24, 0.1, -1.5), 0, -1, 4.8],
	["mep_tang2", Vector3(4, 0.1, -14), 0, 1, 1.6],
	["len_bac_3", Vector3(25, 0.1, -18), 0, -1, 3.0],
	["xuong_bac_3", Vector3(25, 0.1, -26.5), 0, 1, 3.0],
	["xuong_bac_2", Vector3(-24, 0.1, -16), 0, 1, 4.4],
	["xuong_bac_1", Vector3(24, 0.1, 1.5), 0, 1, 4.4],
	["vach_duoi", Vector3(-28, 0.1, 12), 0, -1, 1.6],
	["nha_hang", Vector3(-1.6, 0.1, 13), 0, -1, 1.6],
	["xuong_dan", Vector3(-17, 0.1, 16.6), 0, -1, 1.6],
	["sau_xuong_dan", Vector3(-11.4, 0.1, 10), -1, 0, 1.4],
	["quan_mi", Vector3(-15.3, 0.1, -19), 0, -1, 1.6],
	["quan_tro", Vector3(10.6, 0.1, -19.6), 0, -1, 1.6],
	["canh_quan_tro", Vector3(2.4, 0.1, -24), 1, 0, 1.4],
	["lo_ren", Vector3(6, 0.1, -2), 0, -1, 1.6],
	["coi_da", Vector3(20.4, 0.1, -1.5), 0, -1, 1.6],
	["bon_cay", Vector3(-11, 0.1, 0.5), 0, -1, 1.6],
	["bao_ke", Vector3(-35, 0.1, -3), 0, -1, 1.6],
	["goc_tay_nam", Vector3(-40, 0.1, 24), -1, 1, 1.8],
	["goc_dong_nam", Vector3(40, 0.1, 22), 1, 1, 1.8],
	["goc_tay_bac", Vector3(-38, 0.1, -24), -1, -1, 1.8],
	["goc_dong_bac", Vector3(39, 0.1, -20), 1, -1, 1.8],
	["ngoai_tay", Vector3(-3, 0.1, 32.6), -1, 0, 3.0],
	["ngoai_mep", Vector3(-12, 0.1, 33), 0, 1, 1.4],
	["cong_dong", Vector3(39, 0.1, 0.4), 1, 0, 1.8],
	["cong_tay", Vector3(-39, 0.1, 0.4), -1, 0, 1.8],
	["xuong_nam", Vector3(0, 0.1, 33.4), 0, 1, 3.6],
	["sang_dai_tuyen", null, 0, 1, 2.6],
	["quay_lai_cong", null, 0, -1, 3.4],
	["ve_pho", null, 0, -1, 3.0]
]


func _initialize() -> void:
	var a := OS.get_cmdline_user_args()
	if a.size() > 0:
		ra = a[0].trim_suffix("/") + "/"
	if a.size() > 2:
		buoc = int(a[1])
		cuoi = int(a[2])
	change_scene_to_file("res://canh/tho/pho_bac_thang/pho_bac_thang.tscn")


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
