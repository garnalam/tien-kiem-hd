extends Node3D
## Phần chung cho các việc viết riêng của bước "kich" (viec_nv.gd tạo ra): đọc phím, đứng yên, chữ trên đầu, người diễn.

const NV := preload("res://ui/nhiem_vu/nhiem_vu.gd")
const VIEC := "res://ui/nhiem_vu/viec_nv.gd"
const HL := preload("res://ui/nhiem_vu/hoang_loan.gd")
const VONG := preload("res://ui/nhiem_vu/vong_dung.gd")
const PHONG := preload("res://ui/phong_chu/ark_pixel_12.ttf")
const VANG := Color(1.0, 0.82, 0.38)
const KEM := Color(1.0, 0.93, 0.75)

var may: Node3D
var so: Dictionary
var het := false
var phim_giu := {}
var dang_khoa := false


func nv() -> CharacterBody3D:
	return may.nguoi


## Đang nói chuyện, đang được kéo ra, đang sang bản đồ khác: chưa chạy tiếp.
func ban() -> bool:
	return may.dang_noi() or may.dang_do or ChuyenCanh.dang


## Vừa bấm phím k xong (mỗi khung hình chỉ hỏi một lần cho mỗi phím).
func bam(k: Key) -> bool:
	var co := Input.is_physical_key_pressed(k)
	var truoc: bool = phim_giu.get(k, true)
	phim_giu[k] = co
	return co and not truoc


func dat(p: Vector3) -> Vector3:
	return Vector3(p.x, MatCao.cao_tai(p.x, p.z), p.z)


## Nhân vật đứng yên, phím đánh do việc này đọc.
func khoa(co: bool) -> void:
	dang_khoa = co
	if co:
		if nv().cuoi:      # việc nào giữ người đứng yên thì xuống ngựa đã
			nv().xuong_ngua()
		nv().set_meta("dang_noi", true)
		nv().van = Vector3.ZERO
		nv().cho_bam = ""
	elif nv().has_meta("dang_noi"):
		nv().remove_meta("dang_noi")


func _exit_tree() -> void:
	if dang_khoa and is_instance_valid(may) and is_instance_valid(may.nguoi):
		khoa(false)
		if may.nguoi.trang_thai == may.nguoi.KEO:
			may.nguoi._doi(may.nguoi.THUONG)


func noi(cho: Vector3, chu: String, mau := KEM, co := 1.3) -> void:
	nv().tran.hien_so(cho, chu, mau, co)


func tao_chu(co := 48) -> Label3D:
	var l := Label3D.new()
	l.font = PHONG
	l.font_size = co
	l.outline_size = 12
	l.pixel_size = 0.0125
	l.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	l.billboard = BaseMaterial3D.BILLBOARD_ENABLED
	l.no_depth_test = true
	l.modulate = KEM
	l.render_priority = 10
	l.outline_render_priority = 9
	add_child(l)
	return l


## Người do việc này điều khiển (hoang_loan.gd buoc, keu).
func nguoi_dien(anh: String, p: Vector3, huong := "xuong") -> Node3D:
	var x: Node3D = load(VIEC).tao_nguoi(anh, huong)
	x.tu_lai = true
	x.co = 0.8 if anh in ["tre_con", "tre_trai"] else 1.0
	add_child(x)
	x.remove_from_group("nguoi_cho")
	x.global_position = dat(p)
	x.reset_physics_interpolation()
	return x


## Xong việc: đợi một nhịp cho người xem kịp thấy rồi mới sang bước sau.
func xong(doi := 1.2) -> void:
	if het:
		return
	het = true
	await get_tree().create_timer(doi, false).timeout
	if is_inside_tree():
		NV.xong_kich()


func dong() -> String:
	return str(so.hud)


func cho_toi() -> Vector3:
	return so.cho
