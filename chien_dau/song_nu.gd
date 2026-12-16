extends Node3D
## JJJ Thủy trượng nữ: sóng lớn (PixelLab, tools/vfx_song_nu.py) dâng lên vừa cuộn tới chỗ quái, rồi đổ ập tại đó.
## Quái bị sóng quét qua hoặc bị sóng đổ trúng thì ngã, mỗi con trúng một lần.
## Tấm hình 5x5 ô 192x144, chân sóng ở (96, 126): 11 khung dâng, còn lại là khung đổ. Hình vẽ hướng sang phải.

const DUNG_HINH := preload("res://chien_dau/dung_hinh.gd")
const DANG := 11              # số khung dâng
const SO := {"": 25, "_xuong": 25, "_len": 24}
const FPS := 24.0
const DAU_DUONG := 1.7        # sóng bắt đầu dâng cách người chừng này (m)

var huong := Vector3.LEFT
var xa := 6.0                 # sóng đổ cách người chừng này (m)
var sat := 12.0
var tran: Node3D
var nguoi: CharacterBody3D
var t := 0.0
var so := 25
var goc := Vector3.ZERO
var da_do := false
var da_trung := {}
var hinh: Sprite3D
var den: OmniLight3D


func _ready() -> void:
	goc = position
	var duoi := ""
	if absf(huong.z) > absf(huong.x) * 1.2:
		duoi = "_xuong" if huong.z > 0.0 else "_len"
	so = SO[duoi]
	hinh = DUNG_HINH.tao("thuy_truong_nu_song" + duoi, 5, 5, false)
	hinh.material_override.set_shader_parameter("phat", 1.1)
	hinh.flip_h = duoi == "" and huong.x < 0.0
	hinh.offset = Vector2(0, 126 - 72)
	hinh.position = Vector3(0, 0.02, 0.05)
	hinh.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	add_child(hinh)
	den = OmniLight3D.new()
	den.light_color = Color(0.45, 0.82, 1.0)
	den.light_energy = 0.0
	den.omni_range = 4.5
	den.position = Vector3(0, 1.4, 0.6)
	add_child(den)
	position = goc + huong * DAU_DUONG


func _physics_process(delta: float) -> void:
	t += delta
	var k := int(t * FPS)
	if k >= so:
		queue_free()
		return
	hinh.frame = k
	var q := minf(t * FPS / DANG, 1.0)
	position = goc + huong * lerpf(DAU_DUONG, maxf(xa, DAU_DUONG), q)
	den.light_energy = 3.0 * q if not da_do else maxf(den.light_energy - delta * 6.0, 0.0)
	if not da_do:
		if q > 0.35:
			_quet(1.2)
		if k >= DANG + 2:
			da_do = true
			tran.rung(0.32)
			_quet(2.3)


func _quet(ban_kinh: float) -> void:
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		var v := q.position - position
		v.y = 0.0
		if da_trung.has(q) or not q.con_song() or v.length() > ban_kinh:
			continue
		da_trung[q] = true
		if q.trung_don(sat * randf_range(0.9, 1.15), huong * 8.0, true) and da_trung.size() <= 3:
			nguoi.them_kiem_khi(nguoi.kiem_khi_chem * 2.0)
