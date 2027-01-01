extends Node3D
## Đàn Tên Độc, chiêu 3 của phái Cung (chieu_moi_cung.gd): mười sáu mũi tên tẩm nhựa chờ sau lưng, đi theo người. Mỗi đòn J, K phóng thêm ba mũi thẳng vào quái trước mặt;
## con nào dính đủ ba mũi thì bị ăn mòn. Hết giờ, đổi nhân vật hay gục thì đàn tên tan. Hình do ve_cung_doc.gd vẽ.

const TT := preload("res://chien_dau/ten_thang.gd")
const VD := preload("res://chien_dau/ve_cung_doc.gd")
const NHUA := Color("b2e236")
const SO_MUI := 16
const TAM := 13.0
const NHIP := 0.05              # hai mũi cách nhau bấy nhiêu giây
const TOC := 36.0
const SUC := 0.5                # mỗi mũi; trước mặt chỉ có một hai con thì mỗi con lãnh nhiều mũi, mỗi mũi nhẹ hơn (GIAM)
const GIAM := [1.0, 0.5, 0.75]
const DU := 3                   # dính mấy mũi thì ăn mòn

var tran: Node3D
var nguoi: CharacterBody3D
var bo_dau := ""
var ve: Node3D
var buff := 0.0
var sat := 120.0
var don_cu: Array = []
var cho_ban := -1.0
var loat: Array = []            # mũi chờ phóng: [còn mấy giây, mũi thứ mấy trong loạt]
var dinh := {}                  # quái -> đã dính mấy mũi
var lan := 0
var vang_dan := 0.0             # đàn tên biến mất bao lâu rồi (chiêu 5 vừa phóng hết)
var dem: Label3D
var dem_tre := 0.0
var tan_roi := false


static func cua(n: CharacterBody3D) -> Node3D:
	var cu: Variant = n.get_meta("dan_ten") if n.has_meta("dan_ten") else null
	return cu if is_instance_valid(cu) and not cu.tan_roi and cu.bo_dau == n.bo_hinh else null


static func bat(n: CharacterBody3D, sat_: float, giay: float) -> Node3D:
	var k := cua(n)
	if k == null:
		k = load("res://chien_dau/dan_ten.gd").new()
		k.nguoi = n
		k.tran = n.tran
		k.bo_dau = n.bo_hinh
		k.ve = VD.lay(n)
		k.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
		n.tran.add_child(k)
		n.set_meta("dan_ten", k)
	k.sat = sat_
	k.buff = giay
	k.dem_tre = 0.8
	n.buff_j = k
	k.ve.goi_dan(SO_MUI, giay)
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


## Hai hàm quái gọi trên mọi phép cường hoá; phép này tính theo lúc ra đòn nên không cần.
func trung_j(_q: Node3D) -> void:
	pass


func bi_danh(_ai: Node3D, _luong: float) -> void:
	pass


func tan_het() -> void:
	if tan_roi:
		return
	tan_roi = true
	if is_instance_valid(ve):
		ve.tan_dan()
	queue_free()


func _exit_tree() -> void:
	if is_instance_valid(nguoi) and nguoi.buff_j == self:
		nguoi.buff_j = null


func _physics_process(delta: float) -> void:
	if tan_roi:
		return
	if not is_instance_valid(nguoi) or nguoi.bo_hinh != bo_dau or nguoi.mau <= 0.0 or not is_instance_valid(ve):
		tan_het()
		return
	buff -= delta
	if buff <= 0.0:
		tan_het()
		return
	vang_dan = vang_dan + delta if ve.dan_.is_empty() else 0.0
	if vang_dan > 0.6 and buff > 0.6:
		ve.goi_dan(SO_MUI, buff)
	var nay := _don()
	if nay != don_cu and not nay.is_empty():
		cho_ban = 0.12
	don_cu = nay
	if cho_ban >= 0.0:
		cho_ban -= delta
		if cho_ban < 0.0:
			for i in 3:
				loat.append([NHIP * i, i])
	for x: Array in loat:
		x[0] -= delta
		if x[0] <= 0.0:
			_phong(x[1])
	loat = loat.filter(func(x: Array) -> bool: return x[0] > 0.0)


## Quái trước mặt: con đang nhắm trước, rồi tới con gần. Thú hiền thì chỉ bắn khi chính nó đang bị nhắm.
func _truoc_mat(h: Vector3) -> Array:
	var nham: Node3D = nguoi.muc_tieu()
	var xa := func(q: Node3D) -> float: return -1.0 if q == nham else q.position.distance_to(nguoi.position)
	var ds := get_tree().get_nodes_in_group("quai").filter(func(q: Node3D) -> bool:
		var w := (q.position - nguoi.position) * Vector3(1, 0, 1)
		return q.con_song() and (q == nham or not q.so.has("hien")) and w.length() < TAM and (w.length() < 0.9 or w.normalized().dot(h) > 0.45))
	ds.sort_custom(func(a: Node3D, b: Node3D) -> bool: return xa.call(a) < xa.call(b))
	return ds


func _phong(i: int) -> void:
	var h: Vector3 = nguoi.nhin()
	var ds := _truoc_mat(h)
	var tu_: Vector3 = nguoi.position + Vector3(0, 1.5, 0)
	if not ve.dan_.is_empty():
		lan += 7
		tu_ = ve.lay_dan(lan % ve.dan_.size())
		ve.sao(tu_ + ve.MAY * 0.3, 0.3, 4, 0.07)
	if ds.is_empty():
		TT.ban(ve, tu_, null, tu_ + h * 9.0, {"giay": 9.0 / TOC, "o": 0})
		return
	var q: Node3D = ds[i % ds.size()]
	var cuoi := q.position + Vector3(0, 0.9 + q.cao, 0)
	var w := (q.position - nguoi.position) * Vector3(1, 0, 1)
	TT.ban(ve, tu_, q, cuoi, {"giay": maxf(tu_.distance_to(cuoi) / TOC, 0.05), "o": 0, "trung": _trung.bind(w.normalized() if w.length() > 0.3 else h, GIAM[ds.size()] if ds.size() < 3 else 1.0)})


func _trung(q: Node3D, h: Vector3, he: float) -> void:
	dinh[q] = dinh.get(q, 0) + 1
	if dinh[q] >= DU:
		dinh.erase(q)
		ve.trung_doc(q, h, 6)
		ve.no_nhua(q.position + Vector3(0, 0.95 + q.cao, 0.3), h, 1.0)
		if ve.ho_.size() < 5:
			ve.ho(q.position, 0.75)
		q.bi_doc(3.0, sat * 0.05)
	else:
		ve.trung_doc(q, h, mini(ve.phu_[q].n + 1, 4) if ve.phu_.has(q) else 2)
	q.hut_mau(sat * SUC * he * randf_range(0.92, 1.08), NHUA, 0.9)


func _process(delta: float) -> void:
	if tan_roi or not is_instance_valid(nguoi):
		return
	dem_tre -= delta
	dem.visible = dem_tre <= 0.0
	dem.text = "%d giây" % ceili(buff)
	dem.modulate = Color(1.0, 0.45, 0.3) if buff < 3.0 else NHUA
	dem.position = nguoi.get_global_transform_interpolated().origin + Vector3(0, 3.7, 0.2)
