extends Node
## Luật đánh riêng của từng người trong một bước "ha" (mục `luat` = {kieu, ...}); viec_nv.gd gắn vào lúc bước ấy bắt đầu, hết bước thì gỡ. Cả đòn thường lẫn chiêu đều tính.
##   ne: né xong mới đánh đau, đánh trước thì như gãi (Lam Tuyền) · dung_yen: đứng yên càng lâu nhát sau càng nặng (Nghiêm Thạch)
##   it_don: đếm số đòn, ít hơn `tot` thì được khen (Giang Trạm) · noi_luc: chân khí chỉ còn `phan` của thanh (Nguyệt Triều)
##   vong: ra khỏi vòng bán kính `r` quanh `cho` quá lâu là thua (Kha Trì, Kiều Mãn) · doi_don: đòn lặp lại thì đối thủ quen, đánh nhẹ hều (Phù Dao)
##   bao_truoc: báo trước đòn kết, chưa dùng đúng đòn ấy thì địch chưa ngã (Nhật Sa) · hoc_lom: né đủ ba lần thì học được ngón ấy, đánh trả rất nặng (Tạ Lãng)
##   giu_xa: đứng xa thì đau, để áp sát thì yếu (Lâm Vọng, Cao Tịch) · ru: địch đang chậm, đang ngủ, đang bị trói thì đau (Phù Dao 3)
##   nhip: địch cũng thở, lúc nó hạ hơi thì đánh đau, lúc phồng thì như chém vào lửa (Đan Hà)
##   hoi_tho: nhịn thở dưới nước, đòn trượt là mất hơi (Giang Trạm 1)

const VONG := preload("res://ui/nhiem_vu/vong_dung.gd")
const PHONG := preload("res://ui/phong_chu/ark_pixel_12.ttf")
const VANG := Color(1.0, 0.82, 0.38)
const KEM := Color(1.0, 0.93, 0.75)
const TEN_DON := {"J": "đòn J", "K": "đòn K", "1": "chiêu phím 1", "2": "chiêu phím 2", "3": "chiêu phím 3", "4": "chiêu phím 4", "5": "chiêu phím 5"}
const NGOAI_VONG := 1.1          # ra khỏi vòng chừng này giây là thua

var may: Node3D
var so: Dictionary
var kieu := ""
var he := 1.0
var gio := 0.0                   # tùy luật: đứng yên bao lâu, còn được đánh đau bao lâu, còn bao nhiêu hơi
var dem := 0                     # số đòn đã trúng, số lần đã né
var da_ne_cu := false
var mau_cu := {}
var don_nay := ""                # đòn đang ra, đòn đã trúng lần trước và trúng mấy lần liền
var tt_cu := 0
var don_cu := ""
var lap := 0
var ma_chieu := 0
var vong: Node3D
var chu: Label3D
var bao := ""                    # đòn đã báo
var trung := false               # đòn đang ra đã trúng ai chưa
var nguoi_ta := {}               # đối thủ của lượt này, để biết trận mới


func _ready() -> void:
	kieu = so.kieu
	chu = Label3D.new()
	chu.font = PHONG
	chu.font_size = 40
	chu.outline_size = 12
	chu.pixel_size = 0.0125
	chu.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	chu.billboard = BaseMaterial3D.BILLBOARD_ENABLED
	chu.no_depth_test = true
	chu.modulate = VANG
	chu.render_priority = 10
	chu.outline_render_priority = 9
	add_child(chu)
	if kieu == "vong":
		vong = VONG.tao(so.cho, so.r)
		add_child(vong)
	if kieu == "hoi_tho":
		gio = 100.0


func _exit_tree() -> void:
	_dat_he(1.0)


func _dat_he(moi: float) -> void:
	if is_equal_approx(moi, he) or not is_instance_valid(may) or not is_instance_valid(may.nguoi):
		return
	may.nguoi.he_sat *= moi / he
	he = moi


func _hien(t: String, mau := VANG) -> void:
	may.nguoi.tran.hien_so(may.nguoi.position + Vector3(0, 0.9, 0), t, mau, 1.2)


func _con() -> Array:
	return may.quai.filter(func(q: Variant) -> bool: return is_instance_valid(q) and q.con_song())


## Vừa né hoàn hảo xong (đúng một nhịp).
func _vua_ne() -> bool:
	var n: CharacterBody3D = may.nguoi
	var co: bool = n.trang_thai == n.LUOT and n.da_ne
	var moi := co and not da_ne_cu
	da_ne_cu = co
	return moi


func _physics_process(delta: float) -> void:
	var n: CharacterBody3D = may.nguoi
	if may.dang_noi() or may.dang_do or may.dang_dem or ChuyenCanh.dang:
		chu.visible = false
		return
	chu.global_position = n.global_position + Vector3(0, 3.5, 0.3)
	chu.visible = false
	var ds: Array = may.quai.filter(func(q: Variant) -> bool: return is_instance_valid(q))
	for q in ds:
		if not nguoi_ta.has(q.get_instance_id()):
			nguoi_ta[q.get_instance_id()] = true
			_doi_thu_moi()
	_xem_don()
	var ne := _vua_ne()
	var tr := _vua_trung(ds)
	if tr > 0:
		trung = true
	match kieu:
		"ne": _ne(delta, ne)
		"dung_yen": _dung_yen(delta, tr)
		"it_don": _it_don(tr, ds)
		"noi_luc": n.noi_luc = minf(n.noi_luc, n.noi_luc_toi_da * float(so.phan))
		"vong": _trong_vong(delta)
		"doi_don": _doi_don(tr)
		"bao_truoc": _bao_truoc(tr)
		"hoc_lom": _hoc_lom(delta, ne)
		"giu_xa": _giu_xa(tr)
		"ru":
			var ngu: bool = is_instance_valid(n.dich) and (n.dich.cham > 0.0 or n.dich.troi > 0.0 or n.dich.pu_giay > 0.0 or n.dich.treo > 0.0)
			_dat_he(2.0 if ngu else 0.5)
		"nhip": _nhip(delta)
		"hoi_tho": _hoi_tho(delta, tr)


## Đang ra đòn gì: J, K hay số của chiêu; mỗi lần ra đòn mới thì `trung` về lại chưa.
func _xem_don() -> void:
	var n: CharacterBody3D = may.nguoi
	var moi := don_nay
	if n.trang_thai in [n.CHEM, n.DAM, n.GONG]:
		moi = "J"
	elif n.trang_thai == n.CHIEU:
		moi = "K"
	elif n.trang_thai == n.KY_NANG and is_instance_valid(n.chieu_nay):
		moi = str(int(n.chieu_nay.so) + 1)
	var ra: bool = n.trang_thai in [n.CHEM, n.DAM, n.CHIEU, n.KY_NANG]
	var ma: int = n.chieu_nay.get_instance_id() if n.trang_thai == n.KY_NANG and is_instance_valid(n.chieu_nay) else n.trang_thai * 10 + n.don
	if ra and (ma != ma_chieu or tt_cu != n.trang_thai):
		if ma_chieu != 0 and not trung and don_nay != "":
			_truot()
		trung = false
		ma_chieu = ma
	elif not ra and ma_chieu != 0 and n.trang_thai == n.THUONG:
		ma_chieu = 0
		cho_truot = 0.45                 # tên, tiêu còn đang bay
	tt_cu = n.trang_thai
	don_nay = moi


var cho_truot := 0.0


func _truot() -> void:
	if kieu == "hoi_tho":
		gio -= 14.0
		_hien("Trượt, mất hơi!", Color(0.7, 0.9, 1.0))


## Nhịp này có mấy con vừa mất máu.
func _vua_trung(ds: Array) -> int:
	var t := 0
	for q in ds:
		var k: int = q.get_instance_id()
		if mau_cu.has(k) and q.mau < mau_cu[k] - 0.01:
			t += 1
		mau_cu[k] = q.mau
	if cho_truot > 0.0:
		cho_truot -= get_physics_process_delta_time()
		if t > 0:
			cho_truot = 0.0
			trung = true
		elif cho_truot <= 0.0 and not trung:
			_truot()
	return t


func _doi_thu_moi() -> void:
	dem = 0
	don_cu = ""
	lap = 0
	if kieu != "hoi_tho":
		gio = 0.0
	if kieu == "bao_truoc":
		var ds: Array = so.get("don", ["J", "K", "1"])
		bao = ds[(nguoi_ta.size() - 1 + int(so.get("tu", 0))) % ds.size()]
		ChuyenCanh.bao("“%s” Phải hạ bằng %s." % [so.get("loi", "Ta kết bằng đòn này nhé!"), TEN_DON[bao]], 5.0)


func _ne(delta: float, ne: bool) -> void:
	gio -= delta
	if ne:
		gio = 3.2
		_hien("Tới lượt mình!")
	_dat_he(float(so.get("len", 2.2)) if gio > 0.0 else float(so.get("xuong", 0.35)))
	if gio > 0.0:
		_thanh(gio / 3.2)


func _thanh(u: float) -> void:
	chu.visible = true
	var k := int(clampf(u, 0.0, 1.0) * 12.0)
	chu.text = "|".repeat(k) + ".".repeat(12 - k)


func _dung_yen(delta: float, tr: int) -> void:
	var n: CharacterBody3D = may.nguoi
	if n.trang_thai == n.THUONG:
		gio = minf(gio + delta, 2.0) if n.van.length() < 0.6 else maxf(gio - delta * 2.0, 0.0)
	if gio >= 2.0 and he < 2.9:
		_hien("Đủ nặng rồi!")
	_dat_he(1.0 + gio)
	if gio > 0.25:
		_thanh(gio / 2.0)
	if tr > 0 and gio > 0.0:
		if gio > 1.2:
			n.tran.rung(0.4)
			n.tran.song_dat(n.position + n.ngam * 1.5, 1.0)
		gio = 0.0


func _it_don(tr: int, ds: Array) -> void:
	dem += 1 if tr > 0 and cho_dem <= 0.0 else 0
	cho_dem = 0.12 if tr > 0 else cho_dem - get_physics_process_delta_time()
	_dat_he(float(so.get("len", 1.8)))
	chu.visible = dem > 0 and not _con().is_empty()
	chu.text = "%d đòn" % dem
	if not ds.is_empty() and _con().is_empty() and dem > 0:
		ChuyenCanh.bao(("%d đòn. Không thừa động tác nào!" if dem <= int(so.tot) else "%d đòn. Vẫn còn thừa vài động tác.") % dem, 3.0)
		dem = 0


var cho_dem := 0.0


func _trong_vong(delta: float) -> void:
	var n: CharacterBody3D = may.nguoi
	if _con().is_empty():
		gio = 0.0
		return
	var d := Vector2(n.position.x - so.cho.x, n.position.z - so.cho.z).length()
	var trong: bool = d < float(so.r) or n.trang_thai == n.KY_NANG
	vong.dung(trong)
	gio = 0.0 if trong else gio + delta
	if gio > NGOAI_VONG:
		gio = 0.0
		ChuyenCanh.bao("Ra khỏi vòng rồi!", 2.0)
		may._do_day(preload("res://ui/nhiem_vu/nhiem_vu.gd").viec())


func _doi_don(tr: int) -> void:
	var quen := don_nay == don_cu and lap >= 3
	_dat_he(0.25 if quen else 1.25)
	if tr <= 0:
		return
	if don_nay == don_cu:
		lap += 1
		if lap == 4:
			_hien("Quen rồi! Đổi đòn đi", Color(1.0, 0.7, 0.6))
	else:
		don_cu = don_nay
		lap = 1


func _bao_truoc(tr: int) -> void:
	for q in _con():
		if don_nay == bao:
			q.remove_meta("chua_nga")
			continue
		q.set_meta("chua_nga", true)
		if tr > 0 and q.mau <= 1.0 and nhac_bao <= 0.0:
			nhac_bao = 2.5
			_hien("Chưa! Đã hứa là %s" % TEN_DON[bao])
	nhac_bao -= get_physics_process_delta_time()
	var con := _con()
	chu.visible = not con.is_empty() and con[0].mau < con[0].so.mau * 0.4
	chu.text = "Kết bằng " + TEN_DON.get(bao, "")
	_dat_he(1.2)


var nhac_bao := 0.0


const HOI := 2.6


func _nhip(delta: float) -> void:
	var truoc := gio
	gio = fmod(gio + delta, HOI)
	var ha: bool = gio > HOI * 0.55
	_dat_he(2.1 if ha else 0.45)
	var con := _con()
	if con.is_empty():
		return
	var q: Node3D = con[0]
	if ha and truoc <= HOI * 0.55:
		may.nguoi.tran.vong_phep(q.position, 3.0, 1.0, Color(1.0, 0.6, 0.25))
	chu.visible = true
	chu.modulate = VANG if ha else Color(1.0, 0.5, 0.4)
	chu.text = "Hạ rồi, chém!" if ha else "Đang phồng..."
	chu.global_position = q.global_position + Vector3(0, q.so.cao + 0.9, 0.3)


func _hoc_lom(delta: float, ne: bool) -> void:
	gio -= delta
	if ne and gio <= 0.0:
		dem += 1
		_hien("Né được %d/3" % dem)
		if dem >= 3:
			dem = 0
			gio = 6.0
			_hien("Học được rồi! Trả lại hắn!")
			may.nguoi.tran.vong_phep(may.nguoi.position, 3.2, 0.8, VANG)
	_dat_he(3.2 if gio > 0.0 else 0.5)
	if gio > 0.0:
		_thanh(gio / 6.0)


func _giu_xa(tr: int) -> void:
	var n: CharacterBody3D = may.nguoi
	var gan := 99.0
	for q in _con():
		gan = minf(gan, Vector2(q.position.x - n.position.x, q.position.z - n.position.z).length())
	var xa: bool = gan > float(so.get("xa", 3.6))
	_dat_he(1.7 if xa else 0.6)
	if tr > 0 and so.get("dem", false) and cho_dem <= 0.0:
		dem += 1
		n.tran.hien_so(n.position + Vector3(0, 1.2, 0), "%d!" % dem, KEM, 1.3)
		cho_dem = 0.12
	cho_dem -= get_physics_process_delta_time()
	if not xa and gan < 98.0 and int(Time.get_ticks_msec() / 400) % 2 == 0:
		chu.visible = true
		chu.text = "Lùi ra xa!"


func _hoi_tho(delta: float, tr: int) -> void:
	if tr > 0:
		gio = minf(gio + 6.0, 100.0)
	gio -= float(so.get("tut", 1.6)) * delta
	chu.visible = true
	chu.modulate = Color(0.7, 0.92, 1.0) if gio > 30.0 else Color(1.0, 0.5, 0.45)
	var k := int(clampf(gio / 100.0, 0.0, 1.0) * 14.0)
	chu.text = "Hơi " + "|".repeat(k) + ".".repeat(14 - k)
	if gio <= 0.0:
		gio = 100.0
		ChuyenCanh.bao("Hết hơi rồi! Ngoi lên lấy hơi rồi xuống lại.", 2.5)
		may._do_day(preload("res://ui/nhiem_vu/nhiem_vu.gd").viec())
