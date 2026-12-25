extends SceneTree
## Theo dõi mòng biển và cá biển trong vài chục giây: có con nào đi lùi (đầu ngược hướng di chuyển), bay/bơi xuyên kè, thuyền không.
## Kèm ảnh liên tiếp bám theo một con chim. Godot --path . --rendering-driver vulkan --script tools/_thu_sinh_vat.gd -- <canh> <thư mục ảnh> [giây] [x0,z0,x1,z1 ...vùng đất]
var gio := 0.0
var cu := {}
var lui := {}
var lien := {}            # số khung lùi liền nhau; 1 = đúng khung nó quay đầu
var lien_max := 0
var xuyen := {}
var mau := {}
var dat: Array[Rect2] = []
var cam: Camera3D
var so := 0
var cho := 0.0


func _initialize() -> void:
	var a := OS.get_cmdline_user_args()
	change_scene_to_file(a[0])
	DirAccess.make_dir_recursive_absolute(a[1])
	for i in range(3, a.size()):
		var v := a[i].split_floats(",")
		dat.append(Rect2(v[0], v[1], v[2] - v[0], v[3] - v[1]))


func _xet(ten: String, p: Vector3, dau: Vector3, d: float, ca: bool) -> void:
	if cu.has(ten):
		var v: Vector3 = (p - cu[ten]) / d
		v.y = 0.0
		dau.y = 0.0
		if v.length() > 0.35 and v.length() < 30.0:
			mau[ten] = mau.get(ten, 0) + 1
			if v.normalized().dot(dau.normalized()) < (0.2 if ca else 0.7):
				lui[ten] = lui.get(ten, 0) + 1
				lien[ten] = lien.get(ten, 0) + 1
				lien_max = maxi(lien_max, lien[ten])
			else:
				lien[ten] = 0
	cu[ten] = p
	if ca:
		for r in dat:
			if r.has_point(Vector2(p.x, p.z)):
				xuyen[ten] = xuyen.get(ten, 0) + 1


func _process(d: float) -> bool:
	gio += d
	if gio < 1.5 or d <= 0.0:
		return false
	var a := OS.get_cmdline_user_args()
	var au := current_scene.get_node_or_null("HaiAu")
	if au == null:
		au = current_scene.get_node_or_null("DieuHau")
	var vb := current_scene.get_node_or_null("VitBoi")
	if vb:
		for i in vb.vit.size():
			_xet("vit%d" % i, vb.vit[i].nut.position, Vector3.RIGHT.rotated(Vector3.UP, vb.vit[i].nut.rotation.y), d, true)
	var cc := current_scene.get_node_or_null("ChuonChuon")
	if cc:
		for i in cc.con.size():
			_xet("chuon%d" % i, cc.con[i].nut.position, -cc.con[i].nut.basis.z, d, false)
	var dc := current_scene.get_node_or_null("DoChay")
	if dc:
		_xet("do", dc.position, -dc.basis.z, d, false)
	for i in (au.chim.size() if au else 0):
		var c: Dictionary = au.chim[i]
		if c.get("dang", false):
			cu.erase("chim%d" % i)
		else:
			_xet("chim%d" % i, c.m.position, -c.m.basis.z, d, false)
	for n in current_scene.get_children():
		if String(n.name).begins_with("ThanLan"):
			if int(gio * 0.5) % 6 == String(n.name).to_int() and int(gio * 10.0) % 20 == 0:
				current_scene.get_node("NhanVat").position = n.position + Vector3(1.6, 0, 0.6)     # lại gần cho nó chạy
			_xet(n.name, Vector3(n.position.x, 0, 0), Vector3(-1.0 if n.hinh.flip_h else 1.0, 0, 0), d, false)
		if String(n.name).begins_with("Ca") and n.get("mm") != null:
			for i in n.mm.instance_count:
				var t: Transform3D = n.mm.get_instance_transform(i)
				if t.basis.x.length() > 0.01:
					_xet("%s%d" % [n.name, i], t.origin, t.basis.x, d, true)
				else:
					cu.erase("%s%d" % [n.name, i])
	if cam == null:
		cam = Camera3D.new()
		cam.fov = 22.0
		root.add_child(cam)
		cam.make_current()
	var p: Vector3 = au.chim[0].m.position if au else vb.vit[0].nut.position
	cam.position = p + Vector3(0, 8.0, 12.0)
	cam.look_at(p)
	cho -= d
	if cho <= 0.0 and so < 24:
		cho = 0.12
		root.get_texture().get_image().get_region(Rect2i(400, 150, 480, 420)).save_png("%s/au_%02d.png" % [a[1], so])
		so += 1
	if gio > (float(a[2]) if a.size() > 2 else 40.0):
		var tong := 0
		for k in mau:
			tong += mau[k]
		print("SINHVAT theo doi ", mau.size(), " con, ", tong, " lan do; lui: ", lui, " (lien nhau nhieu nhat ", lien_max, " khung); xuyen dat: ", xuyen)
		return true
	return false
