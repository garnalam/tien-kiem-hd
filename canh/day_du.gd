extends Node3D
## Dây đu qua suối: đứng gần một đầu, bấm E là nắm dây đu sang bờ bên kia. Không bắt buộc, lội suối vẫn được.
## Gốc nút ở giữa suối, sát đất. Vào nhóm "nguoi_cho" như khánh đá để hộp thoại hiện biển "E".

## Chỗ buộc dây cao bao nhiêu, dây dài bao nhiêu, mỗi bờ cách giữa suối bao xa.
@export var cao_goc := 13.0
@export var dai := 10.2
@export var nua := 5.0
@export var luoi: Mesh
@export var chat: Material
@export var xa_them := 1.0
const GIAY := 1.25
const TAY := 1.9                 # tay nắm cao hơn bàn chân chừng này

var duong: PackedVector3Array = []
var chu_bien := "E  Đu dây"
var cao_bien := 3.4
var day := MeshInstance3D.new()
var ben := -1.0                  # dây đang ở bờ nào: -1 tây, 1 đông
var goc := 0.0
var toc_goc := 0.0
var nguoi: CharacterBody3D
var t := 0.0
var y0 := 0.0


func _ready() -> void:
	physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	add_to_group("nguoi_cho")
	day.mesh = luoi
	day.material_override = chat
	day.position.y = cao_goc
	add_child(day)


func _lon() -> float:
	return asin(nua / dai)


func _process(delta: float) -> void:
	if nguoi:
		return
	# Không ai nắm: dây lắc tắt dần quanh phương thẳng đứng, thêm chút gió
	toc_goc += (-goc * 9.8 / dai - toc_goc * 0.55) * delta
	goc += toc_goc * delta
	day.rotation.z = goc + sin(Time.get_ticks_msec() * 0.0011) * 0.018
	# Biển "E" hiện ở bờ người chơi đang đứng gần hơn
	var nv := get_tree().get_first_node_in_group("nhan_vat") as Node3D
	if nv == null:
		nv = get_parent().get_node_or_null("NhanVat")
	if nv:
		ben = -1.0 if nv.global_position.x < get_meta("x0", global_position.x) else 1.0
		if not has_meta("x0"):
			set_meta("x0", global_position.x)
		position.x = get_meta("x0") + ben * nua
		day.position.x = -ben * nua


func bam_e(nv: Node3D) -> void:
	if nguoi or nv == null or nv.get("du_day") == null and not ("du_day" in nv):
		return
	if nv.cuoi:
		nv.xuong_ngua()
	nguoi = nv
	remove_from_group("nguoi_cho")        # đang bay thì khỏi hiện biển "E"
	t = 0.0
	y0 = nv.position.y
	nv.du_day = self
	nv.set_meta("dang_noi", true)


## nhan_vat.gd gọi mỗi nhịp khi đang nắm dây.
func du(nv: CharacterBody3D, delta: float) -> void:
	t += delta
	var x0: float = get_meta("x0", global_position.x)
	var lon := _lon()
	var u := clampf((t - 0.22) / GIAY, 0.0, 1.0)
	goc = lon * ben * cos(u * PI)            # rời bờ, xuống đáy cung, lên bờ kia
	var tay := Vector3(x0 + sin(goc) * dai, cao_goc - cos(goc) * dai, position.z)
	var cho := tay - Vector3(0, TAY, 0)
	if t < 0.22:                             # với tay bắt dây
		cho = nv.position.lerp(cho, t / 0.22)
	day.rotation.z = goc
	nv.velocity = Vector3.ZERO
	nv.position = cho
	nv.bat_tu = maxf(nv.bat_tu, 0.3)
	nv.dang_du(-ben)
	if u >= 1.0:
		var dat := MatCao.cao_tai(cho.x, cho.z)
		var roi := t - 0.22 - GIAY
		nv.position = Vector3(cho.x - ben * roi * 2.4, maxf(dat, cho.y - roi * roi * 16.0), cho.z)
		if nv.position.y <= dat + 0.01:
			nv.du_day = null
			nv.van = Vector3(-ben * 3.0, 0, 0)
			nv.remove_meta("dang_noi")
			nv.tran.bui(nv.position)
			toc_goc = 0.0
			nguoi = null
			add_to_group("nguoi_cho")
