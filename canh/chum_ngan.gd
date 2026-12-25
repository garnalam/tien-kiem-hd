extends Node3D
## Bệ bảy cái chum ở Chợ Gốm: cậu bé cầm đũa gõ tới cái nào thì cái đó rung và tỏa vòng sóng.
## Chum to rung chậm, ngân lâu, vòng rộng; chum nhỏ rung nhanh, vòng hẹp. Không có hai cái nào giống nhau.

## Người gõ (canh/nguoi_cho.gd): mỗi lần động tác riêng chạy tới khung khung_go là một tiếng.
@export var be: Node3D
@export var luoi: Array[Mesh] = []
@export var cho: PackedVector3Array = []
## Bán kính bụng và chiều cao từng cái.
@export var to: PackedFloat32Array = []
@export var cao: PackedFloat32Array = []
@export var chat: Material
@export var chat_vong: ShaderMaterial
@export var khung_go := 1
const MAU := [Vector3(1.0, 0.82, 0.55), Vector3(1.0, 0.92, 0.5), Vector3(0.86, 0.86, 1.0), Vector3(1.0, 0.74, 0.6), Vector3(1.0, 0.98, 0.86), Vector3(0.82, 1.0, 0.76), Vector3(1.0, 0.84, 0.66)]
var chum: Array[MeshInstance3D] = []
var vong: Array[MeshInstance3D] = []
var tuoi: PackedFloat32Array = []
var truoc := -1


func _ready() -> void:
	for i in luoi.size():
		var m := MeshInstance3D.new()
		m.mesh = luoi[i]
		m.material_override = chat
		m.position = cho[i]
		add_child(m)
		chum.append(m)
		var v := MeshInstance3D.new()
		var t := PlaneMesh.new()
		t.size = Vector2.ONE * (1.9 + to[i] * 3.4)
		v.mesh = t
		var c: ShaderMaterial = chat_vong.duplicate()
		c.set_shader_parameter("mau", MAU[i % MAU.size()])
		v.material_override = c
		v.position = cho[i] + Vector3(0, cao[i] + 0.06, 0)
		v.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		v.visible = false
		add_child(v)
		vong.append(v)
		tuoi.append(99.0)


## Gõ cái thứ i.
func go(i: int) -> void:
	tuoi[i] = 0.0
	vong[i].visible = true


func _process(delta: float) -> void:
	if be:
		var k := -1
		if be.dang == "rieng" and not be.dang_noi:
			k = int(be.khung)
		if k == khung_go and truoc != khung_go:
			var gan := 0
			var p := be.global_position + Vector3(0.5, 0, -1.0)
			for i in chum.size():
				if Vector2(chum[i].global_position.x - p.x, chum[i].global_position.z - p.z).length() < Vector2(chum[gan].global_position.x - p.x, chum[gan].global_position.z - p.z).length():
					gan = i
			go(gan)
		truoc = k
	for i in chum.size():
		if tuoi[i] > 4.0:
			continue
		tuoi[i] += delta
		var t := tuoi[i]
		var s := to[i]
		var a := exp(-t * (1.1 + 1.6 * (0.6 - s))) * 0.045
		var w := 22.0 / (0.35 + s)
		chum[i].rotation.z = a * sin(t * w)
		chum[i].scale = Vector3(1.0 + a * 0.6 * cos(t * w * 1.3), 1.0, 1.0 + a * 0.6 * sin(t * w * 1.3))
		var u := t / (1.3 + s * 1.6)
		(vong[i].material_override as ShaderMaterial).set_shader_parameter("t", u)
		vong[i].visible = u < 1.6
		if t > 4.0:
			chum[i].rotation.z = 0.0
			chum[i].scale = Vector3.ONE
