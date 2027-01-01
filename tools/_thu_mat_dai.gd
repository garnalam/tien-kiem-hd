extends SceneTree
## Chiêu có đứng đúng trên mặt đài không: ra cùng một chiêu trên nền phẳng rồi trên nền cao 1,2 m, so độ cao từng hiệu ứng.
## Hiệu ứng nào không được nhấc lên đủ 1,2 m, hay quên báo cho hình biết mặt sàn cao bao nhiêu, thì báo SAI.
##   godot --headless --fixed-fps 60 --path . -s res://tools/_thu_mat_dai.gd -- hoa_dai_dao [chiêu 0-4, 5 = K, 6 = JJJ]
const NEN := 1.2
const PHIM := [KEY_1, KEY_2, KEY_3, KEY_4, KEY_5, KEY_K, KEY_J]
const H := {"trai": Vector3(-1, 0, 0), "xuong": Vector3(0, 0, 1), "len": Vector3(0, 0, -1)}
var nv: Node
var dai: MatCao
var p0: Vector3
var dat := 0
var hong := 0


func _initialize() -> void:
	change_scene_to_file("res://canh/trung_chau/quang_truong/quang_truong.tscn")
	_chay()


func _bam(k: Key) -> void:
	for b in [true, false]:
		var e := InputEventKey.new()
		e.physical_keycode = k
		e.keycode = k
		e.pressed = b
		Input.parse_input_event(e)


func _chay() -> void:
	for i in 5:
		await physics_frame
	nv = current_scene.get_node("NhanVat")
	var a := OS.get_cmdline_user_args()
	nv._nap_hinh(a[0])
	nv.gioi_han_min = Vector2(-200, -200)
	nv.gioi_han_max = Vector2(200, 200)
	nv.collision_mask = 0
	nv.collision_layer = 0
	for b: Node in current_scene.find_children("*", "CollisionObject3D", true, false):
		if b != nv:
			b.collision_layer = 0
	for q: Node in get_nodes_in_group("quai"):
		q.queue_free()
	for m: MatCao in MatCao.tat_ca.duplicate():
		m.get_parent().remove_child(m)
	dai = MatCao.new()
	dai.mat = Rect2(-500, -500, 1000, 1000)
	dai.cao = 0.0
	current_scene.add_child(dai)
	p0 = nv.position * Vector3(1, 0, 1)
	for k: String in (a[1] if a.size() > 1 else "0,1,2,3,4,5,6").split(","):
		for h: String in H:
			var phang := await _mot(a[0], int(k), h, 0.0)
			var cao := await _mot(a[0], int(k), h, NEN)
			_so("%s %s %s" % [a[0], ["1", "2", "3", "4", "5", "K", "JJJ"][int(k)], h], phang, cao)
	print("%s: đạt %d, sai %d" % [a[0], dat, hong])
	quit(1 if hong > 0 else 0)


func _so(ten: String, a: Dictionary, b: Dictionary) -> void:
	var loi := []
	for k: String in a.hinh:
		if not b.hinh.has(k):
			continue
		var x: Array = a.hinh[k]
		var y: Array = b.hinh[k]
		var lech_day: float = y[0] - x[0] - NEN
		var lech_tb: float = y[1] / y[2] - x[1] / x[2] - NEN
		if absf(lech_day) > 0.3 and absf(lech_tb) > 0.3:
			loi.append("%s thấp hơn %.2f" % [k, -lech_tb])
		if y[3] < NEN - 0.01:
			loi.append("%s chưa biết mặt sàn (%.2f)" % [k, y[3]])
	if a.hinh.is_empty():
		loi.append("không thấy hiệu ứng nào")
	if absf(a.mat - b.mat) > maxf(a.mat, 1.0) * 0.35:
		loi.append("sát thương khác nhau %d / %d" % [a.mat, b.mat])
	if loi.is_empty():
		dat += 1
	else:
		hong += 1
		print("SAI: ", ten, ": ", "; ".join(loi))


func _mot(ten: String, k: int, h: String, cao: float) -> Dictionary:
	dai.cao = cao
	seed(7)
	nv.position = p0 + Vector3(0, cao, 0)
	nv.van = Vector3.ZERO
	nv.day = Vector3.ZERO
	if nv.bien_lua:      # lửa còn cháy từ lượt trước thì lượt này đo sai
		nv.bien_lua.o.clear()
	if nv.hoi_tieu:
		nv.hoi_tieu.tan_het()
	if nv.dung_da:
		nv.dung_da.tan_het()
	if nv.day_dan:
		nv.day_dan.tan_het()
	if nv.gay:
		nv.gay.nhua = 0.0
		nv.gay.ep = 0.0
	nv.dich = null
	nv.khoa = null
	nv.trang_thai = nv.THUONG
	nv.noi_luc_toi_da = 999.0
	nv.noi_luc = 999.0
	nv.hoi_kn[ten] = [0.0, 0.0, 0.0, 0.0, 0.0]
	nv._quay(Vector2(H[h].x, H[h].z))
	var q: Node3D = preload("res://chien_dau/quai.gd").new()
	q.loai = "coc"
	q.set("tran", nv.tran)
	q.set("nguoi", nv)
	nv.tran.add_child(q)
	q.mau = 9999999.0
	for i in 20:
		q.position = p0 + H[h] * 2.6 + Vector3(0, cao, 0)
		await physics_frame
	var cu := {}
	for x: Node in nv.tran.get_children():
		cu[x] = true
	var hinh := {}
	_bam(PHIM[k])
	var yen := 0
	for i in 700:
		nv.mau = nv.mau_toi_da
		nv.bat_tu = 1.0
		q.nghi = 5.0
		if k == 6 and i < 90 and i % 8 == 0:
			_bam(KEY_J)
		await physics_frame
		var con := false
		for x: Node in nv.tran.get_children():
			if x != q and x != nv and not cu.has(x) and not x is Label3D:
				con = true
				_ghi(x, x, hinh)
		if nv.hoi_tieu and "ve" in nv.hoi_tieu:      # nét mực, tia mài của phái Tiêu sống sẵn theo người, không phải đồ mới sinh
			for x: Node in nv.hoi_tieu.ve.get_children():
				_ghi(x, x, hinh)
		if nv.gay:      # cành sống, bóng mực, dây leo của phái Gậy cũng vậy
			for x: Node in nv.gay.ve.get_children():
				_ghi(x, x, hinh)
		yen = 0 if con or nv.trang_thai != nv.THUONG else yen + 1
		if yen > 25:
			break
	var mat: float = 9999999.0 - q.mau
	for x: Node in nv.tran.get_children():
		if x != nv and not cu.has(x):
			x.queue_free()
	q.queue_free()
	await physics_frame
	await physics_frame
	return {"hinh": hinh, "mat": mat}


## Ghi [thấp nhất, tổng, số lần, mặt sàn nó biết] của từng loại hình trong một hiệu ứng.
func _ghi(goc: Node, x: Node, hinh: Dictionary) -> void:
	for c: Node in x.get_children():
		_ghi(goc, c, hinh)
	if not (x is GeometryInstance3D or x is Light3D) or not x.is_visible_in_tree() or x is Label3D:
		return
	var y: float = x.global_position.y
	if x is MultiMeshInstance3D:      # vị trí nằm trong từng bản, ở đây chỉ xét mặt sàn nó biết
		y = nv.position.y
	var biet := INF
	var anh := ""
	if x is Sprite3D and x.texture:
		anh = x.texture.resource_path.get_file()
	if x is MeshInstance3D:
		if x.mesh == null or x.get_aabb().size.length() > 500.0:
			return
		var hop: AABB = x.global_transform * x.get_aabb()
		if hop.size.length() < 0.001:
			return
		y = hop.position.y
	if x is GeometryInstance3D and x.material_override is ShaderMaterial and x.material_override.shader and "instance uniform float dat" in x.material_override.shader.code:
		var v: Variant = x.get_instance_shader_parameter("dat")
		biet = v if v != null else 0.0
	var g: String = goc.get_script().resource_path.get_file().get_basename() if goc.get_script() else "trận"
	var k := "%s/%s%s" % [g, x.get_class(), "/" + anh if anh != "" else ""]
	var e: Array = hinh.get_or_add(k, [INF, 0.0, 0, INF])
	e[0] = minf(e[0], y)
	e[1] += y
	e[2] += 1
	e[3] = minf(e[3], biet)
