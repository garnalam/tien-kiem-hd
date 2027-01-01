extends Node3D
## "Đà" của Thiên Cương Môn (giáo, nam nữ chung), 0..5. Cứ chạy là tích (2,5 m một nấc), chiêu 1, 2, 4 trúng quái cũng thêm một nấc.
## Chiêu 1, 2, 4 đau hơn theo đà mà không tốn; chiêu 5 dồn hết đà vào một mũi giáo (chieu_moi_giao_da.gd, bản cất kho). Đứng yên lâu thì đà rơi dần.
## Đang có chiêu 3 thì đà luôn đầy, có đếm giờ. Đổi nhân vật hay gục thì mất.

const TOI_DA := 5
const MOI_NAC := 2.5          # chạy bấy nhiêu mét được một nấc
const GIU := 4.0              # thôi chạy, thôi đánh bấy nhiêu giây thì đà bắt đầu rơi
const VANG := Color(1.0, 0.86, 0.45)

var tran: Node3D
var nguoi: CharacterBody3D
var bo_dau := ""
var muc := 0.0
var nghi := 0.0
var con := 0.0                # chiêu 3 còn bấy nhiêu giây
var dem: Label3D
var dem_tre := 0.0            # tên chiêu đang hiện trên đầu: đợi nó tan rồi mới hiện chữ
var bong := 0.0
var bo_roi := false


static func cua(n: CharacterBody3D) -> Node3D:
	var cu: Variant = n.get_meta("da_giao") if n.has_meta("da_giao") else null
	if is_instance_valid(cu) and not cu.bo_roi and cu.tran == n.tran and cu.bo_dau == n.bo_hinh:
		return cu
	var k: Node3D = load("res://chien_dau/da_giao.gd").new()
	k.nguoi = n
	k.tran = n.tran
	k.bo_dau = n.bo_hinh
	k.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	n.tran.add_child(k)
	n.set_meta("da_giao", k)
	return k


func so() -> int:
	return TOI_DA if con > 0.0 else int(muc)


func he() -> float:
	return 1.0 + 0.1 * so()


func them(n: float) -> void:
	var cu := so()
	muc = minf(muc + n, TOI_DA)
	nghi = 0.0
	if so() == TOI_DA and cu < TOI_DA:
		tran.no_vang(nguoi.position + Vector3(0, 0.5, 0.2), 0.6)


## Nhân vật đang tự chạy (nhan_vat.gd gọi mỗi nhịp).
func chay(delta: float) -> void:
	var nhanh := Vector2(nguoi.van.x, nguoi.van.z).length()
	if nhanh < 2.0:
		return
	them(nhanh * delta / MOI_NAC)
	bong -= delta
	if so() == TOI_DA and bong <= 0.0:      # đà đầy: chạy để lại bóng vàng
		bong = 0.07
		nguoi._de_bong(0.25, 0.3, VANG)


## Lấy hết đà. Đang có chiêu 3 thì vẫn được tính là đầy, và chiêu 3 còn nguyên.
func lay_het() -> int:
	var n := so()
	muc = 0.0
	return n


func _process(delta: float) -> void:
	if bo_roi:
		return
	if not is_instance_valid(nguoi) or nguoi.bo_hinh != bo_dau or nguoi.mau <= 0.0:
		bo_roi = true
		queue_free()
		return
	con = maxf(con - delta, 0.0)
	nghi += delta
	dem_tre -= delta
	if nghi > GIU:
		muc = maxf(muc - delta * 1.2, 0.0)
	if dem == null:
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
		add_child(dem)
	dem.visible = so() > 0 and dem_tre <= 0.0 and not nguoi.has_meta("dang_noi")
	dem.text = "Đà đầy  %d giây" % ceili(con) if con > 0.0 else "Đà đầy" if so() == TOI_DA else "Đà %d" % so()
	dem.modulate = Color(1.0, 0.45, 0.3) if con > 0.0 and con < 3.0 else VANG if so() == TOI_DA else Color(0.92, 0.9, 0.82)
	dem.position = nguoi.get_global_transform_interpolated().origin + Vector3(0, 3.7, 0.2)
