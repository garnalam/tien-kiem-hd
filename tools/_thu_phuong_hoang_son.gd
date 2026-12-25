extends SceneTree
## Đi thử Phượng Hoàng Sơn: cửa tây, đài đấu, bậc thang, nhà phái, dốc đông, sang Phố Đá Đỏ rồi quay lại.
## Godot --path . --rendering-driver vulkan --script tools/_thu_phuong_hoang_son.gd -- <thu_muc_anh> [bước đầu] [bước cuối]
var gio := 0.0
var buoc := 0
var trong_buoc := 0.0
var ra := "user://"
var cuoi := 999
## [tên, chỗ đặt nhân vật (null = đứng nguyên), hướng x, hướng y (âm = lên), số giây]
const VIEC := [
	["vao_tu_cong_tay", Vector3(-39, 0.1, 18.4), 1, 0, 3.0],
	["ria_dai_nam", Vector3(5, 0.1, 15.6), 1, 0, 3.0],
	["len_dai_bac_nam", Vector3(17.4, 0.1, 16.6), 0, -1, 3.2],
	["mep_dai_bac", null, 0, -1, 2.5],
	["mep_dai_tay", Vector3(15, 0.1, 4.7), -1, 0, 3.4],
	["mep_dai_dong", Vector3(20, 0.1, 8), 1, 0, 2.5],
	["len_bac_thang", Vector3(0, 0.1, 0), 0, -1, 3.4],
	["vao_nha", null, 0, -1, 3.0],
	["cham_ban", null, 0, -1, 1.6],
	["vong_sau_ban", Vector3(-5, 0.1, -23.4), 0, -1, 2.0],
	["gian_trai", Vector3(-11.6, 0.1, -22.8), 0, -1, 2.5],
	["gian_phai", Vector3(9.7, 0.1, -22.8), 0, -1, 2.5],
	["mep_lan_can", Vector3(-9, 0.1, -23), 0, 1, 2.0],
	["xuong_bac_nha", Vector3(0, 0.1, -22), 0, 1, 3.6],
	["mep_them_trai", Vector3(-20, 0.1, -16), 0, 1, 2.5],
	["mep_them_phai", Vector3(20, 0.1, -14.6), 0, 1, 2.0],
	["goc_them_tay", Vector3(-30, 0.1, -18), -1, -1, 3.0],
	["qua_trong", Vector3(13, 0.1, -15.6), 1, 0, 4.0],
	["toi_ban_thuoc", Vector3(23, 0.1, -22), 0, -1, 2.4],
	["len_cong_lua", Vector3(34.5, 0.1, -20), 0, -1, 3.4],
	["xuong_doc", Vector3(34.5, 0.1, -15), 0, 1, 4.4],
	["cuoi_doc", null, 0, 1, 2.0],
	["mep_doc_tay", Vector3(33, 0.1, 0), -1, 0, 2.0],
	["len_doc", Vector3(34.5, 0.1, 14), 0, -1, 4.0],
	["doc_coc", Vector3(-18, 0.1, 17), 0, -1, 4.0],
	["giua_coc", Vector3(-9, 0.1, 5.2), -1, 0, 3.4],
	["cho_mai_dao", Vector3(-23.8, 0.1, -4), 0, -1, 2.0],
	["ban_ruou", Vector3(14.4, 0.1, -3), 0, -1, 2.2],
	["khe_dai_vach", Vector3(28, 0.1, -4.4), -1, 0, 3.4],
	["goc_tay_nam", Vector3(-28, 0.1, 24), -1, 1, 3.0],
	["goc_dong_nam", Vector3(26, 0.1, 24), 1, 1, 3.0],
	["mep_nam", Vector3(0, 0.1, 26), 0, 1, 2.4],
	["chan_vach_trai", Vector3(-21.4, 0.1, -5.4), 0, -1, 2.0],
	["goc_dong", Vector3(28, 0.1, 16), 1, 0, 3.0],
	["sang_pho_da_do", Vector3(-38, 0.1, 18.4), -1, 0, 4.4],
	["ve_phuong_hoang_son", Vector3(34, 0.1, 0), 1, 0, 4.6],
	["khe_dai_doc", Vector3(27.4, 0.1, 13), 0, -1, 4.0],
	["hong_tay_dai", Vector3(3, 0.1, 4.7), 1, 0, 3.0],
	["truoc_dai_cong_tay", Vector3(-30, 0.1, 16.6), 1, 0, 4.0]
]


func _initialize() -> void:
	var a := OS.get_cmdline_user_args()
	if a.size() > 0:
		ra = a[0].trim_suffix("/") + "/"
	if a.size() > 2:
		buoc = int(a[1])
		cuoi = int(a[2])
	change_scene_to_file("res://canh/hoa/phuong_hoang_son/phuong_hoang_son.tscn")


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
