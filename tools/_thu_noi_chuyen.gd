extends SceneTree
## Người đứng yên nào không bấm nói chuyện được (bàn sâu quá tầm, kẹt sau vật)? Loang từ chỗ nhân vật xuất hiện ra mọi ô đi tới được,
## ở mỗi ô tính biển "E" sẽ hiện trên đầu ai (cùng luật với hoi_thoai.gd), rồi in những người không ô nào chọn tới.
## Godot --headless --path . --script tools/_thu_noi_chuyen.gd -- <canh.tscn> ...
const O := 0.3
const TAM := 2.4
var ds: PackedStringArray
var i := -1
var t := 0


func _initialize() -> void:
	ds = OS.get_cmdline_user_args()
	_ke()


func _ke() -> void:
	i += 1
	t = 0
	if i < ds.size():
		change_scene_to_file(ds[i])


func _physics_process(_d: float) -> bool:
	if i >= ds.size():
		return true
	t += 1
	if t < 25 or current_scene == null:
		return false
	var do_chay := current_scene.get_node_or_null("DoChay")      # đò chạy: xét lúc nó dừng chờ soát
	if do_chay:
		do_chay.s = do_chay.dung_o
		do_chay._dat(1.0)
	_do(current_scene)
	_ke()
	return false


func _do(c: Node) -> void:
	var nv: CharacterBody3D = c.get_node("NhanVat")
	var hinh: CollisionShape3D = nv.find_children("*", "CollisionShape3D", true, false)[0]
	var q := PhysicsShapeQueryParameters3D.new()
	q.shape = hinh.shape
	q.collision_mask = nv.collision_mask
	q.exclude = [nv.get_rid()]
	var kg := nv.get_world_3d().direct_space_state
	var g0: Variant = nv.get("gioi_han_min")
	var g1: Variant = nv.get("gioi_han_max")
	var lech := hinh.global_transform.origin - nv.global_position
	var goc := nv.global_position
	var nguoi: Array[Node3D] = []
	for n: Node3D in get_nodes_in_group("nguoi_cho"):
		if (n.get("duong") as PackedVector3Array).size() < 2:
			nguoi.append(n)
	var duoc := {}
	var gan := {}
	var xong := {Vector2i.ZERO: true}
	var hang: Array[Vector2i] = [Vector2i.ZERO]
	var k := 0
	while k < hang.size() and k < 90000:
		var o := hang[k]
		k += 1
		var p := Vector3(goc.x + o.x * O, 0, goc.z + o.y * O)
		var chon: Node3D = null
		var nho := TAM
		for n in nguoi:
			var d := n.global_position - p
			d.y = 0.0
			gan[n.name] = minf(gan.get(n.name, 99.0), d.length())
			var xa := d.length() - float(n.get("xa_them"))
			if xa < nho:
				nho = xa
				chon = n
		if chon:
			duoc[chon.name] = duoc.get(chon.name, 0) + 1
		for b: Vector2i in [Vector2i.LEFT, Vector2i.RIGHT, Vector2i.UP, Vector2i.DOWN]:
			var m: Vector2i = o + b
			if xong.has(m):
				continue
			xong[m] = true
			var v := Vector3(goc.x + m.x * O, 0, goc.z + m.y * O)
			if g0 != null and (v.x < g0.x or v.x > g1.x or v.z < g0.y or v.z > g1.y):
				continue
			q.transform = Transform3D(hinh.global_transform.basis, v + lech)
			if kg.intersect_shape(q, 1).is_empty():
				hang.append(m)
	print("NOI ", c.name, ": ", hang.size(), " o di duoc, ", nguoi.size(), " nguoi dung yen")
	for n in nguoi:
		if not duoc.has(n.name):
			print("  KHONG NOI DUOC ", n.name, " gan nhat ", snappedf(gan.get(n.name, 99.0), 0.01))
		elif duoc[n.name] < 6:
			print("  it cho dung ", n.name, " ", duoc[n.name], " o")
