extends SceneTree
# Ghi chỗ và cỡ mọi lớp hiệu ứng so với chân người ở từng nhịp của 5 chiêu (không quái, không cửa sổ), để so trước / sau khi đổi cỡ người.
# BO=hoa_dai_dao RA=<tệp.json> godot --headless --path . -s tools/_thu_co_chieu.gd
var t := 0
var i := 0
var p0 := Vector3.ZERO
var nv: Node
var ra := {}
func _initialize() -> void:
	seed(7)
	change_scene_to_file("res://canh/trung_chau/quang_truong/quang_truong.tscn")
func _physics_process(_d: float) -> bool:
	if current_scene == null: return false
	nv = current_scene.get_node_or_null("NhanVat")
	if nv == null or nv.tran == null: return false
	var bo := OS.get_environment("BO")
	t += 1
	if t == 2 and i == 0:
		nv._nap_hinh(bo); p0 = nv.position; nv.collision_layer = 0; nv.collision_mask = 0
	for x: Node in get_nodes_in_group("quai"): x.queue_free()
	if i >= 15:
		var f := FileAccess.open(OS.get_environment("RA"), FileAccess.WRITE); f.store_string(JSON.stringify(ra)); f.close()
		print(bo, " xong"); return true
	var so := i / 3
	var h: String = ["trai", "xuong", "len"][i % 3]
	if t == 5:
		nv.position = p0; nv._doi(nv.THUONG); nv.mau = 100.0; nv.noi_luc = 100.0; nv.hoi_kn[bo] = [0.0, 0.0, 0.0, 0.0, 0.0]; nv.van = Vector3.ZERO; nv.huong = h; nv.hinh.flip_h = false
	if t == 10:
		for b in [true, false]:
			var e := InputEventKey.new(); e.physical_keycode = [KEY_1, KEY_2, KEY_3, KEY_4, KEY_5][so]; e.keycode = e.physical_keycode; e.pressed = b
			Input.parse_input_event(e)
	var c = nv.chieu_nay
	if t > 11 and is_instance_valid(c) and "lop" in c and nv.trang_thai == nv.KY_NANG and t % 3 == 0:
		var ds := []
		for s: Sprite3D in c.lop:
			if s.visible: ds.append([s.global_position.x - c.goc.x, s.global_position.y, s.global_position.z - c.goc.z, s.global_transform.basis.x.length() * s.region_rect.size.x, s.global_transform.basis.y.length() * s.region_rect.size.y])
		ra["%d_%s_%d" % [so + 1, h, t]] = {"nguoi": [nv.position.x - c.goc.x, c.cao, nv.position.z - c.goc.z], "co": nv.hinh_danh.scale.y, "khung": nv.hinh_danh.frame, "lop": ds}
	if t > [170, 200, 130, 190, 250][so]:
		if is_instance_valid(c): c.queue_free()
		t = 3; i += 1
	return false
