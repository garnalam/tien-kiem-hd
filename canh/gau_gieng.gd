extends Node3D
## Giếng có người kéo gàu. Một lượt: thả gàu không xuống, gàu chạm nước thì nổi lập lờ, nghiêng cho nước tràn vào rồi chìm hẳn;
## người quay tay quay kéo gàu đầy từ dưới nước lên, để ráo, đổ đi rồi thả tiếp. Đang nói chuyện thì cả người lẫn gàu dừng.
## Nút đặt ở tâm trục quay; trục chạy theo z của nút (map xoay cả nút để trục nằm ngang).

@export var tho: Node3D
@export var truc: Node3D
@export var gau: Node3D
@export var day: Node3D
@export var vat_nuoc: ShaderMaterial
## Cao độ đáy gàu so với tâm trục: chìm hẳn dưới nước, nổi trên mặt nước, lên miệng giếng.
@export var y_chim := -2.50
@export var y_noi := -1.66
@export var y_cao := -1.08
## Mặt nước giếng so với tâm trục.
@export var y_nuoc := -1.42
## Số vòng quay cho một lần kéo, khung mỗi giây.
@export var vong := 4
@export var nhip := 7.0
## Góc tay quay ứng với khung 0 (độ).
@export var goc_dau := 213.0

const CAN := 0.94        # quai gàu cao hơn đáy gàu
const MIENG := 0.72      # miệng gàu cao hơn đáy gàu
enum { KEO, RAO, THA, CHIM }
var pha := KEO
var t := 0.0
var goc := 0.0
var gon := -1.0
var y_cu := 0.0
var nuoc: Node3D
var giot: CPUParticles3D


func _ready() -> void:
	nuoc = gau.get_node_or_null("Nuoc")
	y_cu = y_chim
	giot = CPUParticles3D.new()                    # nước nhỏ giọt từ đáy và miệng gàu
	giot.amount = 14
	giot.lifetime = 0.34
	giot.local_coords = false
	giot.emission_shape = CPUParticles3D.EMISSION_SHAPE_SPHERE
	giot.emission_sphere_radius = 0.34
	giot.direction = Vector3.DOWN
	giot.spread = 8.0
	giot.initial_velocity_min = 0.2
	giot.initial_velocity_max = 0.6
	giot.gravity = Vector3(0, -7.0, 0)
	giot.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	var h := BoxMesh.new()
	h.size = Vector3(0.045, 0.12, 0.045)
	var vl := StandardMaterial3D.new()
	vl.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	vl.albedo_color = Color(0.68, 0.90, 0.95)
	h.material = vl
	giot.mesh = h
	giot.emitting = false
	add_child(giot)


func _process(delta: float) -> void:
	if gon >= 0.0:
		gon += delta
		if gon > 3.0:
			gon = -1.0
		vat_nuoc.set_shader_parameter("gon", Vector3(gau.global_position.x, gau.global_position.z, gon))
	if tho.dang_noi:
		giot.emitting = false
		return
	t += delta
	var y := y_chim
	var nghieng := 0.0
	match pha:
		KEO:                                       # gàu đầy từ dưới nước lên
			var dai := vong * 8.0 / nhip
			y = lerpf(y_chim, y_cao, clampf(t / dai, 0.0, 1.0))
			_quay(fmod(t * nhip, 8.0))
			goc = -TAU * t * nhip / 8.0
			if t >= dai:
				_sang(RAO)
		RAO:                                       # để ráo rồi trút sang vò, gàu cạn
			y = y_cao
			_quay(0.0)
			var can := clampf((t - 1.5) / 0.9, 0.0, 1.0)      # nước trong gàu vơi dần
			nuoc.position.y = -0.34 * can
			nuoc.scale = Vector3(1.0 - 0.14 * can, 1.0, 1.0 - 0.14 * can)
			if t > 2.4:
				nuoc.visible = false
				_sang(THA)
		THA:                                       # buông tay, gàu không rơi xuống mặt nước
			var u := clampf(t / 0.8, 0.0, 1.0)
			y = lerpf(y_cao, y_noi, u * u)
			goc = TAU * 1.6 * u * u
			_buong()
			if t >= 0.8:
				_sang(CHIM)
		CHIM:                                      # nổi lập lờ, nghiêng cho nước vào, chìm hẳn
			var u := clampf((t - 0.9) / 1.3, 0.0, 1.0)
			var s := u * u * (3.0 - 2.0 * u)
			y = lerpf(y_noi + 0.05 * sin(t * 7.0) * (1.0 - u), y_chim, s)
			nghieng = 0.62 * clampf((t - 0.35) / 0.55, 0.0, 1.0) * (1.0 - clampf((t - 1.8) / 0.5, 0.0, 1.0))
			goc = TAU * (1.6 + 2.4 * s)
			_buong()
			if t > 2.9:
				nuoc.visible = true
				nuoc.position.y = 0.0
				nuoc.scale = Vector3.ONE
				_sang(KEO)
	# miệng hoặc đáy gàu vừa cắt mặt nước thì có vòng gợn
	for d: float in [0.0, MIENG]:
		if (y_cu + d - y_nuoc) * (y + d - y_nuoc) < 0.0:
			gon = 0.0
	y_cu = y
	tho.dong_ho = 99.0
	truc.rotation.z = deg_to_rad(goc_dau) + goc
	gau.position.y = y
	gau.rotation = Vector3(0.0, sin(t * 1.3) * 0.2 if pha == RAO else 0.0, nghieng)
	var quai := gau.position + gau.basis * Vector3(0, CAN, 0)
	day.position = Vector3(gau.position.x, quai.y, gau.position.z)
	day.scale.y = maxf(0.05, -quai.y)
	giot.position = gau.position + Vector3(0, 0.05, 0)
	giot.emitting = (pha == KEO and y > y_nuoc - 0.1) or (pha == RAO and t < 1.5)


## Hai tay nắm cần, khung động tác k.
func _quay(k: float) -> void:
	tho.dang = "rieng"
	tho.huong = "xuong"
	tho.phai = false
	tho.nhip = 0.0
	tho.khung = k


func _buong() -> void:
	tho.dang = "dung"
	tho._dat_huong_dung()


func _sang(p: int) -> void:
	pha = p
	t = 0.0
