extends Node3D
## Đò chạy dọc kênh: vào từ hồ lớn, dừng trước xà chờ soát, xà nhấc lên thì đi qua, rồi theo kênh chảy sang đông; lát sau chuyến khác lại vào.
## Cô lái đứng ở đuôi đò là một nút riêng (nguoi_cho.gd), đò đi tới đâu đặt theo tới đó.

const Bien := preload("res://canh/mat_bien.gd")
const BUOC := 0.5
## Đường đi, các điểm cách đều nửa đơn vị.
@export var diem: PackedVector2Array = []
@export var toc := 1.55
## Quãng đường tới chỗ dừng soát, và chỗ đã qua hẳn xà.
@export var dung_o := 40.0
@export var qua_o := 50.0
@export var bat_dau := 0.0
@export var soat := 3.2
@export var nghi := 9.0
## Đường khép kín: bơi hết vòng thì đi tiếp vòng nữa, không biến mất.
@export var vong := false
@export var xa: NodePath
@export var nguoi: NodePath
## Góc xà khi nhấc hết (độ).
@export var goc_nhac := 62.0
## Chỗ đứng của cô lái trên đò (x ngang, y cao, z dọc; z dương là đuôi).
@export var cho_dung := Vector3(0.0, 0.36, 1.7)
var s := 0.0
var v := 0.0
var da_dung := 0.0
var da_soat := false
var mo := 0.0
var dem := 0.0
var cheo := 0.0
var nut_xa: Node3D
var nut_nguoi: Node3D
var nuoc: Node


func _ready() -> void:
	nut_xa = get_node_or_null(xa)
	nut_nguoi = get_node_or_null(nguoi)
	nuoc = get_parent().get_node_or_null("ToeNuoc")
	s = bat_dau
	v = toc
	if s > dung_o:
		da_soat = true
	_dat(1.0)


func _tai(d: float) -> Vector2:
	if vong:
		d = fposmod(d, (diem.size() - 1) * BUOC)
	var k := clampf(d / BUOC, 0.0, diem.size() - 1.001)
	var i := int(k)
	return diem[i].lerp(diem[i + 1], k - i)


func _process(delta: float) -> void:
	delta = minf(delta, 0.1)
	if dem > 0.0:
		dem -= delta
		if dem <= 0.0:
			s = 0.0
			v = toc
			da_soat = false
			da_dung = 0.0
		return
	var muon := toc
	if not da_soat:
		var con := dung_o - s
		if con < 4.0:
			muon = toc * clampf(con / 4.0, 0.0, 1.0)
		if con < 0.25:
			muon = 0.0
			da_dung += delta
			if da_dung > soat and mo > 0.92:
				da_soat = true
	if nut_nguoi and nut_nguoi.dang_noi:      # đang nói chuyện với khách thì dừng chèo
		muon = 0.0
	v = move_toward(v, muon, delta * (2.4 if muon == 0.0 else 0.8))
	s += v * delta
	# xà: người trong chòi xem xong mới nhấc, đò qua hẳn mới hạ
	var nhac := da_dung > soat * 0.55 and s < qua_o
	mo = move_toward(mo, 1.0 if nhac else 0.0, delta * (0.42 if nhac else 0.30))
	if nut_xa:
		nut_xa.rotation_degrees.z = goc_nhac * smoothstep(0.0, 1.0, mo)
	if vong:
		if s >= (diem.size() - 1) * BUOC:
			s -= (diem.size() - 1) * BUOC
			da_soat = false
			da_dung = 0.0
	elif s > (diem.size() - 2) * BUOC:
		dem = nghi
	_dat(1.0 - exp(-3.0 * delta))
	cheo -= delta
	if v > 0.4 and cheo < 0.0 and nuoc:
		cheo = 2.3
		var p := to_global(Vector3(1.35, 0.0, cho_dung.z))
		nuoc.toe(p.x, p.z, 0.30)


func _dat(m: float) -> void:
	var p := _tai(s)
	var d := _tai(s + 1.4) - _tai(s - 1.4)
	var g := atan2(-d.x, -d.y)
	rotation.y = lerp_angle(rotation.y, g, m)
	var h := Bien.cao(p.x, p.y)
	position = Vector3(p.x, Bien.muc + h * 0.6, p.y)
	rotation.z = sin(Bien.t * 1.1) * 0.018
	rotation.x = sin(Bien.t * 0.8 + 1.0) * 0.010
	if nut_nguoi:
		nut_nguoi.global_position = to_global(cho_dung)
