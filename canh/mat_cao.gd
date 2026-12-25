class_name MatCao
extends Node3D
## Mặt cao đi lên được (đài đấu, bục). Nhân vật hỏi MatCao.cao_tai(x, z) mỗi khung hình.
## Toạ độ x, z tính theo thế giới (nút đặt ở gốc). Mép không có bậc phải chặn bằng hộp va chạm riêng.

## Mặt phẳng cao: (x0, z0, rộng, sâu).
@export var mat := Rect2()
## Âm = vùng thấp hơn mặt đất (đường dưới chân bậc); khi đó phia_thap là phía còn ở mức 0.
@export var cao := 1.0
## Các bậc lên: mỗi bậc một vùng (x0, z0, rộng, sâu), dốc đều từ 0 lên `cao`.
@export var bac: Array[Rect2] = []
## Phía thấp của từng bậc: "nam" (z lớn), "bac" (z nhỏ), "tay" (x nhỏ), "dong" (x lớn).
@export var phia_thap: PackedStringArray = []
## Cầu vòm chạy theo trục x: cao nhất ở giữa, hai đầu sát đất.
@export var vom := false
## Mặt phẳng hình bất kỳ (sàn quanh thân cây, mặt gốc cây): các đỉnh (x, z), cao bằng `cao`.
@export var da_giac: PackedVector2Array = []
## > 0: quanh da_giac có bậc thoải dần xuống đất, rộng bấy nhiêu; bước lên được từ mọi phía.
@export var doc_ra := 0.0
## Cầu treo: từng cặp điểm đầu, điểm cuối (x, y, z); giữa cầu võng xuống `cau_vong`.
@export var cau: PackedVector3Array = []
@export var cau_rong := 2.0
@export var cau_vong := 0.5

static var tat_ca: Array[MatCao] = []


func _enter_tree() -> void:
	tat_ca.append(self)


func _exit_tree() -> void:
	tat_ca.erase(self)


static func cao_tai(x: float, z: float) -> float:
	var y := 0.0
	var thap := 0.0
	for m in tat_ca:
		var v := m.lay(x, z)
		y = maxf(y, v)
		thap = minf(thap, v)
	return y if y > 0.0 else thap


func lay(x: float, z: float) -> float:
	var p := Vector2(x, z)
	if mat.has_point(p):
		if vom:
			var u := (x - mat.get_center().x) / (mat.size.x / 2.0)
			return cao * (1.0 - u * u)
		return cao
	if da_giac.size() > 2 and Geometry2D.is_point_in_polygon(p, da_giac):
		return cao
	if doc_ra > 0.0:
		var gan := INF
		for i in da_giac.size():
			gan = minf(gan, p.distance_to(Geometry2D.get_closest_point_to_segment(p, da_giac[i], da_giac[(i + 1) % da_giac.size()])))
		if gan < doc_ra:
			return cao * (1.0 - gan / doc_ra)
	for i in range(0, cau.size() - 1, 2):
		var a := Vector2(cau[i].x, cau[i].z)
		var d := Vector2(cau[i + 1].x, cau[i + 1].z) - a
		var u := (p - a).dot(d) / d.length_squared()
		if u >= 0.0 and u <= 1.0 and absf((p - a).cross(d.normalized())) <= cau_rong / 2.0:
			return lerpf(cau[i].y, cau[i + 1].y, u) - cau_vong * 4.0 * u * (1.0 - u)
	for i in bac.size():
		var r := bac[i]
		if not r.has_point(p):
			continue
		var t := 0.0
		match phia_thap[i] if i < phia_thap.size() else "nam":
			"nam": t = (r.end.y - z) / r.size.y
			"bac": t = (z - r.position.y) / r.size.y
			"tay": t = (x - r.position.x) / r.size.x
			"dong": t = (r.end.x - x) / r.size.x
		return clampf(t, 0.0, 1.0) * cao
	return 0.0
