extends Node3D
## Gai gỗ yêu mộc rừng phóng ra, tia nước yêu ngư phun ra: bay thẳng, trúng người thì đau, gặp tường, thân cây, tảng đá thì vỡ.

const TOC := 9.5
const XA := 12.0
const CAO := 1.1

var tran: Node3D
var nguoi: CharacterBody3D
var chu: Node3D            # con quái đã phóng (có thể đã chết khi gai còn bay)
var huong := Vector3.RIGHT
var sat := 12.0
var hinh := "gai_moc"     # ảnh trong chien_dau/, đầu hướng sang phải
var co := Vector2(2.0, 0.67)      # cỡ ảnh ngoài map
var mau_vo := Color(0.75, 0.85, 0.4)
var di := 0.0
var bong := 0.0


func _ready() -> void:
	position.y = MatCao.cao_tai(position.x, position.z) + CAO
	tran.mat_phang(hinh, self, huong, co, 0.55)


func _physics_process(delta: float) -> void:
	delta *= tran.nhip_quai()                      # né hoàn hảo thì gai cũng bay chậm lại
	var toi := position + huong * TOC * delta
	toi.y = MatCao.cao_tai(toi.x, toi.z) + CAO
	var tia := PhysicsRayQueryParameters3D.create(position, toi + huong * 0.4, 1, tran.mep_nuoc())
	if not get_world_3d().direct_space_state.intersect_ray(tia).is_empty():
		_vo()
		return
	position = toi
	di += TOC * delta
	bong -= delta
	if bong <= 0.0:
		bong = 0.05
		_de_bong()
	var v := nguoi.position - position
	v.y = 0.0
	if v.length() < 0.7 and nguoi.mau > 0.0:
		nguoi.trung_don(sat * randf_range(0.85, 1.15), huong * 6.0, chu if is_instance_valid(chu) else null)
		_vo()
	elif di >= XA:
		_vo()


func _vo() -> void:
	tran.no(position, 0.45, mau_vo)
	queue_free()


func _de_bong() -> void:
	var m: MeshInstance3D = tran.mat_phang(hinh, tran, huong, co, 0.55)
	m.position = position
	var tw := m.create_tween()
	tw.tween_method(preload("res://chien_dau/dung_hinh.gd").chinh.bind(m.material_override, "tan"), 0.6, 1.0, 0.12)
	tw.tween_callback(m.queue_free)
