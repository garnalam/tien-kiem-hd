extends Node3D
## Không khí của cảnh: hoa rơi, hạt sáng, bụi chân, bướm, đèn lung linh. F5 tắt/bật.

@export var muc_tieu: CharacterBody3D
## Ảnh cánh rơi riêng của cảnh (6 khung x 3 màu như canh_hoa.png); để trống thì dùng cánh hoa đào.
@export var anh_hoa: Texture2D
## Cây nào rụng hoa/lá: tên nút bắt đầu bằng một trong các tên này. Cảnh không có cây nào như vậy thì không rơi.
@export var cay_roi: PackedStringArray = ["anh_dao", "cay_dao", "cay_hoa", "dao_co_thu", "ngan_hanh", "phong"]
const ANH_BUOM := preload("res://canh/khong_khi/buom.png")
const CHO_BUOM := [Vector3(9.4, 1.3, 6), Vector3(-9.4, 1.2, 6), Vector3(16.8, 1.3, 6), Vector3(-13, 1.3, -3.4), Vector3(12.5, 1.2, -3.2)]

var bat := true
var t := 0.0
var buom: Array[Sprite3D] = []
var den: Array[Node] = []
@onready var hoa: GPUParticles3D = $HoaRoi
@onready var sang: GPUParticles3D = $HatSang
@onready var bui: GPUParticles3D = $BuiChan


func _ready() -> void:
	physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	den = get_parent().find_children("Den", "OmniLight3D", true, false)
	var cay := PackedVector4Array()
	for n in get_parent().get_children():
		if n is Node3D and cay.size() < 24:
			for ten in cay_roi:
				if String(n.name).begins_with(ten):
					var g := (n as Node3D).global_position
					cay.append(Vector4(g.x, g.y, g.z, 1.6))
					break
	var pm := (hoa.process_material as ShaderMaterial)
	pm.set_shader_parameter("so_cay", cay.size())
	if cay.size() > 0:
		cay.resize(24)
		pm.set_shader_parameter("cay", cay)
	if anh_hoa:
		var q := (hoa.draw_pass_1 as QuadMesh).duplicate() as QuadMesh
		var m := (q.material as ShaderMaterial).duplicate() as ShaderMaterial
		m.set_shader_parameter("anh", anh_hoa)
		q.material = m
		hoa.draw_pass_1 = q
	for i in CHO_BUOM.size():
		var s := Sprite3D.new()
		s.texture = ANH_BUOM
		s.hframes = 4
		s.pixel_size = 0.04
		s.billboard = BaseMaterial3D.BILLBOARD_ENABLED
		s.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
		s.alpha_cut = SpriteBase3D.ALPHA_CUT_DISCARD
		add_child(s)
		buom.append(s)


func _process(delta: float) -> void:
	t += delta
	var p := muc_tieu.position
	(hoa.process_material as ShaderMaterial).set_shader_parameter("tam", p)
	sang.position = p + Vector3(0, 1.8, -1)
	bui.position = p + Vector3(0, 0.1, 0)
	bui.emitting = bat and muc_tieu.get_real_velocity().length() > 4.5
	for i in buom.size():
		var k := t * 0.8 + i * 2.1
		buom[i].position = CHO_BUOM[i] + Vector3(sin(k) * 1.4 + sin(k * 2.7) * 0.4, sin(k * 3.1) * 0.3, cos(k * 0.8) * 1.0)
		buom[i].frame = (i % 2) * 2 + int(t * 9.0 + i) % 2
	for i in den.size():
		den[i].light_energy = 0.8 + 0.12 * sin(t * 7.0 + i * 2.0) + 0.08 * sin(t * 13.7 + i)


func doi() -> void:
	bat = not bat
	visible = bat
	hoa.emitting = bat
	sang.emitting = bat
