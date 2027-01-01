extends RefCounted
## Đồ nghề hình của phái Đao: nét bút lông đen mép than đỏ, mực bắn, vòng sóng cam, hạt than. Dùng ở chieu_moi_dao.gd và bien_lua.gd.
## Hình vẽ bằng gen_ai/phac_thao_hieu_ung/lan_8/ve_dao.py.

const DUNG_HINH := preload("res://chien_dau/dung_hinh.gd")
const VONG := preload("res://chien_dau/vong_lan.gdshader")
const TAN := preload("res://chien_dau/tan_muc.gdshader")
const MAY := Vector3(0, 0.5456, 0.838)      # hướng về máy quay
## số khung, rộng, cao, điểm neo, mỗi giây mấy khung
const HINH := {
	"chem": [7, 169, 138, Vector2(74, 69), 20.0], "chem2": [7, 136, 122, Vector2(52, 61), 20.0],
	"cheo": [8, 214, 168, Vector2(98, 84), 20.0], "cheo2": [8, 182, 162, Vector2(74, 81), 20.0],
	"no": [9, 149, 150, Vector2(63, 62), 22.0], "no_nho": [9, 109, 83, Vector2(55, 39), 22.0], "no_to": [9, 273, 193, Vector2(136, 101), 22.0],
	"vong": [13, 176, 176, Vector2(88, 88), 20.0], "vong_nho": [12, 96, 96, Vector2(48, 48), 24.0], "vong_to": [13, 268, 268, Vector2(134, 134), 21.7],
	"bo": [8, 107, 121, Vector2(43, 94), 21.0], "bo_to": [9, 164, 169, Vector2(66, 142), 21.0],
	"song": [4, 71, 69, Vector2(39, 64), 18.0], "song_doc": [4, 104, 64, Vector2(52, 32), 18.0], "hao": [8, 84, 89, Vector2(42, 80), 13.3],
}


## Hình chạy một lượt rồi mất, mặt quay về máy quay. gan: kéo lại gần máy quay bấy nhiêu mét cho khỏi bị quái che.
static func hinh(tran: Node3D, ten: String, p: Vector3, co := 1.0, guong := false, gan := 1.0) -> Sprite3D:
	var h: Array = HINH[ten]
	return tran.hinh_dong("kn_dm_" + ten, h[0], 1, h[0], h[1], h[2], h[3], p + MAY * gan, h[4], guong, co, 1.0)


## Vòng bút nằm ngang quanh p. tu: góc bắt đầu quét; chieu: 1 quét thuận, -1 quét ngược.
static func vong(tran: Node3D, ten: String, p: Vector3, co := 1.0, tu := 0.0, chieu := 1.0, nhanh := 1.0) -> Sprite3D:
	var h: Array = HINH[ten]
	var s: Sprite3D = tran.hinh_dong("kn_dm_" + ten, h[0], 1, h[0], h[1], h[2], h[3], p, h[4] * nhanh, false, 1.0, 1.0)
	s.basis = Basis(Vector3.UP, -tu) * Basis(Vector3(0.88 * co, 0, 0), Vector3(0, 0, -0.88 * co * chieu), Vector3.UP)
	return s


## Hình tự lái (không tự chạy khung): sóng đao, lửa quanh người.
static func tam_hinh(ten: String, co := 1.0) -> Sprite3D:
	var h: Array = HINH[ten]
	var s := DUNG_HINH.tao("kn_dm_" + ten, h[0], 1, false)
	s.material_override.set_shader_parameter("phat", 1.0)
	s.offset = Vector2(h[1] * 0.5 - h[3].x, h[3].y - h[2] * 0.5)
	s.scale *= co
	s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	return s


## Vòng sóng cam loang trên đất tới bán kính r.
static func song_dat(tran: Node3D, p: Vector3, r: float, giay := 0.4) -> void:
	var luoi := PlaneMesh.new()
	luoi.size = Vector2.ONE * r * 2.15
	luoi.subdivide_width = 24
	luoi.subdivide_depth = 24
	var cho := MatCao.san(p)
	var vl := _tam_ve(tran, luoi, VONG, cho + Vector3(0, 0.05, 0), Basis(), cho.y, 0, giay, "k", 1.0)
	vl.set_shader_parameter("r", r)


## Hạt than toé ra quanh p; bay_len: bay lên quanh người.
static func tan(tran: Node3D, p: Vector3, r: float, may: int, co := 0.11, giay := 0.7, bay_len := false) -> void:
	var luoi := QuadMesh.new()
	luoi.size = Vector2.ONE * r * 2.4
	var vl := _tam_ve(tran, luoi, TAN, p, Basis.from_scale(Vector3(1, 1.19, 1)), MatCao.san(p).y, 1, giay, "u", giay)
	vl.set_shader_parameter("r", r)
	vl.set_shader_parameter("may", may)
	vl.set_shader_parameter("co", co)
	vl.set_shader_parameter("song", giay)
	vl.set_shader_parameter("bay_len", 1.0 if bay_len else 0.0)


static func _tam_ve(tran: Node3D, luoi: Mesh, sh: Shader, p: Vector3, b: Basis, san: float, uu_tien: int, giay: float, ten: String, den: float) -> ShaderMaterial:
	var m := MeshInstance3D.new()
	var vl := ShaderMaterial.new()
	vl.shader = sh
	vl.render_priority = uu_tien
	m.mesh = luoi
	m.material_override = vl
	m.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	m.transform = Transform3D(b, p)
	m.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	tran.add_child(m)
	DUNG_HINH.nen(m, san)
	var tw := m.create_tween()
	tw.tween_method(DUNG_HINH.chinh.bind(vl, ten), 0.0, den, giay)
	tw.tween_callback(m.queue_free)
	return vl
