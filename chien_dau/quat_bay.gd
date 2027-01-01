extends Node3D
## JJJ Thủy quạt nam: quạt rời tay bay tới chỗ quái, xoay tại chỗ trong vành nước khép kín rồi bay về đúng tay
## (chien_dau/thuy_quat_nam_bay.png, tools/vfx_quat_bay.py: 6x4 ô 112, 0-12 bay, 13-20 xoay tại chỗ).
## Quạt chạy theo đồng hồ của chính đòn đánh nên luôn về tay đúng khung bắt (hằng QUAT_BAY trong thuy_quat_nam_combo.gd),
## kể cả khi có khựng đòn. Đòn bị cắt ngang (lướt, trúng đòn) thì quạt vút về ngay, không gây sát thương nữa.

const DUNG_HINH := preload("res://chien_dau/dung_hinh.gd")
const MAU := Color(0.45, 0.82, 1.0)
const GIO_DI := 0.24
const GIO_VE := 0.26
const NHIP := 0.03
# chỗ tay (điểm ảnh tính từ chân, ngang dương = phía trước / bên phải): lúc rời tay, lúc bắt lại
const TAY := {"trai": Vector2(46, 26), "xuong": Vector2(44, 18), "len": Vector2(50, 64), "cheo_xuong": Vector2(37, 27), "cheo_len": Vector2(22, 47)}
const BAT := {"trai": Vector2(42, 22), "xuong": Vector2(30, 12), "len": Vector2(48, 60), "cheo_xuong": Vector2(37, 17), "cheo_len": Vector2(19, 57)}
const CAO := 24.0

var tran: Node3D
var nguoi: CharacterBody3D
var huong := Vector3.LEFT
var mat := "trai"            # hướng mặt người lúc phi
var dich := Vector3.ZERO     # chỗ quạt xoay (mặt đất)
var sat := 24.0
var co := 1.04

var hinh: Sprite3D
var den: OmniLight3D
var tong := 0.0              # từ lúc rời tay tới lúc bắt lại
var t := 0.0                 # đồng hồ hình xoay
var da := [{}, {}]           # lượt đi, lượt về: mỗi con trúng một lần
var da_no := false
var huy := -1.0              # đòn bị cắt: đang vút về


func _ready() -> void:
	hinh = DUNG_HINH.tao("thuy_quat_nam_bay", 6, 4, false)
	hinh.scale *= co
	hinh.material_override.set_shader_parameter("phat", 1.05)
	add_child(hinh)
	den = OmniLight3D.new()
	den.light_color = MAU
	den.light_energy = 0.9
	den.omni_range = 3.5
	add_child(den)
	var dn: Dictionary = nguoi._don_nay()
	for i in range(dn.trung, nguoi.khung_bat()):
		tong += dn.gio[i]
	_dat(_tay(TAY))


## Chỗ bàn tay trong không gian (y = độ cao tâm quạt).
func _tay(bang: Dictionary) -> Vector3:
	var p: Vector2 = bang[mat]
	var x := p.x * 0.0366667 * co * (signf(huong.x) if mat == "trai" or mat.begins_with("cheo") else 1.0)
	return Vector3(nguoi.position.x + x, nguoi.position.y + p.y * 0.04375 * co, nguoi.position.z + (-0.06 if mat in ["len", "cheo_len"] else 0.06))


func _dat(p: Vector3) -> void:
	position = p
	den.position = Vector3(0, 0.2, 0.5)


func _physics_process(delta: float) -> void:
	t += delta
	var xoay := Vector3(dich.x, dich.y + CAO * 0.04375 * co, dich.z)
	if huy < 0.0 and (nguoi.trang_thai != nguoi.CHEM or nguoi.don != 2):
		huy = 0.0
	if huy >= 0.0:
		huy += delta
		hinh.frame = int(t / NHIP) % 13
		_dat(position.lerp(Vector3(nguoi.position.x, xoay.y, nguoi.position.z), clampf(huy / 0.1, 0.0, 1.0)))
		if huy >= 0.1:
			queue_free()
		return
	if nguoi.khung >= nguoi.khung_bat():
		queue_free()       # đã nằm trong tay
		return
	var con: float = -nguoi.dong_ho
	for i in range(nguoi.khung, nguoi.khung_bat()):
		con += nguoi._don_nay().gio[i]
	var e := tong - con
	if e < GIO_DI:
		var u := clampf(e / GIO_DI, 0.0, 1.0)
		hinh.frame = int(t / NHIP) % 13
		_dat(_tay(TAY).lerp(xoay, 1.0 - (1.0 - u) * (1.0 - u)))
		_trung(0, 0.3)
	elif con > GIO_VE:
		hinh.frame = 13 + int(t / NHIP) % 8
		_dat(xoay)
		if not da_no:
			da_no = true
			_no()
	else:
		hinh.frame = int(t / NHIP) % 13
		_dat(xoay.lerp(_tay(BAT), pow(clampf(1.0 - con / GIO_VE, 0.0, 1.0), 1.6)))
		_trung(1, 0.3)


## Quạt cứa quái trên đường bay.
func _trung(luot: int, phan: float) -> void:
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		var v := q.position - position
		v.y = 0.0
		if da[luot].has(q) or not q.con_song() or v.length() > 1.3:
			continue
		da[luot][q] = true
		if q.trung_don(sat * phan * randf_range(0.9, 1.15), huong * 1.5, false):
			tran.rung(0.08)
			tran.no(q.position + Vector3(0, 0.9, 0.1), 0.4, MAU.lightened(0.2))


## Tới nơi: vành nước khép lại, chém mạnh cả vùng quanh quạt, quái ngã.
func _no() -> void:
	den.light_energy = 2.4
	tran.rung(0.5 if nguoi.la_phan else 0.3)
	var trung := 0
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		var v := q.position - dich
		v.y = 0.0
		if not q.con_song() or v.length() > 2.2:
			continue
		if q.trung_don(sat * (1.0 if nguoi.la_phan else 0.6) * randf_range(0.9, 1.15), v.normalized() * 6.0 if v.length() > 0.2 else huong * 3.0, true):
			trung += 1
	if trung > 0:
		nguoi.hoi_noi_luc(nguoi.noi_luc_chem * 2.0 * mini(trung, 3))
