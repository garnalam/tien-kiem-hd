extends SceneTree
## Đi thử Doanh Trại: qua cổng từ Đồng Tuyết và về lại, bậc đá, cổng khóa, vật cản, lối tới từng người nói chuyện.
## Godot --headless --path . --script tools/_thu_doanh_trai.gd -- <phần: 0 cổng, 1 đi lại, 2 lối tới người>
const DT := "res://canh/kim/doanh_trai/doanh_trai.tscn"
## [tên, chỗ đặt, hướng x, hướng y (âm = lên), số giây, ô phải dừng trong đó (x0, z0, x1, z1), độ cao phải tới]
const VIEC := [
	["len_bac", Vector3(0, 0, -7), 0, -1, 4.5, [-1, -22.2, 1, -18.2], 6.4],
	["tuong_sang_dong", Vector3(0, 6.4, -20), 1, 0, 3.0, [6, -21, 9.2, -19], 6.4],
	["tuong_sang_tay", Vector3(0, 6.4, -20), -1, 0, 3.0, [-9.2, -21, -6, -19], 6.4],
	["mep_tuong", Vector3(6, 6.4, -20), 0, 1, 2.0, [5, -20, 7, -17.9], 6.4],
	["xuong_bac", Vector3(0, 6.4, -19.5), 0, 1, 4.0, [-1, -12, 1, 4], 0.0],
	["ma_bac_dong", Vector3(6.4, 0, -14.6), -1, 0, 2.0, [4.4, -16, 6.4, -13], 0.0],
	["chan_tuong", Vector3(8, 0, -14), 0, -1, 2.0, [7, -18, 9, -14.5], 0.0],
	["duong_dong", Vector3(38, 0, 2.6), 1, 0, 4.0, [44, 1, 45.8, 4], 0.0],
	["thap_mat_truoc", Vector3(36.2, 0, -1), 0, -1, 2.0, [35, -3.9, 37.2, -1.4], 0.0],
	["thap_cua", Vector3(40, 0, -1), 0, -1, 2.5, [39, -6.6, 41, -4.6], 0.0],
	["thap_tuong_tay", Vector3(33, 0, 1.4), 0, -1, 2.0, [32, -0.7, 34, 1.2], 0.0],
	["thap_rao_nam", Vector3(43, 0, 3), 0, 1, 2.0, [42, 4, 44, 5.8], 0.0],
	["rao_tay", Vector3(-28, 0, 14.4), -1, 0, 2.0, [-30.2, 13, -28, 16], 0.0],
	["rao_nam", Vector3(8, 0, 23.2), 0, 1, 2.0, [7, 22, 9, 24.2], 0.0],
	["rao_dong", Vector3(29, 0, 9.4), 1, 0, 1.5, [29, 8, 30.2, 11], 0.0],
	["leu_doan_truong", Vector3(-13, 0, -3), 0, -1, 2.0, [-14, -5.2, -12, -3], 0.0],
	["nha_tay", Vector3(12, 0, 15), 0, -1, 2.0, [11, 12.4, 13, 15], 0.0],
	["noi_lon", Vector3(-17, 0, 7.4), 0, -1, 2.0, [-18, 5, -16, 7.6], 0.0],
	["hang_linh", Vector3(8.4, 0, -12.4), 1, 0, 2.0, [8, -13.4, 10.6, -11.4], 0.0],
	["choi_canh", Vector3(28.4, 0, -11), 0, -1, 2.0, [27, -13.4, 30, -11], 0.0],
]
var phan := 1
var loi := 0


func _initialize() -> void:
	var a := OS.get_cmdline_user_args()
	phan = int(a[0]) if a.size() > 0 else 1
	call([&"_cong", &"_di", &"_toi_nguoi"][phan])


func _bam(x: int, y: int) -> void:
	for t in ["ui_left", "ui_right", "ui_up", "ui_down"]:
		Input.action_release(t)
	if x < 0: Input.action_press("ui_left")
	if x > 0: Input.action_press("ui_right")
	if y < 0: Input.action_press("ui_up")
	if y > 0: Input.action_press("ui_down")


func _bao(ten: String, dung: bool, them := "") -> void:
	if not dung: loi += 1
	print("OK   " if dung else "LOI  ", ten, "  ", them)


func _cong() -> void:
	change_scene_to_file("res://canh/kim/dong_tuyet/dong_tuyet.tscn")
	await create_timer(2.0).timeout
	current_scene.get_node("NhanVat").position = Vector3(0, 0, 35)
	_bam(0, 1); await create_timer(4.0).timeout; _bam(0, 0)
	await create_timer(1.5).timeout
	var nv: Node3D = current_scene.get_node("NhanVat")
	_bao("sang Doanh Trai", current_scene.name == "DoanhTrai", "%s %s" % [current_scene.name, nv.position])
	_bam(0, -1); await create_timer(1.5).timeout; _bam(0, 0)
	_bao("vao trai di len duoc", nv.position.z < 24.0, str(nv.position))
	nv.position = Vector3(0, 0, 27); _bam(0, 1); await create_timer(4.0).timeout; _bam(0, 0); await create_timer(1.5).timeout
	_bao("ve Dong Tuyet", current_scene.name == "DongTuyet", str(current_scene.name)); print("xong, loi: ", loi); quit()


func _di() -> void:
	change_scene_to_file(DT); await create_timer(2.0).timeout
	var nv: Node3D = current_scene.get_node("NhanVat")
	current_scene.get_node("Cong/Bac").free()          # cổng bắc đã mở sang Thành Lũy: bài này chỉ thử bậc đá và mặt tường
	current_scene.get_node("Cong/Dong").free()         # cổng đông đã mở sang Tháp Thiết Vệ
	for v: Array in VIEC:
		nv.position = v[1]; await create_timer(0.1).timeout
		_bam(v[2], v[3]); await create_timer(v[4]).timeout; _bam(0, 0)
		var p := nv.position; var o: Array = v[5]
		_bao(v[0], p.x >= o[0] and p.x <= o[2] and p.z >= o[1] and p.z <= o[3] and absf(p.y - v[6]) < 0.3 and current_scene.name == "DoanhTrai", "%.1f %.1f %.1f" % [p.x, p.y, p.z])
	print("xong, loi: ", loi); quit()


## Tìm đường trên lưới từ cổng nam (hỏi va chạm thật), rồi xem ai có chỗ đứng gần để nói chuyện; mở thử lời thoại từng người.
func _toi_nguoi() -> void:
	change_scene_to_file(DT); await create_timer(2.0).timeout
	var nv: Node3D = current_scene.get_node("NhanVat"); var kg := nv.get_world_3d().direct_space_state
	var h := CylinderShape3D.new(); h.radius = 0.42; h.height = 1.2
	var q := PhysicsShapeQueryParameters3D.new(); q.shape = h; q.exclude = [nv.get_rid()]; q.collision_mask = nv.collision_mask
	var b := 0.4; var toi := {}; var cho: Array[Vector2i] = [Vector2i(0, 66)]; toi[cho[0]] = true
	var trong := func(o: Vector2i) -> bool:
		var x := o.x * b; var z := o.y * b
		if x < -30.0 or x > 38.0 or z < -21.9 or z > 31.0: return false
		q.transform = Transform3D(Basis(), Vector3(x, MatCao.cao_tai(x, z) + 0.8, z)); return kg.intersect_shape(q, 1).is_empty()
	while cho.size() > 0:
		var o: Vector2i = cho.pop_back()
		for d in [Vector2i(1, 0), Vector2i(-1, 0), Vector2i(0, 1), Vector2i(0, -1)]:
			var k: Vector2i = o + d
			if toi.has(k): continue
			if absf(MatCao.cao_tai(k.x * b, k.y * b) - MatCao.cao_tai(o.x * b, o.y * b)) > 1.0: continue
			if trong.call(k): toi[k] = true; cho.append(k)
	var LOI = load("res://ui/hoi_thoai/loi_thoai.gd")
	for n: Node3D in get_nodes_in_group("nguoi_cho"):
		var gan := 99.0
		for o: Vector2i in toi: gan = minf(gan, Vector2(o.x * b, o.y * b).distance_to(Vector2(n.position.x, n.position.z)) + absf(MatCao.cao_tai(o.x * b, o.y * b) - n.position.y))
		var l: Dictionary = LOI.cua(n); var co: bool = ResourceLoader.exists("res://ui/hoi_thoai/cd_%s.png" % l["cd"]) and l["ten"] != "Người Bán Hàng"
		if String(n.name).begins_with("LinhTap") or String(n.name) in ["LinhGacChoi", "LinhTuong0", "LinhTuong1"]:
			if not co: _bao(n.name, false, "thieu loi thoai")
			continue
		_bao(n.name, gan < 2.0 and co, "%s, cach %.1f" % [l["ten"], gan])
	print("o di toi: ", toi.size(), "; xong, loi: ", loi); quit()
