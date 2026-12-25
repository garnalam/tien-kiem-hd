extends MeshInstance3D
## Mặt biển: giữ đồng hồ sóng chung để thuyền, cá, bọt nước cùng nhịp với hình sóng.

## Giây sóng hiện tại, độ cao mặt nước lặng.
static var t := 0.0
static var muc := -1.5
## Sóng to nhỏ: 1 = biển, kênh trong phố thì nhỏ hơn.
static var he := 1.0
@export var he_song := 1.0


## Độ cao sóng ở (x, z), giống hệt cao_song() trong song.gdshaderinc.
static func cao(x: float, z: float) -> float:
	var d := he * lerpf(1.35, 0.35, smoothstep(-24.0, 14.0, z))
	return d * (0.085 * sin(x * 0.34 + z * 0.50 - t * 1.25) + 0.055 * sin(-x * 0.42 + z * 0.72 - t * 1.62 + 1.0) + 0.032 * sin(x * 0.98 + z * 0.55 - t * 2.2 + 2.0))


func _ready() -> void:
	muc = position.y
	he = he_song
	((mesh as PrimitiveMesh).material as ShaderMaterial).set_shader_parameter("he_song", he_song)


func _process(delta: float) -> void:
	t += delta
	((mesh as PrimitiveMesh).material as ShaderMaterial).set_shader_parameter("t", t)
