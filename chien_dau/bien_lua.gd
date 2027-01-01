extends Node3D
## Phái Đao, lối chơi BIỂN LỬA (Đan Hà đi qua biển lửa mà áo không cháy; Chu Dã chém một nhát rồi để lửa làm nốt): nhát đao nào cũng để lại vệt lửa trên đất.
## Quái đứng trong lửa thì cháy dần; người đứng trong lửa không sao, chạy nhanh hơn, tung chiêu mạnh hơn. Các vệt lửa khép thành vòng thì khoảng đất bên trong bùng lên.
## Sống theo người (nhan_vat.gd tạo khi bộ chiêu có "bien_lua"). chieu_moi_dao.gd gọi them(), chay_lai(), gom(), bat_buff(); nhan_vat.gd gọi vet_dao() mỗi nhát J, K.
## Lửa ghi theo ô vuông O mét: ô nào cũng chỉ có một đốm nên dù chém bao nhiêu cũng không quá TOI_DA đốm.

const TV := preload("res://nhan_vat/tu_vi.gd")
const NGON := preload("res://chien_dau/lua_ngon.gdshader")
const THAN := preload("res://chien_dau/lua_than.gdshader")
const DO := Color(1.0, 0.6, 0.25)
const NM := preload("res://chien_dau/net_muc.gd")
const DUNG_HINH := preload("res://chien_dau/dung_hinh.gd")
const O := 0.55
const TOI_DA := 260
const NHIP := 0.5            # quái trong lửa: mỗi nhịp bỏng một nhát, cứ hai nhịp thêm một tầng cháy
const BONG := 0.15           # một nhát bỏng = mấy sức đánh
const CHAY := 0.1            # một tầng cháy mỗi nửa giây
const TOC := 1.25            # đi trong lửa nhanh hơn
const MANH := 1.2            # tung chiêu lúc đứng trong lửa mạnh hơn
const VONG := 2.4            # vòng lửa khép lại: bùng mạnh gấp mấy sức đánh
const LAU_VONG := 3.2        # khoảng đất vừa bùng còn cháy bấy lâu

var nguoi: CharacterBody3D
var tran: Node3D:
	get: return nguoi.tran if is_instance_valid(nguoi) else null
var o := {}                  # ô -> {p, sinh, het, rieng, bung, thua}; thua: vẽ thưa cho thoáng (1 mép vòng, 2 giữa vòng), lửa vẫn đốt như thường
var bay: Array = []          # đốm lửa đang bay về lưỡi đao: {tu, luc, lau}
var bay_toi := Callable()
var trong_lua := false
var buff := 0.0
var t := 0.0
var nhip := 0.0
var lan := 0
var can_soat := false        # vừa có lửa mới: xem có vòng nào khép chưa
var cho_soat := 0.0
var buoc := Vector3.INF
var ngon: MultiMeshInstance3D
var than: MultiMeshInstance3D
var den: OmniLight3D
var dem: Label3D
var dem_tre := 0.0


func _ready() -> void:
	top_level = true
	global_transform = Transform3D.IDENTITY
	physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	var q := QuadMesh.new()
	q.size = Vector2(1.2, 1.5)
	q.center_offset = Vector3(0, 0.75, 0)
	ngon = _luoi(q, NGON, 520)
	var d := PlaneMesh.new()
	d.size = Vector2(1.7, 1.7)
	d.subdivide_width = 2
	d.subdivide_depth = 2
	than = _luoi(d, THAN, 260)
	den = OmniLight3D.new()
	den.light_color = Color(1.0, 0.55, 0.22)
	den.omni_range = 8.0
	den.light_energy = 0.0
	add_child(den)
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
	dem.visible = false
	add_child(dem)


func _luoi(hinh: Mesh, vl: Shader, may: int) -> MultiMeshInstance3D:
	var m := MultiMeshInstance3D.new()
	m.multimesh = MultiMesh.new()
	m.multimesh.transform_format = MultiMesh.TRANSFORM_3D
	m.multimesh.use_custom_data = true
	m.multimesh.mesh = hinh
	m.multimesh.instance_count = may
	m.multimesh.visible_instance_count = 0
	var c := ShaderMaterial.new()
	c.shader = vl
	m.material_override = c
	m.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	m.custom_aabb = AABB(Vector3(-2000, -100, -2000), Vector3(4000, 300, 4000))
	add_child(m)
	return m


func _sat() -> float:
	return float(TV.chi_so()[nguoi.loai_dam(0)]) * nguoi.he_sat


func _o(p: Vector3) -> Vector2i:
	return Vector2i(floori(p.x / O), floori(p.z / O))


# ---------------------------------------------------------------- châm lửa

## Châm một đốm lửa cháy `giay` giây, `tre` giây nữa mới bén.
func them(p: Vector3, giay: float, tre := 0.0, bung := 0.35, thua := 0) -> void:
	var k := _o(p)
	if o.has(k):
		o[k].het = maxf(o[k].het, t + tre + giay)
		o[k].bung = maxf(o[k].bung, bung * 0.6)
		o[k].thua = thua
		return
	if o.size() >= TOI_DA:      # nhiều quá thì bỏ đốm sắp tàn nhất
		var bo: Vector2i = o.keys()[0]
		for x: Vector2i in o:
			if o[x].het < o[bo].het:
				bo = x
		o.erase(bo)
	o[k] = {"p": MatCao.san(p), "sinh": t + tre, "het": t + tre + giay, "rieng": randf(), "bung": bung, "thua": thua}
	can_soat = true


## Một vệt lửa từ a tới b, bén dần theo `toc` mét mỗi giây (0 = cháy ngay cả vệt).
func duong(a: Vector3, b: Vector3, giay: float, toc := 0.0) -> void:
	var v := (b - a) * Vector3(1, 0, 1)
	var n := ceili(v.length() / 0.45)
	for i in n + 1:
		var u := float(i) / maxi(n, 1)
		them(a + v * u, giay, v.length() * u / toc if toc > 0.0 else 0.0)


## Cung lửa quanh tâm p, từ góc a, quét `quet` radian.
func cung(p: Vector3, r: float, a: float, quet: float, giay: float, lau := 0.0, thua := 0) -> void:
	var n := maxi(1, ceili(absf(quet) * r / 0.45))
	for i in n + 1:
		var g := a + quet * i / n
		them(p + Vector3(cos(g), 0, sin(g)) * r, giay, lau * i / n, 0.35, thua)


## Nhát J, K: lưỡi đao quệt lửa xuống đất. don: 0, 1 hai nhát đầu, 2 nhát bổ, 3 nhát hất.
func vet_dao(h: Vector3, don: int) -> void:
	var g := atan2(h.z, h.x)
	var p := nguoi.position
	match don:
		0: cung(p, 1.9, g - 0.75, 1.5, 2.6)
		1: cung(p, 2.3, g + 0.75, -1.5, 2.6)
		2: duong(p + h * 1.2, p + h * 3.4, 3.6, 30.0)
		_: duong(p + h * 1.0, p + h * 2.6, 3.0, 30.0)


func _con_chay(d: Dictionary) -> bool:
	return t >= d.sinh and t < d.het


## Chỗ này có lửa không (r: xê xích bao nhiêu mét).
func co_lua(p: Vector3, r := 0.75) -> bool:
	var k := _o(p)
	var m := ceili(r / O)
	for x in range(-m, m + 1):
		for y in range(-m, m + 1):
			var d: Variant = o.get(k + Vector2i(x, y))
			if d != null and _con_chay(d) and ((d.p - p) * Vector3(1, 0, 1)).length() <= r:
				return true
	return false


## Lửa mới chạm vào vệt cũ: cả vệt nối liền nhau cháy bùng lại. Trả về số đốm.
func chay_lai(p: Vector3, giay: float) -> int:
	var bien: Array[Vector2i] = []
	var da := {}
	var k := _o(p)
	for x in range(-2, 3):
		for y in range(-2, 3):
			var c := k + Vector2i(x, y)
			if o.has(c) and t - o[c].sinh > 0.7:
				bien.append(c)
				da[c] = true
	while not bien.is_empty():
		var c: Vector2i = bien.pop_back()
		for x in range(-1, 2):
			for y in range(-1, 2):
				var c2 := c + Vector2i(x, y)
				if o.has(c2) and not da.has(c2):
					da[c2] = true
					bien.append(c2)
	for c: Vector2i in da:
		o[c].het = maxf(o[c].het, t + giay)
		o[c].sinh = minf(o[c].sinh, t)
		o[c].bung = 1.0
	if da.size() > 2:
		_dot_quai(da, 0.8, 1)
	return da.size()


## Quái đứng trong các ô này ăn một nhát bỏng nặng.
func _dot_quai(cac_o: Dictionary, nhan: float, tang: int, hat := 0.0) -> int:
	var n := 0
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		if not _dung_duoc(q):
			continue
		var k := _o(q.position)
		var trung := false
		for x in range(-1, 2):
			for y in range(-1, 2):
				trung = trung or cac_o.has(k + Vector2i(x, y))
		if trung:
			n += 1
			q.bi_chay(tang, _sat() * CHAY * (2.0 if buff > 0.0 else 1.0))
			if hat > 0.0:
				DUNG_HINH.nen(NM.hinh(tran, "no" if q == nguoi.muc_tieu() else "no_nho", q.position + Vector3(0, 0.95, 0.3), 0.85 if q == nguoi.muc_tieu() else 1.0), MatCao.san(q.position).y)
				tran.no_an = true
			q.trung_don(_sat() * nhan * randf_range(0.9, 1.1), Vector3.ZERO, hat > 0.0, nguoi.loai_dam(0))
			tran.no_an = false
			if hat > 0.0 and is_instance_valid(q) and q.con_song():
				q.hat_tung(hat)
	return n


## Con này lửa có đốt không: thú hiền chỉ cháy khi mình nhắm nó.
func _dung_duoc(q: Node3D) -> bool:
	return q.con_song() and q.trang_thai < q.NAP and (not q.so.has("hien") or q == nguoi.muc_tieu())


# ---------------------------------------------------------------- vòng lửa khép lại

## Loang từ ngoài vào: khoảng đất nào lửa vây kín (hở dưới một mét vẫn tính) thì bùng lên.
func _soat_vong() -> void:
	var tuong := {}
	var a := Vector2i(99999, 99999)
	var b := -a
	for k: Vector2i in o:
		if t < o[k].sinh:
			continue
		for x in range(-1, 2):
			for y in range(-1, 2):
				tuong[k + Vector2i(x, y)] = true
		a = Vector2i(mini(a.x, k.x - 2), mini(a.y, k.y - 2))
		b = Vector2i(maxi(b.x, k.x + 2), maxi(b.y, k.y + 2))
	if tuong.size() < 20 or (b.x - a.x) * (b.y - a.y) > 9000:
		return
	var ngoai := {a: true}
	var bien: Array[Vector2i] = [a]
	while not bien.is_empty():
		var c: Vector2i = bien.pop_back()
		for h: Vector2i in [Vector2i(1, 0), Vector2i(-1, 0), Vector2i(0, 1), Vector2i(0, -1)]:
			var d := c + h
			if d.x < a.x or d.y < a.y or d.x > b.x or d.y > b.y or ngoai.has(d) or tuong.has(d):
				continue
			ngoai[d] = true
			bien.append(d)
	var trong_ := {}
	for x in range(a.x, b.x + 1):
		for y in range(a.y, b.y + 1):
			var c := Vector2i(x, y)
			if not ngoai.has(c) and not tuong.has(c):
				trong_[c] = true
	if trong_.size() >= 2:
		_bung(trong_)


## Khép Vòng (chiêu 2): cả hình tròn bùng lên, kể cả khi bên trong đã cháy sẵn.
func bung_tron(p: Vector3, r: float) -> void:
	var trong_ := {}
	var k := _o(p)
	var m := ceili(r / O)
	for x in range(-m, m + 1):
		for y in range(-m, m + 1):
			if Vector2(x, y).length() * O <= r:
				trong_[k + Vector2i(x, y)] = true
	_bung(trong_)


func _bung(trong_: Dictionary) -> void:
	var ca := {}                 # trả lại phần đã nới ra lúc xét tường
	var tam := Vector3.ZERO
	for c: Vector2i in trong_:
		tam += Vector3((c.x + 0.5) * O, 0, (c.y + 0.5) * O) / trong_.size()
		for x in range(-2, 3):
			for y in range(-2, 3):
				ca[c + Vector2i(x, y)] = true
	for c: Vector2i in ca:
		if o.has(c):             # vòng ngoài tàn trước khoảng trong, để không bùng lại hoài
			o[c].het = minf(o[c].het, t + LAU_VONG - 0.3)
			o[c].bung = 1.0
		elif trong_.has(c) or (c.x + c.y) % 2 == 0:
			var p := Vector3((c.x + randf_range(0.2, 0.8)) * O, 0, (c.y + randf_range(0.2, 0.8)) * O)
			them(p, LAU_VONG, tam.distance_to(p) * 0.03, 1.0)
	for c: Vector2i in ca:
		if o.has(c):
			var giua := false
			for x in range(-1, 2):
				for y in range(-1, 2):
					giua = giua or trong_.has(c + Vector2i(x, y))
			o[c].thua = 2 if giua else 1
	can_soat = false
	cho_soat = 0.6
	var r := sqrt(trong_.size() * O * O / PI) + 1.0
	tran.rung(0.4)
	tam = MatCao.san(tam)
	NM.song_dat(tran, tam, r + 0.9, 0.45)
	DUNG_HINH.nen(NM.vong(tran, "vong", tam + Vector3(0, 1.0, 0), 0.72 * clampf(r / 3.1, 0.5, 1.6), 0.0, -1.0, 1.4), tam.y)
	NM.tan(tran, tam + Vector3(0, 1.0, 0.6), minf(r + 0.3, 4.5), 26, 0.1, 0.8)
	_dot_quai(ca, VONG, 2, 5.5)


# ---------------------------------------------------------------- chiêu 5: gom lửa về lưỡi đao

## Mọi đốm lửa trong r mét bay về lưỡi đao trong `giay` giây. toi: hàm trả về chỗ lưỡi đao. Trả về số đốm gom được.
func gom(r: float, giay: float, toi: Callable) -> int:
	var n := 0
	bay_toi = toi
	for k: Vector2i in o.keys():
		var d: Dictionary = o[k]
		var xa: float = ((d.p - nguoi.position) * Vector3(1, 0, 1)).length()
		if xa > r or not _con_chay(d):
			continue
		n += 1
		o.erase(k)
		var lau := giay * randf_range(0.55, 0.8)
		bay.append({"tu": d.p, "luc": t + (giay - lau) * randf(), "lau": lau, "rieng": d.rieng})
	return n


# ---------------------------------------------------------------- chiêu 3

func bat_buff(giay: float) -> void:
	buff = giay
	dem_tre = 0.8
	buoc = Vector3.INF
	nguoi.buff_j = self


func trung_j(q: Node3D) -> void:
	q.bi_chay(1, _sat() * CHAY * 2.0)


func bi_danh(_ai: Node3D, _luong: float) -> void:
	pass


func _tat_buff() -> void:
	buff = 0.0
	if is_instance_valid(nguoi) and nguoi.buff_j == self:
		nguoi.buff_j = null


## Đi trong lửa thì nhanh hơn (nhan_vat.gd hỏi).
func toc() -> float:
	return TOC if trong_lua else 1.0


func tan_het() -> void:
	for k: Vector2i in o:
		o[k].het = minf(o[k].het, t + 0.5)
	bay.clear()
	_tat_buff()


func _exit_tree() -> void:
	if is_instance_valid(nguoi) and nguoi.buff_j == self:
		nguoi.buff_j = null


func _physics_process(delta: float) -> void:
	if not is_instance_valid(nguoi):
		return
	t += delta
	if nguoi.mau <= 0.0:
		if buff > 0.0 or not o.is_empty():
			tan_het()
	for k: Vector2i in o.keys():
		var d: Dictionary = o[k]
		d.bung = move_toward(d.bung, 0.0, 2.2 * delta)
		if t >= d.het or d.p.distance_squared_to(nguoi.position) > 625.0:      # xa quá 25 m thì tắt
			o.erase(k)
	trong_lua = nguoi.mau > 0.0 and co_lua(nguoi.position, 0.8)
	if buff > 0.0:
		buff -= delta
		if buff <= 0.0:
			_tat_buff()
		elif buoc == Vector3.INF or (nguoi.position - buoc).length() > 0.4:
			if buoc != Vector3.INF and buoc.distance_to(nguoi.position) < 6.0:
				duong(buoc, nguoi.position, 5.0)
			else:
				them(nguoi.position, 5.0)
			buoc = nguoi.position
	cho_soat -= delta
	if can_soat and cho_soat <= 0.0:
		can_soat = false
		cho_soat = 0.12
		if o.values().any(func(d: Dictionary) -> bool: return t < d.sinh):      # còn đốm chưa bén: lát nữa xem lại
			can_soat = true
		_soat_vong()
	nhip += delta
	if nhip >= NHIP:
		nhip -= NHIP
		lan += 1
		if not o.is_empty():
			for q: Node3D in get_tree().get_nodes_in_group("quai"):
				if _dung_duoc(q) and q.cao < 1.2 and co_lua(q.position, 0.45 + float(q.so.get("than", 0.4))):
					var he := 2.0 if buff > 0.0 else 1.0
					if lan % 2 == 0 or q.chay_tang == 0:
						q.bi_chay(1, _sat() * CHAY * he)
					q.hut_mau(_sat() * BONG * he * randf_range(0.92, 1.08), DO)


# ---------------------------------------------------------------- hình

func _process(_delta: float) -> void:
	if not is_instance_valid(nguoi):
		return
	var p := nguoi.get_global_transform_interpolated().origin
	var gio := t + Engine.get_physics_interpolation_fraction() / Engine.physics_ticks_per_second
	var mn := ngon.multimesh
	var mt := than.multimesh
	var i := 0
	var j := 0
	var tam := Vector3.ZERO
	var gan := 0.0
	for d: Dictionary in o.values():
		if gio < d.sinh or j >= 260:
			continue
		var co_ := clampf((gio - d.sinh) / 0.14, 0.0, 1.0) * clampf((d.het - gio) / 0.9, 0.0, 1.0)
		var r: float = d.rieng
		var thua: int = d.thua
		var giu_than := thua == 0 or fposmod(r * 91.7, 1.0) < (0.8 if thua == 1 else 0.16)
		if giu_than:
			mt.set_instance_transform(j, Transform3D(Basis(), d.p + Vector3(0, 0.03 + 0.012 * r, 0)))
			mt.set_instance_custom_data(j, Color(co_, r, d.bung, 0))
			j += 1
		var cao_: float = co_ * (0.72 + 0.4 * fposmod(r * 7.3, 1.0)) * (1.0 + 0.55 * d.bung)
		for s in 2:
			var g := fposmod(r + s * 0.43, 1.0)
			var cao_s: float = cao_ * (1.0 if s == 0 else 0.62)
			if thua > 0:
				if fposmod(g * 91.7, 1.0) >= (0.62 if thua == 1 else 0.11):
					continue
				cao_s = cao_s * 0.92 if thua == 1 else maxf(cao_s, 0.95 * co_) * 0.8
			var lech := Vector3(fposmod(r * (11.0 + s * 6.0), 1.0) - 0.5, 0, fposmod(r * (23.0 - s * 9.0), 1.0) - 0.5) * 0.7
			mn.set_instance_transform(i, Transform3D(Basis(), d.p + lech))
			mn.set_instance_custom_data(i, Color(cao_s, g, d.bung, 0))
			i += 1
		var x: float = 1.0 / (1.0 + d.p.distance_squared_to(p) * 0.15)
		tam += d.p * x
		gan += x
	var toi: Vector3 = bay_toi.call() if bay_toi.is_valid() else p + Vector3(0, 1.4, 0)
	for e: Dictionary in bay:
		var u: float = (gio - e.luc) / e.lau
		if u >= 1.0 or i >= 519:
			continue
		var v := clampf(u, 0.0, 1.0)
		var cho: Vector3 = e.tu.lerp(toi, v * v) + Vector3(0, 1.1 * sin(v * PI), 0) + (toi - e.tu).cross(Vector3.UP).normalized() * 0.8 * sin(v * PI) * (1.0 if e.rieng < 0.5 else -1.0)
		mn.set_instance_transform(i, Transform3D(Basis(), cho))
		mn.set_instance_custom_data(i, Color(0.9 - 0.35 * v, e.rieng, 0.8 * v, 0))
		i += 1
	bay = bay.filter(func(e: Dictionary) -> bool: return gio < e.luc + e.lau)
	mn.visible_instance_count = i
	mt.visible_instance_count = j
	if gan > 0.0:
		den.position = tam / gan + Vector3(0, 2.4, 2.0)      # để sát quái thì màu trên người nó cháy quá, hoá xanh
	den.light_energy = lerpf(den.light_energy, clampf(gan * 0.35, 0.0, 2.6) * (0.85 + 0.15 * sin(t * 17.0)), 0.2)
	den.visible = den.light_energy > 0.02
	dem_tre -= _delta
	dem.visible = buff > 0.0 and dem_tre <= 0.0
	if dem.visible:
		dem.text = "Biển lửa %d" % ceili(buff)
		dem.modulate = Color(1.0, 0.4, 0.3) if buff < 3.0 else Color(1.0, 0.82, 0.45)
		dem.position = p + Vector3(0, 3.7, 0.2)
