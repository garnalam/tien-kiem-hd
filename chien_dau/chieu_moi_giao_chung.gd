extends "res://chien_dau/chieu_moi.gd"
## Đồ nghề chung của các bản chiêu Giáo (Cung cũng mượn): mũi giáo sáng, vết đâm, mặt đất nứt, buông con quái đang bị mang.

const MAY := Vector3(0, 0.545, 0.839)      # hướng nhìn về máy quay


# ---------------- hình chung

## Đặt hình nằm ngang (đầu hình bên phải) chỉ theo hướng h, mặt xoay về máy quay.
func _dat_ngang(s: Sprite3D, p: Vector3, h: Vector3, co: float) -> void:
	var x := h.normalized()
	var z := MAY - x * MAY.dot(x)
	z = z.normalized() if z.length() > 0.05 else Vector3.BACK
	s.flip_v = x.x < -0.01
	s.transform = Transform3D(Basis(x * 0.92 * co, z.cross(x) * 0.98 * co, z), p)


func _tam_hinh(ten: String, cot: int, hang: int, k := 0, phat := 1.15) -> Sprite3D:
	var s := DUNG_HINH.tao(ten, cot, hang, false)
	s.frame = k
	s.material_override.set_shader_parameter("phat", phat)
	s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	tran.add_child(s)
	DUNG_HINH.nen(s, _mat_san())
	return s


## Mũi giáo sáng đâm từ a theo hướng h, trượt `di_` mét rồi tan.
func _mui_sang(a: Vector3, h: Vector3, di_: float, co: float, giay := 0.2) -> void:
	var s := _tam_hinh("kn_gn_lao", 1, 1)
	_nhuom(s, VANG_KIM, 0.6)
	_dat_ngang(s, a, h, co)
	var tw := s.create_tween()
	tw.tween_property(s, "position", a + h.normalized() * di_, giay * 0.5).set_ease(Tween.EASE_OUT).set_trans(Tween.TRANS_CUBIC)
	tw.tween_method(DUNG_HINH.chinh.bind(s.material_override, "tan"), 0.0, 1.0, giay * 0.5)
	tw.tween_callback(s.queue_free)


func _nut(p: Vector3, co: float) -> void:
	var s: Sprite3D = tran.hieu_ung_dat("kn_dan_nut", 4, 1, 4, 128, 64, Vector2(64, 32), p, 5.0, randf() < 0.5, 1.1)
	s.scale *= co
	_nhuom(s, VANG_KIM, 0.3)


func _vet_dam(a: Vector3, h: Vector3, dai: float, rong_: float, giay := 0.2) -> void:
	var m: MeshInstance3D = _nhuom(tran.mat_phang("vet_dam", tran, h, Vector2(dai, rong_), 0.5), VANG_KIM)
	m.position = a + h * dai * 0.5 + Vector3(0, 0.95, 0)
	var tw := m.create_tween()
	tw.tween_method(DUNG_HINH.chinh.bind(m.material_override, "tan"), 0.0, 1.0, giay)
	tw.tween_callback(m.queue_free)


## Buông con đang bị mang: hất lên (luc > 0) hay đập xuống (luc < 0).
func _buong(q: Node3D, luc: float) -> void:
	if q.con_song():
		q.tung_len(luc)
	else:
		q.tha_ra()


func _mang_duoc(q: Variant) -> bool:
	return is_instance_valid(q) and q.con_song()
