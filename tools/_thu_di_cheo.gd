extends SceneTree
## Thử đi chéo: giữ phím theo 8 hướng (đi bộ rồi cưỡi ngựa), in tên hoạt ảnh và chụp; thử buông phím lệch tay, thử nhân vật chưa có hình chéo.
## Godot --path . --rendering-driver vulkan --script tools/_thu_di_cheo.gd -- <thư mục ảnh> [cảnh] [x,z]
const H := {"phai": Vector2(1, 0), "xuong_phai": Vector2(1, 1), "xuong": Vector2(0, 1), "xuong_trai": Vector2(-1, 1),
	"trai": Vector2(-1, 0), "len_trai": Vector2(-1, -1), "len": Vector2(0, -1), "len_phai": Vector2(1, -1)}
var viec := []
var i := -1
var het := 0.0
var gio := 0.0
var nv: Node3D
var cho := Vector3.ZERO


func _initialize() -> void:
	var a := OS.get_cmdline_user_args()
	change_scene_to_file(a[1] if a.size() > 1 else "res://canh/thuy/van_thuy_cung/van_thuy_cung.tscn")
	for kieu in ["chay", "ngua"]:
		for h: String in H:
			viec.append([kieu, h, 0.42])


func _phim(d: Vector2) -> void:
	for p in [["ui_left", d.x < 0], ["ui_right", d.x > 0], ["ui_up", d.y < 0], ["ui_down", d.y > 0]]:
		if p[1]: Input.action_press(p[0])
		else: Input.action_release(p[0])


func _process(delta: float) -> bool:
	gio += delta
	if gio < 3.5:
		return false
	if nv == null:
		nv = get_first_node_in_group("nhan_vat")
		if nv == null:
			nv = current_scene.find_child("NhanVat", true, false)
		var a := OS.get_cmdline_user_args()
		cho = nv.position
		if a.size() > 2:
			var t := a[2].split(",")
			cho = Vector3(float(t[0]), 0.1, float(t[1]))
	het -= delta
	if het > 0.0:
		return false
	if i >= 0 and i < viec.size():
		var sp: AnimatedSprite3D = nv.hinh_ngua if nv.cuoi else nv.hinh
		print("CHEO %s %s: %s lat=%s khung=%d" % [viec[i][0], viec[i][1], sp.animation, sp.flip_h, sp.frame])
		root.get_texture().get_image().save_png("%s/cheo_%s_%s.png" % [OS.get_cmdline_user_args()[0], viec[i][0], viec[i][1]])
	i += 1
	if i < viec.size():
		nv.position = cho
		nv.reset_physics_interpolation()
		if viec[i][0] == "ngua" and not nv.cuoi:
			nv.len_ngua()
		_phim(H[viec[i][1]])
		het = viec[i][2]
		return false
	if i == viec.size():            # buông lệch tay: buông phím dọc trước, 0,05 giây sau mới buông phím ngang
		nv.xuong_ngua(); nv.position = cho; _phim(Vector2(1, 1)); het = 0.5; return false
	if i == viec.size() + 1:
		_phim(Vector2(1, 0)); het = 0.03; return false
	if i == viec.size() + 2:
		_phim(Vector2.ZERO); het = 0.6; return false
	if i == viec.size() + 3:
		print("CHEO buong lech tay: ", nv.hinh.animation, " lat=", nv.hinh.flip_h, " nhin=", nv.nhin())
		nv.co_cheo = false; _phim(Vector2(1, 1)); het = 0.4; return false
	print("CHEO nhan vat chua co hinh cheo: ", nv.hinh.animation, " lat=", nv.hinh.flip_h)
	_phim(Vector2.ZERO)
	quit()
	return true
