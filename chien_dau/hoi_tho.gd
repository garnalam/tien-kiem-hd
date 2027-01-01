extends Node3D
## Phái Trượng, lối chơi MỘT HƠI THỞ (Giang Trạm học đánh dưới đáy hồ, mỗi trận chỉ có một hơi): quái dính nước thì có ba bọt khí trên đầu.
## Mỗi đòn trúng làm vỡ một bọt; bọt vỡ trôi về người và hồi máu. Hết ba bọt thì sặc nước: đau thêm một cú, đứng ôm cổ, ba giây sau mới có lại hơi.
## Sống theo người (nhan_vat.gd tạo khi bộ chiêu có "hoi_tho"); quai.gd gọi dinh_j mỗi lần đòn J, K trúng, chieu_moi_truong.gd gọi vo() và sac().

const DUNG_HINH := preload("res://chien_dau/dung_hinh.gd")
const PN := preload("res://chien_dau/phep_nuoc.gd")
const BONG := preload("res://chien_dau/bong_nuoc.gd")
const TV := preload("res://nhan_vat/tu_vi.gd")
const LAM := Color(0.5, 0.85, 1.0)
const SO_BOT := 3
const GIAY := 8.0            # bấy lâu không dính nước nữa thì quái lấy lại hơi
const HOI := 0.013           # mỗi bọt hồi bấy nhiêu phần máu tối đa
const KHO := 0.3             # hồi dồn một lúc nhiều nhất chừng này phần máu, sau đó mỗi giây được thêm KHO_GIAY
const KHO_GIAY := 0.05
const SAC := 1.5             # cú sặc mạnh gấp mấy sức đánh
const CHOANG := 1.5
const NGHI := 3.0            # sặc xong bao lâu mới có lại bọt
const R_MAN := 1.45          # màn nước Nín Thở
const DO := 0.35             # Nín Thở: bớt bấy nhiêu phần sát thương

var tran: Node3D:
	get: return nguoi.tran if is_instance_valid(nguoi) else null
var nguoi: CharacterBody3D
var ds := {}                 # quái -> {con, het, ds: ba hình bọt, cho, cho_j, sac: giây còn choáng, nghi}
var buff := 0.0
var kho := KHO
var cho_hoi := 0.0           # máu đang chờ hiện số
var hoi_tre := 0.0
var t := 0.0
var man: MeshInstance3D            # màn nước che thân
var dem: Label3D
var dem_tre := 0.0


func _ready() -> void:
	top_level = true
	global_transform = Transform3D.IDENTITY
	physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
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


## Quái dính nước: hiện ba bọt trên đầu. Trả về bảng của nó, {} = đang sặc, chưa có hơi.
func dinh(q: Node3D) -> Dictionary:
	if not is_instance_valid(q) or not q.con_song() or q.so.has("hien"):
		return {}
	if ds.has(q):
		if ds[q].con <= 0:
			return {}
		ds[q].het = GIAY
		return ds[q]
	var e := {"con": SO_BOT, "het": GIAY, "ds": [], "cho": q.position, "cho_j": 0.0, "sac": 0.0, "nghi": 0.0}
	for i in SO_BOT:
		var s := DUNG_HINH.tao("bt_bot", 8, 1, false)
		s.material_override.set_shader_parameter("phat", 1.15)
		s.scale *= 0.95
		q.add_child(s)
		e.ds.append(s)
		s.create_tween().tween_property(s, "scale", s.scale, 0.18).from(s.scale * 0.2).set_ease(Tween.EASE_OUT).set_trans(Tween.TRANS_BACK)
	ds[q] = e
	_xep(q, e)
	return e


func con_bot(q: Node3D) -> int:
	return ds[q].con if ds.has(q) else SO_BOT


## Làm vỡ n bọt. giu: hết bọt mà chưa cho sặc ngay (chiêu tự gọi sac() lúc bong bóng vỡ, lúc nước rút).
func vo(q: Node3D, n := 1, giu := false) -> void:
	var e := dinh(q)
	if e.is_empty():
		return
	for i in mini(n, e.con):
		e.con -= 1
		var s: Sprite3D = e.ds[e.con]
		var p := s.global_position
		s.visible = false
		_no_bot(p)
		_bay_ve(p, 0.05 * i)
	if e.con <= 0 and not giu:
		sac(q)


## Hết hơi: sặc nước.
func sac(q: Variant) -> bool:
	if not is_instance_valid(q) or not q.con_song() or (ds.has(q) and ds[q].sac > 0.0) or (ds.has(q) and ds[q].nghi > 0.0):
		return false
	if not ds.has(q):
		dinh(q)
	if not ds.has(q):
		return false
	var e: Dictionary = ds[q]
	while e.con > 0:      # còn bọt nào thì vỡ nốt
		e.con -= 1
		_no_bot(e.ds[e.con].global_position)
		_bay_ve(e.ds[e.con].global_position, 0.05 * e.con)
	for s in e.ds:
		s.visible = false
	e.sac = CHOANG * (0.5 if q.so.has("trum") else 1.0)
	e.nghi = NGHI
	var p: Vector3 = q.position + Vector3(0, q.so.cao * 0.4 + q.cao, 0.1)
	PN.no(tran, p, 0.9)
	tran.hien_so(q.position + Vector3(0.9, 0.2 + q.cao, 0), "Sặc nước", LAM, 0.9)
	q.trung_don(float(TV.chi_so()[nguoi.loai_dam(0)]) * SAC * randf_range(0.92, 1.08), Vector3.ZERO, false, nguoi.loai_dam(0))
	return true


## Đòn J, K vừa trúng con này: dính nước rồi vỡ một bọt (đòn đánh liên tiếp nhiều cú nhỏ thì không vỡ dồn).
func dinh_j(q: Node3D) -> void:
	var e := dinh(q)
	if e.is_empty() or e.cho_j > 0.0:
		return
	e.cho_j = 0.25
	vo(q)


func bat_buff(giay: float) -> void:
	buff = giay
	dem_tre = 0.8
	nguoi.buff_j = self
	if not is_instance_valid(man):
		man = BONG.tao(R_MAN * 1.2, 0.1, 0.5)
		man.position = Vector3(0, 1.3, 0.1)
		nguoi.add_child(man)
		man.create_tween().tween_method(man.co, 0.3, R_MAN, 0.35).set_ease(Tween.EASE_OUT).set_trans(Tween.TRANS_BACK)


## nhan_vat.gd: màn nước đỡ bớt đòn.
func do_nuoc(luong: float) -> float:
	if buff <= 0.0:
		return luong
	PN.vong(tran, nguoi.position + Vector3(0, 1.0, 0.3), Vector3(0, 0, 1), 0.3, 0.8, 0.25, 1.0)
	return luong * (1.0 - DO)


func trung_j(_q: Node3D) -> void:
	pass


func bi_danh(_ai: Node3D, _luong: float) -> void:
	pass


func _tat_buff() -> void:
	buff = 0.0
	if is_instance_valid(nguoi) and nguoi.buff_j == self:
		nguoi.buff_j = null
	if is_instance_valid(man):
		if is_instance_valid(tran) and tran.is_inside_tree() and man.is_inside_tree():
			for i in 6:
				PN.bot(tran, man.global_position + Vector3(cos(i) * 0.9, sin(i * 1.7) * 0.7, 0.1), 0.6, 0.5)
		man.queue_free()
	man = null


func tan_het() -> void:
	for q: Variant in ds.keys():
		_bo(q)
	_tat_buff()


func _exit_tree() -> void:
	tan_het()


func _bo(q: Variant) -> void:
	for s in ds[q].ds:
		if is_instance_valid(s):
			s.queue_free()
	ds.erase(q)


func _no_bot(p: Vector3) -> void:
	var s := DUNG_HINH.tao("bt_bot", 8, 1, false)
	s.material_override.set_shader_parameter("phat", 1.2)
	s.scale *= 1.3
	s.position = p + Vector3(0, 0, 0.1)
	s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	tran.add_child(s)
	var tw := s.create_tween()
	tw.tween_property(s, "frame", 4, 0.16).from(2)
	tw.tween_callback(s.queue_free)


## Hơi thở cướp được lắc lư trôi về người, tới nơi thì hồi máu.
func _bay_ve(p: Vector3, tre: float) -> void:
	var s := DUNG_HINH.tao("bt_bot", 8, 1, false)
	s.material_override.set_shader_parameter("phat", 1.25)
	s.scale *= 1.1
	s.position = p
	s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	tran.add_child(s)
	var giay := clampf(p.distance_to(nguoi.position) / 11.0, 0.35, 0.95)
	var len_ := randf_range(0.7, 1.5)
	var pha := randf() * TAU
	var tw := s.create_tween().set_process_mode(Tween.TWEEN_PROCESS_PHYSICS)
	tw.tween_interval(tre + 0.02)
	tw.tween_method(func(u: float) -> void:
		if not is_instance_valid(nguoi):
			return
		var v := u * u * (3.0 - 2.0 * u)
		s.position = p.lerp(nguoi.position + Vector3(0, 1.0, 0.25), v) + Vector3(0.18 * sin(u * 11.0 + pha), len_ * sin(u * PI), 0)
		s.frame = int(u * 10.0) % 2, 0.0, 1.0, giay)
	tw.tween_callback(func() -> void:
		if is_instance_valid(self) and is_inside_tree():
			_hit_vao(s.position))
	tw.tween_callback(s.queue_free)


func _hit_vao(p: Vector3) -> void:
	var luong := minf(HOI * (2.0 if buff > 0.0 else 1.0), kho)
	kho -= luong
	cho_hoi += luong * nguoi.mau_toi_da
	if hoi_tre <= 0.0:
		hoi_tre = 0.22
	_no_bot(p)


func _xep(q: Node3D, e: Dictionary) -> void:
	for i in e.ds.size():
		var s: Sprite3D = e.ds[i]
		if is_instance_valid(s) and i < e.con:
			s.position = Vector3((i - 1) * 0.42, q.so.cao + 0.36 + q.cao + q.do_bay + 0.05 * sin(t * 4.0 + i * 1.6), 0.12)
			s.frame = int(t * 4.0 + i) % 2
			var het: bool = e.het < 1.5 and int(t * 10.0) % 2 == 0      # sắp lấy lại hơi: nhấp nháy
			s.visible = not het and q.hinh.visible


func _physics_process(delta: float) -> void:
	if not is_instance_valid(nguoi):
		return
	t += delta
	kho = minf(kho + KHO_GIAY * delta, KHO)
	if nguoi.mau <= 0.0:
		tan_het()
		return
	if buff > 0.0:
		buff -= delta
		if buff <= 0.0:
			_tat_buff()
	if cho_hoi > 0.0:
		hoi_tre -= delta
		if hoi_tre <= 0.0:
			nguoi.hoi_mau(cho_hoi)
			cho_hoi = 0.0
	for q: Variant in ds.keys():
		var e: Dictionary = ds[q]
		if not is_instance_valid(q) or not q.con_song():      # gục: hơi còn lại trôi hết về người
			var p: Vector3 = e.cho + Vector3(0, 1.4, 0.1)
			for i in e.con:
				_bay_ve(p + Vector3((i - 1) * 0.4, 0, 0), 0.06 * i)
			_bo(q)
			continue
		e.cho = q.position
		e.cho_j -= delta
		if e.nghi > 0.0:
			e.nghi -= delta
			if e.sac > 0.0:
				e.sac -= delta
				q.dang("sung", t * 8.0, 0.1)
				if randf() < delta * 7.0:
					PN.bot(tran, q.position + Vector3(randf_range(-0.2, 0.2), q.so.cao * 0.45 + q.cao, 0.25), 0.8, 0.5)
			if e.nghi <= 0.0:
				_bo(q)
			continue
		e.het -= delta
		_xep(q, e)
		if e.het <= 0.0:
			_bo(q)


func _process(delta: float) -> void:
	if not is_instance_valid(nguoi):
		return
	dem_tre -= delta
	dem.visible = buff > 0.0 and dem_tre <= 0.0
	if buff <= 0.0:
		return
	dem.text = "Nín thở %d" % ceili(buff)
	dem.modulate = Color(1.0, 0.45, 0.3) if buff < 3.0 else LAM.lightened(0.3)
	dem.position = nguoi.get_global_transform_interpolated().origin + Vector3(0, 3.7, 0.2)
	if is_instance_valid(man):
		man.hien(0.35 if buff < 2.0 and int(t * 8.0) % 2 == 0 else 0.8)
