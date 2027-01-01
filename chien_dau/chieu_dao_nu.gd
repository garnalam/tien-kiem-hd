extends "res://chien_dau/chieu_dao_chung.gd"
## Một lần ra chiêu 1-5 của Hỏa đao nữ (Đan Hà). Hình hiệu ứng phát lại y như ảnh động đã duyệt (tools/gif_chieu_dao_nu.py, tools/ghep_dao_nu.py).
## 1 Hoa Sắt: mũi đao cày rãnh sắt nung, hất lên nở thành hoa, bổ, hất ngược, quét hai vòng, hất lần cuối cả cây hoa sắt nở. 2 Cờ Lửa: lửa trên đao bung thành lá cờ,
## quật hai lần rồi cắm xuống; cờ đứng lại khoảng 5 giây, trong vòng cờ địch cháy và chậm chân, cô đánh mạnh hơn. 3 Niết Bàn: khoác áo lông phượng 8 giây, đi đánh bình thường;
## gục lúc còn áo thì hóa tro rồi tái sinh, sóng lửa hất cả bầy. 4 Ráng Đỏ: bốn lưỡi đao mây bay xa. 5 Lạc Nhật: vũng hoàng hôn trải dưới chân, một nhát lướt qua, im lặng, rồi vết chém bùng lửa.

const TB := preload("res://trang_bi/trang_bi.gd")
const KHUNG := preload("res://chien_dau/hoa_dai_dao_nu_kn.gd").CHIEU
const HU := [preload("res://chien_dau/dao_nu_hu1.gd"), preload("res://chien_dau/dao_nu_hu2.gd"), preload("res://chien_dau/dao_nu_hu3.gd"),
	preload("res://chien_dau/dao_nu_hu4.gd"), preload("res://chien_dau/dao_nu_hu5.gd")]
const HU_CO := preload("res://chien_dau/dao_nu_hu2v.gd")        # lá cờ đứng, một vòng lặp
const HU_TAN := preload("res://chien_dau/dao_nu_hu2t.gd")       # cờ tàn
const HU_SINH := preload("res://chien_dau/dao_nu_hu3h.gd")      # gục, hóa tro, tái sinh
const HU_J := preload("res://chien_dau/dao_nu_huj.gd")          # lưỡi lửa của đòn J lúc có cờ, có áo
const CO_AO := preload("res://chien_dau/dao_nu_ao.gd").CO
const CHAM := [{"trai": 98, "xuong": 98, "len": 98}, {"trai": 51, "xuong": 51, "len": 51}, {"trai": 11, "xuong": 11, "len": 11},
	{"trai": 59, "xuong": 59, "len": 59}, {"trai": 15, "xuong": 15, "len": 15}]
const NGHI := [0.45, 0.5, 0.3, 0.35, 1.2]
const LUA := Color(1.0, 0.6, 0.28)
const TAM_HU := {"kn_dnu_quat": Vector2(3, 1), "kn_dnu_hoa": Vector2(5, 2), "kn_dnu_tia": Vector2(3, 2), "kn_dnu_no": Vector2(4, 1), "kn_dnu_xe": Vector2(5, 2),
	"kn_dn_no": Vector2(8, 1), "kn_dn_chay": Vector2(3, 1)}
const TAM := ["kn_dnu1_0", "kn_dnu1_1", "kn_dnu2_0", "kn_dnu2v_0", "kn_dnu2t_0", "kn_dnu3_0", "kn_dnu3h_0", "kn_dnu4_0", "kn_dnu5_0", "kn_dnuj_0", "kn_dnu_ao", "kn_dnu_hao",
	"kn_dnu_quat", "kn_dnu_hoa", "kn_dnu_tia", "kn_dnu_no", "kn_dnu_xe", "kn_dn_no", "kn_dn_chay"]

# xem chieu_dao_chung.gd: giữa bầy, co giãn, chỗ xa nhất, nhắm tới lúc nào
const GIUA := [4.4, 2.8, 1.0, 5.0, 3.4]
const CO := [Vector2(0.22, 1.3), Vector2(0.2, 1.6), Vector2(1.0, 1.0), Vector2(1.0, 1.0), Vector2(0.6, 1.12)]
const XA_NHAT := [5.3, 1.9, 1.0, 1.1, 8.2]
const NHAM_TOI := [0.45, 0.42, 0.0, 0.35, 0.15]
const G0 := {"trai": 0.0, "xuong": PI / 2.0, "len": -PI / 2.0}      # góc đầu vòng quét

const BK_CO := 3.7          # chiêu 2: bán kính vòng cờ (m), chỗ cắm
const CAM_O := 1.9
const GIAY_AO := 8.0        # chiêu 3: áo giữ bao lâu, tái sinh được mấy phần máu
const PHAN_MAU := 0.4
const TOC_MAY := 15.5       # chiêu 4: lưỡi mây bay (m mỗi giây), bay xa tới đâu, nửa bề rộng
const XA_MAY := [8.6, 8.6, 8.6, 9.2]
const RONG_MAY := [1.1, 1.1, 1.7, 2.4]

var giu_sat := 1.0          # đang nhân sát thương của cô lên bao nhiêu
var dinh := {}              # hình gắn thẳng vào người cô (áo, tóc, hào quang)
var nhat_j: Array = []      # lưỡi lửa của đòn J đang hiện
var khung_j := -1
var tick := 0.0
var cho_co := Vector3.ZERO
var het_co := 0.0

var pha := 0                # chiêu 3: 0 dệt áo, 1 đang khoác, 2 gục rồi tái sinh, 3 hình còn lại chạy nốt, 4 áo cháy tan
var t_ao := 0.0

var giu5: Array = []        # chiêu 5: [quái, chỗ đứng, nhịp thở] đứng sững chờ vết chém
var den_ds := {}            # quái đang thành bóng đen


func _init() -> void:
	bang = KHUNG
	ds_hu = HU
	ten_tam = "kn_dnu"
	trong_mo = true
	theo_sat = true
	cham = CHAM
	nghi = NGHI
	dai_tong = [3.0, 3.0, 3.0, 3.0, 3.0]
	mau_sang = LUA
	giua_bay = GIUA
	co_duong = CO
	xa_nhat = XA_NHAT
	nham_toi = NHAM_TOI
	tam_hu = TAM_HU


func _vao(cach: float) -> void:
	super._vao(cach)
	hy = 1.0 if mat == "trai" else signf(huong.z)
	if so == 1:
		var m: Array = hu.MOC[mat]
		het_co = m[9] + 2.0 * m[10]
		dai_tong[1] = het_co + 0.5 - tc
		lua_lau = 1.2
	if so == 2:
		tha_som = 1.0
	if so == 4:
		toc_max = 150.0
	if so != 2:
		_nham(1.0)
	ke = 0.0


# ---------------------------------------------------------------- mỗi nhịp

func _physics_process(delta: float) -> void:
	if so == 2:
		_niet_ban(delta)
	else:
		super._physics_process(delta)


func _chay(delta: float) -> void:
	var m: Array = hu.MOC[mat]
	if t < NHAM_TOI[so]:
		_nham(1.0 - exp(-10.0 * delta))
	super._chay(delta)
	match so:
		0: _hoa_sat(m)
		1: _co_lua(m, delta)
		3: _rang_do(m)
		4: _lac_nhat(m)
	_giu_quai()
	_ve_lua()
	_ve_no()
	t_cu = t
	if _trong_chieu():
		_nhin(nhin_truoc() * [0.7, 0.4, 0.0, 1.8, 1.0][so] if t < tong - 0.5 else Vector3.ZERO)
	elif _mot_lan("thoi_nhin"):
		_nhin(Vector3.ZERO)


## Hiệu ứng trúng đòn: bông hoa sắt nhỏ và tia sắt bắn theo hướng chém.
func _hoa(q: Node3D, h: Vector3, z := 0.64) -> void:
	var m := _man(h)
	_no("kn_dnu_tia", 0, 6, 33.0, _than(q), z, m.normalized() if m.length() > 0.01 else Vector2.RIGHT)
	_no("kn_dnu_hoa", 0, 9, 25.0, _than(q) + Vector3(0, 0, 0.1), 0.7)


func _quat_lua(q: Node3D, h: Vector3, z: float) -> void:
	var m := _man(h)
	_no("kn_dnu_quat", 0, 3, 20.0, _than(q) + Vector3(0, 0, 0.1), z, m.normalized() if m.length() > 0.01 else Vector2.RIGHT)


## Ra xa khỏi p trên mặt đất.
func _ra(q: Node3D, p: Vector3) -> Vector3:
	var w := q.position - p
	w.y = 0.0
	return w.normalized() if w.length() > 0.1 else nhin_truoc()


# ---------------------------------------------------------------- 1. Hoa Sắt

func _hoa_sat(m: Array) -> void:
	var p := _cho_nguoi() if _trong_chieu() else goc2
	var h := nhin_truoc()
	if t >= m[5] and _mot_lan("no1"):      # vòm hoa nở: ai đứng dưới thì co rúm
		_den(p + Vector3(0, 2.4, 0.3), 4.0, 7.0, 0.6)
		for q: Node3D in _quai():
			if _cach(q, p + h * 1.8) < 3.0:
				_chem(q, 0.25, Vector3.ZERO, 0.34)
	for i in 2:      # bổ xuống dằn rạp, hất ngược bật ngửa
		if t < m[i] or not _mot_lan("nhat%d" % i):
			continue
		var co_trung := false
		for q: Node3D in _quai():
			var w := q.position - p
			w.y = 0.0
			var doc := w.dot(h)
			var ng := w - h * doc
			if doc < -0.6 or doc > 3.4 or ng.length() > 2.4:
				continue
			var e := _chem(q, 0.5, h * [0.45, 0.55][i] + ng.normalized() * 0.12, 0.1)
			if e.is_empty():
				continue
			co_trung = true
			if i == 0:
				e.quy = 0.34
			else:
				e.nhac = 0.75
				e.nghieng = 34.0 * (1.0 if h.x * (1.0 if mat == "trai" else 0.0) + (q.position.x - p.x) * 0.01 >= 0.0 else -1.0)
			_hoa(q, h + Vector3(0, [-0.25, 0.9][i], 0))
		if co_trung:
			_dung_hinh(0.05)
			tran.rung(0.3)
	if t >= m[2] and t_cu < m[4]:      # quét hai vòng: văng trượt theo chiều đao
		var xg := func(g_: float) -> float: return clampf((g_ - m[2]) / (m[3] - m[2]), 0.0, 1.0) + clampf((g_ - m[3]) / (m[4] - m[3]), 0.0, 1.0)
		var a0: float = G0[mat] + TAU * xg.call(maxf(t_cu, m[2]))
		var a1: float = G0[mat] + TAU * xg.call(t)
		var co_trung := false
		for q: Node3D in _quai():
			var gq := _goc_quai(q, p)
			if _cach(q, p) > 3.6 or not _qua(a0, a1, gq) or t - float(da.get(q, -9.0)) < 0.2:
				continue
			var tiep := _tiep(gq)
			if _chem(q, 0.3, tiep * 0.45 + _ra(q, p) * 0.28, 0.1, 0.3).is_empty():
				continue
			da[q] = t
			co_trung = true
			_hoa(q, tiep, 0.54)
			tran.rung(0.14)
		if co_trung:
			_dung_hinh(0.03)
	if t >= m[6] and _mot_lan("no2"):      # cả cây hoa sắt nở: khuỵu từng con
		var c := p + h * 1.6
		_den(c + Vector3(0, 3.0, 0.4), 6.0, 10.0, 0.9)
		for q: Node3D in _quai():
			var xa_ := _cach(q, c)
			if xa_ > 4.2:
				continue
			var e := _chem(q, 1.0, _ra(q, p) * 0.2, 0.14, 0.0, true)
			if not e.is_empty():
				_hoa(q, Vector3.UP)
				_guc(e, t + 0.12 + 0.07 * xa_, 0.0, 1.0)
		_dung_hinh(0.07)
	if t >= m[6] + 0.55 and _mot_lan("mua"):      # mưa sắt rơi trúng thêm một lần
		for q: Node3D in _quai():
			if _cach(q, p + h * 1.6) < 3.6:
				_danh(q, 0.2)
	if t > m[6] + 0.7:
		_thu_het()


# ---------------------------------------------------------------- 2. Cờ Lửa

func _co_lua(m: Array, delta: float) -> void:
	var p := _cho_nguoi() if _trong_chieu() else goc2
	for i in 2:      # hai lần quật: lá cờ lôi đi, rồi quật ngược hất nằm sang bên kia
		var tu: float = m[2 + i * 2]
		var den_: float = m[3 + i * 2]
		if t < tu or t_cu >= den_:
			continue
		var goc_co := func(g_: float) -> float: return G0[mat] + deg_to_rad(lerpf([-124.0, 45.0][i], [45.0, -360.0][i], clampf((g_ - tu) / (den_ - tu), 0.0, 1.0)))
		var a0: float = goc_co.call(maxf(t_cu, tu))
		var a1: float = goc_co.call(t)
		var co_trung := false
		for q: Node3D in _quai():
			var gq := _goc_quai(q, p)
			if _cach(q, p) > 4.4 or not (_qua(a0, a1, gq) if i == 0 else _qua(a1, a0, gq)) or da.has([i, q]):
				continue
			da[[i, q]] = true
			var tiep := _tiep(gq) * (1.0 if i == 0 else -1.0)
			var e := _chem(q, [0.45, 0.6][i], tiep * [0.95, 1.0][i] + _ra(q, p) * [0.2, 0.4][i], 0.16, 0.0, i == 1)
			if e.is_empty():
				continue
			co_trung = true
			e.nghieng = 34.0 * (signf(tiep.x) if absf(tiep.x) > 0.2 else 0.5)
			if i == 1:
				_guc(e, t + 0.1, 0.35, 0.5)
			_quat_lua(q, tiep, 0.62)
			tran.rung(0.15)
		if co_trung:
			_dung_hinh(0.03)
	if t >= m[7] and _mot_lan("cam"):      # cắm cờ: cột lửa dựng lên, đẩy mọi kẻ địch trượt ra khỏi vòng
		cho_co = _cho_nguoi() if _trong_chieu() else _o(_toi_ra(CAM_O).x, _toi_ra(CAM_O).y)
		_den(cho_co + Vector3(0, 1.6, 0.4), 6.0, 9.0, 0.6)
		for q: Node3D in _quai():
			var xa_ := _cach(q, cho_co)
			if xa_ > BK_CO + 0.4:
				continue
			var e := _chem(q, 0.9, _ra(q, cho_co) * (BK_CO + 0.6 - xa_), 0.4)
			if not e.is_empty():
				e.lua = t
				e.guc = -1.0
				_quat_lua(q, _ra(q, cho_co), 0.7)
		_dung_hinh(0.06)
	if t > m[7] + 0.6 and _mot_lan("tha"):
		for e: Dictionary in bay:
			if not e.xong:
				_tha(e)
	# cờ còn đứng: địch trong vòng cháy và chậm chân, cô trong vòng đánh mạnh hơn
	var con: bool = t >= m[7] and t < het_co + 0.3
	var trong_vong: bool = con and is_instance_valid(nguoi) and nguoi.mau > 0.0 and _cach(nguoi, cho_co) < BK_CO
	_tiep_suc(1.25 if trong_vong else 1.0)
	_hao_quang(trong_vong)
	_nhat_j(trong_vong)
	if con and t > m[7] + 0.5:
		tick -= delta
		var dot := tick <= 0.0
		if dot:
			tick = 0.5
		for q: Node3D in _quai():
			if _cach(q, cho_co) > BK_CO:
				continue
			q.lam_cham(0.2, Color(1.0, 0.45, 0.15))
			if dot and _danh(q, 0.14):
				_no("kn_dn_chay", 0, 2, 5.0, q.position + Vector3(0.05, 0.65, 0.1), 0.55, Vector2.RIGHT, randf() < 0.5, 0.25, 0.15)


## Cô đang được tiếp sức: nhân sát thương mọi đòn thường lên bấy nhiêu (thôi thì trả lại đúng như cũ).
func _tiep_suc(nhan: float) -> void:
	if is_equal_approx(nhan, giu_sat) or not is_instance_valid(nguoi):
		return
	nguoi.he_sat *= nhan / giu_sat
	giu_sat = nhan


## Một hình gắn thẳng vào người cô (tự đi theo, không rung).
func _gan_hinh(ten: String, anh: String, cot: int, hang: int, phat := 1.0) -> Sprite3D:
	if not dinh.has(ten):
		var s := DUNG_HINH.tao(anh, cot, hang, false)
		s.material_override.set_shader_parameter("phat", phat)
		nguoi.add_child(s)
		dinh[ten] = s
	return dinh[ten]


func _hao_quang(hien: bool) -> void:
	if not hien and not dinh.has("hao"):
		return
	var s := _gan_hinh("hao", "kn_dnu_hao", 5, 2)
	s.visible = hien
	s.frame = int(t * 13.0) % 10
	s.scale = Vector3(0.88, 1.05, 1.0) * 0.72
	s.position = Vector3(0, 2.05 + maxf(nguoi.hinh_danh.position.y - nguoi.cao_kn, 0.0) * float(_trong_chieu()), -0.05)


## Đòn J lúc được tiếp sức: thêm lưỡi lửa to ở nhát một (hất lên) và nhát hai (bổ xuống).
func _nhat_j(duoc: bool) -> void:
	if duoc and nguoi.trang_thai == nguoi.CHEM and nguoi.don < 2 and nguoi.la_tha == 0:
		var moi: int = nguoi.don * 100 + int(nguoi.khung >= nguoi._don_nay().trung - 1)
		if moi % 100 == 1 and moi != khung_j:
			nhat_j.append({"t": t, "don": nguoi.don, "mat": nguoi.huong, "ben": 1.0 if nguoi.huong != "trai" or nguoi.hinh.flip_h else -1.0})
		khung_j = moi
	else:
		khung_j = -1
	nhat_j = nhat_j.filter(func(e: Dictionary) -> bool: return t - e.t < 11 * NHIP)
	var n := 0
	var giu := [goc, mat, ben, hy]
	var theo_cu := theo
	theo = []
	for e: Dictionary in nhat_j:
		goc = _cho_nguoi()
		mat = e.mat
		ben = e.ben
		var tx := load("res://chien_dau/kn_dnuj_0.png")
		var lop_cu := lop
		lop = lop_j
		n = _dat_hinh(PackedInt32Array(HU_J.BUOC[mat]), PackedInt32Array(HU_J.VE[mat]), PackedInt32Array(HU_J.ANH), tx, e.don * 11 + int((t - e.t) / NHIP), n, Vector2.ZERO)
		lop_j = lop
		lop = lop_cu
	theo = theo_cu
	goc = giu[0]
	mat = giu[1]
	ben = giu[2]
	hy = giu[3]
	for i in range(n, lop_j.size()):
		lop_j[i].visible = false

var lop_j: Array = []


## Hết bảng chính thì tới lá cờ đứng lặp hai vòng, rồi cờ tàn. Niết Bàn: hết thì tắt.
func _ve_nhip(k: int) -> void:
	if so != 1 or k >= 0:
		super._ve_nhip(k)
		return
	theo.clear()
	var m: Array = hu.MOC[mat]
	var u: float = t - m[9]
	var n := 0
	if u >= 0.0 and t < het_co:
		n = _dat_hinh(PackedInt32Array(HU_CO.BUOC[mat]), PackedInt32Array(HU_CO.VE[mat]), PackedInt32Array(HU_CO.ANH), load("res://chien_dau/kn_dnu2v_0.png"),
			mini(int(fmod(u, m[10]) / NHIP), HU_CO.BUOC[mat].size() - 2), 0, Vector2.ZERO)
	elif t >= het_co and int((t - het_co) / NHIP) < HU_TAN.BUOC[mat].size() - 1:
		n = _dat_hinh(PackedInt32Array(HU_TAN.BUOC[mat]), PackedInt32Array(HU_TAN.VE[mat]), PackedInt32Array(HU_TAN.ANH), load("res://chien_dau/kn_dnu2t_0.png"), int((t - het_co) / NHIP), 0, Vector2.ZERO)
	for i in range(n, lop.size()):
		lop[i].visible = false


# ---------------------------------------------------------------- 3. Niết Bàn

func _niet_ban(delta: float) -> void:
	if not is_instance_valid(nguoi):
		queue_free()
		return
	var dang_ := _trong_chieu()
	if dang_ and nguoi.dung > 0.0 and pha != 1:
		return
	var m: Array = hu.MOC[mat]
	t += delta
	match pha:
		0:      # dệt áo
			if not dang_ and t < m[0]:
				queue_free()
				return
			while khung < 17 and t >= moc[khung + 1]:
				khung += 1
			super._chay(delta)
			if t >= m[0] and _mot_lan("khoac"):
				t_ao = t
				nguoi.ho_menh = self
				_den(_cho_nguoi() + Vector3(0, 1.0, 0.4), 4.0, 6.0, 0.5)
			xong = t >= moc[18]
			roi = t >= m[0] + 0.25
			if xong or not dang_:
				pha = 1
		1:      # khoác áo, đi lại đánh đấm bình thường
			_ve_nhip(-1)
			if nguoi.bo_hinh != "hoa_dai_dao_nu" or nguoi.trang_thai == nguoi.CHET:
				queue_free()
				return
			_tiep_suc(1.2)
			_nhat_j(not dang_)
			if t >= t_ao + GIAY_AO:
				pha = 4
				t_ao = t
				nguoi.ho_menh = null
				_tiep_suc(1.0)
		2: _tai_sinh(delta, dang_)
		3:
			super._chay(delta)
			if t > so_nhip * NHIP and bay.all(func(e: Dictionary) -> bool: return e.xong) and no_ds.is_empty():
				queue_free()
				return
		4:
			_nhat_j(false)
			if t >= t_ao + 0.45:
				queue_free()
				return
	_giu_quai()
	_ve_no()


## Nhân vật gọi khi một đòn làm cạn máu. Trả về true: đã đỡ mạng, cô hóa tro rồi tái sinh.
func do_chet() -> bool:
	if pha > 1 or not da.has("khoac"):
		return false
	pha = 2
	nguoi.ho_menh = null
	nguoi.mau = 1.0
	_tiep_suc(1.0)
	_nhat_j(false)
	mat = nguoi.huong
	ben = 1.0 if mat != "trai" or nguoi.hinh.flip_h else -1.0
	huong = nguoi.nhin()
	hy = 1.0 if mat == "trai" else signf(huong.z)
	lech = bang[2].lech[mat]
	goc = _cho_nguoi()
	goc2 = goc
	hu = HU_SINH
	tam = [load("res://chien_dau/kn_dnu3h_0.png")]
	p_buoc = PackedInt32Array(hu.BUOC[mat])
	p_ve = PackedInt32Array(hu.VE[mat])
	p_nguoi = PackedInt32Array(hu.NGUOI[mat])
	p_anh = PackedInt32Array(hu.ANH)
	p_an = PackedInt32Array(hu.AN[mat])
	so_nhip = p_buoc.size() - 1
	no_ds.clear()
	t = 0.0
	khung = 19
	mien = true
	xong = false
	roi = false
	nguoi.vao_lai_chieu(self)
	return true


func _tai_sinh(delta: float, dang_: bool) -> void:
	var m: Array = HU_SINH.MOC[mat]      # hóa tro, lửa tái sinh, phượng xòe cánh, phượng tan, đáp đất, xong
	while khung < 54 and t >= moc[khung + 1] - moc[19]:
		khung += 1
	super._chay(delta)
	if t >= m[1] and t < m[2] + 0.1:      # tro cháy lại: kẻ đứng quanh giật mình co rúm
		for q: Node3D in _quai():
			if _cach(q, goc) < 4.8:
				q.dang("cung", t * 12.0, 0.1, false, false, 0.05 * sin(t * 55.0 + q.position.x))
	if t >= m[2] and _mot_lan("song_lai"):
		nguoi.mau = maxf(nguoi.mau, nguoi.mau_toi_da * PHAN_MAU)
		tran.hien_so(goc, "Niết Bàn", Color(1.0, 0.8, 0.35), 1.3)
		_den(goc + Vector3(0, 2.0, 0.5), 8.0, 12.0, 1.0)
	if t >= m[2] + 0.1 and _mot_lan("song"):      # sóng phượng: mỗi con một kiểu
		var j := 0
		for q: Node3D in _quai():
			if _cach(q, goc) > 4.8:
				continue
			var ra := _ra(q, goc)
			var e := _chem(q, 1.6, ra * [1.7, 1.1, 1.3][j % 3], [0.45, 0.14, 0.2][j % 3], 0.3 if j % 3 == 2 else 0.0, j % 3 != 0)
			if not e.is_empty():
				e.nhac = 1.0 if j % 3 == 2 else 0.0
				e.nghieng = (signf(ra.x) if absf(ra.x) > 0.1 else 1.0) * [20.0, 0.0, 40.0][j % 3]
				if j % 3 > 0:
					_guc(e, t + [0.0, 0.06, 0.34][j % 3], 0.3 if j % 3 == 1 else 0.0, 1.0)
				_quat_lua(q, ra, 0.8)
			j += 1
		_dung_hinh(0.06)
	roi = t >= m[4] + 0.2
	xong = t >= m[5]
	if xong or not dang_:
		mien = false
		nguoi.bat_tu = maxf(nguoi.bat_tu, 1.0)
		pha = 3


func _process(delta: float) -> void:
	super._process(delta)
	if so == 2 and is_instance_valid(nguoi):
		_ve_ao()


## Áo choàng bám cổ áo đúng theo khung người đang hiện; nhìn từ sau thì tóc xõa đè lên áo.
func _ve_ao() -> void:
	var hien: bool = pha in [1, 4] and not nguoi.cuoi and (nguoi.hinh.visible if nguoi.trang_thai == nguoi.THUONG else nguoi.hinh_danh.visible)
	if not hien and not dinh.has("ao"):
		return
	var ao := _gan_hinh("ao", "kn_dnu_ao", 18, 17, 0.6)
	ao.visible = hien
	if not hien:
		if dinh.has("toc"):
			dinh["toc"].visible = false
		return
	var h: String = nguoi.huong
	var thuong: bool = nguoi.trang_thai == nguoi.THUONG
	var nen_: SpriteBase3D = nguoi.hinh if thuong else nguoi.hinh_danh
	var ten := "di"
	var cot := 16
	var hang := 9
	var f: int = 0
	if thuong:
		var dang_: PackedStringArray = String(nguoi.hinh.animation).split("_")
		f = (nguoi.KIEU.find(dang_[0]) * 3 + nguoi.HUONG_TEN.find(dang_[1])) * 16 + nguoi.hinh.frame
		h = dang_[1]
	else:
		ten = "combo" if nguoi.ten_dang == nguoi.ten_combo else nguoi.ten_dang.right(3)
		cot = nguoi.hinh_danh.hframes
		hang = nguoi.hinh_danh.vframes
		f = nguoi.hinh_danh.frame
	var co: Array = CO_AO[ten]
	if f * 2 + 1 >= co.size() or co[f * 2 + 1] == 999:
		ao.visible = false
		return
	var nhanh: float = nguoi.van.length()
	var muc_gio := 2 if nhanh > 4.5 else 1 if nhanh > 0.7 or not thuong else 0
	var o: int = {"trai": 0, "xuong": 1, "len": 2}[h] * 102
	ao.frame = o + (90 + clampi(int((t - t_ao) / 0.45 * 12.0), 0, 11) if pha == 4 else muc_gio * 30 + int(t * 15.0) % 30)
	ao.flip_h = nen_.flip_h
	ao.scale = nen_.scale
	var ps := nen_.pixel_size
	ao.position = nen_.position + Vector3(co[f * 2] * ps * nen_.scale.x * (-1.0 if nen_.flip_h else 1.0), -co[f * 2 + 1] * ps * nen_.scale.y, 0.03 if h == "len" else -0.03)
	var toc := _gan_hinh("toc", "kn_dnu_ao", 1, 1, 0.0)
	toc.visible = h == "len" and not (pha == 4 and t > t_ao + 0.25) and not (thuong and TB.dang_mac("hoa_dai_dao_nu").mu != "mu0")      # đội mũ khác thì lớp tóc của hình gốc không khớp
	if not toc.visible:
		return
	var tep := "res://nhan_vat/hoa_dai_dao_nu_di_chuyen" if thuong else "res://chien_dau/" + String(nguoi.ten_dang)
	if toc.get_meta("tep", "") != tep:
		toc.set_meta("tep", tep)
		toc.frame = 0
		toc.hframes = cot
		toc.vframes = hang
		toc.texture = load(tep + "_toc.png")
		toc.material_override.set_shader_parameter("anh", toc.texture)
		toc.material_override.set_shader_parameter("khoi", load(tep + "_khoi.png"))
	toc.frame = f
	toc.flip_h = nen_.flip_h
	toc.scale = nen_.scale
	toc.position = nen_.position + Vector3(0, 0, 0.045)


# ---------------------------------------------------------------- 4. Ráng Đỏ

func _rang_do(m: Array) -> void:
	var p := _cho_nguoi() if _trong_chieu() else goc2
	var h := nhin_truoc()
	var duong := (h + (Vector3(0, 0, 1) if mat == "trai" else Vector3(1, 0, 0)) * s_ng).normalized()
	for k in 4:
		if t < m[k]:
			continue
		var d_: float = m[4 + k] + TOC_MAY * (t - m[k])
		var dau: bool = t_cu < m[k]
		var d_cu: float = -0.7 if dau else m[4 + k] + TOC_MAY * (t_cu - m[k])
		if d_cu > XA_MAY[k] + 1.0:
			continue
		if dau:
			tran.rung([0.12, 0.12, 0.2, 0.45][k])
			if k == 3:
				_den(p + h * 1.5 + Vector3(0, 1.4, 0.4), 5.0, 8.0, 0.4)
		for q: Node3D in _quai():
			var x := _do(q)
			var sat_nguoi: bool = k == 2 and dau and _cach(q, p) < 2.8      # nhát ba xoay tròn: kẻ áp sát cũng trúng
			if da.has([k, q]) or not (sat_nguoi or (x.x > d_cu - 0.35 and x.x <= d_ + 0.35 and absf(x.y - x.x * s_ng) < RONG_MAY[k])):
				continue
			da[[k, q]] = true
			var e := _chem(q, [0.5, 0.5, 0.7, 1.6][k], duong * [0.22, 0.22, 0.4, 0.5][k], 0.18, 0.0, k == 3)
			if e.is_empty():
				continue
			e.nghieng = 12.0 * (signf(duong.x) if absf(duong.x) > 0.1 else 1.0)
			if k < 3:
				_no("kn_dnu_no", 0, 4, 20.0, _than(q) + Vector3(0, 0, 0.1), 0.62)
				continue
			_no("kn_dnu_no", 0, 4, 20.0, _than(q) + Vector3(0, 0, 0.1), 0.8)
			if _mot_lan("xe"):      # nhát lớn: mây bị xẻ đôi ở kẻ trúng đầu tiên
				_no("kn_dnu_xe", 0, 10, 22.0, _than(q) + Vector3(0, 0.35, 0.2), 1.1, Vector2.RIGHT, mat == "trai" and ben < 0.0, 0.26, 0.2)
				_dung_hinh(0.06)
			match int(e.so) % 3:
				0: _guc(e, t + 0.08, 0.0, 1.0)
				1:
					e.b = e.a + duong * 1.3
					e.nhac = 0.75
					e.nghieng *= 2.5
					_guc(e, t + 0.36, 0.0, 0.8)
				2:
					e.b = e.a + duong * 1.0
					e.gong = 0.5
					e.nghieng *= 1.6
					_guc(e, t + 0.85, 0.0, 0.7)
	if t > m[3] + 0.9:
		_thu_het()


# ---------------------------------------------------------------- 5. Lạc Nhật

## Con quái có đứng trong vũng hoàng hôn không.
func _trong_vung(q: Node3D) -> bool:
	var d0 := 3.1 if mat == "trai" else 3.7
	var w := _do(q) - Vector2(d0, 0) - _dich(d0)
	return Vector2(w.x / (5.4 if mat == "trai" else 4.1), w.y / (2.7 if mat == "trai" else 4.4)).length() < 1.05


func _lac_nhat(m: Array) -> void:
	var n: float = t - m[1]
	# người trong vũng thành bóng đen viền nắng
	var bg := _em((t - 0.1) / 0.3) * (1.0 - clampf((n - 0.1) / 0.62 * 1.5, 0.0, 1.0))
	if _trong_chieu():
		nguoi.vl_danh.set_shader_parameter("nguoc", bg)
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		var co_bong: bool = bg > 0.01 and (_trong_vung(q) or giu5.any(func(e: Array) -> bool: return e[0] == q))
		if co_bong or den_ds.has(q):
			q.vl.set_shader_parameter("nguoc", bg if co_bong else 0.0)
			if co_bong:
				den_ds[q] = true
			else:
				den_ds.erase(q)
	if t >= m[0] and t < m[0] + 0.12 and _trong_chieu():      # một nhát lướt qua cả bầy
		nguoi._de_bong(0.24, 0.35, Color(0.2, 0.05, 0.16))
	if t >= m[0] and _mot_lan("chem"):
		for q: Node3D in _quai():
			if _trong_vung(q):
				giu5.append([q, q.position, q.nhip])
	if n < 0.0:      # im lặng: ai đã trúng thì đứng sững
		for e: Array in giu5:
			if is_instance_valid(e[0]) and e[0].con_song():
				e[0].nhip = e[2]
				e[0].mang_di(e[1], 0.0, 0.0, false)
		return
	if _mot_lan("bung"):      # vết chém bùng lửa
		tran.rung(0.6)
		_den(_o(_toi_ra(3.1 if mat == "trai" else 3.7).x, _toi_ra(3.1 if mat == "trai" else 3.7).y) + Vector3(0, 1.4, 0.5), 8.0, 11.0, 0.7)
	for j in giu5.size():
		var e: Array = giu5[j]
		if not is_instance_valid(e[0]) or not e[0].con_song() or da.has([5, j]):
			continue
		if n < 0.02 + 0.05 * (j % 8):
			e[0].nhip = e[2]
			e[0].mang_di(e[1], 0.0, 0.0, false)
			continue
		da[[5, j]] = true
		var h := nhin_truoc()
		var d_ := _chem(e[0], 3.6, h * [0.1, 0.1, 0.7][j % 3], [0.14, 0.4, 0.5][j % 3], 0.0, true)
		if d_.is_empty():
			continue
		d_.lua = t
		_toe(e[0], 0.7, Vector3.UP)
		_guc(d_, t + [0.1, 0.5, 0.62][j % 3], 0.0, 1.2)
		if j % 3 == 2:
			d_.nghieng = 12.0 * (signf(h.x) if absf(h.x) > 0.1 else 1.0)
	if n > 1.2:
		_thu_het()


func _exit_tree() -> void:
	super._exit_tree()
	for q: Variant in den_ds:
		if is_instance_valid(q):
			q.vl.set_shader_parameter("nguoc", 0.0)
	for ten: String in dinh:
		if is_instance_valid(dinh[ten]):
			dinh[ten].queue_free()
	if is_instance_valid(nguoi):
		_tiep_suc(1.0)
		if nguoi.ho_menh == self:
			nguoi.ho_menh = null
