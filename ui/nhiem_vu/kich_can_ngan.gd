extends Node3D
## Nhiệm vụ 7 của Hàn Liệt: người hai phái cãi nhau, bước dần vào nhau. Đứng vào giữa thì họ lùi ra; đứng đủ lâu thì họ nguôi.

const NV := preload("res://ui/nhiem_vu/nhiem_vu.gd")
const VIEC := "res://ui/nhiem_vu/viec_nv.gd"
const HL := preload("res://ui/nhiem_vu/hoang_loan.gd")
const VONG := preload("res://ui/nhiem_vu/vong_dung.gd")
const XA := 1.7
const LAU := 14.0            # đứng giữa đủ bấy nhiêu giây
const DAU := 4.6             # mỗi bên đứng cách giữa bao xa lúc đầu
const SAT := 1.5

var may: Node3D
var so: Dictionary
var ben: Array = [[], []]    # người bên trái, bên phải
var cach := DAU
var gio := 0.0
var cau := 0
var cho_cau := 0.8
var vong: Node3D


func _ready() -> void:
	for b in 2:
		for i in 3:
			var x: Node3D = load(VIEC).tao_nguoi(so.hinh[b])
			x.tu_lai = true
			may.add_child(x)
			x.remove_from_group("nguoi_cho")
			x.huong = "trai"
			x.phai = b == 0
			ben[b].append(x)
	_xep(0.0)
	vong = VONG.tao(so.cho, XA)
	add_child(vong)
	ChuyenCanh.bao(so.nhac, 5.0)


func _exit_tree() -> void:
	for b in ben:
		for x in b:
			if is_instance_valid(x):
				x.queue_free()


func dong() -> String:
	return "Đứng giữa hai bên %d/%d" % [int(gio), int(LAU)]


func cho_toi() -> Vector3:
	return so.cho


func _xep(delta: float) -> void:
	for b in 2:
		for i in 3:
			var x: Node3D = ben[b][i]
			var d := (cach + absf(i - 1.0) * 0.5) * (-1.0 if b == 0 else 1.0)
			var p: Vector3 = so.cho + Vector3(d, 0, (i - 1) * 1.1)
			x.global_position = Vector3(p.x, MatCao.cao_tai(p.x, p.z), p.z)
			if delta > 0.0:
				HL.buoc(x, Vector3.ZERO, 0.0, delta, cach < 3.0)


func _process(delta: float) -> void:
	if may.dang_noi():
		return
	var v: Vector3 = may.nguoi.global_position - so.cho
	v.y = 0.0
	var giua := v.length() < XA
	vong.dung(giua)
	cach = clampf(cach + (0.9 if giua else -0.55) * delta, SAT, DAU)
	_xep(delta)
	if giua:
		gio += delta
	elif cach <= SAT:                          # hai bên chạm mặt: phải ngăn lại từ đầu
		gio = 0.0
		cach = SAT + 1.0
		may.nguoi.tran.rung(0.2)
		ChuyenCanh.bao("Họ sắp rút kiếm! Đứng vào giữa mau.", 2.5)
	cho_cau -= delta
	if cho_cau <= 0.0 and (cau < so.cai.size() or not giua):
		var c: Array = so.cai[cau % so.cai.size()]
		HL.keu(ben[c[0]][1], c[1], 1.9)
		cau += 1
		cho_cau = 2.2
	if gio >= LAU:
		set_process(false)
		NV.xong_kich()
