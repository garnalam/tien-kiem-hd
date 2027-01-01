extends Node3D
## Hiện một phần bản đồ bên cạnh ngoài mép bản đồ đang đứng (chỉ để nhìn: không va chạm, không người, không cổng).
## Đặt bởi tools/noi_ban_do.py (node Ben/<ten map>); position = lệch của bản đồ bên cạnh so với bản đồ này.

@export_file("*.tscn") var canh := ""
@export var nua := Vector2(24, 24)       # nửa rộng / nửa sâu bản đồ đang đứng
@export var xa := 18.0                   # chỉ giữ đồ vật cách mép bản đồ này không quá bao nhiêu
@export var bo := PackedStringArray()    # loại vật không hiện (tên mô hình): đã đặt thật trong bản đồ đang đứng
@export var giu := PackedStringArray()   # loại vật luôn hiện dù cao (cổng, tường ở ngay lối đi): không thì bên này không tường, bên kia có
const NEN := ["NuiXa", "NuiGan", "TroiBac", "SuongBac"]   # cảnh xa phía bắc của bản đồ đang đứng


func _ready() -> void:
	var goc := (load(canh) as PackedScene).instantiate() as Node3D
	for n in goc.get_children():
		if n.name != "MatDat" and n.name != "VatThe":
			goc.remove_child(n)
			n.free()
	var vt := goc.get_node_or_null("VatThe")
	if vt:
		for v in vt.get_children():
			if _cach_mep(v) > xa or _loai(v) in bo:
				vt.remove_child(v)
				v.free()
				continue
			_bo_va_cham(v)
	add_child(goc)
	if position.z > 1.0 and vt:
		_bo_do_che(vt)
	_nhap_vat_lieu(goc)
	if position.z < -1.0:      # bản đồ bên cạnh ở phía bắc: đẩy núi xa / trời của bản đồ này ra sau nó
		var c := get_parent().get_parent()
		for t in NEN:
			var n := c.get_node_or_null(t) as Node3D
			if n:
				n.position.z += position.z


func _loai(v: Node) -> String:
	return String(v.name).rstrip("0123456789").trim_suffix("_")


## Chỗ gần nhất của vật cách mép bản đồ đang đứng bao xa. Đo theo khối hình chứ không theo tâm:
## tường thành là một khối bao quanh cả bản đồ, tâm ở giữa bản đồ nên đo theo tâm thì mất tường.
func _cach_mep(v: Node) -> float:
	if not v is Node3D:
		return 0.0
	var goc := (v as Node3D).position + position
	var hop := AABB(goc, Vector3.ZERO)
	var co := false
	for g in v.get_children():
		if g is MeshInstance3D and g.mesh:
			var a: AABB = Transform3D(Basis(), position) * ((v as Node3D).transform * ((g as Node3D).transform * (g.mesh as Mesh).get_aabb()))
			hop = a if not co else hop.merge(a)
			co = true
	var x := maxf(maxf(hop.position.x - nua.x, -nua.x - hop.end.x), 0.0)
	var z := maxf(maxf(hop.position.z - nua.y, -nua.y - hop.end.z), 0.0)
	return Vector2(x, z).length()


## Bản đồ bên cạnh ở phía nam nằm giữa máy quay và nhân vật: đồ cao quá thì che mất chỗ đi lại -> bỏ.
## Máy quay nhìn xuống 33-34 độ: vật cao h che mặt đất lùi về bắc ~1.48 h.
func _bo_do_che(vt: Node) -> void:
	var nv := get_parent().get_parent().get_node_or_null("NhanVat")
	if nv == null or not "gioi_han_max" in nv:
		return
	var z_di: float = nv.gioi_han_max.y - 3.0       # cho che lấn vào mép vùng đi lại tối đa 3 đơn vị
	for v in vt.get_children():
		if _loai(v) in giu:
			continue
		var hop := AABB()
		var co := false
		for g in v.find_children("*", "GeometryInstance3D", true, false):
			var a: AABB = (g as GeometryInstance3D).global_transform * (g as GeometryInstance3D).get_aabb()
			hop = a if not co else hop.merge(a)
			co = true
		if co and hop.position.z - get_parent().get_parent().global_position.z - 1.48 * hop.end.y < z_di:
			v.queue_free()


func _bo_va_cham(n: Node) -> void:
	if n is CollisionObject3D:
		(n as CollisionObject3D).collision_layer = 0
		(n as CollisionObject3D).collision_mask = 0
	for c in n.get_children():
		if c is CollisionShape3D:
			n.remove_child(c)
			c.free()
		else:
			_bo_va_cham(c)


## Đồ vật bên cạnh cũng mờ đi khi che nhân vật (như đồ vật của bản đồ này).
func _nhap_vat_lieu(goc: Node) -> void:
	var cam := get_parent().get_parent().get_node_or_null("MayQuay")
	if cam == null or not "vat_lieu_phu" in cam:
		return
	var ds: Array[ShaderMaterial] = cam.vat_lieu_phu
	for m in goc.find_children("*", "GeometryInstance3D", true, false):
		var vl = (m as GeometryInstance3D).material_override
		if vl is ShaderMaterial and not ds.has(vl) and vl != cam.vat_lieu and (vl as ShaderMaterial).shader and "nhan_vat" in (vl as ShaderMaterial).shader.code:
			ds.append(vl)
	cam.vat_lieu_phu = ds
