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


## Trúng mọi con quanh tam, mỗi con một lần cho mỗi đợt. Trả về có trúng con nào không.
func _vung(tam: Vector3, rong: float, nhan: float, hat: float, dot := "", day_ra := 6.0) -> bool:
	var trung := false
	for q: Node3D in _quai():
		var w := q.position - tam
		w.y = 0.0
		if w.length() > rong or (dot != "" and da.has([dot, q])):
			continue
		da[[dot, q]] = true
		if _trung(q, nhan, (w.normalized() if w.length() > 0.2 else huong) * (day_ra if hat > 0.0 else 0.4), hat > 0.0, hat):
			trung = true
	return trung
