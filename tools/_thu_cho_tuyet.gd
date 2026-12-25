extends SceneTree
## Đi thử Chợ Tuyết: vào từ cổng đông Đài Tuyển Người, đâm thử từng vật cản / cổng khóa, rồi về lại qua lối tây.
## Godot --path . --rendering-driver vulkan --script tools/_thu_cho_tuyet.gd -- <thu_muc_anh>
var gio := 0.0
var buoc := 0
var trong_buoc := 0.0
var ra := "user://"
## [tên, chỗ đặt nhân vật (null = đứng nguyên), hướng x, hướng y (âm = lên), số giây]
const VIEC := [
	["qua_cong_dong_dtn", Vector3(20.0, 0, 5.3), 1, 0, 3.0],
	["di_vao_cho", null, 1, 0, 2.5],
	["dam_nha_lon_tay", Vector3(-11.0, 0, -6.0), 0, -1, 2.0],
	["dam_nha_lon_dong", Vector3(11.0, 0, -6.0), 0, -1, 2.0],
	["dam_nha_nho_tay", Vector3(-19.5, 0, -6.0), 0, -1, 2.0],
	["dam_nha_nho_dong", Vector3(19.0, 0, -6.0), 0, -1, 2.0],
	["cong_dong_khoa", Vector3(19.5, 0, -6.0), 1, 0, 4.0],
	["cong_dong_cheo", Vector3(21.0, 0, -4.4), 1, -1, 4.0],
	["cong_dong_sat_tuong", Vector3(22.0, 0, -1.8), 1, 0, 3.0],
	["khe_cong_dong_nam", Vector3(24.6, 0, -3.0), 1, 1, 3.0],
	["khe_cong_dong_bac", Vector3(22.6, 0, -9.0), 1, -1, 3.0],
	["dam_sap_sat", Vector3(-9.4, 0, 5.6), 0, -1, 2.0],
	["dam_sap_thit", Vector3(9.6, 0, -4.0), 0, 1, 2.0],
	["dam_sap_an", Vector3(-17.6, 0, 7.2), 0, 1, 2.0],
	["dam_ngua", Vector3(8.4, 0, 12.0), 0, -1, 2.0],
	["dam_nguoi_ban_da", Vector3(-13.6, 0, 7.4), 0, -1, 2.0],
	["tuong_nam", Vector3(0.0, 0, 10.0), 0, 1, 2.5],
	["tuong_tay", Vector3(-20.6, 0, 7.6), -1, 0, 2.0],
	["tuong_dong", Vector3(21.6, 0, 8.6), 1, 0, 2.0],
	["bo_nam_loi_tay", Vector3(-27.0, 0, -5.0), 0, 1, 1.5],
	["ve_dai_tuyen", Vector3(-22.0, 0, -6.0), -1, 0, 4.0],
]


func _initialize() -> void:
	var a := OS.get_cmdline_user_args()
	if a.size() > 0:
		ra = a[0].trim_suffix("/") + "/"
	change_scene_to_file("res://canh/kim/dai_tuyen_nguoi/dai_tuyen_nguoi.tscn")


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
