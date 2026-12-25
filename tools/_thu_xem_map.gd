extends SceneTree
## Bấm chuột thật vào bản đồ nhỏ ở từng map, chụp bảng bản đồ, soát dấu nằm trong khung, rồi đóng bằng từng cách.
## Godot --path . --rendering-driver vulkan --script tools/_thu_xem_map.gd -- <thu_muc> <canh.tscn> ...
var a: PackedStringArray
var i := 1
var b := 0
var gio := 0.0
var loi := 0
var h: Node


func _initialize() -> void:
	a = OS.get_cmdline_user_args()
	change_scene_to_file(a[1])


func _tim(x: Node) -> Node:
	if x.has_method("_dau_cong"): return x
	for c in x.get_children():
		var r := _tim(c)
		if r: return r
	return null


func _bam(p: Vector2) -> void:
	p = root.get_final_transform() * p
	var m := InputEventMouseMotion.new()
	m.position = p; m.global_position = p
	Input.parse_input_event(m)
	for k in [true, false]:
		var e := InputEventMouseButton.new()
		e.button_index = MOUSE_BUTTON_LEFT; e.pressed = k; e.position = p; e.global_position = p
		Input.parse_input_event(e)


func _phim(k: Key) -> void:
	for n in [true, false]:
		var e := InputEventKey.new()
		e.physical_keycode = k; e.keycode = k; e.pressed = n
		Input.parse_input_event(e)


func _kiem(dung: bool, t: String) -> void:
	if not dung:
		loi += 1
		print("LOI ", a[i].get_file(), ": ", t)


func _process(delta: float) -> bool:
	gio += delta
	if current_scene == null: return false
	if current_scene.has_node("Cong"):
		for c in current_scene.get_node("Cong").get_children(): c.nghi = 999.0      # khóa cổng lúc thử
	if b == 0 and gio > 1.0:
		h = _tim(root)
		_bam(h._o_ban_do() + h.TAM_BD)
		b = 1; gio = 0.0
	elif b == 1 and gio > 0.4 and gio < 0.6 and h.ban_do_map.mo:      # trỏ vào một người: phải hiện tên
		var ai := get_nodes_in_group("nguoi_cho")
		if not ai.is_empty(): h.ban_do_map.chuot = h.ban_do_map.cho_tren_ban_do(ai[0].global_position + Vector3(0, 2.6, 0))
	elif b == 1 and gio > 0.7:
		var m: Control = h.ban_do_map
		_kiem(m.mo and paused, "bam ban do nho khong mo")
		if m.mo:
			var r: Rect2 = m._o_anh()
			for c in m._cong():
				_kiem(r.grow(3).has_point(m.cho_tren_ban_do(c.global_position)), "cong ra ngoai khung " + c.name)
			_kiem(r.has_point(m.cho_tren_ban_do(m.nguoi.global_position)), "nguoi choi ra ngoai khung")
			root.get_texture().get_image().save_png("%s/%s.png" % [a[0], a[i].get_file().get_basename()])
		match i % 4:
			0: _phim(KEY_ESCAPE)
			1: _bam(m._o_dong().get_center())
			2: _bam(Vector2(8, 400))
			3: _bam(m._o_the_gioi().get_center())
		b = 2; gio = 0.0
	elif b == 2 and gio > 0.4:
		_kiem(not h.ban_do_map.mo, "khong dong duoc, cach %d" % (i % 4))
		if i % 4 == 3:
			_kiem(h.the_gioi.mo and paused, "khong sang ban do the gioi")
			h.the_gioi.dong()
		_kiem(not paused, "game con dung sau khi dong")
		i += 1
		if i >= a.size():
			print("XONG ", i - 1, " map, loi ", loi)
			return true
		b = 0; gio = 0.0
		change_scene_to_file(a[i])
	return false
