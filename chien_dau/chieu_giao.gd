extends "res://chien_dau/chieu_chung.gd"
## Đồ nghề chung cho 5 chiêu của giáo nam và giáo nữ.


## Vectơ trong cảnh -> trên màn hình (điểm ảnh, x phải, y lên).
func _man(v: Vector3) -> Vector2:
	return Vector2(v.x / NX, (v.y - v.z * SAU) / NY)


## Sang ngang so với hướng đánh: đánh ngang thì về phía trước màn hình, đánh dọc thì sang phải.
func _ngang() -> Vector3:
	var n := Vector3(-huong.z, 0, huong.x)
	return -n if (mat == "trai" and n.z < 0.0) or (mat != "trai" and n.x < 0.0) else n


## Lớp hình có điểm neo (cột, hàng) của ô đặt đúng tại p. dat: nằm sát mặt đất, ai đứng trên cũng ở trước.
func _neo(ten: String, tam: String, k: int, p: Vector3, neo: Vector2, dat := false) -> Sprite3D:
	var s := _lop(ten, tam, k, p, Vector2(ben, 0), 1.0, 1.12)
	var co := Vector2(s.texture.get_width() / float(s.hframes), s.texture.get_height() / float(s.vframes))
	s.offset = Vector2(co.x * 0.5 - neo.x, neo.y - co.y * 0.5)
	if dat:
		s.material_override.set_shader_parameter("lui", 1.5)
	return s


## Đưa hình lại gần máy quay dz mét mà chỗ trên màn hình giữ nguyên.
func _gan(p: Vector3, dz: float) -> Vector3:
	return p + Vector3(0, dz * SAU, dz)


## Kéo người tới đúng quãng phải tới (nhịp khựng khi trúng đòn làm hụt thì bù lại).
func _toi(quang: float, delta: float, lui := 0.0) -> void:      # lui: được đi giật lùi nhanh tới đâu (m/giây)
	van = Vector3.ZERO
	if _trong_chieu():
		van = huong * clampf((quang - (_cho_nguoi() - goc).dot(huong)) / delta, -lui, 70.0)


# ---------------------------------------------------------------- chiêu phát lại ảnh động duyệt: dời cả vùng vào đúng con quái đang nhắm

const KX := 54.5            # một mét trên ảnh động duyệt: ngang, sâu (điểm)
const KZ := 29.7

var tam_goc := Vector2.INF  # vùng chính rơi ở đâu trong ảnh động (điểm duyệt); INF: chiêu này không dời
var tam_cach := 1.0         # chỗ đó cách người bao nhiêu mét
var keo_dich := Vector2.ZERO     # đang dời bao nhiêu điểm duyệt
var keo_chot := 0.0         # tới giây này thì vùng đánh nằm yên, thôi bám theo con quái
var keo_quanh := 2.5        # quanh vùng chính bao nhiêu mét thì dời nguyên khối
var keo_tu := 0.0           # trước giây này hình còn ở quanh người
var keo_chan := false       # người cũng đi tới chỗ đó: quãng đi dài ngắn theo con quái
var keo_noi := {}           # đánh dọc: hình nổi (không có chỗ đứng trên đất) của nhịp này đang cách người bao xa, dò theo hướng ngang
var keo_noi_tb := {}


## don: bảng đòn của hướng này, i: đòn chính. quanh, tu, chan: xem trên.
func _dat_tam(bang_: GDScript, i: int, quanh: float, tu := 0.0, chan := false) -> void:
	var ds: Array = bang_.DON[mat]
	tam_goc = Vector2(ds[i][1], ds[i][2])
	tam_cach = _toi_goc(tam_goc)
	keo_quanh = quanh
	keo_tu = tu
	keo_chan = chan
	keo_chot = ds[i][0]
	for e: Array in ds:      # đòn đầu tiên rơi quanh đó thì chốt chỗ
		if e[6] == 0 and Vector2((e[1] - tam_goc.x) / KX, (e[2] - tam_goc.y) / KZ).length() < 1.5:
			keo_chot = minf(keo_chot, e[0])
	keo_chot -= 0.05
	if mat != "trai":
		_do_hinh_noi(bang_)
	_bam_dich(1.0)


func _toi_goc(p: Vector2) -> float:
	return p.x / KX if mat == "trai" else p.y / KZ * signf(huong.z)


func _do_hinh_noi(bang_: GDScript) -> void:
	var b: Array = bang_.BUOC.trai
	var v: Array = bang_.VE.trai
	var ds: Array = bang_.DON.trai
	var g := tam_goc
	for e: Array in ds:      # đòn chính của hướng ngang: đòn mạnh nhất rơi cùng lúc
		if absf(e[0] - keo_chot - 0.05) < 0.4:
			g = Vector2(e[1], e[2])
	var tl := tam_cach / maxf(g.x / KX, 0.5)
	for k in b.size() - 1:
		for j in range(b[k], b[k + 1]):
			var s: float = v[j * 6 + 1] / KX * tl
			keo_noi[k * 100000 + int(v[j * 6])] = s
			keo_noi_tb[int(v[j * 6])] = s


## Bám theo con quái đang nhắm; muot: 1 = tới ngay.
func _bam_dich(muot: float) -> void:
	if tam_goc == Vector2.INF or not _co_dich():
		return
	var w := dich.position - goc
	var p: Vector2
	if mat == "trai":
		var f := w.x * ben
		p = Vector2(f * KX - lech.x * 2.0, (w.z - f * get("ke")) * KZ)
	else:
		p = Vector2((w.x - absf(w.z) * get("ke")) * KX - lech.x * 2.0, w.z * KZ)
	keo_dich = keo_dich.lerp(p - tam_goc, muot)


## Chỗ đang cách người s mét trong ảnh động thì dời bao nhiêu điểm duyệt; chan_: người đang tới đâu trong ảnh động (m).
func _keo_o(s: float, chan_ := 0.0) -> Vector2:
	if tam_goc == Vector2.INF:
		return Vector2.ZERO
	var cn := _keo_nguoi(chan_)
	return cn.lerp(keo_dich, clampf((s - chan_) / maxf(tam_cach - keo_quanh - chan_, 0.3), 0.0, 1.0))


## Chân người đang tới chan_ mét thì dời bao nhiêu.
func _keo_nguoi(chan_: float) -> Vector2:
	return keo_dich * clampf(chan_ / tam_cach, 0.0, 1.0) if keo_chan and tam_goc != Vector2.INF else Vector2.ZERO


## Dời một hình của nhịp k: id: số hình, (cx, cy): tâm hình, dk: chỗ đứng trên đất (từ 9000 là hình nổi).
func _keo_hinh(k: int, id: int, cx: float, cy: float, dk: int, chan_: float) -> Vector2:
	if tam_goc == Vector2.INF:
		return Vector2.ZERO
	if t < keo_tu:
		return _keo_nguoi(chan_)
	var s := cx / KX
	if mat != "trai":
		if dk < 9000:
			s = dk / KZ * signf(huong.z)
		else:
			var dau_ := k * 100000 + id
			s = keo_noi.get(dau_, keo_noi_tb.get(id, (cy + 70.0) / KZ * signf(huong.z)))
	return _keo_o(s, chan_)


## Trúng mọi con quanh tam, mỗi con một lần cho mỗi đợt. Trả về có trúng con nào không.
func _vung(tam: Vector3, rong: float, nhan: float, hat: float, dot := "", day_ra := 6.0) -> bool:
	var trung := false
	_ghi_tam(tam, rong, nhan)
	for q: Node3D in _quai():
		var w := _lech_don(q, tam)
		if w.length() > rong or (dot != "" and da.has([dot, q])):
			continue
		da[[dot, q]] = true
		if _trung(q, nhan, (w.normalized() if w.length() > 0.2 else huong) * (day_ra if hat > 0.0 else 0.4), hat > 0.0, hat):
			trung = true
	return trung
