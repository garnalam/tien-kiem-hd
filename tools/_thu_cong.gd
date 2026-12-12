extends SceneTree
# di lan luot qua cac cong, in ban do moi + cho dung + co cham vat khong
var LO := ["Bac", "Bac", "Nam", "Dong", "Nam", "Tay", "Tay", "Dong", "Nam", "Bac", "Dong", "Bac", "Tay", "Nam", "DiaCung"]
var i := 0
var t := 0
var cho := 0
var ten_cu := ""
func _initialize() -> void:
	change_scene_to_file("res://canh/trung_chau/quang_truong/quang_truong.tscn")
func _process(_d: float) -> bool:
	t += 1
	if t < 10: return false
	var c := current_scene
	if c == null: return false
	if cho < 0:
		cho += 1
		return false
	if cho > 0:
		cho -= 1
		if c.name != ten_cu and not root.get_node("ChuyenCanh").dang:
			var nv := c.get_node("NhanVat") as Node3D
			var sp := (c as Node3D).get_world_3d().direct_space_state
			var q := PhysicsShapeQueryParameters3D.new(); var s := SphereShape3D.new(); s.radius = 0.4; q.shape = s
			q.transform = Transform3D(Basis(), nv.global_position + Vector3(0, 0.6, 0)); q.exclude = [nv.get_rid()]
			var cham := []
			for h in sp.intersect_shape(q, 4): cham.append(str(h.collider.name))
			var cam := c.get_node("MayQuay") as Node3D
			print("  -> ", c.name, " dung ", nv.global_position.snapped(Vector3(0.1, 0.1, 0.1)), " cham ", cham, " cam-nv ", (cam.global_position - nv.global_position).snapped(Vector3(0.1, 0.1, 0.1)))
			cho = -40; i += 1
		elif cho == 0:
			print("  -> KHONG DOI CANH (", c.name, ") chu: ", root.get_node("ChuyenCanh").chu.text)
			i += 1
		return false
	if i >= LO.size():
		print("XONG"); return true
	var g := c.get_node_or_null("Cong/" + LO[i]) as Node3D
	print(c.name, " qua cong ", LO[i])
	if g == null:
		print("  KHONG CO CONG"); i += 1; return false
	ten_cu = c.name
	var nv := c.get_node("NhanVat") as Node3D
	nv.global_position = g.global_position
	nv.reset_physics_interpolation()
	cho = 90
	return false
