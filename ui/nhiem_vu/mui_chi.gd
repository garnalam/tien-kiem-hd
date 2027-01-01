extends Control
## Mũi tên nhỏ quanh chân nhân vật, chỉ tới chỗ nhiệm vụ chính cần tới. Việc ở bản đồ khác thì chỉ ra cổng phải đi, hoặc người chở xe.
## Màu xanh ngọc, để khác mũi tên vàng đứng ở cổng (canh/cong_canh.gd). Tới sát nơi thì tắt. Gắn vào HUD bởi viec_nv.gd nên lúc nói chuyện, chuyển cảnh cũng tắt theo.

const NV := preload("res://ui/nhiem_vu/nhiem_vu.gd")
const DX := preload("res://ui/hoi_thoai/di_xe.gd")
const DUONG := preload("res://ui/nhiem_vu/duong_di.gd")
const BAN_KINH := 1.75           # m, mũi tên cách nhân vật
const GAN := {"nguoi": 3.4, "cong": 7.0, "vung": 4.5, "quai": 3.6}      # gần hơn chừng này thì tắt
const TAM_QUAI := 16.0           # quái phải hạ ở trong tầm này thì chỉ thẳng vào con gần nhất
const SO_HUONG := 32
const HINH: Array[Vector2] = [Vector2(0, -8.2), Vector2(7.4, 1.6), Vector2(2.8, 1.0), Vector2(2.8, 6.6), Vector2(-2.8, 6.6), Vector2(-2.8, 1.0), Vector2(-7.4, 1.6)]
const CO := 23
static var anh: Array[Texture2D] = []

var may: Node3D                  # viec_nv.gd
var nguoi: CharacterBody3D
var toi: Variant = null          # chỗ đang chỉ, null = không chỉ
var kieu := "nguoi"
var hien := 0.0
var goc := 0.0
var gio := 0.0
var cho_xem := 0.0


func _ready() -> void:
	set_anchors_and_offsets_preset(PRESET_FULL_RECT)
	mouse_filter = MOUSE_FILTER_IGNORE
	show_behind_parent = true        # các bảng của HUD nằm trên mũi tên
	if anh.is_empty():
		for i in SO_HUONG:
			anh.append(_ve_huong(TAU * i / SO_HUONG))


## Vẽ sẵn từng hướng theo điểm ảnh, để xoay chéo vẫn ra nét vuông như đồ khác trong game.
static func _ve_huong(g: float) -> Texture2D:
	var a := Image.create(CO, CO, false, Image.FORMAT_RGBA8)
	var h := PackedVector2Array()
	for p: Vector2 in HINH:
		h.append(p.rotated(g))
	var tam := Vector2.ONE * (CO - 1) * 0.5
	for y in CO:
		for x in CO:
			var p := Vector2(x, y) - tam
			if Geometry2D.is_point_in_polygon(p, h):
				var ria := not Geometry2D.is_point_in_polygon(p + Vector2(0, 1.2), h)
				var sang := not Geometry2D.is_point_in_polygon(p - Vector2(0, 1.2), h)
				a.set_pixel(x, y, Color8(24, 150, 140) if ria else Color8(226, 255, 244) if sang else Color8(84, 228, 196))
	var ruot := a.duplicate() as Image
	for y in CO:
		for x in CO:
			if ruot.get_pixel(x, y).a > 0.0:
				continue
			for d: Vector2i in [Vector2i.LEFT, Vector2i.RIGHT, Vector2i.UP, Vector2i.DOWN]:
				var o := Vector2i(x, y) + d
				if o.x >= 0 and o.y >= 0 and o.x < CO and o.y < CO and ruot.get_pixelv(o).a > 0.0:
					a.set_pixel(x, y, Color8(14, 44, 62))
	return ImageTexture.create_from_image(a)


## Tìm chỗ phải tới ngay trong bản đồ này: đặt `toi` và `kieu`.
func xem_lai() -> void:
	toi = null
	var d := NV.dich()
	if d.is_empty():
		return
	if d[0] != may.canh:
		_duong_sang(str(d[0]))
		return
	toi = d[1]
	var v := NV.viec()
	kieu = "vung" if not v.is_empty() and v.loai in ["ha", "nghe", "kich"] else "nguoi"
	if not v.is_empty() and v.loai == "ha":
		var xa := TAM_QUAI
		for q in get_tree().get_nodes_in_group("quai"):
			if q.loai in v.quai and q.con_song():
				var l: float = q.global_position.distance_to(nguoi.global_position)
				if l < xa:
					xa = l
					toi = q.global_position
					kieu = "quai"


## Việc ở bản đồ `canh`: cùng thứ tự với dòng chữ trên bảng nhiệm vụ (NV.dong_hud): đi xe, nhờ người dẫn, rồi mới đi bộ qua cổng.
func _duong_sang(canh: String) -> void:
	var ke := canh
	kieu = "nguoi"
	if DX.huong_dan(may.canh, DX.vung_cua(canh)) != "":
		if DX.BEN.has(may.canh):
			toi = may.cho_cua(DX.BEN[may.canh].keys()[0])
			return
		ke = DX.NOI[DX.vung_cua(may.canh)][1]
	elif not NV.dua().is_empty():
		toi = may.cho_cua(str(NV.TUYEN[NV.bo()].NGUOI.find_key(NV.dua())))
		return
	var sang := DUONG.ke(may.canh.get_file().get_basename(), ke.get_file().get_basename())
	var cong := get_tree().current_scene.get_node_or_null("Cong") if get_tree().current_scene else null
	if sang == "" or cong == null:
		return
	kieu = "cong"
	for c in cong.get_children():
		if "toi" in c and c.khoa == "" and c.toi.get_file().get_basename() == sang:
			toi = c.global_position
			return


func _process(delta: float) -> void:
	gio += delta
	cho_xem -= delta
	if cho_xem <= 0.0:
		cho_xem = 0.1
		xem_lai()
	var bat := false
	if toi != null and not may.dang_noi() and not may.dang_do and not get_tree().paused and nguoi.mau > 0.0:
		var d: Vector3 = toi - nguoi.global_position
		d.y = 0.0
		bat = d.length() > GAN[kieu] + (0.0 if hien > 0.0 else 0.5)
		if d.length() > 0.1:
			var g := atan2(d.x, -d.z)
			goc = g if hien <= 0.0 else lerp_angle(goc, g, 1.0 - exp(-14.0 * delta))
	hien = move_toward(hien, 1.0 if bat else 0.0, delta * 5.0)
	visible = hien > 0.0
	queue_redraw()


func _draw() -> void:
	var mq := get_viewport().get_camera_3d()
	if mq == null or hien <= 0.0:
		return
	var h := Vector3(sin(goc), 0, -cos(goc))
	var giua: Vector3 = nguoi.get_global_transform_interpolated().origin + Vector3(0, 0.9, 0)
	var o := mq.unproject_position(giua)
	var ra := mq.unproject_position(giua + h) - o
	if ra.length() < 1.0:
		return
	var m1 := (mq.unproject_position(giua + mq.global_basis.x) - o).length()      # một mét trên màn hình
	var xa: float = m1 * (BAN_KINH + (0.7 if nguoi.cuoi else 0.0) + 0.12 * sin(gio * 5.0))
	xa += m1 * 1.25 * maxf(-ra.normalized().y, 0.0)      # chỉ lên trên thì ra khỏi đầu và mũ
	var p := o + ra.normalized() * xa
	var t := anh[posmod(roundi(ra.angle_to(Vector2.UP) * -SO_HUONG / TAU), SO_HUONG)]
	draw_texture_rect(t, Rect2((p - Vector2.ONE * CO).round(), Vector2.ONE * CO * 2.0), false, Color(1, 1, 1, hien))
