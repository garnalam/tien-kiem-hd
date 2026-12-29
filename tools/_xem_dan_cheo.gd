extends SceneTree
## Chụp đạn / phép của đòn thường hướng chéo: mỗi (người, đòn, hướng) một dải 6 ảnh từ lúc trúng.
## Godot --path . --rendering-driver vulkan --script tools/_xem_dan_cheo.gd -- <thư mục> <người,người..>
const H := {"xt": Vector2(-1, 1), "xp": Vector2(1, 1), "lt": Vector2(-1, -1), "lp": Vector2(1, -1)}
var a := OS.get_cmdline_user_args()
var nv: Node3D
var viec := []
var i := -1
var gio := 0.0
var t := 0.0
var chup := []
var cho := 0


func _initialize() -> void:
	change_scene_to_file("res://canh/thuy/van_thuy_cung/van_thuy_cung.tscn")
	for n in a[1].split(","):
		for h: String in H:
			for d in 3:
				if (h in ["xt", "lp"]): viec.append([n, h, d])


func _process(delta: float) -> bool:
	gio += delta
	if gio < 3.5: return false
	if nv == null: nv = current_scene.find_child("NhanVat", true, false)
	t += delta
	if i < 0 or t > (1.5 if cho == 2 and chup.is_empty() else 4.0):
		i += 1; t = 0.0; chup = [0.0, 0.07, 0.15, 0.28, 0.45]; cho = 0
		if i >= viec.size(): print("XONG"); quit(); return true
		while nv.bo_hinh != viec[i][0]: nv._nap_hinh(nv.BO_HINH.keys()[(nv.BO_HINH.keys().find(nv.bo_hinh) + 1) % nv.BO_HINH.size()])
		nv.position = Vector3(0, 0.1, 5); nv.reset_physics_interpolation()
		return false
	if cho == 0 and t > 0.15:
		var h: Vector2 = H[viec[i][1]]
		nv.van = Vector3.ZERO
		nv._quay_danh(h); nv.ngam = Vector3(h.x, 0, h.y).normalized(); nv.don = viec[i][2]; nv._doi(nv.CHEM); nv._dat_khung(0); cho = 1
	elif cho == 1 and nv.trang_thai == nv.CHEM and nv.khung >= nv._don_nay().trung: cho = 2; t = 1.0
	if cho == 2 and chup.size() and t - 1.0 >= chup[0]:
		var k: int = 5 - chup.size(); chup.pop_front()
		var p: Vector2 = nv.get_viewport().get_camera_3d().unproject_position(nv.position + Vector3(0, 1.0, 0))
		root.get_texture().get_image().get_region(Rect2i(int(p.x) - 260, int(p.y) - 190, 520, 380)).save_png("%s/dc_%s_%s_%d_%d.png" % [a[0], viec[i][0], viec[i][1], viec[i][2], k])
	return false
