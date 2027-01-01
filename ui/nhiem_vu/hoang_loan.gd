extends Node3D
## Người trong sân Đài Tuyển Người hoảng loạn chạy tán loạn (nhiệm vụ 6 của Thẩm Dạ). viec_nv.gd tạo nút này khi bước đang làm có `hoang`.
## Người có sẵn trong bản đồ cũng chạy, thêm người cho đủ TONG; lính gác đứng lại chỉ đường. Bỏ nút này đi thì ai về chỗ nấy.

const NGUOI := preload("res://ui/nhiem_vu/nguoi_truyen.gd")
const PHONG := preload("res://ui/phong_chu/ark_pixel_12.ttf")
const TONG := 20
const HINH_THEM := ["ban_nu", "ba_gia", "thu_sinh", "tieu_thu", "thi_sinh_nu", "tre_con"]
## Lối chạy quanh sân: các điểm trống, nối nhau theo NOI. Điểm RA là sát cổng nam.
const DIEM: Array[Vector3] = [
	Vector3(0, 0, 8.0), Vector3(-6, 0, 6.2), Vector3(-11.7, 0, 5.2), Vector3(-11.7, 0, -2), Vector3(-11.7, 0, -12.4), Vector3(-5, 0, -13.2),
	Vector3(5, 0, -13.2), Vector3(11.7, 0, -12.4), Vector3(11.7, 0, -4), Vector3(11.7, 0, 4), Vector3(6, 0, 6.2),
	Vector3(-17, 0, 5.2), Vector3(16, 0, 8)]
const NOI := [[1, 10], [0, 2], [1, 3, 11], [2, 4], [3, 5], [4, 6], [5, 7], [6, 8], [7, 9], [8, 10, 12], [9, 0], [2], [9]]
const VE_CONG := [0, 0, 1, 2, 3, 4, 7, 8, 9, 10, 0, 2, 9]      # từ mỗi điểm, điểm kế tiếp trên đường ra cổng nam
const LE := Vector3(0.3, 0, 0.7)                             # mỗi người chạy lệch sang bên một chút; hai bên đài lối hẹp nên lệch ít
const NGOAI := Vector3(0, 0, 11.6)
const KEU := ["Chạy đi!", "Cứu với!", "Đừng đẩy!", "Tránh ra!", "Bọn Hắc Vực!", "Trời ơi!"]
const KEU_HAI := ["Lưỡi hái kìa!", "Hắn tới đấy!", "Chạy mau!", "Cứu với!", "Đừng ngoái lại!"]
const KEU_BE := ["Mẹ ơi!", "Bà ơi!", "Con sợ!"]
const KEU_LINH := ["Lối này!", "Ra cổng nam!", "Đừng xô nhau!", "Cúi đầu xuống!"]

var may: Node3D
var ds: Array[Dictionary] = []      # mỗi người: {n, tu, toi, le, toc, dung, ra, san, cu}
var linh: Array[Node3D] = []
var co_hai := false                 # kẻ cầm lưỡi hái đã ra
var cho_keu := 0.4


func _ready() -> void:
	for n in get_tree().get_nodes_in_group("nguoi_cho"):
		if may.is_ancestor_of(n) or not "huong_dung" in n:
			continue
		n.remove_from_group("nguoi_cho")            # đang loạn, không bắt chuyện được
		n.set_process(false)
		if String(n.name).begins_with("Gac"):
			linh.append(n)
		else:
			_them(n, true, n.global_position)
	var nv: Vector3 = may.nguoi.global_position
	var xa: Array = range(DIEM.size()).filter(func(i: int) -> bool: return DIEM[i].distance_to(nv) > 9.0)
	while ds.size() < TONG:
		var i := ds.size()
		var ten: String = HINH_THEM[i % HINH_THEM.size()]
		var x := NGUOI.new()
		x.anh = load("res://canh/nguoi/%s.png" % ten)
		x.khoi = load("res://canh/nguoi/%s_khoi.png" % ten)
		x.co = 0.8 if ten == "tre_con" else 1.0
		x.tu_lai = true
		x.name = "Chay%d" % i
		add_child(x)
		x.remove_from_group("nguoi_cho")
		_them(x, false, DIEM[xa[i % xa.size()]])


func _them(n: Node3D, san: bool, p: Vector3) -> void:
	var tu := _gan(p)
	var x := {"n": n, "tu": tu, "toi": NOI[tu].pick_random(), "le": Vector3(randf_range(-LE.x, LE.x), 0, randf_range(-LE.z, LE.z)),
			"toc": randf_range(3.6, 5.0), "dung": 0.0, "ra": false, "san": san, "cu": n.global_position}
	if san:
		x.toi = tu
	else:
		n.global_position = p + x.le
		_len_dat(n)
	ds.append(x)


## Mọi người về chỗ cũ, như chưa có gì.
func _exit_tree() -> void:
	for x in ds:
		if x.san and is_instance_valid(x.n) and x.n.is_inside_tree():
			x.n.visible = true
			x.n.global_position = x.cu
			_tra(x.n)
	for n in linh:
		if is_instance_valid(n) and n.is_inside_tree():
			_tra(n)
	ds.clear()
	linh.clear()


func _tra(n: Node3D) -> void:
	n.hinh.position.x = 0.0
	n.set_process(true)
	n.add_to_group("nguoi_cho")


## Vào lại giữa chừng: chỉ còn bấy nhiêu người trong sân.
func con_lai(so: int) -> void:
	while _o_lai().size() > so:
		var x: Dictionary = _o_lai().back()
		x.ra = true
		x.n.visible = false


func _o_lai() -> Array:
	return ds.filter(func(x: Dictionary) -> bool: return not x.ra)


## Người gần cổng nam nhất thoát ra ngoài.
func cho_ra() -> void:
	var o := _o_lai()
	if o.is_empty():
		return
	o.sort_custom(func(a: Dictionary, b: Dictionary) -> bool: return a.n.global_position.distance_to(NGOAI) < b.n.global_position.distance_to(NGOAI))
	o[0].ra = true
	o[0].dung = 0.0
	o[0].toi = VE_CONG[_gan(o[0].n.global_position)]


func _gan(p: Vector3) -> int:
	var g := 0
	for i in DIEM.size():
		if DIEM[i].distance_to(p) < DIEM[g].distance_to(p):
			g = i
	return g


func _len_dat(n: Node3D) -> void:
	n.global_position.y = MatCao.cao_tai(n.global_position.x, n.global_position.z)
	n.reset_physics_interpolation()


func _process(delta: float) -> void:
	for x in ds:
		if x.n.visible:
			_chay(x, delta)
	for n in linh:
		buoc(n, Vector3.ZERO, 0.0, delta)
	cho_keu -= delta
	if cho_keu <= 0.0:
		cho_keu = randf_range(0.5, 1.0)
		_keu_len()


func _chay(x: Dictionary, delta: float) -> void:
	var n: Node3D = x.n
	if x.dung > 0.0:                              # khuỵu lại run một lúc
		x.dung -= delta
		buoc(n, Vector3.ZERO, 0.0, delta)
		return
	var cuoi: bool = x.ra and x.tu == 0 and x.toi == 0
	var d: Vector3 = (NGOAI if cuoi else DIEM[x.toi] + x.le) - n.global_position
	d.y = 0.0
	if d.length() > 0.3:
		buoc(n, d, x.toc, delta)
		return
	if cuoi:
		n.visible = false
		return
	var truoc: int = x.tu
	x.tu = x.toi
	if x.ra:
		x.toi = VE_CONG[x.tu]
		return
	var ke: Array = NOI[x.tu].filter(func(i: int) -> bool: return i != truoc and not _co_dich(DIEM[i]))
	x.toi = ke.pick_random() if not ke.is_empty() and randf() < 0.85 else NOI[x.tu].pick_random()
	if randf() < 0.14:
		x.dung = randf_range(0.5, 1.1)


## Chỗ ấy đang có kẻ địch thì quay đầu chạy hướng khác.
func _co_dich(p: Vector3) -> bool:
	return may.quai.any(func(q: Variant) -> bool: return is_instance_valid(q) and q.con_song() and q.global_position.distance_to(p) < 3.5)


func _keu_len() -> void:
	var nv: Vector3 = may.nguoi.global_position
	var gan := ds.filter(func(x: Dictionary) -> bool: return x.n.visible and x.n.global_position.distance_to(nv) < 11.0 and not x.n.has_node("Keu"))
	var gac := linh.filter(func(n: Node3D) -> bool: return n.global_position.distance_to(nv) < 13.0 and not n.has_node("Keu"))
	if not gac.is_empty() and (gan.is_empty() or randf() < 0.25):
		keu(gac.pick_random(), KEU_LINH.pick_random())
	elif not gan.is_empty():
		var n: Node3D = gan.pick_random().n
		keu(n, (KEU_BE if n.co < 0.95 else KEU_HAI if co_hai else KEU).pick_random())


# ---------------- dùng chung với kich_dua_dan.gd ----------------

## Chữ kêu trên đầu, đi theo người ấy một lúc rồi tắt.
static func keu(n: Node3D, chu: String, lau := 1.3) -> void:
	var cu := n.get_node_or_null("Keu")
	if cu:
		cu.name = "KeuCu"
		cu.queue_free()
	var l := Label3D.new()
	l.name = "Keu"
	l.text = chu
	l.font = PHONG
	l.font_size = 48
	l.outline_size = 12
	l.modulate = Color(1.0, 0.95, 0.82)
	l.pixel_size = 0.0125
	l.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	l.billboard = BaseMaterial3D.BILLBOARD_ENABLED
	l.no_depth_test = true
	l.render_priority = 10
	l.outline_render_priority = 9
	l.position = Vector3(0, 3.0 * n.co + 0.35, 0.2)
	n.add_child(l)
	var tw := l.create_tween()
	tw.tween_interval(lau)
	tw.tween_property(l, "modulate:a", 0.0, 0.25)
	tw.parallel().tween_property(l, "outline_modulate:a", 0.0, 0.25)
	tw.tween_callback(l.queue_free)


## Tắt ngay chữ trên đầu mấy người này (cảnh dựng sẵn: người sau nói thì câu trước nhường chỗ, kẻo tua nhanh hai câu đè lên nhau).
static func im(ds: Array) -> void:
	for n: Variant in ds:
		if is_instance_valid(n) and n.has_node("Keu"):
			n.get_node("Keu").visible = false


## Một nhịp của người trong chợ (canh/nguoi_cho.gd) khi có việc khác điều khiển: chạy theo hướng h; h = 0 thì đứng, run = false thì đứng yên.
static func buoc(n: Node3D, h: Vector3, toc: float, delta: float, run := true) -> void:
	var dung := h == Vector3.ZERO
	if dung:
		n.khung = fmod(n.khung + delta * 6.0, 8.0)
		n.hinh.position.x = 0.0 if not run else 0.04 if int(n.khung * 6.0) % 2 == 0 else -0.04
	else:
		n.global_position += h.normalized() * minf(toc * delta, h.length())
		n.global_position.y = MatCao.cao_tai(n.global_position.x, n.global_position.z)
		n.huong = "trai" if absf(h.x) >= absf(h.z) else "len" if h.z < 0.0 else "xuong"
		n.phai = n.huong == "trai" and h.x > 0.0
		n.khung = fmod(n.khung + delta * maxf(3.2 * toc, 8.0), 8.0)
		n.hinh.position.x = 0.0
	n.hinh.frame = (n.HANG[n.huong] + (0 if dung else 3)) * n.hinh.hframes + int(n.khung)
	n.hinh.flip_h = n.phai
	n.vl.set_shader_parameter("lat", -1.0 if n.phai else 1.0)
