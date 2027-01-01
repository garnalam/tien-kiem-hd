extends "res://chien_dau/chieu_moi.gd"
## Phái gậy (Mộc), nam nữ chung. Lối chơi riêng: GẬY SỐNG, theo truyện Kha Trì (docs/truyen_nhan_vat/vung_moc.md): cây gậy khô bảy năm rồi đâm chồi.
## Đánh trúng thì gậy lớn dần thành cây (gay_song.gd); chiêu nào cũng là một đòn gậy thật. Hình (cành sống, bóng mực, dây leo, lá) do gay.ve vẽ, màu lấy từ cây vũ khí đang cầm: ve_gay.gd. Gậy càng lớn chiêu càng rộng, càng đau.
## 1 quét sát đất một vòng, cả đám ngã và bị quấn chân · 2 nhảy lên, gậy phình thành thân cây bổ xuống, choáng
## 3 (buff) mười giây gậy lớn hết cỡ, mỗi cú vung quất thêm một cành lá lớn · 4 gậy vươn dài thọc con ở xa, móc lấy rồi co lại lôi về trước mặt
## 5 (mạnh nhất) dộng gậy, chồi đâm lên hất cả bầy, rồi vung cả cổ thụ một vòng
## Bản đầu (Chấn Căn, Dây Quấn...) cất ở chieu_moi_gay_ban1.gd. Khung người: tu_the_gay.gd.

const TAM := ["gs_nam1", "gs_nam2", "gs_nam3", "gs_nu1", "gs_nu2", "gs_nu3"]
const GS := preload("res://chien_dau/gay_song.gd")
const T_BUFF := 10.0
const R_QUET := 3.0             # chiêu 1
const T_QUET := 0.42
const TAM_VUON := 8.0           # chiêu 4
const T_VUON := 0.13
const T_CO := 0.4
const R_MOC := 4.2              # chiêu 5
const R_VUNG := 4.8
const T_VUNG := 0.5

var gay: Node3D
var rong := 1.0                 # gậy lớn thì chiêu rộng ra
var goc_dau := 0.0              # vung vòng: bắt đầu từ góc nào
var chieu_quay := 1.0
var moc_ := {}                  # chiêu 4: {q, toi, bat, xong, tay, dau}
var t_vung := 0.45
var bong_toi := 0.0


func _init() -> void:
	mau_vai = LUC
	dong_tac = [[[JJ, -99, 99, 1.15]], [[JJJ, -99, 99, 1.2]], [[HAT, -99, 99, 1.3]], [[J, -99, 99, 1.1]], [[K, -99, 99, 1.2]]]
	nghi = [0.42, 0.34, 0.3, 0.6, 1.0]
	dai_tong = [1.0, 2.6, T_BUFF + 0.5, 1.6, 2.6]


func _ready() -> void:
	super()
	gay = GS.cua(nguoi)
	if gay:
		sat *= gay.suc()
		rong = [1.0, 1.22, 1.5][gay.bac()]
		t_vung = nguoi.tu_the().chieu[4].vung
		# cây gậy chỉ có sau super(), nên đừng đụng tới nó trong _truoc()
		if so != 2:
			gay.nghi_vet(tc + [0.75, 0.4, 0.0, 0.7, 1.5][so])
		if so == 1:
			gay.ve.bo_xuong(self, tc, func() -> Vector3: return _cho_bo(_con_don(4.2 * rong)))


func _truoc(cach: float) -> void:
	match so:
		0: _tinh_lao(cach, 1.9 * rong)
		1: _tinh_lao(minf(cach, 7.0) if cach >= 0.0 else cach, 2.1 * rong)
		4: _tinh_lao(minf(cach, 6.0) if cach >= 0.0 else cach, 2.2, 0.0)
	chieu_quay = -1.0 if huong.x < 0.0 else 1.0


func _lam(delta: float) -> void:
	match so:
		0:
			_lao(delta)
			_bong_muc(delta, 0.16, 0.36)
		1:
			_lao(delta)
			_bay()
			_bong_muc(delta, 0.3, 0.0)
		2:
			if _con_buff() and is_instance_valid(gay):
				gay.nghi_vet(0.2)
		3: _vuon()
		4:
			_lao(delta)
			_bong_muc(delta, 0.16, 1.0)


# ---------------------------------------------------------------- đồ nghề của gậy

func _lon() -> void:
	if is_instance_valid(gay):
		gay.them(15.0)


## Bút vẽ hiệu ứng của cây gậy đang cầm; đổi nhân vật giữa chiêu thì không còn (null).
func _ve() -> Node3D:
	return gay.ve if is_instance_valid(gay) else null


## Có nét cứa mực riêng rồi, tắt chớp chung lúc trúng đòn.
func _trung(q: Node3D, nhan: float, luc: Vector3, nang := false, hat := 0.0) -> bool:
	tran.no_an = true
	var dinh := super(q, nhan, luc, nang, hat)
	tran.no_an = false
	return dinh


func _troi(q: Node3D, giay: float) -> void:
	if is_instance_valid(q) and q.con_song():
		q.troi_chan(giay)
		if _ve():
			_ve().troi(q, giay)


## Tàn ảnh mực của người, từ `truoc` giây trước lúc chạm tới `sau` giây sau.
func _bong_muc(delta: float, truoc: float, sau: float) -> void:
	bong_toi -= delta
	if bong_toi > 0.0 or t < tc - truoc or t > tc + sau or not _ve() or not _trong_chieu():
		return
	bong_toi = 0.1
	nguoi._de_bong(0.3, 0.35, _ve().vk.bong, 1.3, true)


## Lao tới cũng để lại bóng mực chứ không phải bóng xanh.
func _bong_luot(delta: float, nhip := 0.045, giay := 0.3, sau := false) -> void:
	if _ve():
		mau_sang = _ve().vk.bong
	super(delta, nhip, giay, sau)


## Các con trong vòng r quanh p, ăn đòn đúng lúc cây gậy quét qua: con nào nằm sau hơn thì trúng muộn hơn. Con đang nhắm luôn được tính.
func _quet_vong(p: Vector3, r: float, giay: float, viec: Callable) -> void:
	_ghi_tam(p, r, 1.0)
	for q: Node3D in _quai():
		if _cach(q, p) > r:
			continue
		var v := _phang(q.position - p)
		var g := huong.signed_angle_to(v.normalized(), Vector3.UP) if v.length() > 0.2 else 0.0
		var di := fposmod((g - goc_dau) * chieu_quay, TAU)
		var id := q.get_instance_id()      # con quái có thể biến mất trước khi gậy quét tới
		_hen(giay * di / TAU, func() -> void:
			var q_: Node3D = instance_from_id(id) if is_instance_id_valid(id) else null
			if q_ and q_.con_song():
				viec.call(q_))


# ---------------- 1. Bàn Căn Tảo Địa: quét gậy sát đất một vòng, ai bị quét qua thì ngã và bị dây leo quấn chân

func _chieu_1() -> void:
	goc_dau = -chieu_quay * 1.3
	var p := _cho_nguoi()
	if _ve():
		_ve().quet(p, huong, goc_dau, chieu_quay, TAU, R_QUET * rong + 0.25, T_QUET, 0.95, 4.4, 5, 0.42, 1)
	tran.rung(0.2)
	var trung := [false]
	_quet_vong(p, R_QUET * rong, T_QUET, func(q: Node3D) -> void:
		if _trung(q, 2.4, _phang(q.position - p).normalized() * 3.0, true):
			if _ve():
				_ve().trung_gay(q, p)
			_troi(q, 1.8)
			if not trung[0]:
				trung[0] = true
				_lon())


# ---------------- 2. Bổ Thân Cây: nhảy lên, gậy phình thành thân cây, bổ thẳng xuống đầu

func _bay() -> void:
	var u := t / tc
	cao = 0.75 * sin(clampf((u - 0.15) / 0.85, 0.0, 1.0) * PI) if u > 0.15 and u < 1.0 else 0.0


## Gậy nện xuống chỗ con q, không có ai thì trước mặt.
func _cho_bo(q: Node3D) -> Vector3:
	return MatCao.san(q.position if q else _cho_nguoi() + huong * 2.2 * rong)


func _chieu_2() -> void:
	var q := _con_don(4.2 * rong)
	if _ve():
		_ve().nen(_cho_bo(q), 2.6)
	tran.rung(0.6)
	if q and _danh(q, 3.4, 1.0, true):
		_choang(q, 2.2)
		if _ve():
			_ve().trung_gay(q, _cho_nguoi())
			_ve().troi(q, 1.3)
		_dung_hinh(0.07)
		_lon()


# ---------------- 3. Ra Lá: mười giây gậy lớn hết cỡ, mỗi cú vung quất thêm một cành lá lớn

func _chieu_3() -> void:
	_bat_buff("Ra Lá", T_BUFF)
	if is_instance_valid(gay):
		gay.no_het(T_BUFF)
		gay.ve.ra_la(_cho_nguoi())


func _het_buff() -> void:
	if is_instance_valid(gay):
		gay.ep = 0.0
		gay.ve.tat_la()


## Người vừa vung J hay K (gay_song.gd gọi): cành lớn quất một vòng cung trước mặt, xa hơn cây gậy.
func quat_canh(n: Vector3, don: int) -> void:
	if not is_instance_valid(gay):
		return
	var p := _cho_nguoi()
	var r := 5.6
	var phia := 1.0 if don % 2 == 0 else -1.0
	gay.ve.quet(p, n, -1.35 * phia, phia, 2.7, r, 0.2, 1.0, 2.2, 5, 0.85, 0)
	_ghi_tam(p, r, 0.7)
	for q: Node3D in _quai():
		var v := _phang(q.position - p)
		if _cach(q, p) > r or v.length() > 1.0 and v.normalized().dot(n) < 0.1:
			continue
		if _trung(q, 0.7, n * 3.0):
			q.lam_cham(1.5, LUC)
			gay.ve.trung_gay(q, p, 3, 0.95, 0.24, 0.7)


# ---------------- 4. Vươn Cành: gậy mọc dài ra thọc con ở xa, móc lấy, rồi co lại lôi về trước mặt

func _chieu_4() -> void:
	var q := _con_don(TAM_VUON + 0.6 + 2.0 * (rong - 1.0))
	if q:
		huong = _phang(q.position - _cho_nguoi()).normalized() if _phang(q.position - _cho_nguoi()).length() > 0.3 else huong
	moc_ = {"q": q, "toi": q.position if q else MatCao.san(_cho_nguoi() + huong * 6.0), "bat": false, "xong": false}
	moc_["tay"] = _cho_nguoi() + Vector3(0, 0.95, 0.08) + huong * 0.35
	moc_["dau"] = moc_.tay
	tran.rung(0.15)
	if is_instance_valid(gay):
		gay.an(T_VUON + 0.1 + T_CO)
		gay.ve.vuon(self)


func _vuon() -> void:
	if moc_.is_empty() or moc_.xong:
		return
	var tay := _cho_nguoi() + Vector3(0, 0.95, 0.08) + huong * 0.35
	var q: Node3D = moc_.q if is_instance_valid(moc_.q) else null
	var x := (t - tc) / T_VUON
	var dau: Vector3
	var ngam_ := Vector3(0, 0.75, 0.1)
	if x < 1.0:      # đang vươn ra
		if q and q.con_song():
			moc_.toi = q.position
		dau = tay.lerp(moc_.toi + ngam_, 1.0 - pow(1.0 - x, 2.0))
	else:
		if not moc_.bat:
			moc_.bat = true
			_cham_canh(q)
		var y := clampf((t - tc - T_VUON - 0.1) / T_CO, 0.0, 1.0)
		var e := smoothstep(0.0, 1.0, y)
		var gan: Vector3 = _cho_nguoi() + huong * minf(1.5, _phang(moc_.toi - _cho_nguoi()).length())
		var cho: Vector3 = moc_.toi.lerp(gan, e)
		dau = cho + ngam_ + Vector3(0, sin(y * PI) * 0.35, 0)
		if q and q.con_song():
			q.mang_di(cho, sin(y * PI) * 0.35)
		if y >= 1.0:
			moc_.xong = true
			if _ve():
				_ve().vuon_ve(MatCao.san(cho))
			if q and q.con_song():
				q.tha_ra()
				if _danh(q, 1.0, 0.5, true) and _ve():
					_ve().trung_gay(q, _cho_nguoi())
					_ve().troi(q, 0.5)
				tran.rung(0.25)
				q.lam_cham(2.0, LUC)
			return
	moc_.tay = tay
	moc_.dau = dau - (dau - tay).normalized() * 0.25


func _cham_canh(q: Node3D) -> void:
	if q and _danh(q, 1.9, 0.0):
		if _ve():
			_ve().trung_gay(q, _cho_nguoi(), 5, 1.3, 0.28, 0.95)
			_ve().sao(q.position + Vector3(0, 0.75, 0) + _ve().MAY * 0.9, 0.6, 8, 0.1)
			_ve().troi(q, 1.0)
		_lon()


# ---------------- 5. Vạn Mộc Hồi Xuân: dộng gậy, chồi đâm lên hất cả bầy, rồi vung cả cổ thụ một vòng

func _chieu_5() -> void:
	var p := _cho_nguoi()
	var r := r_vung() - 0.6
	tran.rung(0.5)
	if _ve():
		_ve().dong(p, r)
	for q in _vung(p, r, 2.0, 0.5, false, 10.5):
		if _ve():
			_ve().trung_gay(q, p, 3, 0.8, 0.32, 0.85)
	_hen(t_vung, _vung_co_thu)


## Vòng vung của cổ thụ: 4,8 m, gậy lớn sẵn thì tới 6 m.
func r_vung() -> float:
	return R_VUNG * (1.0 + (rong - 1.0) * 0.5)


func _vung_co_thu() -> void:
	var p := _cho_nguoi()
	goc_dau = -chieu_quay * 1.9
	da["vung"] = t
	if is_instance_valid(gay):
		gay.phinh(3, T_VUNG + 0.25)
		gay.an(T_VUNG + 0.25, true)
		gay.ve.quet(p, huong, goc_dau, chieu_quay, TAU, r_vung() + 0.3, T_VUNG, 1.55, 4.6, 7, 0.85, 2, 24.0)
	_hen(T_VUNG, func() -> void:
		if _ve():
			_ve().het_vung(p, r_vung() + 0.3))
	tran.rung(0.6)
	var trung := [false]
	_quet_vong(p, r_vung(), T_VUNG, func(q: Node3D) -> void:
		if _trung(q, 4.2, _phang(q.position - p).normalized() * 13.0, true):
			if _ve():
				_ve().trung_gay(q, p, 5, 1.6, 0.32, 0.85)
				_ve().troi(q, 0.75)
			_dung_hinh(0.04)
			if not trung[0]:
				trung[0] = true
				_lon()
				_lon())
