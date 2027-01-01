extends Node3D
## Phần của nhiệm vụ chạy trong bản đồ: đặt người, quái, đồ bày, ánh sáng riêng của bước đang làm. HUD tạo một nút cho mỗi bản đồ.

const NV := preload("res://ui/nhiem_vu/nhiem_vu.gd")
const NGUOI := preload("res://ui/nhiem_vu/nguoi_truyen.gd")
const VAT := preload("res://ui/nhiem_vu/vat_nv.gd")
const HOANG := preload("res://ui/nhiem_vu/hoang_loan.gd")
const DI_THEO := preload("res://ui/nhiem_vu/di_theo.gd")
## Ánh sáng riêng (toi1, toi2: trời tối dần; hoi_tuong: chuyện nhớ lại): màu và độ sáng nắng, màu và độ sáng nền, màu trời xa, màu sương.
const ANH_SANG := {
	"hung": [Color(1.0, 0.80, 0.70), 0.55, Color(0.80, 0.72, 0.84), 0.50, Color(0.42, 0.36, 0.52), Color(0.60, 0.48, 0.60)],
	"sang": [Color(1.0, 0.93, 0.85), 0.80, Color(0.74, 0.76, 0.92), 0.55, Color(0.62, 0.66, 0.82), Color(0.74, 0.76, 0.90)],
	"toi1": [Color(1.0, 0.88, 0.78), 0.58, Color(0.78, 0.77, 0.90), 0.46, Color(0.58, 0.60, 0.74), Color(0.72, 0.72, 0.84)],
	"toi2": [Color(1.0, 0.78, 0.68), 0.38, Color(0.74, 0.69, 0.84), 0.40, Color(0.50, 0.48, 0.63), Color(0.66, 0.60, 0.72)],
	"hoi_tuong": [Color(1.0, 0.95, 0.80), 0.95, Color(0.90, 0.88, 0.96), 0.70, Color(0.86, 0.88, 0.94), Color(0.92, 0.92, 0.96)],
	"hoi_tuong_nui": [Color(1.0, 0.92, 0.74), 0.66, Color(0.86, 0.82, 0.86), 0.46, Color(0.80, 0.80, 0.86), Color(0.86, 0.85, 0.90)],      # đỉnh núi toàn tuyết: sáng như hoi_tuong thì cháy trắng
	"duoi_nuoc": [Color(0.45, 0.75, 1.0), 0.45, Color(0.30, 0.56, 0.80), 0.55, Color(0.05, 0.20, 0.34), Color(0.10, 0.34, 0.50)],
	"dem": [Color(0.62, 0.68, 1.0), 0.16, Color(0.42, 0.46, 0.78), 0.34, Color(0.06, 0.07, 0.15), Color(0.12, 0.13, 0.26)],
}
const NGHI_TRAN := 1.2             # giây nghỉ trước khi đối thủ ra
const DEM := 3.0                   # đếm 3 2 1 rồi mới đánh; trong lúc đếm cả hai đứng yên
const CACH_MEP := 0.7              # đang thi đấu thì không ra sát mép đài hơn chừng này (m)

var nguoi: CharacterBody3D
var hud: Control
var canh := ""
var khoa := ""                     # nhân vật + chỗ trong tuyến lúc đặt đồ lần trước; khác đi thì đặt lại
var quai: Array[Node3D] = []       # quái thả thêm cho bước này
var luat: Node                     # luật đánh riêng của bước này (luat_dau.gd)
var khoi: CanvasLayer              # khói trắng che mắt (khoi_trang.gd)
var kich: Node3D                   # việc viết riêng của bước này (kich_*.gd)
var mui: Control                   # mũi tên chỉ chỗ cần tới (mui_chi.gd)
var hoang: Node3D                  # người trong sân đang hoảng loạn (hoang_loan.gd)
var theo: Node3D                   # người đi theo sau lưng (di_theo.gd)
var mau_vao := 0.0                 # máu lúc vào trận, cho bước có `khong_hoi`
var vua_phuc := false
var nhac := 0.0
var cho_bao: Array[String] = []
var cho_nghe := 0.0                # bước "nghe": đợi bấy nhiêu giây rồi mở lời; âm = đã mở
var cho_tha := 0.0                 # bước có `dau`: còn bao lâu đối thủ ra
var da_nua := false                # đã nói lời chen giữa trận
var san := Rect2()                 # mặt đài của trận đang đấu (canh/mat_cao.gd); rỗng = bước này không đấu trên đài
var san_dg := PackedVector2Array() # đài nhiều cạnh (Đấu Trường tám cạnh) thì san chỉ là khung bao, mép thật ở đây
var he_dau := 1.0                  # bước có `cang_dau`: đao đang nặng gấp mấy
var tren_dai := false              # đã lên đài và bị giữ lại tới khi xong trận cuối
var gioi_han_goc: Array[Vector2] = []
var dem_nguoc := 0.0
var dang_dem := false              # đang đếm 3 2 1, cả hai đứng yên
var nhac_mep := 0.0
var so_dem: Control                # chữ số to giữa màn hình (so_dem.gd)
var dang_do := false               # vừa gục, đang được kéo ra
var trong_loi := false             # đang mở lời tự nói (nghe, nua)
var goc_sang: Array = []           # ánh sáng gốc của bản đồ
var ten_sang := ""
const QUAI := preload("res://chien_dau/quai.gd")
var vang_quai := false
var da_cat_quai: Array[Node] = []
var da_cat: Array[Node] = []       # người có sẵn đang được cất đi
var da_cat_ten: Array[Node] = []   # như trên, nhưng cất đích danh (`cat`, MAT_SAU)


func _ready() -> void:
	name = "NhiemVu"
	NV.nap()
	NV.may = self
	canh = get_tree().current_scene.scene_file_path if get_tree().current_scene else ""
	nguoi.viec = self
	gioi_han_goc = [nguoi.gioi_han_min, nguoi.gioi_han_max]
	so_dem = preload("res://ui/nhiem_vu/so_dem.gd").new()
	hud.add_child(so_dem)
	mui = preload("res://ui/nhiem_vu/mui_chi.gd").new()
	mui.may = self
	mui.nguoi = nguoi
	hud.add_child(mui)
	for i in 3:
		await get_tree().physics_frame          # va chạm của bản đồ đã sẵn sàng
	if is_inside_tree():
		nhac = 1.0


func _exit_tree() -> void:
	if NV.may == self:
		NV.may = null


func _process(delta: float) -> void:
	if vang_quai:
		_cat_quai()
	if nhac <= 0.0:
		return
	if NV.co_tuyen() and NV.buoc() == NV.CHUA_NHAN and NV.nay().get("tu_nhan", false) and NV.nay().giao.canh == canh and not dang_noi() and not (ChuyenCanh.dang and NV.nay().has("dua_toi")):
		NV.nhan()
	if not cho_bao.is_empty() and not dang_noi():
		ChuyenCanh.bao(cho_bao.pop_back())       # nhiều dòng dồn lại (trả việc rồi nhận việc mới): chỉ hiện dòng mới nhất
		cho_bao.clear()
	if trong_loi and not hud.hoi.mo:
		_het_loi()
	var k := "%s %d %d" % [NV.bo(), NV.so_nay(), NV.buoc()] if NV.co_tuyen() else NV.bo()
	if k != khoa and not dang_noi() and not dang_do:
		khoa = k
		_dat_lai()
	for v in get_children():
		if v.has_meta("nv_vat") and String(v.name) in NV._t().da:
			if v.so.get("o_lai", false):
				v.tat()
			else:
				v.queue_free()
	_giu_tren_dai(delta)
	_cang_dau()
	_lo_buoc(delta)


## Những bước tự chạy: mở lời khi tới nơi, thả đối thủ, lời chen giữa trận.
func _lo_buoc(delta: float) -> void:
	var v := NV.viec()
	if v.is_empty() or v.get("canh", "") != canh or dang_noi() or dang_do or ChuyenCanh.dang:
		return
	if v.loai == "nghe" and cho_nghe >= 0.0 and nguoi.trang_thai == nguoi.THUONG:
		cho_nghe -= delta
		if cho_nghe < 0.0:
			if v.has("nhin") and get_viewport().get_camera_3d() and "ngo_chieu" in get_viewport().get_camera_3d():
				var p: Vector3 = v.nhin - nguoi.global_position
				get_viewport().get_camera_3d().ngo_chieu = p
			_tu_noi(v.loi)
	if v.get("dau", false):
		if dang_dem:
			_dem(delta)
		elif cho_tha > 0.0:
			if san.has_area() and not tren_dai:        # chưa lên đài thì trọng tài còn đợi
				return
			cho_tha -= delta
			if cho_tha <= 0.0 and nguoi.trang_thai != nguoi.THUONG:
				cho_tha = 0.01                         # đợi múa xong chiêu
			elif cho_tha <= 0.0:
				_tha_quai(v)
				_bat_dau_dem()
		elif v.has("nua") and not da_nua and not quai.is_empty() and is_instance_valid(quai[0]) and quai[0].con_song() and quai[0].mau < quai[0].so.mau * 0.5 and nguoi.trang_thai == nguoi.THUONG:
			da_nua = true
			_dung_quai(true)
			_tu_noi(v.nua)


# ---------------- trên đài ----------------

## Mặt đài có chỗ đứng `p`: [khung bao, các đỉnh nếu đài không vuông]; khung rỗng = chỗ ấy không phải đài.
## tron: [tâm, bán kính] cho sân nằm ngang mặt đất (Thủy, Mộc), viết trong bước nhiệm vụ là `san`.
static func _mat_dai(p: Vector3, tron := []) -> Array:
	if not tron.is_empty():
		var v := PackedVector2Array()
		for i in 28:
			v.append(Vector2(tron[0].x, tron[0].z) + Vector2.from_angle(TAU * i / 28.0) * float(tron[1]))
		return [Rect2(v[14].x, v[21].y, float(tron[1]) * 2.0, float(tron[1]) * 2.0), v]
	for m in MatCao.tat_ca:
		if m.mat.has_point(Vector2(p.x, p.z)):
			return [m.mat.grow(-CACH_MEP), PackedVector2Array()]
		if m.da_giac.size() > 2 and Geometry2D.is_point_in_polygon(Vector2(p.x, p.z), m.da_giac):
			var trong: Array[PackedVector2Array] = Geometry2D.offset_polygon(m.da_giac, -CACH_MEP)
			if trong.size() == 1:
				var r := Rect2(trong[0][0], Vector2.ZERO)
				for d in trong[0]:
					r = r.expand(d)
				return [r, trong[0]]
	return [Rect2(), PackedVector2Array()]


func _trong_san(p: Vector2) -> bool:
	return san.has_point(p) and (san_dg.is_empty() or Geometry2D.is_point_in_polygon(p, san_dg))


## Đang thi đấu: đã bước lên đài thì không xuống được (đi, lướt hay chiêu nhảy đều thế), tới khi xong trận cuối. Đối thủ cũng vậy.
func _giu_tren_dai(delta: float) -> void:
	var v := NV.viec()
	var md := _mat_dai(v.cho, v.get("san", [])) if v.get("dau", false) and v.canh == canh else [Rect2(), PackedVector2Array()]
	if md[0] != san:
		san = md[0]
		san_dg = md[1]
		if not san.has_area():
			_tha_dai()
		elif not _trong_san(Vector2(nguoi.global_position.x, nguoi.global_position.z)):
			bao("Lên đài đi. Trọng tài đang đợi.")
	if not san.has_area():
		return
	var p := Vector2(nguoi.global_position.x, nguoi.global_position.z)
	if not tren_dai and _trong_san(p):
		tren_dai = true
		nguoi.gioi_han_dai = san_dg
		nguoi.gioi_han_min = san.position
		nguoi.gioi_han_max = san.end
	if not tren_dai:
		return
	for q in quai:
		if is_instance_valid(q):
			q.position.x = clampf(q.position.x, san.position.x, san.end.x)
			q.position.z = clampf(q.position.z, san.position.y, san.end.y)
			if not san_dg.is_empty():
				var k := MatCao.kep(Vector2(q.position.x, q.position.z), san_dg)
				q.position.x = k.x
				q.position.z = k.y
	nhac_mep -= delta
	var d: Vector2 = nguoi._doc_phim()
	if nhac_mep <= 0.0 and nguoi.trang_thai == nguoi.THUONG and ((p.x < san.position.x + 0.05 and d.x < -0.3) or (p.x > san.end.x - 0.05 and d.x > 0.3) or (p.y < san.position.y + 0.05 and d.y < -0.3) or (p.y > san.end.y - 0.05 and d.y > 0.3)
			or (not san_dg.is_empty() and d.length() > 0.3 and not Geometry2D.is_point_in_polygon(p + d.normalized() * 0.08, san_dg))):
		nhac_mep = 4.0
		ChuyenCanh.bao("Đang thi đấu, chưa xuống đài được.")


func _tha_dai() -> void:
	if tren_dai:
		tren_dai = false
		nguoi.gioi_han_min = gioi_han_goc[0]
		nguoi.gioi_han_max = gioi_han_goc[1]
		nguoi.gioi_han_dai = PackedVector2Array()
	_thoi_dem()


## Bước có `cang_dau` (Chu Dã): máu càng thấp thì đòn càng nặng, nhiều nhất gấp đôi.
func _cang_dau() -> void:
	var v := NV.viec()
	var moi := 1.0
	if v.get("cang_dau", false) and v.get("canh", "") == canh and nguoi.mau > 0.0:
		moi = 1.0 + snappedf(1.0 - nguoi.mau / nguoi.mau_toi_da, 0.05)
	if is_equal_approx(moi, he_dau):
		return
	if floorf(moi * 4.0) > floorf(he_dau * 4.0):
		nguoi.tran.hien_so(nguoi.position + Vector3(0, 0.6, 0), "Đao nặng thêm!", Color(1.0, 0.55, 0.2), 1.1)
	nguoi.he_sat *= moi / he_dau
	he_dau = moi


## Đối thủ vừa ra: cả hai đứng yên nhìn nhau, đếm 3 2 1.
func _bat_dau_dem() -> void:
	dem_nguoc = DEM
	dang_dem = true
	nguoi.set_meta("dang_noi", true)
	nguoi.van = Vector3.ZERO
	nguoi.cho_bam = ""
	if not quai.is_empty():
		var d: Vector3 = quai[0].position - nguoi.position
		nguoi._quay(Vector2(signf(d.x), 0))


func _dem(delta: float) -> void:
	dem_nguoc -= delta
	if dem_nguoc < DEM - 0.1 and not quai.is_empty() and is_instance_valid(quai[0]) and quai[0].process_mode != Node.PROCESS_MODE_DISABLED:
		_dung_quai(true)                       # để nó kịp hiện ra, đứng đúng mặt đài rồi mới giữ lại
	if not quai.is_empty() and is_instance_valid(quai[0]) and quai[0].process_mode == Node.PROCESS_MODE_DISABLED:
		var s: Dictionary = quai[0].so         # vẫn thở, không đứng đơ giữa bước chân
		quai[0].hinh.frame = int(s.hang) * int(s.get("cot", 12)) + int(s.dung[int(dem_nguoc * 5.0) % s.dung.size()])
	so_dem.hien(str(ceili(dem_nguoc)) if dem_nguoc > 0.0 else "Bắt đầu!")
	if dem_nguoc <= 0.0:
		_thoi_dem()
		_dung_quai(false)


func _thoi_dem() -> void:
	if dang_dem and nguoi.has_meta("dang_noi"):
		nguoi.remove_meta("dang_noi")
	dang_dem = false


## Tự mở hộp thoại: các trang nói lần lượt, không cần ai đứng cạnh.
func _tu_noi(loi: Array) -> void:
	trong_loi = true
	hud.hoi.mo_thoai(self, {"ten": NV.TUYEN[NV.bo()].TEN, "cd": "@" + NV.bo(), "goc": {"loi": loi, "chon": []}})


func _het_loi() -> void:
	trong_loi = false
	_dung_quai(false)
	var cam := get_viewport().get_camera_3d()
	if cam and "ngo_chieu" in cam:
		cam.ngo_chieu = Vector3.ZERO
	NV.xong_kich("nghe")


func _dung_quai(dung: bool) -> void:
	for q in quai:
		if is_instance_valid(q):
			q.set_deferred("process_mode", Node.PROCESS_MODE_DISABLED if dung else Node.PROCESS_MODE_INHERIT)      # đợi hết nhịp: có khi chính nó vừa đánh gục người


func dang_noi() -> bool:
	return hud.hoi != null and hud.hoi.dang_mo()


## Dòng chữ giữa màn hình, đợi hộp thoại đóng mới hiện.
func bao(chu: String) -> void:
	cho_bao.append(chu)


## Đối thủ vừa gục vì chiêu 1: để câu này đứng lại một lúc rồi mới sang trận sau.
func phuc(chu: String) -> void:
	vua_phuc = true
	ChuyenCanh.bao(chu, 3.2)


## Có người đưa sang bản đồ khác (chỗ chưa có đường đi bộ).
func dua(toi: String, cong: String) -> void:
	ChuyenCanh.di_toi(toi, cong)


# ---------------- gục trong trận của nhiệm vụ ----------------

## Nhân vật vừa hết máu. true = nhiệm vụ lo (kéo ra, hồi lại rồi đánh tiếp), không phải chết.
func do_chet() -> bool:
	var v := NV.viec()
	if dang_do:
		nguoi.mau = 1.0
		return true
	if v.get("canh", "") == canh and is_instance_valid(kich) and kich.has_method("guc"):
		nguoi.mau = 1.0
		nguoi.bat_tu = 99.0
		kich.guc()                       # cảnh ấy tự lo chuyện nằm xuống, đứng dậy
		return true
	if v.is_empty() or v.get("canh", "") != canh or not (v.get("dau", false) or v.has("do") or v.loai == "kich"):
		return false
	nguoi.mau = 1.0
	nguoi.bat_tu = 99.0
	_do_day(v)
	return true


func _do_day(v: Dictionary) -> void:
	dang_do = true
	nguoi.set_meta("dang_noi", true)
	_dung_quai(true)
	if is_instance_valid(kich):
		kich.process_mode = Node.PROCESS_MODE_DISABLED
	await ChuyenCanh._man_toi(1.0)
	nguoi.day = Vector3.ZERO
	nguoi.van = Vector3.ZERO
	nguoi._doi(nguoi.THUONG)
	dat_nguoi_choi(v.get("lui", v.get("cho", nguoi.global_position)))
	hoi_day()
	if v.get("khong_hoi", false):
		nguoi.mau = maxf(mau_vao, nguoi.mau_toi_da * 0.5)      # đánh lại với số máu lúc vào trận, nhưng không ít hơn nửa
	if v.get("dau", false):
		_don_quai()
		NV._t().dem = 0
		cho_tha = NGHI_TRAN
		da_nua = false
	_dung_quai(false)
	if is_instance_valid(kich):
		kich.process_mode = Node.PROCESS_MODE_INHERIT
		if kich.has_method("vap"):
			kich.vap()
	ChuyenCanh.bao("Thua rồi. Đánh lại trận này." if v.get("dau", false) else str(v.get("do", "Đứng dậy nào.")), 3.0)
	await get_tree().create_timer(0.5).timeout
	nguoi.remove_meta("dang_noi")
	nguoi.bat_tu = 1.8
	dang_do = false
	await ChuyenCanh._man_toi(0.0)


func hoi_day() -> void:
	nguoi.mau = nguoi.mau_toi_da
	nguoi.noi_luc = nguoi.noi_luc_toi_da


func dat_nguoi_choi(p: Vector3) -> void:
	nguoi.global_position = Vector3(p.x, MatCao.cao_tai(p.x, p.z), p.z)
	nguoi.reset_physics_interpolation()
	ChuyenCanh._dat_may_quay(nguoi.global_position)


# ---------------- đặt đồ cho bước đang làm ----------------

func _dat_lai() -> void:
	var tuyen: GDScript = NV.TUYEN[NV.bo()] if NV.co_tuyen() else null
	# người
	var ds: Dictionary = tuyen.NGUOI if tuyen else {}
	for c in get_children():
		if c.has_meta("nv_nguoi") and c.is_in_group("nguoi_cho"):
			var n: Dictionary = c.get_meta("nv_nguoi")
			if not ds.has(String(c.name)):
				_bo(c)
			elif not NV.co_mat(n):
				if n.has("bo_di"):
					c.name = "Di" + c.name
					c.di(n.bo_di)
				else:
					_bo(c)
		elif c.has_meta("nv_vat"):
			if c.so.get("o_lai", false) and c.get_meta("ma") == NV.nay().get("ma", ""):
				c.tat()                      # xem đủ rồi thì để đó, bước đang làm mà còn cần thì đặt lại ở dưới
			else:
				_bo(c)
	for ten: String in ds:
		if ds[ten].canh == canh and NV.co_mat(ds[ten]) and get_node_or_null(ten) == null:
			_dat_nguoi(ten, ds[ten])
	_dat_bay(tuyen)
	_dat_sang()
	_khoa_cong(str(NV.rieng("giu")) if tuyen and NV.buoc() >= 0 and NV.rieng("giu") != null and NV.dich()[0] == canh else "")
	_dat_hoang(tuyen != null and NV.rieng("hoang") == canh)
	_cat_ten(tuyen)
	_cat_nguoi(tuyen != null and NV.rieng("vang") == canh)
	vang_quai = tuyen != null and (NV.rieng("vang") == canh or NV.rieng("cat_quai") == canh)
	_cat_quai()
	_dat_theo(NV.rieng("di_theo") if tuyen and NV.buoc() >= 0 else null)
	_dat_khoi(tuyen != null and NV.buoc() >= 0 and NV.rieng("khoi") == canh)
	_don_quai()
	if is_instance_valid(kich):
		_bo(kich)
	kich = null
	if is_instance_valid(luat):
		remove_child(luat)
		luat.queue_free()
	luat = null
	cho_nghe = 0.7
	da_nua = false
	cho_tha = 0.0
	var v := NV.viec()
	if v.is_empty():
		return
	# dấu vết
	for s: Dictionary in v.get("vat", []):
		if s.canh == canh and get_node_or_null(str(s.nut)) == null and (not s.nut in NV._t().da or s.get("o_lai", false)):
			_dat_vat(s, s.nut).hoi = hud.hoi
	if v.get("canh", "") != canh:
		return
	if v.has("luat"):
		luat = load("res://ui/nhiem_vu/luat_dau.gd").new()
		luat.name = "Luat"
		luat.may = self
		luat.so = v.luat
		add_child(luat)
	if v.loai == "ha":
		if v.get("dau", false):
			if not v.get("khong_hoi", false):
				hoi_day()
			mau_vao = nguoi.mau
			NV._t().dem = 0
			cho_tha = 3.4 if vua_phuc else NGHI_TRAN
			vua_phuc = false
		else:
			_tha_quai(v)
	elif v.loai == "kich":
		kich = load(v.kich).new()      # nạp lúc cần: tệp ấy dùng ChuyenCanh, nạp sẵn thì bài thử chạy bằng -s không biên dịch được
		kich.name = "Kich"
		kich.may = self
		kich.so = v
		add_child(kich)


## Quái thêm: vào lại bản đồ giữa chừng thì chỉ thả số còn thiếu.
func _tha_quai(v: Dictionary) -> void:
	var them: Array = v.get("tha", [])
	for i in mini(int(v.so) - int(NV._t().dem), them.size()):
		var cho: Vector3 = them[i][1]
		if v.get("dau", false) and v.has("lui") and nguoi.position.distance_to(cho) < nguoi.position.distance_to(v.lui):
			cho = v.lui                      # đứng sẵn ở góc của đối thủ rồi thì đối thủ ra góc bên kia
		var q: Node3D = nguoi.tran._tha(them[i][0], cho, true)
		quai.append(q)
		if v.get("dau", false):
			q._doi(q.DUOI)                   # đối thủ trên đài vào đánh ngay, không đợi thấy người
	if v.has("nhac"):
		ChuyenCanh.bao(v.nhac, 4.5)


func _don_quai() -> void:
	for q in quai:
		if is_instance_valid(q) and q.con_song():
			q.queue_free()
	quai.clear()


func _bo(n: Node) -> void:
	n.name = "Cu" + n.name           # nhường tên cho người mới đặt trong cùng khung hình
	if n.is_in_group("nguoi_cho"):
		n.remove_from_group("nguoi_cho")
	n.queue_free()


func _dat_vat(s: Dictionary, ten: String) -> Node3D:
	var x := VAT.new()
	x.name = ten
	x.so = s
	x.set_meta("ma", NV.nay().get("ma", ""))
	add_child(x)
	x.global_position = s.cho + Vector3(0, MatCao.cao_tai(s.cho.x, s.cho.z) if is_zero_approx(s.cho.y) else 0.0, 0)
	return x


## Đồ bày trong lúc làm nhiệm vụ, chỉ để nhìn.
func _dat_bay(tuyen: GDScript) -> void:
	var ds: Array = tuyen.get_script_constant_map().get("BAY", []) if tuyen else []
	for i in ds.size():
		var ten := "Bay%d" % i
		var co: bool = ds[i].canh == canh and NV.co_mat(ds[i])
		var cu := get_node_or_null(ten)
		if co and cu == null:
			_dat_vat(ds[i], ten)
		elif not co and cu != null:
			_bo(cu)
	if tuyen == null:
		for c in get_children():
			if String(c.name).begins_with("Bay"):
				_bo(c)


## Việc đang gấp: mọi cổng của bản đồ này tạm đóng, bước vào chỉ hiện dòng chữ. "" = mở lại.
func _khoa_cong(chu: String) -> void:
	var c := get_tree().current_scene.get_node_or_null("Cong")
	if c:
		for g in c.get_children():
			if "chan" in g:
				g.chan = chu


func _dat_hoang(co: bool) -> void:
	if not co and is_instance_valid(hoang):
		remove_child(hoang)              # ra khỏi cây ngay để trả người về chỗ trước khi _cat_nguoi xét
		hoang.queue_free()
		hoang = null
	elif co and not is_instance_valid(hoang):
		hoang = HOANG.new()
		hoang.name = "HoangLoan"
		hoang.may = self
		add_child(hoang)
	if is_instance_valid(hoang):
		hoang.co_hai = NV.viec().loai != "ha" and not NV.viec().get("chua_hai", false)


func _dat_theo(ds: Variant) -> void:
	if is_instance_valid(theo) and (ds == null or ds != theo.ds):
		_bo(theo)
		theo = null
	if ds != null and not is_instance_valid(theo):
		theo = DI_THEO.new()
		theo.name = "DiTheo"
		theo.may = self
		theo.ds = ds
		add_child(theo)


func _dat_khoi(co: bool) -> void:
	if co and not is_instance_valid(khoi):
		khoi = preload("res://ui/nhiem_vu/khoi_trang.gd").new()
		khoi.may = self
		add_child(khoi)
	elif is_instance_valid(khoi):
		khoi.tat = not co


## Cất đích danh vài người: mục `cat` của nhiệm vụ hay bước, và MAT_SAU của tuyến ([[mã, bản đồ, [tên]]]: xong nhiệm vụ ấy thì những người này không còn ở đó nữa).
func _cat_ten(tuyen: GDScript) -> void:
	var ten: Array = []
	if tuyen:
		if NV.rieng("cat") and NV.rieng("cat")[0] == canh:
			ten.append_array(NV.rieng("cat")[1])
		for m: Array in tuyen.get_script_constant_map().get("MAT_SAU", []):
			if m[1] == canh and NV.so_nay() > NV._so_cua(m[0]):
				ten.append_array(m[2])
	for n in da_cat_ten.duplicate():
		if not is_instance_valid(n) or not String(n.name) in ten:
			da_cat_ten.erase(n)
			if is_instance_valid(n):
				n.add_to_group("nguoi_cho")
				n.visible = true
				n.process_mode = Node.PROCESS_MODE_INHERIT
	for t: String in ten:
		var n := get_tree().current_scene.get_node_or_null(t)
		if n and not n in da_cat_ten:
			da_cat_ten.append(n)
			da_cat.erase(n)
			n.remove_from_group("nguoi_cho")
			n.visible = false
			n.process_mode = Node.PROCESS_MODE_DISABLED


## Cất bầy quái có sẵn của bản đồ: lúc `vang` (chuyện nhớ lại, tập chiêu một mình) hoặc `cat_quai`. Con nào mọc lại giữa chừng cũng cất luôn (_process).
func _cat_quai() -> void:
	if vang_quai:
		for q in get_tree().get_nodes_in_group("quai"):
			if q.get_script() == QUAI and not q.has_meta("mot_lan"):      # đối thủ trong nhiệm vụ dùng mã riêng hoặc có dấu mot_lan: để yên
				da_cat_quai.append(q)
				q.remove_from_group("quai")
				q.visible = false
				q.process_mode = Node.PROCESS_MODE_DISABLED
	elif not da_cat_quai.is_empty():
		for q in da_cat_quai:
			if is_instance_valid(q):
				q.add_to_group("quai")
				q.visible = true
				q.process_mode = Node.PROCESS_MODE_INHERIT
		da_cat_quai.clear()


## Cất người có sẵn trong bản đồ (đêm khuya vắng sân), hoặc đưa ra lại. `tru`: tên người vẫn ở lại.
func _cat_nguoi(cat: bool) -> void:
	if cat and da_cat.is_empty():
		for n in get_tree().get_nodes_in_group("nguoi_cho"):
			if not is_ancestor_of(n) and not n.has_method("bam_e") and not String(n.name) in (NV.rieng("tru") if NV.rieng("tru") else []):
				da_cat.append(n)
				n.remove_from_group("nguoi_cho")
				n.visible = false
				n.process_mode = Node.PROCESS_MODE_DISABLED
	elif not cat and not da_cat.is_empty():
		for n in da_cat:
			if is_instance_valid(n):
				n.add_to_group("nguoi_cho")
				n.visible = true
				n.process_mode = Node.PROCESS_MODE_INHERIT
		da_cat.clear()


func _dat_sang() -> void:
	var s: Variant = NV.rieng("sang") if NV.co_tuyen() else null
	var ten: String = s[1] if s != null and s[0] == canh else ""
	if ten == ten_sang:
		return
	var c := get_tree().current_scene
	var nang := c.get_node_or_null("MatTroi") as DirectionalLight3D
	var troi := c.get_node_or_null("MoiTruong") as WorldEnvironment
	if nang == null or troi == null:
		return
	if goc_sang.is_empty():
		troi.environment = troi.environment.duplicate()      # chỉnh bản riêng, bản gốc dùng chung với lần nạp sau
		nguoi.tran.moi_truong = troi.environment
		var g := troi.environment
		goc_sang = [nang.light_color, nang.light_energy, g.ambient_light_color, g.ambient_light_energy, g.background_color, g.fog_light_color]
	var lau := 0.01 if ten_sang == "" and khoa_dau() else 3.0      # vừa vào bản đồ thì sáng tối sẵn, đang chơi thì đổi từ từ
	ten_sang = ten
	var m: Array = ANH_SANG[ten] if ten != "" else goc_sang
	var e := troi.environment
	var tw := create_tween().set_parallel()
	tw.tween_property(nang, "light_color", m[0], lau)
	tw.tween_property(nang, "light_energy", m[1], lau)
	tw.tween_property(e, "ambient_light_color", m[2], lau)
	tw.tween_property(e, "ambient_light_energy", m[3], lau)
	tw.tween_property(e, "background_color", m[4], lau)
	tw.tween_property(e, "fog_light_color", m[5], lau)


func khoa_dau() -> bool:
	return ChuyenCanh.dang or Engine.get_process_frames() - vao_luc < 40


var vao_luc := Engine.get_process_frames()


func _dat_nguoi(ten: String, n: Dictionary) -> void:
	var x := tao_nguoi(n.anh, n.huong)
	x.name = ten
	x.set_meta("nv_nguoi", n)
	add_child(x)
	x.global_position = n.cho + Vector3(0, MatCao.cao_tai(n.cho.x, n.cho.z) if is_zero_approx(n.cho.y) else 0.0, 0)


## Một người từ hình trong chợ, hoặc "@<bộ hình>" = hình nhân vật chơi được.
static func tao_nguoi(a: String, huong := "xuong") -> Node3D:
	var goc := "res://nhan_vat/%s_di_chuyen" % a.substr(1) if a.begins_with("@") else "res://canh/nguoi/" + a
	var x := NGUOI.new()
	x.nv_choi = a.begins_with("@")
	x.anh = load(goc + ".png")
	x.khoi = load(goc + "_khoi.png")
	x.huong_dung = huong
	x.rieng = 0.3
	return x


## Chỗ đứng của người hoặc vật tên `nut` trong bản đồ này; null = không thấy.
func cho_cua(nut: String) -> Variant:
	var n := get_node_or_null(nut)
	if n == null and get_tree().current_scene:
		n = get_tree().current_scene.get_node_or_null(nut)
	return n.global_position if n is Node3D else null


## " (tây bắc)" khi chỗ ấy còn xa, "" khi đã gần. Bắc là phía trên màn hình.
func phia(p: Vector3) -> String:
	var d := p - nguoi.global_position
	if Vector2(d.x, d.z).length() < 9.0:
		return ""
	var doc := "" if absf(d.z) <= absf(d.x) * 0.4 else "bắc" if d.z < 0.0 else "nam"
	var ngang := "" if absf(d.x) <= absf(d.z) * 0.4 else "đông" if d.x > 0.0 else "tây"
	return " (%s)" % (ngang + " " + doc).strip_edges()
