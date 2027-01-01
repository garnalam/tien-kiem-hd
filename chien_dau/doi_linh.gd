extends Node3D
## Đội lính của chiêu Điểm Binh (phái Giáo): bốn bóng lính xếp hàng sau lưng, đi đâu theo đó. Người chơi ra đòn nào (J, K, chiêu) thì cả đội xông lên đâm theo,
## đâm xong chạy về hàng. Trên đầu người có số lính và số giây còn lại. Đổi nhân vật, gục, hết giờ thì tan.

const BL := preload("res://chien_dau/bong_linh.gd")
const DUNG_HINH := preload("res://chien_dau/dung_hinh.gd")
const VANG := Color(1.0, 0.86, 0.45)
const TAM := 6.5
const SUC := 0.28                 # mỗi nhát đâm của một lính
const HANG := [Vector2(-1.5, -0.9), Vector2(-1.5, 0.9), Vector2(-2.7, -0.5), Vector2(-2.7, 0.5)]      # lùi sau lưng, lệch ngang

var tran: Node3D
var nguoi: CharacterBody3D
var bo_dau := ""
var linh: Array = []             # {l: bóng lính, q: quái đang nhắm, cho: chỗ đứng đâm, viec: "", trung, tre}
var con := 0.0
var sat := 120.0
var dem: Label3D
var dem_tre := 0.8
var don_cu: Array = []
var tan_roi := false
var mat := Vector3.RIGHT
var luot := 0


static func cua(n: CharacterBody3D) -> Node3D:
	var cu: Variant = n.get_meta("doi_linh") if n.has_meta("doi_linh") else null
	return cu if is_instance_valid(cu) and not cu.tan_roi and cu.bo_dau == n.bo_hinh else null


static func goi(n: CharacterBody3D, giay: float, sat_: float) -> Node3D:
	var k := cua(n)
	if k == null:
		k = load("res://chien_dau/doi_linh.gd").new()
		k.nguoi = n
		k.tran = n.tran
		k.bo_dau = n.bo_hinh
		k.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
		n.tran.add_child(k)
		n.set_meta("doi_linh", k)
	k.con = giay
	k.sat = sat_
	k.dem_tre = 0.8
	return k


func _ready() -> void:
	mat = nguoi.nhin()
	for i in HANG.size():
		linh.append({"l": BL.tha(tran, _cho(i), mat, INF, 0.12 + 0.07 * i), "q": null, "viec": "", "trung": false, "tre": 0.0})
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


func _cho(i: int) -> Vector3:
	var h: Vector2 = HANG[i]
	return nguoi.position + mat * h.x + Vector3(-mat.z, 0, mat.x) * h.y


## Người chơi đang ra đòn gì; đổi so với nhịp trước là vừa ra đòn mới.
func _don() -> Array:
	match nguoi.trang_thai:
		nguoi.CHEM: return ["j", nguoi.don]
		nguoi.CHIEU: return ["k"]
		nguoi.DAM: return ["d"]
		nguoi.KY_NANG: return ["kn", nguoi.chieu_nay.get_instance_id() if is_instance_valid(nguoi.chieu_nay) else 0]
	return []


func tan_het() -> void:
	if tan_roi:
		return
	tan_roi = true
	for e in linh:
		if is_instance_valid(e.l):
			e.l.bien()
	queue_free()


func _physics_process(delta: float) -> void:
	con -= delta
	if not is_instance_valid(nguoi) or nguoi.bo_hinh != bo_dau or nguoi.mau <= 0.0 or con <= 0.0:
		tan_het()
		return
	if Vector2(nguoi.van.x, nguoi.van.z).length() > 1.0 and nguoi.trang_thai == nguoi.THUONG:
		mat = Vector3(nguoi.van.x, 0, nguoi.van.z).normalized()
	var nay := _don()
	if nay != don_cu and not nay.is_empty():
		_xong_len()
	don_cu = nay
	for i in linh.size():
		_mot(linh[i], i, delta)


func _quai_gan() -> Array:
	var nham: Node3D = nguoi.muc_tieu()
	var ds := get_tree().get_nodes_in_group("quai").filter(func(q: Node3D) -> bool:
		return q.con_song() and q.position.distance_to(nguoi.position) <= TAM and (q == nham or not q.so.has("hien")))
	ds.sort_custom(func(a: Node3D, b: Node3D) -> bool:
		return (-1.0 if a == nham else a.position.distance_to(nguoi.position)) < (-1.0 if b == nham else b.position.distance_to(nguoi.position)))
	return ds


## Cả đội xông lên: hai người đâm con đang nhắm, hai người đâm con kế bên (nếu có).
func _xong_len() -> void:
	var ds := _quai_gan()
	luot += 1
	for i in linh.size():
		var e: Dictionary = linh[i]
		if e.viec != "" and e.viec != "ve":
			continue
		e.q = ds[(i / 2) % mini(ds.size(), 2)] if not ds.is_empty() else null
		e.viec = "toi"
		e.tre = 0.03 * i
		e.trung = false


func _mot(e: Dictionary, i: int, delta: float) -> void:
	var l: Node3D = e.l
	if not is_instance_valid(l) or l.tre > 0.0:
		return
	var toi := _cho(i)
	var toc := 9.0
	if e.viec == "toi":
		e.tre -= delta
		var q: Variant = e.q
		if not is_instance_valid(q) or not q.con_song():      # không có quái thì đâm ngay trước hàng
			if e.tre <= 0.0:
				l.dam(mat, 0.8)
				e.viec = "dam"
				e.trung = true
			return
		var phia := Vector3(1.0 if i % 2 == 0 else -1.0, 0, 0.35 if i < 2 else -0.35).normalized()      # đứng hai bên con quái, đâm vào
		toi = q.position + phia * (1.7 + float(q.so.get("than", 0.4)) - 0.4)
		toc = 24.0
		if l.position.distance_to(toi) < 0.35 and e.tre <= 0.0:
			l.dam(q.position - l.position, 0.5)
			e.viec = "dam"
			return
	elif e.viec == "dam":
		if not e.trung and l.dam_t >= l.CHAM:
			e.trung = true
			if is_instance_valid(e.q) and e.q.con_song() and e.q.position.distance_to(l.position) < 3.6:
				tran.no_vang(e.q.position + Vector3(0, 0.8 + 0.15 * i, 0.3), 0.45)
				e.q.hut_mau(sat * SUC * randf_range(0.92, 1.08), Color(1.0, 0.86, 0.4), 0.9)
		if not l.dang_dam():
			e.viec = "ve"
		return
	var v := (toi - l.position) * Vector3(1, 0, 1)
	var xa := v.length()
	if e.viec == "ve" and xa < 0.3:
		e.viec = ""
	l.chay = xa > 0.25
	if xa > 9.0:      # người vừa nhảy bản đồ hay lướt quá xa: hiện lại ngay bên cạnh
		l.position = toi
		l.t = 0.0
	elif l.chay:
		l.position += v.normalized() * minf(maxf(toc, xa * 5.0) * delta, xa)
		l.nhin(v)
	elif e.viec == "":
		l.nhin(mat)
	l.position.y = MatCao.cao_tai(l.position.x, l.position.z)


func _process(delta: float) -> void:
	if tan_roi or not is_instance_valid(nguoi):
		return
	dem_tre -= delta
	dem.visible = dem_tre <= 0.0
	dem.text = "%d lính  %d giây" % [linh.size(), ceili(con)]
	dem.modulate = Color(1.0, 0.45, 0.3) if con < 3.0 else VANG
	dem.position = nguoi.get_global_transform_interpolated().origin + Vector3(0, 3.7, 0.2)
