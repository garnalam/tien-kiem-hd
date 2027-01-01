extends Node3D
## Nhiệm vụ 3 của Hàn Liệt: đứng giữa hai người lính. Còn trong vòng thì sói nhắm vào mình, đâm một nhát thì hai bên cùng đâm;
## ra khỏi hàng thì sói quay sang cắn người bên cạnh. Ai gục thì hàng vỡ, đánh lại đợt đang dở.

const NV := preload("res://ui/nhiem_vu/nhiem_vu.gd")
const VIEC := "res://ui/nhiem_vu/viec_nv.gd"
const HL := preload("res://ui/nhiem_vu/hoang_loan.gd")
const DOI := preload("res://ui/nhiem_vu/dong_doi.gd")
const VONG := preload("res://ui/nhiem_vu/vong_dung.gd")
const XA := 2.4              # rời chỗ quá chừng này là ra khỏi hàng
const CHO_VE := 0.8          # ra chừng này giây thì hàng mới hở (bị đẩy lùi một chút không sao)
const CAN_DAU := 13.0        # một con cắn trúng mất bấy nhiêu phần trăm mỗi giây
const KEU := ["Anh Liệt!", "Về hàng đi!", "Nó cắn tôi!", "Hở rồi!"]
const HO := ["Hây!", "Đâm!", "Giữ!"]

var may: Node3D
var so: Dictionary
var linh: Array[Dictionary] = []      # {n, suc, thanh}
var vong: Node3D
var dot := 0
var nghi := 1.6
var ngoai := 0.0
var cho_dam := 0.0
var cho_keu := 0.0


func _ready() -> void:
	dot = clampi(int(NV._t().dem), 0, so.dot.size() - 1)
	for d: Array in so.dong_doi:
		var x: Node3D = load(VIEC).tao_nguoi(d[0], "len")
		x.tu_lai = true
		x.name = "Linh%d" % linh.size()
		may.add_child(x)
		x.remove_from_group("nguoi_cho")
		var p: Vector3 = so.cho + d[1]
		x.global_position = Vector3(p.x, MatCao.cao_tai(p.x, p.z), p.z)
		x.reset_physics_interpolation()
		var o := Sprite3D.new()
		var a := Image.create(26, 4, false, Image.FORMAT_RGBA8)
		o.texture = ImageTexture.create_from_image(a)
		o.pixel_size = 0.0416667
		o.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
		o.position = Vector3(0, 3.3, 0.1)
		o.set_meta("a", a)
		x.add_child(o)
		linh.append({"n": x, "suc": 100.0, "thanh": o})
	vong = VONG.tao(so.cho, XA)
	add_child(vong)
	ChuyenCanh.bao(so.nhac, 6.0)


func _exit_tree() -> void:
	for l in linh:
		if is_instance_valid(l.n):
			l.n.queue_free()


func dong() -> String:
	return "Về lại hàng!" if ngoai > CHO_VE else "Giữ hàng: đợt %d/%d" % [dot + 1, so.dot.size()]


func cho_toi() -> Vector3:
	return so.cho


## Hàng vỡ hoặc nhân vật gục: ai cũng đứng dậy, đánh lại đợt này.
func vap() -> void:
	may._don_quai()
	nghi = 1.8
	ngoai = 0.0
	for l in linh:
		l.suc = 100.0


func _con() -> Array:
	return may.quai.filter(func(q: Variant) -> bool: return is_instance_valid(q) and q.con_song())


func _process(delta: float) -> void:
	for l in linh:
		_ve(l)
	if may.dang_noi() or may.dang_do:
		return
	var nv: CharacterBody3D = may.nguoi
	var v: Vector3 = nv.global_position - so.cho
	v.y = 0.0
	var trong: bool = v.length() < XA or nv.trang_thai == nv.KY_NANG
	ngoai = 0.0 if trong else ngoai + delta
	vong.dung(ngoai <= CHO_VE)
	if nghi > 0.0:
		nghi -= delta
		if nghi <= 0.0:
			_tha()
		return
	var con := _con()
	if con.is_empty():
		dot += 1
		nghi = 1.8
		if dot >= so.dot.size():
			set_process(false)
			NV.xong_kich()
			return
		NV.ghi_kich(dot)
		return
	_dam_cung(delta, nv)
	cho_keu -= delta
	for q in con:
		if q.trang_thai == q.DAO:
			q._doi(q.DUOI)                     # đói lắm rồi, không bỏ về
	if ngoai <= CHO_VE:
		for l in linh:
			l.suc = minf(l.suc + 6.0 * delta, 100.0)
		return
	for q in con:
		var gan: Dictionary = linh[0]
		for l in linh:
			if l.n.global_position.distance_to(q.global_position) < gan.n.global_position.distance_to(q.global_position):
				gan = l
		q.bi_du(gan.n.global_position, 0.3)
		if gan.n.global_position.distance_to(q.global_position) < q.so.tam + 0.5:
			gan.suc -= CAN_DAU * delta
			if cho_keu <= 0.0:
				cho_keu = 1.1
				HL.keu(gan.n, KEU.pick_random())
	if linh.any(func(l: Dictionary) -> bool: return l.suc <= 0.0):
		may._do_day(so)


func _tha() -> void:
	for t: Array in so.dot[dot]:
		var q: Node3D = may.nguoi.tran._tha(t[0], so.cho + t[1], true)
		may.quai.append(q)
		q._doi(q.DUOI)


## Nhân vật ra đòn thì cả hàng đâm cùng một nhịp.
func _dam_cung(delta: float, nv: CharacterBody3D) -> void:
	cho_dam -= delta
	if cho_dam > 0.0 or ngoai > 0.0 or not nv.trang_thai in [nv.CHEM, nv.CHIEU, nv.KY_NANG]:
		return
	cho_dam = 0.55
	for l in linh:
		if DOI.dam(l.n, may, nv.sat_thuong * 0.8, so.huong) and randf() < 0.3:
			HL.keu(l.n, HO.pick_random(), 0.7)


func _ve(l: Dictionary) -> void:
	HL.buoc(l.n, Vector3.ZERO, 0.0, get_process_delta_time(), l.suc < 60.0)
	var a: Image = l.thanh.get_meta("a")
	a.fill(Color(0.08, 0.05, 0.08))
	a.fill_rect(Rect2i(1, 1, maxi(int(24.0 * l.suc / 100.0), 0), 2), Color(0.45, 0.85, 0.45) if l.suc > 45.0 else Color(0.95, 0.35, 0.25))
	l.thanh.texture.update(a)
