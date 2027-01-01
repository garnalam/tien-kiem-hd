extends Node3D
## Phái Tiêu, lối chơi HỒI TIÊU (Dạ Ảnh học bắt trước, học ném sau, ném đâu cũng gọi về được; cây tiêu của Nhật Sa đi trọn một vòng rồi về từ phía địch quên nhìn):
## phi tiêu ném ra xuyên qua quái rồi cắm lại trên đất, cháy tại chỗ; gọi một tiếng thì tất cả bay về tay, cứa qua lưng mọi con đứng giữa đường.
## NHẶT TIÊU: phi tiêu nằm dưới đất mà về được tới tay (đi ngang nhặt lên, hay chiêu 2, 3, 5 gọi về) thì chiêu đánh mạnh thêm một bậc, cộng dồn tới 8. Để nguội quá LAU giây thì nó tan, không tính.
## Hiệu ứng (đuôi mực, tia mài, nhát cứa): ve_tieu.gd.
## Sống theo người (nhan_vat.gd tạo khi bộ chiêu có "hoi_tieu"). chieu_moi_tieu.gd gọi nem(), xoe(), goi_ve(), quy_tam(), bat_buff(); nhan_vat.gd gọi nem_them() ở J thứ ba, them_j() ở mỗi đòn J, K.

const TV := preload("res://nhan_vat/tu_vi.gd")
const DUNG_HINH := preload("res://chien_dau/dung_hinh.gd")
const DO := Color(1.0, 0.6, 0.25)
const TOI_DA := 8            # nhiều phi tiêu nhất nằm ngoài cùng lúc
const LAU := 12.0            # cắm bấy lâu mà không ai nhặt thì nguội rồi tan
const R_NHAT := 1.5          # đi ngang gần chừng này thì nhặt lên
const THEM := 0.08           # mỗi phi tiêu nhặt được: chiêu đau thêm bấy nhiêu phần
const LAU_NHAT := 12.0       # bấy lâu không nhặt thêm thì mất hết
const TOC := 25.0
const NHIP := 0.5            # quái đứng sát phi tiêu đang cắm: mỗi nhịp bỏng một nhát, hai nhịp thêm một tầng cháy
const BONG := 0.14
const CHAY := 0.1
const R_CHAY := 1.25
const GIAM := 0.85           # một lượt gọi về, phi tiêu thứ hai trở đi trúng cùng một con thì nhẹ dần
const CO := 0.62
const R_VONG := 3.6          # chiêu 5: vòng phi tiêu quanh địch
const T_VONG := 0.6          # xoay bấy lâu rồi lao vào giữa
const T_XOAY := 0.2          # phi tiêu tự về: tới nơi xoáy bấy lâu rồi quay lại
enum { BAY, CAM, VE, QUY, LAO, XOAY }

var nguoi: CharacterBody3D
var tran: Node3D:
	get: return nguoi.tran if is_instance_valid(nguoi) else null
var tieu: Array[Dictionary] = []
var t := 0.0
var nhip := 0.0
var lan := 0
var luot := {}               # lượt gọi về này: quái -> đã trúng mấy phi tiêu
var buff := 0.0
var quy_cho := Vector3.ZERO  # chiêu 5
var quy_luc := 0.0
var quy_xong := Callable()
var soi: MultiMeshInstance3D # sợi lửa nối phi tiêu với tay
var dem: Label3D
var lua_chan: Sprite3D       # đang bật chiêu 3: lửa cháy dưới chân
var nhat := 0                # đã nhặt được mấy phi tiêu (0..TOI_DA)
var nhat_con := 0.0          # còn bấy nhiêu giây
var dem_nhat: Label3D
var ve := preload("res://chien_dau/ve_tieu.gd").new()      # đuôi mực, tia mài


func _ready() -> void:
	top_level = true
	global_transform = Transform3D.IDENTITY
	physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	var q := QuadMesh.new()
	q.size = Vector2(0.11, 0.13)
	soi = MultiMeshInstance3D.new()
	soi.multimesh = MultiMesh.new()
	soi.multimesh.transform_format = MultiMesh.TRANSFORM_3D
	soi.multimesh.use_custom_data = true
	soi.multimesh.mesh = q
	soi.multimesh.instance_count = TOI_DA * 14
	soi.multimesh.visible_instance_count = 0
	var c := ShaderMaterial.new()
	c.shader = preload("res://chien_dau/tan_lua.gdshader")
	soi.material_override = c
	soi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	soi.custom_aabb = AABB(Vector3(-2000, -100, -2000), Vector3(4000, 300, 4000))
	add_child(soi)
	ve.nguoi = nguoi
	ve.bo = nguoi._bo_tieu()
	add_child(ve)
	dem = _chu()
	dem_nhat = _chu()


func _chu() -> Label3D:
	var dem := Label3D.new()
	dem.font = preload("res://ui/phong_chu/ark_pixel_12.ttf")
	dem.font_size = 48
	dem.outline_size = 12
	dem.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	dem.pixel_size = 0.0098
	dem.billboard = BaseMaterial3D.BILLBOARD_ENABLED
	dem.no_depth_test = true
	dem.render_priority = 10
	dem.outline_render_priority = 9
	dem.visible = false
	add_child(dem)
	return dem


func _sat() -> float:
	return float(TV.chi_so()[nguoi.loai_dam(0)]) * nguoi.he_sat


func _phang(v: Vector3) -> Vector3:
	return Vector3(v.x, 0, v.z)


## Con này đánh được không: thú hiền chỉ trúng khi mình nhắm nó.
func _dung_duoc(q: Node3D) -> bool:
	return q.con_song() and q.trang_thai < q.NAP and (not q.so.has("hien") or q == nguoi.muc_tieu())


## Mấy phi tiêu đang nằm ngoài (cắm hoặc còn bay ra).
func so() -> int:
	return tieu.filter(func(d: Dictionary) -> bool: return d.tt in [BAY, CAM] and not d.tu_ve).size()


## Chiêu đánh đau gấp mấy lần nhờ phi tiêu đã nhặt.
func nhan_chieu() -> float:
	return 1.0 + THEM * nhat


func nhat_len(n := 1) -> void:
	if n > 0:
		nhat = mini(nhat + n, TOI_DA)
		nhat_con = LAU_NHAT


func so_cam() -> int:
	return tieu.filter(func(d: Dictionary) -> bool: return d.tt == CAM).size()


# ---------------------------------------------------------------- ném ra, cắm lại

## Ném một phi tiêu từ tay, xuyên qua con `q` (null: không nhắm ai) rồi cắm ở `toi`. nhan: trúng dọc đường mấy sức đánh.
func nem(q: Node3D, toi: Vector3, nhan: float, tang := 1, tu := Vector3.INF) -> Dictionary:
	var ngoai := tieu.filter(func(d: Dictionary) -> bool: return d.tt == CAM)
	if so() >= TOI_DA and not ngoai.is_empty():      # quá nhiều thì cái cũ nhất về trước
		_cho_ve(ngoai[0], 0.35)
	var d := _moi(nguoi.position + nguoi.ngam * 0.5 if tu == Vector3.INF else tu)
	d.q = weakref(q) if q else null
	d.toi = MatCao.san(toi)
	d.nhan = nhan
	d.tang = tang
	d.lang = false
	return d


func _moi(p: Vector3) -> Dictionary:
	var ten: String = nguoi._bo_tieu()
	var h := DUNG_HINH.tao(ten + "_tran", 16, 1, false)
	h.material_override.set_shader_parameter("phat", 1.0)
	h.scale *= CO * 1.15
	h.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	add_child(h)
	var lua := DUNG_HINH.tao("kn_dn_chay", 3, 1, false)
	lua.material_override.set_shader_parameter("phat", 1.0)
	lua.scale *= 0.62
	lua.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	lua.visible = false
	add_child(lua)
	var d := {"h": h, "lua": lua, "tt": BAY, "p": p, "y": 1.0, "q": null, "toi": p, "nhan": 0.0, "tang": 1, "da": {}, "luc": t, "tu": p, "lau": 0.4,
		"ben": 1.0 if randf() < 0.5 else -1.0, "rieng": randf(), "goc": 0.0, "tu_ve": false, "duoi": 5.0, "so": h.get_instance_id(), "nhan_ve": 0.0, "lang": false, "rong": 0.3}
	tieu.append(d)
	h.position = p + Vector3(0, 1.0, 0.05)
	return d


## J thứ ba: ném thêm một phi tiêu, cắm lại sau lưng con đang nhắm.
func nem_them(h: Vector3) -> void:
	var q: Node3D = nguoi.dich if nguoi._con_dich() else null
	var p: Vector3 = q.position + _phang(q.position - nguoi.position).normalized() * 1.7 if q else nguoi.position + h * 5.0
	nem(q, p, 0.35)


func _cam(d: Dictionary) -> void:
	d.tt = CAM
	d.luc = t
	d.p = MatCao.san(d.toi)
	d.y = 0.42
	d.da = {}
	d.h.scale /= 1.15
	d.h.frame = [1, 3, 5, 7][int(d.rieng * 3.99)]
	DUNG_HINH.nen(d.h, d.p.y)
	DUNG_HINH.nen(d.lua, d.p.y)
	ve.cam(d.p + Vector3(0, 0.35, 0.1))


func _cho_ve(d: Dictionary, nhan: float) -> void:
	if d.tt == CAM:
		d.h.scale *= 1.15
	d.tt = VE
	d.tu = d.p
	d.y0 = d.y
	d.luc = t
	d.lau = clampf(_phang(d.p - nguoi.position).length() / 17.0, 0.26, 0.6)
	d.nhan = nhan
	d.da = {}


## Gọi tất cả về tay. Trả về mấy phi tiêu nghe gọi.
func goi_ve(nhan: float) -> int:
	luot = {}
	var n := 0
	for d in tieu:
		if d.tt in [BAY, CAM] and not d.tu_ve:
			n += 1
			_cho_ve(d, nhan)
	return n


## Cứa mọi con nằm trên đoạn vừa bay qua.
func _cua(d: Dictionary, a: Vector3, b: Vector3, r := 0.95) -> void:
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		if d.da.has(q) or not _dung_duoc(q):
			continue
		var x := Geometry2D.get_closest_point_to_segment(Vector2(q.position.x, q.position.z), Vector2(a.x, a.z), Vector2(b.x, b.z))
		if x.distance_to(Vector2(q.position.x, q.position.z)) > r:
			continue
		_trung(d, q)


func _trung(d: Dictionary, q: Node3D) -> void:
	d.da[q] = true
	if d.nhan <= 0.0:
		return
	var nhan: float = d.nhan
	if d.tt == VE:
		nhan *= pow(GIAM, luot.get(q, 0))
		luot[q] = luot.get(q, 0) + 1
	q.bi_chay(d.tang, _sat() * CHAY)
	ve.trung(q.position + Vector3(0, 0.95 + q.cao, 0.3))
	if d.lang:
		q.hut_mau(_sat() * nhan * randf_range(0.92, 1.08), DO)
		return
	tran.no_an = true      # có nhát cứa riêng rồi, tắt chớp chung
	q.trung_don(_sat() * nhan * randf_range(0.92, 1.08), Vector3.ZERO, false, nguoi.loai_dam(0))
	tran.no_an = false


func _bo(d: Dictionary) -> void:
	for x: Variant in [d.h, d.lua]:
		if is_instance_valid(x):
			x.queue_free()
	tieu.erase(d)


## Phi tiêu về tới tay.
func _bat(d: Dictionary) -> void:
	_bo(d)
	ve.bat(d.p + Vector3(0, 1.0, 0.1))
	if not d.tu_ve:
		nhat_len()
	nguoi.hoi_noi_luc(1.5)


# ---------------------------------------------------------------- xoè ra rồi tự về (chiêu 2, chiêu 3)

## Một phi tiêu bay tới `toi`, xoáy một nhịp rồi tự về tay, không cắm lại. di, ve: sức đánh lượt ra, lượt về. lang: chỉ mất máu, không làm quái khựng.
func nem_ve(q: Node3D, toi: Vector3, di: float, ve: float, lang := false, tu := Vector3.INF) -> Dictionary:
	var d := _moi(nguoi.position + nguoi.ngam * 0.5 if tu == Vector3.INF else tu)
	d.q = weakref(q) if q else null
	d.toi = MatCao.san(toi)
	d.nhan = di
	d.nhan_ve = ve
	d.lang = lang
	d.tu_ve = true
	return d


## Xoè `n` phi tiêu trải đều trên góc `rong` radian quanh hướng h, xa `xa` mét.
func xoe(h: Vector3, xa: float, n: int, rong: float, di: float, ve: float) -> void:
	luot = {}
	for i in n:
		var g := rong * (float(i) / maxi(n - 1, 1) - 0.5)
		var v := h.rotated(Vector3.UP, g)
		var d := nem_ve(null, nguoi.position + v * xa, di, ve, false, nguoi.position + v * 0.5)
		d.h.scale *= 1.25
		d.duoi = 6.0


# ---------------------------------------------------------------- chiêu 3: mỗi đòn J, K ném thêm phi tiêu tự quay về

func bat_buff(giay: float) -> void:
	buff = giay
	ve.bat_luon(true)
	nguoi.buff_j = self


func trung_j(q: Node3D) -> void:
	q.bi_chay(1, _sat() * CHAY)


func bi_danh(_ai: Node3D, _luong: float) -> void:
	pass


func _tat_buff() -> void:
	buff = 0.0
	ve.bat_luon(false)
	if is_instance_valid(nguoi) and nguoi.buff_j == self:
		nguoi.buff_j = null


## Đòn J, K vừa ném xong: hai bên có thêm phi tiêu, ôm vòng vào con đang nhắm, xuyên qua rồi tự về.
func them_j(h: Vector3, n := 2) -> void:
	if buff <= 0.0:
		return
	luot = {}
	var q: Node3D = nguoi.dich if nguoi._con_dich() else null
	var ngang := Vector3(-h.z, 0, h.x)
	for i in n:
		var b := (1.0 if i % 2 == 0 else -1.0) * (1.0 + i / 2)
		var xa := _phang(q.position - nguoi.position).length() + 1.8 if q else 6.5
		var d := nem_ve(q, nguoi.position + h.rotated(Vector3.UP, 0.3 * b) * xa, 0.8, 0.6, true, nguoi.position + h * 0.4 + ngang * 1.1 * b)
		d.rong = 1.1      # lúc về lượn rộng ra hai bên cho khỏi chồng lên phi tiêu chính
		d.ben = signf(b)


# ---------------------------------------------------------------- chiêu 5: phi tiêu vây thành vòng rồi cùng lao vào giữa

## Mọi phi tiêu ngoài kia (thiếu thì ném thêm cho đủ sáu) bay lên thành vòng quanh p. Trả về số phi tiêu có sẵn. xong: gọi lúc chúng chạm nhau ở giữa.
func quy_tam(p: Vector3, xong: Callable) -> int:
	var co := 0
	for d in tieu:
		if d.tt == CAM:
			d.h.scale *= 1.15
			nhat_len()
		if d.tt in [BAY, CAM]:
			d.duoi = 7.0
			co += 1
			d.tt = QUY
			d.tu_ve = false
	while tieu.filter(func(d: Dictionary) -> bool: return d.tt == QUY).size() < 6:
		_moi(nguoi.position + Vector3(randf_range(-0.4, 0.4), 0, randf_range(-0.3, 0.3))).merge({"tt": QUY, "duoi": 7.0}, true)
	var ds := tieu.filter(func(d: Dictionary) -> bool: return d.tt == QUY)
	ds.sort_custom(func(a: Dictionary, b: Dictionary) -> bool: return atan2(a.p.z - p.z, a.p.x - p.x) < atan2(b.p.z - p.z, b.p.x - p.x))
	for i in ds.size():
		ds[i].goc = TAU * i / ds.size() - PI
		ds[i].tu = ds[i].p
		ds[i].y0 = ds[i].y
	quy_cho = p
	quy_luc = t
	quy_xong = xong
	return co


func _nhip_quy(d: Dictionary) -> void:
	var u := (t - quy_luc) / T_VONG
	var g: float = d.goc + 5.0 * maxf(u, 0.0) * maxf(u, 0.0)
	var vong := quy_cho + Vector3(cos(g), 0, sin(g)) * R_VONG
	if u < 1.0:
		var v := smoothstep(0.0, 0.5, u)
		d.p = d.tu.lerp(vong, v)
		d.y = lerpf(d.y0, 1.9, v)
	else:
		var v := clampf((t - quy_luc - T_VONG) / 0.12, 0.0, 1.0)
		d.p = vong.lerp(quy_cho, v * v)
		d.y = lerpf(1.9, 0.8, v)


func _quy_cham() -> void:
	var ds := tieu.filter(func(d: Dictionary) -> bool: return d.tt == QUY)
	for i in ds.size():      # văng ra, cắm thành vòng quanh chỗ nổ: gọi về được ngay
		var g := TAU * i / ds.size() + 0.35
		var d: Dictionary = ds[i]
		d.tt = LAO
		d.p = quy_cho
		d.tu = quy_cho
		d.luc = t
		d.y0 = 0.8
		d.toi = MatCao.san(quy_cho + Vector3(cos(g), 0, sin(g)) * 3.0)
	if quy_xong.is_valid():
		quy_xong.call()
	quy_xong = Callable()


# ---------------------------------------------------------------- mỗi nhịp

func tan_het() -> void:
	for d: Dictionary in tieu.duplicate():
		_bo(d)
	quy_xong = Callable()
	nhat = 0
	_tat_buff()


func _exit_tree() -> void:
	if is_instance_valid(nguoi) and nguoi.buff_j == self:
		nguoi.buff_j = null


func _physics_process(delta: float) -> void:
	if not is_instance_valid(nguoi) or not is_instance_valid(tran):
		return
	t += delta
	if nguoi.mau <= 0.0:
		if buff > 0.0 or nhat > 0 or not tieu.is_empty():
			tan_het()
		return
	if buff > 0.0:
		buff -= delta
		if buff <= 0.0:
			_tat_buff()
	if nhat > 0:
		nhat_con -= delta
		if nhat_con <= 0.0:
			nhat = 0
	if tieu.any(func(d: Dictionary) -> bool: return d.tt == QUY) and t - quy_luc >= T_VONG + 0.12:
		_quy_cham()
	for d: Dictionary in tieu.duplicate():
		var cu: Vector3 = d.p
		match d.tt:
			BAY:
				var q: Variant = d.q.get_ref() if d.q else null
				var con: bool = q != null and q.con_song() and not d.da.has(q)
				var toi: Vector3 = q.position if con else d.toi
				var v := _phang(toi - d.p)
				var b := minf(TOC * delta, v.length())
				d.p = MatCao.san(d.p + (v.normalized() * b if v.length() > 0.01 else Vector3.ZERO))
				d.y = 1.0 if con or d.tu_ve else lerpf(0.42, 1.0, clampf(v.length() / 2.0, 0.0, 1.0))
				_cua(d, cu, d.p)
				if con and v.length() - b < 0.4 and not d.da.has(q):
					_trung(d, q)
				if not con and v.length() - b < 0.1 or t - d.luc > 1.3:
					if t - d.luc > 1.3:
						d.toi = d.p
					if d.tu_ve:
						d.tt = XOAY
						d.luc = t
						d.y = 0.9
						ve.xoay(d.p + Vector3(0, 0.9, 0.05), T_XOAY)
					else:
						_cam(d)
			XOAY:
				if t - d.luc > T_XOAY:
					_cho_ve(d, d.nhan_ve)
			CAM:
				if d.p.distance_squared_to(nguoi.position) > 625.0:      # xa quá 25 m thì thôi
					_bo(d)
				elif t - d.luc > LAU:
					_bo(d)
				elif t - d.luc > 0.5 and _phang(d.p - nguoi.position).length() < R_NHAT:      # đi ngang thì nhặt lên
					luot = {}
					_cho_ve(d, 0.5)
			VE:
				var u := clampf((t - d.luc) / d.lau, 0.0, 1.0)
				var v := _phang(nguoi.position - d.tu)
				var ngang: Vector3 = Vector3(-v.z, 0, v.x).normalized() * d.rong * sin(u * u * PI) * d.ben
				d.p = d.tu.lerp(nguoi.position, u * u) + ngang
				d.y = lerpf(d.y0, 1.0, minf(u * 2.5, 1.0))
				_cua(d, cu, d.p)
				if u >= 1.0:
					_bat(d)
			QUY:
				_nhip_quy(d)
			LAO:
				var u := clampf((t - d.luc) / 0.22, 0.0, 1.0)
				d.p = d.tu.lerp(d.toi, 1.0 - (1.0 - u) * (1.0 - u))
				d.y = lerpf(d.y0, 0.42, u) + 0.7 * sin(u * PI)
				if u >= 1.0:
					_cam(d)
		if d.tt != CAM and tieu.has(d):
			ve.theo(d.so, d.p + Vector3(0, d.y, 0.05), d.duoi, 0.24 if d.tt == QUY else 0.14)
	nhip += delta
	if nhip >= NHIP:
		nhip -= NHIP
		lan += 1
		var cam := tieu.filter(func(d: Dictionary) -> bool: return d.tt == CAM)
		if not cam.is_empty():
			for q: Node3D in get_tree().get_nodes_in_group("quai"):
				if _dung_duoc(q) and q.cao < 1.2 and cam.any(func(d: Dictionary) -> bool: return _phang(d.p - q.position).length() < R_CHAY):
					if lan % 2 == 0 or q.chay_tang == 0:
						q.bi_chay(1, _sat() * CHAY)
					q.hut_mau(_sat() * BONG * randf_range(0.92, 1.08), DO)


func _process(_delta: float) -> void:
	if not is_instance_valid(nguoi):
		return
	var tay_ := nguoi.get_global_transform_interpolated().origin
	var m := soi.multimesh
	var i := 0
	for d in tieu:
		var h: Sprite3D = d.h
		h.position = d.p + Vector3(0, d.y, 0.05)
		d.lua.visible = d.tt == CAM
		if d.tt == CAM:
			d.lua.position = d.p + Vector3(0, 0.3, 0.12)
			d.lua.frame = int(t * 9.0 + d.rieng * 3.0) % 3
			var con_lau: float = LAU - (t - d.luc)
			h.material_override.set_shader_parameter("trang", 0.45 if con_lau < 2.0 and con_lau > 0.5 and int(t * 12.0) % 2 == 0 else 0.0)
			h.material_override.set_shader_parameter("tan", clampf(1.0 - con_lau / 0.5, 0.0, 1.0))
			d.lua.visible = con_lau > 0.8
			# sợi lửa: tàn lửa chạy từ phi tiêu về phía tay, thấy trước đường nó sẽ bay về
			var v: Vector3 = tay_ - d.p
			var n := mini(int(_phang(v).length() / 0.7), 14)
			for k in n:
				if i >= m.instance_count:
					break
				var u := fposmod((k + t * 1.6 + d.rieng) / n, 1.0)
				var p: Vector3 = d.p + v * u
				p.y = lerpf(d.p.y, tay_.y, u) + 0.22 + 0.06 * sin(u * 9.0 + t * 5.0)
				m.set_instance_transform(i, Transform3D(Basis(), p))
				m.set_instance_custom_data(i, Color(0.45 + 0.5 * u, u, 0, 0))
				i += 1
		else:
			h.frame = int(t * 34.0 + d.rieng * 16.0) % 16
			h.material_override.set_shader_parameter("trang", 0.0)
	m.visible_instance_count = i
	dem.visible = buff > 0.0
	if dem.visible and not is_instance_valid(lua_chan):
		lua_chan = DUNG_HINH.tao("kn_dn_chay", 3, 1, false)
		lua_chan.material_override.set_shader_parameter("phat", 1.0)
		lua_chan.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
		add_child(lua_chan)
	if is_instance_valid(lua_chan):
		lua_chan.visible = dem.visible and (buff > 2.0 or int(t * 8.0) % 2 == 0)
		lua_chan.frame = int(t * 9.0) % 3
		lua_chan.position = tay_ + Vector3(0, 0.45, 0.25)
		DUNG_HINH.nen(lua_chan, tay_.y)
	if dem.visible:
		dem.text = "Tay không bắt tiêu %d" % ceili(buff)
		dem.modulate = Color(1.0, 0.4, 0.3) if buff < 3.0 else Color(1.0, 0.82, 0.45)
		dem.position = tay_ + Vector3(0, 3.5, 0.2)
	dem_nhat.visible = nhat > 0 and (nhat_con > 2.0 or int(t * 8.0) % 2 == 0)
	if dem_nhat.visible:
		dem_nhat.text = "Tiêu ×%d  +%d%%" % [nhat, roundi(THEM * nhat * 100.0)]
		dem_nhat.modulate = Color(1.0, 0.82, 0.45).lerp(Color(1.0, 0.45, 0.2), float(nhat) / TOI_DA)
		dem_nhat.position = tay_ + Vector3(0, 4.1 if dem.visible else 3.5, 0.2)
