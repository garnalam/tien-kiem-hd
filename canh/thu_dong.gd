class_name ThuDong
extends Node3D
## Một con thú vẽ quay phải, đứng trong cảnh như nhân vật (bắt sáng, đổ bóng). Dùng chung cho canh/dan_bo.gd, canh/bo_huc.gd.

const SHADER := preload("res://nhan_vat/khoi.gdshader")
const PX := 0.0416667
var hinh: Sprite3D
var vl: ShaderMaterial
var phai := true


## chan: số điểm ảnh từ tâm ô xuống chân.
static func tao(anh: Texture2D, khoi: Texture2D, cot: int, chan: float, bong_goc: Node3D, bong_rong: float) -> ThuDong:
	var t := ThuDong.new()
	var s := Sprite3D.new()
	s.texture = anh
	s.hframes = cot
	s.pixel_size = PX
	s.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	s.scale = Vector3(0.88, 1.05, 1.0)
	s.position.y = chan * PX * 1.05 + 0.02
	s.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_ON
	t.vl = ShaderMaterial.new()
	t.vl.shader = SHADER
	t.vl.set_shader_parameter("anh", anh)
	t.vl.set_shader_parameter("khoi", khoi)
	s.material_override = t.vl
	t.hinh = s
	t.add_child(s)
	if bong_goc:
		var b: Node3D = bong_goc.duplicate()
		b.scale = Vector3(bong_rong, 1.0, 1.15)
		t.add_child(b)
	return t


func quay(sang_phai: bool) -> void:
	if sang_phai == phai:
		return
	phai = sang_phai
	hinh.flip_h = not phai
	vl.set_shader_parameter("lat", 1.0 if phai else -1.0)


func khung(k: int) -> void:
	if hinh.frame != k:
		hinh.frame = k


func dat(x: float, z: float) -> void:
	position = Vector3(x, MatCao.cao_tai(x, z), z)


## Người đi lấn vào thân con thú thì bị đẩy dạt ra, không kẹt và không đi xuyên qua.
static func day_nguoi(nv: CharacterBody3D, tam: Vector3, nua_x: float, nua_z: float, delta: float) -> void:
	var d := nv.position - tam
	var u := Vector2(d.x / nua_x, d.z / nua_z)
	var l := u.length()
	if l >= 1.0 or absf(d.y) > 2.0:
		return
	var h := Vector3(u.x / nua_x, 0.0, u.y / nua_z)
	if h.length() < 0.001:
		h = Vector3(0, 0, 1)
	nv.move_and_collide(h.normalized() * minf((1.0 - l) * minf(nua_x, nua_z), 9.0 * delta))
