extends MeshInstance3D
## Vòng sáng mờ trên mặt đất: chỗ phải đứng (Hàn Liệt giữ hàng, đứng giữa hai phái).

static func tao(cho: Vector3, ban_kinh: float) -> MeshInstance3D:
	var m := MeshInstance3D.new()
	m.set_script(load("res://ui/nhiem_vu/vong_dung.gd"))
	var t := TorusMesh.new()
	t.inner_radius = ban_kinh - 0.09
	t.outer_radius = ban_kinh
	t.rings = 48
	t.ring_segments = 4
	m.mesh = t
	var v := StandardMaterial3D.new()
	v.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	v.albedo_color = Color(1.0, 0.85, 0.45, 0.6)
	v.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	m.material_override = v
	m.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	m.position = Vector3(cho.x, MatCao.cao_tai(cho.x, cho.z) + 0.06, cho.z)
	m.scale.y = 0.2
	return m


## Ngoài vòng thì đổi sang đỏ, nhấp nháy.
func dung(trong: bool) -> void:
	var a := 0.6 if trong else 0.55 + 0.4 * sin(Time.get_ticks_msec() * 0.012)
	material_override.albedo_color = Color(1.0, 0.85, 0.45, a) if trong else Color(1.0, 0.3, 0.22, a)
