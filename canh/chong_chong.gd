extends Node3D
## Đồ chơi gió ở Vân Đảo: chong chóng quay nhanh chậm theo từng đợt gió, bia giấy treo trong khung lắc nhẹ.
## Các nút con tên "Cc..." thì quay tròn, tên "Bia..." thì lắc quanh chỗ treo.

var t := 0.0
var toc: Dictionary = {}


## Sức gió ở x lúc này (0..1): từng đợt chạy từ tây sang đông.
func gio(x: float) -> float:
	var a := sin(t * 0.55 - x * 0.05) * 0.5 + 0.5
	return clampf(0.22 + a * a * 0.85 + 0.12 * sin(t * 1.9 - x * 0.2), 0.1, 1.2)


func _process(delta: float) -> void:
	t += delta
	for n: Node3D in get_children():
		var x := n.position.x
		var g := gio(x)
		if String(n.name).begins_with("Cc"):
			# có đà: gió lặng thì quay chậm dần chứ không đứng khựng
			var v: float = lerpf(toc.get(n.name, 2.0), g * 7.5, 1.0 - exp(-0.9 * delta))
			toc[n.name] = v
			n.rotation.z -= v * delta
		else:
			n.rotation = Vector3(sin(t * 1.7 + x) * 0.05 * g, n.rotation.y, sin(t * 1.25 + x * 2.0) * 0.055 * g)
