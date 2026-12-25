extends Node3D
## Thỏ tuyết: ngồi vểnh tai, thỉnh thoảng nhảy vài bước; người hoặc sói lại gần thì phóng chạy. Không đánh, không ai đánh được.
## Ảnh (tools/quai_tuyet.py): 12 khung 48x40, quay phải; 0-3 ngồi, 4-11 nhảy.

@export var anh: Texture2D
@export var nhan_vat: NodePath = ^"../NhanVat"
## Khoảng thỏ được chạy: (x0, z0, rộng, sâu).
@export var vung := Rect2(-46, -26, 92, 60)
@export var hat := 1
const SO := 5.2          # người tới gần chừng này thì chạy
const NHAY := 0.44       # một cú nhảy bao nhiêu giây
var nv: Node3D
var hinh: Sprite3D
var bong: Node3D
var rng := RandomNumberGenerator.new()
var nha := Vector3.ZERO
var huong := Vector3.RIGHT
var con := 0             # còn mấy cú nhảy
var t := 0.0
var nghi := 1.0
var so_hai := false


func _ready() -> void:
	rng.seed = hat * 7919
	nv = get_node_or_null(nhan_vat)
	nha = position
	hinh = Sprite3D.new()
	hinh.texture = anh
	hinh.hframes = 12
	hinh.pixel_size = 0.0416667
	hinh.scale = Vector3(0.95, 1.12, 1.0)
	hinh.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	hinh.alpha_cut = SpriteBase3D.ALPHA_CUT_DISCARD
	hinh.shaded = true
	hinh.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	add_child(hinh)
	if nv and nv.has_node("BongChan"):
		bong = nv.get_node("BongChan").duplicate()
		bong.scale *= 0.5
		add_child(bong)
	nghi = rng.randf_range(0.5, 4.0)
	hinh.flip_h = rng.randf() < 0.5
	_ve(0.0, rng.randi() % 4)


func _process(delta: float) -> void:
	if nv == null:
		return
	var xa := position - nv.position
	xa.y = 0.0
	if not so_hai and xa.length() < SO:
		so_hai = true
		con = 0
		nghi = rng.randf_range(0.05, 0.18)          # giật mình rồi mới phóng
	if con <= 0:
		nghi -= delta
		_ve(0.0, int(Time.get_ticks_msec() / 260.0 + hat * 3) % 4)
		if nghi <= 0.0:
			_chon(xa)
		return
	var dai := NHAY * (0.62 if so_hai else 1.0)
	t += delta / dai
	position += huong * delta * (7.4 if so_hai else 1.9)
	_ve(sin(minf(t, 1.0) * PI) * (0.42 if so_hai else 0.26), 4 + mini(int(t * 8.0), 7))
	if t >= 1.0:
		t = 0.0
		con -= 1
		if so_hai:
			if xa.length() > 11.0:
				so_hai = false
				con = 0
				nha = position
			else:
				_ne(xa)
				con = 1
		if con <= 0:
			nghi = rng.randf_range(2.0, 6.5)


func _chon(xa: Vector3) -> void:
	t = 0.0
	if so_hai:
		_ne(xa)
		con = 1
		return
	con = rng.randi_range(1, 3)
	var ve := nha - position
	huong = ve.normalized() if ve.length() > 3.0 else Vector3(rng.randf_range(-1, 1), 0, rng.randf_range(-0.5, 0.5)).normalized()
	for _i in 6:                                     # nhảy chơi cũng tránh đá, gốc cây
		if _thong(huong, 1.0 * con + 0.8):
			break
		huong = huong.rotated(Vector3.UP, rng.randf_range(0.7, 2.4))
	_quay()


## Hướng chạy: ra xa người, đụng mép vùng hoặc vật cản thì rẽ sang bên còn trống.
func _ne(xa: Vector3) -> void:
	var goc := xa.normalized() if xa.length() > 0.1 else Vector3.RIGHT
	var tot := goc
	for a: float in [0.0, 0.5, -0.5, 1.0, -1.0, 1.6, -1.6, 2.3, -2.3]:
		var h := goc.rotated(Vector3.UP, a + rng.randf_range(-0.12, 0.12))
		if not _thong(h, 3.4):
			continue
		tot = h
		break
	huong = Vector3(tot.x, 0, tot.z).normalized()
	_quay()


func _thong(h: Vector3, dai: float) -> bool:
	var toi := position + h * dai
	if not vung.has_point(Vector2(toi.x, toi.z)):
		return false
	var tia := PhysicsRayQueryParameters3D.create(position + Vector3(0, 0.5, 0), toi + Vector3(0, 0.5, 0), 1)
	return get_world_3d().direct_space_state.intersect_ray(tia).is_empty()


func _quay() -> void:
	if absf(huong.x) > 0.05:
		hinh.flip_h = huong.x < 0.0


func _ve(cao: float, khung: int) -> void:
	hinh.frame = khung
	var dat := MatCao.cao_tai(position.x, position.z)
	position.y = dat
	hinh.position.y = 16.0 * 0.0416667 * 1.12 + 0.05 + cao
