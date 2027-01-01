extends SceneTree
## Bộ chiêu mới với bầy quái thật của bản đồ: tung năm chiêu, đánh J xen giữa, quái có đánh lại, có gục; rồi bỏ đi xa: quái phải về chỗ và sạch cháy, độc, loạng choạng, khiêu khích.
##   godot --headless --fixed-fps 60 --path . -s res://tools/_thu_quai_that.gd -- <bộ hình> [cảnh.tscn]
##   hoa_tieu4 (Nhật Sa) đừng thử ở hoang_sa, tho_riu_nu (Kiều Mãn) đừng thử ở dong_co: đó là quê của họ, nhiệm vụ mở màn dọn hết quái.
const PHIM := [KEY_1, KEY_2, KEY_3, KEY_4, KEY_5, KEY_J]
var nv: Node3D
var loi := 0
var bo := ""


func _initialize() -> void:
	var a := OS.get_cmdline_user_args()
	bo = a[0]
	change_scene_to_file(a[1] if a.size() > 1 else "res://canh/hoa/hoang_sa/hoang_sa.tscn")
	_chay()


func _bam(k: Key) -> void:
	for b in [true, false]:
		var e := InputEventKey.new()
		e.physical_keycode = k
		e.keycode = k
		e.pressed = b
		Input.parse_input_event(e)


func _soat(dung: bool, ten: String) -> void:
	if not dung:
		loi += 1
		print("LOI ", bo, " ", ten)


func _con() -> Array:
	return get_nodes_in_group("quai").filter(func(q: Node3D) -> bool: return q.con_song() and not q.has_meta("chua_nga"))


## Cả con còn nằm ẩn (vùi cát, giả đồ vật): có map mới vào thì cả bầy đều ẩn, phải tới gần mới dậy.
func _tat() -> Array:
	return get_nodes_in_group("quai").filter(func(q: Node3D) -> bool: return q.trang_thai != q.CHET and not q.has_meta("chua_nga"))


func _gan(p: Vector3) -> Array:
	var ds := _con()
	if ds.is_empty():
		ds = _tat()
	ds.sort_custom(func(a: Node3D, b: Node3D) -> bool: return a.position.distance_to(p) < b.position.distance_to(p))
	return ds


func _chay() -> void:
	while current_scene == null:
		await process_frame
	for i in 60:
		await physics_frame
	nv = current_scene.get_node("NhanVat")
	nv._nap_hinh(bo)
	var tong := _tat().size()
	_soat(tong >= 3, "bản đồ có quái: %d" % tong)
	var bat_dau := nv.position
	var goc: Vector3 = _gan(nv.position)[0].position
	var trung_don := 0
	var khieu := 0
	var ra := [0, 0, 0, 0, 0]
	var cu := nv.trang_thai as int
	var mau: float = nv.mau_toi_da
	var khien := 0.0
	for q in _tat():                               # trâu hơn cho còn đủ bầy tới cuối, vẫn gục được
		q.mau *= 6.0 if "tieu" in bo or "kim_kiem" in bo else (4.0 if "kim_giao" in bo else 1.5)      # tiêu bay đi bay về, kiếm tự bay đi đâm, giáo có lính đâm theo: hạ rất nhanh
	var mau_q := {}
	var gay := 0.0                                 # tổng máu quái đã mất
	var nga := 0
	for i in 1500:                                 # 25 giây giữa bầy
		if i % 240 == 0:
			var g := _gan(nv.position)
			if not g.is_empty() and (g[0].position.distance_to(nv.position) > 6.0 or _con().is_empty()):
				var g0: Node3D = g[0]      # cả bầy đang ẩn: đứng hẳn vào vùng của nó thì nó mới dậy
				var vao := Vector3(1.5, 0, 1.0) if not _con().is_empty() or g0.vung.is_empty() else (Vector3(g0.vung[0], g0.position.y, g0.vung[1]) - g0.position).limit_length(1.8)
				nv.position = g0.position + vao
				nv.reset_physics_interpolation()
		if nv.trang_thai == nv.THUONG and i % 8 == 0:
			nv.noi_luc = nv.noi_luc_toi_da
			var k: int = ra.find(0) if ra.has(0) and i % 16 == 0 else randi() % PHIM.size()
			if k < 5 and nv.hoi_kn[bo][k] > 0.0:
				nv.hoi_kn[bo][k] = minf(nv.hoi_kn[bo][k], 1.0)
				k = 5
			_bam(PHIM[k])
		if nv.trang_thai == nv.KY_NANG and cu != nv.KY_NANG:
			ra[nv.chieu_nay.so] += 1
		cu = nv.trang_thai
		await physics_frame
		if nv.mau < mau or nv.khien < khien:          # khiên đỡ hết cũng là bị đánh trúng
			trung_don += 1
		khien = nv.khien
		if nv.mau < nv.mau_toi_da * 0.4:
			nv.mau = nv.mau_toi_da
		mau = nv.mau
		khieu += _con().filter(func(q: Node3D) -> bool: return q.khieu > 0.0).size()
		for q in _con():
			gay += maxf(float(mau_q.get(q, q.mau)) - q.mau, 0.0)
			mau_q[q] = q.mau
		for q: Variant in mau_q.keys():
			if not is_instance_valid(q) or not q.con_song():
				mau_q.erase(q)
				nga += 1
		for q in _con():
			_soat(q.position.is_finite() and absf(q.position.y) < 40.0, "quái bay lạc %s" % q.position)
		_soat(nv.position.is_finite() and nv.mau > 0.0, "người lạc hoặc gục")
		if loi > 5:
			break
	# Phái khống chế nhiều (gậy dài) có lượt quái không chạm nổi người: đứng yên giữa bầy xem quái có còn biết đánh không
	for i in 900:
		if trung_don > 0:
			break
		if i % 240 == 0 and not _gan(nv.position).is_empty():
			nv.position = _gan(nv.position)[0].position + Vector3(1.5, 0, 1.0)
			nv.reset_physics_interpolation()
		await physics_frame
		if nv.mau < mau or nv.khien < khien:
			trung_don += 1
		mau = nv.mau
		khien = nv.khien
	var het := tong - _tat().size()
	_soat(ra.all(func(n: int) -> bool: return n > 0), "ra đủ năm chiêu %s" % [ra])
	_soat(trung_don > 0, "quái có đánh lại")
	_soat(gay > 0.0, "đánh mà quái không mất máu")
	_soat(khieu > 0 or not "riu" in bo, "có khiêu khích")
	# bám hiệu ứng lên mấy con còn sống rồi bỏ đi thật xa
	await _doi_het_chieu()
	for i in 2400:                                 # chiêu cuối hạ sạch cả bầy thì đợi quái mọc lại
		if not _con().is_empty():
			break
		nv.mau = nv.mau_toi_da
		await physics_frame
	var bam := _gan(nv.position).slice(0, 4)
	_soat(not bam.is_empty(), "hết sạch quái")
	for q: Node3D in bam:                          # đặt lại quanh ổ của con đầu tiên, người đứng ngay giữa ổ
		q.position = bam[0].nha + Vector3(randf_range(-2, 2), 0, randf_range(-2, 2))
		q.nha = bam[0].nha
		q.vung = bam[0].vung
		q.dang_ve = false
		q.reset_physics_interpolation()
	if not bam.is_empty():
		nv.position = bam[0].nha
		nv.reset_physics_interpolation()
	for q: Node3D in bam:
		q.mau = 99999.0
		q.bi_chay(3, 1.0)
		q.bi_doc(30.0, 1.0)
		q.loang_choang(1.0)
		q.khieu_khich(2.0)
	for i in 90:
		await physics_frame
	bam = bam.filter(func(q: Variant) -> bool: return is_instance_valid(q) and q.con_song() and q.trang_thai != q.DAO and not q.vung.is_empty())
	_soat(not bam.is_empty(), "không con nào đuổi theo")
	nv.position = bat_dau if bat_dau.distance_to(nv.position) > 25.0 else nv.position + Vector3(60, 0, 0)
	nv.reset_physics_interpolation()
	for i in 1500:
		nv.mau = nv.mau_toi_da
		nv.velocity = Vector3.ZERO
		await physics_frame
		if nv.hoi_tieu and not nv.hoi_tieu.tieu.is_empty():     # phi tiêu còn cắm gần nhà quái thì còn đốt, đợi nó tự về hết
			continue
		if bam.all(func(q: Variant) -> bool: return not is_instance_valid(q) or q.trang_thai == q.DAO and not q.dang_ve):
			break
	for i in 420:                                  # đất cháy, khói độc của chiêu còn lại trên bản đồ tan hết đã
		nv.mau = nv.mau_toi_da
		await physics_frame
	for q: Variant in bam:
		if is_instance_valid(q) and q.con_song():
			_soat(q.trang_thai == q.DAO, "%s chưa về chỗ, trạng thái %d" % [q.loai, q.trang_thai])
			_soat(q.chay_tang == 0 and q.doc_giay <= 0.0 and q.khieu <= 0.0 and q.loang <= 0.0, "%s về chỗ rồi còn hiệu ứng: %s" % [q.loai, [q.chay_tang, q.doc_giay, q.khieu, q.loang]])
	print("%s: ra chiêu %s, bị trúng %d lần, hạ %d/%d (cả con mọc lại: %d), quái mất %d máu, theo về %d, LOI %d" % [bo, ra, trung_don, het, tong, nga, gay, bam.size(), loi])
	quit(1 if loi else 0)


func _doi_het_chieu() -> void:
	for i in 300:
		if nv.trang_thai == nv.THUONG:
			return
		await physics_frame
