extends "res://chien_dau/chieu_chung.gd"
## Bộ chiêu phím 1-5 của đàn tranh nữ.
## 1 Mộng Điệp: bướm nhỏ theo lụa tụ thành một bướm lớn, lượn qua từng con quái rắc phấn (đau nhẹ, lờ đờ);
##   tiếng đàn cuối thì phấn nở thành hoa, nâng bổng cả đám. Không cần bấm lại, đi chỗ khác thì hoa vẫn nở.
## 2 Điệp Vũ Hồi Phong: xoay múa, đàn bướm bay vòng quanh người. Vòng nở rộng dần, gạt mọi đòn, chạm con nào đẩy con đó;
##   dang tay thì cả đàn toả ra mọi phía, sóng lụa hất văng.
## 3 Vạn Điệp Quy Tâm: gọi bướm từ bốn phía xoáy về một điểm phía trước, lùa cả đám quái dồn vào giữa;
##   gảy đàn thì vòng xoáy bung ra, hất cả đám lên trời. Bỏ đi sớm thì xoáy vẫn tự chạy nốt.
## 4 Ngự Cầm Phi Điệp: bướm nâng đàn, vừa bay qua đầu quái vừa gảy (không bị đánh trúng). Năm dây đàn kéo dài theo sau
##   thành khuông nhạc, bướm đậu làm nốt, quái vướng dây thì lờ đờ. Đáp xuống đánh mạnh một tiếng: dây đứt, bướm nổ dọc theo dây.
## 5 Hổ Phách Lưu Ly: quỳ gảy cho hổ phách mọc quanh người, khép thành kén trong suốt. Trong kén vẫn gảy: đỡ mọi đòn, mỗi tiếng hồi
##   một ít máu. Rồi phá kén: mọc đôi cánh hổ phách, tinh thể trồi lan ra mọi phía, hất tung cả đám.
## Bướm nào cũng sinh ra từ dây đàn: mỗi lần gảy (GAY) có sóng âm bật ra.
## Khung người: tools/ghep_dan_nu.py · hình: tools/mong_diep.py, tools/ho_phach.py

const KHUNG := preload("res://chien_dau/tho_dan_nu_kn.gd").CHIEU
const TAM := {
	"kn_nu_buom": Vector2i(8, 5), "kn_nu_buom_nho": Vector2i(8, 5), "kn_nu_buom_vua": Vector2i(8, 5), "kn_nu_hoa": Vector2i(5, 2), "kn_nu_canh": Vector2i(8, 3),
	"kn_nu_ken": Vector2i(5, 1), "kn_nu_canh_hp": Vector2i(4, 2), "kn_nu_tinh": Vector2i(6, 1), "kn_nu_nut": Vector2i(4, 1),
}
const CHAM := [{"trai": 6, "xuong": 6, "len": 6}, {"trai": 6, "xuong": 6, "len": 6}, {"trai": 4, "xuong": 4, "len": 4}, {"trai": 6, "xuong": 6, "len": 6}, {"trai": 6, "xuong": 6, "len": 6}]
const NGHI := [0.75, 0.82, 0.82, 1.24, 2.35]
const DAI_TONG := [3.4, 2.2, 2.8, 2.4, 3.3]

const K_GAY := 23             # khung gảy đàn: hoa nở
const SO_NHO := 6             # bướm nhỏ
const TOC := 6.4              # bướm lớn bay (m/giây)
const LAI := 5.2              # đổi hướng nhanh nhất (rad/giây), nên lúc nào cũng lượn cong
const CAO := 1.75             # bay cao hơn mặt đất
const TAM_XA := 9.0
const R_PHAN := 2.0           # con nào trong khoảng này thì dính phấn
const R_HOA := 3.5
# chiêu 2
const K_TOA := 13             # khung dang tay: đàn bướm toả ra
const SO_NGOAI := 7
const SO_TRONG := 4
const QUAY := 5.6             # bướm bay vòng (rad/giây)
const R_DAU := 2.3            # vòng bướm lúc mới bay ra / lúc rộng nhất
const R_CUOI := 3.4
const R_TOA := 6.0            # toả ra xa nhất
const TOC_SONG := 13.0
# chiêu 3
const K_BUNG := 17            # khung gảy đàn: vòng xoáy bung ra
const SO_XOAY := 11
const R_HUT := 5.2            # quái trong khoảng này bị lùa vào
const R_BUNG := 3.6
# chiêu 4
const K_DAP := 17             # khung chạm đất
const K_QUAY := 18            # khung quay lại phía quái
const K_DANH := 21            # khung đánh mạnh: dây đứt
const CAO_BAY := 1.9          # nhấc thêm so với dáng bay có sẵn trong hình
const SO_NOT := 6             # bướm đậu trên dây
const R_DAY := 1.9            # quái cách dây chừng này thì vướng / dính nổ
# chiêu 5
const K_PHA := 20             # khung phá kén
const K_HOI := [7, 9, 11, 13, 15]      # tiếng đàn hồi máu
const HOI_MOI_TIENG := 0.06   # phần máu tối đa hồi mỗi tiếng (cả chiêu 30%)
const R_PHA := 5.2
const SO_KEN := 6             # bướm lượn quanh kén
# tiếng đàn: những khung có gảy dây, và tay đang ở đâu (điểm ảnh: ra trước mặt, lên cao)
const GAY := [[3, 7, 12, 17, 23], [6, 8, 10, 13], [2, 5, 10, 13, 17], [2, 4, 8, 12, 19, 21], [1, 4, 7, 9, 11, 13, 15, 20]]
const TAY := {
	"om": {"trai": Vector2(18, 33), "xuong": Vector2(14, 36), "len": Vector2(-12, 38)},
	"quy": {"trai": Vector2(22, 20), "xuong": Vector2(0, 21), "len": Vector2(0, 24)},
	"bay": {"trai": Vector2(34, 52), "xuong": Vector2(0, 47), "len": Vector2(0, 47)},
}
const HO_PHACH := Color(1.0, 0.76, 0.34)
const LUA_TOI := Color(0.84, 0.40, 0.14)
const LUA := Color(0.99, 0.75, 0.33)
const LUA_SANG := Color(1.0, 0.96, 0.80)

var g_tu := Vector3.ZERO      # chỗ bướm nhỏ tụ lại
var ben_tu := 1.0
var b_p := Vector3.ZERO       # bướm lớn
var b_h := Vector3.RIGHT
var b_goc := 0.0              # hướng đang vẽ (độ, 0 = ngang, 90 = ra xa)
var b_soi := 1.0
var nhip_canh := 0.0
var hang_dich: Array = []
var dang_ghe: Node3D
var ghe_luc := 0.0
var vong_cung := []         # quay xuống: các điểm bướm lượn vòng trước mặt người, không ngang qua mặt
var dinh := {}                # quái dính phấn -> lúc được đánh lại
var t_no := 0.0
var hoa := []                 # {n, vl, co, luc}
var cho_no := []              # {q, luc, huong}
var vet_bay := {}             # tên -> [{p, luc}]
var hat := []                 # phấn và cánh hoa: {p, v, luc, dai, k, co, mau}
var quay0 := 0.0              # chiêu 2: góc đầu của vòng bướm
var dan := []                 # bướm đang toả: {ten, tam, p, h, i}
var tam_toa := Vector3.ZERO
var r_song := R_TOA
var ben_nay := 1.0            # đang quay mặt bên nào (chiêu 4 đáp xuống thì quay lại)
var song := []                # sóng âm: {p, g, luc, co}
var duong := []               # chiêu 4: đường đã bay {s, p, y, luc}
var quang := 0.0              # định bay bao xa / đã bay bao xa
var da_bay := 0.0
var y_nguoi := 0.0
var roi_xuong := []           # bướm trút xuống quái: {ten, q, p, luc}
var ken := []                 # chiêu 5: hai lớp kén (sau lưng, trước mặt)
var t_do := -9.0              # lúc kén vừa đỡ một đòn
var lat_cu := false
var vong_am := []             # lúc từng vòng dây đàn lan ra
var tinh := []                # tinh thể: {ten, p, k, luc, tan, co}
var manh := []                # mảnh vỡ
var nut_dat := []
var luoi: MeshInstance3D
var D := PackedVector3Array()
var M := PackedColorArray()
var UVS := PackedVector2Array()


func _init() -> void:
	bang = KHUNG
	tam_hu = TAM
	cham = CHAM
	nghi = NGHI
	dai_tong = DAI_TONG
	gan_sat = []


func _vao(_cach: float) -> void:
	_tao_luoi()
	ben_nay = ben
	if so == 3:
		_vao_bay()
		return
	if so == 4:
		_vao_ken()
		return
	if so == 1:
		t_no = moc[K_TOA]
		quay0 = randf() * TAU
		return
	if so == 2:
		_vao_xoay()
		return
	t_no = moc[K_GAY]
	_xep_dich()
	ben_tu = ben
	if mat == "xuong":             # quay về phía máy quay: tụ bên sườn cho khỏi che mặt
		ben_tu = signf(hang_dich[0].position.x - goc.x) if not hang_dich.is_empty() and absf(hang_dich[0].position.x - goc.x) > 0.3 else 1.0
		g_tu = goc + Vector3(2.5 * ben_tu, 2.7, -0.3)
	elif mat == "len":
		g_tu = goc + Vector3(0.0, 3.0, -2.4)
	else:
		g_tu = goc + Vector3(2.5 * ben, 2.7, 0.0) + Vector3(0, 0, huong.z * 1.2)


func _tao_luoi() -> void:
	luoi = MeshInstance3D.new()
	var vl := ShaderMaterial.new()
	vl.shader = preload("res://chien_dau/lua_phan.gdshader")
	vl.render_priority = 1
	vl.set_shader_parameter("anh", load("res://chien_dau/kn_nu_canh.png"))
	luoi.mesh = ArrayMesh.new()
	luoi.material_override = vl
	luoi.top_level = true
	luoi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	luoi.custom_aabb = AABB(Vector3(-500, -5, -500), Vector3(1000, 30, 1000))
	luoi.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	add_child(luoi)


## Những con sẽ được ghé: phía trước mặt, xếp theo thứ tự gần -> xa.
func _xep_dich() -> void:
	hang_dich.clear()
	for q: Node3D in _quai():
		var w := (q.position - goc) * Vector3(1, 0, 1)
		if w.length() < TAM_XA and (w.length() < 1.6 or w.normalized().dot(huong) > 0.15):
			hang_dich.append(q)
	hang_dich.sort_custom(func(a: Node3D, b: Node3D) -> bool: return (a.position - goc).dot(huong) < (b.position - goc).dot(huong))
	if hang_dich.size() > 7:
		hang_dich.resize(7)


func _chay(delta: float) -> void:
	van = Vector3.ZERO
	D.clear()
	M.clear()
	UVS.clear()
	_gay_dan()
	if so == 4:
		_chay_ken(delta)
		_ve_vet()
		_ve_am()
		_ve_hat(delta)
		_dung_luoi()
		return
	if so == 3:
		_chay_bay(delta)
		_ve_am()
		_ve_hat(delta)
		_dung_luoi()
		return
	if so == 1:
		_chay_vu(delta)
		_ve_vet()
		_ve_am()
		_ve_hat(delta)
		_dung_luoi()
		return
	if so == 2:
		_chay_xoay(delta)
		_ve_vet()
		_ve_am()
		_ve_hat(delta)
		_dung_luoi()
		return
	_buom_nho()
	if t >= tc:
		if _mot_lan("tu"):
			_tu_lai()
		if t < t_no + 0.12:
			_luon(delta)
		if t >= t_no and _mot_lan("no"):
			_no_hoa()
		_ve_buom(delta)
	for c: Dictionary in cho_no:
		if c.luc >= 0.0 and t >= c.luc:
			c.luc = -1.0
			if is_instance_valid(c.q) and c.q.con_song():
				c.q.cham = minf(c.q.cham, 0.45)      # bớt lờ đờ để còn bay lên được
				_trung(c.q, 2.7, c.huong * 1.6, false, 8.5)
	_ve_hoa()
	_ve_vet()
	_ve_am()
	_ve_hat(delta)
	_dung_luoi()


# ---- bướm nhỏ

## Chui ra từ dây đàn, vòng ra sau lưng rồi về chỗ tụ.
func _duong_nho(i: int, u: float) -> Vector3:
	var g := TAU * (i + 0.35) / SO_NHO
	var a := _cho_dan("om") + Vector3(0, 0, -0.3)      # chui ra phía sau, khỏi quét ngang mặt
	var c := goc + Vector3(cos(g + 0.9) * 2.9 - 0.5 * ben_tu, 3.0 + sin(g + 0.9) * 1.7, -0.7)
	c.y = maxf(c.y, goc.y + 1.0)
	var p := a.lerp(c, u).lerp(c.lerp(g_tu, u), u)
	p.y += sin(t * 11.0 + i * 2.0) * 0.08 * (1.0 - u)
	return p


func _buom_nho() -> void:
	for i in SO_NHO:
		var ten := "nho%d" % i
		if t < tc + 0.03:
			var t0 := 0.02 + 0.018 * i
			if t < t0:
				continue
			var u := clampf((t - t0) / (tc - t0), 0.0, 1.0)
			u = u * u * (3.0 - 2.0 * u) * 0.6 + u * u * 0.4
			var p := _duong_nho(i, u)
			var w := _duong_nho(i, minf(u + 0.04, 1.0)) - _duong_nho(i, minf(u + 0.04, 1.0) - 0.04)
			_mo(_con(ten, "kn_nu_buom_nho", p, w, int(t * 20.0) + i * 3, 1.0), (t - t0) / 0.1)
			if i % 2 == 0:
				_ghi_vet(ten, p)
			if randf() < 0.35:
				_rac(p, 0.15)
		elif t > t_no + 0.3:           # bướm lớn tan thành đàn bướm nhỏ bay đi
			var v := t - t_no - 0.3
			var g := TAU * i / SO_NHO + 0.4
			var x := Vector3(cos(g) * (1.0 + 0.3 * (i % 2)), 1.0 + 0.55 * sin(g), sin(g) * 0.5)
			var p := b_p + x * (2.6 * v - 0.55 * v * v) + Vector3(sin(v * 6.0 + i) * 0.18, 0, 0)
			if v < 1.1:
				_mo(_con(ten, "kn_nu_buom_nho", p, x, int(t * 18.0) + i * 3, 1.0), (1.1 - v) / 0.5)
			else:
				_tat(ten)
		else:
			_tat(ten)


## Vẽ một con bướm bay theo hướng w (trong cảnh).
func _con(ten: String, tam: String, p: Vector3, w: Vector3, nhip: int, co: float) -> Sprite3D:
	var g := rad_to_deg(atan2(-w.z + w.y * 0.8, absf(w.x)))
	var h := clampi(roundi((g + 90.0) / 45.0), 0, 4)
	return _dat(ten, tam, p, h, 1.0 if w.x >= 0.0 else -1.0, nhip, co)


func _dat(ten: String, tam: String, p: Vector3, h: int, soi: float, nhip: int, co: float) -> Sprite3D:
	var o: float = {"kn_nu_buom": 152.0, "kn_nu_buom_vua": 92.0}.get(tam, 64.0)
	var s := _lop(ten, tam, h * 8 + posmod(nhip, 8), p + Vector3(0, 0.12 * o * NY * co, 0), Vector2(soi, 0), 1.0, 0.72)
	if co != 1.0:
		s.global_transform = s.global_transform.scaled_local(Vector3(co, co, 1.0))
	return s


# ---- bướm lớn

func _tu_lai() -> void:
	_xep_dich()
	b_p = g_tu
	b_h = huong
	if mat == "xuong":
		b_h = (huong + Vector3(ben_tu * 1.2, 0, 0)).normalized()
	b_soi = 1.0 if b_h.x >= 0.0 else -1.0
	b_goc = rad_to_deg(atan2(-b_h.z, absf(b_h.x)))
	if mat == "xuong":
		var xa := 0.0
		for q: Node3D in hang_dich:
			xa += (q.position.z - goc.z) / hang_dich.size()
		xa = clampf(xa + 1.0, 1.8, 9.0)
		for p: Vector2 in [Vector2(2.7, 0.55), Vector2(1.3, 0.96), Vector2(-1.2, 1.05), Vector2(-2.9, 0.62)]:
			vong_cung.append(goc + Vector3(p.x * ben_tu, 0, p.y * xa))
	_den(g_tu + Vector3(0, 0, 0.6), 4.5, 5.0, 0.4)
	tran.rung(0.12)
	for i in 26:
		var g := randf() * TAU
		hat.append({"p": g_tu, "v": Vector3(cos(g), sin(g), 0) * randf_range(1.0, 3.4), "luc": t, "dai": randf_range(0.4, 0.9), "k": -1, "co": randi() % 3, "nam": false})


func _luon(delta: float) -> void:
	hang_dich = hang_dich.filter(func(q: Variant) -> bool: return is_instance_valid(q) and q.con_song())
	if hang_dich.is_empty() and _mot_lan("vong_lai"):      # ghé đủ rồi: lượn thêm một vòng qua cả đám
		_xep_dich()
		hang_dich.reverse()
	var muon := huong
	if not vong_cung.is_empty():
		muon = (vong_cung[0] - b_p) * Vector3(1, 0, 1)
		if muon.length() < 1.2 and vong_cung.size() > 1:
			vong_cung.pop_front()
		muon = muon.normalized() if muon.length() > 0.05 else b_h
	elif not hang_dich.is_empty():
		var q: Node3D = hang_dich[0]
		if q != dang_ghe:
			dang_ghe = q
			ghe_luc = t
		muon = (_ao(q) - b_p) * Vector3(1, 0, 1)
		if muon.length() < 1.3 or t - ghe_luc > 0.55:
			hang_dich.pop_front()
		muon = muon.normalized() if muon.length() > 0.05 else b_h
	elif (b_p - goc).dot(huong) > 5.0:
		muon = b_h.rotated(Vector3.UP, 0.9)      # không còn con nào: lượn vòng ở phía trước
	b_h = b_h.rotated(Vector3.UP, clampf(b_h.signed_angle_to(muon, Vector3.UP), -LAI * delta, LAI * delta))
	var toc := (TOC if vong_cung.is_empty() else 8.0) * clampf((t - tc) / 0.22, 0.25, 1.0) * clampf((t_no + 0.12 - t) / 0.3, 0.25, 1.0)
	b_p += b_h * toc * delta
	# đang ở phía trước người (gần máy quay hơn) thì tránh sang bên, không bay ngang mặt và đàn
	var w := b_p - _cho_nguoi()
	if w.z > -0.1:
		var man := Vector2(w.x / NX, (w.y - w.z * SAU) / NY)
		if absf(man.x) < 74.0 and man.y > -6.0 and man.y < 120.0:
			b_p.x += (signf(man.x) if absf(man.x) > 4.0 else ben_tu) * 7.0 * delta
	b_p.y = lerpf(b_p.y, goc.y + CAO + 0.16 * sin(nhip_canh * TAU / 8.0), 1.0 - exp(-4.0 * delta))
	for i in 2:
		_ghi_vet("lon%d" % i, b_p + Vector3(-b_h.x * 0.5, -0.25 + 0.3 * i, -0.06 - b_h.z * 0.3))
	for i in 2:
		_rac(b_p + Vector3(randf_range(-1.1, 1.1), randf_range(-0.5, 0.4), randf_range(-0.6, 0.6)), 0.4)
	for q: Node3D in _quai():
		var x := _lech_don(q, b_p)
		if x.length() < R_PHAN + (0.6 if mat == "xuong" else 0.0) and t >= dinh.get(q, -1.0):
			dinh[q] = t + 0.5
			q.lam_cham(2.6, HO_PHACH)
			_trung(q, 0.4, b_h * 0.8)


func _ve_buom(delta: float) -> void:
	if t > t_no + 0.42:
		_tat("lon")
		return
	nhip_canh += delta * (15.0 if t < t_no else 24.0)
	if t > t_no + 0.12:
		b_p.y += 2.4 * delta
	var g := rad_to_deg(atan2(-b_h.z, absf(b_h.x)))
	if absf(g - b_goc) > 29.0:         # chỉ đổi hình khi lệch hẳn, khỏi nhấp nháy giữa hai hướng
		b_goc = roundf(g / 45.0) * 45.0
	if absf(b_h.x) > 0.2:
		b_soi = signf(b_h.x)
	var v := t - tc
	var co := 1.0 if v > 0.3 else 0.25 + 0.75 * (1.0 - pow(1.0 - v / 0.3, 3.0)) + 0.12 * sin(v / 0.3 * PI)
	var s := _dat("lon", "kn_nu_buom", b_p, clampi(roundi((b_goc + 90.0) / 45.0), 0, 4), b_soi, int(nhip_canh), co)
	s.material_override.set_shader_parameter("phat", 0.72 + 0.28 * clampf(1.0 - v / 0.25, 0.0, 1.0) + 0.25 * clampf((t - t_no) / 0.2, 0.0, 1.0))
	_mo(s, (t_no + 0.42 - t) / 0.26)


# ---- hoa nở

func _no_hoa() -> void:
	var ds := dinh.keys().filter(func(q: Variant) -> bool: return is_instance_valid(q) and q.con_song())
	var tam := MatCao.san(b_p)
	var tot := 0
	for a: Node3D in ds:               # hoa lớn nở ở chỗ đông con dính phấn nhất
		var gan := ds.filter(func(b: Node3D) -> bool: return ((b.position - a.position) * Vector3(1, 0, 1)).length() < R_HOA - 0.6)
		if gan.size() > tot:
			tot = gan.size()
			tam = gan.reduce(func(c: Vector3, b: Node3D) -> Vector3: return c + MatCao.san(b.position), Vector3.ZERO) / gan.size()
	if _co_dich():                     # đang nhắm con nào thì hoa lớn nở ngay dưới chân con đó
		tam = MatCao.san(dich.position)
	_ghi_tam(tam, R_HOA, 2.7)
	_them_hoa(tam, 1.0)
	for q: Node3D in _quai():
		var x := (q.position - tam) * Vector3(1, 0, 1)
		if x.length() < R_HOA:
			cho_no.append({"q": q, "luc": t + 0.04 + 0.045 * x.length(), "huong": x.normalized() if x.length() > 0.2 else huong})
		elif dinh.has(q):              # dính phấn mà đứng xa: nở riêng một đoá nhỏ dưới chân
			_them_hoa(MatCao.san(q.position), 0.42)
			cho_no.append({"q": q, "luc": t + 0.08, "huong": huong})
	for h: Dictionary in hat:          # phấn nằm dưới đất bay ngược lên
		h.nam = false
		h.v = Vector3(randf_range(-0.5, 0.5), randf_range(1.6, 3.6), randf_range(-0.3, 0.3))
		h.luc = t
		h.dai = randf_range(0.6, 1.1)
	_den(tam + Vector3(0, 1.2, 0.8), 2.6, 7.0, 0.7)
	tran.rung(0.35)
	if not cho_no.is_empty():
		_dung_hinh(0.05)


func _them_hoa(p: Vector3, co: float) -> void:
	var n := MeshInstance3D.new()
	var m := PlaneMesh.new()
	m.size = Vector2(204.0 * NX, 112.0 * NY / SAU) * co
	var vl := ShaderMaterial.new()
	vl.shader = preload("res://chien_dau/hoa_dat.gdshader")
	vl.set_shader_parameter("anh", load("res://chien_dau/kn_nu_hoa.png"))
	n.mesh = m
	n.material_override = vl
	n.top_level = true
	n.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	n.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	add_child(n)
	n.global_position = p + Vector3(0, 0.035 + 0.004 * hoa.size(), 0)
	hoa.append({"n": n, "vl": vl, "luc": t})
	for i in (30 if co == 1.0 else 9):
		var g := randf() * TAU
		var r := randf_range(0.3, 3.0) * co
		hat.append({"p": p + Vector3(cos(g) * r, 0.15, sin(g) * r), "v": Vector3(cos(g) * randf_range(0.6, 2.0), randf_range(2.6, 5.6), sin(g) * 0.9), "luc": t + randf() * 0.12, "dai": randf_range(0.9, 1.6), "k": randi() % 24, "co": 0, "nam": false})


func _ve_hoa() -> void:
	for h: Dictionary in hoa:
		var v: float = t - h.luc
		h.n.visible = v < 1.5
		var u := clampf(v / 0.36, 0.0, 1.0)
		h.vl.set_shader_parameter("khung", float(mini(9, int((1.0 - pow(1.0 - u, 2.0)) * 10.0))))
		h.vl.set_shader_parameter("sang", clampf(1.0 - v / 0.45, 0.0, 1.0))
		h.vl.set_shader_parameter("mo", clampf((1.5 - v) / 0.7, 0.0, 1.0))
		h.vl.set_shader_parameter("vong", v * 2.6 if v < 0.45 else -1.0)


# ---------------------------------------------------------------- chiêu 2: Điệp Vũ Hồi Phong

## Bán kính vòng bướm lúc này: từ người bay ra, rồi nở rộng dần.
func _r_vong() -> float:
	if t < tc:
		return lerpf(1.1, R_DAU, 1.0 - pow(1.0 - t / tc, 3.0))
	return lerpf(R_DAU, R_CUOI, smoothstep(0.0, 1.0, (t - tc) / (t_no - tc)))


## Chỗ con bướm thứ i trên vòng; phía trước người thì bay thấp để không che mặt và đàn.
func _cho_vong(i: int, luc: float) -> Vector3:
	var ngoai := i < SO_NGOAI
	var n := SO_NGOAI if ngoai else SO_TRONG
	var g := quay0 + TAU * (i % SO_NGOAI) / n + luc * QUAY * (1.0 if ngoai else 1.25)
	var r := _r_vong() * ((1.0 + 0.07 * sin(i * 2.4)) if ngoai else 0.72)
	var y := (0.95 if ngoai else 1.4) + 0.16 * sin(luc * 5.0 + i * 1.9) + (sin(g) * (-0.5 if ngoai else -1.05) if sin(g) > 0.0 else -sin(g) * (1.1 if ngoai else 1.3))
	return _cho_nguoi() + Vector3(cos(g) * r, y * clampf(luc / 0.2, 0.4, 1.0), sin(g) * r)


func _chay_vu(delta: float) -> void:
	van = Vector3.ZERO
	mien = t < t_no + 0.12
	if t < t_no:
		for i in SO_NGOAI + SO_TRONG:
			var t0 := 0.012 * i
			if t < t0:
				continue
			var p := _tu_dan(_cho_vong(i, t), t - t0, 0.22)
			var ten := "vu%d" % i
			_mo(_con(ten, _tam_vu(i), p, _cho_vong(i, t + 0.02) - p, int(t * 19.0) + i * 3, 1.0), (t - t0) / 0.12)
			if i < SO_NGOAI and i % 2 == 0:
				_ghi_vet("lon%d" % i, p + Vector3(0, -0.1, -0.05))
			if randf() < 0.22:
				_rac(p, 0.3)
		var r := _r_vong()
		for q: Node3D in _quai():
			var x := (q.position - _cho_nguoi()) * Vector3(1, 0, 1)
			if t > 0.2 and x.length() < r + 0.55 and t >= dinh.get(q, -1.0):
				dinh[q] = t + 0.34
				_trung(q, 0.45, (x.normalized() if x.length() > 0.05 else huong) * 6.5)
				_toe(q.position + Vector3(0, 0.9, 0.1), 7)
		return
	if _mot_lan("toa"):
		_toa_ra()
	_bay_toa(delta)
	_song_lua()
	for c: Dictionary in cho_no:
		if c.luc >= 0.0 and t >= c.luc:
			c.luc = -1.0
			if is_instance_valid(c.q) and c.q.con_song() and _trung(c.q, 2.6, c.huong * 8.0, false, 6.4):
				_toe(c.q.position + Vector3(0, 1.0, 0.1), 16)


func _tam_vu(i: int) -> String:
	return "kn_nu_buom_vua" if i < SO_NGOAI else "kn_nu_buom_nho"


## Dang tay: mỗi con quái có một con bướm bay thẳng tới, những con còn lại toả đều.
func _toa_ra() -> void:
	tam_toa = _cho_nguoi()
	var ds := []
	for i in SO_NGOAI + SO_TRONG:
		var p := _cho_vong(i, t)
		var x := (p - tam_toa) * Vector3(1, 0, 1)
		dan.append({"ten": "vu%d" % i, "tam": _tam_vu(i), "p": p, "h": x.normalized(), "i": i, "nham": false})
	for q: Node3D in _quai():
		var x := (q.position - tam_toa) * Vector3(1, 0, 1)
		if x.length() > R_TOA:
			continue
		var h := x.normalized() if x.length() > 0.05 else huong
		cho_no.append({"q": q, "luc": t + 0.03 + maxf(x.length() - 1.0, 0.0) / TOC_SONG, "huong": h})
		var tot: Dictionary = {}
		for b: Dictionary in dan:
			if not b.nham and (tot.is_empty() or b.h.dot(h) > tot.h.dot(h)):
				tot = b
		if not tot.is_empty() and tot.h.dot(h) > 0.5:
			tot.nham = true
			tot.h = h
	for i in 34:
		var g := randf() * TAU
		hat.append({"p": tam_toa + Vector3(cos(g) * 1.2, 0.5, sin(g) * 1.2), "v": Vector3(cos(g) * randf_range(3.0, 8.0), randf_range(1.0, 3.6), sin(g) * randf_range(3.0, 7.0)), "luc": t + randf() * 0.08, "dai": randf_range(0.7, 1.3), "k": randi() % 24 if i % 2 else -1, "co": randi() % 3, "nam": false})
	_den(tam_toa + Vector3(0, 1.2, 0.8), 3.2, 7.5, 0.5)
	tran.rung(0.35)
	if not cho_no.is_empty():
		_dung_hinh(0.05)


func _bay_toa(delta: float) -> void:
	var v := t - t_no
	for b: Dictionary in dan:
		if v > 1.0:
			_tat(b.ten)
			continue
		b.p += b.h * 10.5 * exp(-2.6 * v) * delta
		b.p.y += (0.5 + 2.2 * v + b.get("len", 0.0) * exp(-2.0 * v)) * delta
		_mo(_con(b.ten, b.tam, b.p, b.h, int(t * 22.0) + b.i * 3, 1.0), (1.0 - v) / 0.4)
		if v < 0.5:
			_ghi_vet(b.vet if b.has("vet") else ("lon%d" if b.i < SO_NGOAI else "nho%d") % b.i, b.p + Vector3(0, -0.1, -0.05))


## Sóng lụa tròn lan sát đất: cho thấy đòn quét tới đâu.
func _song_lua() -> void:
	var v := t - t_no
	var con := clampf((0.62 - v) / 0.35, 0.0, 1.0)
	if con <= 0.0:
		return
	con *= smoothstep(0.02, 0.13, v)      # hiện dần khi đã rộng, khỏi thành cục lởm chởm dưới chân
	var r := minf(1.0 + v * TOC_SONG, r_song - 0.8 * exp(-3.0 * v))
	var cu := []
	for i in 65:
		var g := TAU * i / 64.0
		var nep := 0.5 + 0.5 * sin(g * 11.0 + v * 9.0)
		var h := Vector3(cos(g), 0, sin(g))
		var ra := r * (1.0 + 0.035 * sin(g * 7.0 - v * 6.0))
		var a := con * (0.55 + 0.35 * nep)
		var cao := minf(r / 3.5, 1.0)
		var n := tam_toa + Vector3(0, 0.08, 0)
		var moi := [n + h * ra + Vector3(0, (0.16 + 0.3 * nep) * cao, 0), n + h * (ra - 0.12) + Vector3(0, (0.1 + 0.2 * nep) * cao, 0), n + h * (ra - 0.55), n + h * maxf(ra - 1.5, 0.2), Color(LUA_SANG, a), Color(LUA, a), Color(LUA.lerp(LUA_TOI, 0.6 * (1.0 - nep)), a * 0.7), Color(LUA_TOI, 0.0)]
		if not cu.is_empty():
			for j in 3:
				_tu_giac(cu[j], moi[j], moi[j + 1], cu[j + 1], cu[4 + j], moi[4 + j], moi[5 + j], cu[5 + j])
		cu = moi


## Phấn vàng bắn ra chỗ bướm chạm.
func _toe(p: Vector3, n: int) -> void:
	for i in n:
		var g := randf() * TAU
		hat.append({"p": p, "v": Vector3(cos(g), sin(g), 0) * randf_range(1.2, 4.2), "luc": t, "dai": randf_range(0.3, 0.7), "k": randi() % 24 if i % 4 == 0 else -1, "co": randi() % 3, "nam": false})


## Đang múa mà bị đánh: đàn bướm gạt đi, đẩy lùi con vừa đánh. (nhan_vat.gd gọi khi mien)
func bi_chan(ai: Node3D) -> void:
	if so not in [1, 4] or t < dinh.get("do", -1.0):
		return
	t_do = t
	dinh["do"] = t + 0.12
	tran.rung(0.15)
	_gat.call_deferred(ai)


func _gat(ai: Node3D) -> void:
	if not is_instance_valid(ai) or not ai.con_song():
		return
	var x := (ai.position - _cho_nguoi()) * Vector3(1, 0, 1)
	var h := x.normalized() if x.length() > 0.05 else huong
	_toe(_cho_nguoi() + h * minf(x.length(), 1.4) + Vector3(0, 1.0, 0.1), 18)
	tran.hien_so(nguoi.position + Vector3(0 if so == 1 else -2.2, 0, 0), "Gạt" if so == 1 else "Đỡ", LUA_SANG, 0.9)
	_trung(ai, 0.7, h * 10.0, true)
	dinh[ai] = t + 0.4


# ---------------------------------------------------------------- chiêu 3: Vạn Điệp Quy Tâm

## Chọn tâm xoáy: chỗ gom được nhiều quái nhất ở phía trước, không sát người (khỏi lùa quái vào mặt mình).
func _vao_xoay() -> void:
	t_no = moc[K_BUNG]
	quay0 = randf() * TAU
	r_song = R_BUNG + 0.6
	var ds := _quai().filter(func(q: Node3D) -> bool:
		var w := (q.position - goc) * Vector3(1, 0, 1)
		return w.length() < TAM_XA and (w.length() < 2.0 or w.normalized().dot(huong) > 0.1))
	var tam := goc + huong * 4.5
	var tot := 0
	for a: Node3D in ds:
		var gan := ds.filter(func(b: Node3D) -> bool: return ((b.position - a.position) * Vector3(1, 0, 1)).length() < R_HUT - 1.0)
		if gan.size() > tot:
			tot = gan.size()
			tam = gan.reduce(func(c: Vector3, b: Node3D) -> Vector3: return c + MatCao.san(b.position), Vector3.ZERO) / gan.size()
	if _co_dich():
		tam = MatCao.san(dich.position)
	var v := (tam - goc) * Vector3(1, 0, 1)
	var h := v.normalized() if v.length() > 0.3 and v.normalized().dot(huong) > 0.2 else huong
	tam_toa = goc + h * (minf(v.length(), 9.5) if _co_dich() else 4.5)


## Vòng bướm khép dần: từ xa bay về, rồi xoáy sát quanh đám quái. Phía có người thì ép sát lại, không quét ngang người.
func _cho_xoay(i: int, luc: float) -> Vector3:
	var u := clampf(luc / (t_no * 0.72), 0.0, 1.0)
	u = u * u * (3.0 - 2.0 * u)
	var g := quay0 + TAU * i / SO_XOAY + luc * (2.6 + 4.6 * u)
	var h := Vector3(cos(g), 0, sin(g))
	var bac := float(i * 4 % SO_XOAY) / SO_XOAY          # tầng cao thấp trong xoáy
	var r := lerpf(6.4, 2.3 + 0.7 * bac, u)
	var w := (goc - tam_toa) * Vector3(1, 0, 1)
	r = lerpf(r, minf(r, maxf(w.length() - 1.6, 1.5)), smoothstep(0.3, 0.85, h.dot(w.normalized())))
	var cao := (1.5 if mat == "xuong" else 2.7) * bac * u
	return tam_toa + h * r + Vector3(0, 0.75 + cao + 0.15 * sin(luc * 6.0 + i * 1.7), 0)


func _chay_xoay(delta: float) -> void:
	van = Vector3.ZERO
	if t < t_no:
		for i in SO_XOAY:
			var t0 := 0.03 + 0.014 * i
			if t < t0:
				continue
			var p := _cho_xoay(i, t)
			if i % 3 == 1:                 # vài con chui ra từ dây đàn, số còn lại nghe tiếng đàn mà bay về
				p = _tu_dan(p, t - t0, 0.6)
			_mo(_con("vu%d" % i, _tam_xoay(i), p, _cho_xoay(i, t + 0.02) - p, int(t * 20.0) + i * 3, 1.0), (t - t0) / 0.16)
			if i % 3 == 0:
				_ghi_vet("lon%d" % i, p + Vector3(0, -0.1, -0.05))
			if randf() < 0.2:
				_rac(p, 0.3)
		if t >= tc:
			_lua_quai()
			_xoay_dat(clampf((t - tc) / 0.2, 0.0, 1.0), lerpf(R_HUT, 3.0, clampf((t - tc) / (t_no - tc), 0.0, 1.0)))
		return
	if _mot_lan("bung"):
		_bung()
	_bay_toa(delta)
	_song_lua()
	_xoay_dat(clampf(1.0 - (t - t_no) / 0.15, 0.0, 1.0), 3.0)
	for c: Dictionary in cho_no:
		if c.luc >= 0.0 and t >= c.luc:
			c.luc = -1.0
			if is_instance_valid(c.q) and c.q.con_song() and _trung(c.q, 3.0, c.huong * 2.2, false, 9.0):
				_toe(c.q.position + Vector3(0, 1.0, 0.1), 14)


func _tam_xoay(i: int) -> String:
	return "kn_nu_buom_vua" if i % 3 == 0 else "kn_nu_buom_nho"


## Lùa quái: cuốn vòng cùng chiều bướm vào giữa bằng lực đẩy của chính con quái, nên không xuyên tường.
func _lua_quai() -> void:
	for q: Node3D in _quai():
		var x := (tam_toa - q.position) * Vector3(1, 0, 1)
		var xa_ := x.length()
		if xa_ > R_HUT:
			continue
		if t >= dinh.get(q, -1.0):         # bướm quật nhẹ từng nhịp: đau ít, khựng lại
			dinh[q] = t + 0.4
			_trung(q, 0.35, Vector3.ZERO)
			_toe(q.position + Vector3(0, 0.9, 0.1), 5)
		if xa_ > 0.05 and not q.so.has("nang"):      # quái to đứng yên, chỉ đau
			var h := x / xa_
			q.day = h * clampf((xa_ - 0.75) * 6.0, 0.0, 8.5) + Vector3(h.z, 0, -h.x) * 2.4 * clampf(xa_ - 0.5, 0.0, 1.0)


## Ba dải lụa xoáy trên mặt đất: cho thấy vùng bị lùa.
func _xoay_dat(con: float, r_ngoai: float) -> void:
	if con <= 0.0:
		return
	for k in 3:
		var cu := []
		for j in 25:
			var u := j / 24.0
			var g := quay0 + TAU * k / 3.0 + t * 5.0 - 2.3 * u
			var h := Vector3(cos(g), 0, sin(g))
			var r := lerpf(0.5, r_ngoai, u)
			var w := 0.34 * sin(PI * minf(1.0, u * 0.92 + 0.08)) * (0.75 + 0.25 * sin(u * 16.0 + t * 8.0))
			var a := con * 0.8 * minf(1.0, (1.0 - u) * 2.4)
			var p := tam_toa + h * r + Vector3(0, 0.07 + 0.01 * k, 0)
			var moi := [p + h * w, p + h * w * 0.6, p, p - h * w, Color(LUA_SANG, a), Color(LUA, a), Color(LUA.lerp(LUA_TOI, 0.4), a), Color(LUA_TOI, a * 0.5)]
			if not cu.is_empty():
				for m in 3:
					_tu_giac(cu[m], moi[m], moi[m + 1], cu[m + 1], cu[4 + m], moi[4 + m], moi[5 + m], cu[5 + m])
			cu = moi


func _bung() -> void:
	var gan := ((goc - tam_toa) * Vector3(1, 0, 1)).normalized()
	for i in SO_XOAY:
		var p := _cho_xoay(i, t)
		var h := ((p - tam_toa) * Vector3(1, 0, 1)).normalized()
		var ve_nguoi := h.dot(gan)
		if ve_nguoi > 0.0:                 # con nào hướng về phía người thì rẽ sang bên, không bay ngang mặt
			h = (h - gan * ve_nguoi * 1.25).normalized()
		dan.append({"ten": "vu%d" % i, "tam": _tam_xoay(i), "p": p, "h": h * 0.62, "i": i, "len": 2.6 if mat == "xuong" else 4.6, "vet": ("lon%d" if i % 3 == 0 else "nho%d") % i})
	for q: Node3D in _quai():
		var x := (q.position - tam_toa) * Vector3(1, 0, 1)
		if x.length() < R_BUNG:
			cho_no.append({"q": q, "luc": t + 0.02 + 0.03 * x.length(), "huong": x.normalized() if x.length() > 0.1 else huong})
	for i in 40:
		var g := randf() * TAU
		var r := randf_range(0.2, 1.8)
		hat.append({"p": tam_toa + Vector3(cos(g) * r, 0.3, sin(g) * r), "v": Vector3(cos(g) * randf_range(0.8, 3.4), randf_range(3.5, 9.0), sin(g) * randf_range(0.5, 2.0)), "luc": t + randf() * 0.1, "dai": randf_range(0.8, 1.5), "k": randi() % 24 if i % 2 else -1, "co": randi() % 3, "nam": false})
	_den(tam_toa + Vector3(0, 1.4, 0.8), 3.4, 7.0, 0.55)
	tran.rung(0.45)
	if not cho_no.is_empty():
		_dung_hinh(0.06)


# ---------------------------------------------------------------- tiếng đàn (dùng chung cả bộ)

## Chỗ tay chạm dây đàn, theo dáng đang đứng.
func _cho_dan(dang := "") -> Vector3:
	if dang == "":
		match so:
			0: dang = "om" if khung < 10 else "quy"
			1: dang = "om"
			2: dang = "om" if khung < 8 else "quy"
			4: dang = "quy" if khung < 6 else "bay"
			_: dang = "om" if khung < 6 else "bay" if khung < K_DAP else "quy"
	var h: String = mat
	if so == 3 and khung >= K_QUAY and mat == "len":
		h = "xuong"
	if so == 4 and khung >= 6 and khung < 30:
		h = "xuong"
	var x: Vector2 = TAY[dang][h]
	var cao: float = nguoi.hinh_danh.position.y - y_nguoi if so >= 3 and _trong_chieu() else 0.0
	return _cho_nguoi() + Vector3(x.x * (ben_nay if h == "trai" else 1.0) * NX, x.y * NY + cao, -0.12 if h == "len" else 0.12)


## Con bướm vừa sinh: từ dây đàn bay dần ra chỗ của nó.
func _tu_dan(p: Vector3, tuoi: float, giay: float) -> Vector3:
	return (_cho_dan() + Vector3(0, 0, -0.4)).lerp(p, smoothstep(0.0, 1.0, tuoi / giay)) if tuoi < giay else p


func _gay_dan() -> void:
	if not _trong_chieu():
		return
	for k: int in GAY[so]:
		if khung >= k and _mot_lan("gay%d" % k):
			var manh: bool = k == GAY[so][-1]
			var g := atan2(d.y, d.x)
			if so == 3 and k >= K_QUAY:
				g += PI
			elif so == 3 and k >= 6 and mat == "trai":
				g = -PI * 0.5          # đang bay: tiếng đàn dội xuống đầu quái
			elif so == 4 and k >= 6:
				g = 0.0 if GAY[so].find(k) % 2 else PI      # trong kén: tiếng đàn bật sang hai bên
			_am(_cho_dan(), g, 1.5 if manh else 1.0)


## Sóng âm: mấy dây cong song song bật ra từ dây đàn.
func _am(p: Vector3, g: float, co: float) -> void:
	song.append({"p": p, "g": g, "luc": t, "co": co})


func _ve_am() -> void:
	for s: Dictionary in song:
		var v: float = t - s.luc
		if v > 0.42:
			continue
		var con := clampf((0.42 - v) / 0.25, 0.0, 1.0)
		for j in 4:
			var r: float = (10.0 + 170.0 * v * s.co) - j * 6.5
			if r < 6.0:
				continue
			var P := []
			for i in 13:
				var g: float = s.g + 0.72 * (i / 6.0 - 1.0)
				P.append(s.p + Vector3(cos(g) * r * NX, sin(g) * r * 0.85 * NY, 0.05))
			_day(P, con * (1.0 - 0.18 * j), 1.6 if j == 0 else 0.95, true)


## Một dây đàn sáng: viền sẫm, lõi sáng. nhon: hai đầu thon.
func _day(P: Array, a: float, day_ := 1.0, nhon := false) -> void:
	var n := P.size()
	var O := []
	for i in n:
		var x: Vector3 = P[mini(i + 1, n - 1)] - P[maxi(i - 1, 0)]
		var m := Vector2(x.x / NX, (x.y - x.z * SAU) / NY)
		m = m.normalized() if m.length() > 0.001 else Vector2.RIGHT
		O.append(Vector3(-m.y * NX, m.x * NY, 0) * day_ * (sin(PI * (i + 0.6) / (n + 0.2)) if nhon else 1.0))
	for lop: Array in [[1.9, Color(LUA_TOI, a * 0.85), 0.0], [0.95, Color(LUA_SANG, a), 0.012]]:
		for i in n - 1:
			var b := Vector3(0, 0, lop[2])
			_tu_giac(P[i] + O[i] * lop[0] + b, P[i + 1] + O[i + 1] * lop[0] + b, P[i + 1] - O[i + 1] * lop[0] + b, P[i] - O[i] * lop[0] + b, lop[1], lop[1], lop[1], lop[1])


# ---------------------------------------------------------------- chiêu 4: Ngự Cầm Phi Điệp

## Bay vừa đủ để đáp ra sau lưng con xa nhất trong tầm.
func _vao_bay() -> void:
	t_no = moc[K_DANH]
	y_nguoi = nguoi.hinh_danh.position.y
	quang = 6.4
	var xa_nhat := 0.0
	for q: Node3D in _quai():
		var x := (q.position - goc) * Vector3(1, 0, 1)
		var s := x.dot(huong)
		if s > 0.0 and s < 5.6 and (x - huong * s).length() < R_DAY:
			xa_nhat = maxf(xa_nhat, s)
	if xa_nhat > 0.0:
		quang = clampf(xa_nhat + 2.2, 6.2, 7.6)


func _chay_bay(delta: float) -> void:
	van = Vector3.ZERO
	var t_dap: float = moc[K_DAP]
	mien = t >= tc - 0.06 and t < t_dap + 0.15
	if t >= tc and _trong_chieu():
		var u := clampf((t - tc) / (t_dap - tc), 0.0, 1.0)
		var u0 := clampf((t - delta - tc) / (t_dap - tc), 0.0, 1.0)
		if u0 < 1.0:
			_di(quang * lerpf(u, smoothstep(0.0, 1.0, u), 0.6), quang * lerpf(u0, smoothstep(0.0, 1.0, u0), 0.6), delta)
		_nang(CAO_BAY * smoothstep(0.0, 0.34, u) * (1.0 - smoothstep(0.62, 1.0, u)))
		if khung >= K_QUAY and _mot_lan("quay"):
			ben_nay = -ben
			if mat == "trai":
				nguoi.hinh.flip_h = not nguoi.hinh.flip_h
			elif mat == "len":
				nguoi.huong = "xuong"
			tran.rung(0.12)
	if t >= tc and t < t_no:
		da_bay = ((_cho_nguoi() - goc) as Vector3).length()
		if duong.is_empty() or da_bay > duong[-1].s + 0.08:
			duong.append({"s": da_bay, "p": _cho_nguoi(), "y": _cho_dan().y, "luc": t})
	_buom_sinh()
	_buom_nang(t_dap)
	if t < tc:
		return
	if t < t_no:
		_vuong_day()
	elif _mot_lan("dut"):
		_dut_day()
	_ve_khuong()
	_ve_not()
	_ve_roi()
	if t >= t_no:
		_bay_toa(delta)
	for c: Dictionary in cho_no:
		if c.luc >= 0.0 and t >= c.luc:
			c.luc = -1.0
			if is_instance_valid(c.q) and c.q.con_song():
				c.q.cham = minf(c.q.cham, 0.45)
				if _trung(c.q, 3.0, c.huong * 2.5, false, 8.5):
					_toe(c.q.position + Vector3(0, 1.0, 0.1), 16)


## Lúc ôm đàn gảy: bướm nhỏ chui ra từ dây, toả ra hai bên thấp hơn mặt.
func _buom_sinh() -> void:
	for i in 4:
		var ten := "sinh%d" % i
		var v := t - 0.07 - 0.045 * i
		if v < 0.0 or v > 0.4 or not _trong_chieu():
			_tat(ten)
			continue
		var g: float = [-0.5, 0.45, -1.1, 2.7, 3.7][i]
		var h := Vector3(cos(g) * ben, sin(g) * 0.7, 0)
		var p := _cho_dan() + h * (2.3 * v / (v + 0.25)) + Vector3(0, 0.1 * sin(v * 14.0 + i), -0.3)
		_mo(_con(ten, "kn_nu_buom_nho", p, h, int(t * 20.0) + i * 3, 1.0), minf(v / 0.08, (0.4 - v) / 0.15))


## Đôi bướm lớn nâng hai đầu đàn, luôn ở sau lưng người. Đáp xuống thì bay đi.
func _buom_nang(t_dap: float) -> void:
	var v := t - t_dap
	for i in 2:
		var ten := "nang%d" % i
		if t < tc - 0.1 or v > 0.4:
			_tat(ten)
			continue
		var x := 1.0 if i else -1.0
		var p := _cho_nguoi() + Vector3(x * (36.0 + 90.0 * maxf(v, 0.0)) * NX, 30.0 * NY + (nguoi.hinh_danh.position.y - y_nguoi if _trong_chieu() else 0.0) + 3.0 * maxf(v, 0.0), -0.2)
		_mo(_con(ten, "kn_nu_buom_vua", p, Vector3(x, 0.55, 0), int(t * 22.0), 1.0), minf((t - tc + 0.1) / 0.1, 1.0 - maxf(v, 0.0) / 0.4))
	if t < t_dap and randf() < 0.7:
		_rac(_cho_dan() + Vector3(0, -0.4, -0.2), 0.7)


## Quái dưới đường bay: bướm trút xuống lần đầu, sau đó vướng dây thì lờ đờ.
func _vuong_day() -> void:
	for q: Node3D in _quai():
		if _cach_day(q).length() > R_DAY:
			continue
		if not dinh.has(q):
			dinh[q] = t + 0.5
			roi_xuong.append({"ten": "roi%d" % roi_xuong.size(), "q": q, "p": _cho_dan(), "luc": t})
		elif t >= dinh[q]:
			dinh[q] = t + 0.4
			q.lam_cham(1.5, HO_PHACH)
			_trung(q, 0.3, Vector3.ZERO)


func _cach_day(q: Node3D) -> Vector3:
	var h := ((_cho_nguoi() - goc) as Vector3).normalized() if da_bay > 0.3 and duong.size() < 3 else huong if duong.is_empty() else ((duong[-1].p - goc) as Vector3).normalized()
	var x := (q.position - goc) * Vector3(1, 0, 1)
	return x - h * clampf(x.dot(h), 0.0, da_bay)


func _ve_roi() -> void:
	for r: Dictionary in roi_xuong:
		var v: float = (t - r.luc) / 0.17
		if r.has("xong") or not is_instance_valid(r.q):
			_tat(r.ten)
			continue
		var den: Vector3 = r.q.position + Vector3(0, 0.9, 0.12)
		if v >= 1.0:
			r.xong = true
			if r.q.con_song():
				r.q.lam_cham(1.8, HO_PHACH)
				_trung(r.q, 0.6, Vector3.ZERO)
				_toe(den, 10)
			continue
		_con(r.ten, "kn_nu_buom_nho", r.p.lerp(den, v * v * 0.5 + v * 0.5), den - r.p, int(t * 24.0), 1.0)


## Điểm trên khuông nhạc: dây i (0-4), cách chỗ xuất phát s mét dọc đường bay.
func _khuong(i: int, s: float) -> Vector3:
	var a: Dictionary = duong[0]
	var b: Dictionary = duong[-1]
	for x: Dictionary in duong:
		if x.s <= s:
			a = x
		else:
			b = x
			break
	var f := clampf((s - a.s) / maxf(b.s - a.s, 0.01), 0.0, 1.0)
	var p: Vector3 = a.p.lerp(b.p, f)
	p.y = lerpf(lerpf(a.y, b.y, f), goc.y + (0.55 if mat == "len" else 1.2), smoothstep(0.0, 0.42, t - lerpf(a.luc, b.luc, f)))       # nhả ra rồi thì chùng xuống ngang thân quái
	var dau := clampf((da_bay - s) / (1.7 if mat == "trai" else 3.2), 0.0, 1.0)
	var rong := lerpf(2.0, 11.0 if mat == "trai" else 17.0, smoothstep(0.0, 1.0, dau)) * lerpf(0.3, 1.0, smoothstep(0.0, 1.4, s))
	var rung_ := 0.7 * sin(s * 5.0 + t * 30.0 + i * 1.7)
	var tg: float = moc[19]
	if t >= tg:                        # tiếng gảy chạy dọc dây, từ đàn về phía quái
		var x := s - (da_bay - (t - tg) * 34.0)
		rung_ += 6.0 * exp(-x * x * 0.22) * sin(s * 4.2 + t * 45.0 + i * 2.0) + 1.3 * sin(s * 5.5 - t * 50.0 + i)
	var lech_ := (i - 2) * rong + rung_ * dau
	p += Vector3(-d.y * NX, d.x * NY, 0) * lech_
	return p.lerp(_cho_dan(), 1.0 - smoothstep(0.0, 1.0, (da_bay - s) / (1.1 if mat == "trai" else 2.4))) if t < t_no else p


func _ve_khuong() -> void:
	if duong.size() < 3 or t > t_no + 0.26:
		return
	var v := t - t_no
	for i in 5:
		var P := []
		for j in 37:
			var s := da_bay * j / 36.0
			var p := _khuong(i, s)
			if v > 0.0:                # dây đứt: văng lên, tản ra
				p += Vector3(sin(s * 4.0 + i * 2.0) * 1.6, 2.5 + 2.0 * sin(s * 3.0 + i), 0) * v
			P.append(p)
		if v <= 0.0:
			_day(P, minf(1.0, (t - tc) / 0.15))
		else:
			for j in range(0, 36, 9):
				_day(P.slice(j, j + 9), clampf(1.0 - v / 0.26, 0.0, 1.0), 1.0, true)


## Nốt thứ j nằm ở đâu trên đường bay.
func _cho_not(j: int) -> float:
	return quang * (0.1 + (0.68 if mat == "trai" else 0.46) * j / (SO_NOT - 1))


func _ve_not() -> void:
	if t >= t_no or duong.size() < 3:
		return
	for j in SO_NOT:
		var s := _cho_not(j)
		if da_bay < s + 0.5:
			continue
		var ten := "vu%d" % j
		if not dinh.has(ten):
			dinh[ten] = t
			dinh[ten + "p"] = _cho_dan()
		var u := clampf((t - dinh[ten]) / 0.2, 0.0, 1.0)
		var p: Vector3 = dinh[ten + "p"].lerp(_khuong(j * 2 % 5, s) + Vector3(0, 0.12, 0.05), smoothstep(0.0, 1.0, u))
		_con(ten, "kn_nu_buom_nho", p, Vector3(0.25 if j % 2 else -0.25, 1.0, 0), int(t * (20.0 if u < 1.0 or t > moc[19] else 9.0)) + j * 3, 1.0)


func _dut_day() -> void:
	var nua := goc.lerp(_cho_nguoi(), 0.5)
	for j in SO_NOT:
		var s := _cho_not(j)
		if s > da_bay - 0.5:
			continue
		var h := Vector3(-d.y, 0, -d.x).normalized() * (1.0 if j % 2 else -1.0) - huong * (0.25 + 0.5 * (1.0 - s / quang))
		dan.append({"ten": "vu%d" % j, "tam": "kn_nu_buom_nho", "p": _khuong(j * 2 % 5, s), "h": h.normalized() * 0.6, "i": j, "len": 3.2 if mat == "trai" else 2.4})
		for k in 5:
			hat.append({"p": _khuong(k, s), "v": Vector3(randf_range(-1.6, 1.6), randf_range(2.4, 6.5), randf_range(-1.0, 1.0)), "luc": t + (da_bay - s) * 0.02, "dai": randf_range(0.7, 1.4), "k": randi() % 24 if k % 2 else -1, "co": randi() % 3, "nam": false})
	for q: Node3D in _quai():
		var x := _cach_day(q)
		if x.length() < R_DAY + 0.3:
			cho_no.append({"q": q, "luc": t + 0.02 + minf((q.position - _cho_nguoi()).length() * 0.02, 0.18), "huong": (x.normalized() if x.length() > 0.2 else Vector3.ZERO) - huong * 0.4})
	_den(nua + Vector3(0, 1.4, 0.8), 3.2, 7.5, 0.55)
	tran.rung(0.45)
	if not cho_no.is_empty():
		_dung_hinh(0.06)


# ---------------------------------------------------------------- chiêu 5: Hổ Phách Lưu Ly

func _vao_ken() -> void:
	t_no = moc[K_PHA]
	quay0 = randf() * TAU
	y_nguoi = nguoi.hinh_danh.position.y
	_them_nut(goc, 0.62, 0.0)
	for i in 11:                       # tinh thể quanh chỗ quỳ; ngay trước mặt thì chừa ra cho thấy đàn
		var g := TAU * i / 11.0 + 0.2
		if sin(g) > 0.72:
			continue
		_them_tinh(goc + Vector3(cos(g) * 1.95, 0, sin(g) * 1.5), 2 if sin(g) > 0.2 else i % 3, 0.05 + 0.03 * ((i * 4) % 11), t_no, 0.85, cos(g) < 0.0)


func _chay_ken(delta: float) -> void:
	van = Vector3.ZERO
	mien = t >= tc - 0.12 and t < t_no + 0.9
	var v := t - t_no
	if _trong_chieu():
		var cao := 0.12 * smoothstep(tc, tc + 0.25, t) + 0.05 * sin((t - tc) * 4.0) * float(t > tc and v < 0.0)
		if v >= 0.0:
			cao = 0.12 + 0.62 * (1.0 - pow(1.0 - minf(v / 0.22, 1.0), 3.0))
			cao *= 1.0 - smoothstep(0.62, moc[30] - t_no, v)
		_nang(cao)
		if khung >= 6 and khung < 30 and mat != "xuong" and _mot_lan("quay"):      # vào kén thì quay mặt ra
			lat_cu = nguoi.hinh.flip_h
			nguoi.huong = "xuong"
			nguoi.hinh.flip_h = false
		if khung >= 30 and mat != "xuong" and _mot_lan("quay_lai"):
			nguoi.huong = mat
			nguoi.hinh.flip_h = lat_cu
	if t >= tc and _mot_lan("khep"):
		_den(goc + Vector3(0, 2.0, 1.0), 2.4, 5.5, 0.5)
		tran.rung(0.2)
		for q: Node3D in _quai():          # kén khép: con nào đứng sát thì bị dội ra
			var x := (q.position - goc) * Vector3(1, 0, 1)
			if x.length() < 2.4:
				_trung(q, 0.5, (x.normalized() if x.length() > 0.05 else huong) * 7.0)
	if v < 0.0 and t >= tc:
		for k: int in K_HOI:
			if khung >= k and _mot_lan("hoi%d" % k):
				_hoi_mau()
		if randf() < 0.3:
			_rac(goc + Vector3(randf_range(-1.6, 1.6), randf_range(1.0, 4.5), 0.4), 0.2)
	_ve_ken()
	_buom_ken()
	if v >= 0.0:
		if _mot_lan("pha"):
			_pha_ken()
		_canh_lon(v)
		_bay_toa(delta)
		_song_lua()
	_ve_tinh()
	_ve_nut()
	_ve_manh(delta)
	_ve_vong_am()
	for c: Dictionary in cho_no:
		if c.luc >= 0.0 and t >= c.luc:
			c.luc = -1.0
			if is_instance_valid(c.q) and c.q.con_song() and _trung(c.q, 3.6, c.huong * 5.0, false, 8.0):
				_toe(c.q.position + Vector3(0, 1.0, 0.1), 14)


## Mỗi tiếng đàn trong kén hồi một ít máu, dây đàn toả một vòng trên đất.
func _hoi_mau() -> void:
	vong_am.append(t)
	if not _trong_chieu():
		return
	var them := minf(nguoi.mau_toi_da * HOI_MOI_TIENG, nguoi.mau_toi_da - nguoi.mau)
	if them >= 0.5:
		nguoi.mau += them
		tran.hien_so(goc + Vector3(1.7, 1.2, 0), "+%d" % roundi(them), Color(0.55, 1.0, 0.5), 0.9)


func _ve_ken() -> void:
	var con: bool = t < t_no and t >= moc[3]
	if con and ken.is_empty():
		for i in 2:
			var n := MeshInstance3D.new()
			var m := QuadMesh.new()
			m.size = Vector2(112.0 * NX, 140.0 * NY)
			var vl := ShaderMaterial.new()
			vl.shader = preload("res://chien_dau/ho_phach.gdshader")
			vl.set_shader_parameter("anh", load("res://chien_dau/kn_nu_ken.png"))
			vl.render_priority = i * 2
			vl.set_shader_parameter("lung", 1.0 - i)
			n.mesh = m
			n.material_override = vl
			n.top_level = true
			n.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
			n.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
			add_child(n)
			n.global_position = goc + Vector3(0, 66.0 * NY, 0.45 if i else -0.4)
			ken.append(n)
	for i in ken.size():
		var n: MeshInstance3D = ken[i]
		n.visible = con
		if not con:
			continue
		var vl: ShaderMaterial = n.material_override
		var nut_ := 0 if t < moc[14] else 1 if t < moc[17] else 2 if t < moc[19] else 3
		vl.set_shader_parameter("khung", float(1 + nut_) if i else 0.0)
		vl.set_shader_parameter("hien", clampf((t - moc[3]) / (tc + 0.1 - moc[3]), 0.0, 1.0) * 1.04)
		vl.set_shader_parameter("chop", maxf(clampf(1.0 - (t - t_do) / 0.18, 0.0, 1.0), 0.8 * smoothstep(t_no - 0.15, t_no, t)))
		vl.set_shader_parameter("quet", fposmod(t - tc, 0.75) / 0.75 * 2.4 - 0.4 if i else -1.0)
		n.scale = Vector3.ONE * (1.0 + 0.05 * smoothstep(t_no - 0.15, t_no, t))


## Bướm sinh từ dây đàn, bay lượn hai bên và sau kén.
func _cho_ken(i: int, luc: float) -> Vector3:
	var g := quay0 + TAU * i / SO_KEN + luc * 2.3
	return goc + Vector3(cos(g) * 3.0, 2.3 - 1.5 * sin(g) + 0.2 * sin(luc * 5.0 + i * 2.0), sin(g) * 2.2)


func _buom_ken() -> void:
	if t >= t_no:
		return
	for i in SO_KEN:
		var t0 := 0.06 + 0.05 * i
		if t < t0:
			continue
		var p := _tu_dan(_cho_ken(i, t), t - t0, 0.4)
		_mo(_con("vu%d" % i, "kn_nu_buom_nho", p, _cho_ken(i, t + 0.02) - _cho_ken(i, t), int(t * 18.0) + i * 3, 1.0), (t - t0) / 0.1)
		if randf() < 0.15:
			_rac(p, 0.2)


## Vòng dây đàn lan trên đất theo từng tiếng gảy.
func _ve_vong_am() -> void:
	for luc: float in vong_am:
		var v := t - luc
		if v > 0.6:
			continue
		for j in 3:
			var r := 1.7 + 4.2 * v - j * 0.24
			var P := []
			for i in 49:
				var g := TAU * i / 48.0
				P.append(goc + Vector3(cos(g) * r, 0.07 + 0.03 * sin(g * 9.0 + t * 20.0), sin(g) * r))
			_day(P, clampf((0.6 - v) / 0.4, 0.0, 1.0) * (0.9 - 0.2 * j), 0.8)


func _pha_ken() -> void:
	tam_toa = goc
	r_song = R_PHA + 0.5
	_them_nut(goc, 1.0, t)
	for vong_: Array in [[2.3, 7, 0.0], [3.5, 11, 0.06], [4.7, 14, 0.12]]:      # tinh thể mọc lan ra thành ba vòng
		for i: int in vong_[1]:
			var g: float = TAU * (i + 0.5 * vong_[1] / 7.0) / vong_[1] + randf_range(-0.12, 0.12)
			var r: float = vong_[0] + randf_range(-0.2, 0.2)
			if sin(g) < -0.55 and absf(cos(g)) < 0.5 and r < 3.0:      # khuất sau cánh
				continue
			_them_tinh(goc + Vector3(cos(g) * r, 0, sin(g) * r * 0.92), 2 if r < 3.0 and sin(g) > 0.5 else randi() % 3, t + vong_[2], t + 0.85 + vong_[2], 1.0, cos(g) < 0.0)
	for i in 54:                       # mảnh kén vỡ văng ra
		var g := randf() * TAU
		var p := Vector3(cos(g) * 1.75, 2.9 + sin(g) * 2.5, 0.3)
		manh.append({"p": goc + p, "v": Vector3(cos(g) * randf_range(2.5, 8.0), sin(g) * 4.0 + randf_range(1.0, 4.5), randf_range(-1.5, 2.0)), "luc": t, "dai": randf_range(0.6, 1.1), "g": randf() * TAU, "w": randf_range(-9.0, 9.0), "c": randf_range(2.0, 6.0), "m": randf()})
	for i in SO_KEN + 6:
		var g := quay0 + TAU * i / SO_KEN + t * 2.3 if i < SO_KEN else TAU * (i + 0.5) / 6.0
		var h := Vector3(cos(g), 0, sin(g))
		if h.z > 0.6 and absf(h.x) < 0.5:
			h = Vector3(0.75 * (1.0 if h.x >= 0.0 else -1.0), 0, 0.6).normalized()
		dan.append({"ten": "vu%d" % i, "tam": "kn_nu_buom_nho" if i % 3 else "kn_nu_buom_vua", "p": _cho_ken(i, t) if i < SO_KEN else goc + h * 1.8 + Vector3(0, 1.6, 0), "h": h * 0.85, "i": i, "len": 1.6})
		if i % 3 == 0:
			_tat("vu%d" % i)
			dan[-1].ten = "vua%d" % i
	for q: Node3D in _quai():
		var x := (q.position - goc) * Vector3(1, 0, 1)
		if x.length() < R_PHA:
			cho_no.append({"q": q, "luc": t + 0.03 + x.length() * 0.035, "huong": x.normalized() if x.length() > 0.05 else huong})
	_den(goc + Vector3(0, 2.2, 1.2), 4.2, 9.0, 0.7)
	tran.rung(0.6)
	if not cho_no.is_empty():
		_dung_hinh(0.07)


## Đôi cánh hổ phách bung ra sau lưng, vỗ một nhịp rồi tan thành bụi.
func _canh_lon(v: float) -> void:
	if v > 1.12:
		_tat("canh_hp")
		return
	var k := 0
	for m: float in [0.03, 0.06, 0.1, 0.15]:
		k += int(v >= m)
	if v > 0.4:
		k = [5, 5, 4, 6, 7, 6, 4, 5, 5, 4, 4][mini(int((v - 0.4) / 0.065), 10)]
	var co := 0.35 + 0.65 * (1.0 - pow(1.0 - minf(v / 0.2, 1.0), 3.0)) + 0.08 * sin(PI * clampf((v - 0.1) / 0.25, 0.0, 1.0))
	var y: float = 58.0 * NY + (nguoi.hinh_danh.position.y - y_nguoi if _trong_chieu() else 0.0)
	var s := _lop("canh_hp", "kn_nu_canh_hp", k, goc + Vector3(0, y + 14.0 * NY * co, -0.45), Vector2.RIGHT, co, 0.85)
	s.material_override.set_shader_parameter("phat", 0.8 + 0.25 * clampf(1.0 - v / 0.3, 0.0, 1.0))
	_mo(s, (1.12 - v) / 0.34)
	var sang := clampf(1.0 - v / 0.55, 0.0, 1.0)
	if sang > 0.0:                     # tia sáng toả sau cánh
		var g0 := goc + Vector3(0, y, -0.6)
		for i in 14:
			var g := TAU * i / 14.0 + 0.1 + v * 0.3
			var w := 0.05 + 0.035 * (i % 3)
			var r := (6.5 if i % 2 else 5.0) * minf(1.0, 0.4 + v * 5.0)
			var a := g0 + Vector3(cos(g - w), sin(g - w), 0) * r
			var b := g0 + Vector3(cos(g + w), sin(g + w), 0) * r
			var c1 := Color(LUA_SANG, 0.42 * sang)
			var c2 := Color(LUA, 0.0)
			_tu_giac(g0, a, b, g0, c1, c2, c2, c1)


func _them_tinh(p: Vector3, k: int, luc: float, tan_: float, co: float, lat: bool) -> void:
	tinh.append({"ten": "tinh%d" % tinh.size(), "p": p, "k": k + (3 if lat else 0), "luc": luc, "tan": tan_, "co": co * randf_range(0.9, 1.1)})


func _ve_tinh() -> void:
	for c: Dictionary in tinh:
		if t < c.luc or t > c.tan + 0.3:
			_tat(c.ten)
			continue
		var u := clampf((t - c.luc) / 0.14, 0.0, 1.0)
		var len_ := 1.0 - pow(1.0 - u, 3.0) + 0.12 * sin(PI * u)
		var cao: float = 56.0 * NY * c.co
		var s := _lop(c.ten, "kn_nu_tinh", c.k, c.p + Vector3(0, cao * (len_ - 0.5) - 0.06, 0), Vector2.RIGHT, c.co, 0.7)
		s.material_override.set_shader_parameter("cat", Vector4(0, 1, 0, goc.y + 0.02))      # phần còn dưới đất thì chưa hiện
		s.material_override.set_shader_parameter("phat", 0.7 + 0.3 * (1.0 - u))
		_mo(s, 1.0 - (t - c.tan) / 0.3)
		if t >= c.tan and not c.has("vo"):
			c.vo = true
			for i in 4:
				manh.append({"p": c.p + Vector3(randf_range(-0.3, 0.3), randf_range(0.3, 1.2), 0.05), "v": Vector3(randf_range(-2.0, 2.0), randf_range(1.0, 4.0), randf_range(-0.5, 0.5)), "luc": t, "dai": randf_range(0.3, 0.6), "g": randf() * TAU, "w": randf_range(-9.0, 9.0), "c": randf_range(1.5, 3.0), "m": randf()})


## Mảnh hổ phách: tam giác xoay, một nửa sáng một nửa sẫm.
func _ve_manh(delta: float) -> void:
	for m: Dictionary in manh:
		var v: float = t - m.luc
		m.v.y -= 11.0 * delta
		m.p += m.v * delta
		if m.p.y < goc.y + 0.08:
			m.p.y = goc.y + 0.08
			m.v = Vector3(m.v.x * 0.4, absf(m.v.y) * 0.3, m.v.z * 0.4)
		m.g += m.w * delta
		var a := clampf((m.dai - v) / 0.25, 0.0, 1.0)
		var D3 := []
		for j in 3:
			var g: float = m.g + [0.0, 2.3, 4.0][j]
			var r: float = m.c * [1.3, 0.8, 1.0][j]
			D3.append(m.p + Vector3(cos(g) * r * NX, sin(g) * r * NY, 0))
		var giua: Vector3 = (D3[1] + D3[2]) * 0.5
		var toi := Color(0.88, 0.48, 0.13, a)
		var sang := Color(1.0, 0.84, 0.45, a) if m.m < 0.7 else Color(LUA_SANG, a)
		_tu_giac(D3[0], D3[1], giua, giua, sang, sang, sang, sang)
		_tu_giac(D3[0], giua, D3[2], D3[2], toi, toi, toi, toi)
	manh = manh.filter(func(m: Dictionary) -> bool: return t - m.luc < m.dai)


func _them_nut(p: Vector3, co: float, luc: float) -> void:
	var n := MeshInstance3D.new()
	var m := PlaneMesh.new()
	m.size = Vector2(264.0 * NX, 144.0 * NY / SAU) * co
	var vl := ShaderMaterial.new()
	vl.shader = preload("res://chien_dau/hoa_dat.gdshader")
	vl.set_shader_parameter("anh", load("res://chien_dau/kn_nu_nut.png"))
	vl.set_shader_parameter("luoi", Vector2(4, 1))
	vl.render_priority = -1
	n.mesh = m
	n.material_override = vl
	n.top_level = true
	n.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	n.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	add_child(n)
	n.global_position = p + Vector3(0, 0.03 + 0.004 * nut_dat.size(), 0)
	nut_dat.append({"n": n, "vl": vl, "luc": luc})


func _ve_nut() -> void:
	for i in nut_dat.size():
		var h: Dictionary = nut_dat[i]
		var v: float = t - h.luc
		var het: float = t_no + (0.1 if i == 0 else 1.5)
		h.n.visible = t < het
		h.vl.set_shader_parameter("khung", float(mini(3, int(v / (0.09 if i == 0 else 0.035)))))
		h.vl.set_shader_parameter("sang", clampf(1.0 - v / 0.4, 0.0, 1.0))
		h.vl.set_shader_parameter("mo", clampf((het - t) / (0.1 if i == 0 else 0.6), 0.0, 1.0))


# ---- lụa, phấn, cánh hoa (một lưới, một lần vẽ)

func _ghi_vet(ten: String, p: Vector3) -> void:
	if not vet_bay.has(ten):
		vet_bay[ten] = []
	vet_bay[ten].append({"p": p, "luc": t})


func _ve_vet() -> void:
	for ten: String in vet_bay:
		var lon := ten.begins_with("lon")
		var dai := 0.85 if lon else 0.42
		var ds: Array = vet_bay[ten]
		while not ds.is_empty() and t - ds[0].luc > dai:
			ds.pop_front()
		if ds.size() < 3:
			continue
		var ph := 0.0 if ten.ends_with("0") else 2.4
		var L := []
		for a: Dictionary in ds:
			var tuoi: float = (t - a.luc) / dai
			var k := sin(a.luc * 13.0 + ph)
			L.append([a.p + Vector3(0, k * 0.26 * tuoi - (0.35 * tuoi * tuoi if lon else 0.0), 0), tuoi, k])
		var n := L.size()
		var cu := []
		for i in n:
			var x: Vector3 = L[mini(i + 1, n - 1)][0] - L[maxi(i - 1, 0)][0]
			var m := Vector2(x.x, x.y - x.z * SAU)
			m = m.normalized() if m.length() > 0.001 else Vector2.RIGHT
			var tuoi: float = L[i][1]
			var w := (0.36 if lon else 0.17) * pow(1.0 - tuoi, 0.6) * minf(1.0, tuoi * 7.0 + 0.1) * (0.66 + 0.34 * cos(L[i][2] * 1.6 + ph))
			var o := Vector3(-m.y, m.x, 0) * w
			var a := 0.86 * clampf((1.0 - tuoi) * 2.2, 0.0, 1.0)
			var nep: float = 0.5 + 0.5 * L[i][2]
			var moi := [L[i][0] + o, L[i][0] + o * 0.72, L[i][0], L[i][0] - o, Color(LUA_SANG, a), Color(LUA, a), Color(LUA.lerp(LUA_TOI, 0.25 + 0.4 * nep), a), Color(LUA_TOI, a)]
			if not cu.is_empty():
				for j in 3:
					_tu_giac(cu[j], moi[j], moi[j + 1], cu[j + 1], cu[4 + j], moi[4 + j], moi[5 + j], cu[5 + j])
			cu = moi


func _tu_giac(a: Vector3, b: Vector3, c: Vector3, e: Vector3, ma: Color, mb: Color, mc: Color, me: Color, u := Vector2(-1, -1), co := Vector2.ZERO) -> void:
	D.append_array([a, b, c, a, c, e])
	M.append_array([ma, mb, mc, ma, mc, me])
	var x := u + Vector2(co.x, 0)
	UVS.append_array([u, x, u + co, u, u + co, u + Vector2(0, co.y)])


## Rắc một hạt phấn: rơi xuống đất, nằm lấp lánh chờ tiếng đàn.
func _rac(p: Vector3, toa: float) -> void:
	hat.append({"p": p, "v": Vector3(randf_range(-toa, toa), randf_range(-0.5, 0.3), randf_range(-toa, toa) * 0.5), "luc": t, "dai": 1.7 if t > tc else 0.5, "k": -1, "co": randi() % 3, "nam": true})


func _ve_hat(delta: float) -> void:
	for h: Dictionary in hat:
		var v: float = t - h.luc
		if v < 0.0:
			continue
		if h.k >= 0:                   # cánh hoa: bật lên rồi chao xuống
			h.v = h.v.lerp(Vector3(sin(v * 5.0 + h.k) * 0.9, -1.1, 0), 1.0 - exp(-3.4 * delta))
		elif h.nam:
			h.v = h.v.lerp(Vector3(0, -1.5, 0), 1.0 - exp(-2.0 * delta))
		else:
			h.v *= exp(-2.2 * delta)
		h.p += h.v * delta
		if h.p.y < goc.y + 0.05:
			h.p.y = goc.y + 0.05
			h.v = Vector3.ZERO
		var con := clampf((h.dai - v) / 0.35, 0.0, 1.0)
		if con <= 0.0:
			continue
		if h.k >= 0:
			var k: int = (h.k / 8) * 8 + (h.k + int(v * 12.0)) % 8
			_vuong(h.p, 12.0, 12.0, Color(1, 1, 1, con), Vector2(k % 8 / 8.0, k / 8 / 3.0), Vector2(1.0 / 8.0, 1.0 / 3.0))
			continue
		var lap: float = 0.5 + 0.5 * sin(t * 13.0 + h.p.x * 9.0 + h.p.z * 5.0)
		var c := LUA.lerp(LUA_SANG, lap)
		c.a = con * (0.55 + 0.45 * lap)
		_vuong(h.p, 1.0 + h.co, 1.0 + h.co, c)
		if h.co == 2 and lap > 0.6:    # hạt to loé thành dấu cộng
			_vuong(h.p, 7.0, 1.0, c)
			_vuong(h.p, 1.0, 7.0, c)
	hat = hat.filter(func(h: Dictionary) -> bool: return t - h.luc < h.dai)


## Ô vuông w x h điểm ảnh, đứng nhìn thẳng máy quay như mọi hình trong game.
func _vuong(p: Vector3, w: float, h: float, c: Color, u := Vector2(-1, -1), co := Vector2.ZERO) -> void:
	var x := Vector3(w * NX * 0.5, 0, 0)
	var y := Vector3(0, h * NY * 0.5, 0)
	_tu_giac(p - x + y, p + x + y, p + x - y, p - x - y, c, c, c, c, u, co)


func _dung_luoi() -> void:
	var m: ArrayMesh = luoi.mesh
	m.clear_surfaces()
	if D.is_empty():
		return
	var a := []
	a.resize(Mesh.ARRAY_MAX)
	a[Mesh.ARRAY_VERTEX] = D
	a[Mesh.ARRAY_COLOR] = M
	a[Mesh.ARRAY_TEX_UV] = UVS
	m.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, a)


## Nhân vật gọi khi có con đánh tới lúc đang miễn thương.
func do_don(ai: Node3D) -> void:
	if ai != null:
		bi_chan(ai)


## Nâng hình người lên cao h (m) so với lúc đứng đất. Bản game mới tự đặt độ cao mỗi nhịp theo biến cao của chieu_chung.gd nên báo cả cho nó.
func _nang(h: float) -> void:
	nguoi.hinh_danh.position.y = y_nguoi + h
	if "cao" in self:
		set("cao", h)
