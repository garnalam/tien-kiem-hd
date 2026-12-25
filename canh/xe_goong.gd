extends Node3D
## Xe goòng chạy trên ray, có thợ đẩy phía sau: ra khỏi mỏ -> cuối ray -> nghỉ -> đẩy ngược về cửa mỏ.
## Gặp nhân vật chính đứng chắn phía trước, hoặc thợ đang nói chuyện, thì dừng lại chờ.
## Thợ là một nguoi_cho.gd; ảnh có hàng 6 = đẩy về tây nam, hàng 7 = đẩy về đông bắc (6 khung đầu).

@export var duong: PackedVector3Array
@export var tho: NodePath
@export var toc := 1.0
@export var nghi_dau := 4.0
## Thợ đứng sau tâm xe bao xa.
@export var cach := 1.75

const HANG_RA := 6
const HANG_VE := 7
const SO_KHUNG := 6

var dai := PackedFloat32Array()
var s := 0.0
var chieu := 1.0
var nghi := 2.0
var khung := 0.0
var nguoi: Node3D
var nv: Node3D


func _ready() -> void:
	dai.append(0.0)
	for i in range(1, duong.size()):
		dai.append(dai[i - 1] + duong[i].distance_to(duong[i - 1]))
	nguoi = get_node_or_null(tho)
	nv = get_tree().current_scene.get_node_or_null("NhanVat") if get_tree().current_scene else null
	_dat()


## Điểm trên ray ở quãng đường q; ngoài hai đầu thì kéo dài thẳng ra.
func _diem(q: float) -> Vector3:
	var n := duong.size()
	if q <= 0.0:
		return duong[0] + (duong[0] - duong[1]).normalized() * -q
	if q >= dai[n - 1]:
		return duong[n - 1] + (duong[n - 1] - duong[n - 2]).normalized() * (q - dai[n - 1])
	var i := 1
	while dai[i] < q:
		i += 1
	return duong[i - 1].lerp(duong[i], (q - dai[i - 1]) / (dai[i] - dai[i - 1]))


func _dat() -> void:
	position = _diem(s)
	var h := _diem(s + 0.4) - _diem(s - 0.4)
	rotation.y = atan2(-h.z, h.x)
	if nguoi:
		nguoi.position = _diem(s - cach * chieu)


func _process(delta: float) -> void:
	if nguoi and nguoi.dang_noi:
		nguoi.set_process(true)
		return
	if nguoi:
		nguoi.set_process(false)
	var chay := nghi <= 0.0
	nghi -= delta
	if chay and nv:
		var toi := _diem(s + 1.6 * chieu) - nv.position
		toi.y = 0.0
		chay = toi.length() > 1.5
	if chay:
		s += toc * chieu * delta
		khung = fmod(khung + delta * 8.0 * toc, float(SO_KHUNG))
		if s <= 0.0 or s >= dai[dai.size() - 1]:
			s = clampf(s, 0.0, dai[dai.size() - 1])
			chieu = -chieu
			nghi = nghi_dau * randf_range(0.8, 1.4)
		_dat()
	if nguoi and nguoi.hinh:
		nguoi.hinh.frame = (HANG_RA if chieu > 0.0 else HANG_VE) * nguoi.hinh.hframes + int(khung)
		nguoi.hinh.flip_h = false
		nguoi.vl.set_shader_parameter("lat", 1.0)
