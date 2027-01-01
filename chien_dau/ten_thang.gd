extends Node3D
## Mũi tên bay thẳng của các chiêu Cung: tới nơi thì gọi trung(quái) hoặc het(chỗ). Quái chạy thì chỗ đâm chạy theo. Hình do ve_cung.gd vẽ.

var ve: Node3D
var q: Node3D
var cuoi := Vector3.ZERO        # chỗ đâm tới; có q thì là ngực con quái
var tu := Vector3.ZERO
var giay := 0.2
var trung: Callable             # trung.call(quái)
var het: Callable               # het.call(chỗ): tới nơi mà không có quái
var o := 1                      # cỡ tên (ve_cung.gd: NHO, VUA, LON)
var day := 5.0                  # đuôi mực dày mấy điểm ảnh, dài mấy giây, mấy bóng tên theo sau
var dai := 0.12
var bong := 1
var so := 0
var t := 0.0


static func ban(ve_: Node3D, tu_: Vector3, q_: Node3D, cuoi_: Vector3, them: Dictionary) -> Node3D:
	var m: Node3D = load("res://chien_dau/ten_thang.gd").new()
	m.ve = ve_
	m.tu = tu_
	m.q = q_
	m.cuoi = cuoi_
	ve_.so_moi += 1
	m.so = ve_.so_moi
	for ten: String in them:
		m.set(ten, them[ten])
	m.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	ve_.nguoi.tran.add_child(m)
	return m


func _ready() -> void:
	_dat(0.0)


func _dat(u: float) -> void:
	if is_instance_valid(q) and q.con_song():
		cuoi = q.position + Vector3(0, 0.9 + q.cao, 0)
	position = tu.lerp(cuoi, u)
	if is_instance_valid(ve):
		ve.bay(so, position, (cuoi - tu).normalized(), o, day, dai, bong)


func _physics_process(delta: float) -> void:
	t += delta
	_dat(minf(t / giay, 1.0))
	if t < giay:
		return
	if is_instance_valid(q) and q.con_song():
		if trung.is_valid():
			trung.call(q)
	elif het.is_valid():
		het.call(cuoi)
	queue_free()
