extends Node3D
## Trạm xe: Phu Xe đứng ở gốc nút, xe và ngựa ở bên cạnh. ChuyenCanh đặt người chơi vào đây như một cổng (vao, huong_vao, nghi).

## "xe" = ngựa kéo xe, "ngua" = chỉ có ngựa (chỗ hẹp), "khong" = chỉ Phu Xe (chỗ đã có xe sẵn).
@export_enum("xe", "ngua", "khong") var kieu := "xe"
## Xe đậu bên phải Phu Xe (mặc định bên trái).
@export var ben_phai := false
## Người chơi tới nơi thì đứng ở đây (tính từ Phu Xe), nhìn về phía Phu Xe.
@export var vao := Vector3(0, 0, 1.7)
@export var huong_vao := "len"

const NGUA := preload("res://canh/trung_chau/dich_tram/dong/ngua_8.png")
const XE := preload("res://canh/phu_xe/xe.obj")
const VL := preload("res://canh/phu_xe/xe.tres")

var nghi := 0.0
var vl: ShaderMaterial
var nv: Node3D


func _enter_tree() -> void:
	var b := 1.0 if ben_phai else -1.0
	if kieu == "xe":
		_dat_xe(b)
	if kieu != "khong":
		_dat_ngua(Vector3(b * 2.6, 0, 0.2) if kieu == "xe" else Vector3(b * 2.2, 0, -0.1))


func _dat_xe(b: float) -> void:
	var than := _khoi("XePhuXe", Vector3(b * 5.0, 0, -0.87), Vector3(4.0, 2.5, 1.2), Vector3(b * 0.2, 1.25, -0.5))
	var h := MeshInstance3D.new()
	h.mesh = XE
	h.scale.x = -b                    # hình gốc: càng xe chĩa sang phải
	vl = VL.duplicate()
	h.material_override = vl
	than.add_child(h)


func _dat_ngua(p: Vector3) -> void:
	var than := _khoi("NguaPhuXe", p, Vector3(2.0, 2.5, 0.8), Vector3(0, 1.25, -0.2))
	var n: Node3D = preload("res://canh/hinh_dong.gd").new()
	n.anh = NGUA
	n.so_khung = 24
	n.fps = 6.0
	n.goc = 86.0
	n.bong = true
	n.lat = p.x > 0.0
	than.add_child(n)


func _khoi(ten: String, p: Vector3, co: Vector3, tam: Vector3) -> StaticBody3D:
	var t := StaticBody3D.new()
	t.name = ten
	t.position = p
	var c := CollisionShape3D.new()
	c.shape = BoxShape3D.new()
	c.shape.size = co
	c.position = tam
	t.add_child(c)
	add_child(t)
	return t


func _process(_d: float) -> void:
	if vl == null:
		set_process(false)
		return
	if nv == null:
		nv = get_tree().get_first_node_in_group("nhan_vat")
	if nv:
		vl.set_shader_parameter("nhan_vat", nv.global_position)      # đứng sau xe thì xe thưa đi để thấy người
