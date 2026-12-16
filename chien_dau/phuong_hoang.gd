extends Node3D
## JJJ Hỏa đại đao nữ: phượng hoàng lửa tụ lại ở lưỡi đao, vỗ cánh bay thẳng tới trước, xuyên qua quái rồi tan thành lông lửa.
## Hình: chien_dau/phuong_hoang_<ngang|xuong|len>.png (tools/vfx_phuong_hoang.py: 6x6 ô 176, 0-4 tụ lại, 5-20 bay, 21-30 tan).

const DUNG_HINH := preload("res://chien_dau/dung_hinh.gd")
const MAU := Color(1.0, 0.55, 0.22)
const NHIP := 0.036
const SO := 31
const BAY := 26              # bay tới khung này thì dừng, phần còn lại tan tại chỗ
const TAM_XA := {"trai": 6.8, "xuong": 5.8, "len": 5.8}
const RONG := 1.5            # nửa bề ngang sải cánh quét trúng quái (m)
const HINH := {"trai": "ngang", "xuong": "xuong", "len": "len"}
# chỗ phượng tụ lại tính từ chân người (điểm ảnh: ngang dương = phía trước / bên phải, cao), và độ cao lúc tắt
const DAU := {"trai": Vector2(62, 82), "xuong": Vector2(22, 30), "len": Vector2(14, 74)}
const CAO_CUOI := {"trai": 50.0, "xuong": 34.0, "len": 50.0}
const TRUOC := {"trai": 0.0, "xuong": 0.8, "len": -0.5}      # nhìn xuống / lên: phượng hiện ra cách người bao xa (m)

var tran: Node3D
var nguoi: CharacterBody3D
var goc := Vector3.ZERO      # chỗ người đứng lúc thả
var huong := Vector3.LEFT
var mat := "trai"
var sat := 24.0
var co := 1.0
var la_phan := false

var hinh: Sprite3D
var den: OmniLight3D
var t := 0.0
var da := {}
var trung := 0
var tu := Vector3.ZERO
var den_cho := Vector3.ZERO


func _ready() -> void:
	hinh = DUNG_HINH.tao("phuong_hoang_" + HINH[mat], 6, 6, false)
	hinh.scale *= co
	hinh.flip_h = mat == "trai" and huong.x < 0.0
	hinh.material_override.set_shader_parameter("phat", 1.12)
	add_child(hinh)
	den = OmniLight3D.new()
	den.light_color = MAU
	den.light_energy = 0.0
	den.omni_range = 5.0
	add_child(den)
	var p: Vector2 = DAU[mat]
	var x := p.x * 0.0366667 * co * (signf(huong.x) if mat == "trai" else 1.0)
	tu = goc + Vector3(x, p.y * 0.04375 * co, 0) + huong * float(TRUOC[mat])
	if mat == "trai":
		tu.z += 0.06
	den_cho = goc + huong * float(TAM_XA[mat]) + Vector3(0, float(CAO_CUOI[mat]) * 0.04375 * co, 0)
	_dat(0.0)


func _dat(u: float) -> void:
	position = tu.lerp(den_cho, u)
	den.position = Vector3(0, 0.0, 0.5)


func _physics_process(delta: float) -> void:
	t += delta
	var k := int(t / NHIP)
	if k >= SO:
		queue_free()
		return
	hinh.frame = k
	var u := clampf(t / (NHIP * BAY), 0.0, 1.0)
	_dat(u)
	den.light_energy = 2.6 * minf(clampf(t / 0.12, 0.0, 1.0), clampf((SO * NHIP - t) / 0.3, 0.0, 1.0))
	if u < 1.0:
		_trung()


## Mỗi con quái phượng bay qua trúng một lần, bị hất ngã theo hướng bay.
func _trung() -> void:
	var toi := (position - goc).dot(huong) + 0.9
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		var v := q.position - goc
		v.y = 0.0
		var doc := v.dot(huong)
		if da.has(q) or not q.con_song() or doc < -0.3 or doc > toi or (v - huong * doc).length() > RONG:
			continue
		da[q] = true
		if q.trung_don(sat * randf_range(0.85, 1.2), huong * (17.0 if la_phan else 11.0), true):
			trung += 1
			tran.rung(0.2)
			tran.no(q.position + Vector3(0, 0.9, 0.1), 0.7, MAU)
			if trung <= 3:
				nguoi.them_kiem_khi(nguoi.kiem_khi_chem * 2.0)
