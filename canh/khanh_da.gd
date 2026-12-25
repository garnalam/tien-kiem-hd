extends Node3D
## Giá khánh đá ở Hoàng Thổ Cung: đứng gần bấm E là gõ phiến ngay trước mặt. Phiến ấy đung đưa, rung và tỏa vòng sóng;
## hai phiến bên cạnh nghe tiếng thì rung theo, nhẹ hơn. Phiến to ngân lâu, vòng rộng; phiến nhỏ ngân ngắn, vòng hẹp.
## Vào nhóm "nguoi_cho" để hộp thoại tìm thấy như người; có bam_e() thì hộp thoại gọi hàm này chứ không mở lời thoại.

@export var luoi: Array[Mesh] = []
## Lỗ treo của từng phiến (theo gốc nút), bề rộng và chiều cao phiến.
@export var cho: PackedVector3Array = []
@export var rong: PackedFloat32Array = []
@export var cao: PackedFloat32Array = []
@export var chat: Material
@export var chat_vong: ShaderMaterial
@export var xa_them := 1.4
var duong: PackedVector3Array = []
var chu_bien := "E  Gõ khánh"
var cao_bien := 4.3
const MAU := Vector3(0.90, 1.0, 0.86)
var phien: Array[MeshInstance3D] = []
var vong: Array[MeshInstance3D] = []
var tuoi: PackedFloat32Array = []
var manh: PackedFloat32Array = []
var cho_go: Array = []


func _ready() -> void:
	add_to_group("nguoi_cho")
	for i in luoi.size():
		var m := MeshInstance3D.new()
		m.mesh = luoi[i]
		m.material_override = chat
		m.position = cho[i]
		add_child(m)
		phien.append(m)
		var v := MeshInstance3D.new()
		var t := QuadMesh.new()
		t.size = Vector2.ONE * (1.6 + rong[i] * 1.9)
		v.mesh = t
		var c: ShaderMaterial = chat_vong.duplicate()
		c.set_shader_parameter("mau", MAU)
		v.material_override = c
		v.position = cho[i] + Vector3(0, -0.36 - cao[i] * 0.5, 0.30)
		v.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		v.visible = false
		add_child(v)
		vong.append(v)
		tuoi.append(99.0)
		manh.append(0.0)


## Người chơi bấm E: gõ phiến ở ngay trước mặt.
func bam_e(nguoi: Node3D) -> void:
	var x := to_local(nguoi.global_position).x if nguoi else 0.0
	var gan := 0
	for i in cho.size():
		if absf(cho[i].x - x) < absf(cho[gan].x - x):
			gan = i
	go(gan)


func go(i: int) -> void:
	_rung(i, 1.0)
	for j: int in [i - 1, i + 1]:
		if j >= 0 and j < phien.size():
			cho_go.append([j, 0.22])


func _rung(i: int, a: float) -> void:
	tuoi[i] = 0.0
	manh[i] = a


func _process(delta: float) -> void:
	for k in range(cho_go.size() - 1, -1, -1):
		cho_go[k][1] -= delta
		if cho_go[k][1] <= 0.0:
			_rung(cho_go[k][0], 0.34)
			cho_go.remove_at(k)
	var g := Time.get_ticks_msec() / 1000.0
	for i in phien.size():
		# lúc yên thì chỉ đưa rất khẽ theo gió
		var lac := 0.014 * sin(g * 0.8 + i * 1.3)
		var run := 0.0
		if tuoi[i] < 6.0:
			tuoi[i] += delta
			var t := tuoi[i]
			var s := rong[i]
			lac += manh[i] * 0.20 * exp(-t * (0.75 + 0.35 * (1.4 - s))) * sin(t * (4.6 + 1.6 * (1.4 - s)))
			run = manh[i] * 0.030 * exp(-t * 1.8) * sin(t * (34.0 + 18.0 * (1.4 - s)))
			var u := t / (0.9 + s * 0.9)
			(vong[i].material_override as ShaderMaterial).set_shader_parameter("t", u)
			vong[i].transparency = 1.0 - manh[i]
			vong[i].visible = u < 1.6 and manh[i] > 0.5
		phien[i].rotation = Vector3(-lac, 0, run)
