extends SceneTree
## Đi thử Cổng Chính (Thanh Lâm thành): từ đường đông vào, qua cổng, đâm thử từng vật cản, ba cổng khóa, bốn góc.
## Godot --path . --rendering-driver vulkan --script tools/_thu_cong_chinh.gd -- <thu_muc_anh>
var gio := 0.0
var buoc := 0
var trong_buoc := 0.0
var ra := "user://"
## [tên, chỗ đặt nhân vật (null = đứng nguyên), hướng x, hướng y (âm = lên), số giây]
const VIEC := [
	["vao_tu_dong", null, -1, 0, 3.2],
	["cong_dong_khoa", Vector3(31.0, 0, 15.8), 1, 0, 1.6],
	["qua_cong", Vector3(1.6, 0, 9.0), 0, -1, 2.6],
	["trong_san", null, 0, -1, 1.0],
	["dam_cot_cong", Vector3(5.2, 0, 8.0), 0, -1, 1.5],
	["khe_cong_cay", Vector3(8.0, 0, 8.6), 0, -1, 2.0],
	["khe_cay_rao_tay", Vector3(-15.6, 0, 8.0), 0, -1, 2.2],
	["khe_cay_rao_dong", Vector3(15.6, 0, 8.0), 0, -1, 2.2],
	["dam_rao_coc", Vector3(-27.0, 0, 5.0), 0, -1, 1.6],
	["rao_coc_mep_dong", Vector3(33.4, 0, 5.4), 0, -1, 1.6],
	["sau_cay_tay", Vector3(-8.0, 0, -4.0), -1, 1, 2.0],
	["sau_cay_dong", Vector3(8.0, 0, -4.0), 1, 1, 2.0],
	["cong_chao", Vector3(0.6, 0, -8.0), 0, -1, 1.4],
	["dam_cot_chao", Vector3(4.0, 0, -8.6), 0, -1, 1.2],
	["cong_bac_khoa", Vector3(0.8, 0, -27.0), 0, -1, 1.6],
	["cong_tay_khoa", Vector3(-30.0, 0, -16.5), -1, 0, 1.6],
	["nha_tro", Vector3(-20.0, 0, -18.4), 0, -1, 1.6],
	["sau_nha_tro", Vector3(-27.4, 0, -28.6), 1, 0, 3.0],
	["nha_gac", Vector3(-21.0, 0, -3.0), 0, -1, 1.6],
	["quan_tra", Vector3(23.0, 0, -16.4), 0, -1, 1.6],
	["kho_tram", Vector3(24.0, 0, -3.0), 0, -1, 1.6],
	["gieng", Vector3(17.0, 0, -10.0), 0, -1, 1.5],
	["sap_gao", Vector3(-16.0, 0, 20.4), 0, -1, 1.6],
	["sap_rau", Vector3(17.0, 0, 25.8), 0, -1, 1.6],
	["goc_tay_nam", Vector3(-30.0, 0, 23.0), -1, 1, 2.0],
	["goc_dong_nam", Vector3(30.0, 0, 24.0), 1, 1, 2.0],
	["mep_nam", Vector3(0.0, 0, 24.0), 0, 1, 1.6],
	["goc_tay_bac", Vector3(-29.0, 0, -26.0), -1, -1, 2.0],
	["goc_dong_bac", Vector3(29.0, 0, -26.0), 1, -1, 2.0],
]


func _initialize() -> void:
	var a := OS.get_cmdline_user_args()
	if a.size() > 0:
		ra = a[0].trim_suffix("/") + "/"
	change_scene_to_file("res://canh/moc/cong_chinh/cong_chinh.tscn")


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
