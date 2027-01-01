extends Node3D
## Phái Quạt, lối chơi MẮT XOÁY (Lam Tuyền từng bị xoáy nước cuốn mà không xây xát; Tạ Lãng bẻ lái vào giữa bão): người là tâm xoáy,
## quái bị quạt trúng thì bị cuốn quay vòng quanh người, không đánh được, va vào nhau, quệt trúng con đứng ngoài; mỗi con đang quay hồi máu cho người.
## Trùm và con cắm rễ thì đứng yên, chỉ bị nước cứa. Sống theo người (nhan_vat.gd tạo khi bộ chiêu có "mat_xoay").
## chieu_moi_quat.gd gọi cuon(), bat_buff(), chon_nem(), bat_loc(); quai.gd gọi dinh_j mỗi lần đòn J, K trúng.

const DUNG_HINH := preload("res://chien_dau/dung_hinh.gd")
const PN := preload("res://chien_dau/phep_nuoc.gd")
const PG := preload("res://chien_dau/phep_gio.gd")
const XN := preload("res://chien_dau/xoay_nuoc.gd")
const TV := preload("res://nhan_vat/tu_vi.gd")
const LAM := Color(0.5, 0.85, 1.0)
const R := 2.35              # quái quay cách người bao xa
const R_NGOAI := 3.5         # đông quá 6 con thì vòng ngoài, quay ngược chiều
const TOC := 3.3             # radian mỗi giây
const LAU_NHAT := 4.2        # một con bị quay lâu nhất bấy nhiêu giây (không có buff), văng ra rồi NGHI giây sau mới cuốn lại được
const NGHI := 2.6
const NHIP := 0.5            # cứ bấy nhiêu giây nước cứa một nhát, hồi máu một lần
const CUA := 0.2             # nhát cứa mạnh gấp mấy sức đánh
const CUA_TRUM := 0.4
const VA := 0.35              # hai con va nhau
const QUET := 0.35            # con đang quay quệt trúng con đứng ngoài
const HOI := 0.005           # con đầu hồi gấp đôi, mỗi con thêm hồi bấy nhiêu phần máu mỗi nhịp NHIP
const KHO := 0.3             # hồi dồn một lúc nhiều nhất chừng này phần máu, sau đó mỗi giây được thêm KHO_GIAY
const KHO_GIAY := 0.05
const R_HUT := 4.6           # Mắt Bão tự hút quái trong bấy nhiêu mét

var tran: Node3D:
	get: return nguoi.tran if is_instance_valid(nguoi) else null
var nguoi: CharacterBody3D
var ds := {}                 # quái -> {goc, r, r_dich, chieu, toc, con, da, dung, ket, cho_va, vong, pha, ep}
var nghi := {}               # quái vừa văng ra -> còn mấy giây mới cuốn lại được
var cho_quet := {}           # con đứng ngoài -> chờ quệt lần sau
var them_toc := 0.0          # đòn quạt thêm gió: xoáy quay nhanh hơn rồi chậm lại dần
var buff := 0.0
var loc := -1.0              # Lốc Vân Đảo: đã cuốn lên bao lâu, âm = không có lốc
var kho := KHO
var nhip := 0.0
var t := 0.0
var xoay: Node3D             # hình xoáy
var xoay_r := 0.6
var rong_them := 0.0         # lúc hút bầy vào thì xoáy loe ra rồi thu lại
var dem: Label3D
var dem_tre := 0.0


func _ready() -> void:
	top_level = true
	global_transform = Transform3D.IDENTITY
	physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	process_physics_priority = 5      # sau người, để quái bám sát người
	dem = Label3D.new()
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


func _sat() -> float:
	return float(TV.chi_so()[nguoi.loai_dam(0)])


## Con này đang nằm trong xoáy (kể cả trùm đang bị nước cứa).
func co(q: Variant) -> bool:
	return is_instance_valid(q) and ds.has(q)


## Con này đang bị cuốn quay vòng quanh người.
func quay_quanh(q: Variant) -> bool:
	return co(q) and not ds[q].dung


func so_con() -> int:
	return ds.size()


## Cuốn con quái vào xoáy trong `giay` giây (đang quay rồi thì quay thêm).
func cuon(q: Variant, giay: float) -> bool:
	if not is_instance_valid(q) or not q.con_song() or q.trang_thai >= q.NAP or (nghi.has(q) and loc < 0.0 and buff <= 0.0):
		return false
	if ds.has(q):
		ds[q].con = maxf(ds[q].con, giay)
		return true
	var v: Vector3 = (q.position - nguoi.position) * Vector3(1, 0, 1)
	var dung_: bool = q.so.has("trum") or q.so.has("neo")
	var trong_ := ds.values().filter(func(e: Dictionary) -> bool: return not e.dung and not e.ngoai).size()
	var ngoai := trong_ >= 6
	var e := {"goc": atan2(v.z, v.x) if v.length() > 0.15 else randf() * TAU, "r": v.length(), "r_dich": (R_NGOAI if ngoai else R) + maxf(float(q.so.get("than", 0.4)) - 0.4, 0.0) * 0.6,
		"ngoai": ngoai, "chieu": -1.0 if ngoai else 1.0, "doi": 0, "toc": 0.0, "nhanh": 0.86 + 0.09 * (ds.size() % 5), "con": giay, "da": 0.0, "dung": dung_, "ket": 0.0, "cho_va": 0.35,
		"vong": null, "pha": randf() * TAU, "ep": 0.0, "cao": q.cao, "so": ds.size()}
	if dung_:
		var m := XN.tao(float(q.so.get("than", 0.6)) + 0.55, 0.25, 0.9, 0.06, 3.0)
		tran.add_child(m)
		m.nen(q.position.y)
		e.vong = m
	ds[q] = e
	return true


## Đòn quạt thêm gió: xoáy quay nhanh hơn một lúc.
func them_gio(x: float) -> void:
	them_toc = minf(them_toc + x, 1.4)


## Hút cả bầy: hình xoáy loe ra tới r mét rồi thu lại.
func loe(r: float) -> void:
	rong_them = maxf(r - R, 0.0)


## Đòn J, K vừa trúng con này. nang: nhát nặng (J thứ ba, K) thì cuốn nó vào xoáy; con đang quay thì quay lâu thêm, nhanh thêm.
func dinh_j(q: Node3D, nang: bool) -> void:
	if ds.has(q):
		ds[q].con = maxf(ds[q].con, minf(ds[q].con + 0.4, 3.0))
		them_gio(0.25)
	elif nang and q.cao < 0.6 and _xa(q) < 5.0:
		cuon(q, 1.8)


func _xa(q: Node3D) -> float:
	return ((q.position - nguoi.position) * Vector3(1, 0, 1)).length()


func bat_buff(giay: float) -> void:
	buff = giay
	dem_tre = 0.8
	nguoi.buff_j = self


func trung_j(_q: Node3D) -> void:
	pass


func bi_danh(_ai: Node3D, _luong: float) -> void:
	pass


func _tat_buff() -> void:
	buff = 0.0
	if is_instance_valid(nguoi) and nguoi.buff_j == self:
		nguoi.buff_j = null
	for e: Dictionary in ds.values():
		e.da = minf(e.da, LAU_NHAT - 1.0)
		e.con = minf(e.con, 1.0)


## Chọn con để văng đi: con đang quay tới trước mặt sớm nhất. Quất nó tới đúng hướng h trong `giay` giây.
func chon_nem(h: Vector3, giay: float, tranh: Node3D = null) -> Node3D:
	var tot: Node3D = null
	var it := INF
	for q: Variant in ds:
		if not quay_quanh(q) or not q.con_song():
			continue
		var e: Dictionary = ds[q]
		var x := fposmod((atan2(h.z, h.x) - e.goc) * e.chieu, TAU)
		if x < 0.8:
			x += TAU
		if q == tranh:
			x += TAU
		if x < it:
			it = x
			tot = q
	if tot:
		var e: Dictionary = ds[tot]
		var x := fposmod((atan2(h.z, h.x) - e.goc) * e.chieu, TAU)
		e.ep = (x + (TAU if x < 0.8 else 0.0)) / maxf(giay, 0.05)
		e.con = maxf(e.con, giay + 0.2)
	return tot


## Lấy con này ra khỏi xoáy mà không văng nó đi (chiêu tự lo tiếp).
func bo(q: Variant, cho := NGHI) -> void:
	if not ds.has(q):
		return
	if is_instance_valid(ds[q].vong):
		ds[q].vong.tan(0.3)
	ds.erase(q)
	if is_instance_valid(q):
		nghi[q] = cho


func bat_loc() -> void:
	loc = 0.0


## Hết lốc: trả về các con đang ở trong đó, chiêu tự giáng xuống.
func het_loc() -> Array:
	loc = -1.0
	var ra := ds.keys().filter(func(q: Variant) -> bool: return is_instance_valid(q) and q.con_song())
	for q: Variant in ds.keys():
		bo(q)
	return ra


## Văng ra ngoài, chóng mặt một lúc.
func _van(q: Node3D, e: Dictionary) -> void:
	bo(q)
	if e.dung or not q.con_song():
		return
	q.tha_ra()
	var g: float = e.goc + e.chieu * 1.1
	var h := Vector3(cos(g), 0, sin(g))
	var w: WeakRef = weakref(q)
	get_tree().create_timer(0.06, false, true).timeout.connect(func() -> void:
		var x: Node3D = w.get_ref()
		if x and x.con_song():
			x.day = h * 7.0
			x.loang_choang(0.6))


func tan_het() -> void:
	for q: Variant in ds.keys():
		var e: Dictionary = ds[q]
		if is_instance_valid(q) and q.is_inside_tree() and is_inside_tree():
			_van(q, e)
		else:
			bo(q)
	nghi.clear()
	loc = -1.0
	_tat_buff()


func _exit_tree() -> void:
	for q: Variant in ds.keys():
		if is_instance_valid(q) and not ds[q].dung:
			q.tha_ra()
		if is_instance_valid(ds[q].vong):
			ds[q].vong.queue_free()
	ds.clear()
	if is_instance_valid(xoay):
		xoay.queue_free()
	if is_instance_valid(nguoi) and nguoi.buff_j == self:
		nguoi.buff_j = null


func _physics_process(delta: float) -> void:
	if not is_instance_valid(nguoi):
		return
	t += delta
	kho = minf(kho + KHO_GIAY * delta, KHO)
	them_toc = move_toward(them_toc, 0.0, 0.9 * delta)
	rong_them = move_toward(rong_them, 0.0, 6.0 * delta)
	if nguoi.mau <= 0.0:
		if not ds.is_empty() or buff > 0.0:
			tan_het()
		return
	for q: Variant in nghi.keys():
		nghi[q] -= delta
		if nghi[q] <= 0.0 or not is_instance_valid(q):
			nghi.erase(q)
	for q: Variant in cho_quet.keys():
		cho_quet[q] -= delta
		if cho_quet[q] <= 0.0 or not is_instance_valid(q):
			cho_quet.erase(q)
	if loc >= 0.0:
		loc += delta
	if buff > 0.0:
		buff -= delta
		if buff <= 0.0:
			_tat_buff()
		else:
			for q: Node3D in get_tree().get_nodes_in_group("quai"):
				if not ds.has(q) and q.con_song() and _xa(q) < R_HUT and (not q.so.has("hien") or q == nguoi.muc_tieu()):
					if cuon(q, 1.0):
						PN.vong(tran, q.position + Vector3(0, 0.8, 0.2), (nguoi.position - q.position).normalized(), 0.5, 0.15, 0.25)
	_quay(delta)
	if loc < 0.0:
		_va_nhau()
	nhip += delta
	if nhip >= NHIP:
		nhip -= NHIP
		_cua()


func _quay(delta: float) -> void:
	var he := (1.25 if buff > 0.0 else 1.0) * (1.0 + them_toc)
	for q: Variant in ds.keys():
		var e: Dictionary = ds[q]
		if not is_instance_valid(q) or not q.con_song():
			bo(q)
			continue
		if loc < 0.0:
			e.con -= delta
			e.da += delta
			if buff > 0.0:
				e.con = maxf(e.con, 0.3)
			elif e.con <= 0.0 or e.da > LAU_NHAT:
				_van(q, e)
				continue
		if e.dung:
			if _xa(q) > 6.0:
				bo(q)
			elif is_instance_valid(e.vong):
				e.vong.position = q.position
				e.vong.quay(delta * 6.0)
			continue
		var r_dich: float = e.r_dich
		var cao_: float = 0.38 + 0.12 * sin(t * 5.0 + e.pha)
		var toc_dich: float = TOC * he * e.nhanh
		if loc >= 0.0:      # lốc cuốn lên, càng lên càng nhanh
			var u := smoothstep(0.0, 1.0, loc)
			r_dich = lerpf(R, 1.5 + 1.1 * fposmod(e.so * 0.38, 1.0), u)
			cao_ = u * (1.1 + 2.3 * fposmod(e.so * 0.62 + 0.15, 1.0)) + 0.15 * sin(t * 6.0 + e.pha)
			toc_dich = lerpf(TOC, 7.5, u)
		e.toc = move_toward(e.toc, toc_dich, 12.0 * delta)
		e.goc = wrapf(e.goc + (e.ep if e.ep > 0.0 else e.toc) * e.chieu * delta, -PI, PI)
		e.r = move_toward(e.r, r_dich, maxf(8.0, absf(e.r - r_dich) * 7.0) * delta)
		e.cao = move_toward(e.cao, cao_, 6.0 * delta)
		var toi: Vector3 = nguoi.position + Vector3(cos(e.goc), 0, sin(e.goc)) * e.r
		if ((q.position - toi) * Vector3(1, 0, 1)).length() > 1.3 and e.da > 0.5:      # vướng tường, cột: dội ngược chiều mà quay tiếp; kẹt mãi thì thả
			e.ket += delta
			if e.ket > 0.15:
				e.ket = -0.35
				e.doi += 1
				if e.doi > 8 or _xa(q) > 6.0:
					_van(q, e)
					continue
				e.goc = atan2(q.position.z - nguoi.position.z, q.position.x - nguoi.position.x)
				e.chieu = -e.chieu
				e.toc *= 0.5
		else:
			e.ket = minf(e.ket, 0.0) + delta if e.ket < 0.0 else 0.0
		var nghieng := -signf(sin(e.goc) * e.chieu) * 14.0      # người ngả theo dòng nước
		q.mang_di(toi, e.cao, nghieng + 6.0 * sin(t * 7.0 + e.pha))


## Hai con quay gần nhau thì va vào nhau, đổi tốc độ cho nhau; con đứng ngoài bị quệt trúng thì bật ra.
func _va_nhau() -> void:
	var con: Array = ds.keys().filter(func(q: Variant) -> bool: return quay_quanh(q) and q.con_song())
	for i in con.size():
		var a: Node3D = con[i]
		if not ds.has(a):
			continue
		var ea: Dictionary = ds[a]
		ea.cho_va -= get_physics_process_delta_time()
		if ea.cho_va > 0.0 or absf(ea.r - ea.r_dich) > 1.0:
			continue
		var tam_ := 0.55 + float(a.so.get("than", 0.4))
		for j in range(i + 1, con.size()):
			var b: Node3D = con[j]
			if not ds.has(b) or ds[b].cho_va > 0.0:
				continue
			var eb: Dictionary = ds[b]
			if ((a.position - b.position) * Vector3(1, 0, 1)).length() > tam_ + float(b.so.get("than", 0.4)) - 0.2:
				continue
			ea.cho_va = 0.6
			eb.cho_va = 0.6
			var n: float = ea.nhanh
			ea.nhanh = eb.nhanh
			eb.nhanh = n
			var truoc := fposmod((eb.goc - ea.goc) * ea.chieu, TAU) < PI      # b ở phía trước a
			ea.toc *= 0.35 if truoc else 1.7
			eb.toc *= 1.7 if truoc else 0.35
			var p := (a.position + b.position) * 0.5 + Vector3(0, 0.9, 0.3)
			tran.hinh_dong("kn_qu_trung", 5, 2, 9, 132, 122, Vector2(66, 61), p, 30.0, randf() < 0.5, 0.34)
			tran.rung(0.08)
			for q: Node3D in [a, b]:
				q.trung_don(_sat() * VA * randf_range(0.92, 1.08), Vector3.ZERO, false, nguoi.loai_dam(0))
			break
		if not is_instance_valid(a) or not a.con_song() or not ds.has(a):
			continue
		for q: Node3D in get_tree().get_nodes_in_group("quai"):
			if ds.has(q) or cho_quet.has(q) or nghi.has(q) or not q.con_song() or q.so.has("hien") or q.trang_thai >= q.NAP:
				continue
			var v := (q.position - a.position) * Vector3(1, 0, 1)
			if v.length() > tam_ + float(q.so.get("than", 0.4)) - 0.2:
				continue
			cho_quet[q] = 0.7
			ea.cho_va = 0.25
			var h := (q.position - nguoi.position) * Vector3(1, 0, 1)
			tran.hinh_dong("kn_qu_trung", 5, 2, 9, 132, 122, Vector2(66, 61), (q.position + a.position) * 0.5 + Vector3(0, 0.9, 0.3), 30.0, randf() < 0.5, 0.34)
			for x: Node3D in [q, a]:
				x.trung_don(_sat() * QUET * randf_range(0.92, 1.08), h.normalized() * (6.0 if x == q else 0.0), false, nguoi.loai_dam(0))
			break


## Mỗi nhịp: nước cứa từng con, giọt nước bay về hồi máu.
func _cua() -> void:
	var phan := 0.0
	for q: Variant in ds.keys():
		if not is_instance_valid(q) or not q.con_song():
			continue
		var e: Dictionary = ds[q]
		phan += HOI * (2.0 if phan == 0.0 or e.dung else 1.0)
		if loc < 0.0:
			q.hut_mau(_sat() * (CUA_TRUM if e.dung else CUA) * randf_range(0.92, 1.08), LAM)
		_giot(q.position + Vector3(0, 0.9 + q.cao, 0.2))
	if phan <= 0.0:
		return
	hoi(minf(phan, HOI * 8.0) * (2.0 if buff > 0.0 else 1.0))


## Hồi máu, có trần để đứng giữa bầy đông không thành bất tử.
func hoi(phan: float) -> void:
	phan = minf(phan, kho)
	kho -= phan
	if phan * nguoi.mau_toi_da >= 1.0 and nguoi.mau > 0.0:
		nguoi.hoi_mau(phan * nguoi.mau_toi_da)


func _giot(p: Vector3) -> void:
	var s := PG.hinh(tran, "bt_bot", 8, 1, p, 1.0, 1.25)
	s.frame = 6
	var ben := 1.0 if randf() < 0.5 else -1.0
	var tw := s.create_tween().set_process_mode(Tween.TWEEN_PROCESS_PHYSICS)
	tw.tween_method(func(u: float) -> void:
		if is_instance_valid(nguoi):
			var dich := nguoi.position + Vector3(0, 1.0, 0.25)
			var ngang := (dich - p).cross(Vector3.UP).normalized() * ben
			s.position = p.lerp(dich, u * u) + ngang * 0.7 * sin(u * PI) + Vector3(0, 0.35 * sin(u * PI), 0), 0.0, 1.0, 0.42)
	tw.tween_callback(s.queue_free)


func _process(delta: float) -> void:
	if not is_instance_valid(nguoi):
		return
	var p := nguoi.get_global_transform_interpolated().origin
	var bat: bool = (buff > 0.0 or loc >= 0.0 or rong_them > 0.0 or ds.values().any(func(e: Dictionary) -> bool: return not e.dung)) and nguoi.mau > 0.0
	if bat and not is_instance_valid(xoay):
		xoay = XN.tao(0.6, 0.35, 0.95)
		xoay_r = 0.6
		xoay.hien(0.0)
		add_child(xoay)
	if is_instance_valid(xoay):
		var ngoai := ds.values().any(func(e: Dictionary) -> bool: return e.ngoai and not e.dung)
		var r_ := (R_NGOAI if ngoai else R) + 0.3 + rong_them
		xoay_r = move_toward(xoay_r, r_ if bat else 0.8, (absf(xoay_r - r_) * 9.0 + 1.0) * delta)
		xoay.co(xoay_r)
		xoay.position = Vector3(p.x, nguoi.position.y, p.z)
		xoay.nen(nguoi.position.y)
		xoay.quay(delta * TOC * 1.25 * (1.25 if buff > 0.0 else 1.0) * (1.0 + them_toc) * (1.8 if loc >= 0.0 else 1.0))
		var sap_het: bool = buff > 0.0 and buff < 2.0 and int(t * 8.0) % 2 == 0
		xoay.hien(move_toward(xoay.do_hien, (0.6 if sap_het else 1.0) if bat else 0.0, 5.0 * delta))
		if not bat and xoay.do_hien <= 0.0:
			xoay.queue_free()
			xoay = null
	dem_tre -= delta
	dem.visible = buff > 0.0 and dem_tre <= 0.0
	if dem.visible:
		dem.text = "Mắt bão %d" % ceili(buff)
		dem.modulate = Color(1.0, 0.45, 0.3) if buff < 3.0 else LAM.lightened(0.3)
		dem.position = p + Vector3(0, 3.7, 0.2)
