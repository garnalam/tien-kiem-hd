extends "res://chien_dau/chieu_truong_chung.gd"
## Đồ nghề chung của quạt nam và quạt nữ (phái cận chiến): đo chỗ địch đứng theo hướng đánh, đổi qua lại với ảnh động duyệt.


## Phía trước đi được bao nhiêu m nữa thì vướng tường hoặc hết bản đồ.
func _trong_truoc(xa_: float) -> float:
	var v := (Vector3(ben, 0, ke) if mat == "trai" else Vector3(ke, 0, signf(huong.z))) * xa_
	var hs := PhysicsShapeQueryParameters3D.new()
	var cau := SphereShape3D.new()
	cau.radius = 0.2       # nhỏ hơn người: đứng sát tường mà đi dọc tường thì không tính là vướng
	hs.shape = cau
	hs.transform = Transform3D(Basis(), goc + Vector3(0, 0.8, 0))
	hs.motion = v
	hs.collision_mask = 1
	var u: float = nguoi.get_world_3d().direct_space_state.cast_motion(hs)[0] if nguoi.collision_mask & 1 else 1.0
	for i: int in [0, 2]:
		var b: float = nguoi.gioi_han_max[i / 2] if v[i] > 0.0 else nguoi.gioi_han_min[i / 2]
		if absf(v[i]) > 0.01:
			u = minf(u, maxf(0.0, (b - goc[i]) / v[i]))
	return u * xa_


## Anh đi tới được bao nhiêu m trong ảnh động duyệt lúc giây tt.
func _di_goc(tt: float) -> float:
	var f := clampf(tt / NHIP, 0.0, so_nhip - 1.0)
	var k := int(f)
	var o := 0 if mat == "trai" else 2
	var v := lerpf(p_nguoi[k * 3 + o], p_nguoi[mini(k + 1, so_nhip - 1) * 3 + o], f - k)
	return v / MX if mat == "trai" else v / MZ * signf(huong.z)


func _truc(s: float) -> Vector2:      # s mét theo hướng chính -> điểm duyệt
	return Vector2(s * MX, 0) if mat == "trai" else Vector2(0, s * MZ * signf(huong.z))


## Chỗ đứng trong cảnh: tới d m, lệch ngang l m (ngang: về phía người xem; xuống, lên: sang phải).
func _o(d_: float, l: float) -> Vector3:
	if mat == "trai":
		return _the_gioi(d_ * MX, l * MZ, 0.0, false)
	return _the_gioi(l * MX, d_ * MZ * signf(huong.z), 0.0, false)


## Ngược lại: con quái đang đứng cách chỗ ra chiêu tới bao nhiêu, ngang bao nhiêu (m).
func _do(q: Node3D) -> Vector2:
	var w := q.position - goc
	if mat == "trai":
		return Vector2(w.x * ben, w.z - absf(w.x * ben) * ke * signf(w.x * ben))
	var s := w.z * signf(huong.z)
	return Vector2(s, w.x - s * ke)


func _em(x: float) -> float:
	return smoothstep(0.0, 1.0, x)
