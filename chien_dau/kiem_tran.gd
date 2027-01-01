extends Node3D
## Đàn kiếm bay của phái Kiếm (nam nữ chung), tối đa sáu thanh. Kiếm sống lâu hơn từng chiêu: chiêu 1, 2, 3 gọi thêm kiếm và cộng giờ,
## chiêu 4 cho cả đàn xoè thành vòng xoay quanh người, chiêu 5 lấy hết để nhập thành một thanh khổng lồ (chieu_moi_kiem.gd).
## Còn giờ (đếm trên đầu người) thì từng thanh tự bay đi đâm quái ở gần rồi về lưng; càng nhiều kiếm mỗi nhát càng đau.
## Hết giờ, đổi nhân vật hay gục thì tan.

const DUNG_HINH := preload("res://chien_dau/dung_hinh.gd")
const TOI_DA := 6
const TAM := 7.5                # quái cách người trong bấy nhiêu mét thì kiếm bay tới
const HOI := 1.05               # mỗi thanh đâm xong nghỉ bấy nhiêu giây
const MAY := Vector3(0, 0.545, 0.838)      # hướng về máy quay

var nguoi: CharacterBody3D
var tran: Node3D
var bo_dau := ""
var thanh: Array[Dictionary] = []   # s: hình, p: chỗ, truc: mũi kiếm chỉ đi đâu, cho: còn đứng yên bấy nhiêu giây, len: đang mọc từ đất, phong: đang bay đi đâm
var vong: Node3D                    # chiêu 4 đang giữ đàn kiếm xoay
var ban_kinh := 2.2
var goc_xoay := 0.0
var t := 0.0
var con := 0.0                      # kiếm còn ở lại bấy nhiêu giây
var sat := 120.0                    # sức đánh lấy từ chiêu gần nhất
var cho_phong := 0.0
var luot := 0
var dem: Label3D
var dem_tre := 0.0                  # tên chiêu đang hiện trên đầu: đợi nó tan rồi mới hiện số đếm
var tan_roi := false
var co := 1.15                      # cỡ kiếm: xoè vòng thì lớn hơn


## Đàn kiếm của người này, chưa có thì lập.
static func cua(n: CharacterBody3D) -> Node3D:
	var cu: Variant = n.get_meta("kiem_tran") if n.has_meta("kiem_tran") else null
	if is_instance_valid(cu) and not cu.tan_roi and cu.tran == n.tran and cu.bo_dau == n.bo_hinh:
		return cu
	var k: Node3D = load("res://chien_dau/kiem_tran.gd").new()
	k.nguoi = n
	k.tran = n.tran
	k.bo_dau = n.bo_hinh
	k.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	n.tran.add_child(k)
	n.set_meta("kiem_tran", k)
	return k


func so() -> int:
	return thanh.size()


## Kiếm ở lại ít nhất bấy nhiêu giây nữa.
func giu(giay: float) -> void:
	con = maxf(con, giay)


## Thêm một thanh, hiện ra ở p rồi tự bay về chỗ. cho_: đứng yên ở p bấy lâu đã; moc: đang chui từ đất lên.
func them(p: Vector3, truc := Vector3.UP, cho_ := 0.0, moc := false) -> bool:
	if thanh.size() >= TOI_DA:
		return false
	var s := DUNG_HINH.tao("kiem_bay", 4, 1, false)
	s.material_override.set_shader_parameter("phat", 1.15)
	add_child(s)
	DUNG_HINH.nen(s, nguoi.position.y)
	var e := {"s": s, "p": p, "truc": truc, "cho": cho_, "lau": maxf(cho_, 0.01), "moc": moc, "phong": {}, "hoi": 0.35, "bong": []}
	for i in 2:      # hai bóng kéo theo lúc bay nhanh
		var b := DUNG_HINH.tao("kiem_bay", 4, 1, false)
		b.material_override.set_shader_parameter("bong", 1.0)
		b.material_override.set_shader_parameter("bong_mau", Color(1.0, 0.8, 0.35))
		b.material_override.set_shader_parameter("tan", 0.2 + 0.3 * i)
		b.visible = false
		add_child(b)
		DUNG_HINH.nen(b, nguoi.position.y)
		e.bong.append({"s": b, "p": p, "truc": truc})
	thanh.append(e)
	_dat(s, p, truc, false)
	return true


## Cả đàn bay lên nhập vào một điểm rồi hết. Trả về có mấy thanh.
func lay_het(toi: Vector3, giay: float) -> int:
	con = 0.0
	vong = null
	var n := thanh.size()
	for e in thanh:
		for b in e.bong:
			b.s.queue_free()
		var s: Sprite3D = e.s
		var tu: Vector3 = e.p
		var truc: Vector3 = e.truc
		var tw := s.create_tween()
		tw.tween_method(func(u: float) -> void:
			var p := tu.lerp(toi, u * u) + Vector3(0, sin(u * PI) * 0.6, 0)
			_dat(s, p, _nghieng(truc, Vector3.UP, u), false), 0.0, 1.0, giay)
		tw.tween_callback(s.queue_free)
	thanh.clear()
	return n


## Sức mỗi nhát kiếm tự đâm: có nhiều kiếm thì nhát nào cũng đau hơn.
func suc() -> float:
	return 0.3 + 0.03 * thanh.size()


## Quái trong tầm, con đang nhắm đứng đầu. Thú hiền thì không tự đâm, trừ khi người chơi đang đánh nó.
func _quai_gan() -> Array:
	var nham: Node3D = nguoi.muc_tieu()
	var xa := func(q: Node3D) -> float: return -1.0 if q == nham else q.position.distance_to(nguoi.position)
	var ds := get_tree().get_nodes_in_group("quai").filter(func(q: Node3D) -> bool:
		return q.con_song() and q.position.distance_to(nguoi.position) <= TAM and (q == nham or not q.so.has("hien")))
	ds.sort_custom(func(a: Node3D, b: Node3D) -> bool: return xa.call(a) < xa.call(b))
	return ds


## Lần lượt từng thanh rảnh phóng đi; chia ra ba con gần nhất, con đang nhắm ăn nhiều nhát hơn.
func _tu_danh(delta: float) -> void:
	cho_phong -= delta
	if cho_phong > 0.0 or vong != null or nguoi.has_meta("dang_noi"):
		return
	for e in thanh:
		if e.phong.is_empty() and e.cho <= 0.0 and e.hoi <= 0.0:
			var ds := _quai_gan()
			cho_phong = 0.14 if not ds.is_empty() else 0.25
			if not ds.is_empty():
				luot += 1
				e.phong = {"q": ds[0 if luot % 2 == 0 else (luot / 2) % mini(ds.size(), 3)], "het": t + 0.9}
			return


func _dam(q: Node3D) -> void:
	var s: Sprite3D = tran.hinh_dong("kn_rn_chem", 10, 3, 9, 178, 128, Vector2(89, 64), q.position + Vector3(0, 0.85, 0.25), 42.0, luot % 2 == 0, 0.36, 1.2)
	s.rotation.z = randf_range(-1.2, 1.2)
	s.material_override.set_shader_parameter("bong", 0.75)
	s.material_override.set_shader_parameter("bong_mau", Color(1.0, 0.8, 0.35))
	q.hut_mau(sat * suc() * randf_range(0.92, 1.08), Color(1.0, 0.86, 0.4), 1.0)      # không làm quái khựng, kẻo sáu thanh là nó đứng im luôn


func _dem_gio() -> void:
	if dem == null:
		dem = Label3D.new()
		dem.font = preload("res://ui/phong_chu/ark_pixel_12.ttf")
		dem.font_size = 48
		dem.outline_size = 12
		dem.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
		dem.pixel_size = 0.0098
		dem.billboard = BaseMaterial3D.BILLBOARD_ENABLED
		dem.no_depth_test = true
		dem.render_priority = 10
		dem.outline_render_priority = 9
		add_child(dem)
	dem.visible = not thanh.is_empty() and con > 0.0 and t > dem_tre
	dem.text = "%d kiếm  %d giây" % [thanh.size(), ceili(con)]
	dem.modulate = Color(1.0, 0.45, 0.3) if con < 3.0 else Color(1.0, 0.88, 0.45)


func tan_het() -> void:
	if tan_roi:
		return
	tan_roi = true
	if dem:
		dem.visible = false
	for e in thanh:
		_tan(e)
	thanh.clear()
	get_tree().create_timer(0.4).timeout.connect(queue_free)


func _tan(e: Dictionary) -> void:
	for b in e.bong:
		b.s.queue_free()
	var tw: Tween = e.s.create_tween()
	tw.tween_method(DUNG_HINH.chinh.bind(e.s.material_override, "tan"), 0.0, 1.0, 0.3)
	tw.tween_callback(e.s.queue_free)


## Xoay dần mũi kiếm từ hướng a sang hướng b.
static func _nghieng(a: Vector3, b: Vector3, u: float) -> Vector3:
	var v := a.lerp(b, u)
	return v.normalized() if v.length() > 0.1 else b


## Đặt hình cho mũi kiếm chỉ theo `truc`. nam: kiếm nằm ngang trong không gian thì xoay mặt hình về máy quay.
static func _dat(s: Sprite3D, p: Vector3, truc: Vector3, nam: bool, co := 1.0) -> void:
	var y := -truc.normalized()
	var may := MAY if nam else Vector3(0, 0, 1)
	var z := may - y * may.dot(y)
	z = z.normalized() if z.length() > 0.05 else Vector3.BACK
	s.transform = Transform3D(Basis(y.cross(z) * 0.88 * co, y * 1.05 * co, z), p)


func _process(delta: float) -> void:
	if tan_roi:
		return
	if not is_instance_valid(nguoi) or nguoi.bo_hinh != bo_dau or nguoi.mau <= 0.0:
		tan_het()
		return
	t += delta
	con = maxf(con - delta, 0.0)
	if not is_instance_valid(vong):
		vong = null
	if con <= 0.0 and not thanh.is_empty():
		for e in thanh:
			_tan(e)
		thanh.clear()
	_tu_danh(delta)
	_dem_gio()
	var g := nguoi.get_global_transform_interpolated().origin
	dem.position = g + Vector3(0, 3.7, 0.2)
	goc_xoay += delta * 7.5
	var n := thanh.size()
	var sau := 0.2 if nguoi.huong == "len" else -0.2      # quay lưng lại máy quay thì lưng ở phía trước hình
	for i in n:
		var e: Dictionary = thanh[i]
		var nam := false
		var muon: Vector3
		var truc: Vector3
		var theo := 13.0
		e.hoi -= delta
		if e.cho > 0.0:
			e.cho -= delta
			if e.moc:
				_ve(e, e.p + Vector3(0, -1.1 * pow(clampf(e.cho / e.lau, 0.0, 1.0), 2.0), 0), e.truc, false, false)
			else:
				_ve(e, e.p, e.truc, false, false)
			continue
		if not e.phong.is_empty():
			if e.phong.has("qua"):      # đâm xong còn trớn, bay xuyên qua một đoạn
				e.p += e.truc * 22.0 * delta
				if t > e.phong.qua:
					e.phong = {}
				_ve(e, e.p, e.truc, true, true)
				continue
			var q: Variant = e.phong.q
			if not is_instance_valid(q) or not q.con_song() or t > e.phong.het:
				e.phong = {}
			else:
				var toi: Vector3 = q.position + Vector3(0, 0.8, 0.1) - e.p
				var buoc := 27.0 * delta
				if toi.length() <= buoc + 0.2:
					_dam(q)
					e.hoi = HOI
					e.phong = {"qua": t + 0.08}
				else:
					e.p += toi.normalized() * buoc
					e.truc = toi.normalized()
				_ve(e, e.p, e.truc, true, true)
				continue
		if vong != null:
			var a := goc_xoay + TAU * i / n
			var ra := Vector3(cos(a), 0, sin(a))
			muon = g + ra * ban_kinh + Vector3(0, 0.75, 0)
			truc = (Vector3(-sin(a), 0, cos(a)) + ra * 0.3).normalized()
			nam = true
			theo = 26.0
		else:
			var a := (i - (n - 1) * 0.5) * minf(0.55, 2.7 / maxf(n - 1, 1))
			var ra := Vector3(sin(a), cos(a), 0)
			muon = g + ra * 1.5 + Vector3(0, 1.0 + 0.05 * sin(t * 2.6 + i * 1.3), sau)
			truc = ra
		e.p = e.p.lerp(muon, 1.0 - exp(-delta * theo))
		e.truc = _nghieng(e.truc, truc, 1.0 - exp(-delta * 16.0))
		_ve(e, e.p, e.truc, nam, nam or e.p.distance_to(muon) > 1.2)


func _ve(e: Dictionary, p: Vector3, truc: Vector3, nam: bool, nhanh: bool) -> void:
	e.s.frame = int(t * 8.0 + e.s.get_index()) % 14 % 4 if int(t * 8.0 + e.s.get_index()) % 14 < 4 else 0
	e.s.visible = vong == null      # chiêu 4 có hình vòng kiếm riêng
	co = move_toward(co, 1.45 if vong != null else 1.15, 0.05)
	var truoc := {"p": e.s.position, "truc": e.truc}
	for b in e.bong:
		var giu := {"p": b.p, "truc": b.truc}
		b.p = b.p.lerp(truoc.p, 0.6)
		b.truc = truoc.truc
		b.s.visible = nhanh and vong == null
		_dat(b.s, b.p - Vector3(0, 0, 0.03), b.truc, nam, co)
		truoc = giu
	_dat(e.s, p, truc, nam, co)
