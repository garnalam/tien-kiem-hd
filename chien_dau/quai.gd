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
	var v := nguoi.position - position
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
				if xa < so.tam + 0.4:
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


## Bị làm chậm bấy nhiêu giây (chiêu K Thủy quạt), người phủ màu băng.
func lam_cham(giay: float) -> void:
	if con_song():
		cham = maxf(cham, giay)


## Bị trói chân tại chỗ bấy nhiêu giây (chiêu K Mộc cung).
func troi_chan(giay: float) -> void:
	if con_song():
		troi = maxf(troi, giay)
		if trang_thai == DANH:
			_doi(DUOI)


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
	return _dang_chop() and v.length() < so.tam + 1.2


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
