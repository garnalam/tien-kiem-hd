extends Node
## Lội nước nông: nhân vật và quái đi tới đâu nước bắn, vòng sóng loang tới đó; trong lạch đen thì bắn nước đen.

const Bien := preload("res://canh/mat_bien.gd")
@export var nhan_vat: NodePath = ^"../NhanVat"
@export var toe: NodePath = ^"../ToeLoi"
@export var toe_den: NodePath = ^"../ToeDen"
## Vùng nước đen: các đỉnh (x, z).
@export var vung_den: PackedVector2Array = []
const BUOC := 0.85
var nv: Node3D
var cu := {}
var quang := {}
var dem := 0


func _ready() -> void:
	nv = get_node_or_null(nhan_vat)


func _physics_process(_delta: float) -> void:
	dem += 1
	_theo(nv, 0.42)
	if dem % 3 == 0:
		for q in get_tree().get_nodes_in_group("quai"):
			if q.hinh.visible and q.collision_layer != 0:
				_theo(q, 0.6)
		if dem % 600 == 0:
			for k in cu.keys():
				if not is_instance_valid(k):
					cu.erase(k)
					quang.erase(k)


func _theo(n: Node3D, manh: float) -> void:
	if n == null:
		return
	var p := n.global_position
	var truoc: Vector3 = cu.get(n, p)
	cu[n] = p
	var y := MatCao.cao_tai(p.x, p.z)
	if y > Bien.muc - 0.10 or p.y > y + 0.35:       # trên cạn, hoặc đang nhảy
		quang[n] = BUOC * 0.6
		return
	var di := Vector2(p.x - truoc.x, p.z - truoc.z).length()
	if di > 3.0:
		return
	var s: float = quang.get(n, 0.0) + di
	if s >= BUOC:
		s = 0.0
		nuoc_tai(p, manh)
	quang[n] = s


func nuoc_tai(p: Vector3, manh: float) -> void:
	var t := get_node_or_null(toe_den if Geometry2D.is_point_in_polygon(Vector2(p.x, p.z), vung_den) else toe)
	if t:
		t.toe(p.x, p.z + 0.12, manh)
