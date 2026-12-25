extends Node3D
## Thuyền đậu trên sóng: nổi theo đúng mặt nước dưới mũi, đuôi và hai mạn, thêm chút lắc riêng khi gió giật.

const Bien := preload("res://canh/mat_bien.gd")
## Dài và rộng của thuyền; thuyền càng to càng ì.
@export var dai := 8.0
@export var rong := 3.0
@export var nghieng := 1.0
@export var pha := 0.0
var goc := Vector3.ZERO
var xoay := Vector3.ZERO


func _ready() -> void:
	goc = position
	xoay = rotation_degrees


func _process(delta: float) -> void:
	var toi := Vector2(-sin(deg_to_rad(xoay.y)), -cos(deg_to_rad(xoay.y)))
	var ngang := Vector2(-toi.y, toi.x)
	var c := Vector2(goc.x, goc.z)
	var h := func(p: Vector2) -> float: return Bien.cao(p.x, p.y)
	var mui: float = h.call(c + toi * dai * 0.35)
	var duoi: float = h.call(c - toi * dai * 0.35)
	var trai: float = h.call(c - ngang * rong * 0.5)
	var phai: float = h.call(c + ngang * rong * 0.5)
	var m := 1.0 - exp(-4.0 * delta)
	position.y = lerpf(position.y, goc.y + (mui + duoi + trai + phai) * 0.25, m)
	var lac := sin(Bien.t * 0.9 + pha) * 0.9 + sin(Bien.t * 2.1 + pha * 1.7) * 0.35
	var doc := rad_to_deg(atan2(mui - duoi, dai * 0.7)) * nghieng
	var nga := rad_to_deg(atan2(phai - trai, rong)) * 0.6 * nghieng + lac * nghieng
	rotation_degrees.x = lerpf(rotation_degrees.x, xoay.x + doc, m)
	rotation_degrees.z = lerpf(rotation_degrees.z, xoay.z + nga, m)
