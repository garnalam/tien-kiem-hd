extends Camera3D
## Máy quay chéo từ trên xuống, bám theo nhân vật, hơi ngó trước hướng đang đi.

@export var muc_tieu: CharacterBody3D
@export var muot := 7.0
## Ngó trước bao xa khi nhân vật chạy (giây).
@export var ngo_truoc := 0.14
## Vật liệu chung của vật thể, cần biết chỗ nhân vật để không che mất.
@export var vat_lieu: ShaderMaterial
var lech: Vector3
var ngo := Vector3.ZERO


func _ready() -> void:
	physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	lech = position - muc_tieu.position


func _process(delta: float) -> void:
	# Vị trí đã nội suy giữa hai nhịp vật lý, nên nhân vật không giật so với máy quay
	var p := muc_tieu.get_global_transform_interpolated().origin
	ngo = ngo.lerp(muc_tieu.velocity.limit_length(7.0) * ngo_truoc, 1.0 - exp(-3.0 * delta))
	position = position.lerp(p + ngo + lech, 1.0 - exp(-muot * delta))
	if vat_lieu:
		vat_lieu.set_shader_parameter("nhan_vat", p)
