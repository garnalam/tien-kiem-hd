extends Node3D
## Đệ tử phái Trượng tập bắn chưởng: nước tụ ở đầu trượng, thành quả cầu bay đi rồi vỡ tung ở chỗ gặp nhau.
## Hai bên cùng bắn thì hai cầu chạm nhau ở giữa; một bên bắn (hai_ben = false) thì cầu vỡ ngay trước người đỡ.
## Chạy theo đồng hồ chung với canh/nguoi_cho.gd: chu_ky và nhip phải giống người bắn.

const DUNG_HINH := preload("res://chien_dau/dung_hinh.gd")
const NGUOI := preload("res://canh/nguoi_cho.gd")

## Đầu trượng lúc chĩa ra (trái, phải) và chỗ cầu vỡ.
@export var trai := Vector3.ZERO
@export var phai := Vector3.ZERO
@export var cho_vo := Vector3.ZERO
@export var hai_ben := true
@export var chu_ky := 3.0
@export var nhip := 9.0
## Khung hình (tính theo nhịp) lúc nước bắt đầu tụ và lúc cầu rời đầu trượng.
@export var khung_tu := 1.0
@export var khung_tha := 3.0
## Giây bay từ đầu trượng tới chỗ vỡ.
@export var bay := 0.34
@export var co := 0.62
@export var vat_giot: StandardMaterial3D
## Vỡ trên mặt hồ thì mặt nước dưới đó cũng loang vòng.
@export var tren_nuoc: NodePath

const VO_LAU := 0.5
var cau: Array[Sprite3D] = []
var goc: Array[Vector3] = []
var vo: Sprite3D
var giot: CPUParticles3D
var da_vo := true
var nguoi: Array = []      # người bắn
var da_tim := false


func _ready() -> void:
	goc.append(trai)
	if hai_ben:
		goc.append(phai)
	for i in goc.size():
		var s := DUNG_HINH.tao("thuy_truong_jj_cau", 4, 2, false)
		s.material_override.set_shader_parameter("phat", 1.1)
		s.flip_h = i == 1
		s.visible = false
		add_child(s)
		cau.append(s)
	vo = DUNG_HINH.tao("thuy_truong_k_vo", 4, 3, false)
	vo.material_override.set_shader_parameter("phat", 1.1)
	vo.scale *= 0.8
	vo.position = cho_vo
	vo.visible = false
	add_child(vo)
	var q := QuadMesh.new()
	q.size = Vector2(0.09, 0.09)
	q.material = vat_giot
	giot = CPUParticles3D.new()
	giot.mesh = q
	giot.emitting = false
	giot.one_shot = true
	giot.explosiveness = 0.95
	giot.amount = 26
	giot.lifetime = 0.7
	giot.direction = Vector3.UP
	giot.spread = 80.0
	giot.gravity = Vector3(0, -8.0, 0)
	giot.initial_velocity_min = 1.4
	giot.initial_velocity_max = 3.4
	giot.scale_amount_min = 0.5
	giot.scale_amount_max = 1.5
	giot.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	giot.position = cho_vo
	add_child(giot)


func _process(_delta: float) -> void:
	if not da_tim:
		da_tim = true
		for g in goc:
			nguoi.append(NGUOI.gan_cho(get_parent(), position + g))
	if nguoi.any(NGUOI.dang_nghi):
		for s in cau:
			s.visible = false
		vo.visible = false
		da_vo = true
		return
	var t := fmod(Time.get_ticks_msec() / 1000.0, chu_ky)
	var t_tu := khung_tu / nhip
	var t_tha := khung_tha / nhip
	var t_vo := t_tha + bay
	var bat := t >= t_tu and t < t_vo
	for i in cau.size():
		var s: Sprite3D = cau[i]
		s.visible = bat
		if not bat:
			continue
		s.frame = int(t * 18.0 + i * 3) % 8
		var u := clampf((t - t_tha) / bay, 0.0, 1.0)
		s.position = goc[i].lerp(cho_vo, u)
		var lon := lerpf(0.2, 1.0, smoothstep(t_tu, t_tha, t)) * co
		s.scale = Vector3(0.88 * lon, 1.05 * lon, 1.0)
	if bat:
		da_vo = false
	elif t >= t_vo and not da_vo:
		da_vo = true
		giot.restart()
		var mat := get_node_or_null(tren_nuoc) if tren_nuoc else null
		if mat:
			mat.toe(cho_vo.x, cho_vo.z, 0.8)
	var v := (t - t_vo) / VO_LAU
	vo.visible = v >= 0.0 and v < 1.0
	if vo.visible:
		vo.frame = 5 + mini(int(v * 7.0), 6)
