extends Node3D
## BẢN CẤT KHO, đi cùng chieu_moi_cung_ban2.gd. Bản sau nó: gio_hat_ban3.gd (cũng cất kho).
## Hạt bồ công anh bám trên quái (chiêu mới phái Cung, chieu_moi_cung_ban2.gd). Con nào dính hạt thì đầu có một bông nhỏ, tên sau tự lượn vòng tìm tới:
## mỗi đòn J, K của người chơi có thêm một mũi vòng tới một con dính hạt; đang có buff Hai Ngón Tay thì mỗi con dính hạt một mũi, J trúng ai thì gieo hạt lên con ấy.
## Con dính hạt gục thì hạt bay sang con gần nhất. Đổi nhân vật hay gục thì tan hết.

const DUNG_HINH := preload("res://chien_dau/dung_hinh.gd")
const TL := preload("res://chien_dau/ten_luon.gd")
const NGOC := Color(0.8, 1.0, 0.86)
const GIAY := 8.0               # hạt bám bao lâu
const TAM := 13.0
const NHIEU := 6                # buff: nhiều nhất mấy mũi một lần
const SUC := 0.35               # mũi vòng lúc thường
const SUC_BUFF := 0.5

var tran: Node3D
var nguoi: CharacterBody3D
var bo_dau := ""
var hat := {}                   # quái -> {con: giây, s: hình, cho: chỗ đứng lần cuối}
var buff := 0.0
var sat := 120.0
var don_cu: Array = []
var cho_ban := -1.0
var ben := 1.0
var dem: Label3D
var dem_tre := 0.0
var tan_roi := false


static func cua(n: CharacterBody3D) -> Node3D:
	var cu: Variant = n.get_meta("gio_hat") if n.has_meta("gio_hat") else null
	return cu if is_instance_valid(cu) and not cu.tan_roi and cu.bo_dau == n.bo_hinh else null


static func lay(n: CharacterBody3D, sat_: float) -> Node3D:
	var k := cua(n)
	if k == null:
		k = load("res://chien_dau/gio_hat_ban2.gd").new()
		k.nguoi = n
		k.tran = n.tran
		k.bo_dau = n.bo_hinh
		k.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
		n.tran.add_child(k)
		n.set_meta("gio_hat", k)
	k.sat = sat_
	return k


func _ready() -> void:
	don_cu = _don()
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


func _don() -> Array:
	match nguoi.trang_thai:
		nguoi.CHEM: return ["j", nguoi.don]
		nguoi.CHIEU: return ["k"]
		nguoi.DAM: return ["d"]
	return []


func bat_buff(giay: float) -> void:
	buff = giay
	dem_tre = 0.8
	nguoi.buff_j = self


func bam(q: Node3D, giay := GIAY) -> void:
	if tan_roi or not is_instance_valid(q) or not q.con_song():
		return
	if hat.has(q):
		hat[q].con = maxf(hat[q].con, giay)
		return
	var s := DUNG_HINH.tao("kn_cu_bnho", 8, 2, false)
	s.frame = 4
	s.offset = Vector2(4, 35)            # gốc cuống ngay trên đầu con quái
	s.material_override.set_shader_parameter("phat", 0.9)
	s.scale *= 0.5
	q.add_child(s)
	s.position = Vector3(0, q.so.cao - 1.15, 0.12)
	hat[q] = {"con": giay, "s": s, "cho": q.position, "t": 0.0}


## Các con đang dính hạt trong tầm, gần người trước.
func con_dinh(tru: Node3D = null) -> Array:
	var ds := hat.keys().filter(func(q: Variant) -> bool:
		return is_instance_valid(q) and q != tru and q.con_song() and q.position.distance_to(nguoi.position) <= TAM)
	ds.sort_custom(func(a: Node3D, b: Node3D) -> bool: return a.position.distance_to(nguoi.position) < b.position.distance_to(nguoi.position))
	return ds


## Bắn một mũi vòng từ người tới con quái.
func ten_vong(q: Node3D, suc: float, co := 1.2) -> void:
	ben = -ben
	var xa := q.position.distance_to(nguoi.position)
	TL.ban(tran, nguoi.position + Vector3(0, 1.0, 0.05), q, q.position, {"huong": nguoi.nhin(), "ben": ben, "vong": randf_range(1.2, 2.0), "sau": randf_range(0.9, 1.5),
		"giay": clampf(xa / 17.0, 0.25, 0.65) + 0.14, "co": co, "trung": _trung_vong.bind(suc)})


func _trung_vong(q: Node3D, suc: float) -> void:
	load("res://chien_dau/phep_gio.gd").no_la(tran, q.position + Vector3(randf_range(-0.2, 0.2), 0.8 + q.cao, 0.25), 0.65)
	q.hut_mau(sat * suc * randf_range(0.92, 1.08), NGOC, 0.9)


## Quái gọi: J, K vừa trúng con này (chỉ lúc có buff).
func trung_j(q: Node3D) -> void:
	bam(q)


func bi_danh(_ai: Node3D, _luong: float) -> void:
	pass


func tan_het() -> void:
	if tan_roi:
		return
	tan_roi = true
	for q: Variant in hat:
		if is_instance_valid(hat[q].s):
			hat[q].s.queue_free()
	hat.clear()
	_tat_buff()
	queue_free()


func _tat_buff() -> void:
	buff = 0.0
	if is_instance_valid(nguoi) and nguoi.buff_j == self:
		nguoi.buff_j = null


func _exit_tree() -> void:
	_tat_buff()


func _physics_process(delta: float) -> void:
	if not is_instance_valid(nguoi) or nguoi.bo_hinh != bo_dau or nguoi.mau <= 0.0:
		tan_het()
		return
	if buff > 0.0:
		buff -= delta
		if buff <= 0.0:
			_tat_buff()
	_nuoi(delta)
	var nay := _don()
	if nay != don_cu and not nay.is_empty():
		cho_ban = 0.12
	don_cu = nay
	if cho_ban >= 0.0:
		cho_ban -= delta
		if cho_ban < 0.0:
			_ban_theo()
	if hat.is_empty() and buff <= 0.0 and cho_ban < 0.0:
		tan_het()


func _ban_theo() -> void:
	var nham: Node3D = nguoi.muc_tieu()
	if buff > 0.0:
		for q: Node3D in con_dinh().slice(0, NHIEU):
			ten_vong(q, SUC_BUFF)
		return
	var ds := con_dinh(nham)
	if ds.is_empty():
		ds = con_dinh()
	if not ds.is_empty():
		ten_vong(ds[0], SUC)


func _nuoi(delta: float) -> void:
	for q: Variant in hat.keys():
		var e: Dictionary = hat[q]
		e.con -= delta
		if is_instance_valid(q) and q.con_song():
			e.cho = q.position
			e.t += delta
			if is_instance_valid(e.s):
				e.s.frame = mini(4 + int(e.t * 14.0), 8) if e.con > 0.35 else mini(9 + int((0.35 - e.con) * 14.0), 13)
				e.s.position.y = q.so.cao - 1.15 + q.cao
				e.s.rotation.z = sin(e.t * 3.0) * 0.12
			if e.con <= 0.0:
				_bo(q)
			continue
		var con_: float = e.con
		var p: Vector3 = e.cho
		_bo(q)
		if con_ > 0.8:
			_bay_sang(p, con_)


func _bo(q: Variant) -> void:
	if is_instance_valid(hat[q].s):
		hat[q].s.queue_free()
	hat.erase(q)


## Con dính hạt vừa gục: hạt bay sang con gần nhất chưa dính, thêm chút giờ.
func _bay_sang(p: Vector3, con_: float) -> void:
	var gan: Node3D = null
	var xa := 5.5
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		var x := q.position.distance_to(p)
		if x < xa and q.con_song() and not hat.has(q) and not q.so.has("hien"):
			xa = x
			gan = q
	for i in 4:
		TL.hat_bay(tran, p + Vector3(0, 0.8, 0.1), ((gan.position - p) if gan else Vector3(randf_range(-1, 1), 1.0, 0)) + Vector3(randf_range(-0.4, 0.4), randf_range(0.2, 0.8), 0), 0.7, 1.2)
	if gan:
		var tw := create_tween()
		tw.tween_interval(0.4)
		tw.tween_callback(_bam_sau.bind(weakref(gan), maxf(con_, 4.0)))


func _bam_sau(q: WeakRef, con_: float) -> void:
	bam(q.get_ref(), con_)


func _process(delta: float) -> void:
	if tan_roi or not is_instance_valid(nguoi):
		return
	dem_tre -= delta
	dem.visible = buff > 0.0 and dem_tre <= 0.0
	dem.text = "%d hạt  %d giây" % [hat.size(), ceili(buff)]
	dem.modulate = Color(1.0, 0.45, 0.3) if buff < 3.0 else NGOC
	dem.position = nguoi.get_global_transform_interpolated().origin + Vector3(0, 3.7, 0.2)
