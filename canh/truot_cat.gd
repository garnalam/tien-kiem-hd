extends Node
## Sườn cồn dốc thì cát tuột: đứng trên đó là trượt xuống chân cồn, không trèo ngược lên được. Quái cũng thế.

@export var nhan_vat: NodePath = ^"../NhanVat"
@export var chien_dau: NodePath = ^"../ChienDau"
## Dốc hơn chừng này (cao chia ngang) thì tuột.
@export var doc := 0.60
@export var toc := 3.4
var nv: CharacterBody3D
var tran: Node3D
var dem := 0


func _ready() -> void:
	nv = get_node_or_null(nhan_vat)
	tran = get_node_or_null(chien_dau)
	process_physics_priority = 10


func _physics_process(delta: float) -> void:
	dem += 1
	if nv:
		_day(nv, delta)
	for q in get_tree().get_nodes_in_group("quai"):
		if q.collision_layer != 0 and q.hinh.visible:
			_day(q, delta)


func _day(n: CharacterBody3D, delta: float) -> void:
	var p := n.position
	const E := 0.35
	var g := Vector3(MatCao.cao_tai(p.x + E, p.z) - MatCao.cao_tai(p.x - E, p.z), 0, MatCao.cao_tai(p.x, p.z + E) - MatCao.cao_tai(p.x, p.z - E)) / (2.0 * E)
	if g.length() < doc:
		return
	var len_ := g.normalized()
	n.move_and_collide(-len_ * (toc + maxf(0.0, n.velocity.dot(len_))) * delta)
	n.position.y = MatCao.cao_tai(n.position.x, n.position.z)
	if tran and dem % 11 == 0:
		tran.bui(n.position + Vector3(randf_range(-0.3, 0.3), 0, 0.1), Color(0.93, 0.76, 0.52), 0.8)
