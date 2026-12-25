extends SceneTree
## Đi thử Làng Thợ Mỏ Bạc: vào từ cổng bắc Chợ Tuyết, đâm thử từng vật cản / cổng khóa, đứng chắn xe goòng, rồi về lại.
## Godot --path . --rendering-driver vulkan --script tools/_thu_lang_mo.gd -- <thu_muc_anh>
var gio := 0.0
var buoc := 0
var trong_buoc := 0.0
var ra := "user://"
## [tên, chỗ đặt nhân vật (null = đứng nguyên), hướng x, hướng y (âm = lên), số giây]
const VIEC := [
	["qua_cong_bac_cho_tuyet", Vector3(0.0, 0, -11.0), 0, -1, 3.5],
	["di_vao_lang", null, 0, -1, 3.0],
	["dam_tru_tay", Vector3(-1.5, 0, 26.2), -1, -1, 2.5],
	["dam_nha_o", Vector3(-16.4, 0, 22.2), 0, -1, 1.5],
	["dam_thot_cui", Vector3(-22.6, 0, 22.8), -1, 0, 1.5],
	["dam_quan_com", Vector3(-27.4, 0, 14.0), 0, -1, 2.5],
	["dam_lo_ren", Vector3(-17.0, 0, -1.4), 0, -1, 2.0],
	["khe_sau_nha_tay", Vector3(-34.0, 0, 18.0), 0, -1, 5.0],
	["khe_quan_lo_ren", Vector3(-24.0, 0, -1.0), -1, -1, 3.5],
	["cua_mo_khoa", Vector3(1.4, 0, -10.0), 0, -1, 3.0],
	["vach_sat_mo", Vector3(-4.6, 0, -8.6), -1, -1, 2.5],
	["khe_can_cau", Vector3(9.0, 0, -8.6), 1, -1, 3.0],
	["dam_goong_dung", Vector3(4.6, 0, -5.8), 0, -1, 2.0],
	["dam_gieng", Vector3(8.0, 0, 5.2), 0, -1, 1.5],
	["dam_bac_da", Vector3(19.6, 0, 2.4), 0, -1, 2.0],
	["dam_kho_bao", Vector3(13.4, 0, 20.4), 0, -1, 1.5],
	["dam_nha_tro", Vector3(25.0, 0, 21.4), 0, -1, 1.5],
	["sau_nha_tro", Vector3(24.0, 0, 6.0), 1, 1, 2.0],
	["duong_deo", Vector3(29.6, 0, -1.8), 1, -1, 5.0],
	["rao_deo_nam", Vector3(32.2, 0, -4.2), 1, 0, 2.5],
	["rao_deo_bac", Vector3(31.0, 0, -5.0), 0, -1, 2.5],
	["khe_be_da_rao", Vector3(27.8, 0, -1.0), 0, -1, 2.0],
	["mep_dong", Vector3(31.0, 0, 8.0), 1, 0, 2.0],
	["goc_dong_nam", Vector3(31.6, 0, 22.0), 1, 1, 2.0],
	["goc_tay_nam", Vector3(-32.6, 0, 22.2), -1, 1, 2.0],
	["tuong_nam", Vector3(11.0, 0, 22.6), 0, 1, 1.5],
	["chan_duong_goong", Vector3(0.0, 0, -8.2), 0, 0, 9.0],
	["ve_cho_tuyet", Vector3(0.0, 0, 25.0), 0, 1, 4.0],
]


func _initialize() -> void:
	var a := OS.get_cmdline_user_args()
	if a.size() > 0:
		ra = a[0].trim_suffix("/") + "/"
	change_scene_to_file("res://canh/kim/cho_tuyet/cho_tuyet.tscn")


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
