extends CharacterBody3D
## Một con quái: đi dạo, thấy nhân vật thì đuổi, lấy đà rồi đánh, trúng đòn thì văng lùi.

const DUNG_HINH := preload("res://chien_dau/dung_hinh.gd")
# hang = hàng trong quai.png (12 khung mỗi hàng); trung = khung ra đòn.
const LOAI := {
	"ma": {hang = 0, dung = [0, 1], danh = [2, 3, 4, 5, 6], trung = 2, dau = 7, mau = 60.0, toc = 2.7, sat = 14.0, tam = 1.7, cao = 2.5},
	"khi": {hang = 1, dung = [0, 1, 2], danh = [3, 4, 5, 6, 7, 8], trung = 1, dau = 9, mau = 40.0, toc = 3.6, sat = 9.0, tam = 1.5, cao = 2.1},
	"coc": {hang = 2, dung = [0, 1, 2], danh = [5, 6, 7, 8], trung = 1, dau = 3, mau = 80.0, toc = 1.8, sat = 18.0, tam = 1.5, cao = 1.7},
	# Đồng Tuyết Trắng (tools/quai_tuyet.py): bảng hình riêng, có khung đi, chạy, thu mình lấy đà, ngã.
	"soi": {anh = "quai_tuyet", cot = 37, so_hang = 2, chan = 36, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [12, 13, 14, 15, 16, 17, 18, 19], da = [20, 21], danh = [21, 22, 23, 24, 25, 26, 27], trung = 2, dau = 28,
		nga = [29, 30, 31, 32, 33, 34, 35, 36], mau = 70.0, toc = 4.4, sat = 13.0, tam = 1.9, cao = 2.5, bong = 1.7, xa_nha = 17.0},
	"quy": {anh = "quai_tuyet", cot = 37, so_hang = 2, chan = 36, hang = 1, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [15, 16, 17, 18, 19], trung = 1, dau = 20,
		mau = 45.0, toc = 3.3, sat = 11.0, tam = 1.6, cao = 2.6, xa_nha = 17.0, chui = true},
	# Rừng Tro (tools/quai_rung_tro.py): đứng im giả làm cây khô, người tới gần mới mở mắt; người bỏ đi thì về chỗ cũ đứng im lại.
	"yeu_moc": {anh = "yeu_moc", cot = 33, so_hang = 1, chan = 63, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [14, 15, 16, 17, 18, 19], trung = 1, dau = 20,
		nga = [21, 22, 23, 24, 25, 26, 27, 28], gia_cay = [29, 30, 31, 32], mau = 240.0, toc = 2.0, sat = 24.0, tam = 2.9, cao = 5.1, bong = 3.4, than = 0.95, xa_nha = 13.0, nang = true},
	"yeu_moc_nho": {anh = "yeu_moc_nho", cot = 33, so_hang = 1, chan = 39, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [14, 15, 16, 17, 18, 19], trung = 1, dau = 20,
		nga = [21, 22, 23, 24, 25, 26, 27, 28], gia_cay = [29, 30, 31, 32], mau = 85.0, toc = 2.7, sat = 13.0, tam = 2.0, cao = 3.5, bong = 2.2, than = 0.6, xa_nha = 13.0},
	# Bãi San Hô (tools/quai_san_ho.py): kỳ nhông nhiễm độc nấp dưới lạch nước đen; cua đá nằm im như hòn đá rêu.
	"nhong_den": {anh = "nhong_den", cot = 29, so_hang = 1, chan = 29, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [14, 15, 16, 17, 18, 19], trung = 1, dau = 20,
		nga = [21, 22, 23, 24, 25, 26, 27, 28], mau = 75.0, toc = 2.7, sat = 13.0, tam = 2.3, cao = 2.6, bong = 2.4, than = 0.7, xa_nha = 15.0, loi = true},
	"cua_da": {anh = "cua_da", cot = 33, so_hang = 1, chan = 31, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [14, 15, 16, 17, 18, 19], trung = 1, dau = 20,
		nga = [21, 22, 23, 24, 25, 26, 27, 28], gia_cay = [29, 30, 31, 32], mau = 95.0, toc = 2.2, sat = 14.0, tam = 1.9, cao = 3.0, bong = 1.9, than = 0.6, xa_nha = 13.0},
	# Hoàng Sa (tools/quai_hoang_sa.py): bọ cạp vùi mình dưới cát, tới gần thì chui lên; cướp lục xe hàng, đánh thua thì bỏ chạy, không dám vào vòng cát cháy.
	"bo_cap": {anh = "bo_cap", cot = 29, so_hang = 1, chan = 33, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [14, 15, 16, 17, 18, 19], trung = 1, dau = 20,
		nga = [21, 22, 23, 24, 25, 26, 27, 28], mau = 80.0, toc = 3.0, sat = 15.0, tam = 2.3, cao = 3.4, bong = 2.4, than = 0.65, xa_nha = 13.0, loi = true, vui = true},
	"cuop": {anh = "cuop", cot = 37, so_hang = 1, chan = 34, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [12, 13, 14, 15, 16, 17, 18, 19], da = [20, 21, 22], danh = [23, 24, 25, 26, 27], trung = 1, dau = 28,
		luc = [29, 30, 31, 32, 33, 34, 35, 36], mau = 65.0, toc = 3.7, sat = 12.0, tam = 1.9, cao = 3.3, xa_nha = 16.0, chay_tron = true, kieng = true},
	# Đồng Cỏ Chăn Thả (tools/quai_dong_co.py): sói rình đàn bò; bò hoang cào đất lấy đà rồi lao thẳng một mạch, người bước sang bên là trượt.
	"soi_co": {anh = "soi_dong_co", cot = 37, so_hang = 1, chan = 36, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [12, 13, 14, 15, 16, 17, 18, 19], da = [20, 21], danh = [21, 22, 23, 24, 25, 26, 27], trung = 2, dau = 28,
		nga = [29, 30, 31, 32, 33, 34, 35, 36], mau = 72.0, toc = 4.4, sat = 13.0, tam = 1.9, cao = 2.5, bong = 1.7, xa_nha = 15.0},
	"bo_hoang": {anh = "bo_hoang", cot = 45, so_hang = 1, chan = 48, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], phi = [12, 13, 14, 15, 16, 17, 18, 19], da = [20, 21, 22, 23, 24, 25, 26, 27],
		danh = [28, 29, 30, 31, 32, 33, 34, 35], trung = 1, dau = 36, nga = [37, 38, 39, 40, 41, 42, 43, 44], mau = 230.0, toc = 2.3, sat = 26.0, tam = 2.5, cao = 4.6, bong = 2.8, than = 0.85, xa_nha = 13.0, nang = true, lao = true, lay = 1.0},
	# Đầm Độc (tools/quai_dam_doc.py): cóc bị quỷ nhỏ nhập lè lưỡi quất; Thiềm Vương chồm lên đè cả thân xuống; rắn nước mổ nhanh, máu ít.
	"thiem_yeu": {anh = "thiem_yeu", cot = 29, so_hang = 1, chan = 28, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13], danh = [14, 15, 16, 17, 18, 19], trung = 1, dau = 20,
		nga = [21, 22, 23, 24, 25, 26, 27, 28], mau = 90.0, toc = 2.4, sat = 15.0, tam = 2.6, cao = 2.4, bong = 1.8, than = 0.6, xa_nha = 12.0},
	"thiem_vuong": {anh = "thiem_vuong", cot = 29, so_hang = 1, chan = 64, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14, 15, 16, 17], danh = [17, 18, 19], trung = 1, dau = 20,
		nga = [21, 22, 23, 24, 25, 26, 27, 28], mau = 420.0, toc = 1.5, sat = 34.0, tam = 3.4, cao = 5.6, bong = 4.2, than = 1.4, xa_nha = 9.0, nang = true, lay = 1.1},
	"ran_nuoc": {anh = "ran_nuoc", cot = 29, so_hang = 1, chan = 30, hang = 0, dung = [0, 1, 2, 3], di = [4, 5, 6, 7, 8, 9, 10, 11], chay = [4, 5, 6, 7, 8, 9, 10, 11], da = [12, 13, 14], danh = [15, 16, 17, 18, 19], trung = 0, dau = 20,
		nga = [21, 22, 23, 24, 25, 26, 27, 28], mau = 55.0, toc = 3.6, sat = 11.0, tam = 2.4, cao = 2.2, bong = 2.2, than = 0.5, xa_nha = 12.0},
}
const CHAY_TRON := 2.6   # cướp thua chạy bấy nhiêu giây rồi khuất trong bụi cát
const THAY := 6.5      # khoảng cách phát hiện
const BO := 11.0       # xa quá thì thôi đuổi
const LAY_DA := 0.55   # thời gian giơ tay trước khi đánh
const CUA_NE := 0.35   # chớp đỏ bấy nhiêu giây cuối, lướt lúc này là né hoàn hảo

const LAO_XA := 8.2     # bò hoang: người trong khoảng này thì lấy đà húc
const LAO_TOC := 11.5
const LAO_LAU := 0.88   # lao thẳng bấy nhiêu giây rồi khựng lại

const GAN_CAY := 5.6    # yêu mộc giả cây khô: người tới gần chừng này thì tỉnh dậy
const HIEN := 9.5       # quỷ nhỏ nằm dưới khe nứt, người tới gần chừng này thì nhảy lên

const LOI := 7.0        # kỳ nhông nấp dưới nước, người tới gần chừng này thì trồi lên
const CHIM := 2.6       # lúc nấp thì chìm sâu chừng này

enum { DAO, DUOI, DANH, DAU, CHET, BAY, NAP, NHAY, TINH, NGU }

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
var huong_lao := Vector3.RIGHT
var hat_sung := -1.0    # bò hoang: đã trúng (hoặc hết đà), đang hất sừng / khựng lại được bao lâu; âm = đang lao
var so_vong := 0.0      # đứng ngoài vòng kiêng được bao lâu
var huong_tron := Vector3.RIGHT
var treo := 0.0       # bị nhốt trong bong bóng nước, lơ lửng ở độ cao cao_treo
var cao_treo := 0.0
var cham := 0.0        # bị làm chậm (lốc băng Thủy quạt)
var troi := 0.0       # bị dây leo trói chân: đứng yên, không đánh được
var cao_nhay := 0.0
var cao := 0.0        # đang bị hất cao bao nhiêu
var vy := 0.0
var co_goc := Vector3.ONE
var da_danh := false
var khe := Vector3.ZERO     # chỗ chui lên (loài có `chui`)
var dap := Vector3.ZERO     # chỗ đáp xuống sau khi nhảy khỏi khe
var tho := 0.0              # đếm bước chân, đi nhanh thì khung chạy nhanh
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
	h.radius = so.get("than", 0.4)
	h.height = maxf(1.6, h.radius * 2.0 + 0.4)
	vc.shape = h
	vc.position.y = 0.85
	add_child(vc)
	hinh = DUNG_HINH.tao(so.get("anh", "quai"), so.get("cot", 12), so.get("so_hang", 3), true)
	hinh.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	add_child(hinh)
	vl = hinh.material_override
	co_goc = hinh.scale
	bong = nguoi.get_node("BongChan").duplicate()
	bong.scale.x *= so.get("bong", 1.0)
	add_child(bong)
	thanh = _tao_thanh(Color(0.08, 0.05, 0.08), 26, 4, 0)
	thanh_mau = _tao_thanh(Color(0.9, 0.2, 0.2), 24, 2, 1)
	_ve_thanh()
	position.y = MatCao.cao_tai(position.x, position.z)
	if so.has("chui") or so.has("loi"):
		_nap()
	elif so.has("gia_cay"):
		_gia_cay()
		var g := nguoi.position - position
		hinh.visible = g.length() > BO + 2.0 or tran.moi_vao   # mọc lại thì đợi người đi khuất mới hiện
		bong.visible = hinh.visible


## Nằm chờ dưới khe nứt: không thấy, không đánh trúng được.
func _nap() -> void:
	khe = position
	trang_thai = NAP
	hinh.visible = false
	bong.visible = false
	collision_layer = 0
	collision_mask = 0


## Đứng im như một cái cây khô: vẫn chắn đường, nhưng chưa phải là quái.
func _gia_cay() -> void:
	trang_thai = NAP
	dong_ho = 0.0
	velocity = Vector3.ZERO
	van = Vector3.ZERO
	hinh.frame = so.gia_cay[0]
	hinh.position.y = 0.0975 + int(so.chan) * 0.04375
	_ve_thanh()


func _cho_gia_cay(delta: float) -> void:
	var g := nguoi.position - position
	g.y = 0.0
	if not hinh.visible:
		hinh.visible = g.length() > BO + 2.0
		bong.visible = hinh.visible
		return
	if g.length() < GAN_CAY and nguoi.mau > 0.0:
		dong_ho += delta
		if dong_ho > 0.12 + fposmod(nha.x * 0.37 + nha.z * 0.61, 0.5):
			_nhin(g.x)
			_doi(TINH)
			tran.bui(position)


## Tỉnh dậy: hốc mắt mở ra, sáng tím, rút rễ khỏi tro. Ngủ lại thì chạy ngược.
func _tinh_ngu() -> void:
	var ds: Array = so.gia_cay
	var i := int(dong_ho / 0.17)
	if trang_thai == TINH:
		hinh.position.x = 0.05 if int(dong_ho * 40.0) % 2 == 0 else -0.05
		hinh.frame = ds[mini(i, ds.size() - 1)] if i < ds.size() else so.dung[0]
		if dong_ho > 0.95:
			hinh.position.x = 0.0
			tran.hien_so(position + Vector3(0, so.cao - 2.0, 0), "!", Color(0.85, 0.55, 1.0), 1.6)
			tran.rung(0.22 if so.has("nang") else 0.1)
			tran.bui(position)
			_doi(DUOI)
	else:
		hinh.frame = ds[maxi(ds.size() - 1 - i, 0)]
		if i >= ds.size():
			mau = so.mau
			_gia_cay()


func _nhay_len(ra: Vector3) -> void:
	ra.y = 0.0
	dap = tran._cho_trong(khe + ra.normalized().rotated(Vector3.UP, randf_range(-0.9, 0.9)) * randf_range(2.2, 3.4))
	dap.y = 0.0
	nha = dap
	dich = dap
	hinh.visible = true
	hinh.flip_h = dap.x < khe.x
	vl.set_shader_parameter("lat", -1.0 if hinh.flip_h else 1.0)
	_doi(NHAY)


## Quãng nhảy khỏi khe: vọt lên từ dưới đất theo đường cong rồi đáp xuống tuyết.
func _dang_nhay(delta: float) -> void:
	dong_ho += delta
	var t := clampf(dong_ho / 0.62, 0.0, 1.0)
	position = khe.lerp(dap, smoothstep(0.15, 1.0, t))
	cao = lerpf(-2.4, 0.0, t) + sin(t * PI) * 2.3
	vl.set_shader_parameter("cat", Vector4(0, 1, 0, 0.02) if t < 0.5 else Vector4.ZERO)
	bong.visible = t > 0.35
	hinh.frame = so.hang * int(so.cot) + int((so.chay if t < 0.8 else so.dung)[int(t * 7.9) % 4])
	hinh.position.y = 0.0975 + int(so.chan) * 0.04375 + cao
	if t >= 1.0:
		cao = 0.0
		collision_layer = 4
		collision_mask = 1 | 4
		tran.bui(position)
		_doi(DAO)


## Trồi lên khỏi mặt nước tại chỗ, hoặc lặn xuống trở lại; mặt nước đục che phần còn chìm.
func _troi_len(delta: float) -> void:
	dong_ho += delta
	var t := clampf(dong_ho / 0.85, 0.0, 1.0)
	var u := t if trang_thai == NHAY else 1.0 - t
	position.y = MatCao.cao_tai(position.x, position.z)
	cao = -CHIM * (1.0 - smoothstep(0.0, 1.0, u))
	hinh.visible = u > 0.02
	bong.visible = false
	hinh.frame = so.hang * int(so.cot) + int(so.di[int(dong_ho * 9.0) % so.di.size()])
	hinh.position.y = 0.0975 + int(so.chan) * 0.04375 + cao
	var truoc := int((dong_ho - delta) / 0.2)
	if int(dong_ho / 0.2) != truoc:
		_toe_nuoc(0.5 + 0.5 * u)
	if t < 1.0:
		return
	if trang_thai == NHAY:
		cao = 0.0
		bong.visible = true
		collision_layer = 4
		collision_mask = 1 | 4
		tran.hien_so(position + Vector3(0, so.cao - 2.0, 0), "!", Color(1.0, 0.5, 0.45), 1.6)
		_doi(DUOI)
	else:
		mau = so.mau
		position = khe
		cao = 0.0
		_ve_thanh()
		_doi(NAP)
		_nap()


func _toe_nuoc(manh: float) -> void:
	if so.has("vui"):                       # vùi dưới cát thì tung bụi, không phải nước
		tran.bui(position + Vector3(randf_range(-0.9, 0.9), 0, 0.15))
		return
	var l := tran.get_parent().get_node_or_null("LoiNuoc")
	if l:
		l.nuoc_tai(position, manh)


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
	return trang_thai != CHET and trang_thai < NAP


func _physics_process(delta: float) -> void:
	if dung > 0.0:
		dung -= delta
		hinh.position.x = 0.06 if int(dung * 60.0) % 2 == 0 else -0.06
		return
	hinh.position.x = 0.0
	if trang_thai == NAP and so.has("gia_cay"):
		_cho_gia_cay(delta)
		return
	if so.has("loi") and (trang_thai == NHAY or trang_thai == NGU):
		_troi_len(delta)
		return
	if trang_thai == TINH or trang_thai == NGU:
		dong_ho += delta
		_tinh_ngu()
		return
	if trang_thai == NAP:
		var g := nguoi.position - position
		g.y = 0.0
		if g.length() < (LOI if so.has("loi") else HIEN) and nguoi.mau > 0.0 and get_tree().paused == false:
			dong_ho += delta
			if dong_ho > 0.15 + fposmod(khe.x * 0.37 + khe.z * 0.61, 0.8):   # mỗi con chui lên lệch nhau một chút
				if so.has("loi"):
					_nhin(g.x)
					_doi(NHAY)
				else:
					_nhay_len(g)
		return
	if trang_thai == NHAY:
		_dang_nhay(delta)
		return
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
	tho += delta * maxf(van.length(), 0.4)
	var nhay := 0.0
	velocity = Vector3.ZERO
	match trang_thai:
		DAO:
			var toi := dich - position
			toi.y = 0.0
			if toi.length() > 0.3 and dong_ho < (14.0 if so.has("gia_cay") or so.has("loi") else 5.0):
				velocity = toi.normalized() * so.toc * 0.5
				_nhin(toi.x)
				if so.has("di"):
					khung = so.di[int(tho * 5.4) % so.di.size()]
				else:
					nhay = 0.12
			elif so.has("gia_cay"):                     # về tới chỗ cũ thì đứng im lại
				if dong_ho > 0.8 and xa > GAN_CAY + 1.0:
					_doi(NGU)
			elif so.has("loi"):                         # về tới lạch thì lặn xuống nấp lại
				if dong_ho > 0.8 and xa > LOI + 1.0:
					collision_layer = 0
					_doi(NGU)
			elif so.has("luc") and dong_ho < 0.0:        # cúi lục đồ trong lúc rảnh
				var i := int(fposmod(nhip, 2.6) * 6.0)
				if i < so.luc.size():
					khung = so.luc[i]
					_nhin(tran.cho_luc.x - position.x)
			elif dong_ho > 2.0:
				var goc := randf() * TAU
				dich = nha + Vector3(cos(goc), 0, sin(goc)) * randf_range(0.5, 2.5)
				dong_ho = randf_range(-2.0, 0.0)
				if so.has("luc"):
					dich = nha + (dich - nha) * 0.4
					dong_ho = -4.6
			if xa < THAY and nguoi.mau > 0.0 and not (so.has("kieng") and tran.trong_vong(nguoi.position)) and (not so.has("xa_nha") or nguoi.position.distance_to(nha) < so.xa_nha):
				tran.hien_so(position + Vector3(0, so.cao - 2.0, 0), "!", Color(1.0, 0.85, 0.2), 1.4)
				_doi(DUOI)
		DUOI:
			_nhin(v.x)
			if so.has("kieng") and tran.trong_vong(nguoi.position):      # người đã vào vòng cháy: đứng ngoài gườm một lúc rồi bỏ về
				if tran.trong_vong(position, 1.16):
					van = Vector3.ZERO
					so_vong += delta
				else:
					velocity = v.normalized() * so.toc
					khung = so.chay[int(tho * 3.4) % so.chay.size()]
				if so_vong > 2.2:
					so_vong = 0.0
					tran.hien_so(position + Vector3(0, so.cao - 2.0, 0), "...", Color(0.95, 0.9, 0.8), 1.4)
					dich = nha
					_doi(DAO)
			elif xa > BO or nguoi.mau <= 0.0 or (so.has("xa_nha") and position.distance_to(nha) > so.xa_nha):   # rời ổ quá xa thì bỏ về
				dich = nha
				_doi(DAO)
			elif so.has("lao") and xa < LAO_XA:
				if nghi <= 0.0:
					da_danh = false
					hat_sung = -1.0
					_doi(DANH)
				elif xa > so.tam:                           # vừa húc xong: đi vòng lại gần từ từ
					velocity = v.normalized() * so.toc * 0.6
					khung = so.di[int(tho * 4.6) % so.di.size()]
			elif xa > so.tam * 0.85:
				velocity = v.normalized() * so.toc
				if so.has("chay"):
					khung = so.chay[int(tho * 3.4) % so.chay.size()]
				else:
					nhay = 0.16
			elif nghi <= 0.0:
				da_danh = false
				_doi(DANH)
		DANH when so.has("lao"):
			khung = _lao(delta, v, xa)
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
			elif i == 0 and so.has("da"):
				khung = so.da[mini(int(dong_ho / LAY_DA * so.da.size()), so.da.size() - 1)]
			else:
				khung = so.danh[i]
		BAY:
			khung = so.dau
		DAU:
			khung = so.dau
			if dong_ho > 0.32:
				_doi(DUOI)
		CHET when so.has("chay_tron"):                                   # vứt trận mà chạy, khuất dần trong bụi cát
			if v.length() > 0.1 and dong_ho < 0.3:
				huong_tron = -v.normalized()
			velocity = huong_tron * so.toc * 1.9
			_nhin(huong_tron.x)
			khung = so.chay[int(tho * 3.4) % so.chay.size()]
			vl.set_shader_parameter("tan", clampf((dong_ho - CHAY_TRON + 0.7) / 0.7, 0.0, 1.0))
			bong.visible = dong_ho < CHAY_TRON - 0.4
			if int(dong_ho / 0.22) != int((dong_ho - delta) / 0.22):
				tran.bui(position)
			if dong_ho > CHAY_TRON:
				queue_free()
		CHET:
			khung = so.dau
			var nam := 0.0
			if so.has("nga"):                                                  # thú ngã nằm xuống rồi mới tan
				nam = 1.1
				khung = so.nga[mini(int(dong_ho / 0.07), so.nga.size() - 1)]
			vl.set_shader_parameter("tan", clampf((dong_ho - 0.15 - nam) / 0.5, 0.0, 1.0))
			bong.visible = dong_ho < 0.4 + nam
			if dong_ho > 0.8 + nam:
				queue_free()
	_roi(delta)
	van = van.move_toward(velocity, 22.0 * delta) if trang_thai < DAU or (trang_thai == CHET and so.has("chay_tron")) else Vector3.ZERO
	velocity = (van + day) * that
	velocity.y = 0.0
	move_and_slide()
	if so.has("kieng"):
		position = tran.day_khoi_vong(position)
	position.y = MatCao.cao_tai(position.x, position.z)
	cao_nhay = lerpf(cao_nhay, nhay, 1.0 - exp(-12.0 * delta))
	# Ô 96x72, chân ở (48, 64)
	hinh.position.y = 0.0975 + int(so.get("chan", 28)) * 0.04375 + absf(sin(nhip * 9.0)) * cao_nhay + cao
	thanh.position.y = so.cao + cao
	thanh_mau.position.y = so.cao + cao
	hinh.frame = so.hang * int(so.get("cot", 12)) + khung


## Bò hoang húc: cào đất lấy đà (ngắm theo người, gần cuối thì khóa hướng), lao thẳng, trúng thì hất sừng, trượt hoặc đâm vào đá thì khựng lại. Trả về khung hình.
func _lao(delta: float, v: Vector3, xa: float) -> int:
	var lay: float = so.lay
	if dong_ho < lay:
		if dong_ho < lay - 0.22 and xa > 0.1:
			huong_lao = v.normalized()
			_nhin(v.x)
		vl.set_shader_parameter("nhuom", Color(1.8, 0.2, 0.1) if _dang_chop() and int((dong_ho - lay + CUA_NE) * 14.0) % 2 == 0 else Color.BLACK)
		if int(dong_ho / 0.25) != int((dong_ho - delta) / 0.25):
			tran.bui(position + huong_lao * 0.9)
		return so.da[int(dong_ho * 9.0) % so.da.size()]
	vl.set_shader_parameter("nhuom", Color.BLACK)
	if hat_sung < 0.0:
		var truoc := dong_ho - lay
		velocity = huong_lao * LAO_TOC
		van = velocity
		if int(truoc / 0.1) != int((truoc - delta) / 0.1):
			tran.bui(position - huong_lao * 1.2)
		if not da_danh and xa < so.tam and v.dot(huong_lao) > -0.6:
			da_danh = true
			hat_sung = 0.0
			tran.rung(0.3)
			nguoi.trung_don(so.sat * randf_range(0.85, 1.15), huong_lao * 17.0, self)
		elif truoc > LAO_LAU:
			da_danh = true
			hat_sung = 0.45
		elif truoc > 0.12 and get_slide_collision_count() > 0 and get_slide_collision(0).get_normal().dot(huong_lao) < -0.55:
			da_danh = true                                     # đâm đầu vào đá: choáng một lúc
			hat_sung = 0.0
			nghi = 2.4
			tran.rung(0.35)
			tran.bui(position + huong_lao * 1.4)
		return so.phi[int(truoc * 15.0) % so.phi.size()]
	hat_sung += delta
	velocity = huong_lao * LAO_TOC * maxf(0.0, 0.45 - hat_sung) * 0.9
	if hat_sung > 0.95:
		nghi = maxf(nghi, randf_range(1.3, 2.1))
		_doi(DUOI)
	return so.danh[mini(int(hat_sung * 9.0), so.danh.size() - 1)]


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
	if so.has("nang"):                         # cây lớn rễ sâu, hất không lên: chỉ khựng lại
		if not _dang_chop():
			_doi(DAU)
		return
	_doi(BAY)
	vy = luc
	cao = maxf(cao, 0.05)


func _dang_chop() -> bool:
	return trang_thai == DANH and not da_danh and dong_ho >= float(so.get("lay", LAY_DA)) - CUA_NE


## Đòn sắp giáng trúng nhân vật: lướt lúc này là né hoàn hảo.
func sap_trung() -> bool:
	var v := nguoi.position - position
	v.y = 0.0
	if so.has("lao"):                           # bò lao tới: lướt lúc nó đã sát bên mới tính
		return trang_thai == DANH and not da_danh and dong_ho >= so.lay and v.length() < so.tam + 1.9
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
		day = luc * (0.25 if so.has("nang") else 1.0)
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
