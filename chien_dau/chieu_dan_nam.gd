extends "res://chien_dau/chieu_chung.gd"
## Chiêu phím 1-5 của Thổ đàn nam.
## 1 Liên Châu Thạch: đàn lơ lửng trước mặt, dậm chân cho 5 tảng đá bật khỏi đất treo thành vòng cung, mỗi tiếng đàn bắn một tảng;
##   tảng cuối to, đánh ngã cả đám. Địch gục giữa chừng thì tảng sau tự tìm con khác. Cú dậm hất và ghìm chân quái đứng sát.
## 2 Địa Long Xuất Thế: quạt đàn gọi rồng đá trồi khỏi đất, uốn lượn lao tới húc văng cả hàng; quạt lần hai rồng vọt lên cao rồi
##   bổ xuống nện cả đám, cả thân chui theo xuống đất. Thân rồng là 22 đốt nối theo một đường bay (hình: tools/rong_da.py).
## 3 Long Quy Trấn Địa: Long Quy trồi lên sau lưng, 8 phiến mai tách ra thành khiên bay quanh và theo người GIU giây (đi, đánh bình thường):
##   đỡ bớt đòn, dội sát thương, hất con chạm vào. Hết giờ tự nổ: Long Quy dậm nát đất, 8 khiên bắn ra tứ phía (hình: tools/long_quy.py).
## 4 Thiên La Kỳ Trận: đường kẻ bàn cờ vây loang ra đất, 8 quân cờ nện xuống nối thành vách nhốt cả đám; người đi lại đánh tiếp được,
##   trận tự chạy: 8 quân xoáy ép quái vào tâm rồi quân Âm Dương khổng lồ nện xuống (hình: tools/co_vay.py).
## 5 Ngự Huyền Vũ: Huyền Vũ đầu rồng trồi lên nâng người trên lưng CUOI_LAU giây: phím đi lái rùa giẫm văng quái, rắn tự mổ con gần, người không dính đòn.
##   Hết giờ người tự nhảy xuống, rùa thu vào mai xoay tít, rắn quét vòng ngoài gom quái rồi cả mai nện nát đất (hình: tools/ngu_huyen_vu.py).

const KHUNG := preload("res://chien_dau/tho_dan_nam_kn.gd").CHIEU
const TAM := {
	"kn_dan_da": Vector2i(6, 1), "kn_dan_vet": Vector2i(3, 1), "kn_dan_nut": Vector2i(4, 1), "kn_dan_vo": Vector2i(7, 1),
	"kn_dan_rong_than": Vector2i(26, 27), "kn_dan_rong_dau": Vector2i(18, 13), "kn_dan_mep": Vector2i(2, 1), "kn_dan_gai": Vector2i(3, 1),
	"kn_dan_long_quy": Vector2i(7, 3), "kn_dan_khien": Vector2i(24, 1), "kn_dan_nut_to": Vector2i(4, 1), "kn_dan_song": Vector2i(5, 2),
	"kn_dan_co": Vector2i(2, 1), "kn_dan_am_duong": Vector2i(12, 4), "kn_dan_manh": Vector2i(6, 1), "kn_dan_lua": Vector2i(3, 1),
	"kn_dan_hv": Vector2i(14, 9), "kn_dan_hv_mai": Vector2i(8, 2), "kn_dan_xa_than": Vector2i(26, 27), "kn_dan_xa_dau": Vector2i(18, 13), "kn_dan_loc": Vector2i(3, 2),
}
const CHAM := [{"trai": 10, "xuong": 10, "len": 10}, {"trai": 5, "xuong": 5, "len": 5}, {"trai": 5, "xuong": 5, "len": 5}, {"trai": 5, "xuong": 5, "len": 5}, {"trai": 5, "xuong": 5, "len": 5}]      # tiếng đàn đầu tiên
const NGHI := [0.9, 1.15, 0.2, 0.3, 99.0]           # hết phát cuối thì đi được
const DAI_TONG := [2.2, 2.9, 8.6, 7.0, 12.0]

# ---- chiêu 1
const K_DAP := 5              # khung chân chạm đất
const K_DAY := [10, 16, 22, 28, 34]      # khung quạt dây của từng tảng
const TREO := [Vector2(-60, 60), Vector2(60, 60), Vector2(-36, 90), Vector2(36, 90), Vector2(0, 108)]      # chỗ treo (điểm ảnh, so với chân)
const TAM_BAY := 9.0
const TOC := 24.0
const LUI := 0.35              # đá treo lùi sau người, không bao giờ che mặt

# ---- chiêu 2
const K_GOI := 5              # khung quạt đàn cho rồng lao đi
const K_NEN := 13             # khung quạt cho rồng nện xuống
const DOT := 22               # số đốt thân
const CACH_DOT := 0.31
const CO_DOT := [1, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 2, 2, 2, 3, 3, 3, 4, 4, 5, 5]      # cỡ hình từng đốt, cổ -> đuôi
const R_NEN := 3.0

# ---- chiêu 3
const GIU := 5.0              # khiên bay quanh người bao lâu rồi tự nổ (giây)
const LAY_DA := 0.55          # từ lúc hết giờ tới lúc chân Long Quy chạm đất
const K_CUOI := 10            # khung người đầu tiên của cú dậm
const SO_KHIEN := 8
const R_KHIEN := 3.0          # m
const CAO_KHIEN := 1.05       # tâm khiên cách đất
const DO_BOT := 0.35          # đòn trúng người khi có khiên chỉ còn bấy nhiêu
const R_DAM := 4.3
const TAM_KHIEN := 8.0        # khiên bắn ra xa bao nhiêu
const DAY_QUY := {"trai": 254, "xuong": 264, "len": 256}      # hàng điểm ảnh bàn chân trong ô 280

# ---- chiêu 4
const O_CO := 0.85            # một ô cờ (m)
const VI_TRI := [Vector2(-4, 0), Vector2(-3, -3), Vector2(0, -4), Vector2(3, -3), Vector2(4, 0), Vector2(3, 3), Vector2(0, 4), Vector2(-3, 3)]      # giao điểm của 8 quân, tính từ tâm bàn
const THU_TU := [0, 3, 6, 1, 4, 7, 2, 5]      # quân nào nện trước
const GIO_ROI_CO := 0.34      # một quân rơi bao lâu
const R_NHOT := 2.55          # quái bị nhốt chỉ đi được trong vòng này
const HUT := 5.2              # quái đứng trong khoảng này lúc trận khép thì bị kéo vào
const T_KHOA := 0.28          # sau tiếng đàn: vách khép
const T_EP := 2.3             # bắt đầu xoáy ép
const T_AD := 3.2             # Âm Dương chạm đất
const R_AD := 4.4
const COT := [Vector2(0, -4), Vector2(4, -4), Vector2(-4, -4), Vector2(4, 0), Vector2(-4, 0), Vector2(4, 4), Vector2(-4, 4), Vector2(2, -4), Vector2(-2, -4)]      # giao điểm phụt sáng
const BAN_CO := preload("res://chien_dau/ban_co.gdshader")
const VACH := preload("res://chien_dau/vach_co.gdshader")

# ---- chiêu 5
const CUOI_LAU := 5.0         # cưỡi bao lâu (giây, tính từ tiếng gầm)
const TOC_HV := 5.6
const LUNG := 2.72            # lưng rùa cao hơn mặt đất trên màn hình (m)
const TAM_RAN := 6.2          # rắn vươn xa nhất
const SO_QUAN := 34           # đốt rắn quấn quanh mai
const SO_CO := 31             # đốt cổ rắn vươn tự do
const R_XOAY := 3.1           # vòng rắn quét
const R_NEN5 := 4.2
const W_TOI := 0.5            # (sau lúc nhảy xuống) mai tới chỗ xoay
const W_NHAY := 2.0           # mai bật lên
const W_NEN := 2.3            # mai nện xuống

var hv_goc := 0.0             # hướng rùa (độ; 0 = phải, 90 = lên)
var hv_buoc := 0.0            # nhịp bước chân, 1 = một vòng bốn chân
var hv_khung := 0
var hv_ben := 0.0             # rắn ngóc lên ở phía đuôi: +1 rùa quay phải, -1 quay trái (đổi dần)
var hv_loe := -9.0            # lúc mai vừa đỡ đòn
var y_nguoi := 0.0
var xa_pts := PackedVector3Array()      # các đốt rắn, đuôi -> đầu
var xa_cu := PackedVector3Array()
var mo_luc := -9.0            # lúc rắn bắt đầu mổ
var mo_dich := Vector3.ZERO
var mo_xong := true
var mo_nghi := 0.0
var t_xuong := -1.0
var tam_xoay := Vector3.ZERO

var tam_co := Vector3.ZERO
var ban: ShaderMaterial
var vach: ShaderMaterial
var nut_vach: MeshInstance3D
var cot := []                 # cột sáng: {n, vl, luc, dai}
var nhot := {}                # quái đang bị nhốt
var treo_ad := -1.0           # quân Âm Dương treo cao mấy điểm ảnh

var t_ket := -1.0             # lúc bắt đầu cú dậm (theo t)
var da_dam := false
var tam_khien := Vector3.ZERO # tâm vòng khiên (bám theo người)
var xoay_khien := 0.0
var goc_ban := 0.0            # góc vòng khiên lúc bắn ra
var goc_quy := Vector3.ZERO   # chỗ Long Quy đang trồi
var mat_quy := "trai"
var ben_quy := 1.0
var cham_khien := {}          # quái -> lúc được chạm khiên lần nữa
var loe := {}                 # khiên i -> lúc vừa đỡ đòn
var ban_trung := {}           # con đã dính khiên bắn ra

var duong := Curve2D.new()    # đường bay: x = dọc theo hướng rồng, y = cao (m)
var rong_h := Vector3.LEFT    # hướng rồng lao
var xa_nen := 6.0             # chỗ nện cách chân người bao xa
var nhip := []                # [giờ, quãng, tốc] của đầu rồng
var ho := []                  # chỗ rồng chui lên / xuống: {x, s, luc}
var gai := []                 # gai đá quanh chỗ nện: {p, k, tre}
var vun := []                 # đá vụn văng: {p, v, k, luc, dai}
var nen_xong := false

var da_bay := []              # mỗi tảng: {luc (giờ bắn), tu, giua, den, q, dai (giờ bay), no}


func _init() -> void:
	bang = KHUNG
	tam_hu = TAM
	cham = CHAM
	nghi = NGHI
	dai_tong = DAI_TONG
	gan_sat = []


func _vao(cach: float) -> void:
	if so == 1:
		_vao_rong(cach)
		return
	if so == 2:
		_vao_quy()
		return
	if so == 3:
		_vao_co()
		return
	if so == 4:
		_vao_hv()
		return
	for k: int in K_DAY:
		da_bay.append({"luc": moc[k], "tu": Vector3.ZERO, "den": Vector3.ZERO, "giua": Vector3.ZERO, "q": null, "dai": 0.0, "no": -1.0})


func _chay(_delta: float) -> void:
	van = Vector3.ZERO
	if so == 1:
		_chay_rong(_delta)
		return
	if so == 2:
		_chay_quy(_delta)
		return
	if so == 3:
		_chay_co(_delta)
		return
	if so == 4:
		van = _van_hv
		_chay_hv(_delta)
		_van_hv = van
		return
	var td: float = moc[K_DAP]
	if t < td:
		return
	if _mot_lan("dap"):
		_dap()
	var v := t - td
	if v < 1.7:
		_mo(_lop("nut", "kn_dan_nut", mini(3, int(v / 0.03)), goc + Vector3(0, 0.02, -0.1), Vector2.RIGHT, 1.0, 0.45), (1.7 - v) / 0.5)
	else:
		_tat("nut")
	for i in 5:
		_tang(i, v)


## Dậm chân: đất nứt, quái áp sát bị hất ra và ghìm lại.
func _dap() -> void:
	tran.rung(0.3)
	tran.bui(goc)
	tran.vong_chan_tho(goc + Vector3(0, 0, 0.05))
	_den(goc + Vector3(0, 0.8, 0.5), 3.5, 4.5, 0.35)
	for q: Node3D in _quai():
		var w := q.position - goc
		w.y = 0.0
		if w.length() < 2.0:
			_trung(q, 0.5, (w.normalized() if w.length() > 0.1 else huong) * 6.0)
			q.troi_chan(0.8)
	_dung_hinh(0.05)


func _tang(i: int, v: float) -> void:
	var b: Dictionary = da_bay[i]
	var ten := "da%d" % i
	if b.no >= 0.0:                    # đã vỡ
		_tat(ten)
		_tat("vet%d" % i)
		var u: float = t - b.no
		if u < 0.36:
			_mo(_lop("vo%d" % i, "kn_dan_vo", mini(6, int(u / 0.045)), b.den + Vector3(0, -2.0 * u * u, 0.15), Vector2(1 if i % 2 else -1, 0), 1.0 if i == 4 else 0.7, 0.8), (0.36 - u) / 0.14)
		else:
			_tat("vo%d" % i)
		return
	var w := v - i * 0.035             # các tảng bật lên so le
	if w < 0.0:
		return
	if t < b.luc:
		_mo(_ve_da(i, _cho_treo(i, w), b), 1.0)
		if not _trong_chieu():         # gục giữa chừng: đá rơi vỡ tại chỗ
			b.den = _cho_treo(i, w)
			b.no = t
		return
	if b.dai == 0.0:
		_ban(i, b, w)
	# đuổi theo con đang nhắm
	if is_instance_valid(b.q) and b.q.con_song():
		b.den = _nguc(b.q)
	var u := clampf((t - b.luc) / b.dai, 0.0, 1.0)
	var e := pow(u, 1.5)               # rời dây rồi lao nhanh dần
	var p := _cong(b, e)
	var h := _man(_cong(b, minf(e + 0.03, 1.0)) - _cong(b, minf(e + 0.03, 1.0) - 0.03))
	_ve_da(i, p, b)
	if u > 0.1:
		_lop("vet%d" % i, "kn_dan_vet", (int(t * 24.0) + i) % 3, p + Vector3(0, 0, -0.02), h, 1.0, 1.1, -30.0)
	if u >= 1.0:
		_no(i, b)


## Đường bay cong qua điểm giua: né khỏi mặt và người nhân vật rồi mới bổ xuống đích.
func _cong(b: Dictionary, e: float) -> Vector3:
	return b.tu.lerp(b.giua, e).lerp(b.giua.lerp(b.den, e), e)


func _diem_giua(i: int, b: Dictionary) -> Vector3:
	var x: float = TREO[i].x
	if mat == "trai":
		if i == 4:
			return _sau_lung(Vector2(66.0 * ben, 128.0))
		if x * ben < 0.0:              # đá treo sau lưng: vọt qua đầu
			return _sau_lung(Vector2(6.0 * ben, 158.0))
	elif mat == "xuong":               # đích ở phía dưới màn hình: vòng ra bên sườn
		return _sau_lung(Vector2(78.0 if i == 4 else x * 1.5, 74.0))
	return b.tu.lerp(b.den, 0.5) + Vector3(0, 0.3, 0)


## Điểm ảnh so với chân -> chỗ trong cảnh, nằm sau người (vẽ sau lưng) mà trên màn hình vẫn đúng chỗ.
func _sau_lung(p: Vector2) -> Vector3:
	return goc + Vector3(p.x * NX, p.y * NY - LUI * SAU, -LUI)


func _cho_treo(i: int, w: float) -> Vector3:
	var u := clampf(w / 0.3, 0.0, 1.0) - 1.0
	var len := 1.0 + 2.4 * u * u * u + 1.4 * u * u      # bật quá đà một chút rồi lắng lại
	var p: Vector2 = TREO[i]
	var x := lerpf(p.x * 0.7, p.x, clampf(w / 0.3, 0.0, 1.0))
	var y := p.y * len + sin(t * 5.0 + i * 1.7) * 1.6 * clampf(w - 0.3, 0.0, 1.0)
	var c := clampf((t - da_bay[i].luc + 0.1) / 0.1, 0.0, 1.0)      # sắp bắn: co về phía sau lấy đà
	return _sau_lung(Vector2(x - d.x * 9.0 * c, y - d.y * 9.0 * c))


func _ve_da(i: int, p: Vector3, b: Dictionary) -> Sprite3D:
	var g: float = t * (1.5 if t < b.luc else 14.0) * (1.0 if i % 2 else -1.0) + i
	g = snappedf(g, PI / 8.0) if t >= b.luc else 0.0      # lúc treo giữ hình đứng yên cho nét
	var s := _lop("da%d" % i, "kn_dan_da", 5 if i == 4 else i, p, Vector2(absf(cos(g)), sin(g)) if t >= b.luc else Vector2.RIGHT, 1.0, 0.3)
	var gan := clampf((t - b.luc + 0.12) / 0.12, 0.0, 1.0)      # sắp tới lượt thì rực lên
	s.material_override.set_shader_parameter("phat", 0.3 + 0.6 * gan)
	return s


## Tiếng đàn: chọn đích rồi phóng tảng đá i.
func _ban(i: int, b: Dictionary, w: float) -> void:
	b.tu = _cho_treo(i, w)
	b.q = _tim_dich()
	b.den = _nguc(b.q) if b.q else goc + huong * 6.0 + Vector3((i % 3 - 1) * 0.35, 0.3, (i % 2) * 0.4)
	b.giua = _diem_giua(i, b)
	b.dai = clampf((b.tu.distance_to(b.giua) + b.giua.distance_to(b.den)) / TOC, 0.18, 0.42)
	tran.hinh_dong("tho_dan_vong", 4, 4, 14, 96, 48, Vector2(48, 24), b.tu, 40.0, false, 0.55)
	tran.rung(0.22 if i == 4 else 0.08)
	_den(goc + huong * 0.6 + Vector3(0, 1.4, 0.4), 3.0 if i == 4 else 1.6, 4.0, 0.15)


## Con đang nhắm còn sống thì giữ, không thì con gần nhất phía trước mặt.
func _tim_dich() -> Node3D:
	if is_instance_valid(dich) and dich.con_song():
		return dich
	dich = null
	var tot := TAM_BAY
	for q: Node3D in _quai():
		var w := q.position - goc
		w.y = 0.0
		if w.length() < tot and w.normalized().dot(huong) > 0.1:
			tot = w.length()
			dich = q
	return dich


func _nguc(q: Node3D) -> Vector3:
	return q.position + Vector3(0, q.so.cao * 0.4 + q.cao, 0.1)


## Hướng trên màn hình (điểm ảnh) của một véc-tơ trong cảnh.
func _man(w: Vector3) -> Vector2:
	return Vector2(w.x / NX, (w.y - w.z * SAU) / NY).normalized()


func _no(i: int, b: Dictionary) -> void:
	b.no = t
	var to := i == 4
	var dat := Vector3(b.den.x, goc.y, b.den.z)
	var trung := false
	for q: Node3D in _quai():
		var w := q.position - dat
		w.y = 0.0
		if w.length() > (2.3 if to else 0.9):
			continue
		var day := huong if w.length() < 0.3 else (huong + w.normalized()).normalized()
		trung = _trung(q, 1.8 if to else 0.7, day * (13.0 if to else 2.0), to, 6.0 if to else 0.0) or trung
	tran.rung(0.6 if to else 0.16)
	if to:
		tran.bui(dat)
		tran.vong_chan_tho(dat)
		_den(b.den + Vector3(0, 0.3, 0.5), 6.0, 6.0, 0.35)
		if trung:
			_dung_hinh(0.07)


# ---------------------------------------------------------------- chiêu 2: Địa Long Xuất Thế

func _vao_rong(cach: float) -> void:
	rong_h = huong
	var dong := _cho_dong()            # nện vào chỗ đông quái nhất phía trước
	if dong != Vector3.ZERO:
		rong_h = dong.normalized()
		cach = dong.length()
	var xuong := maxf(rong_h.z, 0.0)   # lao về phía máy quay: ra xa người hơn, nhảy thấp hơn để không che mặt, che đàn
	xa_nen = clampf(cach, 0.1, 9.5) if cach > 0.0 else 6.5
	var x1 := xa_nen - 1.9
	var x0 := minf(1.7 + 0.3 * xuong, x1 - 1.9)      # quái đứng gần: rồng chui lên từ sau lưng người, phóng qua đầu rồi bổ xuống nó
	var dinh := lerpf(3.7, clampf(x1 * 0.65 + 0.35, 1.8, 3.0), xuong)
	var luon := 1.45 - 0.75 * xuong
	duong.bake_interval = 0.05
	duong.add_point(Vector2(x0, -3.0))
	var n := 2 if x1 - x0 > 3.4 else 1
	for i in range(0, n * 12 + 1):
		var f := i / 12.0
		duong.add_point(Vector2(lerpf(x0, x1, f / n), -1.0 + (1.0 + luon) * absf(sin(PI * f))))
	var s_nhay := duong.get_baked_length()
	var b := [Vector2(x1, -1.0), Vector2(x1 - 0.1, dinh * 1.25), Vector2(xa_nen + 0.1, dinh * 1.38), Vector2(xa_nen + 0.1, -0.6)]
	for i in range(1, 25):
		var u := i / 24.0
		duong.add_point(b[0].bezier_interpolate(b[1], b[2], b[3], u))
	var s_cham := duong.get_baked_length() - 0.9      # mõm chạm đất
	duong.add_point(Vector2(xa_nen + 0.1, -14.0))
	# chỗ chui lên, chui xuống
	var truoc := -1.0
	var s := 0.0
	while s < s_cham + 1.2:
		var y := duong.sample_baked(s).y
		if y * truoc < 0.0:
			var x := duong.sample_baked(s).x
			if ho.is_empty() or x - ho[-1].x > 0.8:
				ho.append({"x": x, "s": s, "luc": -1.0, "nen": false})
		truoc = y
		s += 0.05
	ho[-1].nen = true
	ho[-1].x = xa_nen
	ho[-1].s = s_cham
	var t1: float = moc[K_GOI]
	var t2: float = moc[K_NEN]
	nhip = [[0.12, 0.0, 6.0], [t1 - 0.04, 3.1, 0.8], [t1 + 0.46, s_nhay + 0.4, 11.0], [t2, s_cham - dinh * 0.72, 5.0], [t2 + 0.13, s_cham, 24.0], [t2 + 0.6, s_cham + 9.5, 17.0]]


## Tâm đám quái đông nhất phía trước mặt, tính từ chân người (ZERO = không có con nào).
func _cho_dong() -> Vector3:
	if _co_dich():                     # đang nhắm con nào thì rơi đúng vào con đó
		var v := (dich.position - goc) * Vector3(1, 0, 1)
		return v if v.length() > 0.05 else huong * 0.05
	var ds := []
	for q: Node3D in _quai():
		var w := (q.position - goc) * Vector3(1, 0, 1)
		if w.length() < 9.0 and w.length() > 0.3 and w.normalized().dot(huong) > 0.7:
			ds.append([w, 0.5 if q == dich else 0.0])
	var tot := 0.0
	var ra := Vector3.ZERO
	for a: Array in ds:
		var gan := ds.filter(func(b: Array) -> bool: return (b[0] - a[0]).length() < R_NEN - 0.4)
		if gan.size() + a[1] > tot:
			tot = gan.size() + a[1]
			ra = gan.reduce(func(c: Vector3, b: Array) -> Vector3: return c + b[0], Vector3.ZERO) / gan.size()
	return ra


## Đầu rồng đã đi được bao xa: nối mượt các mốc của nhip (đường cong Hermite, không giật).
func _quang() -> float:
	if t <= nhip[0][0]:
		return -1.0
	for i in nhip.size() - 1:
		var a: Array = nhip[i]
		var b: Array = nhip[i + 1]
		if t < b[0]:
			var h: float = b[0] - a[0]
			var u: float = (t - a[0]) / h
			var u2 := u * u
			var u3 := u2 * u
			return (2 * u3 - 3 * u2 + 1) * a[1] + (u3 - 2 * u2 + u) * h * a[2] + (3 * u2 - 2 * u3) * b[1] + (u3 - u2) * h * b[2]
	return nhip[-1][1] + (t - nhip[-1][0]) * nhip[-1][2]


func _cho_rong(p: Vector2) -> Vector3:
	return goc + rong_h * p.x + Vector3(0, p.y, 0)


## Vẽ một đốt (hoặc đầu) ở quãng s trên đường bay, chọn hình theo hướng thân; phần dưới mặt đất bị cắt.
func _ve_dot(ten: String, tam: String, dau: int, s: float, lop: float) -> Vector3:
	var p := duong.sample_baked(maxf(s, 0.0), true)
	var c := _cho_rong(p)
	if s < 0.0 or p.y < -1.6:
		_tat(ten)
		return c
	var v := duong.sample_baked(s + 0.12, true) - duong.sample_baked(maxf(s - 0.12, 0.0), true)
	var ngang := clampi(roundi((rad_to_deg(v.angle()) + 90.0) / 15.0), 0, 12)
	var xoay := clampi(roundi((rad_to_deg(atan2(-rong_h.z, absf(rong_h.x))) + 90.0) / 22.5), 0, 8)
	var h := _lop(ten, tam, dau * 117 + xoay * 13 + ngang, c + Vector3(0, 0, lop), Vector2(-1.0 if rong_h.x < -0.01 else 1.0, 0), 1.0, 0.28)
	h.material_override.set_shader_parameter("cat", Vector4(0, 1, 0, goc.y))
	return c


func _chay_rong(delta: float) -> void:
	var s := _quang()
	if s >= 0.0:
		var ha := 1 if t > moc[K_GOI] - 0.1 else 0
		var c := _ve_dot("dau", "kn_dan_rong_dau", ha, s, 0.16)
		for i in DOT:
			_ve_dot("dot%d" % i, "kn_dan_rong_than", CO_DOT[i], s - 0.3 - i * CACH_DOT, (DOT - i) * 0.006)
		_bong_rong(s)
		_huc(s, c)
	for i in ho.size():
		_ve_ho(i, s)
	_ve_vun(delta)
	for i in gai.size():
		_ve_gai(i)
	if t >= moc[K_GOI] and _mot_lan("goi"):
		_tieng_dan(0.3)
	if t >= moc[K_NEN] and _mot_lan("nen_dan"):
		_tieng_dan(0.2)


func _tieng_dan(rung: float) -> void:
	tran.hinh_dong("tho_dan_vong", 4, 4, 14, 96, 48, Vector2(48, 24), goc + Vector3(0, 0.05, -0.2), 30.0)
	tran.rung(rung)
	_den(goc + rong_h * 0.7 + Vector3(0, 1.4, 0.4), 3.0, 4.5, 0.2)


## Bóng rồng trên mặt đất, chỗ nào thân đang ở trên không.
func _bong_rong(s: float) -> void:
	for k in 7:
		var ten := "bong%d" % k
		if not hinh.has(ten):
			var b: Node3D = nguoi.get_node("BongChan").duplicate()
			b.top_level = true
			b.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
			add_child(b)
			hinh[ten] = b
		var q := s - k * 0.75
		var p := duong.sample_baked(maxf(q, 0.0), true)
		hinh[ten].visible = q > 0.0 and p.y > 0.25
		hinh[ten].global_position = goc + rong_h * p.x + Vector3(0, nguoi.get_node("BongChan").position.y, 0)


## Đầu và thân lao qua đâu thì húc văng ở đó, mỗi con một lần; tới chỗ nện thì đánh cả vùng.
func _huc(s: float, dau: Vector3) -> void:
	if nen_xong:
		return
	var xa_dau := (dau - goc).dot(rong_h)
	var ngang := Vector3(-rong_h.z, 0, rong_h.x)
	var thap := maxf(rong_h.z, 0.0)    # lao về phía máy quay: hất thấp để quái không bay ngang mặt nhân vật
	if s >= ho[-1].s:
		nen_xong = true
		_nen()
		return
	if t < moc[K_GOI]:
		return
	for q: Node3D in _quai():
		var w := _ao(q) - goc
		var doc := w.dot(rong_h)
		var le := w.dot(ngang)
		if da.has(q) or doc < 0.3 or doc > xa_dau + 0.9 or absf(le) > 1.25:
			continue
		da[q] = true
		var toi := (goc + rong_h * xa_nen - q.position) * Vector3(1, 0, 1)      # húc về phía chỗ sắp nện để cú cuối ăn cả đám
		_trung(q, 1.0, toi.normalized() * (minf(toi.length() * 2.6, 9.0) if toi.length() < 3.5 else minf(sqrt(70.0 * (toi.length() - 1.2)), 17.0)) + ngang * signf(le) * 0.6, false, 8.0 - 4.0 * thap)
		q.troi_chan(1.2)               # choáng, không đánh lén được lúc đang gảy
		tran.rung(0.25)
		_dung_hinh(0.035)


func _nen() -> void:
	var cho_nen := goc + rong_h * xa_nen
	var trung := false
	var thap := maxf(rong_h.z, 0.0)
	for q: Node3D in _quai():
		var w := (q.position - cho_nen) * Vector3(1, 0, 1)
		if w.length() < R_NEN or (da.has(q) and w.length() < R_NEN + 3.0):      # rồng húc trúng rồi thì cú nện cũng ăn
			trung = _trung(q, 3.0, (w.normalized() if w.length() > 0.2 else rong_h) * 9.0, true, 9.0 - 3.5 * thap) or trung
	tran.rung(0.85)
	tran.vong_chan_tho(cho_nen)
	for k in 5:
		var g := TAU * k / 5.0
		tran.bui(cho_nen + Vector3(cos(g) * 1.5, 0, sin(g) * 1.2))
	_den(cho_nen + Vector3(0, 1.0, 0.6), 4.0, 8.0, 0.45)
	_vang_da(cho_nen, 12, 7.5)
	for k in 9:                        # gai bật lên quanh hố
		var g := TAU * k / 9.0 + 0.2
		gai.append({"p": cho_nen + Vector3(cos(g) * 1.75, 0, sin(g) * 1.35), "k": (k * 2) % 3, "ben": -1.0 if cos(g) < 0.0 else 1.0, "tre": 0.02 * (k % 4), "luc": t})
	if trung:
		_dung_hinh(0.09)


## Hố đất: vỡ ra khi đầu rồng chui qua, lấp dần khi cả thân đã đi hết.
func _ve_ho(i: int, s: float) -> void:
	var h: Dictionary = ho[i]
	var p: Vector3 = goc + rong_h * float(h.x)
	if h.luc < 0.0:
		if s < h.s - 0.5:
			return
		h.luc = t
		if not h.nen:
			tran.rung(0.2)
			tran.bui(p)
			_vang_da(p, 4, 4.5)
	var v: float = t - h.luc
	var con := clampf((2.0 - v if h.nen else 1.5 - v) / 0.4, 0.0, 1.0)
	for ten: String in ["nut%d", "mepa%d", "mepb%d"]:
		if con <= 0.0:
			_tat(ten % i)
	if con <= 0.0:
		return
	_mo(_lop("nut%d" % i, "kn_dan_nut", mini(3 if h.nen else 1, int(v / 0.03)), p + Vector3(0, 0.02, -0.1), Vector2.RIGHT, 1.0, 0.45), con)
	var len := clampf(v / 0.07, 0.0, 1.0)
	for k in 2:
		var z := -0.45 if k == 0 else 0.45      # nửa sau nằm sau thân rồng, nửa trước che chân thân rồng
		var m := _lop(("mepa%d" if k == 0 else "mepb%d") % i, "kn_dan_mep", k, p + Vector3(0, z * SAU - 0.25 * (1.0 - len), z), Vector2.RIGHT, 1.0, 0.2)
		_mo(m, con)


## Gai trồi từ dưới đất lên (phần dưới mặt đất bị cắt), giữ một lúc rồi rút xuống.
func _ve_gai(i: int) -> void:
	var b: Dictionary = gai[i]
	var u: float = t - b.luc - b.tre
	if u < 0.0 or u > 1.25:
		_tat("gai%d" % i)
		return
	var len := 1.0 - pow(1.0 - clampf(u / 0.09, 0.0, 1.0), 3.0) - 0.08 * clampf((u - 0.09) / 0.1, 0.0, 1.0)
	len -= pow(clampf((u - 0.85) / 0.4, 0.0, 1.0), 2.0)
	var cao := 72 * 0.4 * NY
	var h := _lop("gai%d" % i, "kn_dan_gai", b.k, b.p + Vector3(0, cao - 2.0 * (1.0 - len), 0), Vector2(b.ben, 0), 1.0, 0.25)
	h.material_override.set_shader_parameter("cat", Vector4(0, 1, 0, goc.y))


## r: đá bật lên từ vòng tròn bán kính mấy mét (rộng thì không văng ngang mặt người đứng giữa).
func _vang_da(p: Vector3, so_hon: int, manh: float, r := 0.5) -> void:
	for k in so_hon:
		var g := TAU * (k + randf() * 0.6) / so_hon
		vun.append({"p": p + Vector3(cos(g) * r, 0.2, sin(g) * r * 0.8), "v": Vector3(cos(g) * manh * randf_range(0.35, 0.7), manh * randf_range(0.7, 1.15), sin(g) * manh * 0.4), "k": k % 5, "luc": t, "ten": "vun%d" % vun.size()})


func _ve_vun(delta: float) -> void:
	for b: Dictionary in vun:
		var u: float = t - b.luc
		if u > 0.75:
			_tat(b.ten)
			continue
		b.v.y -= 22.0 * delta
		b.p += b.v * delta
		if b.p.y < goc.y + 0.15 and b.v.y < 0.0:
			b.p.y = goc.y + 0.15
			b.v = Vector3(b.v.x * 0.5, -b.v.y * 0.3, b.v.z * 0.5)
		if b.has("tam"):
			_mo(_lop(b.ten, b.tam, b.k, b.p, Vector2(1 if int(u * 16.0 + b.k) % 2 else -1, 0), 1.0, 0.35), (0.75 - u) / 0.25)
		else:
			_mo(_lop(b.ten, "kn_dan_da", b.k, b.p, Vector2.RIGHT, 0.6, 0.25), (0.75 - u) / 0.25)


# ---------------------------------------------------------------- chiêu 3: Long Quy Trấn Địa

func _vao_quy() -> void:
	tam_khien = goc
	goc_quy = goc
	mat_quy = mat
	ben_quy = ben
	nguoi.ho_the = self                # che từ lúc giơ tay


func _exit_tree() -> void:
	_tha_quai()
	_bo_che()


func _bo_che() -> void:
	if is_instance_valid(nguoi) and nguoi.ho_the == self:
		nguoi.ho_the = null


func _chay_quy(delta: float) -> void:
	var het_goi: float = moc[K_CUOI]
	var chet: bool = nguoi.trang_thai == nguoi.CHET
	if t_ket < 0.0:                    # gọi Long Quy, rồi khiên bay quanh
		khung = mini(khung, K_CUOI - 1)
		xong = t >= het_goi
		_ve_quy(t, 0.0, 1.05, 0)
		_ve_nut_nho(t)
		if t >= tc and _mot_lan("tach"):
			tran.rung(0.35)
			for k in 2:
				_den(goc + Vector3(-2.6 + 5.2 * k, 0.9, 0.6), 2.5, 3.2, 0.35)
			tran.hinh_dong("tho_dan_vong", 4, 4, 14, 96, 48, Vector2(48, 24), goc + Vector3(0, 0.05, -0.2), 30.0)
		if t >= tc:
			tam_khien = _cho_nguoi()
			_vong_khien(delta)
		if chet and t > tc:            # gục: khiên rơi vỡ, không nổ
			_bo_che()
			_vo_het()
			t_ket = t
			da_dam = true
		elif t >= tc + GIU:
			_bat_dau_dam()
	else:
		_chay_dam(delta, t - t_ket)
	_ve_vun(delta)


func _bat_dau_dam() -> void:
	t_ket = t
	xong = false
	goc = _cho_nguoi()
	goc_quy = goc
	tam_khien = goc
	mat_quy = nguoi.huong
	ben_quy = (1.0 if nguoi.hinh.flip_h else -1.0) if mat_quy == "trai" else 1.0
	_the_cuoi()


## Đứng yên thì nhân vật quạt đàn theo cú cuối; đang đi, đang đánh thì cứ để người chơi làm tiếp.
func _the_cuoi() -> void:
	if nguoi.trang_thai == nguoi.THUONG and not nguoi.cuoi and nguoi.bo_hinh == "tho_dan_nam" and nguoi.cho_bam == "" and nguoi._doc_phim() == Vector2.ZERO:
		var k: Dictionary = bang[so]
		nguoi._doi(nguoi.KY_NANG)
		nguoi._gan_tam("tho_dan_nam_kn%d" % (so + 1), k.cot, k.mot * 3, k.chan - k.cao * 0.5)
		nguoi.chieu_nay = self
		if "cao_kn" in nguoi:
			nguoi.cao_kn = nguoi.hinh_danh.position.y
		khung = K_CUOI
		nguoi._khung_kn()


func _chay_dam(delta: float, w: float) -> void:
	khung = K_CUOI
	while khung < gio.size() - 1 and w >= moc[khung + 1] - moc[K_CUOI]:
		khung += 1
	xong = w >= tong - moc[K_CUOI] or (da_dam and not da.has("dam"))
	roi = true
	van = Vector3.ZERO
	if da_dam and not da.has("dam"):   # chết giữa chừng: Long Quy lặn nốt, chờ đá vụn rơi hết
		_ve_quy(t, 0.0, 1.05, 0)
		_ve_nut_nho(t)
		if w > 0.9 and t > 2.0:
			queue_free()
		return
	_ve_quy(w, LAY_DA, 1.5, 1)
	if w < LAY_DA:
		_vong_khien(delta)
		if _mot_lan("troi"):
			tran.rung(0.25)
			_vang_da(goc_quy, 6, 4.5, 1.9)
		return
	var v := w - LAY_DA
	if _mot_lan("dam"):
		_dam_dat()
	_ve_dat(v)
	_khien_bay(v)
	for i in gai.size():
		_ve_gai(i)
	if v > 2.4:
		queue_free()


## Long Quy trồi lên sau lưng, làm động tác, rồi lặn. w: giờ tính từ lúc gọi; dam: giờ chân chạm đất; con: lúc bắt đầu lặn; kieu 1 = nhổm rồi dậm.
func _ve_quy(w: float, dam: float, con: float, kieu: int) -> void:
	var len := 1.0 - pow(1.0 - clampf((w - (0.0 if kieu else 0.1)) / (0.2 if kieu else 0.32), 0.0, 1.0), 3.0)
	len -= pow(clampf((w - con) / 0.35, 0.0, 1.0), 2.0)
	if len <= 0.0:
		_tat("quy")
		return
	var k := 0
	if kieu:
		var v := w - dam
		if v < -0.06:
			k = clampi(int((w - 0.14) / 0.07), 0, 3)
		elif v < 0.0:
			k = 1                          # đang bổ xuống
		else:
			k = 4 if v < 0.09 else 5 if v < 0.62 else 6 if v < 0.76 else 0
	var cao: float = (DAY_QUY[mat_quy] - 140.0) * NY
	var lac := Vector3.ZERO
	if len < 1.0 or (kieu and w - dam > 0.0 and w - dam < 0.3):
		lac.x = NX * (1.0 if int(t * 40.0) % 2 else -1.0)
	var p := goc_quy + lac + Vector3((11.0 - 10.0) * ben_quy * NX, cao - 5.6 * (1.0 - len), -LUI)
	var h := _lop("quy", "kn_dan_long_quy", ["trai", "xuong", "len"].find(mat_quy) * 7 + k, p, Vector2(ben_quy, 0), 1.0, 0.3)
	h.material_override.set_shader_parameter("cat", Vector4(0, 1, 0, goc.y))


## Hình nằm trên mặt đất: lui lớn để shader ép độ sâu đúng xuống nền, không che người và quái đứng phía sau.
func _nam(ten: String, tam: String, k: int, p: Vector3, phat: float) -> Sprite3D:
	var s := _lop(ten, tam, k, p + Vector3(0, 0.02, 0), Vector2.RIGHT, 1.0, phat)
	s.material_override.set_shader_parameter("lui", 3.0)
	return s


func _ve_nut_nho(w: float) -> void:
	if w < 0.1 or w > 2.0:
		_tat("dat0")
		return
	if _mot_lan("nut"):
		tran.rung(0.3)
		tran.bui(goc + Vector3(-1.2, 0, 0))
		tran.bui(goc + Vector3(1.2, 0, 0))
		_vang_da(goc, 8, 5.0, 1.9)
	_mo(_nam("dat0", "kn_dan_nut_to", mini(1, int((w - 0.1) / 0.05)), goc, 0.45), (2.0 - w) / 0.5)


func _ve_khien(i: int, p: Vector3, a: float, phat: float) -> void:
	var ten := "khien%d" % i
	var moi := not hinh.has(ten)
	var s := _lop(ten, "kn_dan_khien", posmod(roundi((180.0 - rad_to_deg(a)) / 15.0), 24), p, Vector2.RIGHT, 1.0, 0.3)
	s.material_override.set_shader_parameter("phat", phat)
	var bong := "bk%d" % i
	if moi:                            # khiên bám theo người nên nội suy cùng nhịp với người, khỏi rung
		var b: Node3D = nguoi.get_node("BongChan").duplicate()
		b.top_level = true
		b.visible = true
		add_child(b)
		hinh[bong] = b
	hinh[bong].visible = true
	hinh[bong].global_position = Vector3(p.x, goc.y + nguoi.get_node("BongChan").position.y, p.z)
	if moi:
		s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_INHERIT
		s.reset_physics_interpolation()
		hinh[bong].reset_physics_interpolation()


## Vòng khiên quanh người: bung ra từ mai, xoay đều, sắp hết giờ thì xoay nhanh và rực dần, lúc lấy đà thì bốc lên.
func _vong_khien(delta: float) -> void:
	var w := t - tc
	var gap := clampf((w - GIU + 1.0) / 1.0, 0.0, 1.0)
	xoay_khien += delta * lerpf(2.6, 6.5, gap)
	var no := 1.0 - pow(1.0 - clampf(w / 0.32, 0.0, 1.0), 3.0)
	var boc := smoothstep(0.0, 0.3, t - t_ket) if t_ket >= 0.0 else 0.0
	for i in SO_KHIEN:
		var a := xoay_khien + TAU * i / SO_KHIEN
		var r := R_KHIEN * lerpf(0.55, 1.0, no) 
		var cao := lerpf(2.3, CAO_KHIEN, no) + sin(t * 4.0 + i * 1.6) * 0.05 + 0.45 * boc
		var sang := clampf(1.0 - (t - float(loe.get(i, -9.0))) / 0.22, 0.0, 1.0)
		var nhip_sang := gap * (0.5 + 0.5 * sin(t * 22.0)) * 0.45 + 0.4 * boc
		_ve_khien(i, tam_khien + Vector3(cos(a) * r, cao, sin(a) * r), a, clampf(0.3 + nhip_sang + 0.7 * sang, 0.0, 1.0))
	if no < 0.6 or t_ket >= 0.0:
		return
	for q: Node3D in _quai():          # khiên quét trúng: hất ra, mỗi con 0,7 giây một lần
		var v := (q.position - tam_khien) * Vector3(1, 0, 1)
		if absf(v.length() - R_KHIEN) > 0.7 or t < float(cham_khien.get(q, -1.0)):
			continue
		var i := _khien_gan(v)
		var a := xoay_khien + TAU * i / SO_KHIEN
		if v.distance_to(Vector3(cos(a), 0, sin(a)) * R_KHIEN) > 0.95:
			continue
		cham_khien[q] = t + 0.7
		loe[i] = t
		_trung(q, 0.35, v.normalized() * 7.5)


func _khien_gan(v: Vector3) -> int:
	return posmod(roundi((atan2(v.z, v.x) - xoay_khien) / (TAU / SO_KHIEN)), SO_KHIEN)


## Nhân vật gọi khi trúng đòn lúc còn khiên: trả về phần sát thương lọt qua, và dội lại con vừa đánh.
func khien_do(luong: float, ai: Node3D) -> float:
	var v := Vector3.ZERO
	if ai != null and is_instance_valid(ai):
		v = (ai.position - tam_khien) * Vector3(1, 0, 1)
		_doi_don.call_deferred(ai)
	var i := _khien_gan(v if v.length() > 0.05 else huong)
	loe[i] = t
	tran.rung(0.15)
	_den(tam_khien + v.normalized() * 1.2 + Vector3(0, 1.2, 0.4), 2.5, 3.0, 0.18)
	return luong * DO_BOT


func _doi_don(ai: Node3D) -> void:
	if is_instance_valid(ai) and ai.con_song():
		var v := (ai.position - tam_khien) * Vector3(1, 0, 1)
		_trung(ai, 0.8, (v.normalized() if v.length() > 0.05 else huong) * 11.0, true)
		cham_khien[ai] = t + 0.5


func _dam_dat() -> void:
	da_dam = true
	_bo_che()
	goc_ban = xoay_khien
	var trung := false
	for q: Node3D in _quai():
		var w := (q.position - goc_quy) * Vector3(1, 0, 1)
		if w.length() < R_DAM:
			var n := w.normalized() if w.length() > 0.2 else huong
			trung = _trung(q, 3.4, n * 9.0, true, 8.5 - 4.5 * maxf(n.z, 0.0)) or trung      # con đứng phía dưới màn hình hất thấp, khỏi bay ngang mặt
			ban_trung[q] = true        # đã ăn cú dậm (tính luôn phần khiên) thì khiên không đánh lại
	tran.rung(1.0)
	for k in 6:
		var g := TAU * k / 6.0
		tran.bui(goc_quy + Vector3(cos(g) * 2.2, 0, sin(g) * 1.8))
	for k in 2:                        # đèn đặt hai bên, xa người, để mặt không bị cháy sáng
		_den(goc_quy + Vector3(-3.6 + 7.2 * k, 0.9, 0.8), 3.5, 4.0, 0.5)
	_vang_da(goc_quy, 16, 8.0, 2.6)
	for k in 14:                       # vòng gai; chừa phía trước mặt để không che người
		var g := TAU * k / 14.0 + 0.11
		if sin(g) < -0.75 or absf(cos(g)) < 0.32:
			continue
		gai.append({"p": goc_quy + Vector3(cos(g) * 3.1, 0, sin(g) * 2.7), "k": (k * 2) % 3, "ben": -1.0 if cos(g) < 0.0 else 1.0, "tre": 0.05 + 0.02 * (k % 3), "luc": t})
	if trung:
		_dung_hinh(0.09)


## Đất nát và ba lớp sóng chấn.
func _ve_dat(v: float) -> void:
	_mo(_nam("dat1", "kn_dan_nut_to", mini(3, int(v / 0.03)), goc_quy, 0.45), (2.3 - v) / 0.6)
	for k in 3:
		var u := (v - k * 0.11) / 0.42
		if u < 0.0 or u >= 1.0:
			_tat("song%d" % k)
		else:
			_mo(_nam("song%d" % k, "kn_dan_song", mini(9, int(u * 10.0)), goc_quy, 1.0), (1.0 - u) / 0.25)


## Tám khiên bắn thẳng ra theo hướng đang đứng trên vòng, trúng con nào hất con đó, hết tầm thì vỡ.
func _khien_bay(v: float) -> void:
	for i in SO_KHIEN:
		var ten := "khien%d" % i
		var a := goc_ban + TAU * i / SO_KHIEN
		var n := Vector3(cos(a), 0, sin(a))
		var u := clampf(v / 0.4, 0.0, 1.0)
		var xa_ := R_KHIEN + TAM_KHIEN * (1.0 - (1.0 - u) * (1.0 - u) * 0.35 - (1.0 - u) * 0.65)
		var p := tam_khien + n * xa_ + Vector3(0, lerpf(CAO_KHIEN + 0.45, 0.9, minf(u * 2.0, 1.0)), 0)
		if u >= 1.0:
			_vo_khien(i, p)
			var x := v - 0.4
			if x < 0.36:
				_mo(_lop("vo%d" % i, "kn_dan_vo", mini(6, int(x / 0.045)), p + Vector3(0, -2.0 * x * x, 0.1), Vector2(1 if i % 2 else -1, 0), 1.0, 0.7), (0.36 - x) / 0.14)
			else:
				_tat("vo%d" % i)
			continue
		_ve_khien(i, p, a, 0.65)
		# vệt sáng dài dần theo quãng đã bay: đuôi vệt không bao giờ chạm tới người
		var dai := minf(1.5, (xa_ * Vector2(n.x / NX, n.z * SAU / NY).length() - 45.0 - 25.0 * maxf(n.z, 0.0)) / 96.0)
		if dai > 0.35:
			_lop("vetk%d" % i, "kn_dan_vet", (int(t * 24.0) + i) % 3, p + Vector3(0, 0, -0.06), _man(n), dai, 1.1, -48.0)
		for q: Node3D in _quai():
			var w := (q.position - p) * Vector3(1, 0, 1)
			if w.length() > 1.05 or ban_trung.has(q):
				continue
			ban_trung[q] = true
			_trung(q, 1.0, n * 8.0, true, 4.0 if n.z < 0.5 else 2.0)
			tran.rung(0.2)


func _vo_khien(i: int, p: Vector3) -> void:
	if not _mot_lan("vo_khien%d" % i):
		return
	_tat("khien%d" % i)
	_tat("bk%d" % i)
	_tat("vetk%d" % i)
	_vang_da(MatCao.san(p), 3, 4.0)


func _vo_het() -> void:
	for i in SO_KHIEN:
		if hinh.has("khien%d" % i):
			_vo_khien(i, hinh["khien%d" % i].position)


# ---------------------------------------------------------------- chiêu 4: Thiên La Kỳ Trận

func _vao_co() -> void:
	var h := huong
	var cach := 6.0
	var dong := _cho_dong()            # trải bàn cờ dưới chỗ đông quái nhất phía trước
	if dong != Vector3.ZERO:
		h = dong.normalized()
		cach = dong.length()
	cach = minf(cach, 9.5)
	tam_co = goc + h * cach
	goc_quy = tam_co                   # đất nát và sóng chấn (_ve_dat) nổ quanh tâm bàn
	ban = ShaderMaterial.new()
	ban.shader = BAN_CO
	ban.set_shader_parameter("o_px", Vector2(O_CO / NX, O_CO * SAU / NY))
	var tam := PlaneMesh.new()
	tam.size = Vector2.ONE * 12.8 * O_CO
	_luoi(tam, ban, tam_co + Vector3(0, 0.062, 0))


func _luoi(m: Mesh, vl: ShaderMaterial, p: Vector3) -> MeshInstance3D:
	var n := MeshInstance3D.new()
	n.mesh = m
	n.material_override = vl
	n.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	n.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	n.top_level = true
	add_child(n)
	n.global_position = p
	return n


func _dat_ban(ten: String, gia_tri: float) -> void:
	ban.set_shader_parameter(ten, gia_tri)


func _chay_co(delta: float) -> void:
	var w := t - tc                    # giờ tính từ tiếng đàn gọi quân cờ nện xuống
	if w < T_AD - (moc[K_CUOI + 2] - moc[K_CUOI]) - 0.07:
		khung = mini(khung, K_CUOI - 1)
		xong = t >= moc[K_CUOI]
	else:
		if _mot_lan("the_cuoi"):
			t_ket = t
			_the_cuoi()
		khung = K_CUOI
		while khung < gio.size() - 1 and t - t_ket >= moc[khung + 1] - moc[K_CUOI]:
			khung += 1
		xong = t - t_ket >= tong - moc[K_CUOI]
		roi = true
	_dat_ban("xa", 9.5 * (1.0 - pow(1.0 - clampf((t - 0.06) / 0.5, 0.0, 1.0), 2.0)))
	if t >= 0.06 and _mot_lan("ban"):
		tran.hinh_dong("tho_dan_vong", 4, 4, 14, 96, 48, Vector2(48, 24), goc + Vector3(0, 0.05, -0.2), 30.0)
		tran.rung(0.12)
	var v := w - T_AD
	if v < 0.0:
		for i in 8:
			_ve_quan(i, w)
		_nhot_quai(delta, w)
		_ve_vach(w)
	elif _mot_lan("ad"):
		_ad_nen()
	_ve_am_duong(w)
	_ve_cot()
	_ve_vun(delta)
	# ánh sáng chạy trên đường kẻ
	if v < 0.0:
		_dat_ban("song", fmod(maxf(w - T_KHOA, 0.0), 0.8) * 11.0 if w > T_KHOA else -9.0)
		_dat_ban("loe", clampf(1.0 - absf(w - T_KHOA) / 0.2, 0.0, 1.0) * 0.6)
		return
	_ve_dat(v)
	_dat_ban("song", v * 22.0)
	_dat_ban("loe", clampf(1.0 - v / 0.5, 0.0, 1.0))
	_dat_ban("mo", clampf((1.5 - v) / 0.7, 0.0, 1.0))
	for i in gai.size():
		_ve_gai(i)
	if v > 2.4:
		queue_free()


## Chỗ quân cờ i lúc đã nằm trên bàn; lúc ép thì xoáy ốc vào tâm.
func _cho_quan(i: int, w: float) -> Vector3:
	var p: Vector2 = VI_TRI[i] * O_CO
	var u := clampf((w - T_EP) / (T_AD - T_EP - 0.1), 0.0, 1.0)
	if u > 0.0:
		p = p.normalized().rotated(4.2 * u * u) * lerpf(p.length(), 1.75, smoothstep(0.0, 0.85, u))
	return tam_co + Vector3(p.x, 0, p.y)


func _ve_quan(i: int, w: float) -> void:
	var ten := "co%d" % i
	var cham_dat: float = 0.035 * THU_TU[i] - 0.03
	var u := (w - cham_dat) / GIO_ROI_CO + 1.0
	if u < 0.0:
		return
	var p := _cho_quan(i, w)
	var ben_roi := ben if mat == "trai" else (1.0 if VI_TRI[i].x >= 0.0 else -1.0)
	if u < 1.0:                        # rơi chéo từ phía ngoài vào, không ngang qua mặt người
		var tu := Vector3(5.5 * ben_roi, 2.6, 0) if mat == "xuong" else Vector3(3.0 * ben_roi, 7.0, 0)
		var con := 1.0 - pow(u, 1.5)
		var q := p + tu * con
		_ve_co(ten, i, q)
		var s := _lop("lua%d" % i, "kn_dan_lua", (int(t * 24.0) + i) % 3, q + Vector3(0, 0.45, -0.03), _man(-tu), 1.0, 1.0, -46.0)
		s.material_override.set_shader_parameter("cat", Vector4(0, 1, 0, goc.y))
		return
	if _mot_lan("cham%d" % i):
		_quan_cham(i, p)
	var v := w - cham_dat
	var nay := absf(sin(v * 16.0)) * 0.22 * exp(-v * 11.0)      # nảy nhẹ một cái
	var ep := clampf((w - T_EP) / 0.3, 0.0, 1.0)
	_ve_co(ten, i, p + Vector3(0, nay + 0.25 * ep, 0))
	hinh[ten].material_override.set_shader_parameter("phat", 0.35 + 0.3 * clampf(1.0 - v / 0.25, 0.0, 1.0) + 0.25 * ep)
	var x := v
	if x < 1.6:
		_mo(_nam("nutco%d" % i, "kn_dan_nut", mini(2, int(x / 0.03)), _cho_quan(i, 0.0), 0.35), (1.6 - x) / 0.5)
	else:
		_tat("nutco%d" % i)


func _ve_co(ten: String, i: int, p: Vector3) -> void:
	_lop(ten, "kn_dan_co", i % 2, p + Vector3(0, 12.0 * NY + 0.8 * SAU, 0.8), Vector2.RIGHT, 1.0, 0.35)      # nhô ra trước vách sáng
	if not hinh.has("b" + ten):
		var b: Node3D = nguoi.get_node("BongChan").duplicate()
		b.top_level = true
		b.visible = true
		b.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
		add_child(b)
		hinh["b" + ten] = b
	hinh["b" + ten].global_position = Vector3(p.x, goc.y + nguoi.get_node("BongChan").position.y, p.z)


func _quan_cham(i: int, p: Vector3) -> void:
	_tat("lua%d" % i)
	tran.rung(0.3)
	if i % 2 == 0:
		tran.bui(p)
	_vang_da(p, 3, 4.0, 0.7)
	_phut(p, 2.6, 0.5, 0.3)
	for q: Node3D in _quai():
		var x := (q.position - p) * Vector3(1, 0, 1)
		if x.length() < 1.3 and not da.has(q):
			da[q] = true
			var vao := (tam_co - q.position) * Vector3(1, 0, 1)      # hất vào trong bàn
			_trung(q, 0.8, (vao.normalized() if vao.length() > 0.1 else huong) * 5.0)


## Quái to không bị nhốt, không bị kéo (quai.gd: LOAI có trum = true).
func _giu_duoc(q: Node3D) -> bool:
	return not q.so.has("nang")


## Vách khép: ai trong tầm bị kéo vào; không ra khỏi vòng được. Lúc ép thì bị cuốn vào tâm, đứng chịu.
func _nhot_quai(delta: float, w: float) -> void:
	if w < T_KHOA:
		return
	for q in nhot.keys():
		if not is_instance_valid(q):
			nhot.erase(q)
	if _mot_lan("khoa"):
		tran.rung(0.4)
		for k in 2:
			_den(tam_co + Vector3(-3.4 + 6.8 * k, 1.0, 0.6), 2.5, 4.0, 0.35)
	var dau := w < T_KHOA + 0.15
	var u := clampf((w - T_EP) / (T_AD - T_EP - 0.15), 0.0, 1.0)
	var r := lerpf(R_NHOT, 1.4, smoothstep(0.0, 0.9, u))
	for q: Node3D in _quai():
		var x := (q.position - tam_co) * Vector3(1, 0, 1)
		if not nhot.has(q):
			if not _giu_duoc(q) or (_lech_don(q, tam_co).length() if dau else x.length()) > (HUT if dau else 3.2):
				continue
			nhot[q] = q.collision_mask
			q.collision_mask &= ~4      # bị gom sát nhau thì đừng đẩy văng nhau
			if not da.has(q):
				_trung(q, 0.8, Vector3.ZERO)
			q.troi_chan(0.35)
		if u > 0.0:                    # mỗi con một chỗ trên vòng nhỏ quanh tâm, không dồn đống
			q.troi_chan(0.12)
			var g: float = TAU * nhot.keys().find(q) / nhot.size() + 0.6 + 2.5 * u * u
			x = x.move_toward(Vector3(cos(g), 0, sin(g)) * (1.35 if nhot.size() > 1 else 0.2), 9.0 * delta)
			if u > 0.5 and _mot_lan("ep%d" % q.get_instance_id()):
				_trung(q, 0.6, Vector3.ZERO)
		else:
			for b: Node3D in nhot:     # đang đi trong vòng thì nhường chỗ nhau
				if b != q and is_instance_valid(b) and b.con_song():
					var e := (q.position - b.position) * Vector3(1, 0, 1)
					if e.length() < 0.9:
						x += (e.normalized() if e.length() > 0.02 else Vector3(cos(q.get_instance_id()), 0, sin(q.get_instance_id()))) * 1.6 * delta
		if x.length() > r:
			x = x.normalized() * maxf(r, x.length() - 11.0 * delta)
		q.position = Vector3(tam_co.x + x.x, q.position.y, tam_co.z + x.z)


## Trả lại va chạm cho quái đã bị nhốt.
func _tha_quai() -> void:
	for q in nhot:
		if is_instance_valid(q) and q.collision_mask != nhot[q]:
			q.collision_mask = nhot[q]


func _ve_vach(w: float) -> void:
	var u := w - T_KHOA + 0.08
	if u < 0.0:
		return
	if nut_vach == null:
		vach = ShaderMaterial.new()
		vach.shader = VACH
		var st := SurfaceTool.new()
		st.begin(Mesh.PRIMITIVE_TRIANGLES)
		var doc := 0.0
		for i in 8:
			var a: Vector2 = VI_TRI[i] * O_CO
			var b: Vector2 = VI_TRI[(i + 1) % 8] * O_CO
			var dai := a.distance_to(b)
			var dam := 1.0 if a.y + b.y < 0.0 else 0.32      # vách phía trước mờ hơn cho thấy quái bên trong
			for g: Vector2 in [Vector2(0, 0), Vector2(1, 0), Vector2(1, 1), Vector2(0, 0), Vector2(1, 1), Vector2(0, 1)]:
				var q := a.lerp(b, g.x)
				st.set_color(Color(1, 1, 1, dam))
				st.set_uv(Vector2(doc + dai * g.x, g.y))
				st.add_vertex(Vector3(q.x, g.y * 46.0 * NY, q.y))
			doc += dai
		nut_vach = _luoi(st.commit(), vach, tam_co + Vector3(0, 0.05, 0))
	var cho_q := PackedVector3Array()
	for i in 8:
		var p := _cho_quan(i, w)
		cho_q.append(p)
	vach.set_shader_parameter("quan", cho_q)
	var tat := clampf((w - T_EP) / 0.25, 0.0, 1.0)
	nut_vach.visible = tat < 1.0
	vach.set_shader_parameter("len", 1.0 - pow(1.0 - clampf(u / 0.18, 0.0, 1.0), 3.0))
	vach.set_shader_parameter("mo", 1.0 - tat)
	vach.set_shader_parameter("loe", clampf(1.0 - u / 0.35, 0.0, 1.0))
	_dat_ban("vong", clampf(u / 0.08, 0.0, 1.0) * (1.0 - tat))


## Cột sáng phụt lên từ mặt bàn ở p, sau tre giây.
func _phut(p: Vector3, cao: float, rong: float, dai: float, tre := 0.0) -> void:
	var vl := ShaderMaterial.new()
	vl.shader = VACH
	vl.set_shader_parameter("cot", 1.0)
	vl.set_shader_parameter("cao_px", cao / NY)
	vl.set_shader_parameter("rong_px", rong / NX)
	var m := QuadMesh.new()
	m.size = Vector2(rong, cao)
	m.flip_faces = false
	var n := _luoi(m, vl, p + Vector3(0, cao * 0.5, -0.05))
	n.scale.y = -1.0                   # UV của QuadMesh có 0 ở trên
	n.visible = false
	cot.append({"n": n, "vl": vl, "luc": t + tre, "dai": dai})


func _ve_cot() -> void:
	for b: Dictionary in cot:
		var u: float = (t - b.luc) / b.dai
		b.n.visible = u >= 0.0 and u < 1.0
		b.vl.set_shader_parameter("len", 1.0 - pow(1.0 - clampf(u / 0.25, 0.0, 1.0), 2.0))
		b.vl.set_shader_parameter("mo", clampf((1.0 - u) / 0.5, 0.0, 1.0))


## Quân Âm Dương: hiện trên cao, nhấc lên lấy đà, nện xuống, nằm một nhịp rồi vỡ tan.
func _ve_am_duong(w: float) -> void:
	var v := w - T_AD
	var hien := clampf((w - T_EP + 0.1) / 0.28, 0.0, 1.0)
	if hien <= 0.0 or v > 0.95:
		_tat("ad")
		_dat_ban("xoay_mo", 0.0)
		_dat_ban("bong", 0.0)
		return
	# người đứng ngay sau bàn cờ (đánh xuống): quân cờ treo cao SAU LƯNG người như vầng sáng, không bao giờ che mặt, che đàn
	var x := nguoi.position - tam_co
	var chan := -x.z * SAU / NY        # chân người cao hơn tâm bàn mấy điểm ảnh trên màn hình
	var gan := absf(x.x) < 3.8 and chan > -45.0 and chan < 200.0
	if v < -0.1:
		var muon := maxf(96.0, chan + 66.0) if gan else 96.0
		treo_ad = muon if treo_ad < 0.0 else lerpf(treo_ad, muon, 0.12)
	var treo := treo_ad
	var cao := treo + 60.0 * pow(1.0 - hien, 2.0) + 16.0 * smoothstep(T_AD - 0.4, T_AD - 0.12, w)
	var goc_xoay := (w - T_EP) * 260.0
	if v > -0.1:
		cao = lerpf(treo + 16.0, 12.0, pow(clampf((v + 0.1) / 0.1, 0.0, 1.0), 1.6))
		goc_xoay = (T_AD - 0.1 - T_EP) * 260.0
	var k := posmod(int(goc_xoay / 15.0), 24) + (24 if v > -0.04 else 0)
	var lac := NX * 1.5 * (1.0 if int(t * 40.0) % 2 else -1.0) if v >= 0.0 and v < 0.2 else 0.0
	var phat := 0.4 + 0.5 * clampf(1.0 - absf(v) / 0.25, 0.0, 1.0)
	var con := hien if v < 0.0 else (0.95 - v) / 0.35
	var z := x.z - 0.4 if gan and x.z < 1.4 and chan < cao + 62.0 and chan + 80.0 > cao - 62.0 else 1.0      # lớp trước / sau, trên màn hình vẫn đúng chỗ
	var s := _lop("ad", "kn_dan_am_duong", k, tam_co + Vector3(lac, cao * NY + z * SAU, z), Vector2.RIGHT, 1.0, 0.4)
	s.material_override.set_shader_parameter("phat", phat)
	_mo(s, con)
	if v > 0.55 and _mot_lan("ad_vo"):
		tran.rung(0.2)
		_vang_manh(tam_co, 14, 6.5, 1.6)
	var ep := clampf((w - T_EP) / (T_AD - T_EP), 0.0, 1.0)
	_dat_ban("xoay", 5.5 * ep * ep + 2.0 * ep - 1.0)
	_dat_ban("xoay_r", lerpf(5.6, 3.6, ep))
	_dat_ban("xoay_mo", clampf(ep / 0.15, 0.0, 1.0) if v < 0.0 else 0.0)
	_dat_ban("bong", lerpf(1.6, 2.9, hien) if v < 0.0 else 0.0)


func _ad_nen() -> void:
	var trung := false
	for i in 8:                        # 8 quân cờ vỡ bắn ra
		var p := _cho_quan(i, T_AD)
		_tat("co%d" % i)
		_tat("bco%d" % i)
		_tat("lua%d" % i)
		_tat("nutco%d" % i)
		_vang_manh(p + (p - tam_co) * 0.5, 3, 6.0, 0.4, i % 2)
	if nut_vach:
		nut_vach.visible = false
	_dat_ban("vong", 0.0)
	_tha_quai()
	var gan := (goc - tam_co).normalized()
	for q: Node3D in _quai():
		var x := (q.position - tam_co) * Vector3(1, 0, 1)
		if x.length() > R_AD and not nhot.has(q):
			continue
		var n := x.normalized() if x.length() > 0.15 else -gan
		var ve_nguoi := maxf(n.dot(gan), 0.0)      # văng về phía người thì nhẹ và thấp, khỏi bay ngang mặt
		q.troi = 0.0
		trung = _trung(q, 4.4, n * 11.0 * (1.0 - 0.6 * ve_nguoi), true, (5.0 if mat == "xuong" else 9.0) * (1.0 - 0.4 * ve_nguoi)) or trung
	tran.rung(1.1)
	for k in 6:
		var g := TAU * k / 6.0
		tran.bui(tam_co + Vector3(cos(g) * 2.6, 0, sin(g) * 2.1))
	for k in 2:
		_den(tam_co + Vector3(-3.6 + 7.2 * k, 0.9, 0.8), 3.5, 4.0, 0.5)
	_vang_da(tam_co, 12, 7.5, 2.6)
	for i in COT.size():
		var c: Vector2 = COT[i] * O_CO
		if mat == "xuong" and c.y < 0.0 and absf(c.x) < 3.0:      # cột ngay trước người thì bỏ, khỏi che mặt và đàn
			continue
		_phut(tam_co + Vector3(c.x, 0, c.y), 4.6 if c.y < 0.0 else 3.4, 0.62, 0.55, 0.012 * i)
	for k in 14:                       # gai quanh chỗ nện, chừa phía sau và chính giữa phía trước
		var g := TAU * k / 14.0 + 0.11
		if sin(g) < -0.3 or absf(cos(g)) < 0.3:
			continue
		gai.append({"p": tam_co + Vector3(cos(g) * 3.0, 0, sin(g) * 2.6), "k": (k * 2) % 3, "ben": -1.0 if cos(g) < 0.0 else 1.0, "tre": 0.03 + 0.02 * (k % 3), "luc": t})
	if trung:
		_dung_hinh(0.09)


## Mảnh quân cờ văng; mau 0 trắng, 1 đen, -1 lẫn cả hai.
func _vang_manh(p: Vector3, so_manh: int, manh: float, r: float, mau := -1) -> void:
	var tu := vun.size()
	_vang_da(p, so_manh, manh, r)
	for i in range(tu, vun.size()):
		vun[i].tam = "kn_dan_manh"
		vun[i].k = i % 3 + 3 * (mau if mau >= 0 else i % 2)


# ---------------------------------------------------------------- chiêu 5: Ngự Huyền Vũ
var _van_hv := Vector3.ZERO


func _vao_hv() -> void:
	mien = true
	y_nguoi = nguoi.hinh_danh.position.y
	hv_goc = rad_to_deg(atan2(-huong.z, huong.x))
	mo_nghi = tc + 0.55


func _huong_hv() -> Vector3:
	return Vector3(cos(deg_to_rad(hv_goc)), 0, -sin(deg_to_rad(hv_goc)))


func _chay_hv(delta: float) -> void:
	roi = false
	xong = false
	if t_xuong < 0.0:
		if not _trong_chieu():         # bị việc khác lôi ra khỏi chiêu: thần thú tan luôn
			tran.bui(_cho_nguoi())
			queue_free()
			return
		_cuoi_hv(delta)
	else:
		_xoay_hv(delta, t - t_xuong)
	_ve_vun(delta)
	for i in gai.size():
		_ve_gai(i)


# -------------------------------- đang cưỡi
func _cuoi_hv(delta: float) -> void:
	var p := _cho_nguoi()
	var len := 1.0 - pow(1.0 - clampf((t - 0.08) / 0.36, 0.0, 1.0), 3.0)
	if t > 0.08 and _mot_lan("nut"):
		tran.rung(0.4)
		_vang_da(p, 12, 6.0, 2.2)
		for k in 4:
			tran.bui(p + Vector3(-2.4 + 1.6 * k, 0, 0.3))
	if t < 2.4:
		_mo(_nam("dat0", "kn_dan_nut_to", clampi(int((t - 0.08) / 0.05), 0, 2), goc, 0.45), (2.4 - t) / 0.5)
	else:
		_tat("dat0")
	for k in 4:                        # vành đá vỡ che mép đất lúc rùa đang trồi
		if t > 0.1 and t < tc + 0.1:
			_mo(_lop("vanh%d" % k, "kn_dan_mep", 1, goc + Vector3(-2.7 + 1.8 * k, 0.1 - 0.5 * clampf((0.2 - t) / 0.1, 0.0, 1.0), 2.05 - 0.25 * absf(k - 1.5)), Vector2(1 if k % 2 else -1, 0), 1.0, 0.2), (tc + 0.1 - t) / 0.15)
		else:
			_tat("vanh%d" % k)
	if t >= tc and _mot_lan("gam"):
		_gam(p)
	var v := t - tc
	if v > 0.0 and v < 0.42:
		_mo(_nam("song0", "kn_dan_song", mini(9, int(v / 0.042)), goc, 1.0), (0.42 - v) / 0.1)
	else:
		_tat("song0")
	# lái
	var d2: Vector2 = nguoi._doc_phim() if v > 0.12 else Vector2.ZERO
	van = van.move_toward(Vector3(d2.x, 0, d2.y) * TOC_HV, (30.0 if d2 != Vector2.ZERO else 24.0) * delta)
	if d2 != Vector2.ZERO:
		nguoi._quay(d2)
		hv_goc = rad_to_deg(lerp_angle(deg_to_rad(hv_goc), atan2(-d2.y, d2.x), 1.0 - exp(-11.0 * delta)))
	var nhanh := van.length()
	var cu := hv_buoc
	if nhanh > 0.6:
		hv_buoc += nhanh / 2.5 * delta
		if int(hv_buoc * 2.0) != int(cu * 2.0):
			_giam_chan(p, int(hv_buoc * 2.0))
	if v > -0.08 and v < 0.42:
		hv_khung = 9 + clampi(int((v + 0.08) / 0.05), 0, 2)
	elif nhanh > 0.6:
		hv_khung = 1 + int(fposmod(hv_buoc, 1.0) * 8.0) % 8
	else:
		hv_khung = 0
	_ve_dat_chan()
	if v > 0.0:
		_giam_quai(p, nhanh)
	# người: đứng trên lưng, gảy đàn mỗi lần sai rắn mổ
	_nang(maxf(LUNG - 5.0 * (1.0 - len), 0.0))
	if t >= moc[K_CUOI]:
		var u := t - mo_luc
		khung = 1
		if u < 0.62:
			khung = 4 if u < 0.05 else 5 if u < 0.2 else clampi(6 + int((u - 0.2) / 0.1), 6, 9)
	else:
		khung = mini(khung, K_CUOI - 1)
	_ve_hv(p, len)
	_ran_cuoi(p, len, delta)
	if v >= CUOI_LAU and t - mo_luc > 0.6:
		_nhay_xuong()


func _gam(p: Vector3) -> void:
	tran.rung(0.8)
	for k in 2:
		_den(p + Vector3(-3.4 + 6.8 * k, 0.9, 0.8), 3.0, 4.0, 0.4)
	for q: Node3D in _quai():
		var w := (q.position - p) * Vector3(1, 0, 1)
		if w.length() < 3.6:
			_trung(q, 1.2, (w.normalized() if w.length() > 0.1 else huong) * 11.0, true, 5.0 - 2.5 * maxf(w.normalized().z, 0.0))


## Mỗi lần hai chân chéo nện xuống: đất nứt, bụi, rung nhẹ.
func _giam_chan(p: Vector3, i: int) -> void:
	var h := _huong_hv()
	var ngang := Vector3(-h.z, 0, h.x) * (0.9 if i % 2 else -0.9)
	tran.rung(0.14)
	tran.bui(p + h * 1.2 + ngang)
	da["chan%d" % (i % 6)] = {"p": p + h * 0.9 + ngang * 0.6, "luc": t}


func _ve_dat_chan() -> void:
	for i in 6:
		var ten := "chan%d" % i
		if not da.has(ten):
			continue
		var u: float = t - da[ten].luc
		if u > 0.9:
			_tat(ten)
		else:
			_mo(_nam(ten, "kn_dan_nut", mini(2, int(u / 0.03)), da[ten].p, 0.45), (0.9 - u) / 0.35)


## Con nào chạm vào thân rùa thì bị giẫm văng ra hai bên.
func _giam_quai(p: Vector3, nhanh: float) -> void:
	var h := _huong_hv()
	var ngang := Vector3(-h.z, 0, h.x)
	for q: Node3D in _quai():
		var w := (q.position - p) * Vector3(1, 0, 1)
		var doc := w.dot(h)
		var le := w.dot(ngang)
		if pow(doc / 2.9, 2.0) + pow(le / 2.0, 2.0) > 1.0 or t < float(cham_khien.get(q, -1.0)):
			continue
		cham_khien[q] = t + 0.5
		var n := (ngang * (signf(le) if absf(le) > 0.05 else 1.0) + h * (0.8 if doc > 0.0 else -0.8)).normalized()
		_trung(q, 0.9 if nhanh > 1.5 else 0.4, n * (10.0 if nhanh > 1.5 else 8.0), nhanh > 1.5, 5.0 - 2.5 * maxf(n.z, 0.0) if nhanh > 1.5 else 0.0)
		tran.rung(0.2)


## Nhân vật gọi khi có con đánh tới lúc đang cưỡi: mai loé lên, con đó bị dội ngược.
func bi_chan(ai: Node3D) -> void:
	hv_loe = t
	var v := (ai.position - _cho_nguoi()) * Vector3(1, 0, 1)
	_den(_cho_nguoi() + v.normalized() * 1.6 + Vector3(0, 1.0, 0.4), 2.5, 3.0, 0.18)
	tran.hien_so(nguoi.position, "Đỡ", Color(1.0, 0.8, 0.3), 0.9)
	_doi_don.call_deferred(ai)


func _ve_hv(p: Vector3, len: float) -> void:
	var a := fposmod(hv_goc + 180.0, 360.0) - 180.0
	var lat := absf(a) > 90.01
	if lat:
		a = signf(a) * 180.0 - a
	var lac := Vector3.ZERO
	if len < 1.0 or t - hv_loe < 0.12:
		lac.x = NX * (1.0 if int(t * 40.0) % 2 else -1.0)
	var chan_ := p + Vector3(0, -0.45 * SAU, -0.45)      # lùi sau người một chút, trên màn hình vẫn đúng chỗ
	var s := _theo("hv", "kn_dan_hv", clampi(roundi((a + 90.0) / 22.5), 0, 8) * 14 + hv_khung, chan_ + lac + Vector3(0, 1.763 - 6.6 * (1.0 - len), 0), lat, 0.22)
	s.material_override.set_shader_parameter("phat", 0.22 + 0.5 * clampf(1.0 - (t - hv_loe) / 0.18, 0.0, 1.0))
	s.material_override.set_shader_parameter("cat", Vector4(0, 1, 0, chan_.y - 30.0 * NY) if len < 1.0 else Vector4.ZERO)
	_bong_hv(p, len)


func _bong_hv(p: Vector3, co: float) -> void:
	if not hinh.has("bhv"):
		var b: Node3D = nguoi.get_node("BongChan").duplicate()
		b.top_level = true
		add_child(b)
		hinh["bhv"] = b
		b.global_position = p
		b.reset_physics_interpolation()
	hinh["bhv"].visible = co > 0.05
	hinh["bhv"].scale = Vector3(4.6 * maxf(co, 0.05), 1, 3.0 * maxf(co, 0.05))
	hinh["bhv"].global_position = Vector3(p.x, goc.y + nguoi.get_node("BongChan").position.y, p.z)


## Hình đi theo người: nội suy cùng nhịp với người cho khỏi rung; vừa lật hình thì bỏ nội suy một nhịp.
func _theo(ten: String, tam: String, k: int, p: Vector3, lat: bool, phat: float) -> Sprite3D:
	var moi: bool = not hinh.has(ten) or not hinh[ten].visible or hinh[ten].get_meta("lat", lat) != lat
	var s := _lop(ten, tam, k, p, Vector2(-1.0 if lat else 1.0, 0), 1.0, phat)
	s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_INHERIT
	s.set_meta("lat", lat)
	s.material_override.set_shader_parameter("nen", 0.1)
	if moi:
		s.reset_physics_interpolation()
	return s


# -------------------------------- rắn
## Đuôi quấn quanh mai, cổ vươn lên sau lưng người; mỗi nhịp chọn con gần phía trước mà mổ.
func _ran_cuoi(p: Vector3, len: float, delta: float) -> void:
	mo_nghi -= delta
	if t > tc + 0.4 and mo_nghi <= 0.0 and t - tc < CUOI_LAU - 0.25:
		var q := _con_de_mo(p)
		if q:
			mo_luc = t
			mo_dich = q.position + Vector3(0, 0.7, 0)
			mo_nghi = 0.78
			mo_xong = false
			tran.hinh_dong("tho_dan_vong", 4, 4, 14, 96, 48, Vector2(48, 24), p + Vector3(0, LUNG + 0.05, -0.2), 30.0)
	var h := _huong_hv()
	var ngang := Vector3(-h.z, 0, h.x)
	var pts := PackedVector3Array()
	for i in SO_QUAN:
		var f := i / float(SO_QUAN - 1)
		var y := lerpf(0.8, 2.3, pow(f, 1.25))
		var r := sqrt(1.0 - pow((y - 0.95) / 1.62, 2.0)) + 0.16
		var g := deg_to_rad(lerpf(-130.0, 180.0, f))
		pts.append(p + h * (cos(g) * 2.12 * r - 0.3) + ngang * sin(g) * 1.72 * r + Vector3(0, y, 0))
	var goc_co := pts[-1]
	# chỗ đầu lúc nghỉ: ngóc cao phía đuôi rùa, nhìn về trước, đung đưa
	var muon := signf(h.x) if absf(h.x) > 0.3 else (signf(hv_ben) if hv_ben != 0.0 else 1.0)
	hv_ben = muon if hv_ben == 0.0 else move_toward(hv_ben, muon, 7.0 * delta)
	var ben_ := hv_ben
	var nghi_ := p + Vector3(-ben_ * (2.75 + 0.18 * sin(t * 2.6)), 5.0 + 0.16 * sin(t * 3.4), -0.5)
	var u := t - mo_luc
	var vuon := 0.0
	if u < 0.12:
		vuon = -0.16 * sin(u / 0.12 * PI * 0.5)
	elif u < 0.22:
		vuon = lerpf(-0.16, 1.0, pow((u - 0.12) / 0.1, 1.6))
	elif u < 0.34:
		vuon = 1.0
	elif u < 0.66:
		vuon = 1.0 - smoothstep(0.0, 1.0, (u - 0.34) / 0.32)
	if u >= 0.21 and not mo_xong:
		mo_xong = true
		_can(MatCao.san(mo_dich))
	var dau := nghi_ + (mo_dich - nghi_) * vuon
	var nhin_ := Vector3(signf(ben_), -0.12, 0.2 * h.z).lerp((mo_dich - nghi_).normalized() + Vector3(0, -0.5, 0), clampf(vuon * 1.3, 0.0, 1.0)).normalized()
	var b1 := goc_co + Vector3(-ben_ * 0.9, 1.5 + 1.8 * maxf(vuon, 0.0), -0.5)
	var b2 := dau - nhin_ * (2.1 + 0.4 * maxf(vuon, 0.0)) + Vector3(0, 0.5 + 1.2 * maxf(vuon, 0.0), 0)
	pts.append_array(_cong_ran(goc_co, b1, b2, dau, SO_CO))
	xa_pts = pts
	_ve_ran(p, 1 if u > 0.05 and u < 0.4 else 0, Vector3(0, -6.0 * (1.0 - len), 0), 1.0)


## Đường cong cổ rắn, các điểm cách đều nhau.
func _cong_ran(a: Vector3, b: Vector3, c: Vector3, e: Vector3, n: int) -> PackedVector3Array:
	var tho := PackedVector3Array()
	var dai := PackedFloat32Array([0.0])
	for i in 41:
		tho.append(a.bezier_interpolate(b, c, e, i / 40.0))
		if i:
			dai.append(dai[-1] + tho[i].distance_to(tho[i - 1]))
	var ra := PackedVector3Array()
	var j := 0
	for i in range(1, n + 1):
		var s := dai[-1] * i / n
		while j < 39 and dai[j + 1] < s:
			j += 1
		ra.append(tho[j].lerp(tho[j + 1], clampf((s - dai[j]) / maxf(dai[j + 1] - dai[j], 0.0001), 0.0, 1.0)))
	return ra


func _con_de_mo(p: Vector3) -> Node3D:
	var h := _huong_hv()
	var tot := INF
	var ra: Node3D = null
	for q: Node3D in _quai():
		var w := (q.position - p) * Vector3(1, 0, 1)
		var x := w.length()
		if x > TAM_RAN or x < 1.6:
			continue
		var diem := x - 1.5 * w.normalized().dot(h)
		if diem < tot:
			tot = diem
			ra = q
	return ra


func _can(c: Vector3) -> void:
	tran.rung(0.32)
	tran.bui(c)
	_vang_da(c, 5, 4.5)
	_den(c + Vector3(0, 0.9, 0.5), 3.0, 3.5, 0.22)
	for q: Node3D in _quai():
		var w := (q.position - c) * Vector3(1, 0, 1)
		if w.length() < 1.35:
			var ra := (q.position - _cho_nguoi()) * Vector3(1, 0, 1)
			_trung(q, 1.6, ra.normalized() * 4.0, true, 4.5 - 2.0 * maxf(ra.normalized().z, 0.0))


## Vẽ các đốt theo xa_pts. p: chỗ người (thân rắn không bao giờ che người), ha: miệng há, lun: đang chìm dưới đất.
func _ve_ran(p: Vector3, ha: int, lun: Vector3, con: float) -> void:
	var n := xa_pts.size()
	var cao_nguoi: float = nguoi.hinh_danh.position.y - y_nguoi
	var cuoi_ := t_xuong < 0.0
	var h_ := _huong_hv()
	for i in n:
		var c := xa_pts[i]
		var v := (xa_pts[mini(i + 1, n - 1)] - xa_pts[maxi(i - 1, 0)]) if i < n - 1 else xa_pts[i] - xa_pts[i - 2]
		if v.length() < 0.001:
			v = Vector3.RIGHT
		var dau := i == n - 1
		var ngang := clampi(roundi((rad_to_deg(atan2(v.y, Vector2(v.x, v.z).length())) + 90.0) / 15.0), 0, 12)
		var xoay := clampi(roundi((rad_to_deg(atan2(-v.z, absf(v.x))) + 90.0) / 22.5), 0, 8)
		var co := 0
		if not dau:
			co = clampi(5 - i / 4, 1, 5)
		var w := c - p
		var z := w.z
		var truoc_ := (w.x * h_.x + w.z * h_.z) / maxf(Vector2(w.x, w.z).length(), 0.01)
		if cuoi_ and i < SO_QUAN and (z < 0.2 or (h_.z > 0.3 and truoc_ > 0.62)):      # nửa quấn phía sau mai; quay xuống thì luồn dưới cổ, khỏi che mặt rồng
			z = minf(z, -0.75)
		var man := Vector2(w.x / NX, (w.y - w.z * SAU) / NY - cao_nguoi / NY)
		var r_ := 34.0 if dau else 13.0
		if absf(man.x) < 60.0 + r_ and man.y > -8.0 and man.y < 112.0 + r_ and z > -0.2:
			z = -0.2                       # chỗ nào đè lên người thì luồn ra sau lưng người
		var cho_ := p + Vector3(w.x, w.y + (z - w.z) * SAU, z + i * 0.004) + lun
		var lat := v.x < -0.01
		var s := _theo("xa%d" % i, "kn_dan_xa_dau" if dau else "kn_dan_xa_than", (ha if dau else co) * 117 + xoay * 13 + ngang, cho_, lat, 0.25)
		s.material_override.set_shader_parameter("cat", Vector4(0, 1, 0, goc.y) if lun.y < 0.0 else Vector4.ZERO)
		_mo(s, con)


# -------------------------------- nhảy xuống, mai xoay
func _nhay_xuong() -> void:
	t_xuong = t
	goc = _cho_nguoi()
	huong = _huong_hv()
	dich = nguoi.dich if is_instance_valid(nguoi.dich) else null
	xa_cu = xa_pts
	van = Vector3.ZERO
	var nhin_ := huong
	var dong := Vector3.ZERO
	for g: float in [0.0, PI * 0.5, -PI * 0.5, PI]:      # trước mặt không có quái thì tìm hai bên, sau lưng
		huong = nhin_.rotated(Vector3.UP, g)
		dong = _cho_dong()
		if dong != Vector3.ZERO:
			break
	huong = nhin_
	var h := dong.normalized() if dong != Vector3.ZERO else huong
	var tot := -1.0
	for g: float in [0.0, 0.8, -0.8, 1.6, -1.6, 3.14]:      # tường chắn thì chọn phía thoáng hơn
		var n := h.rotated(Vector3.UP, g)
		var can := 4.7 + 0.9 * maxf(n.z, 0.0)
		var xa_ := minf(dong.length(), 9.0) if g == 0.0 and dong != Vector3.ZERO else can
		var tia := PhysicsRayQueryParameters3D.create(goc + Vector3(0, 0.6, 0), goc + Vector3(0, 0.6, 0) + n * (xa_ + 1.2), 1)
		var cham_ := nguoi.get_world_3d().direct_space_state.intersect_ray(tia)
		var duoc := xa_ if cham_.is_empty() else minf(xa_, (cham_.position - goc).length() - 1.2)
		if duoc > tot + 0.5 or g == 0.0 and dong != Vector3.ZERO:
			tot = duoc
			tam_xoay = goc + n * (maxf(duoc, 0.1) if g == 0.0 and dong != Vector3.ZERO else maxf(duoc, 2.8))
			huong = n
		if cham_.is_empty() or g == 0.0 and dong != Vector3.ZERO:
			break
	nguoi._quay(Vector2(huong.x, huong.z))


func _xoay_hv(delta: float, w: float) -> void:
	van = Vector3.ZERO
	var dang := _trong_chieu()
	# người nhảy vòng xuống đất rồi quạt đàn
	var f := clampf((w - 0.06) / 0.4, 0.0, 1.0)
	if dang:
		if w < 0.62:
			_nang(LUNG * (1.0 - f * f) + 1.1 * sin(PI * f) * (1.0 - f * 0.4))
		khung = K_CUOI
		while khung < gio.size() - 1 and w - 0.06 >= moc[khung + 1] - moc[K_CUOI]:
			khung += 1
	xong = w - 0.06 >= tong - moc[K_CUOI]
	roi = w > 0.85
	mien = w < 1.0
	if f >= 1.0 and _mot_lan("cham_dat"):
		tran.bui(goc)
	if w > 0.59 and _mot_lan("quat5"):
		tran.hinh_dong("tho_dan_vong", 4, 4, 14, 96, 48, Vector2(48, 24), goc + Vector3(0, 0.05, -0.2), 30.0)
		tran.rung(0.4)
		for q: Node3D in _quai():      # sóng đàn gạt quái đang bu quanh người vào vòng xoáy
			var x := (q.position - goc) * Vector3(1, 0, 1)
			if x.length() < 3.4 and _giu_duoc(q):
				var toi := (tam_xoay - q.position) * Vector3(1, 0, 1)
				_trung(q, 0.5, toi.normalized() * minf(toi.length() * 4.5, 17.0))
	_tat("song0")
	_ve_dat_chan()
	if w < 0.14:                       # đầu, chân co vào mai
		hv_khung = 12 if w < 0.07 else 13
		_ve_hv(goc, 1.0)
	else:
		_tat("hv")
		_ve_mai(w)
	_ran_xoay(w)
	if w > 0.4 and w < W_NEN:
		_quet(delta, w)
	if w >= W_NEN:
		if _mot_lan("nen5"):
			_mai_nen()
		var v := w - W_NEN
		_mo(_nam("dat1", "kn_dan_nut_to", mini(3, int(v / 0.03)), tam_xoay, 0.45), (2.2 - v) / 0.6)
		for k in 3:
			var u := (v - k * 0.11) / 0.42
			if u < 0.0 or u >= 1.0:
				_tat("song%d" % k)
			else:
				_mo(_nam("song%d" % k, "kn_dan_song", mini(9, int(u * 10.0)), tam_xoay, 1.0), (1.0 - u) / 0.25)
		if v > 2.3:
			queue_free()


func _cho_mai(w: float) -> Vector3:
	var u := smoothstep(0.0, 1.0, clampf((w - 0.14) / (W_TOI - 0.14), 0.0, 1.0))
	return goc.lerp(tam_xoay, u)


func _ve_mai(w: float) -> void:
	var p := _cho_mai(w)
	var v := w - W_NEN
	var cao := 0.0
	if w > W_NHAY and v < 0.0:
		var u := (w - W_NHAY) / (W_NEN - W_NHAY)
		cao = (2.3 - 1.0 * maxf(huong.z, 0.0)) * (1.0 - pow(2.0 * u - 1.0, 2.0) if u < 0.5 else 1.0 - pow(2.0 * u - 1.0, 3.0))
	var len := 1.0
	if v > 0.75:
		len = 1.0 - pow(clampf((v - 0.75) / 0.4, 0.0, 1.0), 2.0)
	if len <= 0.0:
		_tat("mai")
		_bong_hv(p, 0.0)
		return
	var vong := 11.0 * (w - 0.14) + 14.0 * maxf(w - 0.3, 0.0) if v < 0.0 else 0.0      # khung mỗi giây, nhanh dần
	var lac := NX * (1.0 if int(t * 40.0) % 2 else -1.0) * (1.0 if v > 0.0 and v < 0.25 else 0.0)
	# mai vừa rời lưng: đang ở dưới chân người thì nằm sau người
	var lui_ := 0.45 if p.distance_to(goc) < 2.4 else 0.0
	var cho_ := p + Vector3(lac, 1.77 - 0.5 + cao - 3.4 * (1.0 - len) - lui_ * SAU, -lui_)
	if huong.z > 0.3 and cao > 0.2:      # bật lên ngay phía trước mặt: luồn ra sau người
		var dz := maxf(cho_.z - goc.z + 0.2, 0.0)
		cho_ += Vector3(0, -dz * SAU, -dz)
	var s := _lop("mai", "kn_dan_hv_mai", posmod(int(vong), 16), cho_, Vector2.RIGHT, 1.0, 0.28)
	s.material_override.set_shader_parameter("cat", Vector4(0, 1, 0, goc.y - 0.9) if len < 1.0 else Vector4.ZERO)
	_bong_hv(p, 0.85 * len)
	if w > 0.3 and v < 0.0:
		_mo(_nam("loc", "kn_dan_loc", int(w * 24.0) % 6, p, 1.0), clampf((w - 0.3) / 0.2, 0.0, 1.0))
	else:
		_tat("loc")


func _ran_xoay(w: float) -> void:
	var v := w - W_NEN
	if v > 0.35:
		if _mot_lan("tat_ran"):
			for i in xa_cu.size():
				_tat("xa%d" % i)
		return
	var p := _cho_mai(w)
	var n := xa_cu.size()
	var r := R_XOAY
	var cao := 0.42
	if w > W_NHAY:
		var u := clampf((w - W_NHAY) / (W_NEN - W_NHAY), 0.0, 1.0)
		r = lerpf(R_XOAY, 2.5, sin(u * PI * 0.5))
		cao += 0.5 * sin(u * PI)
	if v > 0.0:
		r = 2.5 + 5.0 * v
	var goc_dau := 3.0 * (w - 0.1) + 5.5 * pow(clampf(w - 0.1, 0.0, 0.5), 2.0) + 5.5 * maxf(w - 0.6, 0.0) + atan2(huong.z, huong.x) - 1.2
	var k := smoothstep(0.0, 1.0, clampf(w / 0.5, 0.0, 1.0))
	var pts := PackedVector3Array()
	for i in n:
		var g := goc_dau - (n - 1 - i) * 0.28 / R_XOAY
		var moi: Vector3 = p + Vector3(cos(g) * r, cao + 0.12 * sin(g * 3.0 + t * 9.0), sin(g) * r)
		pts.append(xa_cu[i].lerp(moi, k))
	xa_pts = pts
	_ve_ran(goc if not _trong_chieu() else _cho_nguoi(), 1, Vector3.ZERO, 1.0 if v < 0.0 else 1.0 - v / 0.35)


## Rắn và mai quét: gom quái vào vòng, đánh từng nhịp.
func _quet(delta: float, w: float) -> void:
	var p := _cho_mai(w)
	for q: Node3D in _quai():
		var x := (q.position - p) * Vector3(1, 0, 1)
		var xa_ := x.length()
		if xa_ > R_XOAY + 1.5:
			continue
		if xa_ > 1.9 and _giu_duoc(q):   # kéo nhẹ vào vòng rắn
			q.position -= x.normalized() * minf(5.0 * delta, xa_ - 1.9)
		if t < float(ban_trung.get(q, -1.0)) or xa_ > R_XOAY + 0.7:
			continue
		ban_trung[q] = t + 0.3
		var vong := Vector3(-x.z, 0, x.x).normalized()
		_trung(q, 0.8, vong * 4.0, false, 2.6)
		tran.rung(0.18)
	if int(w / 0.16) != int((w - delta) / 0.16):
		var g := randf() * TAU
		tran.bui(p + Vector3(cos(g) * 2.4, 0, sin(g) * 2.0))
		_vang_da(p, 2, 4.5, 2.4)


func _mai_nen() -> void:
	var trung := false
	var gan := (goc - tam_xoay).normalized()
	for q: Node3D in _quai():
		var x := (q.position - tam_xoay) * Vector3(1, 0, 1)
		if x.length() > R_NEN5:
			continue
		var n := x.normalized() if x.length() > 0.15 else -gan
		var ve_nguoi := maxf(n.dot(gan), 0.0)      # văng về phía người thì nhẹ và thấp, khỏi bay ngang mặt
		trung = _trung(q, 4.8, n * 11.0 * (1.0 - 0.6 * ve_nguoi), true, (5.0 if huong.z > 0.5 else 9.0) * (1.0 - 0.4 * ve_nguoi)) or trung
	tran.rung(1.2)
	for k in 6:
		var g := TAU * k / 6.0
		tran.bui(tam_xoay + Vector3(cos(g) * 2.6, 0, sin(g) * 2.1))
	for k in 2:
		_den(tam_xoay + Vector3(-3.6 + 7.2 * k, 0.9, 0.8), 3.5, 4.0, 0.5)
	_vang_da(tam_xoay, 16, 8.0, 2.6)
	for k in 14:
		var g := TAU * k / 14.0 + 0.11
		if sin(g) < -0.55 or absf(cos(g)) < 0.3:
			continue
		gai.append({"p": tam_xoay + Vector3(cos(g) * 3.1, 0, sin(g) * 2.7), "k": (k * 2) % 3, "ben": -1.0 if cos(g) < 0.0 else 1.0, "tre": 0.03 + 0.02 * (k % 3), "luc": t})
	if trung:
		_dung_hinh(0.1)


## Nhân vật gọi khi có con đánh tới lúc đang miễn thương.
func do_don(ai: Node3D) -> void:
	if ai != null:
		bi_chan(ai)


## Nâng hình người lên cao h (m) so với lúc đứng đất. Bản game mới tự đặt độ cao mỗi nhịp theo biến cao của chieu_chung.gd nên báo cả cho nó.
func _nang(h: float) -> void:
	nguoi.hinh_danh.position.y = y_nguoi + h
	if "cao" in self:
		set("cao", h)
