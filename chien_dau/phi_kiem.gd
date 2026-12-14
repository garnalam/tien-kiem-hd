extends Node3D
## Chiêu K Kim kiếm "Kim Quang Kiếm Trận": một thanh phi kiếm vàng (PixelLab, vẽ mũi chỉ sang phải).
## Lúc đầu xoay vòng quanh người (mũi theo chiều xoay); tới giờ phóng thì tự tìm quái gần nhất mà lao tới,
## bẻ lái dần theo mục tiêu, trúng thì nổ vàng rồi tan. Không có quái thì bay thẳng ra trước tới hết tầm.

const DUNG_HINH := preload("res://chien_dau/dung_hinh.gd")
const W := 111
const H := 31
const NEO := Vector2(78, 15.5)   # tâm thân kiếm trong khung

var tran: Node3D
var nguoi: CharacterBody3D
var so_thu := 0            # thứ tự thanh kiếm trong trận (0..tong-1)
var tong := 8
var goc0 := 0.0
var cho_phong := 0.5       # giây kể từ lúc hiện thì phóng
var sat := 10.0
var huong_dau := Vector3.LEFT
var ban_kinh_xoay := 1.35
var toc_xoay := 5.5        # rad/giây
var toc := 17.0
var tam_xa := 12.0
var an := 0               # Kiếm ấn gắn lên con trúng (chiêu Ngự Kiếm của class Kim Kiếm)
var he_an := "kim"     # hệ của ấn gắn lên con trúng
var hu := {}
var bac := 1
var cuoi := false          # thanh cuối: trúng thì đánh ngã
var t := 0.0
var bay := false
var di := 0.0
var dich: Node3D
var van := Vector3.ZERO
var hinh: Sprite3D
var den: OmniLight3D


func _ready() -> void:
	hinh = DUNG_HINH.tao("kim_kiem_k_phi", 4, 3, false)
	hinh.material_override.set_shader_parameter("phat", 1.2)
	hinh.offset = Vector2(W * 0.5 - NEO.x, NEO.y - H * 0.5)
	hinh.scale *= 1.35
	hinh.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	hinh.frame = randi() % 12
	add_child(hinh)
	den = OmniLight3D.new()
	den.light_color = Color(1.0, 0.82, 0.4)
	den.light_energy = 0.0
	den.omni_range = 2.2
	add_child(den)
	var tw := create_tween()
	tw.tween_property(den, "light_energy", 0.9, 0.15)
	hinh.modulate.a = 1.0
	_xoay_vong(0.0)
	tran.no_vang(position, 0.3)


## Chĩa mũi kiếm theo hướng v trên mặt đất (trục z sâu vào màn hình thành trục dọc màn hình).
func _chia(v: Vector3) -> void:
	hinh.rotation.z = atan2(-v.z, v.x)


func _xoay_vong(delta: float) -> void:
	var g := goc0 + t * toc_xoay
	var tam := nguoi.position if is_instance_valid(nguoi) else position
	var cu := position
	position = tam + Vector3(cos(g), 0, sin(g)) * ban_kinh_xoay
	position.y = 1.15 + 0.12 * sin(g * 2.0 + so_thu)
	if delta > 0.0:
		_chia(position - cu)
	else:
		_chia(Vector3(-sin(g), 0, cos(g)))


func _tim_dich() -> void:
	var ds: Array = []
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		if q.con_song() and q.position.distance_to(position) < tam_xa:
			ds.append(q)
	ds.sort_custom(func(a, b): return a.position.distance_squared_to(position) < b.position.distance_squared_to(position))
	dich = ds[so_thu % ds.size()] if not ds.is_empty() else null


func _physics_process(delta: float) -> void:
	t += delta
	hinh.frame = int(t * 16.0 + so_thu * 3) % 12
	if not bay:
		_xoay_vong(delta)
		if t >= cho_phong:
			bay = true
			_tim_dich()
			var v := (dich.position - position) if dich else huong_dau
			v.y = 0.0
			van = v.normalized() * toc
			tran.no_vang(position, 0.35)
		return
	if dich and not dich.con_song():
		_tim_dich()
	if dich:
		var muon := dich.position + Vector3(0, 0.9, 0) - position
		van = van.lerp(muon.normalized() * toc, minf(1.0, 9.0 * delta)).normalized() * toc
	else:
		van.y = 0.0
	position += van * delta
	position.y = clampf(position.y, 0.5, 1.8)
	di += toc * delta
	_chia(van)
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		var v := q.position - position
		v.y = 0.0
		if not q.con_song() or v.length() > 0.7:
			continue
		var h := Vector3(van.x, 0, van.z).normalized()
		if q.trung_don(sat * randf_range(0.9, 1.1), h * (6.0 if cuoi else 2.5), cuoi):
			nguoi.them_kiem_khi(nguoi.kiem_khi_chem * 0.4)
			if not hu.is_empty():
				tran.gay_hieu_ung(q, hu, bac)
			if an > 0 and q.con_song():
				tran.gan_an(q, he_an, an)
		tran.no_vang(q.position + Vector3(randf_range(-0.2, 0.2), 0.9, -0.2), 0.7)
		tran.rung(0.12 if cuoi else 0.05)
		queue_free()
		return
	if di >= tam_xa:
		tran.no_vang(position, 0.5)
		queue_free()
