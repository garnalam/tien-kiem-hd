extends "res://chien_dau/chieu_giao.gd"
## Phần chung của 5 chiêu trượng nam và trượng nữ: phát lại từng nhịp 0,03 giây của ảnh động đã duyệt (tools/ghep_truong_nam.py, tools/ghep_truong_nu.py ghi sẵn).
## Điểm duyệt = điểm ảnh của ảnh động duyệt tính từ chân người lúc ra chiêu: x về phía trước (ngang) / sang phải (xuống, lên), y xuống màn hình.

const NHIP := 0.03          # mỗi nhịp ghi của ảnh động duyệt
var MX := 54.5              # một mét trên ảnh động duyệt: ngang, sâu, cao (một điểm ảnh của hình = 2)
var MZ := 29.7
var MY := 45.7
var ti := 1.0               # người giờ to gấp mấy lần lúc duyệt chiêu (nhan_vat.gd CO_CHIEU): cả chiêu phóng theo
const SHADER_MO := preload("res://chien_dau/hinh_mo.gdshader")

var o_ve := 0               # đang vẽ hình thứ mấy trong bảng VE
var trong_mo := false       # hình đang mờ thì hòa màu thật (trượng nữ), không lấm tấm hạt
var ds_hu: Array            # bảng của 5 chiêu (chien_dau/truong_<nam|nu>_hu<n>.gd)
var ten_tam := ""           # tên tấm hình: <ten_tam><chiêu>_<k>.png
var hu: GDScript            # bảng của chiêu này
var tam: Array = []         # tấm hình
var lop: Array = []         # các lớp hình dùng lại mỗi nhịp
var theo_sat := false       # hình dính người cũng dời chỗ đứng theo khi chiêu dời
var ke := 0.0               # đánh chéo: đi tới 1 m theo hướng chính thì lệch sang bao nhiêu
var so_nhip := 0
var toc_max := 40.0         # người dời theo ảnh động nhanh nhất bao nhiêu m mỗi giây
var p_buoc: PackedInt32Array     # bảng của hướng này, đổi sang mảng gọn
var p_ve: PackedInt32Array
var p_nguoi: PackedInt32Array
var p_anh: PackedInt32Array
var p_an: PackedInt32Array


func _vao(_cach: float) -> void:
	hu = ds_hu[so]
	ti = nguoi.co_nguoi / nguoi.CO_CHIEU.get(nguoi.bo_hinh, nguoi.co_nguoi)
	MX /= ti
	MZ /= ti
	MY /= ti
	for i in hu.SO_TAM:
		tam.append(load("res://chien_dau/%s%d_%d.png" % [ten_tam, so + 1, i]))
	p_buoc = PackedInt32Array(hu.BUOC[mat])
	p_ve = PackedInt32Array(hu.VE[mat])
	p_nguoi = PackedInt32Array(hu.NGUOI[mat])
	p_anh = PackedInt32Array(hu.ANH)
	p_an = PackedInt32Array(hu.AN[mat])
	so_nhip = p_buoc.size() - 1
	dai_tong = dai_tong.duplicate()
	dai_tong[so] = so_nhip * NHIP - tc + 0.05
	if mat == "trai":
		ke = clampf(huong.z / maxf(absf(huong.x), 0.01), -1.0, 1.0)
	else:
		ke = clampf(huong.x / maxf(absf(huong.z), 0.01), -1.0, 1.0)


## Điểm duyệt (x, y trên đất) + cao bao nhiêu mét -> chỗ trong cảnh. Đánh chéo thì cả thế lệch theo hướng đánh thật.
func _the_gioi(x: float, y: float, cao_: float, theo_nguoi := true) -> Vector3:
	if theo_nguoi:
		x += lech.x * 2.0
		cao_ -= lech.y * 2.0 / MY
	if mat == "trai":
		var f := x / MX
		return goc + Vector3(f * ben, cao_, y / MZ + absf(f) * ke * signf(f))
	var s := y / MZ
	var toi := s * signf(huong.z)        # đi tới theo hướng đánh bao nhiêu mét
	return goc + Vector3(x / MX + toi * ke, cao_, s)


func _lop_moi(i: int) -> Sprite3D:
	while lop.size() <= i:
		var s := Sprite3D.new()
		s.region_enabled = true
		s.pixel_size = 0.0416667
		s.scale = Vector3(0.88 * ti, 1.05 * ti, 1.0)
		s.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
		s.top_level = true
		var vl := ShaderMaterial.new()
		vl.shader = DUNG_HINH.SHADER
		vl.set_shader_parameter("phat", 1.0)
		s.material_override = vl
		add_child(s)
		hinh["c%d" % lop.size()] = s
		lop.append(s)
	return lop[i]


var keo_chan_toi := 0.0     # người đang tới đâu trong ảnh động (m)
var no_rong := 1.0          # nhân bán kính trúng của các đòn


func _chay(delta: float) -> void:
	var k := mini(int(t / NHIP), so_nhip - 1)
	var u := clampf(t / NHIP - k, 0.0, 1.0)
	# người: chân đứng ở đâu, cao bao nhiêu
	var ng := p_nguoi
	var k2 := mini(k + 1, so_nhip - 1)
	var fx := lerpf(ng[k * 3], ng[k2 * 3], u)
	var fy := lerpf(ng[k * 3 + 1], ng[k2 * 3 + 1], u)
	var fk := lerpf(ng[k * 3 + 2], ng[k2 * 3 + 2], u)
	cao = maxf(0.0, (fk - fy) / MY)
	keo_chan_toi = _toi_goc(Vector2(fx, fk))
	if t < keo_chot:
		_bam_dich(1.0 - exp(-10.0 * delta))
	var dn := _doi_nguoi()
	fx += dn.x
	fk += dn.y
	van = Vector3.ZERO
	if _trong_chieu():
		var toi := _the_gioi(fx, fk, 0.0, false) - goc
		toi.y = 0.0
		van = (goc + toi - _cho_nguoi()) / delta
		van.y = 0.0
		van = van.limit_length(toc_max)
		goc2 = _cho_nguoi()
	_ve_nhip(k if k < so_nhip and t < so_nhip * NHIP else -1)
	an = k < so_nhip and t < so_nhip * NHIP and p_an[k] == 1
	# rung màn hình
	var r: float = hu.RUNG[mat][k]
	if r > 0.0 and t < so_nhip * NHIP:
		tran.rung(r * 0.05)
	# trúng đòn
	var ds: Array = hu.DON[mat]
	for i in ds.size():
		var e: Array = ds[i]
		if t < e[0] or not _mot_lan("don%d" % i):
			continue
		var trung := false
		var doi := _doi_don() + (_keo_o(_toi_goc(Vector2(e[1], e[2])), keo_chan_toi) if e[0] >= keo_tu else _keo_nguoi(keo_chan_toi))
		if e[6] == 1:
			trung = _doc_duong(absf((e[1] + doi.x) / MX if mat == "trai" else (e[2] + doi.y) / MZ), e[3], e[4], e[5], "don%d" % i)
		else:
			trung = _vung(_the_gioi(e[1] + doi.x, e[2] + doi.y, 0.0), e[3] * no_rong, e[4], e[5], "don%d" % i)
		if trung:
			_dung_hinh(0.03 if e[4] < 1.0 else 0.1)      # đòn nhỏ liên tục khựng ít cho khỏi lệch nhịp
			tran.rung(0.12 + 0.12 * e[4])


## Đặt mọi hình hiệu ứng của nhịp k (-1: tắt hết).
func _ve_nhip(k: int) -> void:
	# hình hiệu ứng của nhịp này
	var b := p_buoc
	var v := p_ve
	var a := p_anh
	var n := 0
	if k >= 0:
		var hk := p_nguoi[k * 3 + 2]
		for j in range(b[k], b[k + 1]):
			var o := j * 6
			o_ve = j
			var id := v[o]
			var s := _lop_moi(n)
			n += 1
			var tx: Texture2D = tam[a[id * 5]]
			if s.texture != tx:
				s.texture = tx
				s.material_override.set_shader_parameter("anh", tx)
			s.region_rect = Rect2(a[id * 5 + 1], a[id * 5 + 2], a[id * 5 + 3], a[id * 5 + 4])
			s.flip_h = mat == "trai" and ben < 0.0
			var cx := float(v[o + 1])
			var cy := float(v[o + 2])
			var dk := v[o + 3]
			var doi := _doi_cho(dk, cx, cy) + _keo_hinh(k, id, cx, cy, dk, keo_chan_toi)
			if doi.x == INF:      # hình này không dùng tới
				s.visible = false
				continue
			cx += doi.x
			cy += doi.y
			var vl: ShaderMaterial = s.material_override
			var sh: Shader = SHADER_MO if trong_mo and v[o + 4] < 97 else DUNG_HINH.SHADER
			if vl.shader != sh:
				vl.shader = sh
			vl.set_shader_parameter("san", v[o + 5] * 0.01 if v[o + 5] > 0 else 0.06)      # hình nằm trên đất: tầng mấy
			vl.set_shader_parameter("lui", 0.6 if dk == 9996 else 1.0)      # nổi: kéo về phía máy quay, đè lên cả quái đứng trước
			var gk := float((hk - 3 if dk == 9999 else hk + 3 if dk == 9996 else dk) + (doi.y if theo_sat or dk < 9000 else 0.0))
			gk = _sau_hinh(gk, dk, hk)
			s.global_position = _the_gioi(cx, gk, (gk - cy) / MY)
			vl.set_shader_parameter("tan", 1.0 - v[o + 4] / 100.0)
			s.visible = true
	for i in range(n, lop.size()):
		lop[i].visible = false


## Dời một hình của nhịp này đi bao nhiêu điểm duyệt (bộ chiêu nào muốn rơi đúng chỗ địch thì tự tính).
func _doi_cho(_dk: int, _cx: float, _cy: float) -> Vector2:
	return Vector2.ZERO


## Đổi chỗ đứng trên đất của hình đang vẽ (o_ve) để nó nằm trước / sau thứ khác, trên màn vẫn ở chỗ cũ. gk: đang đứng đâu, dk: ghi trong bảng, hk: chân người.
func _sau_hinh(gk: float, _dk: int, _hk: int) -> float:
	return gk


## Dời chỗ chân người của nhịp này (chiêu chạy tới sát địch rồi mới đánh).
func _doi_nguoi() -> Vector2:
	return _keo_nguoi(keo_chan_toi)


## Dời chỗ trúng đòn theo.
func _doi_don() -> Vector2:
	return Vector2.ZERO


## Trúng các con đứng dọc đường từ chỗ ra chiêu tới den mét, rộng mỗi bên rong mét.
func _doc_duong(den: float, rong: float, nhan: float, hat: float, dot: String) -> bool:
	var trung := false
	for q: Node3D in _quai():
		if da.has([dot, q]) or not _tren_duong(q, -0.5, den + 0.5, rong):
			continue
		da[[dot, q]] = true
		if _trung(q, nhan, huong * (5.0 if hat > 0.0 else 0.3), hat > 0.0, hat):
			trung = true
	return trung


func _nhin(v: Vector3) -> void:      # máy quay ngó theo chỗ đánh xa
	if tran.may_quay and "ngo_chieu" in tran.may_quay:
		tran.may_quay.ngo_chieu = v


## Trời tối lại (nữ thần trượng nữ hiện, Ngân Hà quạt nữ): hạ nắng và sáng nền, hiệu ứng tự phát sáng nên nổi hẳn lên.
## Sổ mức tối nằm chung trên tran: nhiều chiêu cùng làm tối thì lấy mức tối nhất, chiêu cuối cùng xong mới trả lại đúng nắng gốc.
func _toi_troi(muc: float) -> void:
	var so_toi: Dictionary = tran.get_meta("so_toi", {})
	if muc <= 0.0 and not so_toi.has(get_instance_id()):
		return
	if so_toi.is_empty():
		var nang: Array = []
		for d_: DirectionalLight3D in tran.get_parent().find_children("*", "DirectionalLight3D", true, false):
			nang.append([d_, d_.light_energy])
		tran.set_meta("nang_goc", [tran.moi_truong.ambient_light_energy if tran.moi_truong else 0.0, nang])
	if muc > 0.0:
		so_toi[get_instance_id()] = muc
	else:
		so_toi.erase(get_instance_id())
	tran.set_meta("so_toi", so_toi)
	var lon := 0.0
	for v: float in so_toi.values():
		lon = maxf(lon, v)
	var nang_goc: Array = tran.get_meta("nang_goc")
	if tran.moi_truong:
		tran.moi_truong.ambient_light_energy = nang_goc[0] * (1.0 - lon)
	for e: Array in nang_goc[1]:
		if is_instance_valid(e[0]):
			e[0].light_energy = e[1] * (1.0 - lon)
