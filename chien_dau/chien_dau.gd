extends Node3D
## Trận đánh: thả quái, rung máy quay, số sát thương, chiêu kiếm, thanh máu.

@export var nguoi: CharacterBody3D
@export var may_quay: Camera3D
## Giây chờ trước khi con quái khác mọc lại.
var nhip_ham := 0.0        # đồng hồ chung cho giáp trống đâm cùng nhịp
var nhip_trung := -9.0     # lần gần nhất cả hàng đâm trúng người
var moi_vao := true          # đang thả lứa quái đầu lúc vào map
@export var hoi_sinh := 8.0
## Bản đồ trong thành (chợ, phố, cung điện) tắt đi: không thả quái.
@export var co_quai := true
## Chỗ thả quỷ nhỏ riêng của map (x, y, z); để trống thì thả như Kinh Thành.
@export var tha_rieng: PackedVector3Array = []
## Loài thả ở từng chỗ trong tha_rieng (khóa của quai.gd LOAI); thiếu thì là "ma".
@export var tha_loai: PackedStringArray = []
@export var cho_dau: PackedVector3Array = []      # chỗ chim đậu trên cao (tổ, tảng đá): x, cao hơn mặt đất bao nhiêu, z
## Các vùng quái, mỗi vùng 5 số: x, z, bán kính x, bán kính z, góc nghiêng (độ). Quái đứng trong vùng nào thì thuộc vùng đó:
## người bước vào mới đánh, người ra thì về chỗ. Số liệu ở tools/vung_quai.py, tự gắn vào cảnh khi dựng map.
@export var vung_quai: PackedFloat32Array = []
## Vùng mà loài có `kieng` không dám bước vào (vòng cát cháy): Vector4(x, z, bán kính x, bán kính z).
@export var vung_kieng: Array[Vector4] = []
## Vật to giữa sân mà quái phải đi vòng (trụ trấn): Vector4(x, z, bán kính x, bán kính z), tính cả chỗ cho thân quái lọt qua.
@export var vat_giua: Array[Vector4] = []
## Chỗ có đồ để loài có `luc` cúi lục (xe hàng gãy).
@export var cho_luc := Vector3.ZERO

const QUAI := preload("res://chien_dau/quai.gd")
const DUNG_HINH := preload("res://chien_dau/dung_hinh.gd")
const BANG := preload("res://ui/hud/hud.gd")   # HUD mới (14/12); bảng cũ chien_dau/bang_mau.gd
const THA := [["ma", Vector3(-9, 0, -1.5)], ["khi", Vector3(9, 0, -1)], ["khi", Vector3(11, 0, 0.5)], ["coc", Vector3(7, 0, 7)], ["ma", Vector3(-13, 0, 3)]]

const GIO_ROI := 0.36  # từ lúc gọi tới lúc kiếm lớn chạm đất

const GIO_CHAM := 0.85  # né hoàn hảo làm quái chậm bao lâu

var cham := 0.0
var do_cham := 0.0     # 0..1, để màu và máy quay vào ra êm
var mau_canh := 1.1    # độ tươi màu gốc của cảnh
var fov_goc := 22.0
var moi_truong: Environment
var man: ColorRect
static var hat_khi: QuadMesh
var luc_rung := 0.0
var bang: Control
var quai_dang_danh: Node3D   # con vừa trúng đòn, HUD hiện thanh máu của nó
var gio_danh := 0.0
const DOT_DON := 0.4         # cả đàn đánh theo đợt: 2-3 con ra đòn trong bấy nhiêu giây rồi cả bọn nghỉ một nhịp, để người còn kịp né
var cho_don := 0.0           # bao lâu nữa thì tới đợt sau
var them_don := 0            # đợt này còn mấy con được ra đòn
var het_dot := 0.0
var bon: Array = []          # xem bon_danh()
var bon_khung := -1
var t_rung := 0.0


func _ready() -> void:
	nguoi.tran = self
	child_entered_tree.connect(func(x: Node) -> void: _dat_nen.call_deferred(x))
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
	# Cảnh không có WorldEnvironment thì bỏ qua phần nhạt màu lúc chậm, không crash
	if moi_truong:
		mau_canh = moi_truong.adjustment_saturation
	fov_goc = may_quay.fov
	var vong := preload("res://chien_dau/vong_ngam.gd").new()
	vong.nguoi = nguoi
	add_child(vong)
	bang = BANG.new()
	bang.nguoi = nguoi
	lop.add_child(bang)
	await get_tree().physics_frame
	await get_tree().physics_frame
	if co_quai and not tha_rieng.is_empty():
		for i in tha_rieng.size():
			_tha(tha_loai[i] if i < tha_loai.size() else "ma", tha_rieng[i])
		moi_vao = false
	elif co_quai:
		for q in THA:
			_tha(q[0], q[1])


## Viền vô hình ở mép nước sâu, tay vịn cầu (nhóm "ranh_nuoc"): cản chân người chứ không cản tầm nhìn, tia nước.
func mep_nuoc() -> Array[RID]:
	var ds: Array[RID] = []
	for n in get_tree().get_nodes_in_group("ranh_nuoc"):
		ds.append((n as CollisionObject3D).get_rid())
	return ds


var da_ha := {}            # loài đã bị hạ kể từ lần trùm chết gần nhất
var cho_goi := {}          # trùm còn chờ (loài có `doi`): loài -> chỗ đứng


## Trùm có `doi` chỉ xuất hiện khi mọi loài trong đó đã bị hạ.
func _con_cho(loai: String) -> bool:
	for l in QUAI.LOAI[loai].get("doi", []):
		if not da_ha.has(l):
			return true
	return false


func _goi_trum() -> void:
	for loai in cho_goi.keys():
		if not _con_cho(loai):
			var cho: Vector3 = cho_goi[loai]
			cho_goi.erase(loai)
			ChuyenCanh.bao(QUAI.LOAI[loai].get("loi_ra", ""))
			await get_tree().create_timer(1.6, false, true).timeout
			rung(0.5)
			no(cho + Vector3(0, 1.6, 0), 2.2)
			song_dat(cho, 1.6)
			_tha(loai, cho)


## mot_lan: quái riêng của nhiệm vụ, chết là thôi, không mọc lại.
func _tha(loai: String, cho: Vector3, mot_lan := false) -> Node3D:
	if not mot_lan and _con_cho(loai):
		cho_goi[loai] = cho
		return null
	var q := QUAI.new()
	q.loai = loai
	q.tran = self
	q.nguoi = nguoi
	if mot_lan:
		q.set_meta("mot_lan", true)      # quái của nhiệm vụ: không thuộc vùng nào, đuổi theo người như thường
	else:
		q.vung = _vung_cua(cho)
	q.position = cho if (QUAI.LOAI[loai].has("chui") or QUAI.LOAI[loai].has("gia_cay") or QUAI.LOAI[loai].has("loi") or cao_cho_dau(cho) > 0.0) else _cho_trong(cho)   # loài chui từ khe nứt thì nằm đúng chỗ khe
	add_child(q)
	return q


## Chỗ này là tổ hay tảng đá cho chim đậu thì cao hơn mặt đất bao nhiêu; không phải thì 0.
func cao_cho_dau(p: Vector3) -> float:
	for d in cho_dau:
		if Vector2(p.x - d.x, p.z - d.z).length() < 0.3:
			return d.y
	return 0.0


## Vùng quái chứa chỗ này (không nằm hẳn trong vùng nào thì lấy vùng gần nhất); map không chia vùng thì trả về mảng trống.
func _vung_cua(p: Vector3) -> PackedFloat32Array:
	var gan := PackedFloat32Array()
	var it := INF
	for i in range(0, vung_quai.size() - 4, 5):
		var v := vung_quai.slice(i, i + 5)
		var d := (Vector2(p.x - v[0], p.z - v[1]).rotated(-deg_to_rad(v[4])) / Vector2(v[2], v[3])).length()
		if d < it:
			it = d
			gan = v
	return gan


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


## Mấy con đang đánh nhau với người lúc này (tính một lần mỗi nhịp).
func bon_danh() -> Array:
	var k := Engine.get_physics_frames()
	if k != bon_khung:
		bon_khung = k
		bon = get_tree().get_nodes_in_group("quai").filter(func(q: Node) -> bool: return q.trang_thai >= QUAI.DUOI and q.trang_thai <= QUAI.VUOT and q.trang_thai != QUAI.CHET and not q.is_queued_for_deletion())
	return bon.filter(func(q: Variant) -> bool: return is_instance_valid(q))


## Quái xin ra đòn: cả đàn thì đánh theo từng đợt 2-3 con. Đánh một mình hoặc trùm thì tùy ý.
func xin_don(q: Node3D) -> bool:
	var ds := bon_danh()
	if ds.size() <= 1 or q.so.has("trum"):
		return true
	if ds.filter(func(b: Node3D) -> bool: return b != q and b.trang_thai == QUAI.DANH).size() >= q.suat():
		return false
	if cho_don <= 0.0:                                  # mở một đợt mới
		var xa_: bool = q.so.has("nem")
		cho_don = 2.0 if xa_ else 2.2 if q.so.has("lao") else 1.6
		them_don = 2 if xa_ else 0 if q.so.has("lao") else 1
		het_dot = cho_don - DOT_DON
		return true
	if them_don > 0 and cho_don > het_dot:              # kịp vào cùng đợt
		them_don -= 1
		return true
	return false


func _physics_process(delta: float) -> void:
	cho_don -= delta * nhip_quai()
	nhip_ham += delta * nhip_quai()


func quai_chet(q: Node3D) -> void:
	if bang and bang.has_method("ha_quai"):
		bang.ha_quai(q)
	var loai: String = q.loai
	var cho: Vector3 = q.khe if q.so.has("chui") else q.nha
	if q.so.has("chay_tron"):                 # cướp thua thì bỏ chạy, không tan xác
		hien_so(q.position + Vector3(0, q.so.cao - 1.6, 0), q.so.get("thua", "Chạy thôi!"), Color(1.0, 0.93, 0.75), 1.3)
	else:
		no(q.position + Vector3(0, 1, -0.2), 1.3)
		rung(0.2)
	if q.has_meta("mot_lan"):
		return
	if q.so.has("doi"):                       # trùm phải gọi lại từ đầu, không tự mọc
		da_ha.clear()
		cho_goi[loai] = cho
		return
	da_ha[loai] = true
	_goi_trum()
	await get_tree().create_timer(float(q.so.get("hoi", hoi_sinh)), false, true).timeout
	await get_tree().physics_frame
	_tha(loai, cho)


## Hướng đi từ `tu` theo quãng `v`: thẳng nếu thông, vướng vật giữa sân thì men theo mép vật.
func huong_vong(tu: Vector3, v: Vector3) -> Vector3:
	for k in vat_giua:
		var r := Vector2(k.z, k.w)
		var a := (Vector2(tu.x, tu.z) - Vector2(k.x, k.y)) / r
		var b := (Vector2(tu.x + v.x, tu.z + v.z) - Vector2(k.x, k.y)) / r
		if Geometry2D.get_closest_point_to_segment(Vector2.ZERO, a, b).length() > 0.86:
			continue
		var ben := 1.0 if a.cross(b) >= 0.0 else -1.0
		var h := a.orthogonal() * -ben
		if a.length() > 1.0:                                    # còn xa: nhắm vào tiếp tuyến
			h = (-a).rotated(-ben * asin(1.0 / a.length()))
		else:
			h = h.normalized() + a.normalized() * (1.0 - a.length()) * 4.0
		h *= r
		return Vector3(h.x, 0, h.y).normalized()
	return v.normalized()


func trong_vong(p: Vector3, noi := 1.0) -> bool:
	for v in vung_kieng:
		if Vector2((p.x - v.x) / v.z, (p.z - v.y) / v.w).length() < noi:
			return true
	return false


## Đứng lấn vào vùng kiêng thì đẩy ra mép.
func day_khoi_vong(p: Vector3) -> Vector3:
	for v in vung_kieng:
		var d := Vector2((p.x - v.x) / v.z, (p.z - v.y) / v.w)
		if d.length() < 1.08 and d.length() > 0.01:
			d = d.normalized() * 1.08
			p = Vector3(v.x + d.x * v.z, p.y, v.y + d.y * v.w)
	return p


## Quái vừa trúng đòn: HUD hiện tên và máu nó vài giây.
func danh_trung(q: Node3D) -> void:
	quai_dang_danh = q
	gio_danh = 4.0


func _process(delta: float) -> void:
	gio_danh = maxf(gio_danh - delta, 0.0)
	# Rung tắt dần theo sóng, không giật ngẫu nhiên từng khung
	t_rung += delta
	luc_rung *= exp(-9.0 * delta)
	_ve_cham(delta)
	may_quay.h_offset = sin(t_rung * 61.0) * luc_rung * 0.6
	may_quay.v_offset = sin(t_rung * 53.0 + 1.0) * luc_rung


func lam_cham() -> void:
	cham = GIO_CHAM


func het_cham() -> void:
	cham = 0.0


## Quái đang sống nhanh bằng mấy phần bình thường.
func nhip_quai() -> float:
	return 0.15 if cham > 0.0 else 1.0


func _ve_cham(delta: float) -> void:
	cham = maxf(cham - delta, 0.0)
	var muc := 1.0 if cham > 0.0 else 0.0
	if do_cham == muc:
		return
	do_cham = move_toward(do_cham, muc, delta * (12.0 if muc > 0.0 else 5.0))
	if moi_truong:
		moi_truong.adjustment_saturation = lerpf(mau_canh, 0.55, do_cham)
	may_quay.fov = lerpf(fov_goc, fov_goc * 0.93, smoothstep(0.0, 1.0, do_cham))
	man.visible = do_cham > 0.0
	man.material.set_shader_parameter("luc", do_cham)


## Hiệu ứng vừa thả vào trận: báo cho nó mặt sàn cao bao nhiêu. Đợi tới cuối nhịp vì có hình đặt chỗ sau khi thêm vào.
func _dat_nen(x) -> void:
	if not is_instance_valid(x) or not x is Node3D or x.has_method("trung_don") or x.has_method("_ghi_tam"):
		return      # người, quái, chiêu 1-5 tự lo
	var y := MatCao.cao_tai(x.global_position.x, x.global_position.z)
	if not x is GeometryInstance3D:      # vật bay của người
		y = maxf(y, nguoi.position.y)
	DUNG_HINH.nen(x, y)


## Chỗ rời tay của vật người ném ra: ngang mặt sàn người đang đứng.
func _tu_nguoi(cho: Vector3) -> Vector3:
	return Vector3(cho.x, nguoi.position.y, cho.z)


func rung(luc: float) -> void:
	luc_rung = maxf(luc_rung, luc)


func hien_so(cho: Vector3, chu: String, mau: Color, co: float) -> void:
	var l := Label3D.new()
	l.text = chu
	l.modulate = mau
	l.font = preload("res://ui/phong_chu/ark_pixel_12.ttf")   # phông chung của game
	l.font_size = 48
	l.outline_size = 12
	l.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	l.pixel_size = 0.01133 * co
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


var no_an := false      # chiêu đang đánh có chớp trúng đòn riêng rồi: không vẽ chớp chung


## Chớp nổ chỗ trúng đòn.
func no(cho: Vector3, co: float, mau := Color(0.6, 0.88, 1.0)) -> void:
	if no_an:
		return
	var s := DUNG_HINH.tao("no", 8, 1, false)
	s.material_override.set_shader_parameter("phat", 1.1)
	s.material_override.set_shader_parameter("bong", 0.7)  # ngả xanh trắng cho hợp kiếm khí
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


func ban_kiem_khi(cho: Vector3, huong: Vector3, muc: int, sat: float, anh := "kiem_khi") -> void:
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
	k.ve = kieu.get("ve", null)
	k.to = kieu.get("to", false)
	if kieu.get("to", false):
		k.anh = kieu.get("anh_to", "ten_khi")
		k.co = Vector2(3.6, 1.5)
		k.toc = 30.0
		k.tam_xa = 13.0
		k.ban_kinh = 1.2
		k.day = 13.0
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
func bui(cho: Vector3, mau := Color(0.85, 0.8, 0.7), dam := 0.75) -> void:
	var s := DUNG_HINH.tao("song", 6, 1, false)
	s.material_override.set_shader_parameter("bong", dam)
	s.material_override.set_shader_parameter("bong_mau", mau)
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
	return Color(0.4, 0.75, 1.0)


func mau_no(loai: String) -> Color:
	if loai in ["ten", "moc"]: return Color(0.6, 1.0, 0.5)
	if loai in ["hoa", "tieu"]: return Color(1.0, 0.72, 0.42)
	if loai == "tho": return Color(0.95, 0.78, 0.45)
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
func tha_kiem(cho: Vector3, sat_thuong: float, loai := "kiem") -> void:
	cho = MatCao.san(cho)
	var mau := mau_no(loai)
	var mua := loai in ["ten", "tieu"]   # mưa nhiều mũi nhỏ
	var so := 9 if mua else 4
	for i in so:
		var g := TAU * i / so + 0.6
		var r := (1.2 + 0.7 * float(i % 2)) if mua else 1.0
		_roi(loai + "_nho", cho + Vector3(cos(g) * 1.7 * r, 0, sin(g) * 1.2 * r), 1.3, 0.1 + i * (0.025 if mua else 0.05), 0.7)
	_roi(loai + "_lon", cho, 1.0, GIO_ROI - 0.2, 0.55)
	vong_phep(cho, 5.6, 1.1, mau_vong(loai))
	await get_tree().create_timer(GIO_ROI, false, true).timeout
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
		if v.length() < 2.7:
			var huong: Vector3 = v.normalized() if v.length() > 0.2 else nguoi.nhin()
			q.trung_don(sat_thuong * randf_range(0.9, 1.15), huong * 11.0, true)


func _roi(ten: String, cho: Vector3, co: float, cham: float, o_lai: float) -> void:
	var s := DUNG_HINH.tao(ten, 1, 1, false)
	s.material_override.set_shader_parameter("phat", 1.1)
	s.scale *= co
	var y := s.texture.get_height() * 0.5 * 0.04375 * co - 0.25
	y += cho.y
	s.position = Vector3(cho.x, y + 11.0, cho.z)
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
	r.goc = _tu_nguoi(cho)
	r.position = r.goc + r.huong * 2.0
	add_child(r)
	r.reset_physics_interpolation()
	rung(0.3)


## Cột nước phun lên ở cuối đường rồng bay: hất văng mọi con quái quanh đó (kể cả con rồng đã quét).
func cot_nuoc(cho: Vector3, sat_thuong: float, _da_trung := {}) -> void:
	cho = MatCao.san(cho)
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
				nguoi.hoi_noi_luc(nguoi.noi_luc_chem)


## Phi tiêu 4 cánh bay như boomerang (chien_dau/tieu4_bay.gd). kieu: các biến của nó (kieu, xa, gio_di, gio_xoay,
## gio_ve, sat, hat, nga, ban_kinh, nhan_xoay, nhan_ve). Trả về phi tiêu để người ném biết lúc nó bay về.
func nem_tieu4(cho: Vector3, huong: Vector3, kieu: Dictionary) -> Node3D:
	var k := preload("res://chien_dau/tieu4_bay.gd").new()
	for ten: String in kieu:
		k.set(ten, kieu[ten])
	k.tran = self
	k.nguoi = nguoi
	if k.kieu != "banh" and is_instance_valid(nguoi.hoi_tieu) and "ve" in nguoi.hoi_tieu:      # bộ chiêu mới: đuôi mực, tia mài thay quầng lửa
		k.ve = nguoi.hoi_tieu.ve
	k.huong = Vector3(huong.x, 0, huong.z).normalized()
	k.position = _tu_nguoi(cho)
	add_child(k)
	k.reset_physics_interpolation()
	return k


## Chiêu K phái đại đao "Hỏa long trảm": đao bổ xuống, hàng cột lửa (PixelLab) phun nối nhau chạy dọc mặt đất
## như rồng lửa trườn tới, cuối đường bùng cụm ba cột lửa lớn. Quái trong dải lửa bị đốt đúng lúc cột lửa tới.
const HOA_LONG_DAI := 7.5
const HOA_LONG_BUOC := 0.75
const HOA_LONG_NHIP := 0.055

func hoa_long(cho: Vector3, huong: Vector3, sat_thuong: float, dau := 0.9) -> void:
	var h := Vector3(huong.x, 0, huong.z).normalized()
	var ngang := h.cross(Vector3.UP).normalized()
	cho = MatCao.san(cho)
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
	# dau = cột lửa đầu cách người bao xa (đại đao nam đâm dài tay: lửa bắt đầu từ mũi đao); cuối đường luôn như nhau
	var so := int((HOA_LONG_DAI + 0.9 - dau) / HOA_LONG_BUOC + 0.01)
	for i in so:
		var doc := dau + i * HOA_LONG_BUOC
		# rồng trườn: dải lửa uốn nhẹ hình sin
		var p := cho + h * doc + ngang * sin(i * 0.9) * 0.35
		if dau > 1.0 and absf(h.x) > 0.7:
			p.z = minf(p.z, cho.z + h.z * doc - 0.15)      # lửa nằm sau lưỡi đao, không che cú đâm
		get_tree().create_timer(i * HOA_LONG_NHIP, false, true).timeout.connect(_cot_lua.bind(p, 1.0 + i * 0.03, i == so - 1))
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		var v := q.position - cho
		v.y = 0.0
		var doc := v.dot(h)
		if (doc < 0.3 and v.length() > 0.7) or doc > HOA_LONG_DAI + 1.0 or (v - h * doc).length() > 1.1:
			continue
		_dot_lua(q, maxf(doc - dau, 0.0) / HOA_LONG_BUOC * HOA_LONG_NHIP + 0.05, sat_thuong, h)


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
		nguoi.hoi_noi_luc(nguoi.noi_luc_chem)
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
	s.position = MatCao.san(cho) + Vector3(0, 0.02, 0.05)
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
	k.position = _tu_nguoi(cho)
	add_child(k)
	k.reset_physics_interpolation()
	return k


## J / JJ / JJJ phái đàn tranh: sóng âm chui ra từ dây đàn hay bàn tay, bay rồi tan (chien_dau/song_dan.gd).
## loai: nam nho, lon, loc; nữ hoa, hoa_lon, buom. cho_no: mới nở búp ở tay, nhân vật gọi phong() lúc vung tay.
func song_dan(loai: String, cho: Vector3, huong: Vector3, mat: String, sat := 0.0, hat := false, phan := false, cho_no := false) -> Node3D:
	var k := preload("res://chien_dau/song_dan.gd").new()
	k.tran = self
	k.nguoi = nguoi
	k.loai = loai
	k.goc = _tu_nguoi(cho)
	k.huong = Vector3(huong.x, 0, huong.z).normalized()
	k.mat = mat
	k.sat = sat
	k.hat = hat
	k.la_phan = phan
	k.co = nguoi.co_nguoi
	k.cho_no = cho_no
	add_child(k)
	k.reset_physics_interpolation()
	return k


## Chiêu K đàn tranh (nam nữ chung) "Thiên Âm Phá" (chien_dau/thien_am.gd). Nhân vật gọi giang() đúng nhịp vung tay cuối.
func thien_am_pha(cho: Vector3, dich: Node3D, mat: String, gio_trung: float) -> Node3D:
	var k := preload("res://chien_dau/thien_am.gd").new()
	k.tran = self
	k.nguoi = nguoi
	k.dich = dich
	k.mat = mat
	k.gio_trung = gio_trung
	k.position = _tu_nguoi(cho)
	add_child(k)
	k.reset_physics_interpolation()
	return k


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
	p.y = cho.y + randf_range(0.55, 1.45)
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
			nguoi.hoi_noi_luc(nguoi.noi_luc_chem * 0.25)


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


## Chiêu K Kim kiếm: một thanh phi kiếm của trận (xem phi_kiem.gd). cho_phong = giây tới lúc lao đi.
func phi_kiem(ai: CharacterBody3D, so_thu: int, tong: int, cho_phong: float, sat: float, huong: Vector3) -> void:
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


## Chiêu K Mộc cung "Phá Lâm Tiễn": vòng sáng xanh báo chỗ rơi, mũi tên xanh khổng lồ cắm thẳng từ trời xuống,
## vòng gai xanh trồi lên; quái trong vòng trúng đòn nặng và bị dây leo trói chân.
func pha_lam_tien(cho: Vector3, sat: float) -> void:
	cho = MatCao.san(cho)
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
	tw.parallel().tween_property(s, "position:y", cho.y + 0.35, 0.24).set_ease(Tween.EASE_IN).set_trans(Tween.TRANS_QUAD)
	tw.tween_callback(_pha_lam_no.bind(cho, sat))
	tw.tween_property(s, "position:y", cho.y + 0.15, 0.08)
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
			nguoi.hoi_noi_luc(nguoi.noi_luc_chem)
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
	DUNG_HINH.nen(s, q.position.y)
	var giu := maxf(giay - 0.6, 0.2)
	var tw := s.create_tween()
	tw.tween_property(s, "frame", 5, 0.4).from(0)
	tw.tween_method(func(x: float): s.frame = 5 + int(x) % 7, 0.0, giu * 12.0, giu)
	tw.tween_property(s, "frame", 13, 0.2).from(11)
	tw.tween_callback(s.queue_free)


## Chiêu K Mộc gậy "Mộc Linh Trấn": cột sáng xanh giáng xuống chỗ đứng, rồi hai vòng rễ cây quấn dây leo
## trồi lên lan dần ra ngoài; quái trong 3,9 m bị trúng đòn và hất tung lúc vòng rễ chạm tới.
func moc_linh_tran(cho: Vector3, sat: float) -> void:
	cho = MatCao.san(cho)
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
			get_tree().create_timer(vong[2] + randf_range(0.0, 0.05), false, true).timeout.connect(_re_cay.bind(p, randf() < 0.5))
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		var v := q.position - cho
		v.y = 0.0
		if not q.con_song() or v.length() > 3.9:
			continue
		get_tree().create_timer(0.06 + v.length() * 0.045, false, true).timeout.connect(_moc_linh_trung.bind(q, v, sat))


func _re_cay(p: Vector3, lat: bool) -> void:
	var s := hieu_ung_dat("moc_gay_k_re", 4, 5, 18, 103, 65, Vector2(51, 47), p, 16.0, lat, 1.0)
	s.scale *= 0.62


func _moc_linh_trung(q: Node3D, v: Vector3, sat: float) -> void:
	if not is_instance_valid(q) or not q.con_song():
		return
	if q.trung_don(sat * randf_range(0.95, 1.1), v.normalized() * 2.0 if v.length() > 0.1 else Vector3.ZERO, true):
		nguoi.hoi_noi_luc(nguoi.noi_luc_chem)
	q.hat_tung(10.0)


## Nước nổ tung từ mặt đất (PixelLab, tools/vfx_thuy_jjj.py): vòng nước khép lại rồi bùng thành khối lớn. Chỉ là hình, không gây sát thương.
func no_nuoc(cho: Vector3, co := 1.1) -> void:
	var s := hieu_ung_dat("thuy_truong_jjj_no", 5, 4, 19, 136, 136, Vector2(68, 100), cho, 22.0, false, 1.1)
	s.scale *= co
	var den := OmniLight3D.new()
	den.light_color = Color(0.45, 0.82, 1.0)
	den.light_energy = 4.0
	den.omni_range = 5.0
	den.position = MatCao.san(cho) + Vector3(0, 1.4, 0.6)
	add_child(den)
	var tw := den.create_tween()
	tw.tween_property(den, "light_energy", 0.0, 0.7)
	tw.tween_callback(den.queue_free)


## JJJ Thủy trượng: trượng nện đất (vòng sóng loang ở đuôi trượng), chốc sau nước nổ tung ở chỗ quái, đánh ngã cả vùng.
func nen_truong(chan: Vector3, cho: Vector3, sat: float) -> void:
	hieu_ung_dat("thuy_truong_jjj_vong", 5, 2, 6, 136, 136, Vector2(68, 100), chan, 20.0)
	rung(0.25)
	await get_tree().create_timer(0.14, false, true).timeout
	no_nuoc(cho)
	await get_tree().create_timer(0.16, false, true).timeout
	rung(0.32)
	var trung := 0
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		var v := q.position - cho
		v.y = 0.0
		if not q.con_song() or v.length() > 2.3:
			continue
		if q.trung_don(sat * randf_range(0.9, 1.15), v.normalized() * 8.0 if v.length() > 0.2 else Vector3.ZERO, true):
			trung += 1
	if trung > 0:
		nguoi.hoi_noi_luc(nguoi.noi_luc_chem * 2.0 * mini(trung, 3))


## JJJ Thủy quạt nữ: nụ sen nước nhú lên, bung thành đoá lớn hất ngã cả vùng rồi đổ xuống thành gợn nước
## (chien_dau/thuy_quat_nu_sen.png, tools/vfx_sen_nu.py: 6x4 ô 192x160, 0-10 nở, 11-21 tan).
func sen_nuoc(cho: Vector3, sat: float, gap := false) -> void:
	var s := hieu_ung_dat("thuy_quat_nu_sen", 6, 4, 22, 192, 160, Vector2(95, 122), cho, 26.0, false, 1.05)
	s.scale *= 1.17
	s.position.z = cho.z - 0.25     # quái đứng trong lòng sen vẫn hiện phía trước cánh sen
	rung(0.12)
	var den := OmniLight3D.new()
	den.light_color = Color(0.45, 0.82, 1.0)
	den.light_energy = 0.5
	den.omni_range = 5.0
	den.position = MatCao.san(cho) + Vector3(0, 1.4, 0.6)
	add_child(den)
	var tw := den.create_tween()
	tw.tween_property(den, "light_energy", 3.6, 0.28)
	tw.tween_property(den, "light_energy", 0.0, 0.5)
	tw.tween_callback(den.queue_free)
	if not gap:
		await get_tree().create_timer(0.2, false, true).timeout
	rung(0.5 if gap else 0.32)
	var trung := 0
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		var v := q.position - cho
		v.y = 0.0
		if not q.con_song() or v.length() > 2.6:
			continue
		if q.trung_don(sat * randf_range(0.9, 1.15), v.normalized() * 8.0 if v.length() > 0.2 else Vector3.ZERO, true):
			trung += 1
	if trung > 0:
		nguoi.hoi_noi_luc(nguoi.noi_luc_chem * 2.0 * mini(trung, 3))


## JJJ Hỏa đại đao nam: đất nứt hình sao, cột lửa phụt lên rồi xoè ra cháy dọc vết nứt
## (chien_dau/hoa_dai_dao_nut.png, tools/vfx_nut_dat.py: 6x3 ô 208x176, 17 khung). Trả về số quái trúng.
## cho = tâm lửa, vung = tâm vùng trúng đòn, z_nguoi: lửa vẽ ngay sau lưng người để thấy rõ lưỡi đao cắm đất.
func nut_dat(cho: Vector3, vung: Vector3, z_nguoi: float, sat: float, phan := false) -> int:
	var s := hieu_ung_dat("hoa_dai_dao_nut", 6, 3, 17, 208, 176, Vector2(104, 122), cho, 26.0, false, 1.1)
	var z := minf(cho.z, z_nguoi - 0.06)
	s.offset.y -= (cho.z - z) * 15.0      # kéo hình ra sau người thì hạ hình xuống bù lại cho tâm nứt vẫn đúng chỗ trên màn hình
	s.position.z = z
	rung(0.5 if phan else 0.32)
	var den := OmniLight3D.new()
	den.light_color = mau_den("hoa")
	den.light_energy = 4.5
	den.omni_range = 6.0
	den.position = MatCao.san(cho) + Vector3(0, 1.4, 0.6)
	add_child(den)
	var tw := den.create_tween()
	tw.tween_interval(0.2)
	tw.tween_property(den, "light_energy", 0.0, 0.45)
	tw.tween_callback(den.queue_free)
	var trung := 0
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		var v := q.position - vung
		v.y = 0.0
		if not q.con_song() or v.length() > 2.6:
			continue
		var h := q.position - Vector3(nguoi.position.x, q.position.y, nguoi.position.z)
		if q.trung_don(sat * randf_range(0.85, 1.2), h.normalized() * (17.0 if phan else 12.0), true):
			trung += 1
	return trung


## JJJ Hỏa đại đao nữ: phượng hoàng lửa bay thẳng tới trước, xuyên qua quái (chien_dau/phuong_hoang.gd).
func phuong_hoang(cho: Vector3, huong: Vector3, mat: String, sat: float, phan := false) -> void:
	var k := preload("res://chien_dau/phuong_hoang.gd").new()
	k.tran = self
	k.nguoi = nguoi
	k.goc = _tu_nguoi(cho)
	k.huong = Vector3(huong.x, 0, huong.z).normalized()
	k.mat = mat
	k.sat = sat
	k.co = nguoi.co_nguoi
	k.la_phan = phan
	add_child(k)
	k.reset_physics_interpolation()
	rung(0.45 if phan else 0.2)


## JJJ Thủy quạt nam: quạt bay ra, xoay giữa bầy quái rồi bay về tay (chien_dau/quat_bay.gd).
func phi_quat(cho: Vector3, huong: Vector3, mat: String, sat: float) -> Node3D:
	var k := preload("res://chien_dau/quat_bay.gd").new()
	k.tran = self
	k.nguoi = nguoi
	k.huong = huong
	k.mat = mat
	k.dich = MatCao.san(cho)
	k.sat = sat
	k.co = nguoi.co_nguoi
	add_child(k)
	k.reset_physics_interpolation()
	return k


## JJJ Thủy trượng nữ: sóng lớn dâng lên trước mặt, cuộn tới chỗ quái rồi đổ ập (chien_dau/song_nu.gd).
func song_nu(cho: Vector3, huong: Vector3, xa: float, sat: float) -> void:
	var s := preload("res://chien_dau/song_nu.gd").new()
	s.tran = self
	s.nguoi = nguoi
	s.huong = Vector3(huong.x, 0, huong.z).normalized()
	s.xa = clampf(xa, 3.0, 7.5)
	s.sat = sat
	s.position = _tu_nguoi(cho)
	add_child(s)
	s.reset_physics_interpolation()
	rung(0.22)


## Chiêu K Thủy trượng "Thủy Lao": ngục nước xoáy nhốt tối đa 5 con quái gần nhất phía trước (tầm 8 m), trả về số con bị nhốt,
## nhấc lên lơ lửng rồi đập chúng xuống đất nổ tung (chien_dau/thuy_lao_bong.gd).
func thuy_lao(cho: Vector3, huong: Vector3, sat: float) -> int:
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
		no_nuoc(cho + h * 4.0)
		return 0
	for i in mini(ds.size(), 5):
		var b := preload("res://chien_dau/thuy_lao_bong.gd").new()
		b.tran = self
		b.nguoi = nguoi
		b.q = ds[i]
		b.sat = sat
		get_tree().create_timer(i * 0.07, false, true).timeout.connect(_tha_bong.bind(b))
	return mini(ds.size(), 5)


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
	l.position = _tu_nguoi(cho) + h * 1.1
	add_child(l)
	rung(0.25)
	no(l.position + Vector3(0, 0.6, 0.2), 0.8, Color(0.5, 0.9, 1.3))


## Chiêu K Thổ rìu "Khai Sơn Phủ": rìu bổ xuống, đất nứt vàng toả ba hàng hình quạt, cọc đá (PixelLab) trồi lên
## nối nhau chạy xa; quái bị cọc đá trúng thì hất tung.
func khai_son_phu(cho: Vector3, huong: Vector3, sat: float) -> void:
	var h := Vector3(huong.x, 0, huong.z).normalized()
	cho = MatCao.san(cho)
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
	var diem: Array = [[cho + h * 0.4, 0.04]]    # [chỗ, lúc trồi]; điểm đầu là ngay lưỡi rìu, không có cọc đá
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
		nguoi.hoi_noi_luc(nguoi.noi_luc_chem)
		q.hat_tung(9.0)
