extends Node3D
## Dấu trên đầu NPC có nhiệm vụ: "?" vàng = có việc để nhận, "?" tối màu = đã nhận, "!" vàng = làm xong, về báo lại.
## Báo xong thì dấu mất. Trạng thái hỏi nhiệm vụ chính (NV.dau) trước, rồi Hội Nhóc (HN.dau).

const HN := preload("res://ui/than_mat/hoi_nhoc.gd")
const NV := preload("res://ui/nhiem_vu/nhiem_vu.gd")
const HINH := {"co": preload("res://ui/than_mat/hinh/dau_hoi.png"), "dang": preload("res://ui/than_mat/hinh/dau_hoi_toi.png"),
		"xong": preload("res://ui/than_mat/hinh/dau_than.png")}
const CAO_NGUOI := 3.0          # đỉnh đầu người lớn (co = 1)
const LOP := 1 << 19            # trùng LOP_MUI_TEN trong ui/hud/hud.gd: bản đồ nhỏ không chụp, dấu chỉ có trên đầu NPC

var hud: Control
var dau := {}                   # npc -> {"s": Sprite3D, "loai": String}
var gio := 0.0
var cho_xem := 0.0


func _process(delta: float) -> void:
	gio += delta
	cho_xem -= delta
	if cho_xem <= 0.0:
		cho_xem = 0.15
		xem_lai()
	for n: Variant in dau:
		if not is_instance_valid(n):
			continue
		var s: Sprite3D = dau[n].s
		var len_cao: float = CAO_NGUOI * float(n.get("co")) + 0.75 + (0.35 if n.has_meta("bien_ten_be") else 0.0)
		var gan: bool = hud.hoi != null and hud.hoi.gan_nhat == n and hud.hoi.bien_hien > 0.0
		if gan:                     # đứng gần thì biển "E Nói chuyện" hiện ở đó: dấu nhích lên trên biển
			len_cao = maxf(len_cao, 3.3 + 1.6)
		s.visible = n.is_visible_in_tree() and not (hud.hoi != null and hud.hoi.mo)
		var nhun := 0.0 if dau[n].loai == "dang" else sin(gio * 3.5) * 0.1
		s.global_position = n.global_position + Vector3(0, len_cao + nhun, 0)


## So lại dấu của mọi người trong bản đồ.
func xem_lai() -> void:
	var moi := {}
	for n in get_tree().get_nodes_in_group("nguoi_cho"):
		var d := NV.dau(n)
		if d == "":
			d = HN.dau(n)
		if d != "":
			moi[n] = d
	for n: Variant in dau.keys():
		if not is_instance_valid(n) or moi.get(n, "") != dau[n].loai:
			dau[n].s.queue_free()
			dau.erase(n)
	for n: Node3D in moi:
		if not dau.has(n):
			dau[n] = {"s": _tao(moi[n]), "loai": moi[n]}
			dau[n].s.global_position = n.global_position + Vector3(0, CAO_NGUOI + 0.75, 0)


func _tao(loai: String) -> Sprite3D:
	var s := Sprite3D.new()
	s.texture = HINH[loai]
	s.pixel_size = 0.0416667
	s.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	s.billboard = BaseMaterial3D.BILLBOARD_ENABLED
	s.no_depth_test = true           # mái hiên, tán cây không che mất
	s.render_priority = 21
	s.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	s.layers = LOP
	s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	add_child(s)
	s.scale = Vector3.ZERO           # bật nhẹ ra khi đổi dấu
	s.create_tween().tween_property(s, "scale", Vector3.ONE, 0.25).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)
	return s
