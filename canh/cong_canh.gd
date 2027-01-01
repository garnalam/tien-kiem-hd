extends Area3D
## Cổng sang bản đồ khác. Đặt bởi tools/noi_ban_do.py (node Cong/<ten> trong mỗi bản đồ).
## Nhân vật bước vào vùng này -> ChuyenCanh.di_toi(toi, cong_den). khoa != "" -> chỉ báo chữ, không đi.
## Mỗi cổng có một mũi tên nhỏ: vàng = đi được (kèm tên map sắp tới), xám = chưa mở.

@export_file("*.tscn") var toi := ""
@export var cong_den := ""
@export var vao := Vector3(0, 0, 2.5)    # chỗ đứng khi tới qua cổng này (lệch từ tâm cổng vào trong bản đồ)
@export var huong_vao := ""              # hướng nhìn khi tới: len/xuong/trai/phai
@export var khoa := ""                   # cổng chưa mở: dòng chữ báo

const XA_TEN := 15.0      # lại gần chừng này thì hiện tên map
const HUONG := {"len": Vector3(0, 0, -1), "xuong": Vector3(0, 0, 1), "trai": Vector3(-1, 0, 0), "phai": Vector3(1, 0, 0)}
const NGUOC := {"len": "xuong", "xuong": "len", "trai": "phai", "phai": "trai"}

var nghi := 0.3
var chan := ""            # nhiệm vụ đang giữ người chơi ở lại (ui/nhiem_vu/viec_nv.gd): dòng chữ báo, "" = đi được
var da_trong := false     # nhân vật đã ở trong vùng cổng (chỉ kích khi vừa bước vào)


var mui: Sprite3D          # mũi tên chỉ lối, bập bềnh theo hướng đi ra
var chu: Label3D           # tên map sắp tới, hoặc "Chưa mở"
var cho_mui := Vector3.ZERO
var ra := Vector3.ZERO


func _ready() -> void:
	monitoring = true
	if toi != "" or khoa != "":
		_dat_mui_ten()


## Hướng đi ra khỏi map: ngược với hướng nhìn lúc vừa vào; cổng chưa ghi hướng thì xem theo tên cổng.
func huong_ra() -> String:
	if huong_vao != "":
		return NGUOC[huong_vao]
	for k in [["Nam", "xuong"], ["Tay", "trai"], ["Dong", "phai"]]:
		if String(name).begins_with(k[0]):
			return k[1]
	return "len"


func _dat_mui_ten() -> void:
	var h := huong_ra()
	ra = HUONG[h]
	var lui := 1.7
	for c in get_parent().get_children():          # hai cổng sát nhau: mỗi mũi tên đứng ngay cổng của nó, khỏi chồng lên nhau
		if c != self and c is Node3D and c.global_position.distance_to(global_position) < 8.0:
			lui = 0.0
	var p := global_position - ra * lui
	p.y = MatCao.cao_tai(p.x, p.z)
	cho_mui = p + Vector3(0, 1.75, 0)
	mui = Sprite3D.new()
	mui.texture = load("res://canh/mui_ten_loi.png")
	mui.hframes = 4
	mui.frame = (0 if h == "len" or h == "xuong" else 1) + (2 if khoa != "" else 0)
	mui.flip_v = h == "xuong"
	mui.flip_h = h == "trai"
	mui.pixel_size = 0.0416667
	mui.scale = Vector3(1.0, 1.19, 1.0)
	mui.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	mui.no_depth_test = true          # mái nhà, rào phía trước không che mất
	mui.render_priority = 20
	mui.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	mui.layers = 1 << 19              # trùng LOP_MUI_TEN trong ui/hud/hud.gd
	mui.top_level = true
	add_child(mui)
	mui.global_position = cho_mui
	chu = Label3D.new()
	chu.text = "Chưa mở" if khoa != "" else String(load("res://ui/hud/hud.gd").TEN_BAN_DO.get(toi.get_file().get_basename(), ""))
	chu.font_size = 24
	chu.outline_size = 8
	chu.pixel_size = 0.0208333
	chu.scale = Vector3(1.0, 1.19, 1.0)
	chu.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	chu.no_depth_test = true
	chu.render_priority = 20
	chu.outline_render_priority = 19
	chu.layers = 1 << 19
	chu.top_level = true
	add_child(chu)
	chu.global_position = cho_mui - Vector3(0, 0.6, 0)
	_mo_chu(0.0)


func _mo_chu(a: float) -> void:
	chu.visible = a > 0.01
	chu.modulate = Color(0.80, 0.78, 0.84, a) if khoa != "" or chan != "" else Color(1.0, 0.90, 0.62, a)
	chu.outline_modulate = Color(0.12, 0.05, 0.05, a)


func _process(_delta: float) -> void:
	if mui == null:
		return
	var nhip := 0.5 + 0.5 * sin(Time.get_ticks_msec() * 0.0042)
	mui.frame = mui.frame % 2 + (2 if khoa != "" or chan != "" else 0)
	mui.global_position = cho_mui + (Vector3(0, -ra.z, 0) if ra.z != 0.0 else ra) * 0.22 * nhip
	var nv: Node3D = get_tree().current_scene.get_node_or_null("NhanVat") if get_tree().current_scene else null
	if nv:
		var xa := Vector2(nv.global_position.x - cho_mui.x, nv.global_position.z - cho_mui.z).length()
		_mo_chu(clampf((XA_TEN - xa) / 3.0, 0.0, 1.0))


func _physics_process(delta: float) -> void:
	if nghi > 0.0:
		nghi -= delta
		return
	var trong := false
	for b in get_overlapping_bodies():
		if b.name == "NhanVat":
			trong = true
	if trong and not da_trong and not ChuyenCanh.dang:
		if khoa != "":
			ChuyenCanh.bao(khoa)
		elif chan != "":
			ChuyenCanh.bao(chan, 3.0)
		else:
			ChuyenCanh.di_toi(toi, cong_den)
	da_trong = trong
