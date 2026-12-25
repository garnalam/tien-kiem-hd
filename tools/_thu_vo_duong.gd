extends SceneTree
## Đi thử Võ Đường Kiếm Tông: vào từ cổng bắc Phố Rèn Kiếm, lên thềm, đâm thử từng vật cản, rồi về lại.
## Godot --path . --rendering-driver vulkan --script tools/_thu_vo_duong.gd -- <thu_muc_anh>
var gio := 0.0
var buoc := 0
var trong_buoc := 0.0
var ra := "user://"
## [tên, chỗ đặt nhân vật (null = đứng nguyên), hướng x, hướng y (âm = lên), số giây]
const VIEC := [
	["qua_cong_bac_pho_ren", Vector3(2.0, 0, -9.0), 0, -1, 3.5],
	["len_bac_nam", null, 0, -1, 3.0],
	["dam_tuong_kiem", Vector3(0.0, 0, 12.0), 0, -1, 2.5],
	["vong_tuong_kiem", Vector3(-5.6, 0, 4.0), 0, -1, 2.0],
	["len_bac_dien", Vector3(0.0, 0, -4.8), 0, -1, 2.2],
	["dam_cua_dien", null, 0, -1, 1.5],
	["them_tay", Vector3(-7.0, 2, -10.6), -1, 0, 4.0],
	["khe_dien_canh_tay", Vector3(-11.0, 2, -12.0), 0, -1, 2.0],
	["them_goc_dong", Vector3(19.0, 2, -13.0), 1, -1, 2.5],
	["nhay_lan_can", Vector3(12.0, 2, -11.0), 0, 1, 1.5],
	["vin_bac", Vector3(2.0, 0, -7.0), 1, 0, 1.5],
	["dam_gia_kiem", Vector3(-11.2, 0, -5.4), 0, -1, 1.5],
	["dam_nguoi_go", Vector3(-21.4, 0, -1.0), -1, 0, 1.5],
	["khe_nguoi_go", Vector3(-25.0, 0, -5.0), 0, 1, 3.0],
	["dam_nguoi_tap", Vector3(-13.6, 0, 6.6), 0, -1, 1.5],
	["dam_chau_lua", Vector3(11.0, 0, 14.6), 0, 1, 1.5],
	["mep_tay", Vector3(-25.0, 0, 9.4), -1, 0, 1.5],
	["mep_dong", Vector3(24.0, 0, 9.4), 1, 0, 1.5],
	["goc_tay_nam", Vector3(-25.0, 0, 17.0), -1, 1, 1.5],
	["goc_dong_nam", Vector3(25.0, 0, 17.0), 1, 1, 1.5],
	["goc_tay_bac", Vector3(-24.0, 0, -5.0), -1, -1, 2.0],
	["tuong_nam", Vector3(14.0, 0, 17.0), 0, 1, 1.5],
	["tru_cong", Vector3(5.6, 0, 17.0), 0, 1, 1.5],
	["ria_duong_nam", Vector3(0.0, 0, 27.0), 1, 0, 1.5],
	["ve_pho_ren", Vector3(0.0, 0, 27.0), 0, 1, 2.6],
	["dung_o_pho_ren", null, 0, 0, 1.5],
]


func _initialize() -> void:
	var a := OS.get_cmdline_user_args()
	if a.size() > 0:
		ra = a[0].trim_suffix("/") + "/"
	change_scene_to_file("res://canh/kim/pho_ren_kiem/pho_ren_kiem.tscn")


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
