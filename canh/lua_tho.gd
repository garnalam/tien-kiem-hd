extends Node3D
## Vệt lửa "thở" ở Biển Lửa: khí cháy phun theo nhịp, phồng cao rồi hạ sát đất. Lửa phồng mà đứng trong vệt thì bỏng;
## lửa hạ thì bước qua được, lướt nhanh qua lúc lửa phồng cũng không sao.

## Các đoạn lửa, mỗi đoạn một đường gãy: (x, y mặt đất, z).
@export var doan: Array[PackedVector3Array] = []
## Lệch nhịp với các vệt khác (giây).
@export var lech := 0.0
@export var ha := 3.2          # lửa hạ bấy lâu: đi qua được
@export var phong := 0.8        # phồng lên
@export var cao := 1.9         # giữ cao
@export var xuong := 0.7       # hạ xuống
@export var sat := 10.0
@export var rong := 0.72       # đứng cách vệt trong khoảng này thì bỏng
@export var nang_den := 1.6

const ANH := preload("res://canh/hoa/bien_lua/lua_nho.png")
const SH := preload("res://canh/khong_khi/lua_khi.gdshader")
const RONG := 65.0 / 24.0      # một ngọn: 65 x 60 điểm ảnh
const CAO := 60.0 / 24.0 / 0.839
const BUOC := 0.95

var t := 0.0
var muc := 0.0
var vl: ShaderMaterial
var den: Array[OmniLight3D] = []
var nguoi: CharacterBody3D


func _ready() -> void:
	t = lech
	nguoi = get_parent().get_node_or_null("NhanVat")
	vl = ShaderMaterial.new()
	vl.shader = SH
	vl.set_shader_parameter("anh", ANH)
	var q := QuadMesh.new()
	q.size = Vector2(RONG, CAO)
	q.center_offset = Vector3(0, CAO / 2.0, 0)
	q.material = vl
	var cho: Array[Vector3] = []
	for d in doan:
		var du := 0.35
		for i in d.size() - 1:
			var l := d[i].distance_to(d[i + 1])
			while du < l:
				cho.append(d[i].lerp(d[i + 1], du / l))
				du += BUOC
			du -= l
		var giua := d[d.size() / 2]
		var o := OmniLight3D.new()
		o.light_color = Color(1.0, 0.56, 0.22)
		o.omni_range = 7.0
		o.omni_attenuation = 0.9
		o.position = giua + Vector3(0, 1.6, 0.6)
		add_child(o)
		den.append(o)
	var m := MultiMesh.new()
	m.transform_format = MultiMesh.TRANSFORM_3D
	m.use_custom_data = true
	m.mesh = q
	m.instance_count = cho.size()
	var r := RandomNumberGenerator.new()
	r.seed = 7
	for i in cho.size():
		var lat := -1.0 if r.randf() < 0.5 else 1.0
		m.set_instance_transform(i, Transform3D(Basis().scaled(Vector3(lat, r.randf_range(0.82, 1.08), 1.0)), cho[i] + Vector3(r.randf_range(-0.15, 0.15), 0.02, 0.10 + 0.05 * (i % 3))))
		m.set_instance_custom_data(i, Color(r.randf(), r.randf_range(0.92, 1.06), 0, 0))
	var mi := MultiMeshInstance3D.new()
	mi.multimesh = m
	mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	mi.extra_cull_margin = 4.0
	add_child(mi)


## 0 = hạ sát đất, 1 = phồng cao; gần tới lúc phồng thì lửa đã rần rật nhú lên báo trước.
func _nhip() -> float:
	var u := fmod(t, ha + phong + cao + xuong)
	if u < ha:
		return 0.10 * smoothstep(ha - 0.9, ha, u) * (1.0 + sin(t * 30.0))
	u -= ha
	if u < phong:
		return smoothstep(0.0, 1.0, u / phong) * 0.94 + 0.06 * u / phong
	u -= phong
	if u < cao:
		return 0.94 + 0.06 * sin(t * 7.0)
	return 1.0 - smoothstep(0.0, 1.0, (u - cao) / xuong)


func dang_phong() -> bool:
	return muc > 0.55


func _physics_process(delta: float) -> void:
	t += delta
	muc = _nhip()
	vl.set_shader_parameter("muc", muc)
	for o in den:
		o.light_energy = nang_den * (0.28 + 0.85 * muc + 0.05 * sin(t * 17.0))
	if not dang_phong() or nguoi == null or nguoi.mau <= 0.0 or nguoi.trang_thai == nguoi.LUOT:
		return
	var p := Vector2(nguoi.position.x, nguoi.position.z)
	for d in doan:
		for i in d.size() - 1:
			var g := Geometry2D.get_closest_point_to_segment(p, Vector2(d[i].x, d[i].z), Vector2(d[i + 1].x, d[i + 1].z))
			if p.distance_to(g) < rong:
				var v := p - g
				if v.length() < 0.02:
					v = Vector2(0, 1)
				v = v.normalized() * 7.0
				nguoi.trung_don(sat, Vector3(v.x, 0, v.y))      # đang bất tử thì hàm này tự bỏ qua
				return
