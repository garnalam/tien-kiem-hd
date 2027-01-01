extends SceneTree
## Soát cảnh (headless, vài giây): xuất khung hình 3D của mọi đồ vật + điểm dừng của người + va chạm khi người đi.
## Gọi qua tools/soat_canh.py (Python chiếu lên màn hình, tìm chỗ đè, vẽ ảnh báo).
## godot --headless --path . --fixed-fps 30 -s tools/soat_canh.gd -- <res://canh.tscn> <ra.json> <so_giay_mo_phong>

var c: Node3D
var t := 0
var ra := ""
var so_khung := 0
var va := {}            # "Nguoi x vat" -> [so khung, vi tri dau tien]


func _initialize() -> void:
	var a := OS.get_cmdline_user_args()
	ra = a[1]
	so_khung = int(float(a[2]) * 30.0)
	c = load(a[0]).instantiate()
	root.add_child(c)
	current_scene = c


func _khung_hinh(n: Node) -> AABB:
	var hop := AABB()
	var co := false
	for v in n.find_children("*", "GeometryInstance3D", true, false):
		var g := v as GeometryInstance3D
		if not g.visible:
			continue
		var b: AABB = g.global_transform * g.get_aabb()
		hop = b if not co else hop.merge(b)
		co = true
	return hop if co else AABB(n.global_position, Vector3.ZERO)


func _cham(sp: PhysicsDirectSpaceState3D, p: Vector3) -> Array:
	var q := PhysicsShapeQueryParameters3D.new()
	var s := SphereShape3D.new()
	s.radius = 0.25
	q.shape = s
	q.transform = Transform3D(Basis(), p + Vector3(0, 0.5, 0))
	var ten := []
	for h in sp.intersect_shape(q, 8):
		ten.append(str(h.collider.name))
	return ten


func _nguoi() -> Array:
	var ds := []
	var tram := c.get_node_or_null("TramXe")      # Phu Xe nằm trong trạm xe (canh/phu_xe/)
	for n in c.get_children() + (tram.get_children() if tram else []):
		if n.get_script() != null and "duong" in n and "anh" in n:
			ds.append(n)
	return ds


func _xuat() -> void:
	var sp := c.get_world_3d().direct_space_state
	var cam := c.get_node("MayQuay") as Camera3D
	var vat := []
	for vt in [c.get_node_or_null("VatThe"), c.get_node_or_null("TramXe")]:
		if vt == null:
			continue
		for n in vt.get_children().filter(func(x): return x is StaticBody3D or vt.name == "VatThe"):
			var b := _khung_hinh(n)
			vat.append({"ten": str(n.name), "x": n.global_position.x, "z": n.global_position.z,
				"lo": [b.position.x, b.position.y, b.position.z], "hi": [b.end.x, b.end.y, b.end.z]})
	var ng := []
	for n in _nguoi():
		var diem := []
		var ds: PackedVector3Array = n.duong
		if ds.size() < 2:
			diem.append({"x": n.global_position.x, "z": n.global_position.z, "giay": 99.0, "nhin": "", "cham": _cham(sp, n.global_position)})
		else:
			for i in ds.size():
				var g: float = n.dung_tai[i] if i < n.dung_tai.size() else 0.0
				var nh: String = n.nhin_tai[i] if i < n.nhin_tai.size() else ""
				diem.append({"x": ds[i].x, "z": ds[i].z, "giay": g, "nhin": nh, "cham": _cham(sp, ds[i])})
		ng.append({"ten": str(n.name), "anh": n.anh.resource_path, "co": n.co, "diem": diem})
	var vc := []
	for k in va:
		vc.append({"cap": k, "khung": va[k][0], "x": va[k][1].x, "z": va[k][1].z})
	var f := FileAccess.open(ra, FileAccess.WRITE)
	f.store_string(JSON.stringify({"cam": {"fov": cam.fov, "goc": cam.rotation_degrees.x}, "vat": vat, "nguoi": ng, "va_cham": vc}))
	f.close()


func _process(_d: float) -> bool:
	t += 1
	if t < 3:
		return false
	var sp := c.get_world_3d().direct_space_state
	for n in _nguoi():
		if (n.duong as PackedVector3Array).size() < 2:
			continue
		for ten in _cham(sp, n.global_position):
			var k: String = str(n.name) + " x " + ten
			if not va.has(k):
				va[k] = [0, n.global_position]
			va[k][0] += 1
	if t >= so_khung:
		_xuat()
		print("SOAT XONG ", t)
		return true
	return false
