extends "res://tools/_thu_nhiem_vu_hoa.gd"
## Tự chơi hết một tuyến nhiệm vụ bất kỳ theo đúng số liệu trong tuyen_*.gd: đi nói chuyện, xem đồ, đánh, làm từng việc riêng (kich_*.gd) bằng phím thật.
##   Godot --headless --fixed-fps 60 --path . -s res://tools/_thu_tuyen.gd -- <bộ hình> <từ việc> <đến việc>      (việc đếm từ 0; chụp hình: thêm "chup <thư mục>")

const O := 0.5
var luoi := {}
var tu_viec := 0
var den_viec := 7


func _initialize() -> void:
	var a := OS.get_cmdline_user_args()
	BO = a[0]
	tu_viec = int(a[1])
	den_viec = int(a[2])
	if a.size() > 4 and a[3] == "chup":
		chup = a[4]
	NV.nap()
	TV.nap()
	HN.nap()
	var phan := "%s_%d_%d" % [BO, tu_viec, den_viec]
	NV.tep = "user://nhiem_vu_thu_%s.json" % phan
	TV.tep = "user://tu_vi_thu_nv_%s.json" % phan
	HN.tep = "user://hoi_nhoc_thu_nv_%s.json" % phan
	_choi(phan)


func _choi(phan: String) -> void:
	await process_frame
	CC = root.get_node("ChuyenCanh")
	CC.bo_hinh = BO
	var ds: Array = NV.TUYEN[BO].NHIEM_VU
	await _tu(tu_viec, ds[tu_viec].giao.canh)
	for i in range(tu_viec, mini(den_viec, ds.size() - 1) + 1):
		var t := Time.get_ticks_msec()
		await _mot_viec(ds[i])
		print("--- %d %s: %.0f giây" % [i + 1, ds[i].ma, (Time.get_ticks_msec() - t) / 1000.0])
		if not ds[i].ma in NV._t().xong:
			break
	_kiem("xong tới việc %d" % (den_viec + 1), NV.so_nay() > den_viec)
	for t in [NV.tep, TV.tep, HN.tep]:
		if FileAccess.file_exists(t):
			DirAccess.remove_absolute(ProjectSettings.globalize_path(t))
	print("%s: đạt %d, sai %d" % [phan, dung_, sai])
	quit(1 if sai > 0 else 0)


func _mot_viec(q: Dictionary) -> void:
	await _doi(func() -> bool: return current_scene != null and not CC.dang, 600)
	nv = current_scene.get_node("NhanVat")
	nv.bat_tu = 9999.0
	if _hoi().mo:
		_bam(KEY_ESCAPE)
		await _cho(20)
	if NV.may.canh != q.giao.canh and NV.buoc() < 0:
		await _toi(q.giao.canh)
		await _cho(20)
	if q.get("tu_nhan", false):
		_kiem("tự nhận " + q.ma, await _doi(func() -> bool: return NV.buoc() >= 0, 200))
		if q.has("dua_toi"):
			_kiem("được đưa tới nơi", await _den(q.dua_toi[0]))
	else:
		await _nhan_viec(q.ma)
	for b in q.buoc.size():
		if NV.buoc() != b or NV.nay().get("ma", "") != q.ma:
			_kiem("%s tới bước %d (đang ở %s %d)" % [q.ma, b, NV.nay().get("ma", ""), NV.buoc()], false)
			return
		await _mot_buoc(q, NV.theo_chieu(q.buoc[b], BO), b)
	if not q.get("tu_tra", false):
		await _tra_viec(q.ma)


func _mot_buoc(q: Dictionary, v: Dictionary, b: int) -> void:
	nv.bat_tu = 9999.0
	var canh: String = v.canh if v.has("canh") else v.get("nguoi", v.get("vat", []))[0].canh
	if NV.may.canh != canh and v.loai not in ["noi", "xem"]:
		await _toi(canh)
		await _cho(20)
	nv.bat_tu = 9999.0
	_kiem("bảng nhiệm vụ: %s" % [NV.dong_hud()], NV.dong_hud().size() == 3 and str(NV.dong_hud()[1]).length() <= 44)
	var dau_canh := "%s_%d" % [q.ma, b]
	match v.loai:
		"noi", "xem":
			for lan in 5:
				if NV.buoc() != b or NV.nay().get("ma", "") != q.ma:
					break
				var con: Array = v.get("nguoi", v.get("vat", [])).filter(func(x: Dictionary) -> bool: return not x.nut in NV._t().da)
				if con[0].canh != NV.may.canh:
					await _toi(con[0].canh)
					await _cho(20)
				if v.loai == "noi":
					await _noi_het()
				else:
					for x: Dictionary in con:
						if x.canh == NV.may.canh:
							await _bat_chuyen(x.nut)
							await _anh("%s_%s" % [q.ma, x.nut])
							await _doc()
							await _cho(30)
		"nghe":
			await _nghe(q.ma)
		"ha":
			if v.get("dau", false):
				await _dau_dai(v, dau_canh)
			else:
				_dung(v.cho)
				await _cho(40)
				await _anh(dau_canh)
				_kiem("có quái", await _doi(func() -> bool: return not NV.may.quai.is_empty(), 60))
				if v.has("luat"):
					_kiem("có luật " + v.luat.kieu, is_instance_valid(NV.may.luat))
				for i in 40:
					if NV.buoc() != b or NV.nay().get("ma", "") != q.ma:
						break
					nv.bat_tu = 9999.0
					var con: Array = get_nodes_in_group("quai").filter(func(x: Node) -> bool: return x.loai in v.quai and x.con_song())
					if not con.is_empty():
						_ha_mot(con[0])
					else:                              # con đang nấp: tới sát cho nó dậy
						for x: Variant in NV.may.quai:
							if is_instance_valid(x) and x.trang_thai >= x.NAP:
								_dung(x.global_position + Vector3(0.8, 0, 0.8))
								await _cho(40)
								break
					await _cho(6)
				if NV.buoc() == b and NV.nay().get("ma", "") == q.ma:
					print("   còn ", NV._t().dem, " ", NV.may.quai.map(func(x: Variant) -> Variant: return [x.loai, x.mau, x.trang_thai, x.global_position] if is_instance_valid(x) else null))
		"kich":
			await _cho(20)
			var k: Node3D = NV.may.kich
			_kiem("có việc riêng", is_instance_valid(k))
			if not is_instance_valid(k):
				return
			var ten := "_k_" + str(v.kich).get_file().get_basename().trim_prefix("kich_")
			await call(ten, k, v, dau_canh)
	var kip := await _doi(func() -> bool: return NV.buoc() != b or NV.nay().get("ma", "") != q.ma, 900)
	_kiem("xong %s bước %d (%s)" % [q.ma, b, v.hud], kip)
	await _cho(12)
	await _doi(func() -> bool: return not NV.may.dang_do and not CC.dang, 400)
	_kiem("cử động lại được sau bước", not nv.has_meta("dang_noi") or NV.may.dang_noi() or NV.viec().get("loai", "") == "kich")
	_kiem("hệ số đòn trở lại 1", absf(nv.he_sat - 1.0) < 0.01 or is_instance_valid(NV.may.luat) or NV.viec().has("cang_dau") or "coc" in str(v.get("kich", "")))


func _dau_dai(v: Dictionary, anh: String) -> void:
	_dung(v.lui)
	_kiem("đối thủ ra: " + v.quai[0], await _vao_tran(v.quai[0]))
	nv.bat_tu = 9999.0
	await _cho(30)
	await _anh(anh)
	if v.has("luat"):
		_kiem("có luật " + v.luat.kieu, is_instance_valid(NV.may.luat))
	var q := _doi_thu(v.quai[0])
	if q == null:
		return
	if v.has("nua"):
		q.trung_don(q.so.mau * 0.6, Vector3.ZERO, true, "chuan")
		_kiem("có lời giữa trận", await _doi(func() -> bool: return _hoi().mo, 400))
		await _doc()
		await _cho(30)
	q.remove_meta("chua_nga")
	q.trung_don(99999.0, Vector3.RIGHT, true, "chuan")
	await _cho(4)


# ---------------- đi bộ có tìm đường ----------------

func _trong(o: Vector2i) -> bool:
	var khoa_ := [NV.may.canh, o]
	if not luoi.has(khoa_):
		var ts := PhysicsShapeQueryParameters3D.new()
		var s := CapsuleShape3D.new()
		s.radius = 0.42
		s.height = 1.6
		ts.shape = s
		ts.collision_mask = 1
		ts.exclude = [nv.get_rid()]
		ts.transform = Transform3D(Basis.IDENTITY, Vector3(o.x * O, nv.call("get_script").get_path().length() * 0.0 + _cao(o.x * O, o.y * O) + 1.0, o.y * O))
		var ds: Array = nv.get_world_3d().direct_space_state.intersect_shape(ts, 8)
		luoi[khoa_] = ds.all(func(d: Dictionary) -> bool: return d.collider.is_in_group("quai")) and o.x * O > nv.gioi_han_min.x and o.x * O < nv.gioi_han_max.x and o.y * O > nv.gioi_han_min.y and o.y * O < nv.gioi_han_max.y
	return luoi[khoa_]


func _cao(x: float, z: float) -> float:
	return load("res://canh/mat_cao.gd").cao_tai(x, z)


func _duong(tu: Vector3, toi: Vector3) -> Array:
	var a := Vector2i(roundi(tu.x / O), roundi(tu.z / O))
	var b := Vector2i(roundi(toi.x / O), roundi(toi.z / O))
	var truoc := {a: a}
	var hang := [a]
	var i := 0
	while i < hang.size() and i < 60000:
		var o: Vector2i = hang[i]
		i += 1
		if (o - b).length() <= 2.0:
			var ds := []
			while o != a:
				ds.push_front(Vector3(o.x * O, 0, o.y * O))
				o = truoc[o]
			return ds
		for d: Vector2i in [Vector2i(1, 0), Vector2i(-1, 0), Vector2i(0, 1), Vector2i(0, -1)]:
			var k := o + d
			if not truoc.has(k) and _trong(k) and absf(_cao(k.x * O, k.y * O) - _cao(o.x * O, o.y * O)) < 0.8:
				truoc[k] = o
				hang.append(k)
	return []


## Đi bộ thật (đặt vận tốc như bấm phím) theo đường tìm được, để người theo sau có vết chân.
func _di_toi(p: Vector3, nhanh := 6.0) -> bool:
	var ds := _duong(nv.global_position, p)
	if ds.is_empty():
		return nv.global_position.distance_to(p) < 1.6
	for d: Vector3 in ds:
		nv.bat_tu = 9999.0
		for i in 30:
			var h := Vector2(d.x - nv.global_position.x, d.z - nv.global_position.z)
			if h.length() <= nhanh / 60.0:
				break
			h = h.normalized() * nhanh / 60.0
			nv.global_position += Vector3(h.x, 0, h.y)
			await physics_frame
	return true


func _don(anh := "") -> void:
	for i in 60:
		var con: Array = NV.may.quai.filter(func(x: Variant) -> bool: return is_instance_valid(x) and x.con_song())
		if con.is_empty():
			return
		if i == 0 and anh != "":
			await _cho(50)
			await _anh(anh)
			con = con.filter(func(x: Variant) -> bool: return is_instance_valid(x) and x.con_song())
		if not con.is_empty():
			_ha_mot(con[0])
		await _cho(4)


# ---------------- từng việc riêng ----------------

## Nhấn rồi thả thật (việc riêng đọc phím bằng trạng thái đang giữ).
func _go(k: Key) -> void:
	_nhan(k, true)
	await _cho(2)
	await process_frame
	_nhan(k, false)
	await _cho(2)
	await process_frame



func _k_lua_tho(k: Node3D, v: Dictionary, anh: String) -> void:
	_dung(v.cho)
	await _cho(20)
	# bước lúc lửa đang phồng thì phải bỏng
	await _doi(func() -> bool: return k._cao(0) > 0.75, 300)
	nv.global_position.x = k._x(0)
	await _cho(4)
	_kiem("bước lúc lửa phồng thì bỏng, về đầu", k.bong == 1 and nv.global_position.distance_to(k.dat(v.cho)) < 1.0)
	await _cho(80)
	await _anh(anh)
	var bong: int = k.bong
	var qua := -1
	for i in 60 * 60:
		if k.het:
			break
		var x: float = nv.global_position.x
		var ke := -1
		for h in k.hang.size():
			if k._x(h) > x + 0.05:
				ke = h
				break
		if ke >= 0 and k._x(ke) - x < 1.2 and k._cao(ke) < 0.3 and sin(TAU * (k.gio / k.CHU_KY - ke * 0.23)) < 0.0:
			qua = ke
		var di: bool = ke < 0 or k._x(ke) - x > 0.9 or qua == ke
		_nhan(KEY_D, di)
		await physics_frame
		if k.bong > bong:
			bong = k.bong
			qua = -1
			print("   bỏng ở x %.2f z %.2f, hàng %d, lửa %.2f" % [x, nv.global_position.z, ke, k._cao(maxi(ke, 0))])
	_nhan(KEY_D, false)
	_kiem("qua hết lửa, bỏng thêm %d lần" % (k.bong - 1), k.het and k.bong == 1)


func _k_coc(k: Node3D, v: Dictionary, anh: String) -> void:
	var phim: Key = (KEY_1 + int(v.get("chieu", 1))) as Key
	var b := NV.buoc()
	if v.has("gong"):
		await _coc_gong(k, v, anh)
		return
	for bo_ in v.get("bo", [0]).size():
		var c: Vector3 = v.cho
		var thay := 0
		var lech := Vector3.ZERO
		if v.has("bo"):                       # bộ cọc dời ra xa dần thì đứng quanh bộ ấy
			for d: Vector3 in v.bo[bo_]:
				lech += d / v.bo[bo_].size()
			c += lech
		for h: Vector3 in ([Vector3(-3.0, 0, 0) - lech] if lech.length() > 2.0 else []) + [Vector3(-3.0, 0, 0), Vector3(3.0, 0, 0), Vector3(-2.0, 0, 0), Vector3(-4.5, 0, 0), Vector3(-6.5, 0, 0), Vector3(-9, 0, 0), Vector3(0, 0, 3.0), Vector3(-1.2, 0, 0), Vector3(0, 0, 0.1), Vector3(0, 0, 5.0)]:
			if not is_instance_valid(k) or k.xong or NV.buoc() != b:
				break
			var truoc: int = k.thu
			await _ra_chieu(phim, c + h, c, "%s_%d_chieu" % [anh, bo_] if thay == 0 else "")
			thay += 1
			await _cho(30)
			print("   bộ %d đứng %s: %s" % [bo_, h, "đủ" if not is_instance_valid(k) or k.xong or k.thu != truoc else "chưa đủ, %s" % [k.coc.map(func(x: Node3D) -> bool: return x.trung_boi != 0)]])
			if is_instance_valid(k) and (k.xong or k.thu != truoc):
				break
		_kiem("chiêu trúng cả bộ cọc %d sau %d lần" % [bo_, thay], not is_instance_valid(k) or k.xong or k.thu > bo_ or NV.buoc() != b)
		for i in 200:
			if not is_instance_valid(k) or not k.xong:
				break
			await physics_frame


## Chiêu bồi sức: để hết sức một lần cho nó nhắc lại, rồi ra chiêu và đánh thường từng cọc.
func _coc_gong(k: Node3D, v: Dictionary, anh: String) -> void:
	var phim: Key = (KEY_1 + int(v.get("chieu", 1))) as Key
	await _ra_chieu(phim, v.cho + Vector3(0, 0, 3.2), v.cho, anh + "_chieu")
	_kiem("hết sức thì được làm lại", await _doi(func() -> bool: return k.lan == 0, 900) and not k.xong)
	if v.get("mac", false):
		_ra_chieu(phim, v.cho + Vector3(0, 0, 3.2), v.cho)      # khoác áo thì cả mười giây vẫn đang là chiêu ấy
		await _cho(80)
	else:
		await _ra_chieu(phim, v.cho + Vector3(0, 0, 3.2), v.cho)
	for c: Node3D in k.coc.duplicate():
		for i in 6:
			if not is_instance_valid(k) or k.xong or (k.gong_con <= 0.0 and not v.get("mac", false)) or c.luc_trung > k.gong_tu:
				break
			_dung(c.position + Vector3(0, 0, 1.3))
			_bam(KEY_W)
			if v.get("mac", false):
				await _go(KEY_J)
				await _cho(26)
			_bam(KEY_J)
			await _doi(func() -> bool: return nv.trang_thai == nv.THUONG, 20 if v.get("mac", false) else 120)
			await _cho(4)
	var du := false
	for i in 200:
		if not is_instance_valid(k) or k.xong:
			du = true
			break
		await physics_frame
	_kiem("đánh đủ cọc trước khi hết sức", du)


func _k_hoi_nhanh(k: Node3D, v: Dictionary, anh: String) -> void:
	await _di_toi(v.cho)
	_dung(v.cho)
	await _cho(110)
	await _anh(anh)
	_kiem("để hết giờ thì hỏi lại câu ấy", await _doi(func() -> bool: return k.gio < 0.0 and k.vi == 0, 700))
	for i in v.cau.size():
		await _doi(func() -> bool: return k.gio > 0.3 and k.dap < 0 and k.vi == i, 400)
		await _go([KEY_1, KEY_2, KEY_3][i % v.cau[i].dap.size()])
		await _cho(20)


func _k_dung_luc(k: Node3D, v: Dictionary, anh: String) -> void:
	_kiem("đi tới được chỗ đứng", await _di_toi(v.cho))
	_dung(v.cho)
	var lan := 0
	for i in 40:
		if k.het or k.luot >= v.luot.size():
			break
		var l: int = k.luot
		var lu: Dictionary = v.luot[l]
		await _doi(func() -> bool: return k.gio >= lu.lau * 0.6 or k.het, 600)
		if lan == 0 or l != lan - 1:
			await _anh("%s_%d" % [anh, l])
		if not lu.get("thua", false):
			await _doi(func() -> bool: return k.gio >= lu.lau - 0.05, 300)
			await _go(lu.get("phim", v.get("phim", KEY_J)))
		await _doi(func() -> bool: return k.luot != l or k.het or k.gio < 0.0, 200)
		lan = l + 1
	_kiem("đúng lúc đủ %d lượt" % v.luot.size(), k.het)


func _k_ha_len(k: Node3D, v: Dictionary, anh: String) -> void:
	for i in v.ten.size():
		var g: Dictionary = k._gan()
		_kiem("đi tới được kẻ trà trộn", await _di_toi(g.n.global_position + Vector3(0.9, 0, 0.6)))
		if i == 0:
			await _doi(func() -> bool: return not k._reo(), 400)
			await _cho(10)
			await _go(KEY_J)
			await _cho(6)
			_kiem("bấm lúc im thì bị để ý", k.lo > 0.0 and k._da() == 0)
			await _doi(func() -> bool: return k.lo <= 0.0, 300)
		await _doi(func() -> bool: return k._reo(), 400)
		await _cho(20)
		if i == 0:
			await _anh(anh)
		await _go(KEY_J)
		await _cho(10)
	_kiem("hạ đủ, không ai thấy", k.het)


func _k_canh(k: Node3D, v: Dictionary, anh: String) -> void:
	_nhan(KEY_ENTER, true)
	var n := 0
	for i in 60 * 60:
		if not is_instance_valid(k) or k.het:
			break
		if i in [120, 400]:
			await _anh("%s_%d" % [anh, i])
		if k.cho_phim != "" and i % 20 == 0:
			for d: Array in v.dien:
				if d[0] == "bam":
					if n == 0:
						await _anh(anh + "_bam")
					var cc: CanvasLayer = root.get_node("ChuyenCanh")
					_kiem("đợi bấm phím thì phải thấy lời nhắc", cc.chu.visible and cc.chu.text.contains(k.cho_phim) if cc.man.color.a > 0.05 else k.chu.visible)
					await _go(d[1])
					n += 1
					break
		await physics_frame
	_nhan(KEY_ENTER, false)


func _k_tran_tram(k: Node3D, _v: Dictionary, anh: String) -> void:
	_nhan(KEY_ENTER, true)
	var b := NV.buoc()
	for i in 60 * 60:
		if NV.buoc() != b:
			break
		if i == 200:
			await _anh(anh)
		await physics_frame
	_nhan(KEY_ENTER, false)


func _k_tran_thua(k: Node3D, v: Dictionary, anh: String) -> void:
	_kiem("đi tới được chỗ đánh", await _di_toi(v.cho))
	_dung(v.cho + Vector3(-1.5, 0, 0))
	await _cho(60)
	await _anh(anh)
	if v.get("doi_danh", false):
		var o: Vector3 = k.han.global_position
		await _cho(200)
		_kiem("hắn đứng yên khi mình chưa đánh", is_instance_valid(k.han) and k.han.global_position.distance_to(o) < 0.3)
	for i in int(v.get("can_trung", v.get("tu_dung", 2 if v.get("do", false) or v.get("doi_danh", false) else 0))):
		k.han.trung_don(5.0, Vector3.ZERO, false, "chuan")
		await _cho(20)
	if v.has("can_trung"):
		_kiem("trúng đủ %d đòn" % v.can_trung, k.da_du)
	if v.has("tu_dung"):
		_kiem("nhát cuối tự dừng", k.het)
		await _anh(anh + "_dung")
		return
	if v.has("vo_san"):
		await _cho(400)
		_kiem("sàn vỡ dần", k.o.any(func(x: Dictionary) -> bool: return x.vo))
		await _anh(anh + "_vo")
	for i in 4 * int(v.get("lan", 3)):
		if not is_instance_valid(k) or k.het:
			break
		if k.nam:
			if i == 1:
				await _anh(anh + "_guc")
			for j in 30:
				await _go(KEY_J)
				await _cho(4)
				if not k.nam:
					break
		else:
			nv.bat_tu = 0.0
			nv.trung_don(999999.0, Vector3.ZERO)
			if not k.nam:
				print("   chưa gục: trạng thái %d máu %.0f bất tử %.1f da %d" % [nv.trang_thai, nv.mau, nv.bat_tu, k.da])
			await _cho(50)
	_kiem("gục đủ số lần thì hết", not is_instance_valid(k) or k.het)
	await _doi(func() -> bool: return not NV.may.dang_do, 600)


func _k_dua_dan(k: Node3D, v: Dictionary, anh: String) -> void:
	for i in 12:
		var cho: Array = k._la(k.CHO)
		if cho.is_empty():
			break
		_kiem("đi tới được người thứ %d" % (i + 1), await _di_toi(k.cho_toi()))
		await _cho(20)
		if i == 1:
			await _anh(anh)
		await _don()
	await _di_toi(v.cong)
	for i in 14:
		if NV.viec().get("kich", "") != v.kich:
			break
		await _don()
		await _cho(60)
	_kiem("đưa đủ người", NV.viec().get("kich", "") != v.kich)


func _k_giu_vong(k: Node3D, v: Dictionary, anh: String) -> void:
	_kiem("đi tới được vòng", await _di_toi(v.cho))
	_dung(v.cho)
	for i in v.dot.size():
		_kiem("đợt %d ra" % (i + 1), await _doi(func() -> bool: return k.dot == i and not NV.may.quai.filter(func(x: Variant) -> bool: return is_instance_valid(x) and x.con_song()).is_empty(), 500))
		if i == 0:
			await _cho(80)
			_dung(v.cho + Vector3(0, 0, float(v.get("r", 3.0)) + 2.0))
			await _cho(80)
			_kiem("ra khỏi vòng thì báo đỏ", k.ngoai > k.CHO_VE)
			_dung(v.cho)
			var gan: Array = NV.may.quai.filter(func(x: Variant) -> bool: return is_instance_valid(x) and x.con_song())
			_kiem("quái vào tới nơi (%.1f m)" % gan[0].global_position.distance_to(nv.global_position), await _doi(func() -> bool: return is_instance_valid(gan[0]) and gan[0].global_position.distance_to(nv.global_position) < 4.0, 500))
		await _don(anh if i == v.dot.size() - 1 else "")
		await _cho(20)


func _k_can_ngan(_k: Node3D, v: Dictionary, anh: String) -> void:
	_kiem("đi tới được chỗ giữa", await _di_toi(v.cho))
	_dung(v.cho)
	await _cho(240)
	await _anh(anh)


func _k_go_am(k: Node3D, v: Dictionary, anh: String) -> void:
	_kiem("đi tới được chỗ gõ", await _di_toi(v.cho))
	for i in v.bai.size():
		await _doi(func() -> bool: return not k.nghe and k.bai == i, 900)
		await _cho(10)
		if i == 0:
			await _anh(anh)
		var sai_thu: bool = i == 0
		for j in v.bai[i].size() + (1 if sai_thu else 0):
			var x: int = v.bai[i][j - 1 if sai_thu else j] if not (sai_thu and j == 0) else (int(v.bai[i][0]) + 1) % v.nut.size()
			if v.get("phim", false):
				await _go(k.PHIM[x][0])
			else:
				_dung(k.nut[x].p + Vector3(0, 0, 1.1))
				await _cho(4)
				await _go(KEY_J)
			await _cho(16)
			if sai_thu and j == 0:
				_kiem("gõ sai thì nghe lại", k.nghe)
				await _doi(func() -> bool: return not k.nghe, 900)
				await _cho(10)


func _k_chay(k: Node3D, v: Dictionary, anh: String) -> void:
	for i in v.moc.size() + 2:
		if k.het:
			break
		_kiem("đi tới được chỗ %d" % (i + 1), await _di_toi(k.cho_toi(), 7.0))
		_dung(k.cho_toi())
		if i == 1:
			await _anh(anh)
		await _cho(10 + int(float(v.get("dung", 0.0)) * 62.0))
	_kiem("qua hết các chỗ", k.het)


func _k_tim_mat(k: Node3D, v: Dictionary, anh: String) -> void:
	_kiem("đi tới được đám đông", await _di_toi(v.dan[0][1]))
	for i in v.truy.size():
		var o: int = v.truy[i].o
		if i == 0:
			var nham: Node3D = k.dan[(o + 1) % k.dan.size()]
			_dung(nham.global_position + Vector3(0.6, 0, 0.8))
			await _cho(20)
			await _anh(anh)
			await _go(KEY_J)
			await _cho(10)
			_kiem("nhầm người thì không đánh", not k.danh)
			await _cho(80)
		_dung(k.dan[o].global_position + Vector3(0.5, 0, 0.7))
		await _cho(20)
		await _go(KEY_J)
		await _cho(10)
		_kiem("đúng mặt: %s" % v.truy[i].giay[0], k.danh)
		await _cho(20)
		await _don(anh + "_danh" if i == 0 else "")
		await _cho(40)


func _k_cong_thay(k: Node3D, v: Dictionary, anh: String) -> void:
	for i in 20:
		if k.het:
			break
		var con: Array = NV.may.quai.filter(func(x: Variant) -> bool: return is_instance_valid(x) and x.con_song())
		if not con.is_empty():
			await _go(KEY_J)
			await _cho(40)
			_kiem("đặt thầy xuống", not k.cong)
			await _don()
			await _cho(30)
		if not k.cong:
			await _di_toi(k.thay.global_position)
			await _cho(60)
			await _go(KEY_E)
			await _cho(10)
			_kiem("cõng lại", k.cong)
			if not k.cong:
				print("   đứng cách %s, trạng thái %d, đang nói %s, quái còn %s, khóa %s" % [k.thay.global_position - nv.global_position, nv.trang_thai, _hoi().mo, NV.may.quai.filter(func(x: Variant) -> bool: return is_instance_valid(x) and x.con_song()).size(), k.ban()])
		_kiem("cõng tới chỗ %d" % (k.vi + 1), await _di_toi(k.cho_toi(), 3.6))
		if i == 0:
			await _anh(anh)
		await _cho(20)
	_kiem("cõng tới nơi", k.het)


func _k_lang_nghe(k: Node3D, v: Dictionary, anh: String) -> void:
	_dung(v.cho)
	await _cho(20)
	await _go(KEY_J)
	await _cho(45)
	await _anh(anh)
	for i in v.kep.size():
		_kiem("đi tới được đống gạch", await _di_toi(v.kep[i][1]))
		await _cho(40)
		await _go(KEY_J)
		await _cho(130)
	_kiem("cứu đủ người", k.con.is_empty())


func _k_mot_nhat(k: Node3D, v: Dictionary, anh: String) -> void:
	var sai_o := (int(v.dung) + 1) % int(v.diem.size())
	for o: int in [sai_o, v.dung]:
		var p: Vector3 = v.cho + v.diem[o]
		_kiem("đứng được chỗ %d" % o, await _di_toi(p))
		await _ra_chieu(KEY_1, p, v.cho, anh if o == v.dung else "")
		await _cho(60)
		if not is_instance_valid(k):
			break
		if o == sai_o:
			_kiem("sai chỗ thì sang ngày sau", await _doi(func() -> bool: return k.ngay == 2 and not k.dang_toi, 600))
			await _cho(60)
	_kiem("đúng chỗ thì đá nứt", not is_instance_valid(k) or k.het)


func _k_xoay(k: Node3D, v: Dictionary, anh: String) -> void:
	_dung(v.cho)
	await _cho(30)
	await _go(KEY_N)
	_kiem("trong xoáy bấm N không lên ngựa", not nv.cuoi)
	nv.len_ngua()
	k.khoa(true)
	_kiem("đang cưỡi ngựa mà vào xoáy thì xuống ngựa", not nv.cuoi)
	_nhan(KEY_A, true)
	await _cho(60)
	_kiem("bơi ngược thì đuối", k.suc < 90.0)
	_kiem("lời dẫn bảo thả phím", root.get_node("ChuyenCanh").chu.text.contains("Thả hết phím"))
	_nhan(KEY_A, false)
	await _anh(anh)
	for i in v.keo.size():
		_kiem("tới khe %d" % (i + 1), await _doi(func() -> bool: return k.ra <= 0.0 and k.lan == i and k.r > v.r * 0.82 and absf(wrapf(k.goc - deg_to_rad(v.khe), -PI, PI)) < 0.2, 2400))
		_kiem("tới nơi thì lời dẫn bảo bấm L", root.get_node("ChuyenCanh").chu.text.contains("BẤM L"))
		if i == 0:
			await _anh(anh + "_khe")
		await _go(KEY_L)
		await _cho(20)
	_kiem("kéo đủ người", k.het)
