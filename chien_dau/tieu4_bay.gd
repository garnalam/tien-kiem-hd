extends Node3D
## Phi tiêu 4 cánh của nữ Hỏa (hoa_tieu4) bay như boomerang: ra chậm dần, có khi xoáy tại chỗ, rồi bay về người nhanh dần.
## Trúng được cả lượt đi lẫn lượt về; lúc xoáy tại chỗ thì cứa liên tục quái đứng gần. Về tới người thì biến mất
## (phi tiêu lại nằm sau lưng như hình nhân vật).
## kieu:
##   "j"    J / JJ / hất / phản công: bay ngang tầm tay, quanh phi tiêu có vòng lửa xoáy (tieu4_xoay.png).
##   "dat"  JJJ: phóng chếch xuống đất phía trước, bùng lửa, xoáy tại chỗ giữa vòng lửa đất rồi bay về.
##   "banh" K "Bánh xe lửa": rời tay còn trơn (tieu4_tran.png), bay ra một đoạn thì bùng lửa thành lưỡi cưa lửa
##          (tieu4_banh.png, hiệu ứng PixelLab), lăn sát đất để lại lửa cháy (tieu4_dat.png), tới đích xoáy tại chỗ,
##          rồi bay về; gần tới tay thì tắt lửa. Người ném giữ dáng tay vươn ra tới khi phi tiêu về (nhan_vat.gd).
## Hình xoay sẵn 16 góc (tools/ve_tieu4.py), xoay đúng điểm ảnh.

const DUNG_HINH := preload("res://chien_dau/dung_hinh.gd")
const MAU := Color(1.0, 0.55, 0.25)
const PX := 0.04375          # một pixel hình theo chiều đứng (m)

var kieu := "j"
var bo := "tieu4"           # bộ hình phi tiêu: tieu4 (nữ, vàng) / tieu4_nam (sắt đen viền đỏ)
var cay := ""                # đang cầm phi tiêu khác cây môn phái: trang_bi/<người>/bay_<bậc>.png (3 hàng: trơn, vòng lửa nhỏ, lưỡi cưa lửa)
var ti_le := 1.0             # cỡ theo người ném
var huong := Vector3.LEFT    # hướng bay trên mặt đất
var xa := 7.0                # bay ra bao xa (m)
var gio_di := 0.45
var gio_xoay := 0.0          # xoáy tại chỗ bao lâu
var gio_ve := 0.42
var sat := 12.0
var nhan_xoay := 0.4         # mỗi nhát cứa lúc xoáy tại chỗ, tính theo sat
var nhan_ve := 0.8           # lượt về, tính theo sat
var hat := false             # trúng thì hất tung
var nga := false             # trúng thì quái ngã
var ban_kinh := 0.9
var cao := 1.0               # độ cao tâm phi tiêu lúc bay
var tran: Node3D
var nguoi: CharacterBody3D

var goc := Vector3.ZERO      # chỗ rời tay (mặt đất)
var dich := Vector3.ZERO     # chỗ bay ra xa nhất / xoáy tại chỗ (mặt đất)
var t := 0.0
var trung_di := {}
var trung_ve := {}
var t_cua := 0.0
var hinh: Sprite3D
var hinh_tran: Sprite3D      # K: phi tiêu trơn
var den: OmniLight3D
var da_toi := false
var da_bung := false
var da_tat := false
var di_lua := 0.0            # K: quãng đã lăn kể từ đốm lửa đất trước
var cu := Vector3.ZERO
var vong: Sprite3D           # K: vòng lửa quanh chỗ xoáy (PixelLab)
var vong_co := Vector3.ONE
var da_phut := false
var ve: Node3D               # bộ vẽ mực và tia mài (ve_tieu.gd) khi đang dùng bộ chiêu mới; null: quầng lửa cũ


func _ready() -> void:
	goc = position
	dich = goc + huong * xa
	position = goc
	cu = goc
	match kieu:
		"banh":
			hinh = _hinh("_banh")
			hinh_tran = _hinh("_tran")
			hinh.visible = false
			cao = 24 * PX * ti_le    # lưỡi cưa lăn sát đất (tâm cao 24 px như ảnh duyệt)
		_:
			hinh = _hinh("_tran" if ve else "_xoay")
	den = OmniLight3D.new()
	den.light_color = MAU
	den.light_energy = 1.4
	den.omni_range = 3.0 if kieu == "j" else 4.5
	add_child(den)
	_dat_cao(cao)


func _hinh(ten: String) -> Sprite3D:
	var s := DUNG_HINH.tao(bo + ten, 16, 1, false)
	if cay != "":
		s.texture = load(cay)
		s.vframes = 3
		s.set_meta("hang", ["_tran", "_xoay", "_banh"].find(ten) * 16)
		s.frame = s.get_meta("hang")
		s.material_override.set_shader_parameter("anh", s.texture)
	s.material_override.set_shader_parameter("phat", 1.1)
	s.scale *= ti_le
	add_child(s)
	return s


func _dat_cao(y: float) -> void:
	hinh.position.y = y
	if hinh_tran:
		hinh_tran.position.y = y
	den.position.y = y


func _physics_process(delta: float) -> void:
	t += delta
	var t_ve := t - gio_di - gio_xoay
	# Hình xoay: lưỡi cưa theo nhịp hiệu ứng (20 khung/giây), phi tiêu thường xoay nhanh hơn
	var k := int(t * (20.0 if kieu == "banh" else 34.0)) % 16
	hinh.frame = k + int(hinh.get_meta("hang", 0))
	if hinh_tran:
		hinh_tran.frame = k + int(hinh_tran.get_meta("hang", 0))
	if t < gio_di:
		var u := t / gio_di
		position = goc.lerp(dich, 1.0 - (1.0 - u) * (1.0 - u))
		if kieu == "dat":
			_dat_cao(lerpf(1.0, 0.85, u))
		_trung(trung_di, sat, huong)
	elif t_ve < 0.0:
		position = dich
		if not da_toi:
			da_toi = true
			_toi()
		t_cua -= delta
		if t_cua <= 0.0:
			t_cua = 0.15
			_cua()
		if vong:
			vong.frame = int(t * 24.0) % 16
			_hut(delta)
	else:
		if kieu == "banh" and not da_phut:
			da_phut = true
			_phut_lua()
		var u := minf(t_ve / gio_ve, 1.0)
		var ve := nguoi.position
		position = dich.lerp(ve, u * u)
		if kieu == "dat":
			_dat_cao(lerpf(0.85, 1.0, u))
		var v := ve - position
		_trung(trung_ve, sat * nhan_ve, v.normalized() if v.length() > 0.1 else huong)
		if kieu == "banh" and not da_tat and u > 0.72:
			da_tat = true          # gần tới tay thì tắt lửa
			hinh.visible = false
			hinh_tran.visible = true
			den.light_energy = 0.8
		if u >= 1.0 or (u > 0.5 and v.length() < 0.5):
			queue_free()
			return
	if kieu == "banh":
		if not da_bung and t >= 0.15:
			da_bung = true
			hinh.visible = true
			hinh_tran.visible = false
			den.light_energy = 3.0
			_bung(position + Vector3(0, cao, 0.05), 1.0)
			tran.rung(0.15)
		# lăn tới đâu lửa cháy trên đất tới đó (chỉ lượt đi)
		if da_bung and t < gio_di:
			di_lua += position.distance_to(cu)
			if di_lua >= 0.45:
				di_lua = 0.0
				_lua_dat(position + Vector3(randf_range(-0.1, 0.1), 0, 0.02))
	if is_instance_valid(ve) and not (da_toi and t_ve < 0.0):
		ve.theo(get_instance_id(), position + Vector3(0, hinh.position.y, 0.05), 6.0, 0.14, 0.62 * ti_le, 0.7)
	cu = position


## Tới chỗ xa nhất: JJJ cắm xuống đất bùng lửa; K bùng lửa vòng quanh chỗ xoáy.
func _toi() -> void:
	if kieu == "dat":
		if is_instance_valid(ve):
			var g0 := randf() * TAU
			ve.xoay(dich + Vector3(0, hinh.position.y, 0.05), gio_xoay, 0.6)
			ve.cung(dich + Vector3(0, 0.1, 0), 3, true, 0.35, 1.9, func(k: float) -> Array: return [lerpf(0.7, 1.9, sqrt(k)), g0 - k * 3.0, 1.5, 8.0 * (1.0 - k * 0.8)])
			ve.toe(dich + Vector3(0, 0.6, 0.1), 22, 3.0, 7.0)
			ve.vong(dich, 2.0, 0.35)
		else:
			_bung(dich + Vector3(0, 0.9, 0.05), 1.0)
			tran.song_dat(dich, 1.2)
		tran.rung(0.25)
		for i in 3 if is_instance_valid(ve) else 6:
			var g := TAU * i / (3.0 if is_instance_valid(ve) else 6.0) + 0.3
			_lua_dat(dich + Vector3(cos(g) * 1.3, 0, sin(g) * 0.9))
		for q: Node3D in get_tree().get_nodes_in_group("quai"):
			var v := q.position - dich
			v.y = 0.0
			if q.con_song() and v.length() < 2.0:
				var h: Vector3 = v.normalized() if v.length() > 0.2 else huong
				if _danh(q, sat * randf_range(0.9, 1.15), h * 9.0, true):
					nguoi.hoi_noi_luc(nguoi.noi_luc_chem)
	elif kieu == "banh":
		for i in 4:
			var g := TAU * i / 4.0 + 0.6
			_lua_dat(dich + Vector3(cos(g) * 0.9, 0, sin(g) * 0.6))
		# vòng lửa bùng quanh chỗ xoáy, mọc từ nhỏ ra
		vong = DUNG_HINH.tao("hoa_tieu_k_vong", 4, 4, false)
		vong.material_override.set_shader_parameter("phat", 1.2)
		vong.offset = Vector2(105 * 0.5 - 53.0, 56.0 - 78 * 0.5)
		vong.position = Vector3(dich.x, dich.y + 0.02, dich.z - 0.02)
		vong.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
		vong_co = vong.scale * 1.3
		vong.scale = vong_co * Vector3(0.2, 0.2, 1.0)
		tran.add_child(vong)
		vong.create_tween().tween_property(vong, "scale", vong_co, 0.18).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)
		tran.rung(0.2)


## K: quái quanh vòng lửa bị hút dần vào chỗ bánh xoáy.
func _hut(delta: float) -> void:
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		if not q.con_song():
			continue
		var v := dich - q.position
		v.y = 0.0
		var d := v.length()
		if d < 4.0 and d > 0.5:
			q.position += v / d * minf(2.6 * delta, d - 0.5)


## K: bánh rời chỗ xoáy, vòng lửa phụt thành sáu cột lửa hất tung quái trong vòng.
func _phut_lua() -> void:
	if vong:
		var tw := vong.create_tween()
		tw.tween_property(vong, "scale", vong_co * Vector3(1.3, 0.05, 1.0), 0.15)
		tw.tween_callback(vong.queue_free)
		vong = null
	tran.rung(0.4)
	tran.no(dich + Vector3(0, 1.0, 0.2), 1.1, MAU)
	for i in 6:
		var g := TAU * i / 6.0 + 0.3
		var s: Sprite3D = tran.hieu_ung_dat("hoa_dai_dao_k_cot", 4, 4, 16, 72, 112, Vector2(36, 100),
			dich + Vector3(cos(g) * 2.0, 0, sin(g) * 1.0), 20.0, i % 2 == 0, 1.25)
		s.scale *= 1.15
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		var v := q.position - dich
		v.y = 0.0
		if q.con_song() and v.length() < 2.7:
			var h: Vector3 = v.normalized() if v.length() > 0.2 else huong
			if q.trung_don(sat * randf_range(0.95, 1.15), h * 5.0, true):
				nguoi.hoi_noi_luc(nguoi.noi_luc_chem)
				q.hat_tung(8.0)


## Trúng quái trên đường bay; mỗi lượt (đi, về) mỗi con chỉ trúng một lần.
func _trung(da: Dictionary, luong: float, h: Vector3) -> void:
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		var v := q.position - position
		v.y = 0.0
		if da.has(q) or not q.con_song() or v.length() > ban_kinh + 0.35:
			continue
		da[q] = true
		if _danh(q, luong * randf_range(0.9, 1.15), h * 6.0, nga or hat):
			nguoi.hoi_noi_luc(nguoi.noi_luc_chem)
			if hat:
				q.hat_tung(8.5)
			tran.rung(0.12)
		_chop(q, position + Vector3(0, cao - 0.3, 0), 0.5)


## Xoáy tại chỗ: cứa mọi con đứng sát.
func _cua() -> void:
	var r := 1.6 if kieu == "banh" else 1.4
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		var v := q.position - position
		v.y = 0.0
		if not q.con_song() or v.length() > r:
			continue
		var h: Vector3 = v.normalized() if v.length() > 0.2 else huong
		if _danh(q, sat * nhan_xoay * randf_range(0.9, 1.15), h * 2.5, false):
			nguoi.hoi_noi_luc(nguoi.noi_luc_chem * 0.5)
			_chop(q, q.position + Vector3(0, 0.9, -0.2), 0.4)


func _danh(q: Node3D, luong: float, luc: Vector3, nang: bool) -> bool:
	tran.no_an = is_instance_valid(ve)      # có nhát cứa mực riêng rồi, tắt chớp chung
	var dinh: bool = q.trung_don(luong, luc, nang)
	tran.no_an = false
	return dinh


func _chop(q: Node3D, p: Vector3, co: float) -> void:
	if is_instance_valid(ve):
		ve.trung(q.position + Vector3(0, 0.95 + q.cao, 0.3))
	else:
		tran.no(p, co, MAU.lightened(0.15))


## Chớp bùng lửa (tieu4_bung.png, 9 khung).
func _bung(cho: Vector3, co: float) -> void:
	var s := DUNG_HINH.tao("tieu4_bung", 9, 1, false)
	s.material_override.set_shader_parameter("phat", 1.15)
	s.scale *= co
	s.position = cho
	s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	tran.add_child(s)
	var tw := s.create_tween()
	tw.tween_property(s, "frame", 8, 9.0 / 20.0).from(0)
	tw.tween_callback(s.queue_free)


## Đốm lửa cháy trên đất (tieu4_dat.png, 16 khung): gốc lửa ở hàng 39 của ô 48, tức thấp hơn tâm ô 15 px.
func _lua_dat(cho: Vector3) -> void:
	var s := DUNG_HINH.tao("tieu4_dat", 16, 1, false)
	s.material_override.set_shader_parameter("phat", 1.1)
	s.position = MatCao.san(cho) + Vector3(0, 15 * PX, 0)
	s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	tran.add_child(s)
	var tw := s.create_tween()
	tw.tween_property(s, "frame", 15, 16.0 / 20.0).from(0)
	tw.tween_callback(s.queue_free)


func _exit_tree() -> void:
	if is_instance_valid(vong):
		vong.queue_free()
