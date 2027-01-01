extends "res://chien_dau/chieu_chung.gd"
## Phần chung của BỘ CHIÊU MỚI (nam nữ cùng phái chung chiêu, thiết kế: docs/ky_nang/chieu_moi.md). BẢN CHƠI THỬ:
## người mượn khung J, JJ, JJJ, K có sẵn của từng nhân vật nên mọi chiêu chạy được cho cả nam lẫn nữ; hiệu ứng mượn hình đã có, chưa vẽ riêng.
## Mỗi phái một tệp chieu_moi_<phái>.gd: điền dong_tac, nghi, dai_tong trong _init, viết _chieu_1() .. _chieu_5() và _lam().

const DAN := preload("res://chien_dau/dan_moi.gd")
const VANG_KIM := Color(1.0, 0.8, 0.35)
const LUC := Color(0.5, 1.0, 0.4)
const LAM := Color(0.4, 0.8, 1.0)
const DO := Color(1.0, 0.5, 0.2)
const DAT := Color(0.95, 0.72, 0.38)
enum { J, JJ, JJJ, HAT, DAM, K }

## Mỗi chiêu: các đoạn [đòn mượn, từ khung, tới khung, nhanh gấp mấy]; khung tính từ khung chạm của đòn ấy (-99, 99 = trọn đòn).
## Thêm số thứ năm: khung đầu của đoạn đứng lại thêm bấy nhiêu giây. Chiêu nổ ra ở khung chạm của đoạn doan_chinh (sẵn: đoạn đầu tiên).
var dong_tac: Array = []
var doan_chinh := [0, 0, 0, 0, 0]

var o: Array[Vector2i] = []        # từng khung của chiêu: hàng, cột trong tấm đòn thường
var gio_trung: Array[float] = []   # giờ chạm của từng đoạn
var hen: Array = []                # việc hẹn giờ: [giờ, việc]
var khu: Array[Dictionary] = []    # vùng còn tác dụng trên mặt đất
var chong: Dictionary = {}         # quái đang choáng -> hết choáng lúc nào
var bo_dau := ""                   # bộ hình lúc ra chiêu: đổi nhân vật thì chiêu buff tắt
var da_no := false
var keo: Array[Dictionary] = []     # quái đang bị kéo về
var quang_lao := 0.0
var mau_vai := VANG_KIM
var vo: Node3D                     # hình đi theo người của chiêu buff


func _hang(don: int) -> int:
	var h: int = nguoi.THE[mat]
	return h * 3 + don if don < HAT else {HAT: nguoi.HANG_HAT, DAM: nguoi.HANG_DAM, K: 9}[don] + h


func _ready() -> void:
	var gio_: Array = []
	var dau := 0
	if nguoi.tu_the().size() > 0:      # phái có khung tung chiêu riêng (Cung, Gậy)
		var b: Array = preload("res://chien_dau/tu_the_cung.gd").dung(nguoi.tu_the(), so, mat)
		gio_ = b[0]
		for k: Vector2i in b[1]:
			o.append(k)
		dau = b[2]
	for i in (dong_tac[so].size() if gio_.is_empty() else 0):
		var e: Array = dong_tac[so][i]
		var hang := _hang(e[0])
		var dn: Dictionary = nguoi.cb.DON[hang]
		var a := clampi(dn.trung + e[1], 0, dn.gio.size() - 1)
		var b := clampi(dn.trung + e[2], a, dn.gio.size() - 1)
		var moc_nay := 0.0
		for g: float in gio_:
			moc_nay += g
		for k in range(a, b + 1):
			if k == maxi(dn.trung, a):
				gio_trung.append(moc_nay)
				if i == doan_chinh[so]:
					dau = gio_.size()
			var lau: float = dn.gio[k] / e[3] + (float(e[4]) if k == a and e.size() > 4 else 0.0)
			moc_nay += lau
			gio_.append(lau)
			o.append(Vector2i(hang, k))
	bang.resize(5)
	cham.resize(5)
	bang[so] = {"gio": {mat: gio_}, "lech": {mat: Vector2.ZERO}}
	cham[so] = {mat: dau}
	bo_dau = nguoi.bo_hinh
	mau_sang = mau_vai
	if gio_trung.size() > 1:      # nhiều nhịp: vung hết các nhịp mới được đi
		nghi[so] = maxf(nghi[so], gio_trung.back() - gio_trung[0] + 0.12)
	super()


func o_khung() -> Vector2i:
	return o[mini(khung, o.size() - 1)]


func _vao(cach: float) -> void:
	_truoc(cach)


## Lúc bắt đầu vung tay: tính quãng lao tới...
func _truoc(_cach: float) -> void:
	pass


## Mỗi nhịp của riêng phái.
func _lam(_delta: float) -> void:
	pass


func _chay(delta: float) -> void:
	van = Vector3.ZERO
	if t >= tc and not da_no:
		da_no = true
		_nham_lai()
		goc2 = nguoi.position
		call("_chieu_%d" % (so + 1))
	var den := hen.filter(func(h: Array) -> bool: return t >= h[0])
	hen = hen.filter(func(h: Array) -> bool: return t < h[0])
	for h: Array in den:
		h[1].call()
	_nhip_khu()
	_nhip_keo()
	for q in chong.keys():
		if not is_instance_valid(q) or not q.con_song() or t > chong[q]:
			chong.erase(q)
		else:
			q.dang("sung", t * 8.0, 0.1)
	_lam(delta)


# ---------------------------------------------------------------- đồ nghề: đánh

func _hen(giay: float, viec: Callable) -> void:
	hen.append([t + giay, viec])


func _phang(v: Vector3) -> Vector3:
	return Vector3(v.x, 0, v.z)


## Chỗ con quái đang nhắm; không nhắm ai thì trước mặt xa_san mét.
func _cho_danh(xa_san: float) -> Vector3:
	return dich.position if _co_dich() else MatCao.san(_cho_nguoi() + huong * xa_san)


## Lao tới cách con quái `giu` mét, vừa kịp lúc đòn chạm; không có quái thì bước `khong` mét.
func _tinh_lao(cach: float, giu: float, khong := 1.2) -> void:
	quang_lao = maxf(cach - giu, 0.0) if cach >= 0.0 else khong


func _lao(delta: float, den := 0.0) -> void:
	var het_ := den if den > 0.0 else tc
	if quang_lao <= 0.0 or t - delta >= het_:
		return
	var a := smoothstep(0.0, 1.0, clampf((t - delta) / het_, 0.0, 1.0)) * quang_lao
	var b := smoothstep(0.0, 1.0, clampf(t / het_, 0.0, 1.0)) * quang_lao
	_di(b, a, delta)
	if quang_lao > 1.5:
		_bong_luot(delta, 0.03, 0.28, true)


func _cach(q: Node3D, p: Vector3) -> float:
	return maxf(_phang(q.position - p).length() - float(q.so.get("than", 0.4)) + 0.4, 0.0)


## Con chịu đòn đơn: con đang nhắm nếu tới được, không thì con gần nhất trước mặt.
func _con_don(tam_: float) -> Node3D:
	if _co_dich() and _cach(dich, _cho_nguoi()) <= tam_:
		return dich
	var tot: Node3D = null
	var gan := tam_
	for q: Node3D in _quai():
		var v := _phang(q.position - _cho_nguoi())
		if _cach(q, _cho_nguoi()) < gan and (v.length() < 0.9 or v.normalized().dot(huong) > 0.3):
			gan = _cach(q, _cho_nguoi())
			tot = q
	return tot


## Đánh mọi con trong vòng tròn; mỗi con mỗi `dot` chỉ trúng một lần. Trả về các con vừa trúng.
func _vung(p: Vector3, r: float, nhan: float, luc_day := 4.0, nang := false, hat := 0.0, dot := "") -> Array[Node3D]:
	_ghi_tam(p, r, nhan)
	var ra: Array[Node3D] = []
	for q: Node3D in _quai():
		if _cach(q, p) > r or (dot != "" and da.has([dot, q])):
			continue
		if dot != "":
			da[[dot, q]] = true
		var w := _phang(q.position - p)
		if _trung(q, nhan, (w.normalized() if w.length() > 0.2 else huong) * luc_day, nang, hat):
			ra.append(q)
	return ra


func _danh(q: Node3D, nhan: float, luc_day := 4.0, nang := false, hat := 0.0) -> bool:
	if not is_instance_valid(q) or not q.con_song():
		return false
	_ghi_tam(q.position, 0.5, nhan)
	return _trung(q, nhan, huong * luc_day, nang, hat)


## Mất máu lặng lẽ (vùng cháy, độc, dòng nước hút): không làm quái khựng.
func _ngam_mau(q: Node3D, nhan: float, mau: Color) -> void:
	q.hut_mau(sat * nhan * randf_range(0.92, 1.08), mau)


func _choang(q: Node3D, giay: float) -> void:
	if is_instance_valid(q) and q.con_song():
		chong[q] = t + giay * (0.5 if q.so.has("trum") else 1.0)


## Vùng còn tác dụng trên đất: trong bấy nhiêu giây, cứ `nhip` giây gọi viec(quái) cho từng con đứng trong vòng r quanh một trong các điểm.
func _dat_khu(diem: Array, r: float, giay: float, nhip: float, viec: Callable) -> Dictionary:
	var k := {"diem": diem, "r": r, "het": t + giay, "nhip": nhip, "toi": t + nhip * 0.5, "viec": viec}
	khu.append(k)
	return k


func _trong_khu(k: Dictionary, q: Node3D) -> bool:
	return k.diem.any(func(p: Vector3) -> bool: return _cach(q, p) <= k.r)


func _nhip_khu() -> void:
	khu = khu.filter(func(k: Dictionary) -> bool: return t < k.het)
	for k in khu:
		if t < k.toi:
			continue
		k.toi += k.nhip
		for q: Node3D in _quai():
			if _trong_khu(k, q):
				k.viec.call(q)


## Nối dây vào con quái rồi kéo nó về cách người `giu` mét, trong `lau` giây. day: tấm hình mắt dây [tên, cột, hàng, số khung, cỡ].
func _keo(q: Node3D, giu: float, lau: float, day: Array, xong_: Callable) -> void:
	keo.append({"q": q, "tu": q.position, "luc": t, "giu": giu, "lau": lau, "day": day, "xong": xong_, "mat": []})


func _nhip_keo() -> void:
	for k in keo.duplicate():
		var u: float = (t - k.luc) / k.lau
		var con: bool = is_instance_valid(k.q) and k.q.con_song()
		if u >= 1.0 or not con or not is_instance_valid(nguoi):
			for s in k["mat"]:
				s.queue_free()
			keo.erase(k)
			if con:
				k.q.tha_ra()
				k.xong.call(k.q)
			continue
		var v := _phang(k.tu - nguoi.position)
		var toi: Vector3 = nguoi.position + (v.normalized() if v.length() > 0.1 else huong) * minf(k.giu, v.length())
		k.q.mang_di(k.tu.lerp(toi, smoothstep(0.0, 1.0, u)), sin(u * PI) * 0.3)
		if k["mat"].is_empty():
			for i in 10:
				var s := DUNG_HINH.tao(k.day[0], k.day[1], k.day[2], false)
				s.frame = i % int(k.day[3])
				s.scale *= k.day[4]
				_nhuom(s, mau_vai, 0.25)
				s.top_level = true
				s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
				add_child(s)
				k["mat"].append(s)
		for i in k["mat"].size():
			var m: float = (i + 0.5) / k["mat"].size()
			k["mat"][i].global_position = (nguoi.position + Vector3(0, 0.9, 0.05)).lerp(k.q.position + Vector3(0, 0.75, 0.1), m) - Vector3(0, sin(m * PI) * 0.2 * (1.0 - u), 0)


# ---------------------------------------------------------------- đồ nghề: chiêu buff

func _bat_buff(ten: String, giay: float) -> void:
	da["buff"] = t + giay
	nguoi.buff_j = self
	tran.hien_so(nguoi.position + Vector3(0, 0.7, 0), ten, mau_vai.lightened(0.3), 1.2)


func _con_buff() -> bool:
	if not da.has("buff"):
		return false
	if t < da.buff and nguoi.bo_hinh == bo_dau and nguoi.mau > 0.0 and nguoi.buff_j == self:
		return true
	_tat_buff()
	return false


func _tat_buff() -> void:
	da.erase("buff")
	if is_instance_valid(nguoi) and nguoi.buff_j == self:
		nguoi.buff_j = null
	if is_instance_valid(vo):
		vo.queue_free()
	_het_buff()


func _het_buff() -> void:
	pass


func _exit_tree() -> void:
	if da.has("buff"):
		_tat_buff()


## Đòn J, K vừa trúng con này (quai.gd gọi).
func trung_j(_q: Node3D) -> void:
	pass


## Người đang có buff thì vừa bị đánh (nhan_vat.gd gọi, trước khi khiên đỡ). ai: con ra đòn, có khi không có (lửa, bẫy).
func bi_danh(_ai: Node3D, _luong: float) -> void:
	pass


# ---------------------------------------------------------------- đồ nghề: hình (mượn hình có sẵn)

func _nhuom(s: GeometryInstance3D, mau: Color, muc := 0.8) -> GeometryInstance3D:
	s.material_override.set_shader_parameter("bong", muc)
	s.material_override.set_shader_parameter("bong_mau", mau)
	return s


## Vòng sóng toả ra trên đất tới bán kính r.
func _vong_song(p: Vector3, r: float, mau: Color, giay := 0.3) -> void:
	var s := DUNG_HINH.tao("song", 6, 1, false)
	s.material_override.set_shader_parameter("phat", 1.0)
	_nhuom(s, mau, 0.85)
	var co := r / 2.0
	s.scale *= co
	s.position = MatCao.san(p) + Vector3(0, 0.05 + 16 * 0.04375 * co, 0.1)
	s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	tran.add_child(s)
	var tw := s.create_tween()
	tw.tween_property(s, "frame", 5, giay).from(0)
	tw.tween_callback(s.queue_free)


## Vệt chém cong ngay trên người con quái.
func _vet_chem(p: Vector3, co: float, mau: Color, xoay := INF) -> void:
	var s: Sprite3D = tran.hinh_dong("kn_rn_chem", 10, 3, 9, 178, 128, Vector2(89, 64), p, 42.0, randf() < 0.5, co, 1.2)
	s.rotation.z = randf_range(-1.2, 1.2) if xoay == INF else xoay
	_nhuom(s, mau, 0.75)


## Hình nhiều khung lặp đi lặp lại trong bấy nhiêu giây rồi tan. neo: điểm chạm đất trong ô.
func _hinh_lap(ten: String, cot: int, hang: int, tu: int, may: int, neo_y: float, p: Vector3, giay: float, fps: float, co := 1.0, cha: Node3D = null) -> Sprite3D:
	var s := DUNG_HINH.tao(ten, cot, hang, false)
	s.material_override.set_shader_parameter("phat", 1.15)
	s.scale *= co
	s.offset.y = neo_y - s.texture.get_height() / float(hang) * 0.5
	s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF if cha == null else Node.PHYSICS_INTERPOLATION_MODE_INHERIT
	s.position = p
	(cha if cha else tran).add_child(s)
	var lech_ := randf() * may
	var tw := s.create_tween()
	tw.tween_method(func(x: float) -> void: s.frame = tu + int(x + lech_) % may, 0.0, giay * fps, giay)
	tw.parallel().tween_method(DUNG_HINH.chinh.bind(s.material_override, "tan"), 0.0, 1.0, 0.3).set_delay(maxf(giay - 0.3, 0.0))
	tw.tween_callback(s.queue_free)
	return s


func _lua_dat(p: Vector3, giay: float, co := 0.8) -> void:
	_hinh_lap("kn_dn_chay", 3, 1, 0, 3, 58.0, MatCao.san(p) + Vector3(0, 0.02, 0.02), giay, 9.0, co * randf_range(0.85, 1.1))


## Vật nhỏ rơi từ trên cao xuống p.
func _roi_xuong(ten: String, p: Vector3, mau: Color, muc: float, co := 1.0, cao_ := 5.0, giay := 0.35, cot := 1, hang := 1, k := 0) -> void:
	var s := DUNG_HINH.tao(ten, cot, hang, false)
	s.frame = k
	s.material_override.set_shader_parameter("phat", 1.1)
	if muc > 0.0:
		_nhuom(s, mau, muc)
	s.scale *= co
	s.position = MatCao.san(p) + Vector3(0, cao_, 0)
	s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	tran.add_child(s)
	var tw := s.create_tween()
	tw.tween_property(s, "position:y", s.position.y - cao_ + 0.25, giay)
	tw.tween_method(DUNG_HINH.chinh.bind(s.material_override, "tan"), 0.0, 1.0, 0.15)
	tw.tween_callback(s.queue_free)


## Vật bay từ tay người. them: các biến của dan_moi.gd.
func _ban(them: Dictionary, trung: Callable) -> Node3D:
	var k := DAN.new()
	k.tran = tran
	k.dich = dich if _co_dich() else null
	k.huong = huong
	for ten: String in them:
		k.set(ten, them[ten])
	k.trung = trung
	k.position = _cho_nguoi() + huong * 0.6 + Vector3(0, 1.0, 0)
	tran.add_child(k)
	k.reset_physics_interpolation()
	return k


## Vật đã phóng bay về tay người (người chạy đi đâu cũng tìm tới). moi_nhip.call(chỗ), xong_.call().
func _ve_tay(s: Node3D, tu: Vector3, giay: float, moi_nhip: Callable, xong_: Callable) -> void:
	s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	s.position = tu
	if s.get_parent() == null:
		tran.add_child(s)
	var tw := s.create_tween().set_process_mode(Tween.TWEEN_PROCESS_PHYSICS)
	tw.tween_method(func(u: float) -> void:
		if not is_instance_valid(nguoi):
			return
		s.position = tu.lerp(nguoi.position + Vector3(0, 1.0, 0.1), u) + Vector3(0, 0.5 * sin(u * PI), 0)
		if moi_nhip.is_valid():
			moi_nhip.call(s.position), 0.0, 1.0, giay)
	tw.tween_callback(func() -> void:
		if is_instance_valid(self) and is_instance_valid(nguoi):
			xong_.call())
	tw.tween_callback(s.queue_free)


## Các vật nhỏ bay vòng quanh người suốt lúc còn buff: gọi mỗi nhịp.
func _vong_quanh(ten: String, cot: int, hang: int, so_khung: int, may: int, co: float, cao_: float, rong: float, mau: Color, muc: float) -> void:
	if not is_instance_valid(vo):
		vo = Node3D.new()
		nguoi.add_child(vo)
		for i in may:
			var s := DUNG_HINH.tao(ten, cot, hang, false)
			s.material_override.set_shader_parameter("phat", 1.15)
			if muc > 0.0:
				_nhuom(s, mau, muc)
			s.scale *= co
			vo.add_child(s)
	for i in vo.get_child_count():
		var g := t * 2.6 + TAU * i / vo.get_child_count()
		var s: Sprite3D = vo.get_child(i)
		s.position = Vector3(cos(g) * rong, cao_ + 0.12 * sin(t * 3.0 + i * 2.0), sin(g) * rong * 0.6)
		s.frame = int(t * 9.0 + i) % so_khung
		s.material_override.set_shader_parameter("tan", clampf(1.0 - (da.get("buff", 0.0) - t) / 0.6, 0.0, 1.0))
