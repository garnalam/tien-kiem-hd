extends Node3D
## BẢN CẤT KHO, đi cùng chieu_moi_cung_ban3.gd.
## Hạt bồ công anh bám trên quái (chiêu mới phái Cung, chieu_moi_cung.gd). Con nào dính hạt thì đầu có một bông nhỏ, tên sau tự tìm tới:
## mỗi đòn J, K của người chơi có thêm một mũi bay thẳng tới một con dính hạt; đang có buff Hai Ngón Tay thì ba mũi chờ sau lưng phóng ra nối nhau, mỗi con dính hạt
## một mũi (ít nhất ba mũi), J trúng ai thì gieo hạt lên con ấy. Con dính hạt gục thì hạt bay sang con gần nhất. Đổi nhân vật hay gục thì tan hết. Hình do ve_cung.gd vẽ.

const TT := preload("res://chien_dau/ten_thang.gd")
const VC := preload("res://chien_dau/ve_cung.gd")
const NGOC := Color(0.8, 1.0, 0.86)
const GIAY := 8.0               # hạt bám bao lâu
const TAM := 13.0
const NHIEU := 6                # buff: nhiều nhất mấy con một lần
const NHIP := 0.06              # buff: hai mũi cách nhau bấy nhiêu giây
const TOC := 36.0
const SUC := 0.35               # mũi kèm lúc thường
const SUC_BUFF := 0.5

var tran: Node3D
var nguoi: CharacterBody3D
var bo_dau := ""
var ve: Node3D
var hat := {}                   # quái -> {con: giây còn lại, t: bám bao lâu rồi, cho: chỗ đứng lần cuối}
var buff := 0.0
var sat := 120.0
var don_cu: Array = []
var cho_ban := -1.0
var loat: Array = []            # tên của buff chờ phóng: [còn mấy giây, quái, sức, mũi thứ mấy]
var dem: Label3D
var dem_tre := 0.0
var tan_roi := false


static func cua(n: CharacterBody3D) -> Node3D:
	var cu: Variant = n.get_meta("gio_hat") if n.has_meta("gio_hat") else null
	return cu if is_instance_valid(cu) and not cu.tan_roi and cu.bo_dau == n.bo_hinh else null


static func lay(n: CharacterBody3D, sat_: float) -> Node3D:
	var k := cua(n)
	if k == null:
		k = load("res://chien_dau/gio_hat_ban3.gd").new()
		k.nguoi = n
		k.tran = n.tran
		k.bo_dau = n.bo_hinh
		k.ve = VC.lay_ve(n)
		k.ve.gh = k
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
	hat[q] = {"con": giay, "cho": q.position, "t": 0.0}


## Các con đang dính hạt trong tầm, gần người trước.
func con_dinh(tru: Node3D = null) -> Array:
	var ds := hat.keys().filter(func(q: Variant) -> bool:
		return is_instance_valid(q) and q != tru and q.con_song() and q.position.distance_to(nguoi.position) <= TAM)
	ds.sort_custom(func(a: Node3D, b: Node3D) -> bool: return a.position.distance_to(nguoi.position) < b.position.distance_to(nguoi.position))
	return ds


## Bắn một mũi thẳng từ chỗ tu_ tới con quái, mất máu lặng lẽ (không khựng).
func _ban(tu_: Vector3, q: Node3D, suc: float) -> void:
	var cuoi := q.position + Vector3(0, 0.9 + q.cao, 0)
	var h := (cuoi - tu_).normalized()
	ve.khi(tu_ + h * 0.3, h, 0.5, 0.18)
	TT.ban(ve, tu_, q, cuoi, {"giay": maxf(tu_.distance_to(cuoi) / TOC, 0.05), "o": 0, "trung": _trung.bind(suc, h)})


func _trung(q: Node3D, suc: float, h: Vector3) -> void:
	ve.xuyen(q.position + Vector3(0, randf_range(0.7, 1.1) + q.cao, 0.25), h, 0.7)
	ve.cam_quai(q, h, 0, 0.5)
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
	_phong(delta)
	if hat.is_empty() and buff <= 0.0 and cho_ban < 0.0 and loat.is_empty():
		tan_het()


func _ban_theo() -> void:
	var nham: Node3D = nguoi.muc_tieu()
	if buff > 0.0:
		var co := con_dinh().slice(0, NHIEU)
		if co.is_empty():
			return
		var suc: float = SUC_BUFF * [1.0, 0.5, 0.75][co.size()] if co.size() < 3 else SUC_BUFF      # một hai con thì mỗi con lãnh nhiều mũi, mỗi mũi nhẹ hơn
		for i in maxi(co.size(), 3):
			loat.append([NHIP * i, weakref(co[i % co.size()]), suc, i])
		return
	var ds := con_dinh(nham)
	if ds.is_empty():
		ds = con_dinh()
	if not ds.is_empty():
		_ban(nguoi.position + Vector3(0, 1.45, 0.05) + nguoi.nhin() * 0.7, ds[0], SUC)


## Loạt tên của buff: tới giờ mũi nào thì phóng mũi ấy.
func _phong(delta: float) -> void:
	for x: Array in loat:
		x[0] -= delta
		var q: Node3D = x[1].get_ref()
		if x[0] <= 0.0 and q and q.con_song():
			_ban(ve.lay_san(x[3]), q, x[2])
	loat = loat.filter(func(x: Array) -> bool: return x[0] > 0.0)


func _nuoi(delta: float) -> void:
	for q: Variant in hat.keys():
		var e: Dictionary = hat[q]
		e.con -= delta
		if is_instance_valid(q) and q.con_song():
			e.cho = q.position
			e.t += delta
			if e.con <= 0.0:
				_bo(q)
			continue
		var con_: float = e.con
		var p: Vector3 = e.cho
		_bo(q)
		if con_ > 0.8:
			_bay_sang(p, con_)


func _bo(q: Variant) -> void:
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
	ve.vo_nho(p + Vector3(0, 0.9, 0.1), 6, 1.6)
	if gan:
		for i in 4:
			ve.hat_bay(p + Vector3(0, 0.8, 0.1), (gan.position - p) * 1.6 + Vector3(randf_range(-0.4, 0.4), randf_range(0.2, 0.8), 0), 0.7)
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
