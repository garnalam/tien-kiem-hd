extends Node3D
## Phi kiếm của kiếm trận, lượn quanh một điểm (tượng kiếm). Nút đặt ở tâm vòng bay; lưỡi trong lưới nằm ngang, mũi quay về -x.
## Mọi vị trí tính từ một hàm trơn theo thời gian (_cho), nên vệt sáng và bóng kiếm bám đúng đường bay, không giật theo khung hình.
## Cứ `chu_ky` giây các kiếm cùng thu vòng, vút lên quấn quanh tượng rồi tản ra; lâu lâu mỗi kiếm xoay một vòng quanh thân.

const SH_KIEM := preload("res://canh/phi_kiem.gdshader")
const SH_VET := preload("res://canh/phi_kiem_vet.gdshader")
const SH_QUANG := preload("res://canh/phi_kiem_quang.gdshader")
const HUONG_MAY := Vector3(0, 0.545, 0.839)      # từ cảnh nhìn về máy quay
const SO_BONG := 3                               # bóng kiếm mờ kéo theo sau
const DOT := 44                                  # số đốt của vệt sáng

@export var luoi: ArrayMesh
@export var anh: Texture2D
## Tấm quầng sáng mềm quanh kiếm.
@export var luoi_quang: ArrayMesh
@export var anh_quang: Texture2D
@export var mau := Color(0.25, 0.62, 1.0)
@export var ban_kinh := 6.0
@export var cao := 4.5
## Rađian mỗi giây.
@export var toc := 1.15
@export var pha := 0.0
## Độ nghiêng của mặt phẳng vòng bay.
@export var nghieng := 12.0
@export var chu_ky := 16.0
## Vệt sáng dài bao nhiêu giây, rộng bao nhiêu.
@export var vet_giay := 1.1
@export var vet_rong := 0.52
@export var to := 0.6

var kiem: MeshInstance3D
var bong: Array[MeshInstance3D] = []
var vet := ImmediateMesh.new()
var vl_kiem := ShaderMaterial.new()
var vl_quang := ShaderMaterial.new()
var vl_vet := ShaderMaterial.new()
var den := OmniLight3D.new()
var t := 0.0


func _ready() -> void:
	vl_kiem.shader = SH_KIEM
	vl_kiem.set_shader_parameter("anh", anh)
	vl_kiem.set_shader_parameter("mau", mau)
	vl_kiem.set_shader_parameter("pha", pha)
	kiem = _khoi(luoi, vl_kiem, true)
	vl_quang.shader = SH_QUANG
	vl_quang.set_shader_parameter("anh", anh_quang)
	vl_quang.set_shader_parameter("mau", mau)
	vl_quang.render_priority = -1
	var q := _khoi(luoi_quang, vl_quang, false)
	q.reparent(kiem, false)
	for i in SO_BONG:
		var vl := ShaderMaterial.new()
		vl.shader = SH_QUANG
		vl.set_shader_parameter("anh", anh_quang)
		vl.set_shader_parameter("mau", mau)
		vl.set_shader_parameter("loi", 1.0)
		vl.set_shader_parameter("manh", 0.42 * (1.0 - float(i) / SO_BONG))
		vl.render_priority = -2
		bong.append(_khoi(luoi_quang, vl, false))
	vl_vet.shader = SH_VET
	vl_vet.set_shader_parameter("mau", mau)
	vl_vet.set_shader_parameter("pha", pha)
	vl_vet.render_priority = -3
	var v := _khoi(vet, vl_vet, false)
	v.extra_cull_margin = 12.0
	den.light_color = mau.lerp(Color.WHITE, 0.25)
	den.omni_range = 4.2
	kiem.add_child(den)
	kiem.add_child(_tia())
	t = 20.0                    # vào cảnh là kiếm đã đang bay, vệt đủ dài


func _khoi(m: Mesh, vl: Material, bong_do: bool) -> MeshInstance3D:
	var k := MeshInstance3D.new()
	k.mesh = m
	k.material_override = vl
	k.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_ON if bong_do else GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	add_child(k)
	return k


## Bụi sáng rơi lại dọc đường bay.
func _tia() -> GPUParticles3D:
	var p := GPUParticles3D.new()
	var m := ParticleProcessMaterial.new()
	m.emission_shape = ParticleProcessMaterial.EMISSION_SHAPE_BOX
	m.emission_box_extents = Vector3(2.2, 0.15, 0.15)
	m.direction = Vector3(0, 1, 0)
	m.spread = 180.0
	m.initial_velocity_min = 0.15
	m.initial_velocity_max = 0.7
	m.gravity = Vector3(0, -0.7, 0)
	m.scale_min = 0.5
	m.scale_max = 1.3
	var co := Curve.new()
	co.add_point(Vector2(0, 0.3))
	co.add_point(Vector2(0.15, 1.0))
	co.add_point(Vector2(1, 0.0))
	var cot := CurveTexture.new()
	cot.curve = co
	m.scale_curve = cot
	p.process_material = m
	var o := QuadMesh.new()
	o.size = Vector2(0.085, 0.085)
	var vl := StandardMaterial3D.new()
	vl.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	vl.billboard_mode = BaseMaterial3D.BILLBOARD_PARTICLES
	vl.albedo_color = mau.lerp(Color.WHITE, 0.55) * 1.6
	o.material = vl
	p.draw_pass_1 = o
	p.amount = 26
	p.lifetime = 1.1
	p.local_coords = false
	p.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	p.visibility_aabb = AABB(Vector3(-14, -8, -14), Vector3(28, 16, 28))
	return p


## 0 lúc tản ra, 1 lúc cả trận thu vòng quấn quanh tượng.
func _thu(g: float) -> float:
	return pow(0.5 - 0.5 * cos(TAU * g / chu_ky), 4.0)


func _cho(g: float) -> Vector3:
	var w := _thu(g)
	# góc luôn tăng: nhanh dần khi thu vòng, chậm lại khi tản ra
	var a := pha + toc * g + TAU * g / chu_ky - sin(TAU * g / chu_ky) + 0.16 * sin(0.8 * g + pha)
	var r := lerpf(ban_kinh + sin(g * 0.63 + pha) * 0.5, 3.5, w)
	var h := cao + sin(a + pha * 2.0) * ban_kinh * tan(deg_to_rad(nghieng)) + sin(g * 1.3 + pha * 2.0) * 0.22
	h = lerpf(h, 4.7 + 0.7 * sin(a + pha), w)
	return Vector3(cos(a) * r, h, sin(a) * r * 0.84)


func _the(g: float) -> Transform3D:
	var x := -(_cho(g + 0.05) - _cho(g - 0.05)).normalized()
	# mặt lưỡi ngửa về phía máy quay, cộng chao nhẹ và một vòng xoay quanh thân
	var z := (HUONG_MAY - x * x.dot(HUONG_MAY)).normalized()
	var k := fposmod(g + pha * 1.7, 8.0) / 8.0
	z = z.rotated(x, 0.38 * sin(g * 1.1 + pha) + TAU * smoothstep(0.0, 0.15, k))
	return Transform3D(Basis(x * to, z.cross(x) * to, z * to), _cho(g))


func _process(delta: float) -> void:
	t += delta
	var w := _thu(t)
	kiem.transform = _the(t)
	for i in SO_BONG:
		bong[i].transform = _the(t - 0.1 * (i + 1))
	vl_quang.set_shader_parameter("manh", 0.62 + 0.14 * sin(t * 2.6 + pha) + 0.3 * w)
	vl_kiem.set_shader_parameter("ruc", w)
	den.light_energy = 1.0 + 0.2 * sin(t * 2.6 + pha) + 1.2 * w
	vet.clear_surfaces()
	vet.surface_begin(Mesh.PRIMITIVE_TRIANGLE_STRIP)
	var dai := vet_giay * (1.0 + 0.25 * w)
	for i in DOT + 1:
		var k := float(i) / DOT
		var g := t - k * dai
		var q := _cho(g)
		var n := (_cho(g + 0.03) - _cho(g - 0.03)).cross(HUONG_MAY).normalized() * vet_rong
		vet.surface_set_uv(Vector2(k, 0))
		vet.surface_add_vertex(q + n)
		vet.surface_set_uv(Vector2(k, 1))
		vet.surface_add_vertex(q - n)
	vet.surface_end()
