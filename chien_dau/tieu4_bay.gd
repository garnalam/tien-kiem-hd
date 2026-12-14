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
##   Kỹ năng nhánh Tiêu (ky_nang/du_lieu.gd, khóa tieu4 trong chuoi):
##   "nay"    Liệt Hỏa Phần Kim: bay thẳng vào con gần nhất, trúng thì nảy sang con kế (so_nay con, trong tam_nay m), rồi về tay.
##   "cua"    Liệt Hỏa Phần Tâm: vọt cao thành vòng cung, cắm xuống chỗ nhắm (dich_dat), xoáy tại chỗ như lưỡi cưa lửa
##            gio_xoay giây (cứa liên tục), rồi về tay.
##   "quanh"  Vạn Thiên Kiếp Hỏa: nhiều phi tiêu bay vòng quanh người, vòng nở dần từ r_dau tới r_cuoi
##            trong gio_quay giây, rồi cùng phóng ra xa (xa) và bay về.
##   "khien"  Hỏa Vũ Hộ Thân: phi tiêu bay vòng sát người như khiên trong gio_quay giây, cứa con nào áp sát.
##   anh / co: đổi hình bay (vd "tieu4_banh" = phi tiêu bốc lửa) và phóng to.
## Hình xoay sẵn 16 góc (tools/ve_tieu4.py), xoay đúng điểm ảnh.

const DUNG_HINH := preload("res://chien_dau/dung_hinh.gd")
const HOA_AN := preload("res://chien_dau/hoa_an.gd")
const BONG_MO := preload("res://chien_dau/bong_mo.gdshader")
const MAU := Color(1.0, 0.55, 0.25)
const PX := 0.04375          # một pixel hình theo chiều đứng (m)

var kieu := "j"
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
var hieu_ung := {}           # kỹ năng: hiệu ứng xấu gây lên con trúng trên đường bay (vd đốt), theo bậc bac
var bac := 1
var ban_kinh := 0.9
var cao := 1.0               # độ cao tâm phi tiêu lúc bay
var anh := ""                # hình bay riêng (rỗng: theo kieu)
var co := 1.0                # phóng to hình
var dich_dat := Vector3.INF  # "cua": chỗ cắm xuống
var cao_nhay := 2.4          # "cua": vọt cao bao nhiêu (m)
var so_nay := 3              # "nay": nảy qua mấy con
var tam_nay := 6.0
var thu := 0                 # "quanh"/"khien": phi tiêu thứ mấy trong so_cung chiếc
var so_cung := 1
var r_dau := 1.0
var r_cuoi := 1.0
var gio_quay := 1.0
var toc_quay := 9.0          # rad/giây
var nhan_quay := 0.35        # mỗi nhát cứa lúc bay vòng, tính theo sat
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
var goc_dau := 0.0
var hoi_cat := {}            # con nào vừa bị cứa lúc bay vòng: tới lúc nào mới cứa lại
var muc: Node3D              # "nay": con đang bay tới
var da_nay := {}
var dang_ve := false
# Class Hỏa Tiêu (combo như Đao Hỏa): trúng thì gắn Hỏa ấn (an), kích nổ ấn (no_an: phần sát thương thêm mỗi tầng),
# ép bẹp (bep), khựng cảnh (dung); lượt về kéo quái về phía người (keo, mét); rời chỗ xoáy thì hất tung (hat_cuoi)
var an := 0
var no_an := 0.0
var bep := 0.0
var dung := 0.0
var keo := 0.0
var hat_cuoi := 0.0
var vet := true              # vệt sáng bám theo đường bay (lõi trắng vàng, viền cam đỏ)
var t_vet := 0.0


func _ready() -> void:
	goc = Vector3(position.x, 0, position.z)
	dich = goc + huong * xa
	if dich_dat != Vector3.INF:
		dich = Vector3(dich_dat.x, 0, dich_dat.z)
	goc_dau = atan2(huong.z, huong.x)
	position = goc
	cu = goc
	match kieu:
		"banh":
			hinh = _hinh("tieu4_banh")
			hinh_tran = _hinh("tieu4_tran")
			hinh.visible = false
			cao = 24 * PX            # lưỡi cưa lăn sát đất (tâm cao 24 px như ảnh duyệt)
		"cua":
			hinh = _hinh("tieu4_banh")
		_:
			hinh = _hinh(anh if anh != "" else "tieu4_xoay")
	hinh.scale *= co
	den = OmniLight3D.new()
	den.light_color = MAU
	den.light_energy = 1.4
	den.omni_range = 3.0 if kieu in ["j", "khien", "quanh", "nay"] else 4.5
	add_child(den)
	_dat_cao(cao)
	if kieu == "nay":
		muc = _con_ke(goc, xa, true)
		if muc == null:
			kieu = "j"       # không có ai để nảy: ném thẳng như thường
	if kieu in ["quanh", "khien"]:
		_bay_vong(0.0)


func _hinh(ten: String) -> Sprite3D:
	var s := DUNG_HINH.tao(ten, 16, 1, false)
	s.material_override.set_shader_parameter("phat", 1.1)
	add_child(s)
	return s


func _dat_cao(y: float) -> void:
	hinh.position.y = y
	if hinh_tran:
		hinh_tran.position.y = y
	den.position.y = y


func _physics_process(delta: float) -> void:
	t += delta
	if vet and kieu != "khien":
		t_vet -= delta
		if t_vet <= 0.0:
			t_vet = 0.03
			_de_vet()
	if kieu in ["quanh", "khien"]:
		_bay_vong(delta)
		return
	if kieu == "nay":
		_nay(delta)
		return
	var t_ve := t - gio_di - gio_xoay
	# Hình xoay: lưỡi cưa theo nhịp hiệu ứng (20 khung/giây), phi tiêu thường xoay nhanh hơn
	var k := int(t * (20.0 if kieu in ["banh", "cua"] else 34.0)) % 16
	hinh.frame = k
	if hinh_tran:
		hinh_tran.frame = k
	if t < gio_di:
		var u := t / gio_di
		position = goc.lerp(dich, 1.0 - (1.0 - u) * (1.0 - u))
		if kieu == "dat":
			_dat_cao(lerpf(1.0, 0.85, u))
		if kieu == "cua":   # vòng cung: vọt lên rồi cắm xuống, chưa cứa ai trên không
			position = goc.lerp(dich, u)
			_dat_cao(lerpf(1.0, 24 * PX, u) + sin(u * PI) * cao_nhay)
		else:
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
			if kieu == "banh":
				_hut(delta)
		if kieu == "cua" and int(t * 6.0) != int((t - delta) * 6.0):
			_lua_dat(dich + Vector3(randf_range(-1.2, 1.2), 0, randf_range(-0.7, 0.7)))
	else:
		if kieu == "cua" and not da_phut:
			da_phut = true
			_tat_vong()
			_dat_cao(1.0)
			if hat_cuoi > 0.0:   # lưỡi cưa bật khỏi đất: lửa phụt, hất tung mọi con trong vòng
				_bung(dich + Vector3(0, 0.8, 0.05), 1.3)
				tran.rung(0.45)
				for q: Node3D in get_tree().get_nodes_in_group("quai"):
					var vh := q.position - dich
					vh.y = 0.0
					if q.con_song() and vh.length() < 2.2 and _danh(q, sat * randf_range(0.95, 1.15), (vh.normalized() if vh.length() > 0.2 else huong) * 3.0, true):
						q.hat_tung(hat_cuoi)
		if kieu == "banh" and not da_phut:
			da_phut = true
			_phut_lua()
		var u := minf(t_ve / gio_ve, 1.0)
		var ve := Vector3(nguoi.position.x, 0, nguoi.position.z)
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
	cu = position


## Tới chỗ xa nhất: JJJ cắm xuống đất bùng lửa; K bùng lửa vòng quanh chỗ xoáy.
func _toi() -> void:
	if kieu == "dat":
		_bung(dich + Vector3(0, 0.9, 0.05), 1.0)
		tran.song_dat(dich, 1.2)
		tran.rung(0.25)
		for i in 6:
			var g := TAU * i / 6.0 + 0.3
			_lua_dat(dich + Vector3(cos(g) * 1.3, 0, sin(g) * 0.9))
		for q: Node3D in get_tree().get_nodes_in_group("quai"):
			var v := q.position - dich
			v.y = 0.0
			if q.con_song() and v.length() < 2.0:
				var h: Vector3 = v.normalized() if v.length() > 0.2 else huong
				if _danh(q, sat * randf_range(0.9, 1.15), h * 9.0, true):
					nguoi.them_kiem_khi(nguoi.kiem_khi_chem)
	elif kieu == "cua":
		_bung(dich + Vector3(0, 0.6, 0.05), 1.2)
		tran.song_dat(dich, 1.4)
		tran.rung(0.35)
		_vong_lua()
		for q: Node3D in get_tree().get_nodes_in_group("quai"):
			var v := q.position - dich
			v.y = 0.0
			if q.con_song() and v.length() < 1.8:
				if _danh(q, sat * randf_range(0.9, 1.15), (v.normalized() if v.length() > 0.2 else huong) * 7.0, true):
					nguoi.them_kiem_khi(nguoi.kiem_khi_chem)
					if not hieu_ung.is_empty():
						tran.gay_hieu_ung(q, hieu_ung, bac)
	elif kieu == "banh":
		for i in 4:
			var g := TAU * i / 4.0 + 0.6
			_lua_dat(dich + Vector3(cos(g) * 0.9, 0, sin(g) * 0.6))
		# vòng lửa bùng quanh chỗ xoáy, mọc từ nhỏ ra
		vong = DUNG_HINH.tao("hoa_tieu_k_vong", 4, 4, false)
		vong.material_override.set_shader_parameter("phat", 1.2)
		vong.offset = Vector2(105 * 0.5 - 53.0, 56.0 - 78 * 0.5)
		vong.position = Vector3(dich.x, 0.02, dich.z - 0.02)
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
			if _danh(q, sat * randf_range(0.95, 1.15), h * 5.0, true):
				nguoi.them_kiem_khi(nguoi.kiem_khi_chem)
				q.hat_tung(8.0)


## Một nhát trúng của phi tiêu: kích nổ / gắn Hỏa ấn, ép bẹp, khựng cảnh. Trả về như trung_don.
func _danh(q: Node3D, luong: float, h: Vector3, nga_hat: bool) -> bool:
	if no_an > 0.0:
		var so_an := HOA_AN.lay(q)
		if so_an > 0:
			luong *= 1.0 + no_an * so_an
			tran._no_an(q.position, so_an, MAU)
	if not q.trung_don(luong, h, nga_hat):
		return false
	if an > 0 and q.con_song():
		HOA_AN.gan(q, an)
	if bep > 0.0:
		q.bep(bep, signf(h.x) if absf(h.x) > 0.05 else 1.0)
	if dung > 0.0:
		tran.dung_hinh(dung)
	return true


## Vệt sáng theo đường bay: bóng phi tiêu cộng sáng, trắng vàng ở gần, ngả cam đỏ rồi tắt.
func _de_vet() -> void:
	var b := Sprite3D.new()
	b.texture = hinh.texture
	b.hframes = hinh.hframes
	b.frame = hinh.frame
	b.pixel_size = hinh.pixel_size
	b.scale = hinh.scale * 0.92
	b.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	var vl := ShaderMaterial.new()
	vl.shader = BONG_MO
	vl.set_shader_parameter("anh", b.texture)
	vl.set_shader_parameter("bong_mau", Color(1.0, 0.92, 0.6))
	vl.set_shader_parameter("mo", 0.75)
	b.material_override = vl
	b.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	tran.add_child(b)
	b.global_position = hinh.global_position + Vector3(0, 0, -0.04)
	var tw := b.create_tween().set_parallel()
	tw.tween_method(DUNG_HINH.chinh.bind(vl, "mo"), 0.75, 0.0, 0.22).set_ease(Tween.EASE_IN)
	tw.tween_method(func(c: Color) -> void: vl.set_shader_parameter("bong_mau", c), Color(1.0, 0.92, 0.6), Color(1.0, 0.35, 0.12), 0.22)
	tw.tween_property(b, "scale", b.scale * 0.6, 0.22)
	tw.chain().tween_callback(b.queue_free)


## Trúng quái trên đường bay; mỗi lượt (đi, về) mỗi con chỉ trúng một lần.
func _trung(da: Dictionary, luong: float, h: Vector3) -> void:
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		var v := q.position - position
		v.y = 0.0
		if da.has(q) or not q.con_song() or v.length() > ban_kinh + 0.35:
			continue
		da[q] = true
		if keo > 0.0 and da == trung_ve:   # lượt về: kéo quái về phía người (dọn đường cho đòn cận chiến)
			var vk: Vector3 = nguoi.position - q.position
			vk.y = 0.0
			if vk.length() > 1.4:
				q.create_tween().tween_property(q, "position", q.position + vk.normalized() * minf(keo, vk.length() - 1.4), 0.18).set_ease(Tween.EASE_OUT)
		if _danh(q, luong * randf_range(0.9, 1.15), h * 6.0, nga or hat):
			nguoi.them_kiem_khi(nguoi.kiem_khi_chem)
			if not hieu_ung.is_empty():
				tran.gay_hieu_ung(q, hieu_ung, bac)
			if hat:
				q.hat_tung(8.5)
			tran.rung(0.12)
		tran.no(position + Vector3(0, cao - 0.3, 0), 0.5, MAU.lightened(0.15))


## Xoáy tại chỗ: cứa mọi con đứng sát.
func _cua() -> void:
	var r := 1.8 if kieu == "cua" else 1.6 if kieu == "banh" else 1.4
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		var v := q.position - position
		v.y = 0.0
		if not q.con_song() or v.length() > r:
			continue
		var h: Vector3 = v.normalized() if v.length() > 0.2 else huong
		if q.trung_don(sat * nhan_xoay * randf_range(0.9, 1.15), h * 2.5, false):
			nguoi.them_kiem_khi(nguoi.kiem_khi_chem * 0.5)
			if kieu == "cua" and not hieu_ung.is_empty():
				tran.gay_hieu_ung(q, hieu_ung, bac)
			tran.no(q.position + Vector3(0, 0.9, -0.2), 0.4, MAU.lightened(0.15))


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
	s.position = Vector3(cho.x, 15 * PX, cho.z)
	s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	tran.add_child(s)
	var tw := s.create_tween()
	tw.tween_property(s, "frame", 15, 16.0 / 20.0).from(0)
	tw.tween_callback(s.queue_free)


## Vòng lửa quanh chỗ phi tiêu xoáy (hoa_tieu_k_vong, hình của chiêu K), mọc từ nhỏ ra.
func _vong_lua() -> void:
	vong = DUNG_HINH.tao("hoa_tieu_k_vong", 4, 4, false)
	vong.material_override.set_shader_parameter("phat", 1.2)
	vong.offset = Vector2(105 * 0.5 - 53.0, 56.0 - 78 * 0.5)
	vong.position = Vector3(dich.x, 0.02, dich.z - 0.02)
	vong.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	vong_co = vong.scale * 1.3
	vong.scale = vong_co * Vector3(0.2, 0.2, 1.0)
	tran.add_child(vong)
	vong.create_tween().tween_property(vong, "scale", vong_co, 0.18).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)


func _tat_vong() -> void:
	if vong:
		var tw := vong.create_tween()
		tw.tween_property(vong, "scale", vong_co * Vector3(1.2, 0.05, 1.0), 0.15)
		tw.tween_callback(vong.queue_free)
		vong = null


## "quanh" / "khien": bay vòng quanh người; hết gio_quay thì "quanh" phóng ra xa rồi về như ném thường.
func _bay_vong(delta: float) -> void:
	var u := clampf(t / gio_quay, 0.0, 1.0)
	var r := lerpf(r_dau, r_cuoi, u * (2.0 - u))
	var g := goc_dau + toc_quay * t
	var tam := Vector3(nguoi.position.x, 0, nguoi.position.z)
	position = tam + Vector3(cos(g), 0, sin(g) * 0.75) * r
	hinh.frame = int(t * 34.0) % 16
	if delta <= 0.0:
		return
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		var v := q.position - position
		v.y = 0.0
		if not q.con_song() or v.length() > ban_kinh + 0.35 or hoi_cat.get(q, 0.0) > t:
			continue
		hoi_cat[q] = t + 0.3
		if q.trung_don(sat * nhan_quay * randf_range(0.9, 1.15), (q.position - tam).normalized() * 4.0, false):
			if an > 0 and q.con_song() and HOA_AN.dem(q) < an:
				HOA_AN.gan(q, 1)
			nguoi.them_kiem_khi(nguoi.kiem_khi_chem * 0.4)
			if not hieu_ung.is_empty():
				tran.gay_hieu_ung(q, hieu_ung, bac)
			tran.no(q.position + Vector3(0, 0.9, -0.2), 0.35, MAU.lightened(0.15))
	if t >= gio_quay:
		if kieu == "quanh" and xa > 0.0:
			# cả bão phi tiêu cùng bung ra theo hướng đang bay, rồi về tay
			kieu = "j"
			huong = Vector3(cos(g), 0, sin(g)).normalized()
			goc = Vector3(position.x, 0, position.z)
			dich = goc + huong * xa
			t = 0.0
			_bung(position + Vector3(0, cao, 0.05), 0.6)
		else:
			_bung(position + Vector3(0, cao, 0.05), 0.5)
			queue_free()


## Con còn sống gần nhất trong tầm chưa bị nảy trúng; truoc_mat: ưu tiên con ở phía trước hướng ném.
func _con_ke(tu: Vector3, tam: float, truoc_mat := false) -> Node3D:
	var tot: Node3D = null
	var gan := INF
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		if not q.con_song() or da_nay.has(q):
			continue
		var v := q.position - tu
		v.y = 0.0
		var d := v.length()
		if d > tam:
			continue
		if truoc_mat and d > 0.5 and v.normalized().dot(huong) < 0.3:
			d += 100.0
		if d < gan:
			gan = d
			tot = q
	return tot


## "nay": lao vào con đang nhắm, trúng thì bùng lửa phá giáp rồi nảy sang con kế; hết lượt nảy thì bay về tay.
func _nay(delta: float) -> void:
	hinh.frame = int(t * 34.0) % 16
	var tam := Vector3(nguoi.position.x, 0, nguoi.position.z)
	if not dang_ve and (muc == null or not is_instance_valid(muc) or not muc.con_song()):
		muc = _con_ke(position, tam_nay)
		if muc == null:
			dang_ve = true
	var toi: Vector3 = tam if dang_ve else Vector3(muc.position.x, 0, muc.position.z)
	var v := toi - position
	v.y = 0.0
	var buoc := (26.0 if dang_ve else 22.0) * delta
	if v.length() <= maxf(buoc, 0.5):
		if dang_ve:
			queue_free()
			return
		da_nay[muc] = true
		if _danh(muc, sat * randf_range(0.9, 1.15), v.normalized() * 6.0, nga):
			nguoi.them_kiem_khi(nguoi.kiem_khi_chem)
			if not hieu_ung.is_empty():
				tran.gay_hieu_ung(muc, hieu_ung, bac)
			tran.rung(0.12)
		_bung(Vector3(muc.position.x, cao, muc.position.z + 0.1), 0.7)
		muc = null
		if da_nay.size() >= so_nay:
			dang_ve = true
		return
	position += v.normalized() * buoc


func _exit_tree() -> void:
	if is_instance_valid(vong):
		vong.queue_free()
