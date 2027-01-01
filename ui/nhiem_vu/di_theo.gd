extends Node3D
## Lính chạy theo sau nhân vật (Bạch Nhạn 7): đi đúng vết chân người đi trước nên không xuyên qua đồ vật, gặp địch gần thì đâm giúp.
## Quái không nhắm vào họ.

const VIEC := "res://ui/nhiem_vu/viec_nv.gd"
const HL := preload("res://ui/nhiem_vu/hoang_loan.gd")
const DOI := preload("res://ui/nhiem_vu/dong_doi.gd")
const KHOANG := 1.3
const NHIP := 1.1

var may: Node3D
var ds: Array = []
var linh: Array[Node3D] = []
var vet: Array[Vector3] = []
var cho_dam: Array[float] = []


func _ready() -> void:
	for i in ds.size():
		var x: Node3D = load(VIEC).tao_nguoi(ds[i])
		x.tu_lai = true
		x.name = "Linh%d" % i
		add_child(x)
		x.remove_from_group("nguoi_cho")
		var p: Vector3 = may.nguoi.global_position + Vector3([-1.2, 1.2, 0.0][i % 3], 0, 1.0 + 0.8 * int(i / 3.0))
		x.global_position = Vector3(p.x, MatCao.cao_tai(p.x, p.z), p.z)
		x.reset_physics_interpolation()
		linh.append(x)
		cho_dam.append(0.4 * i)


func _process(delta: float) -> void:
	var p: Vector3 = may.nguoi.global_position
	if vet.is_empty() or vet[-1].distance_to(p) > 5.0:
		vet = [p]
	elif vet[-1].distance_to(p) > 0.3:
		vet.append(p)
		if vet.size() > 80:
			vet.pop_front()
	for i in linh.size():
		var n := linh[i]
		cho_dam[i] -= delta
		if cho_dam[i] <= 0.0 and not may.dang_noi():
			cho_dam[i] = NHIP if DOI.dam(n, may, may.nguoi.sat_thuong * 0.6) else 0.2
		var h := _cho_theo(i + 1, p) - n.global_position
		h.y = 0.0
		if h.length() < 0.3:
			HL.buoc(n, Vector3.ZERO, 0.0, delta, false)
		else:
			HL.buoc(n, h, clampf(h.length() * 3.5, 2.5, 9.0), delta)


func _cho_theo(hang: int, p: Vector3) -> Vector3:
	var con := 0.5 + hang * KHOANG
	var tu := p
	for i in range(vet.size() - 1, -1, -1):
		var l := tu.distance_to(vet[i])
		if l >= con:
			return tu.lerp(vet[i], con / l)
		con -= l
		tu = vet[i]
	return linh[hang - 1].global_position if vet.size() < 4 else tu
