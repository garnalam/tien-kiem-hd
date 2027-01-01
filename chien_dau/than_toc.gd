extends "res://chien_dau/buff_giao.gd"
## Chiêu 3 phái Giáo, Thần Tốc: ra đòn thường nhanh gấp DANH, chạy nhanh gấp CHAY; hai dải tua giáo bay sau lưng (ve_giao.gd). Tắt thì trả lại đúng tốc cũ.
const GIAY := 12.0
const DANH := 1.6
const CHAY := 1.4
var nhip := 0.0
var cu := Vector3.ZERO


static func cua(n: Node) -> Node3D:
	return dang_bat(n, "than_toc")


static func bat(n: CharacterBody3D, giay: float) -> Node3D:
	var k := cua(n)
	if k == null:
		k = load("res://chien_dau/than_toc.gd").new()
		n.he_danh *= DANH
		n.he_toc *= CHAY
		k.cu = n.position
		k._gan(n, "than_toc")
	k.con = giay
	k.ve.than(giay)
	return k


func _het() -> void:
	if is_instance_valid(nguoi):
		nguoi.he_danh /= DANH
		nguoi.he_toc /= CHAY
	if is_instance_valid(ve):
		ve.than_.clear()


func _nhip(delta: float) -> void:
	var v := (nguoi.position - cu) / maxf(delta, 0.001)
	cu = nguoi.position
	nhip -= delta
	if v.length() > 4.0 and v.length() < 30.0 and nhip <= 0.0:      # chạy: gió xé hai bên, bụi bật sau gót
		nhip = 0.07
		var h := v.normalized()
		ve.thoi(nguoi.position - h * 0.5, -h, 0.65, 2, 0.24, 5.0)
		ve.khoi(nguoi.position - h * 0.4 + Vector3(0, 0.08, 0), -h * 2.5, randf_range(0.1, 0.17), 0.35)
