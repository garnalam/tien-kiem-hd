extends RefCounted
## Lính đứng cạnh nhân vật trong nhiệm vụ: đâm thẳng một nhát vào con gần nhất trước mặt.

const TAM := 3.2


## Đâm con gần nhất quanh người n; phia khác 0 thì chỉ đâm con ở phía ấy. true = có trúng.
static func dam(n: Node3D, may: Node3D, sat: float, phia := Vector3.ZERO) -> bool:
	var gan: Node3D = null
	var xa := TAM
	for q in may.quai:
		if not is_instance_valid(q) or not q.con_song():
			continue
		var v: Vector3 = q.global_position - n.global_position
		v.y = 0.0
		if v.length() < xa and (phia == Vector3.ZERO or v.dot(phia) > -0.3):
			xa = v.length()
			gan = q
	if gan == null:
		return false
	var h: Vector3 = gan.global_position - n.global_position
	h.y = 0.0
	n.phai = h.x > 0.0
	may.nguoi.tran.no_vang(gan.global_position + Vector3(0, 0.9, 0.2), 0.45)
	gan.trung_don(sat, h.normalized() * 3.0)
	return true
