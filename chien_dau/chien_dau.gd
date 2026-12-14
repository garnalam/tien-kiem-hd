extends Node3D
## Trận đánh: thả quái, rung máy quay, số sát thương, chiêu kiếm, thanh máu, kỹ năng 1..5.

@export var nguoi: CharacterBody3D
@export var may_quay: Camera3D
## Giây chờ trước khi con quái khác mọc lại.
@export var hoi_sinh := 8.0

const QUAI := preload("res://chien_dau/quai.gd")
const DUNG_HINH := preload("res://chien_dau/dung_hinh.gd")
const BANG := preload("res://chien_dau/bang_mau.gd")
const BANG_KN := preload("res://ky_nang/bang_ky_nang.gd")
const KN := preload("res://ky_nang/du_lieu.gd")
const THA := [["ma", Vector3(-9, 0, -1.5)], ["khi", Vector3(9, 0, -1)], ["khi", Vector3(11, 0, 0.5)], ["coc", Vector3(7, 0, 7)], ["ma", Vector3(-13, 0, 3)]]

const GIO_ROI := 0.36  # từ lúc gọi tới lúc kiếm lớn chạm đất

const GIO_CHAM := 0.85  # né hoàn hảo làm quái chậm bao lâu

var cham := 0.0
var cham_kn := 0.0    # khoảng lặng của chiêu: quái chậm lại nhưng màn không tối, không nhạt màu
var do_cham := 0.0     # 0..1, để màu và máy quay vào ra êm
var mau_canh := 1.1    # độ tươi màu gốc của cảnh
var fov_goc := 22.0
var moi_truong: Environment
var man: ColorRect
static var hat_khi: QuadMesh
var luc_rung := 0.0
var t_rung := 0.0
var luc_rh := 0.0                # rung theo hướng chém (máy quay giật theo lưỡi đao rồi bật về)
var huong_rh := Vector2.ZERO


func _ready() -> void:
	nguoi.tran = self
	var lop := CanvasLayer.new()
	add_child(lop)
	man = ColorRect.new()
	man.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	man.mouse_filter = Control.MOUSE_FILTER_IGNORE
	man.visible = false
	man.material = ShaderMaterial.new()
	man.material.shader = preload("res://chien_dau/man_cham.gdshader")
	lop.add_child(man)
	for n in get_parent().get_children():
		if n is WorldEnvironment:
			moi_truong = n.environment
	mau_canh = moi_truong.adjustment_saturation
	fov_goc = may_quay.fov
	var bang := BANG.new()
	bang.nguoi = nguoi
	lop.add_child(bang)
	var bang_kn := BANG_KN.new()
	bang_kn.nguoi = nguoi
	lop.add_child(bang_kn)
	await get_tree().physics_frame
	await get_tree().physics_frame
	for q in THA:
		_tha(q[0], q[1])


func _tha(loai: String, cho: Vector3) -> void:
	var q := QUAI.new()
	q.loai = loai
	q.tran = self
	q.nguoi = nguoi
	q.position = _cho_trong(cho)
	add_child(q)


## Tìm chỗ không vướng nhà cửa cây cối.
func _cho_trong(p: Vector3) -> Vector3:
	var tv := PhysicsShapeQueryParameters3D.new()
	var h := SphereShape3D.new()
	h.radius = 0.7
	tv.shape = h
	tv.collision_mask = 5
	for i in 40:
		var goc := i * 2.4
		var cho := p + Vector3(cos(goc), 0, sin(goc)) * 0.15 * i
		tv.transform.origin = cho + Vector3(0, 0.9, 0)
		if get_world_3d().direct_space_state.intersect_shape(tv, 1).is_empty():
			return cho
	return p


func quai_chet(q: Node3D) -> void:
	var loai: String = q.loai
	var cho: Vector3 = q.nha
	nguoi.them_kinh_nghiem(KN.KINH_NGHIEM.get(loai, 20))
	no(q.position + Vector3(0, 1, -0.2), 1.3)
	rung(0.2)
	await get_tree().create_timer(hoi_sinh).timeout
	await get_tree().physics_frame
	_tha(loai, cho)


func _process(delta: float) -> void:
	# Rung tắt dần theo sóng, không giật ngẫu nhiên từng khung
	t_rung += delta
	luc_rung *= exp(-9.0 * delta)
	_ve_cham(delta)
	luc_rh *= exp(-11.0 * delta)
	var giat := luc_rh * cos(minf(t_rung - t_rh, 1.0) * 38.0)
	may_quay.h_offset = sin(t_rung * 61.0) * luc_rung * 0.6 + huong_rh.x * giat
	may_quay.v_offset = sin(t_rung * 53.0 + 1.0) * luc_rung + huong_rh.y * giat


func lam_cham() -> void:
	cham = GIO_CHAM


func het_cham() -> void:
	cham = 0.0


## Quái đang sống nhanh bằng mấy phần bình thường.
func nhip_quai() -> float:
	return 0.15 if cham > 0.0 or cham_kn > 0.0 else 1.0


func _ve_cham(delta: float) -> void:
	cham = maxf(cham - delta, 0.0)
	cham_kn = maxf(cham_kn - delta, 0.0)
	var muc := 1.0 if cham > 0.0 else 0.0
	if do_cham == muc:
		return
	do_cham = move_toward(do_cham, muc, delta * (12.0 if muc > 0.0 else 5.0))
	moi_truong.adjustment_saturation = lerpf(mau_canh, 0.55, do_cham)
	may_quay.fov = lerpf(fov_goc, fov_goc * 0.93, smoothstep(0.0, 1.0, do_cham))
	man.visible = do_cham > 0.0
	man.material.set_shader_parameter("luc", do_cham)


func rung(luc: float) -> void:
	luc_rung = maxf(luc_rung, luc)


var t_rh := 0.0


## Rung theo hướng nhát chém: máy quay bị giật theo chiều lưỡi đao rồi bật về (huong: x phải, y lên).
func rung_huong(luc: float, huong: Vector2) -> void:
	if luc < luc_rh:
		return
	luc_rh = luc
	huong_rh = huong.normalized()
	t_rh = t_rung


## Vệt đao lửa đậm theo đường lưỡi đao (chien_dau/vet_dao_lua.png, 6 khung): cung trước mặt người chém.
## k: xoay (độ, nghiêng cung), dep (ép dẹt theo chiều đứng: chém ngang), co (cỡ), nguoc (quét từ dưới lên), vong (đủ vòng).
func vet_dao(ai: Node3D, k: Dictionary, noi: Variant = null) -> void:
	var trai: bool = ai.ngam.x < -0.05 or (absf(ai.ngam.x) <= 0.05 and ai.hinh.flip_h)
	var anh: String = k.get("anh", "vet_dao_lua")   # "vet_dao_muc": nét mực thủy mặc, lửa chỉ ở mép
	var goc: Vector3 = noi if noi != null else ai.position
	if k.get("thep", false):
		# vệt thép đặc hình lưỡi đao: nhát vung đọc rõ như chính cây đao quét qua (trước vệt mực)
		var th := DUNG_HINH.tao("vet_dao_thep", 4, 1, false)
		th.material_override.set_shader_parameter("phat", 1.0)
		th.flip_h = trai
		th.flip_v = k.get("nguoc", false)
		var ct: float = k.get("co_thep", k.get("co", 0.85) * 0.62)   # vừa đúng tầm lưỡi đao
		th.scale = Vector3(0.88 * ct, 1.05 * ct * k.get("dep", 1.0), 1.0)
		th.rotation.z = deg_to_rad(k.get("xoay", 0.0)) * (-1.0 if trai else 1.0)
		th.position = goc + Vector3(0, 0.95 + k.get("cao_thep", 0.3), 0.16)
		th.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
		add_child(th)
		var tt := th.create_tween()
		tt.tween_property(th, "frame", 3, 0.12).from(0)
		tt.tween_callback(th.queue_free)
	var nua: Array = [false, true] if k.get("vong", false) else [false]
	for sau: bool in nua:
		var s := DUNG_HINH.tao(anh, 6, 1, false)
		s.material_override.set_shader_parameter("phat", 1.0 if anh == "vet_dao_muc" else 1.25)
		var lat: bool = trai != sau
		s.flip_h = lat
		s.flip_v = k.get("nguoc", false)
		var co: float = k.get("co", 0.85)
		s.scale = Vector3(0.88 * co, 1.05 * co * k.get("dep", 1.0), 1.0)
		s.rotation.z = deg_to_rad(k.get("xoay", 0.0)) * (-1.0 if lat else 1.0)
		s.position = goc + Vector3(0, 0.95 + k.get("cao", 0.0), 0.12 if not sau else -0.12)
		s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
		add_child(s)
		var tw := s.create_tween()
		tw.tween_property(s, "frame", 5, k.get("giay", 0.2)).from(0)
		tw.tween_callback(s.queue_free)
	# Lốc lửa: thêm mấy tầng vòng lửa chồng lên nhau, to dần lên trên như cột lốc xoáy, kèm than hồng tung quanh chân
	var tang: int = k.get("loc", 0)
	for i in tang:
		for sau: bool in [false, true]:
			var r := DUNG_HINH.tao("vet_dao_lua", 6, 1, false)
			r.material_override.set_shader_parameter("phat", 1.2)
			r.flip_h = (i % 2 == 0) != sau
			r.flip_v = i % 2 == 1
			var cr: float = k.get("co", 1.0) * (0.75 + 0.22 * i)
			r.scale = Vector3(0.88 * cr, 1.05 * cr * 0.32, 1.0)
			r.position = ai.position + Vector3(0, 0.55 + 0.55 * i, -0.12 if sau else 0.12)
			r.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
			add_child(r)
			var tr := r.create_tween()
			tr.tween_interval(0.03 * i)
			tr.tween_property(r, "frame", 5, 0.18).from(0)
			tr.tween_callback(r.queue_free)
	for i in k.get("than", 0):
		var g := randf() * TAU
		var e := DUNG_HINH.tao("tieu4_dat", 16, 1, false)
		e.material_override.set_shader_parameter("phat", 1.15)
		e.scale *= randf_range(0.35, 0.6)
		e.frame = randi() % 16
		var p0: Vector3 = ai.position + Vector3(cos(g) * 1.1, 0.3, sin(g) * 0.7)
		e.position = p0
		e.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
		add_child(e)
		var te := e.create_tween().set_parallel()
		te.tween_property(e, "position", p0 + Vector3(cos(g + 1.2) * 0.9, randf_range(0.8, 1.6), sin(g + 1.2) * 0.6), 0.35)
		te.tween_method(DUNG_HINH.chinh.bind(e.material_override, "tan"), 0.0, 1.0, 0.35)
		te.chain().tween_callback(e.queue_free)


func hien_so(cho: Vector3, chu: String, mau: Color, co: float) -> void:
	var l := Label3D.new()
	l.text = chu
	l.modulate = mau
	l.font_size = 64
	l.outline_size = 18
	l.pixel_size = 0.0085 * co
	l.billboard = BaseMaterial3D.BILLBOARD_ENABLED
	l.no_depth_test = true
	l.render_priority = 10
	l.outline_render_priority = 9
	l.position = cho + Vector3(randf_range(-0.3, 0.3), 2.4, 0.2)
	l.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	add_child(l)
	var tw := l.create_tween()
	tw.tween_property(l, "position:y", l.position.y + 0.9, 0.5).set_ease(Tween.EASE_OUT).set_trans(Tween.TRANS_CUBIC)
	tw.tween_property(l, "modulate:a", 0.0, 0.2)
	tw.parallel().tween_property(l, "outline_modulate:a", 0.0, 0.2)
	tw.tween_callback(l.queue_free)


## Chớp nổ chỗ trúng đòn.
func no(cho: Vector3, co: float, mau := Color(0.6, 0.88, 1.0), nhuom := 0.7) -> void:
	var s := DUNG_HINH.tao("no", 8, 1, false)
	s.material_override.set_shader_parameter("phat", 1.1)
	s.material_override.set_shader_parameter("bong", nhuom)  # ngả xanh trắng cho hợp kiếm khí (chiêu lửa nhuộm hẳn màu lửa)
	s.material_override.set_shader_parameter("bong_mau", mau)
	s.scale *= co
	# Tâm chớp nằm cao hơn chân ô 24 px, tức thấp hơn giữa ô 4 px
	s.position = cho + Vector3(0, 4 * 0.04375 * co, 0)
	s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	add_child(s)
	var tw := s.create_tween()
	tw.tween_property(s, "frame", 7, 0.22).from(0)
	tw.tween_method(DUNG_HINH.chinh.bind(s.material_override, "tan"), 0.0, 1.0, 0.1)
	tw.tween_callback(s.queue_free)


## Vòng sóng và đá văng khi nhảy bổ xuống đất.
func song_dat(cho: Vector3, co := 1.0) -> void:
	var s := DUNG_HINH.tao("song", 6, 1, false)
	s.material_override.set_shader_parameter("phat", 0.95)
	# Ô cao 96, tâm vòng ở hàng 64 nằm sát đất
	s.scale *= co
	s.position = cho + Vector3(0, 0.05 + 16 * 0.04375 * co, 0.1)
	s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	add_child(s)
	var tw := s.create_tween()
	tw.tween_property(s, "frame", 5, 0.3).from(0)
	tw.tween_callback(s.queue_free)


## Một tấm hình pixel nằm gần ngang, xoay theo hướng bay trên mặt đất.
func mat_phang(ten: String, cha: Node3D, huong: Vector3, co: Vector2, ngua := 0.4) -> MeshInstance3D:
	var m := MeshInstance3D.new()
	var tam := PlaneMesh.new()
	tam.size = co
	m.mesh = tam
	var vl := ShaderMaterial.new()
	vl.shader = DUNG_HINH.SHADER
	vl.set_shader_parameter("anh", load("res://chien_dau/%s.png" % ten))
	vl.set_shader_parameter("phat", 1.15)
	m.material_override = vl
	m.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	if cha == self:
		m.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	# Hơi ngửa về phía máy quay cho dễ thấy
	m.basis = Basis(Vector3.RIGHT, ngua) * Basis(Vector3.UP, atan2(-huong.z, huong.x))
	cha.add_child(m)
	return m


func ban_kiem_khi(cho: Vector3, huong: Vector3, muc: int, sat: float, anh := "kiem_khi") -> Node3D:
	var k := preload("res://chien_dau/kiem_khi_bay.gd").new()
	k.anh = anh
	k.tran = self
	k.nguoi = nguoi
	k.huong = huong
	k.muc = muc
	k.sat = sat
	k.tam_xa = 8.0 if muc == 1 else 13.0
	k.ban_kinh = 1.3 if muc == 1 else 1.9
	k.position = cho + Vector3(0, 1.0, 0)
	add_child(k)
	k.reset_physics_interpolation()
	rung(0.15 * muc)
	return k


## Mũi tên lục mộc của cung thủ (hay phi tiêu lửa). kieu: xuyen, hat, nga, to (mũi tên tụ lực),
## anh / anh_to (hình bay thường / tụ lực), mau (ánh đèn theo nó).
func ban_ten(cho: Vector3, huong: Vector3, sat: float, kieu := {}) -> void:
	var k := preload("res://chien_dau/mui_ten_bay.gd").new()
	k.anh = kieu.get("anh", k.anh)
	k.mau = kieu.get("mau", k.mau)
	k.tran = self
	k.nguoi = nguoi
	k.huong = huong
	k.sat = sat
	k.xuyen = kieu.get("xuyen", false)
	k.hat = kieu.get("hat", false)
	k.nga = kieu.get("nga", false)
	k.hieu_ung = kieu.get("hieu_ung", {})
	k.bac = kieu.get("bac", 1)
	if kieu.get("to", false):
		k.anh = kieu.get("anh_to", "ten_khi")
		k.co = Vector2(3.6, 1.5)
		k.toc = 30.0
		k.tam_xa = 13.0
		k.ban_kinh = 1.2
		k.day = 13.0
	k.tam_xa = kieu.get("tam_xa", k.tam_xa)
	k.co = kieu.get("co", k.co)
	k.khung = kieu.get("khung", 0)
	k.vfx_no = kieu.get("vfx_no", {})
	k.co_no = kieu.get("co_no", 1.0)
	k.position = cho + Vector3(0, 1.0, 0)
	add_child(k)
	k.reset_physics_interpolation()


## Đốm sáng bay tụ vào người lúc gồng.
func hut_khi(cho: Vector3) -> void:
	if hat_khi == null:
		hat_khi = QuadMesh.new()
		hat_khi.size = Vector2(0.17, 0.17)
		var vl := StandardMaterial3D.new()
		vl.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
		vl.albedo_color = Color(0.6, 0.95, 1.0)
		hat_khi.material = vl
	var m := MeshInstance3D.new()
	m.mesh = hat_khi
	m.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	m.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	var goc := randf() * TAU
	m.position = cho + Vector3(cos(goc) * 1.5, sin(goc) * 1.2, 0.5)
	add_child(m)
	var tw := m.create_tween().set_parallel()
	tw.tween_property(m, "position", cho, 0.3).set_ease(Tween.EASE_IN).set_trans(Tween.TRANS_QUAD)
	tw.tween_property(m, "scale", Vector3.ONE * 0.4, 0.3)
	tw.chain().tween_callback(m.queue_free)


## Chút bụi dưới chân lúc bật đi.
func bui(cho: Vector3) -> void:
	var s := DUNG_HINH.tao("song", 6, 1, false)
	s.material_override.set_shader_parameter("bong", 0.75)
	s.material_override.set_shader_parameter("bong_mau", Color(0.85, 0.8, 0.7))
	s.scale *= 0.55
	s.position = cho + Vector3(0, 0.05 + 16 * 0.04375 * 0.55, 0.05)
	s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	add_child(s)
	var tw := s.create_tween()
	tw.tween_property(s, "frame", 5, 0.28).from(1)
	tw.tween_callback(s.queue_free)


## Màu theo hệ của đòn: ánh đèn, vụn nổ, vòng bát quái. loai: kiem, ten, moc, thuy, hoa, tieu, tho.
func mau_den(loai: String) -> Color:
	if loai in ["ten", "moc"]: return Color(0.5, 1.0, 0.4)
	if loai in ["hoa", "tieu"]: return Color(1.0, 0.55, 0.25)
	if loai == "tho": return Color(1.0, 0.75, 0.35)
	if loai == "kim_kiem": return Color(1.0, 0.85, 0.45)
	return Color(0.4, 0.75, 1.0)


func mau_no(loai: String) -> Color:
	if loai in ["ten", "moc"]: return Color(0.6, 1.0, 0.5)
	if loai in ["hoa", "tieu"]: return Color(1.0, 0.72, 0.42)
	if loai == "tho": return Color(0.95, 0.78, 0.45)
	if loai == "kim_kiem": return Color(1.0, 0.92, 0.6)
	return Color(0.6, 0.88, 1.0)


func mau_vong(loai: String) -> Color:
	if loai in ["ten", "moc"]: return Color(0.55, 1.0, 0.45)
	if loai in ["hoa", "tieu"]: return Color(1.0, 0.62, 0.35)
	if loai == "tho": return Color(1.0, 0.8, 0.4)
	return Color.WHITE


## Vòng bát quái phát sáng trên mặt đất, vừa xoay vừa mở ra.
func vong_phep(cho: Vector3, rong: float, giay: float, mau := Color.WHITE) -> void:
	var m := MeshInstance3D.new()
	var tam := PlaneMesh.new()
	tam.size = Vector2(rong, rong)
	var vl := StandardMaterial3D.new()
	vl.albedo_texture = preload("res://chien_dau/vong_phep.png")
	vl.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	vl.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	vl.blend_mode = BaseMaterial3D.BLEND_MODE_ADD
	vl.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	tam.material = vl
	m.mesh = tam
	m.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	m.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	m.position = cho + Vector3(0, 0.04, 0)
	add_child(m)
	vl.albedo_color = Color(mau, 0.0)
	m.scale = Vector3.ONE * 0.3
	var tw := m.create_tween().set_parallel()
	tw.tween_property(m, "scale", Vector3.ONE, 0.3).set_ease(Tween.EASE_OUT).set_trans(Tween.TRANS_BACK)
	tw.tween_property(m, "rotation:y", 2.6, giay).set_ease(Tween.EASE_OUT).set_trans(Tween.TRANS_QUAD)
	tw.tween_property(vl, "albedo_color:a", 0.9, 0.15)
	tw.tween_property(vl, "albedo_color:a", 0.0, 0.25).set_delay(giay - 0.25)
	tw.chain().tween_callback(m.queue_free)


## Chiêu: vật lớn từ trời cắm xuống, vật nhỏ quanh nó.
## loai: "kiem" kiếm xanh lam, "ten" mưa tên lục mộc, "moc" cọc mộc và mộc linh kiếm, "thuy" giọt nước lớn,
## "hoa" cầu lửa, "tieu" mưa phi tiêu lửa, "tho" cọc đá.
## Kỹ năng truyền thêm hieu_ung, bac (hiệu ứng xấu gây lên con trúng) và ban_kinh vùng nổ.
func tha_kiem(cho: Vector3, sat_thuong: float, loai := "kiem", hieu_ung := {}, bac := 1, ban_kinh := 2.7, vong := true) -> void:
	cho.y = 0.0
	var mau := mau_no(loai)
	var mua := loai in ["ten", "tieu"]   # mưa nhiều mũi nhỏ
	var so := 9 if mua else 4
	for i in so:
		var g := TAU * i / so + 0.6
		var r := (1.2 + 0.7 * float(i % 2)) if mua else 1.0
		_roi(loai + "_nho", cho + Vector3(cos(g) * 1.7 * r, 0, sin(g) * 1.2 * r), 1.3, 0.1 + i * (0.025 if mua else 0.05), 0.7)
	_roi(loai + "_lon", cho, 1.0, GIO_ROI - 0.2, 0.55)
	if vong:   # chiêu vũ khí (mưa phi tiêu của Phần Tâm) thì không vẽ vòng bát quái
		vong_phep(cho, 5.6, 1.1, mau_vong(loai))
	await get_tree().create_timer(GIO_ROI, true, true).timeout
	rung(0.45)
	song_dat(cho, 1.7)
	no(cho + Vector3(0, 0.7, -0.3), 1.6, mau)
	var den := OmniLight3D.new()
	den.light_color = mau_den(loai)
	den.light_energy = 6.0
	den.omni_range = 6.0
	den.position = cho + Vector3(0, 1.5, 0.8)
	add_child(den)
	var tw := den.create_tween()
	tw.tween_property(den, "light_energy", 0.0, 0.5)
	tw.tween_callback(den.queue_free)
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		var v := q.position - cho
		v.y = 0.0
		if v.length() < ban_kinh:
			var huong: Vector3 = v.normalized() if v.length() > 0.2 else nguoi.nhin()
			if q.trung_don(sat_thuong * randf_range(0.9, 1.15), huong * 11.0, true) and not hieu_ung.is_empty():
				gay_hieu_ung(q, hieu_ung, bac)


func _roi(ten: String, cho: Vector3, co: float, cham: float, o_lai: float) -> void:
	var s := DUNG_HINH.tao(ten, 1, 1, false)
	s.material_override.set_shader_parameter("phat", 1.1)
	s.scale *= co
	var y := s.texture.get_height() * 0.5 * 0.04375 * co - 0.25
	s.position = cho + Vector3(0, y + 11.0, 0)
	s.visible = false
	s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	add_child(s)
	var tw := s.create_tween()
	tw.tween_interval(cham)
	tw.tween_callback(func(): s.visible = true)
	# Rơi thì kéo dài ra, chạm đất nảy lại đúng cỡ
	var co_goc := s.scale
	s.scale.y *= 1.5
	tw.tween_property(s, "position:y", y, 0.2).set_ease(Tween.EASE_IN).set_trans(Tween.TRANS_CUBIC)
	tw.tween_property(s, "scale", co_goc, 0.18).set_ease(Tween.EASE_OUT).set_trans(Tween.TRANS_BACK)
	tw.tween_interval(o_lai)
	tw.tween_method(DUNG_HINH.chinh.bind(s.material_override, "tan"), 0.0, 1.0, 0.3)
	tw.tween_callback(s.queue_free)


## Chiêu K của Thủy trượng: thả rồng nước bay từ đầu gậy theo hướng đánh (chien_dau/thuy_long_bay.gd).
## mat: hướng mặt nhân vật (trai, xuong, len), lat: đang quay sang phải.
func tha_thuy_long(cho: Vector3, huong: Vector3, mat: String, lat: bool, sat: float) -> void:
	var r := preload("res://chien_dau/thuy_long_bay.gd").new()
	r.tran = self
	r.nguoi = nguoi
	r.huong = Vector3(huong.x, 0, huong.z).normalized()
	r.mat = mat
	r.lat = lat
	r.sat = sat
	# đầu rồng vọt ra ngay trước đầu trượng, thân nước nối từ trượng tới cổ rồng
	r.goc = Vector3(cho.x, 0, cho.z)
	r.position = r.goc + r.huong * 2.0
	add_child(r)
	r.reset_physics_interpolation()
	rung(0.3)


## Cột nước phun lên ở cuối đường rồng bay: hất văng mọi con quái quanh đó (kể cả con rồng đã quét).
func cot_nuoc(cho: Vector3, sat_thuong: float, _da_trung := {}) -> void:
	cho.y = 0.0
	var s := DUNG_HINH.tao("thuy_cot", 30, 1, false)
	s.material_override.set_shader_parameter("phat", 0.6)
	# Ô 150x187 (tools/ve_thuy_long.py), mặt đất ở hàng 161: tâm ô cao hơn đất 67.5 px
	s.position = cho + Vector3(0, 67.5 * 0.04375, 0)
	s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	add_child(s)
	var tw := s.create_tween()
	tw.tween_property(s, "frame", 29, 30.0 / 20.0).from(0)
	tw.tween_callback(s.queue_free)
	var den := OmniLight3D.new()
	den.light_color = Color(0.45, 0.82, 1.0)
	den.light_energy = 6.0
	den.omni_range = 6.0
	den.position = cho + Vector3(0, 2.0, 0.8)
	add_child(den)
	var td := den.create_tween()
	td.tween_property(den, "light_energy", 0.0, 0.7)
	td.tween_callback(den.queue_free)
	rung(0.5)
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		var v := q.position - cho
		v.y = 0.0
		if v.length() < 2.6 and q.con_song():
			var huong: Vector3 = v.normalized() if v.length() > 0.2 else nguoi.nhin()
			if q.trung_don(sat_thuong * randf_range(0.9, 1.15), huong * 11.0, true):
				nguoi.them_kiem_khi(nguoi.kiem_khi_chem)


## Phi tiêu 4 cánh bay như boomerang (chien_dau/tieu4_bay.gd). kieu: các biến của nó (kieu, xa, gio_di, gio_xoay,
## gio_ve, sat, hat, nga, ban_kinh, nhan_xoay, nhan_ve). Trả về phi tiêu để người ném biết lúc nó bay về.
func nem_tieu4(cho: Vector3, huong: Vector3, kieu: Dictionary) -> Node3D:
	var k := preload("res://chien_dau/tieu4_bay.gd").new()
	for ten: String in kieu:
		k.set(ten, kieu[ten])
	k.tran = self
	k.nguoi = nguoi
	k.huong = Vector3(huong.x, 0, huong.z).normalized()
	k.position = Vector3(cho.x, 0, cho.z)
	add_child(k)
	k.reset_physics_interpolation()
	return k


## Chiêu K phái đại đao "Hỏa long trảm": đao bổ xuống, hàng cột lửa (PixelLab) phun nối nhau chạy dọc mặt đất
## như rồng lửa trườn tới, cuối đường bùng cụm ba cột lửa lớn. Quái trong dải lửa bị đốt đúng lúc cột lửa tới.
const HOA_LONG_DAI := 7.5
const HOA_LONG_BUOC := 0.75
const HOA_LONG_NHIP := 0.055

func hoa_long(cho: Vector3, huong: Vector3, sat_thuong: float) -> void:
	var h := Vector3(huong.x, 0, huong.z).normalized()
	var ngang := h.cross(Vector3.UP).normalized()
	cho.y = 0.0
	rung(0.4)
	var den := OmniLight3D.new()
	den.light_color = mau_den("hoa")
	den.light_energy = 5.0
	den.omni_range = 7.0
	den.position = cho + h * 1.0 + Vector3(0, 1.5, 0.6)
	add_child(den)
	var tw := den.create_tween()
	tw.tween_property(den, "position", cho + h * HOA_LONG_DAI + Vector3(0, 1.5, 0.6), HOA_LONG_DAI / HOA_LONG_BUOC * HOA_LONG_NHIP)
	tw.tween_property(den, "light_energy", 0.0, 0.6)
	tw.tween_callback(den.queue_free)
	var so := int(HOA_LONG_DAI / HOA_LONG_BUOC)
	for i in so:
		var doc := 0.9 + i * HOA_LONG_BUOC
		# rồng trườn: dải lửa uốn nhẹ hình sin
		var p := cho + h * doc + ngang * sin(i * 0.9) * 0.35
		get_tree().create_timer(i * HOA_LONG_NHIP, false, true).timeout.connect(_cot_lua.bind(p, 1.0 + i * 0.03, i == so - 1))
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		var v := q.position - cho
		v.y = 0.0
		var doc := v.dot(h)
		if doc < 0.3 or doc > HOA_LONG_DAI + 1.0 or (v - h * doc).length() > 1.1:
			continue
		_dot_lua(q, maxf(doc - 0.9, 0.0) / HOA_LONG_BUOC * HOA_LONG_NHIP + 0.05, sat_thuong, h)


func _cot_lua(p: Vector3, co: float, cuoi: bool) -> void:
	var s := hieu_ung_dat("hoa_dai_dao_k_cot", 4, 4, 16, 72, 112, Vector2(36, 100), p, 20.0, randf() < 0.5, 1.25)
	s.scale *= co
	if cuoi:
		rung(0.45)
		no(p + Vector3(0, 1.0, 0.2), 1.3, mau_no("hoa"))
		for d: Vector3 in [Vector3(0.5, 0, -0.3), Vector3(-0.45, 0, -0.25), Vector3(0.05, 0, 0.35)]:
			var s2 := hieu_ung_dat("hoa_dai_dao_k_cot", 4, 4, 16, 72, 112, Vector2(36, 100), p + d, 18.0, randf() < 0.5, 1.25)
			s2.scale *= 1.45


func _dot_lua(q: Node3D, cho_lau: float, sat_thuong: float, h: Vector3) -> void:
	await get_tree().create_timer(cho_lau, false, true).timeout
	if not is_instance_valid(q) or not q.con_song():
		return
	no(q.position + Vector3(0, 0.8, -0.2), 1.0, mau_no("hoa"))
	if q.trung_don(sat_thuong * randf_range(0.9, 1.15), h * 10.0, true):
		nguoi.them_kiem_khi(nguoi.kiem_khi_chem)
		q.hat_tung(7.0)


# ---------------- Phái đàn tranh (Thổ): sóng âm, gai đất, chiêu K (hình: tools/vfx_dan_tranh.py) ----------------

## Hình động chạy một lần đứng trên mặt đất: neo = điểm ảnh nằm đúng chỗ cho (chân / tâm hiệu ứng),
## w, h = cỡ một ô. lat: lật trái phải (hiệu ứng vẽ hướng phải).
func hieu_ung_dat(ten: String, cot: int, hang: int, so: int, w: int, h: int, neo: Vector2, cho: Vector3,
		fps := 20.0, lat := false, phat := 1.1) -> Sprite3D:
	var s := DUNG_HINH.tao(ten, cot, hang, false)
	s.material_override.set_shader_parameter("phat", phat)
	s.flip_h = lat
	var ox := w * 0.5 - neo.x
	s.offset = Vector2(-ox if lat else ox, neo.y - h * 0.5)
	s.position = Vector3(cho.x, 0.02, cho.z + 0.05)
	s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	add_child(s)
	var tw := s.create_tween()
	tw.tween_property(s, "frame", so - 1, (so - 1) / fps).from(0)
	tw.tween_callback(s.queue_free)
	return s


## Vòng chấn động vàng trên mặt đất (lúc đập đàn, lúc sóng lớn tan).
func vong_chan_tho(cho: Vector3) -> void:
	hieu_ung_dat("tho_dan_vong", 4, 4, 14, 96, 48, Vector2(48, 24), cho)


## Sóng âm bay thẳng. kieu: anh/cot/hang/so (hình), toc, tam_xa, ban_kinh, cao, xuyen, hat, nga, day, no_cuoi.
func ban_song_am(cho: Vector3, huong: Vector3, sat: float, kieu := {}) -> Node3D:
	var k := preload("res://chien_dau/song_am_bay.gd").new()
	for ten: String in kieu:
		k.set(ten, kieu[ten])
	k.tran = self
	k.nguoi = nguoi
	k.huong = Vector3(huong.x, 0, huong.z).normalized()
	k.sat = sat
	k.position = Vector3(cho.x, 0, cho.z)
	add_child(k)
	k.reset_physics_interpolation()
	return k


## JJJ nam đàn tranh: đập đàn xuống đất, vòng chấn động rồi hàng gai đất trồi lên nối nhau chạy về phía trước,
## xa bằng tầm bắn đánh thường (tam_xa). Mỗi con quái chỉ trúng một lần, bị đánh ngã.
func gai_dat_tho(cho: Vector3, huong: Vector3, sat: float, tam_xa := 9.5) -> void:
	var h := Vector3(huong.x, 0, huong.z).normalized()
	cho.y = 0.0
	vong_chan_tho(cho)
	rung(0.3)
	var da_trung := {}
	var so := int(ceil((tam_xa - 1.0) / 1.2))
	for i in so:
		var p := cho + h * minf(1.0 + 1.2 * i, tam_xa)
		_gai_dat_mot(p, 0.06 + 0.07 * i, h, sat, da_trung)


func _gai_dat_mot(p: Vector3, cho_lau: float, h: Vector3, sat: float, da_trung: Dictionary) -> void:
	await get_tree().create_timer(cho_lau, false, true).timeout
	hieu_ung_dat("tho_dan_gai", 5, 4, 18, 65, 40, Vector2(32, 28), p, 16.0, h.x > 0.0)
	rung(0.12)
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		var v := q.position - p
		v.y = 0.0
		if da_trung.has(q) or not q.con_song() or v.length() > 1.15:
			continue
		da_trung[q] = true
		no(q.position + Vector3(0, 0.6, -0.2), 0.8, mau_no("tho"))
		if q.trung_don(sat * randf_range(0.9, 1.15), h * 9.0, true):
			nguoi.them_kiem_khi(nguoi.kiem_khi_chem)


## Chiêu K nữ đàn tranh "Sơn Hà Khúc": vòng chấn động trước mặt, bức sóng âm lớn cày đất bay xa,
## xuyên cả hàng quái, đánh ngã; hết tầm thì nổ vòng chấn động.
func song_lon_tho(cho: Vector3, huong: Vector3, sat: float) -> void:
	var h := Vector3(huong.x, 0, huong.z).normalized()
	vong_chan_tho(cho + h * 0.6)
	rung(0.4)
	ban_song_am(cho + h * 0.6, h, sat, {"anh": "tho_dan_k_song", "toc": 13.0, "tam_xa": 9.5, "ban_kinh": 1.4,
		"cao": 34 * 0.04375, "xuyen": true, "nga": true, "day": 11.0, "no_cuoi": true})


## Chiêu K nam đàn tranh "Thiên Âm Phá": trận đồ vàng hiện ở chỗ địch, 0.42 giây sau cột sóng âm giáng xuống,
## quái trong vòng bị hất tung.
func thien_am_pha(cho: Vector3, sat: float) -> void:
	cho.y = 0.0
	hieu_ung_dat("tho_dan_k_nam", 5, 4, 20, 120, 160, Vector2(60, 128), cho)
	await get_tree().create_timer(0.42, false, true).timeout
	rung(0.4)
	var den := OmniLight3D.new()
	den.light_color = mau_den("tho")
	den.light_energy = 5.0
	den.omni_range = 6.0
	den.position = cho + Vector3(0, 1.5, 0.4)
	add_child(den)
	var tw := den.create_tween()
	tw.tween_property(den, "light_energy", 0.0, 0.6)
	tw.tween_callback(den.queue_free)
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		var v := q.position - cho
		v.y = 0.0
		if not q.con_song() or v.length() > 1.9:
			continue
		no(q.position + Vector3(0, 0.8, -0.2), 1.0, mau_no("tho"))
		if q.trung_don(sat * randf_range(0.9, 1.15), (v.normalized() if v.length() > 0.1 else Vector3.BACK) * 6.0, true):
			nguoi.them_kiem_khi(nguoi.kiem_khi_chem)
			q.hat_tung(7.5)


## Hình động lơ lửng (không nằm đất) chạy một lần rồi mất: neo = điểm trong khung đặt đúng vào cho, co = phóng to.
func hinh_dong(ten: String, cot: int, hang: int, so: int, w: int, h: int, neo: Vector2, cho: Vector3,
		fps := 24.0, lat := false, co := 1.0, phat := 1.15, tu := 0) -> Sprite3D:
	var s := DUNG_HINH.tao(ten, cot, hang, false)
	s.material_override.set_shader_parameter("phat", phat)
	s.flip_h = lat
	var ox := w * 0.5 - neo.x
	s.offset = Vector2(-ox if lat else ox, neo.y - h * 0.5)
	s.scale *= co
	s.position = cho
	s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	add_child(s)
	var tw := s.create_tween()
	tw.tween_property(s, "frame", so - 1, (so - 1 - tu) / fps).from(tu)
	tw.tween_callback(s.queue_free)
	return s


## Chớp nổ vàng kim (tia sáng, vòng toả, tia lửa vàng bắn ra).
func no_vang(cho: Vector3, co := 1.0) -> void:
	hinh_dong("kim_giao_k_no", 4, 4, 14, 97, 93, Vector2(47, 40), cho, 28.0, false, co)


## Chiêu K Kim giáo "Bách Điểm Thương" — một bóng giáo vàng đâm tới ở chỗ ngẫu nhiên phía trước người.
func bong_giao_ao(cho: Vector3, huong: Vector3) -> void:
	var h := Vector3(huong.x, 0, huong.z).normalized()
	var ngang := Vector3(-h.z, 0, h.x)
	var p := cho + h * randf_range(0.6, 1.6) + ngang * randf_range(-0.9, 0.9)
	p.y = randf_range(0.55, 1.45)
	var co := randf_range(0.5, 0.75)
	if absf(h.z) > absf(h.x) * 1.2:
		if h.z > 0.0:
			hinh_dong("kim_giao_k_ao_xuong", 4, 3, 12, 32, 126, Vector2(15, 6), p, 28.0, false, co)
		else:
			hinh_dong("kim_giao_k_ao_len", 4, 3, 12, 32, 126, Vector2(16, 119), p, 28.0, false, co)
	else:
		hinh_dong("kim_giao_k_ao", 4, 3, 12, 126, 32, Vector2(6, 16), p, 28.0, h.x < 0.0, co)


## Trúng nhẹ mọi quái trong khung chữ nhật phía trước (dai x 2*rong), không đẩy ngã.
func dam_vung(cho: Vector3, huong: Vector3, dai: float, rong: float, sat: float) -> void:
	var h := Vector3(huong.x, 0, huong.z).normalized()
	var ngang := Vector3(-h.z, 0, h.x)
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		var v := q.position - cho
		v.y = 0.0
		var doc := v.dot(h)
		if not q.con_song() or doc < 0.0 or doc > dai or absf(v.dot(ngang)) > rong:
			continue
		no_vang(q.position + Vector3(randf_range(-0.3, 0.3), randf_range(0.5, 1.1), -0.2), 0.45)
		if q.trung_don(sat * randf_range(0.9, 1.1), h * 1.5):
			nguoi.them_kiem_khi(nguoi.kiem_khi_chem * 0.25)


## Nhát cuối Bách Điểm Thương: cây giáo vàng khổng lồ bay thẳng, xuyên cả hàng quái, đánh ngã, hết tầm nổ vàng.
func phong_giao_vang(cho: Vector3, huong: Vector3, sat: float) -> void:
	var h := Vector3(huong.x, 0, huong.z).normalized()
	rung(0.45)
	no_vang(cho + h * 0.9 + Vector3(0, 1.0, 0), 1.0)
	var den := OmniLight3D.new()
	den.light_color = Color(1.0, 0.82, 0.4)
	den.light_energy = 5.0
	den.omni_range = 6.0
	den.position = cho + h * 1.2 + Vector3(0, 1.5, 0.4)
	add_child(den)
	var tw := den.create_tween()
	tw.tween_property(den, "light_energy", 0.0, 0.5)
	tw.tween_callback(den.queue_free)
	ban_song_am(cho + h * 1.0, h, sat, {"anh": "kim_giao_k_giao", "cot": 4, "hang": 3, "so": 12, "toc": 16.0,
		"tam_xa": 11.0, "ban_kinh": 1.0, "cao": 1.0, "xuyen": true, "nga": true, "day": 10.0,
		"mau": Color(1.0, 0.82, 0.35), "co": 1.1, "no_anh": "vang"})


## Kim giáo "Phi Long Hồi Thương": cây giáo vàng bay thẳng xuyên hàng (xa mét), mũi giáo đi tới đâu quái trúng tới đó,
## gắn Kiếm ấn; rồi giáo giật về tay: mọi con vừa trúng bị kéo xềnh xệch về trước mặt người và hất lên (nối được đòn truy kích).
func giao_keo(ai: CharacterBody3D, huong: Vector3, sat: float, hu: Dictionary, bac: int, xa := 10.0) -> void:
	var h := Vector3(huong.x, 0, huong.z).normalized()
	var ngang := Vector3(-h.z, 0, h.x)
	var goc := ai.position
	goc.y = 0.0
	rung(0.35)
	no_vang(goc + h * 0.9 + Vector3(0, 1.0, 0), 0.9)
	var toc := 24.0
	# hình giáo bay đi (không tự trúng: ban_kinh âm), trúng tính ở dưới theo quãng mũi giáo đã bay
	ban_song_am(goc + h * 1.0, h, 0.0, {"anh": "kim_giao_k_giao", "cot": 4, "hang": 3, "so": 12, "toc": toc,
		"tam_xa": xa, "ban_kinh": -9.0, "cao": 1.0, "mau": Color(1.0, 0.82, 0.35), "co": 1.0})
	var trung: Array = []
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		var v := q.position - goc
		v.y = 0.0
		var doc := v.dot(h)
		if q.con_song() and doc > 0.0 and doc < xa + 0.5 and absf(v.dot(ngang)) < 1.1:
			trung.append([q, doc])
	for cap: Array in trung:
		_giao_keo_trung(cap[0], cap[1] / toc, h, sat, hu, bac)
	await get_tree().create_timer(xa / toc + 0.12, false, true).timeout
	if not is_instance_valid(ai):
		return
	# giật giáo về: hình giáo bay ngược từ cuối tầm về tay
	var cuoi := goc + h * xa
	ban_song_am(cuoi, -h, 0.0, {"anh": "kim_giao_k_giao", "cot": 4, "hang": 3, "so": 12, "toc": toc * 1.4,
		"tam_xa": xa - 1.0, "ban_kinh": -9.0, "cao": 1.0, "mau": Color(1.0, 0.82, 0.35), "co": 0.9})
	rung(0.3)
	var den := ai.position + h * 1.8
	den.y = 0.0
	for cap: Array in trung:
		var q: Node3D = cap[0]
		if not is_instance_valid(q) or not q.con_song():
			continue
		var tw := q.create_tween()
		tw.tween_property(q, "position", Vector3(den.x, q.position.y, den.z) + ngang * randf_range(-0.5, 0.5), 0.2).set_ease(Tween.EASE_OUT).set_trans(Tween.TRANS_QUAD)
		tw.tween_callback(func() -> void:
			if q.con_song():
				no_vang(q.position + Vector3(0, 0.8, -0.2), 0.7)
				if q.trung_don(sat * 0.6 * randf_range(0.9, 1.1), h * 0.5):
					q.hat_tung(7.0))


func _giao_keo_trung(q: Node3D, cho_lau: float, h: Vector3, sat: float, hu: Dictionary, bac: int) -> void:
	await get_tree().create_timer(cho_lau, false, true).timeout
	if not is_instance_valid(q) or not q.con_song():
		return
	no_vang(q.position + Vector3(0, 0.8, -0.2), 0.8)
	if q.trung_don(sat * randf_range(0.9, 1.15), h * 1.0):
		gay_hieu_ung(q, hu, bac)
		gan_an(q, "kim", 1)
		nguoi.them_kiem_khi(nguoi.kiem_khi_chem)
		rung(0.12)


## Chiêu K Kim kiếm: một thanh phi kiếm của trận (xem phi_kiem.gd). cho_phong = giây tới lúc lao đi.
func phi_kiem(ai: CharacterBody3D, so_thu: int, tong: int, cho_phong: float, sat: float, huong: Vector3) -> Node3D:
	var k := preload("res://chien_dau/phi_kiem.gd").new()
	k.tran = self
	k.nguoi = ai
	k.so_thu = so_thu
	k.tong = tong
	k.goc0 = TAU * so_thu / tong
	k.cho_phong = maxf(cho_phong, 0.05)
	k.sat = sat
	k.cuoi = so_thu == tong - 1
	k.huong_dau = Vector3(huong.x, 0, huong.z).normalized().rotated(Vector3.UP, (so_thu - (tong - 1) * 0.5) * 0.12)
	k.position = ai.position
	add_child(k)
	k.reset_physics_interpolation()
	if so_thu == 0:
		rung(0.15)
	return k


## Chiêu K Mộc cung "Phá Lâm Tiễn": vòng sáng xanh báo chỗ rơi, mũi tên xanh khổng lồ cắm thẳng từ trời xuống,
## vòng gai xanh trồi lên; quái trong vòng trúng đòn nặng và bị dây leo trói chân.
func pha_lam_tien(cho: Vector3, sat: float) -> void:
	cho.y = 0.0
	var bao := OmniLight3D.new()
	bao.light_color = Color(0.5, 1.0, 0.45)
	bao.light_energy = 0.0
	bao.omni_range = 3.5
	bao.position = cho + Vector3(0, 0.6, 0.3)
	add_child(bao)
	var tb := bao.create_tween()
	tb.tween_property(bao, "light_energy", 2.5, 0.45)
	tb.tween_property(bao, "light_energy", 6.0, 0.05)
	tb.tween_property(bao, "light_energy", 0.0, 0.6)
	tb.tween_callback(bao.queue_free)
	# Mũi tên cắm xuống: hình vẽ chĩa sang phải, xoay -90° cho chĩa xuống; neo ở mũi tên
	var s := DUNG_HINH.tao("moc_cung_k_ten", 4, 3, false)
	s.material_override.set_shader_parameter("phat", 1.2)
	s.offset = Vector2(154 * 0.5 - 150.0, 25.0 - 50 * 0.5)
	s.rotation.z = -PI * 0.5
	s.scale *= 1.8
	s.position = cho + Vector3(0, 11.0, 0.05)
	s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	s.visible = false
	add_child(s)
	var tw := s.create_tween()
	tw.tween_interval(0.3)
	tw.tween_callback(func(): s.visible = true)
	tw.parallel().tween_property(s, "frame", 11, 0.24).from(0)
	tw.parallel().tween_property(s, "position:y", 0.35, 0.24).set_ease(Tween.EASE_IN).set_trans(Tween.TRANS_QUAD)
	tw.tween_callback(_pha_lam_no.bind(cho, sat))
	tw.tween_property(s, "position:y", 0.15, 0.08)
	tw.tween_interval(0.35)
	tw.tween_method(DUNG_HINH.chinh.bind(s.material_override, "tan"), 0.0, 1.0, 0.3)
	tw.tween_callback(s.queue_free)


func _pha_lam_no(cho: Vector3, sat: float) -> void:
	rung(0.5)
	hieu_ung_dat("moc_cung_k_gai", 4, 4, 16, 165, 143, Vector2(81, 90), cho, 16.0, false, 1.15)
	no(cho + Vector3(0, 0.6, 0.2), 1.2, Color(0.5, 1.0, 0.45))
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		var v := q.position - cho
		v.y = 0.0
		if not q.con_song() or v.length() > 2.6:
			continue
		if q.trung_don(sat * randf_range(0.95, 1.1), v.normalized() * 1.5 if v.length() > 0.1 else Vector3.ZERO, true):
			nguoi.them_kiem_khi(nguoi.kiem_khi_chem)
		if q.con_song():
			q.troi_chan(2.2)
			day_leo(q, 2.2)


## Dây leo xanh mọc lên quấn chân quái, giữ bấy nhiêu giây rồi héo đi.
func day_leo(q: Node3D, giay: float) -> void:
	var s := DUNG_HINH.tao("moc_cung_k_day", 4, 4, false)
	s.material_override.set_shader_parameter("phat", 0.9)
	s.offset = Vector2(82 * 0.5 - 40.0, 48.0 - 62 * 0.5)
	s.position = Vector3(0, 0.02, 0.12)
	s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	q.add_child(s)
	var giu := maxf(giay - 0.6, 0.2)
	var tw := s.create_tween()
	tw.tween_property(s, "frame", 5, 0.4).from(0)
	tw.tween_method(func(x: float): s.frame = 5 + int(x) % 7, 0.0, giu * 12.0, giu)
	tw.tween_property(s, "frame", 13, 0.2).from(11)
	tw.tween_callback(s.queue_free)


## Chiêu K Mộc gậy "Mộc Linh Trấn": cột sáng xanh giáng xuống chỗ đứng, rồi hai vòng rễ cây quấn dây leo
## trồi lên lan dần ra ngoài; quái trong 3,9 m bị trúng đòn và hất tung lúc vòng rễ chạm tới.
func moc_linh_tran(cho: Vector3, sat: float) -> void:
	cho.y = 0.0
	rung(0.45)
	hieu_ung_dat("moc_gay_k_cot", 4, 4, 14, 96, 157, Vector2(48, 137), cho - Vector3(0, 0, 0.2), 14.0, false, 1.2)
	var den := OmniLight3D.new()
	den.light_color = Color(0.55, 1.0, 0.45)
	den.light_energy = 5.0
	den.omni_range = 6.0
	den.position = cho + Vector3(0, 1.4, 0.4)
	add_child(den)
	var tw := den.create_tween()
	tw.tween_property(den, "light_energy", 0.0, 0.9)
	tw.tween_callback(den.queue_free)
	for vong: Array in [[6, 1.6, 0.06], [10, 3.1, 0.2]]:
		for i: int in vong[0]:
			var g: float = TAU * (i + 0.5 * (vong[0] % 2)) / vong[0] + randf_range(-0.12, 0.12)
			var p: Vector3 = cho + Vector3(cos(g), 0, sin(g)) * vong[1] * randf_range(0.92, 1.08)
			get_tree().create_timer(vong[2] + randf_range(0.0, 0.05)).timeout.connect(_re_cay.bind(p, randf() < 0.5))
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		var v := q.position - cho
		v.y = 0.0
		if not q.con_song() or v.length() > 3.9:
			continue
		get_tree().create_timer(0.06 + v.length() * 0.045).timeout.connect(_moc_linh_trung.bind(q, v, sat))


func _re_cay(p: Vector3, lat: bool) -> void:
	var s := hieu_ung_dat("moc_gay_k_re", 4, 5, 18, 103, 65, Vector2(51, 47), p, 16.0, lat, 1.0)
	s.scale *= 0.62


func _moc_linh_trung(q: Node3D, v: Vector3, sat: float) -> void:
	if not is_instance_valid(q) or not q.con_song():
		return
	if q.trung_don(sat * randf_range(0.95, 1.1), v.normalized() * 2.0 if v.length() > 0.1 else Vector3.ZERO, true):
		nguoi.them_kiem_khi(nguoi.kiem_khi_chem)
	q.hat_tung(10.0)


## Chiêu K Thủy trượng "Thủy Lao": bong bóng nước nhốt tối đa 5 con quái gần nhất phía trước (tầm 8 m),
## nhấc lên lơ lửng rồi nổ tung đập chúng xuống đất (chien_dau/thuy_lao_bong.gd).
func thuy_lao(cho: Vector3, huong: Vector3, sat: float) -> void:
	var h := Vector3(huong.x, 0, huong.z).normalized()
	var ds: Array = []
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		var v := q.position - cho
		v.y = 0.0
		if q.con_song() and v.length() < 8.0 and (v.length() < 1.5 or v.normalized().dot(h) > -0.1):
			ds.append(q)
	ds.sort_custom(func(a, b): return a.position.distance_squared_to(cho) < b.position.distance_squared_to(cho))
	rung(0.2)
	if ds.is_empty():
		var p := cho + h * 4.0 + Vector3(0, 1.0, 0)
		no(p, 0.8, Color(0.45, 0.85, 1.3))
		hinh_dong("thuy_truong_k_vo", 4, 3, 12, 91, 120, Vector2(50, 39), p, 16.0, false, 1.2, 1.15, 4)
		return
	for i in mini(ds.size(), 5):
		var b := preload("res://chien_dau/thuy_lao_bong.gd").new()
		b.tran = self
		b.nguoi = nguoi
		b.q = ds[i]
		b.sat = sat
		get_tree().create_timer(i * 0.07).timeout.connect(_tha_bong.bind(b))


func _tha_bong(b: Node3D) -> void:
	if is_instance_valid(b.q) and b.q.con_song():
		add_child(b)
	else:
		b.free()


## Chiêu K Thủy quạt "Băng Phong Toàn": cơn lốc nước băng lướt tới, hút quái, làm chậm rồi nổ (chien_dau/bang_phong_loc.gd).
func bang_phong_toan(cho: Vector3, huong: Vector3, sat: float) -> void:
	var h := Vector3(huong.x, 0, huong.z).normalized()
	var l := preload("res://chien_dau/bang_phong_loc.gd").new()
	l.tran = self
	l.nguoi = nguoi
	l.huong = h
	l.sat = sat
	l.position = Vector3(cho.x, 0.0, cho.z) + h * 1.1
	add_child(l)
	rung(0.25)
	no(l.position + Vector3(0, 0.6, 0.2), 0.8, Color(0.5, 0.9, 1.3))


## Chiêu K Thổ rìu "Khai Sơn Phủ": rìu bổ xuống, đất nứt vàng toả ba hàng hình quạt, cọc đá (PixelLab) trồi lên
## nối nhau chạy xa; quái bị cọc đá trúng thì hất tung.
func khai_son_phu(cho: Vector3, huong: Vector3, sat: float) -> void:
	var h := Vector3(huong.x, 0, huong.z).normalized()
	cho.y = 0.0
	rung(0.55)
	song_dat(cho + h * 0.8, 1.3)
	var den := OmniLight3D.new()
	den.light_color = mau_den("tho")
	den.light_energy = 4.5
	den.omni_range = 7.0
	den.position = cho + h * 3.0 + Vector3(0, 1.5, 0.6)
	add_child(den)
	var tw := den.create_tween()
	tw.tween_property(den, "light_energy", 0.0, 1.0)
	tw.tween_callback(den.queue_free)
	var diem: Array = []    # [chỗ, lúc trồi]
	for g: float in [-0.45, 0.0, 0.45]:
		var hg := h.rotated(Vector3.UP, g)
		var so := 6 if g == 0.0 else 5
		for i in so:
			var p := cho + hg * (1.2 + i * 1.2)
			var lau := 0.04 + i * 0.08 + absf(g) * 0.1
			diem.append([p, lau])
			get_tree().create_timer(lau, false, true).timeout.connect(_coc_da.bind(p, 1.0 if g == 0.0 else 0.85, i % 2 == 1))
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		if not q.con_song():
			continue
		var tot := INF
		var lau := 0.0
		for d: Array in diem:
			var v: Vector3 = q.position - d[0]
			v.y = 0.0
			if v.length() < 1.0 and v.length() < tot:
				tot = v.length()
				lau = d[1]
		if tot < INF:
			get_tree().create_timer(lau + 0.08, false, true).timeout.connect(_coc_trung.bind(q, sat, h))


func _coc_da(p: Vector3, co: float, lat: bool) -> void:
	var s := hieu_ung_dat("tho_riu_k_coc", 4, 5, 18, 133, 83, Vector2(67, 61), p, 16.0, lat, 1.1)
	s.scale *= 0.68 * co
	rung(0.08)


func _coc_trung(q: Node3D, sat: float, h: Vector3) -> void:
	if not is_instance_valid(q) or not q.con_song():
		return
	no(q.position + Vector3(0, 0.8, -0.2), 0.9, mau_no("tho"))
	if q.trung_don(sat * randf_range(0.95, 1.15), h * 4.0, true):
		nguoi.them_kiem_khi(nguoi.kiem_khi_chem)
		q.hat_tung(9.0)



# ---------------- Kỹ năng 1..5: ra đòn theo dữ liệu (ky_nang/du_lieu.gd) ----------------

## Nhân vật gọi đúng khung ra đòn. Mỗi "kieu" là một cách ra đòn dùng chung, chiêu mới chỉ cần chọn kieu và số liệu.
func thi_trien(ai: CharacterBody3D, id: String, bac: int) -> void:
	var du: Dictionary = KN.CHIEU[id]
	var sat: float = ai.sat_thuong * KN.theo_bac(du.get("sat", 0.0), bac)
	var hu: Dictionary = du.get("hieu_ung", {})
	var mau: Color = du.get("mau", Color.WHITE)
	var so: int = KN.theo_bac(du.get("so", 1), bac)
	var bk: float = du.get("ban_kinh", 2.7)
	var h: Vector3 = ai.ngam
	if du.get("cham", false):
		lam_cham()
	match du.kieu:
		"diem":
			_kn_diem(ai, du, sat, hu, bac, so, bk, mau)
		"phong":
			ban_ten(ai.position + h * 0.6, h, sat, {"anh": du.hinh, "anh_to": du.hinh, "to": true, "xuyen": true,
				"nga": true, "mau": mau, "hieu_ung": hu, "bac": bac, "tam_xa": du.get("tam_xa", 12.0),
				"co": du.get("co_bay", Vector2(3.6, 1.5)), "khung": du.get("khung_bay", 0),
				"vfx_no": du.get("vfx_trung", {})})
			rung(0.3)
			den_chop(ai.position + h * 1.2 + Vector3(0, 1.2, 0.4), mau, 4.0, 0.25)
		"quat":
			for i in so:
				var g := 0.0 if so == 1 else lerpf(-0.5, 0.5, float(i) / (so - 1))
				ban_ten(ai.position + h * 0.6, h.rotated(Vector3.UP, g), sat, {"anh": du.hinh, "mau": mau,
					"hieu_ung": hu, "bac": bac, "tam_xa": du.get("tam_xa", 10.0), "co": du.get("co_bay", Vector2(2.0, 0.67)),
					"khung": du.get("khung_bay", 0), "vfx_no": du.get("vfx_trung", {}), "co_no": 0.6})
			rung(0.18)
			den_chop(ai.position + h * 1.2 + Vector3(0, 1.2, 0.4), mau, 3.0, 0.2)
		"mua":
			if du.has("vfx"):
				_kn_vung(ai._dich_chieu(), du, sat, hu, bac, bk, mau)
			else:
				tha_kiem(ai._dich_chieu(), sat, du.hinh, hu, bac, bk)
		"mua_lon":
			_kn_mua_lon(ai, du, sat, hu, bac, so, bk)
		"quanh":
			_kn_quanh(ai.position, du, sat, hu, bac, bk, mau)
		"buff":
			ai.nhan_buff(id, bac)
			vong_phep(ai.position, 3.6, 1.0, mau)
			if du.has("vfx"):
				# hình bật buff đứng sau lưng người
				kn_vfx(du.vfx, ai.position - Vector3(0, 0, 0.25))
			else:
				no(ai.position + Vector3(0, 1.0, 0.2), 1.4, mau)
			_kn_va(du, ai.position)


## Gây hiệu ứng xấu theo dữ liệu (có ti_le thì tung xúc xắc, có kem thì gây thêm hiệu ứng kèm).
func gay_hieu_ung(q: Node3D, hu: Dictionary, bac: int) -> void:
	if hu.is_empty() or not q.con_song():
		return
	if randf() < KN.theo_bac(hu.get("ti_le", 1.0), bac):
		q.gay_hieu_ung(hu.loai, KN.theo_bac(hu.giay, bac), KN.theo_bac(hu.get("luc", 0.0), bac))
	if hu.has("kem"):
		gay_hieu_ung(q, hu.kem, bac)


func _kn_trung(q: Node3D, sat: float, huong: Vector3, hu: Dictionary, bac: int) -> void:
	if not is_instance_valid(q) or not q.con_song():
		return
	if q.trung_don(sat * randf_range(0.9, 1.15), huong * 9.0, true):
		gay_hieu_ung(q, hu, bac)


## Các con còn sống gần cho nhất trong tầm, con đang nhắm xếp đầu.
func _gan_nhat(cho: Vector3, tam: float, so: int, uu_tien: Node3D) -> Array:
	var ds := []
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		var v := q.position - cho
		v.y = 0.0
		if q.con_song() and v.length() <= tam:
			ds.append(q)
	ds.sort_custom(func(a: Node3D, b: Node3D) -> bool: return a.position.distance_to(cho) < b.position.distance_to(cho))
	if uu_tien != null and uu_tien in ds:
		ds.erase(uu_tien)
		ds.push_front(uu_tien)
	return ds.slice(0, so)


## Hình hiệu ứng riêng của chiêu (du.vfx, vẽ bằng PixelLab vfx_workbench) chạy một lần ở p.
## vfx: anh (chien_dau/<anh>.png), cot, hang, so, w, h, neo (điểm ảnh đặt đúng vào p), fps, co (phóng to),
##      dat (true = đứng trên mặt đất, false = lơ lửng ở p), trung (giây tới lúc đòn chạm, để trễ sát thương).
func kn_vfx(vfx: Dictionary, p: Vector3, co := 1.0, lat := false) -> Sprite3D:
	var s: Sprite3D
	if vfx.get("dat", true):
		s = hieu_ung_dat(vfx.anh, vfx.cot, vfx.hang, vfx.so, vfx.w, vfx.h, vfx.neo, p, vfx.get("fps", 16.0), lat,
			vfx.get("phat", 1.2))
	else:
		s = hinh_dong(vfx.anh, vfx.cot, vfx.hang, vfx.so, vfx.w, vfx.h, vfx.neo, p, vfx.get("fps", 16.0), lat, 1.0,
			vfx.get("phat", 1.2))
	s.scale *= co * vfx.get("co", 1.0)
	return s


## Hình nổ ở một điểm: chiêu có vfx riêng thì dùng nó, không thì theo tên hinh trong dữ liệu.
## lat: hình vẽ hướng phải, lật khi đòn đánh sang trái (vfx tự có cỡ riêng, bỏ qua co).
func _kn_hinh(du: Dictionary, p: Vector3, mau: Color, co := 1.0, lat := false) -> void:
	if du.has("vfx"):
		kn_vfx(du.vfx, p, 1.0, lat)
		return
	var ten: String = du.get("hinh", "")
	if ten == "cot_lua":
		var s := hieu_ung_dat("hoa_dai_dao_k_cot", 4, 4, 16, 72, 112, Vector2(36, 100), p, 20.0, randf() < 0.5, 1.25)
		s.scale *= co
	else:
		no(p + Vector3(0, 0.8, 0), 1.2 * co, mau)


## Đánh thẳng vào từng con (1 con hay nhiều con); không có con nào trong tầm thì nổ trước mặt.
func _kn_diem(ai: CharacterBody3D, du: Dictionary, sat: float, hu: Dictionary, bac: int, so: int, bk: float, mau: Color) -> void:
	var ds := _gan_nhat(ai.position, du.get("tam", 6.0), so, ai.dich if ai._con_dich() else null)
	rung(0.3)
	if ds.is_empty():
		var p: Vector3 = ai.position + ai.ngam * 2.5
		_kn_hinh(du, p, mau, 1.2, ai.ngam.x < 0.0)
		for q: Node3D in get_tree().get_nodes_in_group("quai"):
			var v := q.position - p
			v.y = 0.0
			if v.length() < bk:
				_kn_trung(q, sat, ai.ngam, hu, bac)
		return
	for i in ds.size():
		var q: Node3D = ds[i]
		var p := Vector3(q.position.x, 0, q.position.z)
		var v := q.position - ai.position
		v.y = 0.0
		_kn_hinh(du, p, mau, 1.3, v.x < 0.0)
		var tre: float = du.vfx.get("trung", 0.05) if du.has("vfx") else 0.05
		get_tree().create_timer(tre + i * 0.08, false, true).timeout.connect(
			_kn_trung.bind(q, sat, v.normalized() if v.length() > 0.1 else ai.ngam, hu, bac))
		if i == 0:
			get_tree().create_timer(tre, false, true).timeout.connect(_kn_va.bind(du, p))


## Tuyệt kỹ quanh người: ba vòng hình nổ lan ra, con nào trong vùng trúng đúng lúc vòng lan tới.
func _kn_quanh(cho: Vector3, du: Dictionary, sat: float, hu: Dictionary, bac: int, bk: float, mau: Color) -> void:
	cho.y = 0.0
	rung(0.5)
	vong_phep(cho, bk * 2.4, 1.4, mau)
	var den := OmniLight3D.new()
	den.light_color = mau
	den.light_energy = 7.0
	den.omni_range = bk * 2.0
	den.position = cho + Vector3(0, 2.0, 0.8)
	add_child(den)
	var tw := den.create_tween()
	tw.tween_property(den, "light_energy", 0.0, 1.0)
	tw.tween_callback(den.queue_free)
	if du.has("vfx"):
		kn_vfx(du.vfx, cho)
		get_tree().create_timer(du.vfx.get("trung", 0.0), false, true).timeout.connect(_kn_va.bind(du, cho))
	for vong in (0 if du.has("vfx") and du.vfx.get("mot", false) else 3):
		var r := bk * (vong + 1) / 3.0
		var so := 6 + vong * 4
		for i in so:
			var g := TAU * i / so + vong * 0.4
			get_tree().create_timer(vong * 0.14, false, true).timeout.connect(
				_kn_hinh.bind(du, cho + Vector3(cos(g) * r, 0, sin(g) * r * 0.8), mau, 1.0))
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		var v := q.position - cho
		v.y = 0.0
		if q.con_song() and v.length() <= bk:
			get_tree().create_timer(du.get("vfx", {}).get("trung", 0.0) + 0.05 + v.length() / bk * 0.3, false, true).timeout.connect(
				_kn_trung.bind(q, sat, v.normalized() if v.length() > 0.1 else Vector3.BACK, hu, bac))


## Tuyệt kỹ mưa lớn: lần lượt thả vật từ trời, một nửa nhắm vào quái, còn lại rơi ngẫu nhiên quanh người.
func _kn_mua_lon(ai: CharacterBody3D, du: Dictionary, sat: float, hu: Dictionary, bac: int, so: int, bk: float) -> void:
	var cho: Vector3 = ai.position
	var dich_ds := _gan_nhat(cho, bk, so, null)
	rung(0.3)
	for i in so:
		if i > 0:
			await get_tree().create_timer(0.16, false, true).timeout
		var p: Vector3
		if i % 2 == 0 and not dich_ds.is_empty():
			var q: Node3D = dich_ds[(i / 2) % dich_ds.size()]
			p = q.position if is_instance_valid(q) else cho
		else:
			var g := randf() * TAU
			p = cho + Vector3(cos(g), 0, sin(g)) * randf_range(1.5, bk)
		if du.has("vfx"):
			_kn_vung(p, du, sat, hu, bac, 2.2, du.get("mau", Color.WHITE), false)
		else:
			tha_kiem(p, sat, du.hinh, hu, bac, 2.2)


## Đòn rơi xuống một vùng có hình riêng (du.vfx): vòng phép, hình chạy, tới lúc vfx.trung thì nổ và trúng
## mọi con trong bán kính bk. vong: có vẽ vòng bát quái báo trước không.
func _kn_vung(cho: Vector3, du: Dictionary, sat: float, hu: Dictionary, bac: int, bk: float, mau: Color, vong := true) -> void:
	cho.y = 0.0
	if vong:
		vong_phep(cho, bk * 2.0, 1.1, mau)
	kn_vfx(du.vfx, cho, 1.0, randf() < 0.5 and du.vfx.get("lat_ngau_nhien", false))
	await get_tree().create_timer(du.vfx.get("trung", 0.4), false, true).timeout
	_kn_va(du, cho, vong)
	var den := OmniLight3D.new()
	den.light_color = mau
	den.light_energy = 5.0
	den.omni_range = bk * 2.2
	den.position = cho + Vector3(0, 1.5, 0.8)
	add_child(den)
	var tw := den.create_tween()
	tw.tween_property(den, "light_energy", 0.0, 0.5)
	tw.tween_callback(den.queue_free)
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		var v := q.position - cho
		v.y = 0.0
		if q.con_song() and v.length() < bk:
			_kn_trung(q, sat, v.normalized() if v.length() > 0.2 else nguoi.nhin(), hu, bac)


# ---------------- Cảm giác đòn của kỹ năng: rung, chớp màn hình, dừng hình, đèn bùng ----------------

var _man_chop: ColorRect


## Lúc đòn kỹ năng chạm: rung máy quay (du.rung), chớp màn hình màu chiêu (du.chop = độ đậm 0..1),
## dừng hình ngắn (du.dung = giây), đèn bùng ở chỗ nổ. manh = false: chỉ rung nhẹ (vd. mỗi quả thiên thạch sau quả đầu).
func _kn_va(du: Dictionary, p: Vector3, manh := true) -> void:
	var mau: Color = du.get("mau", Color.WHITE)
	rung(du.get("rung", 0.3) * (1.0 if manh else 0.6))
	den_chop(p + Vector3(0, 1.2, 0.6), mau, 7.0 if manh else 4.0, 0.45)
	if manh and du.get("chop", 0.0) > 0.0:
		chop_man(mau, du.chop)
	if manh and du.get("dung", 0.0) > 0.0:
		dung_hinh(du.dung)


## Đèn sáng bùng lên rồi tắt dần.
func den_chop(p: Vector3, mau: Color, luc: float, giay: float) -> void:
	var den := OmniLight3D.new()
	den.light_color = mau
	den.light_energy = luc
	den.omni_range = 6.0
	den.position = p
	add_child(den)
	var tw := den.create_tween()
	tw.tween_property(den, "light_energy", 0.0, giay)
	tw.tween_callback(den.queue_free)


## Màn hình chớp một lớp màu rồi tan (cộng sáng, không che hình).
func chop_man(mau: Color, luc: float) -> void:
	if _man_chop == null:
		var lop := CanvasLayer.new()
		lop.layer = 5
		add_child(lop)
		_man_chop = ColorRect.new()
		_man_chop.set_anchors_preset(Control.PRESET_FULL_RECT)
		_man_chop.mouse_filter = Control.MOUSE_FILTER_IGNORE
		var vl := CanvasItemMaterial.new()
		vl.blend_mode = CanvasItemMaterial.BLEND_MODE_ADD
		_man_chop.material = vl
		lop.add_child(_man_chop)
	_man_chop.color = Color(mau, clampf(luc, 0.0, 1.0))
	var tw := _man_chop.create_tween()
	tw.tween_property(_man_chop, "color:a", 0.0, 0.35).set_ease(Tween.EASE_OUT).set_trans(Tween.TRANS_QUAD)


## Dừng hình (hit-stop): cả game gần như đứng lại trong chừng ấy giây thật.
func dung_hinh(giay: float) -> void:
	if Engine.time_scale < 1.0:
		return
	Engine.time_scale = 0.05
	await get_tree().create_timer(giay, true, false, true).timeout
	Engine.time_scale = 1.0


## Một nhát của chiêu vũ khí (du_lieu.gd "chuoi", người múa ở nhan_vat.gd _kn_chuoi). Trả về số con trúng.
## b: sat (phần sát thương chiêu), vung ("quat" quạt trước mặt, "tron" quanh người, "dat" vùng tròn trước mặt
##    cách 1.5 m kèm sóng đất), tam (bán kính), day (lực đẩy), nga (đánh ngã), khi (1/2: đao khí lửa bay ra,
##    khi_sat phần sát thương), sang (đèn), rung, chop (chớp màn hình 0..1), dung (giây dừng hình cả cảnh khi trúng).
const HOA_AN := preload("res://chien_dau/hoa_an.gd")
const AN_HE := preload("res://chien_dau/an_he.gd")   # ấn của Kim, Mộc, Thủy, Thổ


func kn_buoc(ai: CharacterBody3D, id: String, bac: int, b: Dictionary) -> int:
	var du: Dictionary = KN.CHIEU[id]
	var n: Vector3 = ai.ngam
	var sat: float = ai.sat_thuong * KN.theo_bac(du.get("sat", 1.0), bac) * b.get("sat", 1.0)
	var hu: Dictionary = du.get("hieu_ung", {})
	var mau: Color = du.get("mau", Color.WHITE)
	var he: String = du.get("he", "hoa")   # hệ của chiêu: Hỏa dùng Hỏa ấn + cột lửa, hệ khác dùng ấn và cột của hệ đó (_no_an_he, cot_he)
	var lua: bool = he == "hoa"
	var vung: String = b.get("vung", "quat")
	var tam: float = b.get("tam", 2.6)
	var giua: Vector3 = ai.position + (n * 1.5 if vung == "dat" else Vector3.ZERO)
	# "xa": đánh từ xa, vùng tròn bán kính tam quanh con đang nhắm (người đứng yên); hướng bắn quay về phía nó
	if vung == "xa" or b.get("nham", false):
		var dc: Vector3 = ai._dich_chieu()
		var vd: Vector3 = dc - ai.position
		vd.y = 0.0
		if vd.length() > 0.5:
			n = vd.normalized()
		if vung == "xa":
			giua = dc
	giua.y = 0.0
	var trung := 0
	# Lốc xoáy cuốn quái quanh người vào gần (hut = mét mỗi nhát)
	if b.has("hut"):
		for q: Node3D in get_tree().get_nodes_in_group("quai"):
			var vh: Vector3 = ai.position - q.position
			vh.y = 0.0
			if q.con_song() and vh.length() < tam + 2.0 and vh.length() > 1.0:
				q.position += vh.normalized() * minf(b.hut, vh.length() - 1.0)
	var no_lon := false
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		if not q.con_song() or vung == "khong":   # khong: bước này không chém trúng ai (chỉ ném tiêu / bật buff)
			continue
		var v: Vector3 = q.position - ai.position
		v.y = 0.0
		var xa := v.length()
		if vung == "dat" or vung == "xa":
			var w: Vector3 = q.position - giua
			w.y = 0.0
			if w.length() > tam:
				continue
		elif vung == "thang":
			# đường thẳng dài trước mặt (giáo đâm xuyên, rìu bổ nứt đất): dài tam, rộng mỗi bên "rong"
			var doc: float = v.dot(n)
			if doc < -0.5 or doc > tam or absf(v.dot(Vector3(-n.z, 0, n.x))) > b.get("rong", 1.1):
				continue
		elif vung == "duong":
			# dọc đường vừa lướt xuyên qua (từ ai.kn_goc tới chỗ đứng)
			if _cach_doan(q.position, ai.kn_goc, ai.position) > tam:
				continue
		elif xa > tam or (vung == "quat" and xa > 1.0 and v.normalized().dot(n) < 0.2):
			continue
		var h: Vector3 = (n + v.normalized()).normalized() if xa > 0.1 else n
		var luong: float = sat * randf_range(0.9, 1.15)
		if q.cao > 0.1:
			luong *= b.get("khong_trung", 1.0)   # đòn truy kích quái đang bị hất trên không
		# Kích nổ Hỏa ấn: mỗi tầng thêm no_an phần sát thương, nổ lửa tại chỗ
		var so_an: int = lay_an(q, he) if b.has("no_an") else 0
		if so_an > 0:
			luong *= 1.0 + b.no_an * so_an
			if lua:
				_no_an(q.position, so_an, mau)
			else:
				_no_an_he(q, he, so_an, bac)
			no_lon = no_lon or so_an >= 2
		if q.trung_don(luong, h * b.get("day", 8.0), b.get("nga", false)):
			gay_hieu_ung(q, hu, bac)
			if b.has("an") and q.con_song():
				gan_an(q, he, b.an)
			if b.has("hat"):
				q.hat_tung(b.hat)   # chém hất tung lên trời
			# tia lửa bắn ra chỗ lưỡi đao chạm
			no(Vector3(q.position.x, 0.75, q.position.z + 0.2), b.get("tia", 0.45), mau, 1.0)
			if b.has("muc_quai"):   # nét mực chém ngang người con trúng (chém xong mới hiện vết)
				vet_dao(ai, b.muc_quai, q.position)
			if b.has("bep"):   # đòn đao nặng: quái bị ép bẹp, giật lùi theo hướng chém
				q.bep(b.bep, n.x if absf(n.x) > 0.05 else 1.0)
			trung += 1
	# Lửa của đòn: cột lửa vút lên trước mặt (cot), vòng cột lửa quanh chỗ bổ (cot_vong), đường lửa cháy (vet_lua)
	# (class Kim Kiếm: thay cột lửa bằng kiếm khí vàng từ trời cắm xuống)
	if b.get("cot", 0) > 0:
		for i in int(b.cot):
			var pc: Vector3 = ai.position + n * (1.0 + i * 0.85)
			if not lua:
				get_tree().create_timer(i * 0.05, false, true).timeout.connect(func() -> void: cot_he(pc, he, 0.9))
				continue
			get_tree().create_timer(i * 0.05, false, true).timeout.connect(
				func() -> void: hieu_ung_dat("hoa_dai_dao_k_cot", 4, 4, 16, 72, 112, Vector2(36, 100), pc, 22.0, randf() < 0.5, 1.25))
	if b.get("cot_vong", 0) > 0:
		var so_cot: int = b.cot_vong
		for i in so_cot:
			var g := TAU * i / so_cot + 0.3
			var pv: Vector3 = giua + Vector3(cos(g) * tam * 0.75, 0, sin(g) * tam * 0.55)
			if not lua:
				get_tree().create_timer(b.get("tre_cot", 0.04) + (i % 2) * 0.06, false, true).timeout.connect(func() -> void: cot_he(pv, he, 0.85))
				continue
			get_tree().create_timer(b.get("tre_cot", 0.04) + (i % 2) * 0.06, false, true).timeout.connect(
				func() -> void: hieu_ung_dat("hoa_dai_dao_k_cot", 4, 4, 16, 72, 112, Vector2(36, 100), pv, 20.0, i % 2 == 0, 1.25))
	if b.get("vet_lua", 0.0) > 0.0:
		dai_lua(ai.kn_goc, ai.position, sat * b.vet_lua, b.get("gio_lua", 3.0), hu, bac)
	if no_lon:
		rung(0.5)
	# Đòn kết chuỗi đỉnh của class Đao Hỏa
	if b.get("ket", false) and ai.lien_du():
		ai.chuoi_lien.clear()
		_ket_lien_hoan(ai, mau, he, b.get("ket_ten", ""), giua if vung == "xa" else ai.position)
	if b.get("khi", 0) > 0:
		var kk := ban_kiem_khi(ai.position + n * 0.8, n, b.khi, sat * b.get("khi_sat", 0.5), b.get("anh_khi", "hoa_khi"))
		kk.hu = hu
		kk.bac = bac
		kk.an = b.get("an_khi", 0)
		kk.he_an = he
		kk.hat = b.get("hat_khi", 0.0)
		kk.tam_xa = b.get("khi_xa", kk.tam_xa)
		for i in b.get("khi_them", 0):   # thêm lưỡi kiếm khí xoè hai bên
			var lech: float = (0.22 if i % 2 == 0 else -0.22) * (1 + i / 2)
			var k2 := ban_kiem_khi(ai.position + n * 0.8, n.rotated(Vector3.UP, lech), 1, sat * b.get("khi_sat", 0.5) * 0.6, b.get("anh_khi", "hoa_khi"))
			k2.hu = hu
			k2.bac = bac
			k2.an = b.get("an_khi", 0)
			k2.he_an = he
			k2.tam_xa = b.get("khi_xa", k2.tam_xa)
	# Ngự kiếm: kiếm khí vàng bay vòng quanh người rồi tự tìm quái lao tới, trúng thì gắn Kiếm ấn
	if KN.theo_bac(b.get("phi", 0), bac) > 0:
		var so_phi: int = KN.theo_bac(b.phi, bac)
		for i in so_phi:
			var pk := phi_kiem(ai, i, so_phi, b.get("cho_phi", 0.35) + i * 0.06, sat * b.get("phi_sat", 0.35), n)
			pk.an = b.get("an", 0)
			pk.he_an = he
			pk.hu = hu
			pk.bac = bac
	# Kiếm trận: kiếm khí vàng từ trời cắm xuống thành vòng quanh người
	if b.get("tran_kiem", 0) > 0:
		var so_tk: int = b.tran_kiem
		for vg in 2:
			for i in so_tk:
				var g := TAU * i / so_tk + vg * 0.35
				var r := tam * (0.55 + 0.4 * vg)
				var pt: Vector3 = giua + Vector3(cos(g) * r, 0, sin(g) * r * 0.7)
				pt.y = 0.0
				get_tree().create_timer(0.03 * i + 0.1 * vg, false, true).timeout.connect(func() -> void: cot_he(pt, he, 1.0))
	if b.get("buff", false):
		ai.nhan_buff(id, bac)
	# Hộ thân: màn nước bọc quanh người một lúc, đẩy lùi và làm chậm con nào áp sát (chien_dau/thuy_ho_than.gd)
	if b.has("ho_than"):
		var ht := preload("res://chien_dau/thuy_ho_than.gd").new()
		ht.tran = self
		ht.nguoi = ai
		ht.giay = KN.theo_bac(b.ho_than.get("giay", 5.0), bac)
		ht.r = b.ho_than.get("r", 2.8)
		ht.sat = sat * b.ho_than.get("sat", 0.15)
		var cu := ai.get_node_or_null("ThuyHoThan")
		if cu:
			cu.queue_free()
			cu.name = "ThuyHoThanCu"
		ht.name = "ThuyHoThan"
		ai.add_child(ht)
	# Phi tiêu ném ra từ tay: so mũi, xoe hình quạt rong (radian; >= 6 là tỏa đủ vòng quanh người)
	if b.has("tieu"):
		var tieu: Dictionary = b.tieu
		var so: int = tieu.get("so", 0)
		if so <= 0:
			so = KN.theo_bac(du.get("so", 1), bac)   # theo số mũi của chiêu ở bậc này
		var rong: float = tieu.get("rong", 0.0)
		var anh_tieu: String = tieu.get("anh", "tieu_bay")   # phi tiêu lửa vẽ theo nét game (như đòn J phái phi tiêu)
		var lech: float = tieu.get("lech", 0.0)
		for i in so:
			var g: float = lech + (0.0 if so == 1 else (TAU * i / so if rong >= 6.0 else lerpf(-rong * 0.5, rong * 0.5, float(i) / (so - 1))))
			ban_ten(ai.position + n * 0.5, n.rotated(Vector3.UP, g), sat, {"anh": anh_tieu, "mau": mau,
				"hieu_ung": hu, "bac": bac, "tam_xa": tieu.get("tam_xa", 10.0), "co": tieu.get("co", Vector2(2.0, 0.67)),
				"khung": tieu.get("khung", 0), "vfx_no": tieu.get("vfx_no", {}), "co_no": tieu.get("co_no", 0.5),
				"xuyen": tieu.get("xuyen", false), "nga": b.get("nga", false)})
	# Phi tiêu bốn cánh của chính nhân vật: ném ra xoay tít rồi bay về tay (nhân vật khác thì phóng phi tiêu lửa lớn)
	if b.has("tieu4") and (ai.tieu4 or not b.tieu4.get("rieng", false)):   # rieng: chỉ phái phi tiêu bốn cánh
		var t4: Dictionary = b.tieu4
		var so4: int = KN.theo_bac(t4.get("so", 1), bac)
		for i in so4:
			var k4 := {"sat": sat, "hieu_ung": hu, "bac": bac, "nga": b.get("nga", false), "thu": i, "so_cung": so4}
			for kk: String in t4:
				if kk != "so":
					k4[kk] = KN.theo_bac(t4[kk], bac)
			if t4.get("nham", false):   # bay tới đúng chỗ con đang nhắm (Phần Tâm cắm đất)
				k4.dich_dat = ai._dich_chieu()
			k4.erase("nham")
			k4.erase("rieng")
			nem_tieu4(ai.position + n * 0.6, n.rotated(Vector3.UP, TAU * i / so4), k4)
	# Mưa phi tiêu trút xuống chỗ con đang nhắm
	if b.has("mua"):
		tha_kiem(ai._dich_chieu(), sat, "tieu", hu, bac, b.mua, false)
	# Đòn riêng có sẵn của từng phái (giáo vàng, mưa tên, rồng nước, cọc đá, sóng âm ...): b.goi = [{ham, sat, tre, ...}]
	for g: Dictionary in b.get("goi", []):
		_goi_ham(ai, g, sat, hu, bac, n)
	if b.has("cung"):
		vet_dao(ai, b.cung)
	if b.get("bui", false):
		bui_gio(ai.kn_goc, ai.position)
	if vung == "dat" and b.get("cot_vong", 0) == 0:   # có vòng cột lửa thì thôi sóng đất trắng, cho đúng chất lửa
		song_dat(giua, b.get("co_song", 1.2))
	rung(b.get("rung", 0.2))
	den_chop(ai.position + n * 1.0 + Vector3(0, 1.2, 0.5), mau, b.get("sang", 4.0), 0.3)
	if trung > 0 and b.has("cung"):
		var cg: Dictionary = b.cung
		var hr := Vector2(signf(n.x) if absf(n.x) > 0.05 else 1.0, 0.0) if cg.get("dep", 1.0) < 0.7 else Vector2(0.0, 1.0 if cg.get("nguoc", false) else -1.0)
		rung_huong(b.get("rung", 0.3) * 0.5, hr)
	if trung > 0 or vung == "khong":
		if trung > 0:
			ai.them_kiem_khi(ai.kiem_khi_chem * mini(trung, 3))
		if b.get("chop", 0.0) > 0.0:
			chop_man(mau, b.chop)
		if b.get("dung", 0.0) > 0.0:
			dung_hinh(b.dung)
	return trung

# ---------------- Class Đao Hỏa: Hỏa ấn, đường lửa, liên hoàn ----------------

## Khoảng cách từ điểm p tới đoạn a-b trên mặt đất.
func _cach_doan(p: Vector3, a: Vector3, b: Vector3) -> float:
	p.y = 0.0
	a.y = 0.0
	b.y = 0.0
	var ab := b - a
	var u := 0.0 if ab.length_squared() < 0.0001 else clampf((p - a).dot(ab) / ab.length_squared(), 0.0, 1.0)
	return p.distance_to(a + ab * u)


## Hỏa ấn nổ trên một con: cột lửa bùng lên to theo số tầng.
func _no_an(cho: Vector3, so_an: int, mau: Color) -> void:
	cho.y = 0.0
	var s := hieu_ung_dat("hoa_dai_dao_k_cot", 4, 4, 16, 72, 112, Vector2(36, 100), cho, 22.0, randf() < 0.5, 1.3)
	s.scale *= 0.8 + 0.25 * so_an
	no(cho + Vector3(0, 0.9, 0.2), 0.6 + 0.3 * so_an, mau, 1.0)
	den_chop(cho + Vector3(0, 1.2, 0.6), mau, 3.0 + so_an * 2.0, 0.35)
	hien_so(cho + Vector3(0, 2.6, 0), "Hỏa ấn ×%d" % so_an, Color(1.0, 0.55, 0.2), 0.9 + 0.1 * so_an)


## Đường lửa cháy trên đất từ a tới b trong giay giây: quái đứng trong đó mất máu mỗi 0.5 giây và bị đốt.
func dai_lua(a: Vector3, b: Vector3, sat_nhip: float, giay: float, hu := {}, bac := 1) -> void:
	a.y = 0.0
	b.y = 0.0
	var dai := a.distance_to(b)
	var so := maxi(int(dai / 0.5), 1)
	var ds: Array[Sprite3D] = []
	for i in so + 1:
		var p := a.lerp(b, float(i) / so) + Vector3(randf_range(-0.12, 0.12), 0, randf_range(-0.08, 0.08))
		var s := DUNG_HINH.tao("tieu4_dat", 16, 1, false)
		s.material_override.set_shader_parameter("phat", 1.15)
		s.position = Vector3(p.x, 15 * 0.04375, p.z)
		s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
		s.frame = (i * 5) % 16
		add_child(s)
		ds.append(s)
	var t := 0.0
	var nhip := 0.0
	while t < giay:
		await get_tree().process_frame
		var dt := get_process_delta_time()
		t += dt
		nhip -= dt
		for i in ds.size():
			ds[i].frame = int(t * 20.0 + i * 5) % 16
			if t > giay - 0.5:
				ds[i].scale = Vector3(0.88, 1.05, 1.0) * maxf((giay - t) / 0.5, 0.05)
		if nhip <= 0.0:
			nhip = 0.5
			for q: Node3D in get_tree().get_nodes_in_group("quai"):
				if q.con_song() and _cach_doan(q.position, a, b) < 0.8:
					if q.trung_don(sat_nhip * randf_range(0.9, 1.1), Vector3.ZERO, false):
						gay_hieu_ung(q, hu, bac)
	for s in ds:
		s.queue_free()


## Chữ "Liên hoàn ×n" bật lên trên đầu người, càng cao càng đỏ và to.
func hien_lien_hoan(ai: Node3D, so: int) -> void:
	var mau := Color(1.0, 0.85, 0.35).lerp(Color(1.0, 0.3, 0.15), clampf((so - 2) / 4.0, 0.0, 1.0))
	hien_so(ai.position + Vector3(0, 3.4, 0), "Liên hoàn ×%d" % so, mau, 1.1 + 0.12 * mini(so, 6))
	rung(0.08 + 0.03 * so)


## Gắn / lấy ấn của hệ he trên quái q (Hỏa: hoa_an.gd, hệ khác: an_he.gd).
func gan_an(q: Node3D, he: String, n: int) -> void:
	if he == "hoa":
		HOA_AN.gan(q, n)
	else:
		AN_HE.gan(q, he, n)


func lay_an(q: Node3D, he: String) -> int:
	return HOA_AN.lay(q) if he == "hoa" else AN_HE.lay(q, he)


const TEN_AN := {"kim": "Kiếm ấn", "moc": "Mộc ấn", "thuy": "Thủy ấn", "tho": "Thổ ấn"}
const MAU_AN := {"kim": Color(1.0, 0.88, 0.4), "moc": Color(0.55, 1.0, 0.4), "thuy": Color(0.5, 0.85, 1.0), "tho": Color(1.0, 0.78, 0.4)}


## Ấn các hệ nổ trên một con, mỗi tầng mạnh thêm:
##   Kim: nhát chém vàng bắt chéo, chảy máu nặng.  Mộc: rễ cây trồi lên trói chân, trúng độc, người hút máu.
##   Thủy: cột nước phụt lên, đóng băng.           Thổ: cọc đá đâm lên hất tung, choáng.
func _no_an_he(q: Node3D, he: String, so_an: int, bac: int) -> void:
	var cho: Vector3 = q.position
	cho.y = 0.0
	var mau_an: Color = MAU_AN.get(he, Color.WHITE)
	hien_so(cho + Vector3(0, 2.6, 0), "%s ×%d" % [TEN_AN.get(he, "Ấn"), so_an], mau_an, 0.9 + 0.1 * so_an)
	den_chop(cho + Vector3(0, 1.2, 0.6), mau_an, 3.0 + so_an * 2.0, 0.35)
	if he == "kim":
		_no_kiem_an(q, so_an, bac)
		return
	if not q.con_song():
		return
	match he:
		"moc":
			_re_cay(cho, randf() < 0.5)
			day_leo(q, 1.2 + 0.5 * so_an)
			q.troi_chan(1.0 + 0.5 * so_an)
			q.gay_hieu_ung("doc", 4.0, (3 + bac) * so_an)
			if nguoi:
				nguoi.hoi_mau((2.0 + bac) * so_an)
			no(cho + Vector3(0, 0.8, 0.2), 0.5 + 0.2 * so_an, mau_no("moc"))
		"thuy":
			cot_he(cho, "thuy", 0.8 + 0.15 * so_an)
			q.gay_hieu_ung("dong_bang", 0.8 + 0.5 * so_an, 0.0)
			no(cho + Vector3(0, 0.8, 0.2), 0.5 + 0.2 * so_an, mau_no("thuy"))
		"tho":
			_coc_da(cho, 0.8 + 0.15 * so_an, randf() < 0.5)
			q.gay_hieu_ung("choang", 0.8 + 0.4 * so_an, 0.0)
			q.hat_tung(6.0 + 2.0 * so_an)
			no(cho + Vector3(0, 0.8, 0.2), 0.5 + 0.2 * so_an, mau_no("tho"))


## Cột của hệ trồi lên ở p (thay cột lửa): Kim kiếm vàng từ trời cắm xuống, Mộc rễ cây, Thủy cột nước, Thổ cọc đá.
func cot_he(p: Vector3, he: String, co := 1.0) -> void:
	p.y = 0.0
	match he:
		"kim":
			kiem_cam(p, co)
		"moc":
			var s := hieu_ung_dat("moc_gay_k_re", 4, 5, 18, 103, 65, Vector2(51, 47), p, 18.0, randf() < 0.5, 1.15)
			s.scale *= 0.75 * co
			rung(0.05)
		"thuy":
			var s := DUNG_HINH.tao("thuy_cot", 30, 1, false)
			s.material_override.set_shader_parameter("phat", 0.75)
			s.scale *= 0.62 * co
			s.position = p + Vector3(0, 67.5 * 0.04375 * 0.62 * co, 0.05)
			s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
			add_child(s)
			var tw := s.create_tween()
			tw.tween_property(s, "frame", 29, 30.0 / 26.0).from(0)
			tw.tween_callback(s.queue_free)
			rung(0.05)
		"tho":
			_coc_da(p, 0.85 * co, randf() < 0.5)
		_:
			hieu_ung_dat("hoa_dai_dao_k_cot", 4, 4, 16, 72, 112, Vector2(36, 100), p, 20.0, randf() < 0.5, 1.25)


## Kiếm ấn nổ (Kim): các nhát chém vàng bắt chéo cứa qua người nó, nổ vàng, mỗi tầng thêm một nhát, chảy máu nặng.
func _no_kiem_an(q: Node3D, so_an: int, bac: int) -> void:
	var cho: Vector3 = q.position
	cho.y = 0.0
	for i in so_an:
		var xoay: float = [35.0, -35.0, 80.0][i % 3]
		get_tree().create_timer(i * 0.05, false, true).timeout.connect(func() -> void: _nhat_vang(cho, xoay, 0.7 + 0.12 * so_an))
	no_vang(cho + Vector3(0, 0.9, 0.2), 0.55 + 0.2 * so_an)
	if q.con_song():
		q.gay_hieu_ung("chay_mau", 4.0, (3 + bac) * so_an)


## Một nhát chém vàng sáng (vệt thép lưỡi kiếm + vệt mực vàng) cứa ngang qua chỗ cho.
func _nhat_vang(cho: Vector3, xoay: float, co: float) -> void:
	for anh: String in ["vet_dao_thep", "vet_kiem_muc"]:
		var so := 4 if anh == "vet_dao_thep" else 6
		var s := DUNG_HINH.tao(anh, so, 1, false)
		s.material_override.set_shader_parameter("phat", 1.4)
		s.flip_h = randf() < 0.5
		s.scale = Vector3(0.88 * co, 1.05 * co * 0.45, 1.0)
		s.rotation.z = deg_to_rad(xoay)
		s.position = cho + Vector3(0, 0.95, 0.3)
		s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
		add_child(s)
		var tw := s.create_tween()
		tw.tween_property(s, "frame", so - 1, 0.16).from(0)
		tw.tween_callback(s.queue_free)


## Kiếm khí vàng từ trời cắm phập xuống đất ở cho (thay cột lửa cho class Kim Kiếm): rơi, nổ vàng, rung nhẹ.
func kiem_cam(cho: Vector3, co := 1.0) -> void:
	cho.y = 0.0
	var s := DUNG_HINH.tao("kim_kiem_lon", 1, 1, false)
	s.material_override.set_shader_parameter("phat", 1.3)
	s.scale *= 0.55 * co
	var y := s.texture.get_height() * 0.5 * 0.0416667 * 1.05 * 0.55 * co - 0.35
	s.position = cho + Vector3(0, y + 7.0, 0.05)
	s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	add_child(s)
	var co_goc := s.scale
	s.scale.y *= 1.6
	var tw := s.create_tween()
	tw.tween_property(s, "position:y", y, 0.11).set_ease(Tween.EASE_IN).set_trans(Tween.TRANS_CUBIC)
	tw.tween_callback(func() -> void:
		no_vang(cho + Vector3(0, 0.3, 0.1), 0.45 * co)
		rung(0.06))
	tw.tween_property(s, "scale", co_goc, 0.12).set_ease(Tween.EASE_OUT).set_trans(Tween.TRANS_BACK)
	tw.tween_interval(0.35)
	tw.tween_method(DUNG_HINH.chinh.bind(s.material_override, "tan"), 0.0, 1.0, 0.3)
	tw.tween_callback(s.queue_free)


## Kết chuỗi đỉnh: màn hình chớp lửa, cả cảnh khựng lại, vòng cột lửa lớn quanh người và chữ kết.
## (Kim Kiếm: hai vòng kiếm khí vàng cắm xuống quanh người, chữ "THIÊN KIẾM LIÊN HOÀN!")
func _ket_lien_hoan(ai: Node3D, mau: Color, he := "hoa", ten_ket := "", cho_ket := Vector3.INF) -> void:
	chop_man(mau, 0.55)
	dung_hinh(0.14)
	rung(1.0)
	var cho: Vector3 = ai.position if cho_ket == Vector3.INF else cho_ket   # chiêu đánh xa: nổ quanh chỗ địch
	cho.y = 0.0
	if he != "hoa":
		for vong in 2:
			var r := 2.2 + vong * 1.6
			var so := 8 + vong * 4
			for i in so:
				var g := TAU * i / so + vong * 0.3
				var p := cho + Vector3(cos(g) * r, 0, sin(g) * r * 0.7)
				get_tree().create_timer(0.08 + vong * 0.12 + i * 0.015, false, true).timeout.connect(func() -> void: cot_he(p, he, 1.1))
		var mau_ket: Color = MAU_AN.get(he, mau)
		den_chop(cho + Vector3(0, 2.0, 0.8), mau_ket, 10.0, 0.8)
		hien_so(cho + Vector3(0, 4.2, 0), ten_ket if ten_ket != "" else "LIÊN HOÀN!", mau_ket, 1.9)
		return
	for vong in 2:
		var r := 2.2 + vong * 1.6
		var so := 8 + vong * 4
		for i in so:
			var g := TAU * i / so + vong * 0.3
			var p := cho + Vector3(cos(g) * r, 0, sin(g) * r * 0.7)
			get_tree().create_timer(0.08 + vong * 0.12, false, true).timeout.connect(
				func() -> void: hieu_ung_dat("hoa_dai_dao_k_cot", 4, 4, 16, 72, 112, Vector2(36, 100), p, 20.0, i % 2 == 0, 1.3))
	den_chop(cho + Vector3(0, 2.0, 0.8), mau, 10.0, 0.8)
	hien_so(cho + Vector3(0, 4.2, 0), "VẠN HỎA LIÊN HOÀN!" if ai.tieu4 else "HỎA LONG LIÊN HOÀN!", Color(1.0, 0.45, 0.15), 1.9)


# ---------------- Trình bày kiếm hiệp: khoảng lặng, bụi gió ----------------

var _man_lang: ColorRect


## Khoảng lặng trước nhát quyết định: cảnh tối lại, quái chậm hẳn, giay giây sau mới bừng lại.
func khoang_lang(giay: float) -> void:
	# Chỉ giữ nhịp chậm lại; không còn tối màn (chủ dự án bỏ phần chớp tối).
	cham_kn = maxf(cham_kn, giay + 0.1)


## Bụi gió cuốn lên dọc đường lướt (a tới b) và quanh chân.
func bui_gio(a: Vector3, b: Vector3) -> void:
	a.y = 0.0
	b.y = 0.0
	var so := maxi(int(a.distance_to(b) / 0.6), 2)
	for i in so + 1:
		var p := a.lerp(b, float(i) / so) + Vector3(randf_range(-0.2, 0.2), 0.15, randf_range(-0.1, 0.1))
		get_tree().create_timer(i * 0.02, false, true).timeout.connect(
			func() -> void: no(p, randf_range(0.35, 0.55), Color(0.78, 0.72, 0.62), 1.0))

## Gọi một đòn có sẵn của phái từ bước chiêu (khóa "goi" trong chuoi). g: ham (tên đòn), sat (phần sát thương của bước),
## tre (giây chờ), so (số lần), lech (độ lệch hướng, radian), và các tham số riêng của từng đòn.
func _goi_ham(ai: CharacterBody3D, g: Dictionary, sat: float, hu: Dictionary, bac: int, n: Vector3) -> void:
	var tre: float = g.get("tre", 0.0)
	if tre > 0.0:
		await get_tree().create_timer(tre, false, true).timeout
	if not is_instance_valid(ai):
		return
	var s2: float = sat * g.get("sat", 0.5)
	var dich: Vector3 = ai._dich_chieu()
	# nhắm về phía địch (sau cú lướt xuyên, người đã ở bên kia hàng quái, mặt quay đi)
	var vd := dich - ai.position
	vd.y = 0.0
	var h0: Vector3 = vd.normalized() if vd.length() > 0.8 else n
	var h: Vector3 = h0.rotated(Vector3.UP, g.get("lech", 0.0))
	var so: int = g.get("so", 1)
	for i in so:
		if i > 0:
			await get_tree().create_timer(g.get("cach", 0.07), false, true).timeout
			if not is_instance_valid(ai):
				return
		var hi: Vector3 = h if so == 1 else h.rotated(Vector3.UP, lerpf(-g.get("rong", 0.0) * 0.5, g.get("rong", 0.0) * 0.5, float(i) / (so - 1)))
		match String(g.ham):
			"giao_ao":   # bóng giáo vàng đâm tới phía trước
				bong_giao_ao(ai.position, hi)
				dam_vung(ai.position, hi, 3.2, 0.9, s2)
			"giao_vang":   # cây giáo vàng khổng lồ bay xuyên hàng quái
				phong_giao_vang(ai.position, hi, s2)
			"dam_vung":
				dam_vung(ai.position, hi, g.get("dai", 4.0), g.get("rong_dam", 1.0), s2)
			"pha_lam":   # mũi tên xanh khổng lồ từ trời cắm xuống chỗ địch
				pha_lam_tien(dich, s2)
			"moc_linh":   # cột sáng xanh và hai vòng rễ cây quanh chỗ đứng
				moc_linh_tran(ai.position if g.get("tai_cho", true) else dich, s2)
			"thuy_lao":   # bong bóng nước nhốt quái
				thuy_lao(ai.position, hi, s2)
			"bang_phong":   # lốc nước băng lướt tới
				bang_phong_toan(ai.position, hi, s2)
			"thuy_long":   # rồng nước bay từ đầu trượng
				var mat := "trai" if absf(hi.x) >= absf(hi.z) else ("xuong" if hi.z > 0.0 else "len")
				tha_thuy_long(ai.position + hi * 0.6, hi, mat, hi.x > 0.0, s2)
			"cot_nuoc":
				cot_nuoc(dich, s2)
			"khai_son":   # đất nứt, cọc đá trồi lên chạy xa
				khai_son_phu(ai.position, hi, s2)
			"giao_keo":   # phóng giáo xuyên hàng rồi giật về, kéo cả hàng quái tới trước mặt, hất lên
				giao_keo(ai, hi, s2, hu, bac, g.get("xa", 10.0))
			"phi_phu":   # ném rìu xoay tít bay ra rồi quay về tay, lượt đi lượt về đều chém
				ban_song_am(ai.position + hi * 0.8, hi, s2, {"anh": "tho_riu_phi", "cot": 4, "hang": 2, "so": 8, "fps_hinh": 30.0,
					"toc": 14.0, "tam_xa": g.get("xa", 8.0), "ban_kinh": 1.1, "cao": 1.0, "xuyen": true, "day": 6.0, "ve": true,
					"mau": Color(0.95, 0.75, 0.4), "co": 0.75, "hu": hu, "bac": bac, "an": 1, "he_an": "tho"})
				vong_chan_tho(ai.position + hi * 0.8)
			"gai_dat":   # hàng gai đất chạy thẳng
				gai_dat_tho(ai.position + hi * 0.9, hi, s2, g.get("xa", 9.0))
			"song_am":   # sóng âm của đàn tranh
				var kieu := {"anh": "tho_dan_song_nu" if ai.dan_tranh == "nu" else "tho_dan_song_nam", "toc": 17.0, "tam_xa": 9.5, "ban_kinh": 0.9}
				ban_song_am(ai.position + hi * 0.6, hi, s2, kieu.merged(g.get("kieu", {}), true))
			"song_lon":   # bức sóng âm lớn cày đất
				song_lon_tho(ai.position, hi, s2)
			"thien_am":   # cột sóng âm giáng xuống chỗ địch
				thien_am_pha(dich, s2)
			"mua":   # mưa vật rơi (ten, kiem, tho ...) xuống chỗ địch
				tha_kiem(dich, s2, g.get("loai", "ten"), hu, bac, g.get("bk", 2.7), false)
			"ten":   # mũi tên của cung thủ
				ban_ten(ai.position + hi * 0.6, hi, s2, ai.kieu_dan.merged(g.get("kieu", {}), true).merged({"hieu_ung": hu, "bac": bac}, true))
