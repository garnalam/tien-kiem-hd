extends SceneTree
## Đi thử Phố Rèn Kiếm: vào từ cổng tây Đài Tuyển Người, đâm thử từng vật cản / cổng khóa, rồi về lại qua lối đông.
## Godot --path . --rendering-driver vulkan --script tools/_thu_pho_ren.gd -- <thu_muc_anh>
var gio := 0.0
var buoc := 0
var trong_buoc := 0.0
var ra := "user://"
## [tên, chỗ đặt nhân vật (null = đứng nguyên), hướng x, hướng y (âm = lên), số giây]
const VIEC := [
	["qua_cong_tay_dtn", Vector3(-20.0, 0, 5.3), -1, 0, 3.0],
	["di_vao_san", null, -1, 0, 2.5],
	["dam_xuong_tay", Vector3(-12.0, 0, -2.0), 0, -1, 2.0],
	["dam_xuong_dong", Vector3(15.5, 0, -2.0), 0, -1, 2.0],
	["dam_tho_ren", Vector3(-9.6, 0, -2.0), 0, -1, 2.0],
	["dam_sap_kiem", Vector3(-8.4, 0, 4.0), 0, 1, 2.0],
	["cong_tay_khoa", Vector3(-19.5, 0, 0.6), -1, 0, 4.0],
	["cong_tay_cheo", Vector3(-20.5, 0, 2.0), -1, -1, 4.0],
	["lan_can_tay", Vector3(-23.6, 0, 7.8), -1, 0, 2.0],
	["canh_cong_tay", Vector3(-22.6, 0, 3.4), -1, 0, 2.0],
	["lan_can_tay_nam", Vector3(-14.5, 0, 5.4), 0, 1, 2.0],
	["rao_go_nam", Vector3(-0.8, 0, 9.0), 0, 1, 2.0],
	["leu_ren", Vector3(14.0, 0, 5.0), 0, 1, 2.0],
	["tuong_dong", Vector3(20.0, 0, -5.0), 1, 0, 2.0],
	["ve_dai_tuyen", Vector3(21.0, 0, 2.5), 1, 0, 4.0],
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
