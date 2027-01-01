extends SceneTree
## Chụp cỡ nhân vật ở 5 hướng (3 hướng kia là lật gương) trong game: đứng, đi, chạy, thế vào đòn J, cưỡi ngựa. Vạch vàng = mặt đất.
## Godot --path . --rendering-driver vulkan --script tools/_xem_co_huong.gd -- <thư mục> <moi|cu> [người,người..]
const H := [["trai", ""], ["trai", "cheo_xuong"], ["xuong", ""], ["trai", "cheo_len"], ["len", ""]]
const KIEU := ["dung", "di", "chay", "danh", "cuoi"]
const O := Vector2i(170, 270)
var a := OS.get_cmdline_user_args()
var nv: Node3D
var ds := []
var i := 0
var gio := 0.0
var doi := 0
var bang: Image
var an := []


func _initialize() -> void:
	change_scene_to_file("res://canh/thuy/van_thuy_cung/van_thuy_cung.tscn")


func _dat() -> void:
	var n: String = ds[i / 25]
	var k: String = KIEU[i % 25 / 5]
	var h: Array = H[i % 5]
	if nv.bo_hinh != n:
		nv.trang_thai = nv.THUONG
		nv._nap_hinh(n)
		nv._nap_ngua() if nv.has_method("_nap_ngua") else null
	nv.huong = h[0]; nv.cheo = h[1]
	nv.hinh.flip_h = false
	nv.cuoi = k == "cuoi"
	nv.hinh.visible = k in ["dung", "di", "chay"]; nv.hinh_danh.visible = k == "danh"; nv.hinh_ngua.visible = k == "cuoi"
	nv.vet.visible = false
	var m: String = h[1] if h[1] != "" else h[0]
	if nv.hinh.visible: nv.hinh.play(k + "_" + m); nv.hinh.pause(); nv.hinh.frame = 4 if k != "dung" else 0
	if k == "danh": nv.don = 0; nv._khung_danh(nv._hang_don(), 0, nv._danh_cheo())
	if k == "cuoi": nv.hinh_ngua.play("dung_" + m); nv.hinh_ngua.pause(); nv.hinh_ngua.frame = 0
	nv._chinh_huong()
	if a[1] == "cu":
		nv.hinh.scale = Vector3(0.88, 1.05, 1.0) * nv.co_nguoi; nv.hinh_danh.scale = nv.hinh.scale
		nv.hinh.position = Vector3(0, 1.41 * nv.co_nguoi, 0); nv.hinh_danh.position = Vector3(0, nv.goc_danh, 0); nv.hinh_ngua.position.z = 0.0
	for x: Node3D in [nv.hinh, nv.hinh_danh, nv.hinh_ngua]: x.reset_physics_interpolation()


func _process(delta: float) -> bool:
	gio += delta
	if gio < 3.5: return false
	if nv == null:
		nv = current_scene.find_child("NhanVat", true, false)
		ds = a[2].split(",") if a.size() > 2 else nv.BO_HINH.keys()
		nv.position = Vector3(0, 0.1, 7); nv.reset_physics_interpolation()
		nv.set_physics_process(false)
		for x: Node3D in current_scene.find_children("*", "SpriteBase3D", true, false):      # ẩn người đứng quanh cho khỏi che
			if not nv.is_ancestor_of(x) and x.global_position.distance_to(nv.global_position) < 6.0: x.visible = false; an.append(x)
		bang = Image.create(O.x * 25, O.y * ds.size(), false, Image.FORMAT_RGB8)
		gio = 2.0; _dat(); return false
	for x in an: if is_instance_valid(x): x.visible = false
	doi += 1
	if doi < 3: return false
	doi = 0
	var p: Vector2 = nv.get_viewport().get_camera_3d().unproject_position(nv.position)
	var im := root.get_texture().get_image(); im.convert(Image.FORMAT_RGB8)
	var g := Vector2i(i % 25 * O.x, i / 25 * O.y)
	bang.blit_rect(im, Rect2i(int(p.x) - O.x / 2, int(p.y) - O.y + 30, O.x, O.y), g)
	bang.fill_rect(Rect2i(g.x, g.y + O.y - 30, O.x, 1), Color.YELLOW)
	i += 1
	if i >= ds.size() * 25:
		bang.save_png("%s/co_%s_%s.png" % [a[0], a[1], ds[0]]); print("XONG"); quit(); return true
	_dat()
	return false
