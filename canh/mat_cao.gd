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
	_hen_ve()


func _exit_tree() -> void:
	tat_ca.erase(self)
	_hen_ve()


const O_VE := 0.25                     # một ô của tấm hình độ cao rộng bấy nhiêu mét
const SO_O := 80000.0                  # cảnh quá rộng thì ô to ra, cả hình không quá bấy nhiêu ô (vào cảnh khỏi khựng)
const NAC := 0.35                      # trên bậc: hình vẽ là từng nấc vuông, nhô cao hơn mặt dốc trong máy tới chừng này
static var hinh_san: ImageTexture
static var cho_ve := false


## Cả cảnh vào hoặc ra cùng lúc thì chỉ vẽ lại một lần.
static func _hen_ve() -> void:
	if not cho_ve:
		cho_ve = true
		ve_san.call_deferred()


## Vẽ độ cao sàn của cả cảnh thành một tấm hình cho shader của chiêu (chien_dau/san.gdshaderinc).
static func ve_san() -> void:
	cho_ve = false
	var ca := Rect2()
	for m in tat_ca:
		if m.cao > 0.0 or m.cau.size() > 0:
			ca = m.vung() if ca.size == Vector2.ZERO else ca.merge(m.vung())
	if ca.size.x <= 0.0 or ca.size.y <= 0.0:
		RenderingServer.global_shader_parameter_set("san_vung", Vector4.ZERO)
		return
	var o := maxf(O_VE, sqrt(ca.get_area() / SO_O))
	ca = ca.grow(o * 2.0)
	var co := Vector2i((ca.size / o).ceil())
	var so := PackedFloat32Array()       # mỗi ô hai số: cao bao nhiêu, có phải đất dốc không
	so.resize(co.x * co.y * 2)
	for m in tat_ca:
		if m.cao <= 0.0 and m.cau.is_empty():
			continue
		var v := m.vung()
		var a := Vector2i(((v.position - ca.position) / o).floor()).max(Vector2i.ZERO)
		var b := Vector2i(((v.end - ca.position) / o).ceil()).min(co)      # mặt tí hon đứng lẻ có thể nằm ngoài vùng vẽ
		for j in range(a.y, b.y):
			for i in range(a.x, b.x):
				var k := (j * co.x + i) * 2
				var y := m.lay(ca.position.x + (i + 0.5) * o, ca.position.y + (j + 0.5) * o)
				if m.dat_doc():
					if y > 0.0:
						so[k + 1] = 1.0
				elif y > 0.0 and y < m.cao and not m.vom and m.cau.is_empty():
					y = minf(y + NAC, m.cao)
				so[k] = maxf(so[k], y)
	hinh_san = ImageTexture.create_from_image(Image.create_from_data(co.x, co.y, false, Image.FORMAT_RGF, so.to_byte_array()))
	RenderingServer.global_shader_parameter_set("san_canh", hinh_san)
	RenderingServer.global_shader_parameter_set("san_vung", Vector4(ca.position.x, ca.position.y, 1.0 / (co.x * o), 1.0 / (co.y * o)))


## Đất dốc theo ảnh (canh/mat_cao_anh.gd): cồn cát, sườn đồi không bao giờ che chiêu.
func dat_doc() -> bool:
	return false


## Hình chữ nhật (x, z) phủ kín mặt này cùng các bậc của nó.
func vung() -> Rect2:
	var r := mat if minf(mat.size.x, mat.size.y) > 0.2 else Rect2()      # mặt tí hon chỉ để giữ chỗ cho bậc
	for b in bac:
		r = b if r.size == Vector2.ZERO else r.merge(b)
	for p in da_giac:
		var o := Rect2(p, Vector2.ZERO).grow(maxf(doc_ra, 0.01))
		r = o if r.size == Vector2.ZERO else r.merge(o)
	for p in cau:
		var o := Rect2(Vector2(p.x, p.z), Vector2.ZERO).grow(cau_rong)
		r = o if r.size == Vector2.ZERO else r.merge(o)
	return r


static func cao_tai(x: float, z: float) -> float:
	var y := 0.0
	var thap := 0.0
	for m in tat_ca:
		var v := m.lay(x, z)
		y = maxf(y, v)
		thap = minf(thap, v)
	return y if y > 0.0 else thap


## Chỗ p trên mặt sàn (đài, bậc, đất): giữ x, z, lấy đúng độ cao của sàn ở đó.
static func san(p: Vector3) -> Vector3:
	return Vector3(p.x, cao_tai(p.x, p.z), p.z)


## Kéo điểm p vào trong hình `dg` (đang ở trong thì giữ nguyên, ở ngoài thì về chỗ gần nhất trên mép).
static func kep(p: Vector2, dg: PackedVector2Array) -> Vector2:
	if Geometry2D.is_point_in_polygon(p, dg):
		return p
	var gan := p
	var it := INF
	for i in dg.size():
		var q := Geometry2D.get_closest_point_to_segment(p, dg[i], dg[(i + 1) % dg.size()])
		if q.distance_to(p) < it:
			it = q.distance_to(p)
			gan = q
	return gan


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
