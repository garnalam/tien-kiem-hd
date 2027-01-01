extends Node3D
## Phần của Hội Nhóc chạy trong bản đồ (điểm và lời thoại ở hoi_nhoc.gd). HUD tạo một nút cho mỗi bản đồ.
## Việc: rải hồng quả, trốn tìm, chọn người nghe tin. Giúp đỡ: ném kẹo lúc yếu máu, đỡ đòn chí tử rồi kéo người chơi ra chỗ vắng quái.

const HN := preload("res://ui/than_mat/hoi_nhoc.gd")
const NGUOI_CHO := preload("res://canh/nguoi_cho.gd")
const SHADER := preload("res://nhan_vat/khoi.gdshader")
const BEP := ["dau_bep", "nau_mi", "co_ban_mi", "ba_giu_bep", "linh_nau_bep", "ban_tra", "ban_qua", "ban_nu", "ban_nam"]
const BUOC := 0.8            # ô dò đường đi được
const TOI_DA := 9000         # số ô dò nhiều nhất
const XA_QUAI := 12.0        # chỗ hồi máu phải cách yêu thú chừng này
const TOC_KEO := 17.0        # bé kéo đi nhanh cỡ này
const YEU := 0.3             # dưới bấy nhiêu phần máu thì bé ném kẹo
const HOI_KEO := 0.3
const HOI_NAM := 0.5         # đỡ đòn xong hồi dần tới nửa máu
const HOI_GIAY := 0.1        # mỗi giây hồi bấy nhiêu phần máu

var nguoi: CharacterBody3D
var hud: Control
var hinh_cau := SphereShape3D.new()
var mon: Array[Sprite3D] = []      # các món của việc đang làm (hồng quả, đèn, cây con, thuyền giấy)
var da_cham: Array[Sprite3D] = []  # đèn đã thắp, cây đã tưới: để đó tới khi báo xong
var con_be: Sprite3D             # con bê Cột đi lạc
var ne_con := 0.0                # tập né đòn: còn mấy giây
var ne_cho := 0.0
var ne_trung := 0
var don_ne: Array = []           # vòng đỏ sắp nổ: {p, t}
var dau_nv: Node3D               # dấu ? và ! trên đầu người có nhiệm vụ
var cong: Array[Rect2] = []  # vùng các cổng: không rải đồ, không trốn, không kéo người qua đó
var dat_san := {}            # ô đi được tính từ chỗ vào bản đồ: ô -> ô trước nó
var be_tron: Node3D          # bé đang trốn (bản tạm; bé thật ẩn đi)
var be_that: Node3D
var con_lai := 0.0
var cuoi_sau := 0.0
var don_be := false          # nói chuyện xong thì cất bé tạm
var keo_bay := 0.0
var be_nem: Sprite3D
var keo: Sprite3D
var duong: PackedVector3Array = []
var di_duoc := 0.0
var be_keo: Sprite3D
var dang_hoi := false
var gio := 0.0


func _ready() -> void:
	name = "HoiNhoc"
	hinh_cau.radius = 0.42
	HN.nap()
	HN.may = self
	nguoi.be = self
	dau_nv = preload("res://ui/than_mat/dau_nhiem_vu.gd").new()
	dau_nv.hud = hud
	add_child(dau_nv)
	for n in get_tree().get_nodes_in_group("nguoi_cho"):
		if HN.la_be(n):
			_ao_be(n)
	await get_tree().physics_frame
	await get_tree().physics_frame      # va chạm của bản đồ đã sẵn sàng
	if not is_inside_tree():
		return
	_tim_cong()
	dat_mo_dau()
	if HN._viec_o_day(self) and not HN.viec.xong:      # quay lại bản đồ giữa lúc đang làm dở
		if HN.GOM.has(HN.viec.loai) and int(HN.viec.nhat) < HN.GOM[HN.viec.loai].so:
			rai_vat()
		elif HN.viec.loai == "be_lac":
			HN.viec.nhat = 0
			tha_be()


func _exit_tree() -> void:
	if HN.may == self:
		HN.may = null


# ---------------- chỗ đứng được ----------------

func _o(p: Vector3) -> Vector2i:
	return Vector2i(roundi(p.x / BUOC), roundi(p.z / BUOC))


func _cho(o: Vector2i) -> Vector3:
	var x := o.x * BUOC
	var z := o.y * BUOC
	return Vector3(x, MatCao.cao_tai(x, z), z)


func _tim_cong() -> void:
	var c := get_tree().current_scene
	var cha := c.get_node_or_null("Cong") if c else null
	if cha == null:
		return
	for g in cha.get_children():
		for v in g.get_children():
			if v is CollisionShape3D and v.shape is BoxShape3D:
				var h: AABB = v.global_transform * AABB(-v.shape.size * 0.5, v.shape.size)
				cong.append(Rect2(h.position.x, h.position.z, h.size.x, h.size.z).grow(0.6))


func trong(p: Vector3) -> bool:
	for r in cong:
		if r.has_point(Vector2(p.x, p.z)):
			return false
	if p.x < nguoi.gioi_han_min.x or p.x > nguoi.gioi_han_max.x or p.z < nguoi.gioi_han_min.y or p.z > nguoi.gioi_han_max.y:
		return false
	var h := PhysicsShapeQueryParameters3D.new()
	h.shape = hinh_cau
	h.collision_mask = nguoi.collision_mask
	h.exclude = [nguoi.get_rid()]
	h.transform.origin = p + Vector3(0, 0.95, 0)
	return get_world_3d().direct_space_state.intersect_shape(h, 1).is_empty()


## Loang từ `tu` ra mọi ô đi bộ tới được. dung(ô) trả true thì dừng ở ô đó. Trả [ô -> ô trước, ô dừng hoặc null].
func loang(tu: Vector3, dung := Callable()) -> Array:
	var dau := _o(tu)
	var tham := {dau: dau}
	var hang: Array[Vector2i] = [dau]
	var i := 0
	while i < hang.size() and hang.size() < TOI_DA:
		var o := hang[i]
		i += 1
		if dung.is_valid() and dung.call(o):
			return [tham, o]
		for d: Vector2i in [Vector2i.LEFT, Vector2i.RIGHT, Vector2i.UP, Vector2i.DOWN]:
			var k := o + d
			if not tham.has(k) and trong(_cho(k)):
				tham[k] = o
				hang.append(k)
	return [tham, null]


## Mọi ô tới được từ chỗ vào bản đồ (tính một lần).
func dat() -> Dictionary:
	if dat_san.is_empty():
		dat_san = loang(nguoi.cho_dau)[0]
	return dat_san


## Tính cả con đang ẩn (giả cây, vùi dưới đất): con_song() của chúng là false.
func _gan_quai(p: Vector3) -> float:
	var gan := INF
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		if q.trang_thai != q.CHET:
			gan = minf(gan, Vector2(q.global_position.x - p.x, q.global_position.z - p.z).length())
	return gan


## Chỗ đứng được gần một điểm nhất.
func cho_canh(p: Vector3) -> Vector3:
	var tot: Vector3 = nguoi.cho_dau
	var gan := INF
	for o: Vector2i in dat():
		var c := _cho(o)
		var d := Vector2(c.x - p.x, c.z - p.z).length()
		if d >= 0.9 and d < gan:
			gan = d
			tot = c
	return tot


## Đứng ở đâu đó có nói chuyện được với người này không.
func _toi_duoc(n: Node3D) -> bool:
	var c := cho_canh(n.global_position)
	var them: Variant = n.get("xa_them")
	return Vector2(c.x - n.global_position.x, c.z - n.global_position.z).length() < 2.0 + (float(them) if them != null else 0.0) \
		and absf(c.y - n.global_position.y) < 2.5


# ---------------- chọn người, chọn việc ----------------

func _nguoi_lon(be: Node) -> Array:
	return get_tree().get_nodes_in_group("nguoi_cho").filter(func(n: Node) -> bool:
		return n != be and n.get("anh") != null and not n.has_method("bam_e") and not n.has_meta("nv_nguoi") and not HN.la_be(n) and _toi_duoc(n))


func lam_duoc(loai: String, be: Node) -> bool:
	match loai:
		"keo": return _nguoi_lon(be).size() >= 1
		"tin", "troi": return _nguoi_lon(be).size() >= 2
	return true


func chon_bep(be: Node) -> Node3D:
	var ds := _nguoi_lon(be)
	for k in BEP:
		for n: Node3D in ds:
			if HN.ten_anh(n) == k:
				return n
	return ds.pick_random()


func chon_nguoi_nghe(be: Node) -> Array:
	var ds := _nguoi_lon(be)
	ds.shuffle()
	return ds.slice(0, 3)


## Bỏ việc đang dở (đổi sang giúp bé khác).
func don_viec() -> void:
	_don_mon()
	if is_instance_valid(con_be):
		con_be.queue_free()
		con_be = null
	ne_con = 0.0
	don_ne.clear()
	if be_tron and be_tron.get_meta("hn_tron") == "viec":
		_cat_be()


func vua_xong() -> void:
	_don_mon()
	if is_instance_valid(con_be):
		con_be.queue_free()
		con_be = null
	dau_nv.xem_lai()
	hud.nhay_nv[2] = 1.2
	hud._tin("[Hội Nhóc] Xong việc! Thân mật %d/%d." % [HN.diem, HN.DAY], Color(1.0, 0.75, 0.8))


# ---------------- áo và biển tên của các bé ----------------

## Bé chính: biển tên vàng trên đầu, vòng sáng dưới chân. Bé khác mặc hình áo đỏ thì nhuộm áo theo vùng.
func _ao_be(n: Node3D) -> void:
	HN.nhuom(n.vl, HN.mau_ao(n))
	var k := HN.khoa(n)
	if k == "" or n.has_meta("bien_ten_be"):
		return
	n.set_meta("bien_ten_be", true)
	var l := Label3D.new()
	l.text = HN.CHINH[k].ten
	l.modulate = Color(1.0, 0.86, 0.4)
	l.outline_modulate = Color(0.24, 0.06, 0.04)
	l.font = preload("res://ui/phong_chu/ark_pixel_12.ttf")
	l.font_size = 24
	l.outline_size = 8
	l.pixel_size = 0.0208333
	l.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	l.billboard = BaseMaterial3D.BILLBOARD_ENABLED
	l.no_depth_test = true
	l.render_priority = 20
	l.outline_render_priority = 19
	l.layers = hud.LOP_MUI_TEN
	l.position.y = 3.0 * n.co + 0.15
	n.add_child(l)
	var v := MeshInstance3D.new()
	var tam := PlaneMesh.new()
	tam.size = Vector2(2.3, 2.3)
	var g := GradientTexture2D.new()
	g.fill = GradientTexture2D.FILL_RADIAL
	g.fill_from = Vector2(0.5, 0.5)
	g.fill_to = Vector2(1.0, 0.5)
	g.gradient = Gradient.new()
	g.gradient.offsets = PackedFloat32Array([0.0, 0.62, 0.8, 0.88, 1.0])
	g.gradient.colors = PackedColorArray([Color(1, 0.8, 0.35, 0.12), Color(1, 0.8, 0.35, 0.2), Color(1, 0.88, 0.5, 0.85), Color(1, 0.8, 0.35, 0.25), Color(1, 0.8, 0.35, 0.0)])
	var vl := StandardMaterial3D.new()
	vl.albedo_texture = g
	vl.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	vl.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	tam.material = vl
	v.mesh = tam
	v.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	v.layers = hud.LOP_MUI_TEN
	v.position.y = 0.05
	n.add_child(v)


# ---------------- đi tới từng món: hồng quả, đèn, cây con, thuyền giấy ----------------

func _don_mon() -> void:
	for q in mon + da_cham:
		q.queue_free()
	mon.clear()
	da_cham.clear()


func rai_vat() -> void:
	_don_mon()
	var g: Dictionary = HN.GOM[HN.viec.loai]
	var o_dat := dat()
	var ds := o_dat.keys().filter(func(o: Vector2i) -> bool:
		var c := _cho(o)
		return c.distance_to(nguoi.position) > 5.0 and _gan_quai(c) > 10.0 and (not g.mep or _sat_mep(o)))
	if ds.size() < g.so:
		ds = o_dat.keys()
	ds.shuffle()
	var can: int = g.so - int(HN.viec.nhat)
	var cho_da: Array[Vector3] = []
	for xa: float in [7.0, 3.0, 0.0]:      # cố rải thưa; bản đồ chật thì cho gần nhau hơn
		for o: Vector2i in ds:
			if cho_da.size() >= can:
				break
			var c := _cho(o)
			if not cho_da.any(func(p: Vector3) -> bool: return p.distance_to(c) <= xa):
				cho_da.append(c)
	for c in cho_da:
		var s := _bieu_tuong(g.anh, 0.025 if HN.viec.loai == "keo" else 0.05)
		s.position = c + Vector3(0, 0.55, 0)
		mon.append(s)


func _sat_mep(o: Vector2i) -> bool:
	for e: Vector2i in [Vector2i.LEFT, Vector2i.RIGHT, Vector2i.UP, Vector2i.DOWN]:
		if not dat().has(o + e):
			return true
	return false


func _bieu_tuong(duong_anh: String, co: float) -> Sprite3D:
	var s := Sprite3D.new()
	s.texture = load(duong_anh)
	s.pixel_size = co
	s.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	s.billboard = BaseMaterial3D.BILLBOARD_ENABLED
	s.alpha_cut = SpriteBase3D.ALPHA_CUT_DISCARD
	add_child(s)
	return s


func _cham_mon() -> void:
	var g: Dictionary = HN.GOM[HN.viec.loai]
	for q: Sprite3D in mon.duplicate():
		if g.sau == "":                 # món nhặt đi thì bập bềnh, đèn và cây thì đứng yên
			q.position.y = MatCao.cao_tai(q.position.x, q.position.z) + 0.5 + sin(gio * 3.0 + q.position.x) * 0.12
		if Vector2(q.position.x - nguoi.position.x, q.position.z - nguoi.position.z).length() >= 1.1:
			continue
		mon.erase(q)
		if g.sau == "":
			q.queue_free()
		else:
			q.texture = load(g.sau)
			da_cham.append(q)
			if HN.viec.loai == "den":
				var d := OmniLight3D.new()
				d.light_color = Color(1.0, 0.72, 0.36)
				d.light_energy = 2.0
				d.omni_range = 5.0
				q.add_child(d)
		HN.viec.nhat = int(HN.viec.nhat) + 1
		if HN.viec.loai != "keo" and int(HN.viec.nhat) >= g.so:      # hồng quả còn phải nhờ nhúng đường
			HN.viec.xong = true
		HN.luu()
		hud.nhay_nv[2] = 1.2
		chu_noi(nguoi.position, g.noi % [int(HN.viec.nhat), g.so], Color(1.0, 0.86, 0.5))


# ---------------- tìm bê lạc ----------------

func tha_be() -> void:
	con_be = _bieu_tuong("res://canh/tho/dong_co/be.png", 0.0333)
	con_be.hframes = 16
	con_be.offset.y = 26.0
	var ds := dat().keys().filter(func(o: Vector2i) -> bool:
		var c := _cho(o)
		var d := c.distance_to(nguoi.position)
		return d > 16.0 and d < 45.0 and _gan_quai(c) > 9.0)
	if ds.is_empty():
		ds = dat().keys()
	con_be.position = _cho(ds.pick_random())
	cuoi_sau = 3.0


func goi_y_be() -> String:
	return "Bê kêu phía " + _phia(con_be.position) if is_instance_valid(con_be) else "Tìm con bê tên Cột"


func _dat_be_ve(delta: float) -> void:
	if HN.viec.is_empty() or HN.viec.loai != "be_lac":
		return
	var be := get_tree().current_scene.get_node(NodePath(HN.viec.nut)) as Node3D
	if HN.viec.xong or int(HN.viec.nhat) == 0:
		con_be.frame = int(gio * 5.0) % 6          # đứng gặm cỏ
		cuoi_sau -= delta
		if cuoi_sau <= 0.0 and not HN.viec.xong:
			cuoi_sau = 5.0
			chu_noi(con_be.position, "Bò ò...", Color(1.0, 0.9, 0.7))
		if not HN.viec.xong and _bang_phang(con_be.position, nguoi.position) < 1.8:
			HN.viec.nhat = 1
			HN.luu()
			hud.nhay_nv[2] = 1.2
			chu_noi(con_be.position, "Bò ò!", Color(1.0, 0.86, 0.5))
		return
	var d := nguoi.position - con_be.position
	d.y = 0.0
	if d.length() > 1.7:
		var b := d.normalized() * minf(maxf(d.length() * 2.2, 4.0) * delta, d.length() - 1.6)
		con_be.position += b
		con_be.position.y = MatCao.cao_tai(con_be.position.x, con_be.position.z)
		con_be.frame = 7 + int(gio * 12.0) % 9
		con_be.flip_h = d.x < 0.0
	else:
		con_be.frame = 6
	if _bang_phang(con_be.position, be.global_position) < 4.0:
		HN.viec.xong = true
		HN.luu()
		hud.nhay_nv[2] = 1.2
		chu_noi(be.global_position, "Cột về rồi!", Color(1.0, 0.86, 0.5))


func _bang_phang(a: Vector3, b: Vector3) -> float:
	return Vector2(a.x - b.x, a.z - b.z).length()


# ---------------- tập né đòn ----------------

const NE_RONG := 1.4            # bán kính vòng đỏ
const NE_BAO := 0.85            # vòng hiện bấy nhiêu giây rồi nổ

func bat_dau_ne(_be: Node3D) -> void:
	ne_con = HN.NE_GIAY
	ne_cho = 1.2
	ne_trung = 0
	don_ne.clear()


## Vòng báo trước chỗ sắp nổ: viền đỏ rộng đúng tầm trúng, ruột đỏ lớn dần, đầy là nổ. Tô đè (không cộng sáng) để nền cát sáng vẫn thấy rõ.
func _vong_do(p: Vector3) -> void:
	for ruot in [false, true]:
		var g := GradientTexture2D.new()
		g.width = 128
		g.height = 128
		g.fill = GradientTexture2D.FILL_RADIAL
		g.fill_from = Vector2(0.5, 0.5)
		g.fill_to = Vector2(1.0, 0.5)
		g.gradient = Gradient.new()
		if ruot:
			g.gradient.offsets = PackedFloat32Array([0.0, 0.96, 1.0])
			g.gradient.colors = PackedColorArray([Color(0.85, 0.05, 0.03, 0.45), Color(0.85, 0.05, 0.03, 0.55), Color(0.85, 0.05, 0.03, 0.0)])
		else:
			g.gradient.offsets = PackedFloat32Array([0.0, 0.84, 0.87, 0.97, 1.0])
			g.gradient.colors = PackedColorArray([Color(0.8, 0.05, 0.03, 0.22), Color(0.8, 0.05, 0.03, 0.22), Color(0.75, 0.0, 0.0, 0.95), Color(0.75, 0.0, 0.0, 0.95), Color(0.75, 0.0, 0.0, 0.0)])
		var vl := StandardMaterial3D.new()
		vl.albedo_texture = g
		vl.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
		vl.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
		var tam := PlaneMesh.new()
		tam.size = Vector2.ONE * NE_RONG * 2.0
		tam.material = vl
		var m := MeshInstance3D.new()
		m.mesh = tam
		m.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		m.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
		m.position = p + Vector3(0, 0.07 if ruot else 0.06, 0)
		add_child(m)
		var tw := m.create_tween()
		if ruot:
			m.scale = Vector3.ONE * 0.1
			tw.tween_property(m, "scale", Vector3.ONE, NE_BAO)
		else:
			tw.tween_interval(NE_BAO)
		tw.tween_callback(m.queue_free)


## Vòng đỏ rơi ngay chỗ người chơi (hoặc đón đầu chỗ đang chạy tới), càng về sau càng dồn. Không mất máu.
func _ne(delta: float) -> void:
	if hud.hoi.mo:
		return
	ne_con -= delta
	ne_cho -= delta
	if ne_cho <= 0.0 and ne_con > NE_BAO:
		ne_cho = lerpf(0.55, 1.1, ne_con / HN.NE_GIAY)
		var p: Vector3 = nguoi.position + (nguoi.van * 0.55 if randf() < 0.4 else Vector3.ZERO)
		p.y = MatCao.cao_tai(p.x, p.z)
		don_ne.append({"p": p, "t": NE_BAO})
		_vong_do(p)
	for d: Dictionary in don_ne.duplicate():
		d.t -= delta
		if d.t > 0.0:
			continue
		don_ne.erase(d)
		nguoi.tran.no(d.p, 1.1, Color(1.0, 0.6, 0.4))
		if _bang_phang(d.p, nguoi.position) < NE_RONG and nguoi.bat_tu <= 0.0:      # đang lướt thì né được
			ne_trung += 1
			nguoi.nhay = 0.5
			nguoi.tran.rung(0.12)
			chu_noi(nguoi.position, "Trúng %d/%d" % [ne_trung, HN.NE_THUA], Color(1.0, 0.45, 0.35))
			if ne_trung >= HN.NE_THUA:
				ne_con = 0.0
				don_ne.clear()
				ChuyenCanh.bao("Trúng %d đòn rồi! Gặp bé để tập lại." % HN.NE_THUA)
				return
	if ne_con <= 0.0:
		ne_con = 0.0
		HN.viec.xong = true
		HN.luu()
		hud.nhay_nv[2] = 1.2
		ChuyenCanh.bao("Né hết giờ rồi! Quay lại gặp bé.")


# ---------------- trốn tìm ----------------

## Đang trong một lượt chơi (trốn tìm, tập né): đợi xong mới chơi lại được.
func dang_choi() -> bool:
	return dang_tron() or ne_con > 0.0


func goi_y_choi() -> String:
	if ne_con > 0.0:
		return "Né đòn: còn %d giây, trúng %d/%d" % [ceili(ne_con), ne_trung, HN.NE_THUA]
	return goi_y_tron()


func dang_tron() -> bool:
	return is_instance_valid(be_tron) and be_tron.get_meta("hn_tron") == "viec" and not don_be


func bat_dau_tron(be: Node3D) -> void:
	if be.has_meta("hn_goc"):
		be = be.get_meta("hn_goc")
	if is_instance_valid(be_tron):
		_cat_be()
	con_lai = HN.GIAY_TRON
	cuoi_sau = 4.0
	var ds := dat().keys().filter(func(o: Vector2i) -> bool:
		var c := _cho(o)
		var d := c.distance_to(nguoi.position)
		if d < 9.0 or d > 34.0 or _gan_quai(c) < 10.0:
			return false
		for e: Vector2i in [Vector2i.LEFT, Vector2i.RIGHT, Vector2i.UP, Vector2i.DOWN]:      # nép sát một vật gì đó
			if not dat().has(o + e):
				return true
		return false)
	if ds.is_empty():
		ds = dat().keys()
	_dat_be(be, _cho(ds.pick_random()), "viec")


## Tuyến mở đầu ở Chợ Đông: bé nấp gần mấy giỏ quả tới khi được cho kẹo.
func dat_mo_dau() -> void:
	var c := get_tree().current_scene
	if c == null or c.scene_file_path.get_file().get_basename() != HN.DAU_HOI:
		return
	var be := c.get_node_or_null("TreCon") as Node3D
	if be == null:
		return
	if HN.mo_dau in [1, 2, 3]:
		if not is_instance_valid(be_tron):
			var gio_qua := c.get_node_or_null("VatThe/gio_qua_050") as Node3D
			_dat_be(be, cho_canh((gio_qua.position if gio_qua else Vector3(-8, 0, 11)) + Vector3(-1.2, 0, -0.6)), "mo_dau")
	elif is_instance_valid(be_tron) and be_tron.get_meta("hn_tron") == "mo_dau":
		don_be = true


func _dat_be(be: Node3D, p: Vector3, loai: String) -> void:
	be_that = be
	be.visible = false
	be.process_mode = Node.PROCESS_MODE_DISABLED
	be.remove_from_group("nguoi_cho")
	be_tron = NGUOI_CHO.new()
	be_tron.name = "BeTron"
	var a: String = be.anh.resource_path.replace("_ngoi_tay", "").replace("_ngoi", "")      # bé đang ngồi thì đứng dậy đi trốn
	be_tron.anh = load(a)
	be_tron.khoi = load(a.replace(".png", "_khoi.png"))
	be_tron.co = be.co
	be_tron.rieng = 0.0
	be_tron.set_meta("hn_tron", loai)
	be_tron.set_meta("hn_goc", be)
	add_child(be_tron)
	HN.nhuom(be_tron.vl, HN.mau_ao(be_tron))
	be_tron.global_position = p
	don_be = false


func _cat_be() -> void:
	if hud.hoi and hud.hoi.gan_nhat == be_tron:
		hud.hoi.gan_nhat = null
		hud.hoi.bien_hien = 0.0
	if hud.hoi and hud.hoi.npc == be_tron:
		hud.hoi.npc = null
	be_tron.remove_from_group("nguoi_cho")
	be_tron.queue_free()
	be_tron = null
	be_that.visible = true
	be_that.process_mode = Node.PROCESS_MODE_INHERIT
	be_that.add_to_group("nguoi_cho")
	don_be = false


func het_tron(thay: bool) -> void:
	if thay:
		HN.viec.xong = true
		HN.luu()
		don_be = true          # đang nói chuyện với bé: nói xong mới cất
		return
	_cat_be()
	hud._tin("[Hội Nhóc] Hết giờ, bé tự chui ra.", Color(1.0, 0.75, 0.8))
	ChuyenCanh.bao("Hết giờ rồi! Gặp lại bé để chơi lại.")


func goi_y_tron() -> String:
	return "Còn %d giây, cười phía %s" % [ceili(con_lai), _phia(be_tron.global_position)]


func _phia(p: Vector3) -> String:
	var d := p - nguoi.global_position
	var huong := ""
	if absf(d.z) > absf(d.x) * 0.4:
		huong = "bắc" if d.z < 0.0 else "nam"
	if absf(d.x) > absf(d.z) * 0.4:
		var ngang := "đông" if d.x > 0.0 else "tây"
		huong = ngang if huong == "" else ngang + " " + huong
	return huong


func _tron(delta: float) -> void:
	if don_be:
		if not hud.hoi.mo:
			_cat_be()
		return
	if be_tron.get_meta("hn_tron") != "viec" or hud.hoi.mo:
		return
	con_lai -= delta
	cuoi_sau -= delta
	if cuoi_sau <= 0.0:
		cuoi_sau = 5.0
		chu_noi(be_tron.global_position, "Hi hi!", Color(1.0, 0.8, 0.85))
	if con_lai <= 0.0:
		het_tron(false)


# ---------------- mốc 2: kẹo tiếp sức ----------------

func _nem_keo() -> void:
	keo_bay = 0.001
	var ben := 1.0 if trong(nguoi.position + Vector3(2.4, 0, -0.6)) else -1.0
	be_nem = _hinh_be(1)
	be_nem.position = nguoi.position + Vector3(2.4 * ben, 0, -0.6)
	be_nem.modulate.a = 0.0
	keo = _bieu_tuong("res://ui/tui_do/bt_qua_do.png", 0.02)
	keo.visible = false
	chu_noi(be_nem.position, _goi("Huynh, ăn kẹo nè!"), Color(1.0, 0.8, 0.85))


func _keo_tiep_suc(delta: float) -> void:
	if keo_bay <= 0.0:
		if nguoi.mau > 0.0 and nguoi.mau < nguoi.mau_toi_da * YEU and duong.is_empty() and not dang_hoi and nguoi.trang_thai != nguoi.CHET and HN.san_keo():
			_nem_keo()
		return
	keo_bay += delta
	var gx := be_nem.position
	if keo_bay > 0.35 and is_instance_valid(keo):
		var t := clampf((keo_bay - 0.35) / 0.55, 0.0, 1.0)
		keo.visible = true
		keo.position = gx.lerp(nguoi.position, t) + Vector3(0, 1.2 + sin(t * PI) * 1.4, 0)
		if t >= 1.0:
			keo.queue_free()
			keo = null
			if nguoi.mau > 0.0 and nguoi.trang_thai != nguoi.CHET:
				HN.keo_luc = Time.get_unix_time_from_system()
				HN.luu()
				var them: float = nguoi.mau_toi_da * HOI_KEO
				nguoi.mau = minf(nguoi.mau + them, nguoi.mau_toi_da)
				chu_noi(nguoi.position, "+%d" % roundi(them), Color(0.5, 1.0, 0.5))
				hud._tin("[Hội Nhóc] Kẹo tiếp sức! 30 phút nữa có lại.", Color(1.0, 0.75, 0.8))
	if keo_bay > 2.2:
		be_nem.queue_free()
		be_nem = null
		keo_bay = 0.0


# ---------------- mốc 3: bé che cho huynh ----------------

## Nhân vật gọi khi đòn vừa rồi làm cạn máu. true = bé đỡ được.
func do_chi_tu() -> bool:
	if not HN.san_do() or not duong.is_empty():
		return false
	HN.hop_lanh = false
	HN.luu()
	nguoi.mau = 1.0
	if nguoi.cuoi:
		nguoi.xuong_ngua()
	nguoi.day = Vector3.ZERO
	nguoi._doi(nguoi.KEO)
	nguoi.bat_tu = 30.0
	var hop := _bieu_tuong("res://ui/hoi_thoai/bt_tang_qua.png", 0.06)
	hop.position = nguoi.position + Vector3(0, 1.5, 0.3)
	var tw := hop.create_tween()
	tw.tween_property(hop, "scale", Vector3.ONE * 1.8, 0.15)
	tw.tween_property(hop, "scale", Vector3.ZERO, 0.25)
	tw.tween_callback(hop.queue_free)
	if nguoi.tran:
		nguoi.tran.no(nguoi.position, 1.3, Color(1.0, 0.85, 0.5))
	chu_noi(nguoi.position, "Không được đánh nữa!", Color(1.0, 0.85, 0.5))
	hud._tin("[Hội Nhóc] Bé che đòn! Hộp Kho Báu đã vỡ.", Color(1.0, 0.75, 0.8))
	duong = _duong_tranh()
	di_duoc = 0.0
	be_keo = _hinh_be(1)
	return true


## Đường đi bộ tới ô gần nhất cách mọi yêu thú XA_QUAI; không có thì tới ô xa yêu thú nhất.
func _duong_tranh() -> PackedVector3Array:
	var kq := loang(nguoi.position, func(o: Vector2i) -> bool: return _gan_quai(_cho(o)) >= XA_QUAI and _cho(o).distance_to(nguoi.position) > 4.0)
	var tham: Dictionary = kq[0]
	var dich: Variant = kq[1]
	if dich == null:
		var xa := -1.0
		for o: Vector2i in tham:
			var g := minf(_gan_quai(_cho(o)), 999.0)
			if g > xa:
				xa = g
				dich = o
	var ds: PackedVector3Array = []
	var o: Vector2i = dich
	while tham[o] != o:
		ds.append(_cho(o))
		o = tham[o]
	ds.append(nguoi.position)
	ds.reverse()
	return ds


func _keo_nguoi(delta: float) -> void:
	var truoc := nguoi.position
	di_duoc += delta
	var con := TOC_KEO * delta if di_duoc > 0.45 else 0.0      # khựng một nhịp cho kịp thấy bé
	while con > 0.0 and duong.size() > 1:
		var d := duong[1] - nguoi.position
		if d.length() <= con:
			con -= d.length()
			nguoi.position = duong[1]
			duong.remove_at(0)
		else:
			nguoi.position += d.normalized() * con
			con = 0.0
	var di := nguoi.position - truoc
	if di.length() > 0.001:
		be_keo.frame = 5 * be_keo.hframes + int(gio * 16.0) % 8
		be_keo.flip_h = di.x > 0.0
		be_keo.material_override.set_shader_parameter("lat", -1.0 if be_keo.flip_h else 1.0)
		be_keo.position = nguoi.position + di.normalized() * 1.1
		if nguoi.tran and fmod(gio, 0.12) < delta:
			nguoi.tran.bui(nguoi.position)
	else:
		be_keo.position = nguoi.position + Vector3(0.9, 0, -0.2)
	if duong.size() <= 1 and di_duoc > 0.6:
		duong.clear()
		nguoi._doi(nguoi.THUONG)
		nguoi.bat_tu = 2.0
		dang_hoi = true
		be_keo.frame = be_keo.hframes
		chu_noi(be_keo.position, _goi("Huynh nằm nghỉ chút đi!"), Color(1.0, 0.8, 0.85))
		var b := be_keo
		be_keo = null
		var tw := b.create_tween()
		tw.tween_interval(3.0)
		tw.tween_callback(b.queue_free)


func _hoi_dan(delta: float) -> void:
	if nguoi.mau <= 0.0 or nguoi.mau >= nguoi.mau_toi_da * HOI_NAM:
		dang_hoi = false
		return
	nguoi.mau = minf(nguoi.mau + nguoi.mau_toi_da * HOI_GIAY * delta, nguoi.mau_toi_da * HOI_NAM)


# ---------------- chung ----------------

func _process(delta: float) -> void:
	gio += delta
	if not is_instance_valid(nguoi):
		return
	if not mon.is_empty():
		_cham_mon()
	if is_instance_valid(con_be):
		_dat_be_ve(delta)
	if ne_con > 0.0:
		_ne(delta)
	if is_instance_valid(be_tron):
		_tron(delta)
	_keo_tiep_suc(delta)
	for s in [be_nem, be_keo]:
		if is_instance_valid(s):
			s.modulate.a = 1.0
			if s == be_nem:
				s.frame = s.hframes + int(gio * 6.0) % 8


func _physics_process(delta: float) -> void:
	if not is_instance_valid(nguoi):
		return
	if not duong.is_empty():
		_keo_nguoi(delta)
	elif dang_hoi:
		_hoi_dan(delta)


## Hình bé con tới giúp (không bắt chuyện được), cùng cỡ với người trong chợ.
func _hinh_be(hang: int) -> Sprite3D:
	var s := Sprite3D.new()
	var k := HN.khoa_cua(HN.neo.get("canh", ""), HN.neo.get("nut", ""))      # bé người chơi đã chọn; chưa chọn thì Bé Con
	var c: Dictionary = HN.CHINH[k if k != "" else "trung_chau"]
	var ten: String = c.anh
	s.texture = load("res://canh/nguoi/%s.png" % ten)
	s.hframes = s.texture.get_width() / NGUOI_CHO.O
	s.vframes = s.texture.get_height() / NGUOI_CHO.O
	s.frame = hang * s.hframes
	s.pixel_size = 0.0416667
	s.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	s.scale = Vector3(0.88, 1.05, 1.0) * 0.8 * NGUOI_CHO.TI
	s.offset.y = 60.0
	var v := ShaderMaterial.new()
	v.shader = SHADER
	v.set_shader_parameter("anh", s.texture)
	v.set_shader_parameter("khoi", load("res://canh/nguoi/%s_khoi.png" % ten))
	s.material_override = v
	add_child(s)
	return s


## Đổi "Huynh" theo cách bé đang giúp gọi người chơi.
func _goi(s: String) -> String:
	var k := HN.khoa_cua(HN.neo.get("canh", ""), HN.neo.get("nut", ""))
	return s.replace("Huynh", HN._hoa_dau(HN.CHINH[k].goi)) if k != "" else s


## Chữ nổi trên đầu, đủ lâu để đọc.
func chu_noi(p: Vector3, chu: String, mau: Color) -> void:
	var l := Label3D.new()
	l.text = chu
	l.modulate = mau
	l.font = preload("res://ui/phong_chu/ark_pixel_12.ttf")
	l.font_size = 48
	l.outline_size = 12
	l.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	l.pixel_size = 0.01133
	l.billboard = BaseMaterial3D.BILLBOARD_ENABLED
	l.no_depth_test = true
	l.render_priority = 10
	l.outline_render_priority = 9
	add_child(l)
	l.global_position = p + Vector3(0, 2.6, 0.2)
	var tw := l.create_tween()
	tw.tween_property(l, "position:y", l.position.y + 0.5, 1.4).set_ease(Tween.EASE_OUT)
	tw.tween_property(l, "modulate:a", 0.0, 0.3)
	tw.parallel().tween_property(l, "outline_modulate:a", 0.0, 0.3)
	tw.tween_callback(l.queue_free)
