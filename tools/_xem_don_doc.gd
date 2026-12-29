extends SceneTree
## Chụp trong game khung vào đòn và khung trúng của J, JJ, JJJ xuống / lên. Vạch vàng = mặt đất.
## Godot --path . --rendering-driver vulkan --script tools/_xem_don_doc.gd -- <thư mục> <tên ảnh> <người,người..>
const H := [["trai", ""], ["trai", "cheo_xuong"], ["xuong", ""], ["trai", "cheo_len"], ["len", ""]]
const KIEU := ["dung", "di", "chay", "danh", "cuoi"]
const O := Vector2i(210, 280)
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
	var n: String = ds[i / 12]
	if nv.bo_hinh != n:
		nv.trang_thai = nv.THUONG
		nv._nap_hinh(n)
	nv.huong = "xuong" if i % 12 < 6 else "len"; nv.cheo = ""
	nv.cuoi = false; nv.hinh.visible = false; nv.hinh_danh.visible = true; nv.hinh_ngua.visible = false; nv.vet.visible = false
	nv.don = i % 6 / 2
	nv._khung_danh(nv._hang_don(), nv._don_nay().trung if i % 2 == 1 else maxi(0, nv._don_nay().trung - 1), false)
	nv._chinh_huong()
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
		bang = Image.create(O.x * 12, O.y * ds.size(), false, Image.FORMAT_RGB8)
		gio = 2.0; _dat(); return false
	for x in an: if is_instance_valid(x): x.visible = false
	doi += 1
	if doi < 3: return false
	doi = 0
	var p: Vector2 = nv.get_viewport().get_camera_3d().unproject_position(nv.position)
	var im := root.get_texture().get_image(); im.convert(Image.FORMAT_RGB8)
	var g := Vector2i(i % 12 * O.x, i / 12 * O.y)
	bang.blit_rect(im, Rect2i(int(p.x) - O.x / 2, int(p.y) - O.y + 60, O.x, O.y), g)
	bang.fill_rect(Rect2i(g.x, g.y + O.y - 60, O.x, 1), Color.YELLOW)
	i += 1
	if i >= ds.size() * 12:
		bang.save_png("%s/%s.png" % [a[0], a[1]]); print("XONG"); quit(); return true
	_dat()
	return false
