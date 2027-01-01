extends "res://ui/nhiem_vu/kich_goc.gd"
## Bấm đúng lúc: có thứ lao tới (bò, phi tiêu, tấm lưới, cơn gió...), vòng sáng thu nhỏ dần; vòng chạm khít vòng vàng thì bấm phím.
## so.cho: chỗ đứng; so.luot: [{tu: chỗ xuất phát so với cho (hoặc danh sách điểm dội), lau: giây bay, thua: bắt buộc trúng, chu: lời lúc trúng}]
## so.phim: KEY_J sẵn; so.phim_ten; so.do_vat: "bo" "tieu" "luoi" "gio" "nguoi" (so.anh_nguoi, bấm trúng thì người ấy bị hất về) "" ; so.dich: vòng sáng nằm ở chỗ khác (huyệt trên người nằm): mỗi lượt có `cho` riêng
## mỗi lượt đổi được phim, phim_ten, y (vòng cao bao nhiêu); so.dan: [[hình, chỗ, hướng], ...] người đứng quanh; so.nem: bấm trúng thì phi tiêu bay từ mình tới vòng
## so.lai_dau: trượt thì làm lại từ lượt đầu; so.trung, so.truot: lời hiện ra; so.nhac; so.dong: "Giữ chân %d/%d"; so.lui_buoc: bấm trúng thì lùi một bước mà không ngã

const CUA := 0.17              # sớm hoặc muộn bấy nhiêu giây vẫn tính là đúng
const CO := 0.0416667

var luot := 0
var gio := -1.0
var vat: Node3D
var vong_nho: MeshInstance3D
var vong_to: MeshInstance3D
var nam := 0.0
var da_bam := false
var chu: Label3D


func _ready() -> void:
	luot = clampi(int(NV._t().dem), 0, so.luot.size() - 1)
	vong_nho = _vong(0.8, VANG)
	vong_to = _vong(0.8, Color(1, 1, 1, 0.9))
	chu = tao_chu(60)
	chu.text = str(so.get("phim_ten", "J"))
	chu.visible = false
	for d: Array in so.get("dan", []):
		var x := nguoi_dien(d[0], d[1], d[2])
		x.set_process(false)
		HL.buoc(x, Vector3.ZERO, 0.0, 0.0, false)      # đứng yên thì phải tự đặt hình quay đúng hướng
	gio = -1.6
	ChuyenCanh.bao(so.nhac, 6.0)


func _vong(r: float, mau: Color) -> MeshInstance3D:
	var m := MeshInstance3D.new()
	var t := TorusMesh.new()
	t.inner_radius = r - 0.07
	t.outer_radius = r + 0.03
	t.rings = 40
	t.ring_segments = 4
	m.mesh = t
	var v := StandardMaterial3D.new()
	v.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	v.albedo_color = mau
	v.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	v.no_depth_test = true
	v.render_priority = 8
	m.material_override = v
	m.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	m.scale.y = 0.25
	m.visible = false
	add_child(m)
	return m


func dong() -> String:
	return str(so.get("dong", "Đúng lúc %d/%d")) % [luot, so.luot.size()]


func _o() -> Vector3:
	return dat(so.luot[mini(luot, so.luot.size() - 1)].get("cho", so.cho))


func _process(delta: float) -> void:
	var n := nv()
	if het or ban():
		return
	if not dang_khoa:                       # phải tới đúng chỗ mới bắt đầu
		if Vector2(n.global_position.x - so.cho.x, n.global_position.z - so.cho.z).length() > float(so.get("tam", 2.2)) or n.trang_thai != n.THUONG:
			return
		n.global_position = dat(so.cho)
		khoa(true)
		gio = -1.2
	var lu: Dictionary = so.luot[luot]
	var phim: Key = lu.get("phim", so.get("phim", KEY_J))
	var nhan := bam(phim)
	chu.text = str(lu.get("phim_ten", so.get("phim_ten", "J")))
	if nam > 0.0:                            # vừa bị húc ngã
		nam -= delta
		if nam <= 0.0:
			n._doi(n.THUONG)
			n.global_position = dat(so.cho)
			gio = -1.0
		return
	var truoc := gio
	gio += delta
	if gio < 0.0:
		if nhan and so.get("do_vat", "") == "":
			pass
		return
	if truoc < 0.0:
		da_bam = false
		_tha(lu)
	var lau: float = lu.lau
	var u := gio / lau
	var o := _o() + Vector3(0, float(lu.get("y", 0.12)), 0)
	vong_nho.visible = true
	vong_to.visible = true
	vong_nho.global_position = o
	vong_to.global_position = o
	var k := maxf(1.0 + (1.0 - u) * 3.4, 0.6)
	vong_to.scale = Vector3(k, 0.25, k)
	var dung_luc := absf(gio - lau) <= CUA
	vong_nho.material_override.albedo_color = Color(0.5, 1.0, 0.55) if dung_luc else VANG
	chu.visible = lau - gio < 0.55
	chu.global_position = o + Vector3(0, 3.4 if not lu.has("cho") else 1.8, 0.3)
	_bay(lu, u)
	if nhan and not da_bam and not lu.get("thua", false):
		da_bam = true
		if dung_luc:
			_trung(lu)
			return
		noi(o + Vector3(0, 1.6, 0), "Sớm quá!" if gio < lau else "Muộn rồi!", Color(1.0, 0.75, 0.6), 1.2)
	if gio > lau + CUA:
		_truot(lu)


func _tha(lu: Dictionary) -> void:
	if is_instance_valid(vat):
		vat.queue_free()
	vat = null
	var tran: Node3D = nv().tran
	match str(so.get("do_vat", "")):
		"bo":
			var s: Dictionary = preload("res://chien_dau/quai.gd").LOAI.bo_hoang
			vat = preload("res://chien_dau/dung_hinh.gd").tao(s.anh, s.cot, s.so_hang, true)
			vat.scale *= float(lu.get("to", 1.0))
			add_child(vat)
		"tieu":
			vat = tran.mat_phang("tieu_bay", self, Vector3.RIGHT, Vector2(2.0, 0.67), 0.55)
		"luoi":
			vat = _luoi()
		"nguoi":
			vat = nguoi_dien(str(lu.get("anh", so.get("anh_nguoi", "ban_nam"))), so.cho + lu.tu)
	_bay(lu, 0.0)
	if vat:
		vat.reset_physics_interpolation()


func _luoi() -> Node3D:
	var a := Image.create(34, 34, false, Image.FORMAT_RGBA8)
	for y in 34:
		for x in 34:
			var r := Vector2(x - 16.5, y - 16.5).length()
			if r < 16.0 and ((x + y) % 6 == 0 or (x - y + 60) % 6 == 0 or r > 14.6):
				a.set_pixel(x, y, Color8(226, 214, 176) if r < 14.6 else Color8(120, 92, 60))
	var s := Sprite3D.new()
	s.texture = ImageTexture.create_from_image(a)
	s.pixel_size = CO * 1.6
	s.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	s.alpha_cut = SpriteBase3D.ALPHA_CUT_DISCARD
	s.shaded = true
	add_child(s)
	return s


## Vị trí của thứ đang lao tới lúc đi được u phần đường.
func _duong(lu: Dictionary, u: float) -> Vector3:
	var ds: Array = lu.tu if lu.tu is Array else [lu.tu]
	var diem: Array[Vector3] = []
	for d: Vector3 in ds:
		diem.append(dat(so.cho + d))
	diem.append(_o())
	var t := clampf(u, 0.0, 1.0) * (diem.size() - 1)
	var i := mini(int(t), diem.size() - 2)
	return diem[i].lerp(diem[i + 1], t - i)


func _bay(lu: Dictionary, u: float) -> void:
	var tran: Node3D = nv().tran
	if so.get("do_vat", "") == "gio":
		if int(gio / 0.09) != int((gio - 0.02) / 0.09):
			tran.bui(_duong(lu, u) + Vector3(randf_range(-1.2, 1.2), randf_range(0.2, 1.6), randf_range(-1.2, 1.2)))
		return
	if vat == null:
		return
	var p := _duong(lu, u)
	var h := _duong(lu, minf(u + 0.02, 1.0)) - _duong(lu, maxf(u - 0.02, 0.0))
	match str(so.do_vat):
		"bo":
			var s: Dictionary = preload("res://chien_dau/quai.gd").LOAI.bo_hoang
			vat.global_position = p + Vector3(0, 0.0975 + s.chan * 0.04375 * float(lu.get("to", 1.0)), 0) - h.normalized() * 1.3
			vat.frame = s.di[int(gio * (9.0 + 9.0 * u)) % s.di.size()]
			vat.flip_h = h.x < 0.0
			if int(gio / 0.16) != int((gio - 0.02) / 0.16):
				tran.bui(p - h.normalized() * 1.8)
		"tieu":
			vat.global_position = p + Vector3(0, 1.3, 0)
			vat.basis = Basis(Vector3.RIGHT, 0.55) * Basis(Vector3.UP, atan2(-h.z, h.x))
			if lu.tu is Array:
				var n: int = lu.tu.size()
				if int(u * n) != int((u - 0.02) * n) and u < 1.0 and u > 0.03:
					tran.no(p + Vector3(0, 1.3, 0), 0.5, Color(1.0, 0.7, 0.35))
		"luoi":
			vat.global_position = p + Vector3(0, 1.4 + 1.6 * sin(clampf(u, 0.0, 1.0) * PI), 0.2)
			vat.rotation.z = u * 5.0
			vat.scale = Vector3.ONE * (0.4 + 0.8 * clampf(u, 0.0, 1.0))
		"nguoi":
			HL.buoc(vat, h, 0.0, 0.016)
			vat.global_position = p - h.normalized() * 0.9


func _an_vong() -> void:
	vong_nho.visible = false
	vong_to.visible = false
	chu.visible = false


func _trung(lu: Dictionary) -> void:
	_an_vong()
	var tran: Node3D = nv().tran
	var o := _o()
	tran.no_vang(o + Vector3(0, 1.2, 0.2), 0.9)
	tran.vong_phep(o, 2.6, 0.6, VANG)
	tran.rung(0.18)
	noi(o + Vector3(0, 1.4, 0), str(lu.get("chu", so.get("trung", "Đúng lúc!"))), VANG, 1.5)
	if so.get("nem", false):
		var t: Node3D = tran.mat_phang("tieu_bay", self, o - nv().global_position, Vector2(1.5, 0.5), 0.55)
		t.global_position = nv().global_position + Vector3(0, 1.3, 0)
		var tn := t.create_tween()
		tn.tween_property(t, "global_position", o + Vector3(0, float(lu.get("y", 1.2)), 0), 0.14)
		tn.tween_callback(t.queue_free)
	if so.get("lui_buoc", false):
		var h := _duong(lu, 1.0) - _duong(lu, 0.9)
		create_tween().tween_property(nv(), "global_position", dat(so.cho + h.normalized() * 0.8), 0.2)
	if is_instance_valid(vat):
		if so.get("do_vat", "") in ["bo", "nguoi"]:               # khựng lại rồi quay về
			var v := vat
			var tu := _duong(lu, 0.0)
			var tw := v.create_tween()
			tw.tween_interval(0.5)
			tw.tween_property(v, "global_position", Vector3(tu.x, v.global_position.y, tu.z), 1.2)
			tw.tween_callback(v.queue_free)
			if v is Sprite3D:
				v.flip_h = not v.flip_h
		else:
			vat.queue_free()
		vat = null
	luot += 1
	NV.ghi_kich(luot)
	gio = -1.3
	if luot >= so.luot.size():
		khoa(false)
		xong(1.6)


func _truot(lu: Dictionary) -> void:
	_an_vong()
	var n := nv()
	n.tran.rung(0.3)
	n.tran.bui(n.global_position)
	if is_instance_valid(vat):
		vat.queue_free()
	vat = null
	if lu.get("thua", false):
		noi(n.global_position + Vector3(0, 1.0, 0), str(lu.get("chu", "Dính rồi!")), Color(1.0, 0.7, 0.5), 1.5)
		luot += 1
		NV.ghi_kich(luot)
	else:
		noi(n.global_position + Vector3(0, 1.0, 0), str(so.get("truot", "Trượt rồi!")), Color(1.0, 0.7, 0.5), 1.3)
		if so.get("lai_dau", false):
			luot = 0
			NV.ghi_kich(0)
	if so.get("nga", true):
		n._doi(n.KEO)
		nam = 1.1
	else:
		gio = -1.0
