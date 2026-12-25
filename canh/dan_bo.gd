extends Node3D
## Đàn bò chăn thả: cúi gặm cỏ, thỉnh thoảng thong thả đi vài bước; bê quanh quẩn bên mẹ, mẹ đi xa thì lon ton chạy theo.
## Hình (tools/quai_dong_co.py): 16 khung, quay phải; 0-7 gặm (2-5 là miệng ở sát đất), 8-15 đi hoặc chạy.

@export var anh_cai: Texture2D
@export var khoi_cai: Texture2D
@export var anh_cai_b: Texture2D
@export var khoi_cai_b: Texture2D
@export var anh_be: Texture2D
@export var khoi_be: Texture2D
@export var nhan_vat: NodePath = ^"../NhanVat"
## Mỗi con: (x, z, loại, bán kính đi quanh). Loại 0, 1 = bò cái hai màu lông; 2 = bê của con bò cái đứng ngay trước nó trong danh sách.
@export var con: Array[Vector4] = []
## Con đứng yên một chỗ quay phải (uống nước ở suối, trong chuồng): số thứ tự trong `con`.
@export var dung_yen: PackedInt32Array = []

const BUOC := 1.9        # một vòng bước đi được bấy nhiêu đơn vị
const BUOC_BE := 1.5
var dan: Array = []
var nv: CharacterBody3D
var rng := RandomNumberGenerator.new()


func _ready() -> void:
	rng.seed = 77
	nv = get_node_or_null(nhan_vat)
	var bong: Node3D = nv.get_node_or_null("BongChan") if nv else null
	var me := -1
	for i in con.size():
		var v := con[i]
		var be := int(v.z) == 2
		var t: ThuDong
		if be:
			t = ThuDong.tao(anh_be, khoi_be, 16, 24.5, bong, 1.15)
		elif int(v.z) == 1:
			t = ThuDong.tao(anh_cai_b, khoi_cai_b, 16, 40.0, bong, 2.1)
		else:
			t = ThuDong.tao(anh_cai, khoi_cai, 16, 40.0, bong, 2.1)
		add_child(t)
		t.dat(v.x, v.y)
		if not (i in dung_yen):
			t.quay(rng.randf() < 0.5)
		if not be:
			me = i
		dan.append({"t": t, "be": be, "me": me, "nha": Vector2(v.x, v.y), "r": v.w, "yen": i in dung_yen, "viec": "an", "k": rng.randf() * 8.0, "lau": rng.randf_range(4.0, 11.0), "dich": Vector2(v.x, v.y), "nghi": 0.0})


func _physics_process(delta: float) -> void:
	delta = minf(delta, 0.1)
	for i in dan.size():
		_song(dan[i], delta)
		if nv:
			var c: Dictionary = dan[i]
			var t: ThuDong = c.t
			if absf(nv.position.x - t.position.x) < 3.0 and absf(nv.position.z - t.position.z) < 2.0:
				ThuDong.day_nguoi(nv, t.position, 0.95 if c.be else 1.75, 0.55 if c.be else 0.8, delta)


func _song(c: Dictionary, delta: float) -> void:
	var t: ThuDong = c.t
	var o := Vector2(t.position.x, t.position.z)
	if c.viec == "di":
		var toi: Vector2 = c.dich - o
		var toc: float = 2.3 if c.be else 0.85
		if toi.length() < 0.12 or _vuong(o, toi):
			c.viec = "an"
			c.k = 0.0
			c.lau = rng.randf_range(5.0, 13.0) * (0.5 if c.be else 1.0)
			return
		var b := toi.normalized() * minf(toc * delta, toi.length())
		t.dat(o.x + b.x, o.y + b.y)
		if absf(toi.x) > 0.2:
			t.quay(toi.x > 0.0)
		c.k = fmod(c.k + b.length() / (BUOC_BE if c.be else BUOC) * 8.0, 8.0)
		t.khung(8 + int(c.k))
		return
	# gặm cỏ: cúi xuống, nhai qua lại mấy khung miệng sát đất, rồi ngẩng lên đứng ngó một lúc
	c.lau -= delta
	if c.nghi > 0.0:
		c.nghi -= delta
		t.khung(7)
	else:
		c.k += delta * 3.6
		if c.k < 2.0:
			t.khung(int(c.k))
		elif c.lau > 1.2:
			t.khung(2 + [0, 1, 2, 3, 2, 1][int(c.k - 2.0) % 6])
		else:
			if c.k < 1000.0:
				c.k = 1000.0
			t.khung(mini(5 + int(c.k - 1000.0), 7))
	if c.lau > 0.0:
		return
	c.k = 0.0
	if c.be:
		var m: ThuDong = dan[c.me].t
		var om := Vector2(m.position.x, m.position.z)
		if c.yen:
			c.lau = rng.randf_range(4.0, 9.0)
			c.nghi = rng.randf_range(0.8, 2.0)
			return
		c.dich = om + Vector2(rng.randf_range(1.5, 2.4) * (1.0 if rng.randf() < 0.5 else -1.0), rng.randf_range(0.9, 1.5))
		c.viec = "di"
	elif c.yen or rng.randf() < 0.35:
		c.lau = rng.randf_range(5.0, 12.0)
		c.nghi = rng.randf_range(1.2, 3.0)
	else:
		for _i in 8:
			var g := rng.randf() * TAU
			c.dich = c.nha + Vector2(cos(g), sin(g) * 0.6) * c.r * rng.randf_range(0.3, 1.0)
			if (c.dich - o).length() > 1.2 and _di_duoc(o, c.dich):
				break
			c.dich = o
		c.viec = "di"
		for d: Dictionary in dan:                  # mẹ đi thì con ngẩng lên đi theo sau một chút
			if d.be and d.me == dan.find(c) and not d.yen:
				d.lau = minf(d.lau, rng.randf_range(1.0, 2.2))


## Không bước xuống lòng suối, không đi xuyên tường, đá, cây.
func _di_duoc(a: Vector2, b: Vector2) -> bool:
	if MatCao.cao_tai(b.x, b.y) < -0.12:
		return false
	var tia := PhysicsRayQueryParameters3D.create(Vector3(a.x, 1.0, a.y), Vector3(b.x, 1.0, b.y) + Vector3(b.x - a.x, 0, b.y - a.y).normalized() * 1.7, 1)
	return get_world_3d().direct_space_state.intersect_ray(tia).is_empty()


## Có con khác hoặc người đứng chắn ngay trước mũi thì dừng lại gặm tiếp.
func _vuong(o: Vector2, toi: Vector2) -> bool:
	var h := toi.normalized()
	for d: Dictionary in dan:
		var t: ThuDong = d.t
		var v := Vector2(t.position.x, t.position.z) - o
		if v.length() > 0.05 and v.length() < 1.9 and v.normalized().dot(h) > 0.75 and absf(v.y) < 0.9:
			return true
	if nv:
		var v := Vector2(nv.position.x, nv.position.z) - o
		return v.length() < 2.2 and v.normalized().dot(h) > 0.6
	return false
