extends CharacterBody3D
## Một con quái: đi dạo, thấy nhân vật thì đuổi, lấy đà rồi đánh, trúng đòn thì văng lùi.

const DUNG_HINH := preload("res://chien_dau/dung_hinh.gd")
# hang = hàng trong quai.png (12 khung mỗi hàng); trung = khung ra đòn.
const LOAI := {
	"ma": {hang = 0, dung = [0, 1], danh = [2, 3, 4, 5, 6], trung = 2, dau = 7, mau = 60.0, toc = 2.7, sat = 14.0, tam = 1.7, cao = 2.5},
	"khi": {hang = 1, dung = [0, 1, 2], danh = [3, 4, 5, 6, 7, 8], trung = 1, dau = 9, mau = 40.0, toc = 3.6, sat = 9.0, tam = 1.5, cao = 2.1},
	"coc": {hang = 2, dung = [0, 1, 2], danh = [5, 6, 7, 8], trung = 1, dau = 3, mau = 80.0, toc = 1.8, sat = 18.0, tam = 1.5, cao = 1.7},
}
const THAY := 6.5      # khoảng cách phát hiện
const BO := 11.0       # xa quá thì thôi đuổi
const LAY_DA := 0.55   # thời gian giơ tay trước khi đánh
const CUA_NE := 0.35   # chớp đỏ bấy nhiêu giây cuối, lướt lúc này là né hoàn hảo

enum { DAO, DUOI, DANH, DAU, CHET, BAY }

var loai := "ma"
var tran: Node3D
var nguoi: CharacterBody3D
var so: Dictionary
var mau := 1.0
var trang_thai := DAO
var dong_ho := 0.0
var nhip := 0.0
var nghi := 0.0
var nha := Vector3.ZERO
var dich := Vector3.ZERO
var day := Vector3.ZERO
var van := Vector3.ZERO
var dung := 0.0
var treo := 0.0       # bị nhốt trong bong bóng nước, lơ lửng ở độ cao cao_treo
var cao_treo := 0.0
var cham := 0.0        # bị làm chậm (lốc băng Thủy quạt)
var troi := 0.0       # bị dây leo trói chân: đứng yên, không đánh được
var moi := Vector3.ZERO    # chỗ mồi nhử (tượng nước chiêu 3 trượng nữ): đuổi và đánh chỗ này thay vì nhân vật
var moi_giay := 0.0
var mang := 0.0        # đang bị chiêu mang đi (gió cuốn, đứng trên thuyền nước): chỗ đứng do chiêu đặt từng nhịp
var mang_cho := Vector3.ZERO
var mang_cao := 0.0
var mang_goc := 0.0
var mang_dau := true
# Dáng trúng đòn thêm (quai_pu.png, 18 cột): tên -> [cột đầu, số khung]
const DANG := {"cung": [0, 2], "sung": [2, 3], "guc": [5, 5], "lim": [10, 3], "ngu": [13, 5]}
const DAY_LEN := 0.35      # đang nằm mà hết giờ thì gượng dậy bấy lâu
var pu_giay := 0.0         # còn giữ dáng bao lâu: đứng yên, không đánh được
var pu_khung := 0
var pu_dau := 0
var pu_day := false        # hết giờ thì gượng dậy (chiêu thả ra hẳn)
var pu_tinh := false       # trúng đòn là tỉnh ngay (đang ngủ)
var pu_lac := 0.0          # nghiêng ngả sang bên (m)
var anh_thuong: Texture2D
var khoi_thuong: Texture2D
var cao_nhay := 0.0
var cao := 0.0        # đang bị hất cao bao nhiêu
var vy := 0.0
var co_goc := Vector3.ONE
var da_danh := false
var hinh: Sprite3D
var vl: ShaderMaterial
var thanh: Sprite3D
var thanh_mau: Sprite3D
var bong: MeshInstance3D


func _ready() -> void:
	so = LOAI[loai]
	mau = so.mau
	nha = position
	dich = position
	nhip = randf() * 5.0
	motion_mode = CharacterBody3D.MOTION_MODE_FLOATING
	collision_layer = 4
	collision_mask = 1 | 4
	add_to_group("quai")
	var vc := CollisionShape3D.new()
	var h := CapsuleShape3D.new()
	h.radius = 0.4
	h.height = 1.6
	vc.shape = h
	vc.position.y = 0.85
	add_child(vc)
	hinh = DUNG_HINH.tao("quai", 12, 3, true)
	hinh.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	add_child(hinh)
	vl = hinh.material_override
	co_goc = hinh.scale
	anh_thuong = hinh.texture
	khoi_thuong = vl.get_shader_parameter("khoi")
	bong = nguoi.get_node("BongChan").duplicate()
	add_child(bong)
	thanh = _tao_thanh(Color(0.08, 0.05, 0.08), 26, 4, 0)
	thanh_mau = _tao_thanh(Color(0.9, 0.2, 0.2), 24, 2, 1)
	_ve_thanh()


func _tao_thanh(mau_sac: Color, w: int, h: int, uu_tien: int) -> Sprite3D:
	var s := Sprite3D.new()
	var im := Image.create(w, h, false, Image.FORMAT_RGBA8)
	im.fill(mau_sac)
	s.texture = ImageTexture.create_from_image(im)
	s.pixel_size = 0.0416667
	s.centered = false
	s.offset = Vector2(-w / 2.0, -h / 2.0)
	s.region_enabled = true
	s.region_rect = Rect2(0, 0, w, h)
	s.render_priority = uu_tien
	s.position = Vector3(0, so.cao, 0.02 * uu_tien)
	s.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	add_child(s)
	return s


func _ve_thanh() -> void:
	var hien: bool = mau < so.mau and con_song()
	thanh.visible = hien
	thanh_mau.visible = hien
	thanh_mau.region_rect.size.x = maxf(1.0, roundf(24.0 * mau / so.mau))


func con_song() -> bool:
	return trang_thai != CHET


func _physics_process(delta: float) -> void:
	if mang > 0.0:
		_bi_mang(delta)
		return
	if pu_giay > 0.0:
		_giu_dang(delta)
		return
	if dung > 0.0:
		dung -= delta
		hinh.position.x = 0.06 if int(dung * 60.0) % 2 == 0 else -0.06
		return
	hinh.position.x = 0.0
	if troi > 0.0 and cao <= 0.0:
		troi -= delta
		velocity = Vector3.ZERO
		day = Vector3.ZERO
		return
	var that: float = tran.nhip_quai()  # bị né hoàn hảo thì chậm lại
	if cham > 0.0:
		cham -= delta
		that *= 0.4
		vl.set_shader_parameter("bong", 0.45 if cham > 0.0 else 0.0)
	delta *= that
	dong_ho += delta
	nhip += delta
	nghi -= delta
	day = day.move_toward(Vector3.ZERO, 35.0 * delta)
	moi_giay -= delta
	var v := (moi if moi_giay > 0.0 else nguoi.position) - position
	v.y = 0.0
	var xa := v.length()
	var khung: int = so.dung[int(nhip * 5.0) % so.dung.size()]
	var nhay := 0.0
	velocity = Vector3.ZERO
	match trang_thai:
		DAO:
			var toi := dich - position
			toi.y = 0.0
			if toi.length() > 0.3 and dong_ho < 5.0:
				velocity = toi.normalized() * so.toc * 0.5
				_nhin(toi.x)
				nhay = 0.12
			elif dong_ho > 2.0:
				var goc := randf() * TAU
				dich = nha + Vector3(cos(goc), 0, sin(goc)) * randf_range(0.5, 2.5)
				dong_ho = randf_range(-2.0, 0.0)
			if xa < THAY and nguoi.mau > 0.0:
				tran.hien_so(position + Vector3(0, so.cao - 2.0, 0), "!", Color(1.0, 0.85, 0.2), 1.4)
				_doi(DUOI)
		DUOI:
			_nhin(v.x)
			if xa > BO or nguoi.mau <= 0.0:
				dich = nha
				_doi(DAO)
			elif xa > so.tam * 0.85:
				velocity = v.normalized() * so.toc
				nhay = 0.16
			elif nghi <= 0.0:
				da_danh = false
				_doi(DANH)
		DANH:
			var i := 0
			if dong_ho >= LAY_DA:
				i = 1 + int((dong_ho - LAY_DA) / 0.08)
			vl.set_shader_parameter("nhuom", Color(1.8, 0.2, 0.1) if _dang_chop() and int((dong_ho - LAY_DA + CUA_NE) * 14.0) % 2 == 0 else Color.BLACK)
			if i == 1 and dong_ho < LAY_DA + 0.12:
				velocity = v.normalized() * 3.0  # chồm tới
			if not da_danh and i >= so.trung:
				da_danh = true
				if xa < so.tam + 0.4 and moi_giay <= 0.0:
					nguoi.trung_don(so.sat * randf_range(0.85, 1.15), v.normalized() * 10.0, self)
			if i >= so.danh.size():
				nghi = randf_range(0.8, 1.5)
				_doi(DUOI)
			else:
				khung = so.danh[i]
		BAY:
			khung = so.dau
		DAU:
			khung = so.dau
			if dong_ho > 0.32:
				_doi(DUOI)
		CHET:
			khung = so.dau
			vl.set_shader_parameter("tan", clampf((dong_ho - 0.15) / 0.5, 0.0, 1.0))
			bong.visible = dong_ho < 0.4
			if dong_ho > 0.8:
				queue_free()
	_roi(delta)
	van = van.move_toward(velocity, 22.0 * delta) if trang_thai < DAU else Vector3.ZERO
	velocity = (van + day) * that
	velocity.y = 0.0
	move_and_slide()
	position.y = 0.0
	cao_nhay = lerpf(cao_nhay, nhay, 1.0 - exp(-12.0 * delta))
	# Ô 96x72, chân ở (48, 64)
	hinh.position.y = 0.0975 + 28 * 0.04375 + absf(sin(nhip * 9.0)) * cao_nhay + cao
	thanh.position.y = so.cao + cao
	thanh_mau.position.y = so.cao + cao
	hinh.frame = so.hang * 12 + khung


## Chiêu mang quái đi: đặt chỗ đứng, độ cao (m), độ nghiêng (độ) cho nhịp này; dau_: đang nhăn mặt vì đau. Không gọi nữa thì thả ra, đang cao thì rơi xuống.
func mang_di(cho: Vector3, len_cao: float, goc := 0.0, dau_ := true) -> void:
	mang = 0.15
	mang_cho = cho
	mang_cao = len_cao
	mang_goc = goc
	mang_dau = dau_


## Giữ một dáng trúng đòn: ten trong DANG, u 0..1 = chạy tới đâu trong dáng đó (cung, sung, lim thì lặp: u là số khung).
## giay: giữ bao lâu (chiêu gọi lại mỗi nhịp thì để ngắn). day_len: hết giờ thì tự gượng dậy. tinh: trúng đòn là tỉnh.
func dang(ten: String, u: float, giay := 0.1, day_len := false, tinh := false, lac := 0.0) -> void:
	if not con_song():
		return
	var k: Array = DANG[ten]
	pu_dau = k[0]
	pu_khung = k[0] + (posmod(int(u), k[1]) if ten in ["cung", "sung", "lim"] else clampi(int(u * k[1]), 0, k[1] - 1))
	pu_giay = giay
	pu_day = day_len
	pu_tinh = tinh
	pu_lac = lac
	if trang_thai == DANH:
		_doi(DUOI)
	_hien_dang()


func _hien_dang() -> void:
	if hinh.hframes != 18:
		_doi_tam(load("res://chien_dau/quai_pu.png"), load("res://chien_dau/quai_pu_khoi.png"), 18)
	var k := pu_khung
	if pu_day and pu_dau in [5, 13] and pu_giay < DAY_LEN:      # gượng dậy: chạy ngược dáng nằm
		k = pu_dau + clampi(int(5.0 * pu_giay / DAY_LEN), 0, 4)
	hinh.frame = so.hang * 18 + k


func _doi_tam(anh: Texture2D, khoi: Texture2D, cot: int) -> void:
	hinh.frame = 0
	hinh.texture = anh
	hinh.hframes = cot
	vl.set_shader_parameter("anh", anh)
	vl.set_shader_parameter("khoi", khoi)


func _het_dang() -> void:
	pu_giay = 0.0
	pu_lac = 0.0
	if hinh.hframes != 12:
		_doi_tam(anh_thuong, khoi_thuong, 12)


func _giu_dang(delta: float) -> void:
	dung = maxf(dung - delta, 0.0)
	velocity = Vector3.ZERO
	van = Vector3.ZERO
	day = Vector3.ZERO
	_roi(delta)
	_hien_dang()
	hinh.position = Vector3(pu_lac + ((0.06 if int(dung * 60.0) % 2 == 0 else -0.06) if dung > 0.0 else 0.0), 0.0975 + 28 * 0.04375 + cao, 0.0)
	thanh.position.y = so.cao + cao
	thanh_mau.position.y = so.cao + cao
	if trang_thai == CHET:      # gục trong đúng dáng đang giữ
		dong_ho += delta
		vl.set_shader_parameter("tan", clampf((dong_ho - 0.15) / 0.5, 0.0, 1.0))
		bong.visible = dong_ho < 0.4
		if dong_ho > 0.8:
			queue_free()
		return
	pu_giay -= delta
	if pu_giay <= 0.0:
		_het_dang()
		_doi(BAY if cao > 0.0 else DUOI)


## Thả ra ngay: đang cao thì rơi xuống.
func tha_ra() -> void:
	mang = minf(mang, 0.001)


func _bi_mang(delta: float) -> void:
	mang -= delta
	nhip += delta
	dung = maxf(dung - delta, 0.0)
	collision_mask = 1        # bị mang thì xuyên qua con khác, chỉ tường mới cản
	var toi := mang_cho - position
	toi.y = 0.0
	move_and_collide(toi)
	position.y = 0.0
	velocity = Vector3.ZERO
	van = Vector3.ZERO
	day = Vector3.ZERO
	vy = 0.0
	cao = maxf(mang_cao, 0.0)
	hinh.position = Vector3((0.06 if int(dung * 60.0) % 2 == 0 else -0.06) if dung > 0.0 else 0.0, 0.0975 + 28 * 0.04375 + cao, 0.0)
	hinh.rotation.z = deg_to_rad(mang_goc)
	if pu_giay > 0.0:      # bị mang đi trong dáng riêng
		if trang_thai != CHET:
			pu_giay -= delta
		_hien_dang()
		if pu_giay <= 0.0:
			_het_dang()
	if pu_giay <= 0.0:
		hinh.frame = so.hang * 12 + int(so.dau if mang_dau or trang_thai == CHET else so.dung[int(nhip * 5.0) % so.dung.size()])
	thanh.position.y = so.cao + cao
	thanh_mau.position.y = so.cao + cao
	if trang_thai == CHET:
		dong_ho += delta
		vl.set_shader_parameter("tan", clampf((dong_ho - 0.15) / 0.5, 0.0, 1.0))
		bong.visible = dong_ho < 0.4
		if dong_ho > 0.8:
			queue_free()
	if mang <= 0.0:
		collision_mask = 1 | 4
		hinh.rotation.z = 0.0
		if trang_thai != CHET:
			_doi(BAY if cao > 0.0 else DAU)


## Bị hất lên trời thì rơi xuống; bóng vẫn ở mặt đất nên nhìn ra độ cao.
func _roi(delta: float) -> void:
	if treo > 0.0:
		treo -= delta
		vy = 0.0
		cao = move_toward(cao, cao_treo, 3.5 * delta)
		return
	if cao <= 0.0 and vy <= 0.0:
		return
	vy -= 20.0 * delta
	cao += vy * delta
	if cao > 0.0:
		return
	if vy < -12.0:
		tran.song_dat(position, 0.9)
		tran.rung(0.25)
	else:
		tran.bui(position)
	cao = 0.0
	vy = 0.0
	if trang_thai == BAY:
		_doi(DAU)


## Bị nhốt trong bong bóng nước (chiêu K Thủy trượng): nhấc lên lơ lửng bấy nhiêu giây, không đánh được.
func nhot_nuoc(giay: float, len_cao: float) -> void:
	if con_song():
		treo = maxf(treo, giay)
		cao_treo = len_cao
		cao = maxf(cao, 0.05)
		if trang_thai != BAY:
			_doi(BAY)


## Bị làm chậm bấy nhiêu giây (chiêu K Thủy quạt), người phủ màu băng; mau_phu: màu khác (vòng cờ lửa đao nữ).
func lam_cham(giay: float, mau_phu := Color(0.35, 0.7, 1.0)) -> void:
	if con_song():
		vl.set_shader_parameter("bong_mau", mau_phu)
		cham = maxf(cham, giay)


## Bị trói chân tại chỗ bấy nhiêu giây (chiêu K Mộc cung).
func troi_chan(giay: float) -> void:
	if con_song():
		troi = maxf(troi, giay)
		if trang_thai == DANH:
			_doi(DUOI)


## Bị mồi nhử ở cho bấy nhiêu giây.
func bi_du(cho: Vector3, giay: float) -> void:
	moi = cho
	moi_giay = giay


## Chính hình con quái hóa thành nước, dâng dần từ chân lên: 0 = hình thường, 1 = cả người là nước (chiêu 5 trượng nữ).
func hoa_nuoc(muc: float) -> void:
	vl.set_shader_parameter("nuoc", -1.0 if muc <= 0.0 else cao + muc * (so.cao * 1.3 + 0.3))


func hat_tung(luc: float) -> void:
	if not con_song():
		return
	_doi(BAY)
	vy = luc
	cao = maxf(cao, 0.05)


func _dang_chop() -> bool:
	return trang_thai == DANH and not da_danh and dong_ho >= LAY_DA - CUA_NE


## Đòn sắp giáng trúng nhân vật: lướt lúc này là né hoàn hảo.
func sap_trung() -> bool:
	var v := nguoi.position - position
	v.y = 0.0
	return _dang_chop() and moi_giay <= 0.0 and v.length() < so.tam + 1.2


func _nhin(x: float) -> void:
	if absf(x) < 0.15:
		return
	hinh.flip_h = x < 0.0  # hình gốc quay phải
	vl.set_shader_parameter("lat", -1.0 if hinh.flip_h else 1.0)


func _doi(tt: int) -> void:
	trang_thai = tt
	dong_ho = 0.0
	vl.set_shader_parameter("nhuom", Color.BLACK)


func trung_don(luong: float, luc: Vector3, to := false) -> bool:
	if not con_song():
		return false
	# Đang lơ lửng thì đau hơn; đòn nhẹ giữ nó trên không, đòn nặng đập xuống đất
	if pu_tinh and pu_giay > 0.0 and mau > luong:
		_het_dang()
	var lo_lung := cao > 0.1
	if lo_lung:
		luong *= 1.25
		vy = -16.0 if to else maxf(vy, 3.4)
	# Đã giơ tay chớp đỏ thì đòn nhẹ không ngắt được, phải né hoặc đánh nặng
	var li := _dang_chop() and not to and mau > luong
	mau -= luong
	if tran.has_method("danh_trung"):
		tran.danh_trung(self)
	if not li:
		day = luc
	_nhin(-luc.x)
	tran.hien_so(position + Vector3(0, so.cao - 2.0 + cao, 0), str(roundi(luong)), Color(1.0, 0.9, 0.35) if to else Color.WHITE, 1.4 if to else 1.0)
	tran.no(position + Vector3(0, so.cao * 0.4 + cao, 0.3) + luc * 0.04, 0.6)
	vl.set_shader_parameter("trang", 1.0)
	create_tween().tween_method(DUNG_HINH.chinh.bind(vl, "trang"), 1.0, 0.0, 0.18)
	dung = 0.07 if to else 0.035
	hinh.scale = co_goc * Vector3(1.22, 0.8, 1.0)
	create_tween().tween_property(hinh, "scale", co_goc, 0.28).set_ease(Tween.EASE_OUT).set_trans(Tween.TRANS_ELASTIC)
	if not li:
		_doi(CHET if mau <= 0.0 else BAY if lo_lung else DAU)
	if mau <= 0.0:
		collision_layer = 0
		tran.quai_chet(self)
	_ve_thanh()
	return true
