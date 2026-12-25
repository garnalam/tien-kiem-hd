extends SceneTree
## Đi thử map Kim 01 Đài Tuyển Người: lên bậc nam, đứng trên đài, xuống bậc tây, đâm khán đài, ra cổng tây.
## In vị trí + độ cao mỗi 0.5 giây, chụp ảnh vào thư mục truyền sau "--" (mặc định user://).
## Godot --path . --rendering-driver vulkan --script tools/_thu_dai_tuyen.gd -- <thu_muc_anh>
var gio := 0.0
var buoc := 0
var dem := 0
var nv: Node3D
var ra := "user://"
## [giây bắt đầu, hướng x, hướng y (âm = lên), chụp?]
const LICH := [[2.0, 0, 0, "dau"], [2.5, 0, -1, ""], [6.5, 0, 0, "tren_dai"], [7.5, -1, 0, ""], [9.6, 0, 0, "xuong_tay"],
		[10.0, -1, 0, ""], [12.5, 0, 0, "dam_khan_dai"], [13.0, 0, 1, ""], [15.5, -1, 0, ""], [19.5, 0, 0, "cong_tay"],
		[20.5, 1, -1, ""], [25.0, 0, 0, "lo_ren"], [25.5, 0, 0, "het"]]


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
	if nv == null and current_scene:
		nv = current_scene.get_node_or_null("NhanVat")
	if buoc < LICH.size() and gio >= LICH[buoc][0]:
		var l: Array = LICH[buoc]
		_bam(l[1], l[2])
		if l[3] != "":
			root.get_texture().get_image().save_png(ra + "dtn_%s.png" % l[3])
			if nv:
				print("CHUP ", l[3], " vi tri ", nv.position.snapped(Vector3(0.01, 0.01, 0.01)))
		buoc += 1
	if nv and gio >= dem * 0.5 + 2.0:
		print("t=%.1f  x=%.2f y=%.2f z=%.2f" % [gio, nv.position.x, nv.position.y, nv.position.z])
		dem += 1
	return buoc >= LICH.size()
