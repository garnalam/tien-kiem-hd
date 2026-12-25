extends SceneTree
## Soát dấu cổng trên bản đồ nhỏ: ở mỗi map đứng chỗ ban đầu, rồi đứng gần từng cổng; so góc dấu với hướng thật của cổng.
## Godot --path . --rendering-driver vulkan --script tools/_thu_dau_cong.gd -- <thu_muc> <canh.tscn> ...
var a: PackedStringArray
var i := 1
var j := -1
var gio := 0.0
var loi := 0
var n := 0
var cong: Array = []


func _initialize() -> void:
	a = OS.get_cmdline_user_args()
	change_scene_to_file(a[1])


func _hud(x: Node) -> Node:
	if x.has_method("_dau_cong"):
		return x
	for c in x.get_children():
		var r := _hud(c)
		if r: return r
	return null


func _process(delta: float) -> bool:
	gio += delta
	if current_scene == null:
		return false
	if current_scene.has_node("Cong"):
		for c in current_scene.get_node("Cong").get_children(): c.nghi = 999.0
	if gio < (1.4 if j < 0 else 0.35):
		return false
	var h := _hud(root)
	var nv: Node3D = current_scene.get_node("NhanVat")
	if h == null:
		print("LOI khong thay HUD ", a[i]); return true
	if j < 0:
		cong = current_scene.get_node("Cong").get_children().filter(func(c): return c.mui != null)
	var ds: Array = h._dau_cong()
	if ds.size() != cong.size():
		loi += 1; print("LOI thieu dau ", current_scene.name)
	var t := ""
	for d in ds:
		var c: Node3D = current_scene.get_node("Cong/" + d.ten)
		var v := Vector2(c.global_position.x - nv.global_position.x, c.global_position.z - nv.global_position.z)
		# đo độc lập: chiếu chỗ cổng qua máy quay bản đồ nhỏ
		var m: Vector2 = (h.cam_nho.unproject_position(c.global_position) / Vector2(h.cam_nho.get_viewport().size) - Vector2(0.5, 0.5)) * h.ban_do.size.x
		var huong := Vector2.UP.rotated(d.goc)
		var dung: bool = (absf(huong.angle_to(v)) < 0.03 and absf(d.p.angle_to(m)) < 0.03 and d.p.length() < h.R_DAU + 1.0) if d.xa else (huong.dot(Vector2(c.ra.x, c.ra.z)) > 0.99 and d.p.distance_to(m) < 1.5)
		dung = dung and d.mo == (c.khoa == "")
		n += 1
		if not dung:
			loi += 1; t += " SAI:" + d.ten
	if t != "": print("LOI ", current_scene.name, " ", j, t)
	root.get_texture().get_image().get_region(Rect2i(root.size.x - 220, 0, 220, 220)).save_png("%s/%s_%d.png" % [a[0], current_scene.name, j + 1])
	j += 1
	gio = 0.0
	if j < cong.size():
		nv.global_position = cong[j].global_position - cong[j].ra * 5.0
		return false
	i += 1
	j = -1
	if i >= a.size():
		print("XONG ", i - 1, " map, ", n, " dau, loi ", loi)
		return true
	change_scene_to_file(a[i])
	return false
