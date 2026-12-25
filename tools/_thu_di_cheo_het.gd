extends SceneTree
## Thử đi chéo cho mọi nhân vật: đi và cưỡi ngựa 4 hướng chéo, đánh J lúc đi chéo; in LOI khi sai hoạt ảnh / sai lật gương / chân lệch.
## Godot --path . --rendering-driver vulkan --script tools/_thu_di_cheo_het.gd -- <thư mục ảnh> [phần 0/1]
const H := [["xuong_trai", Vector2(-1, 1), "cheo_xuong", false], ["xuong_phai", Vector2(1, 1), "cheo_xuong", true],
	["len_trai", Vector2(-1, -1), "cheo_len", false], ["len_phai", Vector2(1, -1), "cheo_len", true]]
var gio := 0.0
var cho := 3.5
var nv: Node3D
var ten := []
var n := 0
var b := -1
var loi := 0
var tot := 0
var tick := 0


func _initialize() -> void:
	change_scene_to_file("res://canh/thuy/van_thuy_cung/van_thuy_cung.tscn")


func _phim(d: Vector2) -> void:
	for p in [["ui_left", d.x < 0], ["ui_right", d.x > 0], ["ui_up", d.y < 0], ["ui_down", d.y > 0]]:
		if p[1]: Input.action_press(p[0])
		else: Input.action_release(p[0])


func _bao(dung: bool, chu: String) -> void:
	if dung: tot += 1
	else:
		loi += 1
		print("LOI ", ten[n], " ", chu)


func _dat() -> void:
	nv.position = Vector3(0, 0.1, 5)
	nv.reset_physics_interpolation()


func _process(d: float) -> bool:
	gio += d
	if gio < cho or Engine.get_physics_frames() < tick: return false
	if nv != null and b == -1 and nv.trang_thai != nv.THUONG: return false      # chờ hết đòn mới đổi người (F2 trong game cũng khóa lúc đang đánh)
	if nv == null:
		nv = current_scene.find_child("NhanVat", true, false)
		var a := OS.get_cmdline_user_args()
		var ca: Array = nv.BO_HINH.keys()
		for k in ca.size():
			if a.size() < 2 or k % 2 == int(a[1]): ten.append(ca[k])
	# buoc 0-3 di, 4-7 ngua, 8 danh, 9 xet danh
	if b >= 0 and b < 8:
		var h: Array = H[b % 4]
		var sp: AnimatedSprite3D = nv.hinh_ngua if b >= 4 else nv.hinh
		_bao(nv.co_cheo and (b < 4 or nv.ngua_cheo), "chua nap hinh 8 huong")
		_bao(String(sp.animation).ends_with(h[2]) and sp.flip_h == h[3], "%s %s: %s lat=%s" % ["ngua" if b >= 4 else "chay", h[0], sp.animation, sp.flip_h])
		_bao(sp.is_playing() and sp.sprite_frames.get_frame_count(sp.animation) >= 8, "khung %s" % sp.animation)
		if b == 0 or b == 3 or b == 5 or b == 6:
			root.get_texture().get_image().get_region(Rect2i(root.size.x / 2 - 130, root.size.y / 2 - 170, 260, 260)).save_png("%s/%s_%d.png" % [OS.get_cmdline_user_args()[0], ten[n], b])
	if b == 9:
		_bao(nv.hinh_danh.visible or nv.trang_thai != 0, "danh J luc di cheo khong ra don")
	b += 1
	if b == 10:
		_phim(Vector2.ZERO); b = 0; n += 1; cho = gio + 0.2
		if n >= ten.size():
			print("XONG ", ten.size(), " nguoi, dat ", tot, ", loi ", loi); quit(); return true
		b = -1
		return false
	if b == 0:
		if nv.cuoi: nv.xuong_ngua()
		nv._nap_hinh(ten[n]); nv.bo_hinh = ten[n]
	if b == 4: nv.len_ngua()
	if b == 8: nv.xuong_ngua()
	if b == 9:
		var e := InputEventKey.new(); e.keycode = KEY_J; e.physical_keycode = KEY_J; e.pressed = true; Input.parse_input_event(e)
		var f := e.duplicate(); f.pressed = false; Input.parse_input_event.call_deferred(f); cho = gio + 0.15; return false
	_dat(); _phim(H[b % 4][1]); cho = gio + 0.28; tick = Engine.get_physics_frames() + 14
	return false
