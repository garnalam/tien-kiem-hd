extends Node3D
## Mũi tên của người tập bắn: bay từ cung tới bia đúng lúc người ấy buông dây, cắm lại đó, ba mũi thay nhau.
## Chạy theo cùng đồng hồ chung với canh/nguoi_cho.gd (chu_ky và nhip phải giống người bắn).

@export var nguoi: Node3D
@export var tu := Vector3.ZERO
@export var den := Vector3.ZERO
@export var chu_ky := 3.4
@export var nhip := 6.0
## Khung hình (tính theo nhịp) lúc buông dây.
@export var khung_tha := 5.0
@export var bay := 0.28
## "ten" = mũi tên, "tieu" = phi tiêu thép buộc tua đỏ.
@export var kieu := "ten"

const CAM := [Vector3(0, 0.0, 0.0), Vector3(0, 0.17, 0.09), Vector3(0, -0.15, 0.07)]
var ten: Array[Node3D] = []


func _ready() -> void:
	for i in CAM.size():
		var t := Node3D.new()
		if kieu == "tieu":
			_hop(t, Vector3(0.30, 0.10, 0.05), Vector3(-0.08, 0, 0), Color(0.86, 0.88, 0.92))
			_hop(t, Vector3(0.18, 0.05, 0.05), Vector3(-0.30, 0, 0), Color(0.36, 0.34, 0.40))
			_hop(t, Vector3(0.22, 0.09, 0.07), Vector3(-0.48, 0, 0), Color(0.86, 0.16, 0.14))
		else:
			_hop(t, Vector3(0.95, 0.045, 0.045), Vector3(-0.47, 0, 0), Color(0.55, 0.36, 0.2))
			_hop(t, Vector3(0.14, 0.08, 0.08), Vector3(-0.02, 0, 0), Color(0.75, 0.78, 0.8))
			_hop(t, Vector3(0.22, 0.14, 0.03), Vector3(-0.84, 0, 0), Color(0.93, 0.92, 0.85))
			_hop(t, Vector3(0.22, 0.03, 0.14), Vector3(-0.84, 0, 0), Color(0.45, 0.72, 0.42))
		t.visible = false
		add_child(t)
		ten.append(t)


func _hop(cha: Node3D, co: Vector3, cho: Vector3, mau: Color) -> void:
	var m := MeshInstance3D.new()
	var b := BoxMesh.new()
	b.size = co
	var v := StandardMaterial3D.new()
	v.albedo_color = mau
	v.roughness = 1.0
	b.material = v
	m.mesh = b
	m.position = cho
	cha.add_child(m)


func _process(_delta: float) -> void:
	if nguoi and not nguoi.visible:      # nhiệm vụ cất người bắn đi: cất cả tên
		for x in ten:
			x.visible = false
		return
	var g := Time.get_ticks_msec() / 1000.0 - khung_tha / nhip
	var lan := floori(g / chu_ky)
	var u := g - lan * chu_ky
	var t := ten[posmod(lan, ten.size())]
	var dich: Vector3 = den + CAM[posmod(lan, ten.size())]
	if u < bay:
		if nguoi and nguoi.dang_noi:
			t.visible = false
			return
		t.visible = true
		var k := u / bay
		t.position = tu.lerp(dich, k) + Vector3(0, sin(k * PI) * 0.18, 0)
		t.rotation.z = atan2(dich.y - tu.y + cos(k * PI) * 0.56, dich.x - tu.x)
	else:
		var s := u - bay                       # cắm vào bia: rung rồi tắt dần
		t.position = dich
		t.rotation.z = sin(s * 60.0) * 0.12 * exp(-s * 7.0)
