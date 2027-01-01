extends Node3D
## Nhiệm vụ 6 của Chu Dã, phần đầu: đứng dưới sân xem Viêm Bá và Chín Mươi Chín đánh trận thứ một trăm. Cảnh dựng sẵn, giữ Enter để tua nhanh.

const NV := preload("res://ui/nhiem_vu/nhiem_vu.gd")
const ROI := preload("res://ui/nhiem_vu/con_roi.gd")
const HL := preload("res://ui/nhiem_vu/hoang_loan.gd")
const NHANH := 4.0

var may: Node3D
var so: Dictionary
var viem: Node3D
var chin: Node3D
var tw: Tween


func _ready() -> void:
	viem = ROI.tao("nv_viem_ba", so.cho + Vector3(-3, 0, 0), true)
	chin = ROI.tao("nv_chin_muoi_chin", so.cho + Vector3(3, 0, 0), false)
	add_child(viem)
	add_child(chin)
	may.nguoi.set_meta("dang_noi", true)
	may.nguoi.van = Vector3.ZERO
	_ngo(so.cho)
	ChuyenCanh.bao("Trận thứ một trăm. (Giữ Enter để tua nhanh)", 4.0)
	_dien()


func _exit_tree() -> void:
	if may.nguoi.has_meta("dang_noi"):
		may.nguoi.remove_meta("dang_noi")
	_ngo(may.nguoi.global_position)


func _process(_delta: float) -> void:
	if tw:
		tw.set_speed_scale(NHANH if Input.is_physical_key_pressed(KEY_ENTER) else 1.0)


func dong() -> String:
	return "Trận thứ một trăm"


func cho_toi() -> Vector3:
	return so.cho


## Máy quay ngó tới chỗ p.
func _ngo(p: Vector3) -> void:
	var cam := get_viewport().get_camera_3d() if is_inside_tree() else null
	if cam and "ngo_chieu" in cam:
		cam.ngo_chieu = (p - may.nguoi.global_position) * Vector3(1, 0, 1)


## Tiếng khán đài (ở ngoài khung hình): hiện quanh mép đài.
func _ho(chu: PackedStringArray) -> void:
	for i in chu.size():
		var p: Vector3 = so.cho + [Vector3(-6.0, 0, -4.0), Vector3(5.6, 0, -4.6), Vector3(-1.0, 0, -5.4)][i]
		may.nguoi.tran.hien_so(Vector3(p.x, MatCao.cao_tai(p.x, p.z) + 1.0, p.z), chu[i], Color(1.0, 0.88, 0.7), 1.3)


func _san(chu: String, ai: Array) -> void:
	for t: String in ai:
		var n := get_tree().current_scene.get_node_or_null(t)
		if n and n.visible:
			HL.keu(n, chu, 1.6)


## Một nhát: a bước vào, giơ, chém; b đỡ (toé lửa) hoặc trúng.
func _nhat(a: Node3D, b: Node3D, trung: bool, nang := false) -> void:
	tw.tween_callback(func() -> void: a.lam("di"))
	tw.tween_method(func(t: float) -> void:
		var p := b.position + (a.position - b.position).normalized() * 1.7
		a.position = a.position.lerp(p, t), 0.0, 1.0, 0.35)
	tw.tween_callback(func() -> void: a.lam("da"))
	tw.tween_interval(0.42 if nang else 0.3)
	tw.tween_callback(func() -> void:
		a.lam("danh")
		var h := signf(b.position.x - a.position.x)
		var giua := (a.position + b.position) * 0.5 + Vector3(h * 0.3, 1.4, 0.3)
		var tran: Node3D = may.nguoi.tran
		tran.no(giua, 1.3 if trung else 0.8, Color(1.0, 0.5, 0.25) if trung else Color(1.0, 0.9, 0.6))
		tran.rung(0.32 if nang else 0.18 if trung else 0.1)
		b.lam("dau" if trung else "da")
		if trung:
			b.chop(Color(1.4, 1.4, 1.4))
		var lui := create_tween()
		lui.tween_property(b, "position:x", clampf(b.position.x + h * (1.5 if nang else 0.8 if trung else 0.35), so.cho.x - 6.0, so.cho.x + 6.0), 0.22).set_ease(Tween.EASE_OUT))
	tw.tween_interval(0.5)
	tw.tween_callback(func() -> void:
		a.lam("dung")
		b.lam("dung"))
	tw.tween_interval(0.12)


func _noi(ai: Node3D, chu: String, lau: float) -> void:
	tw.tween_callback(func() -> void:
		HL.im([viem, chin])
		HL.keu(ai, chu, lau))
	tw.tween_interval(lau)


func _dien() -> void:
	var tran: Node3D = may.nguoi.tran
	tw = create_tween()
	tw.tween_interval(1.0)
	_nhat(chin, viem, false)
	_nhat(viem, chin, false)
	_nhat(chin, viem, true)
	tw.tween_callback(func() -> void: _ho(["Viêm Bá! Viêm Bá!", "Đánh đi!", "Hay!"]))
	_nhat(viem, chin, true)
	_nhat(chin, viem, false)
	_nhat(viem, chin, true, true)
	tw.tween_callback(func() -> void: chin.lam("quy"))
	tw.tween_interval(1.2)
	tw.tween_callback(func() -> void: _ho(["Hắn uống cái gì thế?"]))
	tw.tween_interval(0.8)
	tw.tween_callback(func() -> void:                             # cạn bầu máu quỷ
		tran.vong_phep(chin.position + Vector3(0, 0.05, 0), 4.5, 1.6, Color(1.0, 0.12, 0.1))
		tran.no(chin.position + Vector3(0, 1.3, 0.2), 1.8, Color(1.0, 0.15, 0.12))
		tran.rung(0.35)
		chin.chop(Color(1.6, 0.1, 0.05)))
	tw.tween_interval(0.7)
	tw.tween_callback(func() -> void: chin.lam("dung"))
	tw.tween_interval(0.6)
	tw.tween_callback(func() -> void: _ngo(Vector3(2.0, 0, -11.0)))      # trên lầu: Dạ Hồng Liên chờ một cái gật đầu
	tw.tween_interval(1.0)
	tw.tween_callback(func() -> void: _san("Viêm Bá... gật đi.", ["DaHongLien"]))
	tw.tween_interval(1.7)
	tw.tween_callback(func() -> void: _ngo(so.cho))
	tw.tween_interval(0.8)
	_noi(viem, "(lắc đầu)", 1.5)
	_nhat(chin, viem, false)
	_nhat(chin, viem, true)
	_nhat(chin, viem, true, true)
	tw.tween_callback(func() -> void: viem.lam("quy"))
	tw.tween_interval(1.1)
	tw.tween_callback(func() -> void: viem.lam("nam"))
	tw.tween_interval(1.6)
	_noi(chin, "Một trăm.", 2.0)
	tw.tween_callback(func() -> void: NV.xong_kich())
