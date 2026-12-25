extends SceneTree
## Đi thử: từ Đài Tuyển Người đi thẳng lên bắc qua cổng sang Kim Điện, lên bậc lớn tới thềm,
## đi ngang thềm, thử bước xuống mép thềm (phải bị chặn), quay về cổng nam.
## Godot --path . --rendering-driver vulkan --script tools/_thu_kim_dien.gd -- <thu_muc_anh>
var gio := 0.0
var buoc := 0
var dem := 0
var ra := "user://"
const LICH := [[2.0, 0, -1, ""], [5.0, 0, 0, "kd_toi"], [5.5, 0, -1, ""], [7.0, 0, 0, "kd_san"], [7.5, 0, -1, ""],
		[13.0, 0, 0, "kd_tren_them"], [13.5, -1, 0, ""], [16.5, 0, 1, ""], [18.0, 0, 0, "kd_mep_them"], [18.5, 1, 0, ""],
		[21.5, 0, 1, ""], [28.0, 0, 0, "kd_ve_cong"], [28.5, 0, 1, ""], [31.0, 0, 0, "kd_quay_lai"], [32.0, 0, 0, "het"]]


func _initialize() -> void:
	var a := OS.get_cmdline_user_args()
	if a.size() > 0:
		ra = a[0].trim_suffix("/") + "/"

	if "xa" in a:
		root.get_node("ChuyenCanh").goc_nhin = 2   # góc nhìn xa để xem cả sân
		ra += "xa_"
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
	if gio > 1.5 and gio - delta <= 1.5 and current_scene and current_scene.has_node("NhanVat"):
		current_scene.get_node("NhanVat").position = Vector3(0, 0, -15)   # đứng trước cổng bắc Đài Tuyển Người
	var nv: Node3D = current_scene.get_node_or_null("NhanVat") if current_scene else null
	if buoc < LICH.size() and gio >= LICH[buoc][0]:
		var l: Array = LICH[buoc]
		_bam(l[1], l[2])
		if l[3] != "":
			root.get_texture().get_image().save_png(ra + "%s.png" % l[3])
			if nv:
				print("CHUP ", l[3], " ", current_scene.name, " ", nv.position.snapped(Vector3(0.01, 0.01, 0.01)))
		buoc += 1
	if nv and gio >= dem * 1.0 + 2.0:
		print("t=%.0f %s x=%.2f y=%.2f z=%.2f" % [gio, current_scene.name, nv.position.x, nv.position.y, nv.position.z])
		dem += 1
	return buoc >= LICH.size()
