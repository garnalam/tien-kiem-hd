extends Node3D
## Phần chung của hai lớp cường hoá đi theo người phái Giáo (than_toc.gd, loi_thuong.gd): đếm giờ trên đầu, tự tắt khi hết giờ, gục hay đổi nhân vật.
const VG := preload("res://chien_dau/ve_giao.gd")

var tran: Node3D
var nguoi: CharacterBody3D
var bo_dau := ""
var ve: Node3D
var con := 0.0
var t := 0.0
var tan_roi := false
var dem: Label3D
var mau_dem := Color(0.8, 0.88, 1.0)
var cao_dem := 3.7


## Lớp cường hoá `ten` đang bật trên người n, không có thì null.
static func dang_bat(n: Node, ten: String) -> Node3D:
	var k: Variant = n.get_meta(ten) if n.has_meta(ten) else null
	return k if is_instance_valid(k) and not k.tan_roi and k.bo_dau == n.bo_hinh else null


func _gan(n: CharacterBody3D, ten: String) -> void:
	nguoi = n
	tran = n.tran
	bo_dau = n.bo_hinh
	ve = VG.dat(n)
	n.set_meta(ten, self)
	tran.add_child(self)


func _ready() -> void:
	physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	dem = Label3D.new()
	dem.font = preload("res://ui/phong_chu/ark_pixel_12.ttf")
	dem.font_size = 48
	dem.outline_size = 12
	dem.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	dem.pixel_size = 0.0098
	dem.billboard = BaseMaterial3D.BILLBOARD_ENABLED
	dem.no_depth_test = true
	dem.render_priority = 10
	dem.outline_render_priority = 9
	dem.modulate = mau_dem
	dem.visible = false
	add_child(dem)


func tat() -> void:
	if tan_roi:
		return
	tan_roi = true
	_het()
	queue_free()


## Trả lại những gì đã đổi trên người.
func _het() -> void:
	pass


func _exit_tree() -> void:
	tat()


func _physics_process(delta: float) -> void:
	if tan_roi:
		return
	t += delta
	con -= delta
	if not is_instance_valid(nguoi) or nguoi.bo_hinh != bo_dau or nguoi.mau <= 0.0 or con <= 0.0 or not is_instance_valid(ve):
		tat()
		return
	_nhip(delta)


func _nhip(_delta: float) -> void:
	pass


func _process(_delta: float) -> void:
	if tan_roi or not is_instance_valid(nguoi):
		return
	dem.visible = t > 0.9
	dem.text = "%d giây" % ceili(con)
	dem.position = nguoi.get_global_transform_interpolated().origin + Vector3(0, cao_dem, 0.2)
