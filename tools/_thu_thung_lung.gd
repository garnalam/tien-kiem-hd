extends SceneTree
## Đi thử Thung Lũng Hoa: từ Đài Tuyển Người sang, xuống bậc, qua cầu, các bậc ruộng, nhà chữa bệnh, sân tập, suối, đâm kè và rào, rồi về.
## Mỗi việc có khung đích (x0, x1, z0, z1, y0, y1); ra ngoài là HONG. Tham số: phần a/b (chạy song song).
## Godot --headless --path . --script tools/_thu_thung_lung.gd -- a
var gio := 0.0
var buoc := 0
var trong_buoc := 0.0
var hong := 0
var viec: Array = []
## [tên, chỗ đặt (null = đứng nguyên), hướng x, hướng y (âm = lên), giây, đích]
const A := [
	["qua_tu_dai_tuyen", Vector3(0, 0, 25.6), 0, 1, 1.6, null],
	["toi_noi", null, 0, 0, 1.5, [-1, 1, -28, -21, 2.5, 3.4]],
	["xuong_bac_da", null, 0, 1, 2.6, [-1, 1, -18, -9, 0, 1.5]],
	["duong_truc", Vector3(0, 0, -10), 0, 1, 2.6, [-1, 1, -1, 8, 0, .3]],
	["qua_cau", Vector3(0, 0, 3.6), 0, 1, 3.0, [-1, 1, 11.8, 18, -.1, .1]],
	["len_bac_da", Vector3(0, 0, -14), 0, -1, 3.0, [-1, 1, -27, -22, 3.2, 3.4]],
	["bac_go_dat_len_1", Vector3(-13.2, 0, 2.6), 0, -1, 1.6, [-14, -12, -4, -1.6, 1.0, 1.2]],
	["bac_go_1_len_2", Vector3(-14.6, 1.1, -4.6), 0, -1, 1.6, [-16, -13, -10.7, -8.6, 2.1, 2.3]],
	["loi_tang_2_sang_tay", Vector3(-14.6, 2.2, -9.7), -1, 0, 1.6, [-24.5, -19, -10.2, -9, 2.1, 2.3]],
	["bac_go_2_len_3", Vector3(-22.6, 2.2, -11.6), 0, -1, 1.2, [-24, -21, -18, -15.2, 3.2, 3.4]],
	["tang_3_sang_rung", Vector3(-22.6, 3.3, -16.5), 0, -1, 1.6, [-24, -21, -25.4, -20, 3.2, 3.4]],
	["dam_ke_1", Vector3(-21.6, 0, 1.6), 0, -1, 1.2, [-22, -21, -1.6, .2, -.1, .1]],
	["dam_ke_xuong", Vector3(-20, 1.1, -3), 0, 1, 1.0, [-21, -19, -3, -1.6, 1.0, 1.2]],
	["len_ruong_dong", Vector3(8.6, 0, 14.1), 1, 0, 1.9, [14, 18.4, 13, 15, 1.5, 1.7]],
	["ruong_dong_xuong", Vector3(17.2, 1.6, 17.0), 0, 1, 1.2, [16, 18.4, 20, 25, .7, .9]],
	["ruong_dong_ra_nam", Vector3(17.2, .8, 24.8), 0, 1, 1.0, [16, 18.4, 27, 30.4, -.1, .1]],
]
const B := [
	["nho_vao_nha", Vector3(20, 0, -10.4), 0, -1, .8, [19, 21, -14.6, -12.4, .45, .55]],
	["trong_nha_trai", Vector3(18.6, .5, -13.8), -1, 0, 2.6, [7.4, 13, -14.4, -13.4, .45, .55]],
	["trong_nha_phai", Vector3(21, .5, -13.8), 1, 0, 2.6, [27, 32.8, -14.4, -13.4, .45, .55]],
	["dam_lan_can", Vector3(12.4, .5, -13.8), 0, 1, .8, [11.5, 13.4, -14, -13.2, .45, .55]],
	["vao_san_tap", Vector3(18.6, 0, -9.6), 0, 1, 1.6, [17.6, 19.6, -6.4, .7, -.1, .1]],
	["rao_san_nam", Vector3(17, 0, -1), 0, 1, 1.2, [16, 18, -1, 1.4, -.1, .1]],
	["duong_nhanh_nha", Vector3(3, 0, -10.8), 1, 0, 3.2, [13, 22, -11.4, -10.2, -.1, .1]],
	["xuong_suoi", Vector3(-12, 0, 4.4), 0, 1, 1.4, [-14, -10, 6.6, 12, -.4, .1]],
	["qua_suoi", null, 0, 1, 1.0, [-14, -10, 9.4, 15.6, -.4, .1]],
	["thac", Vector3(28.6, 0, 5.4), 1, -1, 1.6, [28, 34, 3.9, 5.6, -.4, .1]],
	["khoanh_moi", Vector3(-5, 0, 14.1), -1, 0, 1.4, [-11.6, -7, 13, 15, -.1, .1]],
	["quanh_luong", Vector3(-29.6, 0, 15.4), 0, 1, 2.0, [-31, -28.6, 19, 27, -.1, .1]],
	["mep_tay", Vector3(-32.4, 0, 11), -1, 0, 1.2, [-35.4, -32, 10, 12, -.4, .1]],
	["mep_nam", Vector3(10, 0, 27.4), 0, 1, 1.2, [9, 11, 27, 31, -.1, .1]],
	["go_da_khong_len", Vector3(26.6, 0, -2), 1, 0, 1.2, [26, 29, -3, -1, -.1, .1]],
	["cong_nam_khoa", Vector3(0, 0, 26), 0, 1, 1.4, [-1.5, 1.5, 23, 30.4, -.1, .1]],
	["ve_dai_tuyen", Vector3(0, 3.3, -28), 0, -1, 1.4, null],
	["toi_dai_tuyen", null, 0, 0, 1.5, null],
]


func _initialize() -> void:
	var a := OS.get_cmdline_user_args()
	viec = A if a.is_empty() or a[0] == "a" else B
	change_scene_to_file("res://canh/moc/dai_tuyen_moc/dai_tuyen_moc.tscn" if viec == A else "res://canh/moc/thung_lung_hoa/thung_lung_hoa.tscn")


func _bam(x: int, y: int) -> void:
	for t in ["ui_left", "ui_right", "ui_up", "ui_down"]:
		Input.action_release(t)
	if x < 0: Input.action_press("ui_left")
	if x > 0: Input.action_press("ui_right")
	if y < 0: Input.action_press("ui_up")
	if y > 0: Input.action_press("ui_down")


func _process(delta: float) -> bool:
	gio += delta
	var cc := root.get_node_or_null("ChuyenCanh")
	if gio < 1.5 or (cc and cc.get("dang") == true):
		return false
	var nv: Node3D = current_scene.get_node_or_null("NhanVat") if current_scene else null
	if nv == null:
		return false
	var v: Array = viec[buoc]
	if trong_buoc == 0.0:
		if v[1] != null:
			nv.position = v[1]
		_bam(v[2], v[3])
	trong_buoc += delta
	if trong_buoc >= v[4]:
		var p := nv.position
		var kq := "dat"
		if v[5] != null:
			var d: Array = v[5]
			if p.x < d[0] or p.x > d[1] or p.z < d[2] or p.z > d[3] or p.y < d[4] or p.y > d[5] or current_scene.name != &"ThungLungHoa":
				kq = "HONG"
				hong += 1
		print("%s %s: %s %s" % [kq, v[0], current_scene.name, p.snapped(Vector3(0.01, 0.01, 0.01))])
		_bam(0, 0)
		buoc += 1
		trong_buoc = 0.0
	if buoc >= viec.size():
		print("XONG, hong %d/%d" % [hong, viec.size()])
		return true
	return false
