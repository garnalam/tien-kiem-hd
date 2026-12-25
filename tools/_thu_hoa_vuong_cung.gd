extends SceneTree
## Đi thử Hỏa Vương Cung: cổng nam, hai tầng nền, điện, hai hành lang, sang Đấu Trường rồi quay lại.
## Godot --path . --rendering-driver vulkan --script tools/_thu_hoa_vuong_cung.gd -- <thu_muc_anh> [bước đầu] [bước cuối]
var gio := 0.0
var buoc := 0
var trong_buoc := 0.0
var ra := "user://"
var cuoi := 999
## [tên, chỗ đặt nhân vật (null = đứng nguyên), hướng x, hướng y (âm = lên), số giây]
const VIEC := [
	["vao_tu_dau_truong_len_bac", Vector3(0, 0.1, 33), 0, -1, 3.0],
	["qua_cong_nam", null, 0, -1, 4.0],
	["vong_chao_trai", Vector3(-4.6, 0.1, 14), 0, -1, 4.0],
	["vong_chao_phai", Vector3(4.6, 0.1, 14), 0, -1, 4.0],
	["cham_chao", Vector3(0, 0.1, 13), 0, -1, 3.0],
	["bac_duoi", Vector3(0, 0.1, -6), 0, -1, 2.6],
	["bac_tren", null, 0, -1, 3.0],
	["vao_dien", null, 0, -1, 3.0],
	["cham_ban", null, 0, -1, 2.0],
	["vong_sau_ban", Vector3(-6, 0.1, -24), 0, -1, 2.0],
	["tam_ghe", Vector3(0, 0.1, -28.6), 1, 0, 3.0],
	["gian_trai", Vector3(-9.3, 0.1, -20.4), 0, -1, 3.0],
	["gian_phai", Vector3(14, 0.1, -20.4), 0, -1, 3.0],
	["xuong_bac", Vector3(0, 0.1, -20), 0, 1, 4.0],
	["mep_tang_mot_trai", Vector3(-20, 0.1, -15), 0, 1, 2.5],
	["mep_tang_mot_tay", Vector3(-23, 0.1, -20), -1, 0, 2.5],
	["mep_tang_hai", Vector3(12, 0.1, -20), 0, 1, 2.5],
	["goc_tay_bac", Vector3(-32, 0.1, -16), 0, -1, 4.0],
	["goc_dong_bac", Vector3(36, 0.1, -16), 0, -1, 4.0],
	["chan_tang_mot", Vector3(-16, 0.1, -9), 0, -1, 2.0],
	["vao_hanh_lang_trai", Vector3(-28, 0.1, 1.2), -1, 0, 3.0],
	["doc_hanh_lang_trai", Vector3(-34, 0.1, -10), 0, 1, 5.0],
	["vao_hanh_lang_phai", Vector3(28, 0.1, 7), 1, 0, 3.0],
	["doc_hanh_lang_phai", Vector3(34, 0.1, 16), 0, -1, 5.0],
	["ria_san_trai", Vector3(-25, 0.1, 20), 0, -1, 4.0],
	["ria_san_phai", Vector3(25, 0.1, 20), 0, -1, 4.0],
	["goc_nam_trai", Vector3(-34, 0.1, 20), 0, 1, 2.5],
	["goc_nam_phai", Vector3(20, 0.1, 20), 1, 1, 3.0],
	["ngoai_cong_trai", Vector3(-3, 0.1, 33), -1, 0, 3.0],
	["ngoai_cong_phai", Vector3(3, 0.1, 33), 1, 0, 3.0],
	["ngoai_cong_len", Vector3(12, 0.1, 34), 0, -1, 2.5],
	["sang_dau_truong", Vector3(0, 0.1, 33), 0, 1, 4.6],
	["ve_cung", Vector3(0, 0.1, -18), 0, -1, 4.8],
	["qua_su_gia_nuoc", Vector3(10, 0.1, -13.5), 1, 0, 3.0],
	["qua_nguoi_tu_do", Vector3(-17.5, 0.1, -5.6), 1, 0, 3.0],
	["sau_nguoi_tu_do", Vector3(-17.5, 0.1, -10.2), 1, 0, 3.0]
]


func _initialize() -> void:
	var a := OS.get_cmdline_user_args()
	if a.size() > 0:
		ra = a[0].trim_suffix("/") + "/"
	if a.size() > 2:
		buoc = int(a[1])
		cuoi = int(a[2])
	change_scene_to_file("res://canh/hoa/hoa_vuong_cung/hoa_vuong_cung.tscn")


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
