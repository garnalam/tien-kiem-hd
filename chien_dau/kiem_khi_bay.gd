extends Node3D
## Luồng kiếm khí hình lưỡi liềm bay thẳng, xuyên qua mọi con quái trên đường.

const TOC := 17.0
var anh := "kiem_khi"     # hình bay: kiem_khi, ten_khi, moc_khi, thuy_khi, hoa_khi, tho_khi
var huong := Vector3.RIGHT
var muc := 1            # 1 gồng vừa, 2 gồng đầy
var sat := 24.0
var tam_xa := 8.0
var ban_kinh := 1.3
var tran: Node3D
var nguoi: CharacterBody3D
var he_an := "kim"     # hệ của ấn gắn lên con trúng
var hu := {}           # hiệu ứng xấu gây lên con trúng (chiêu kỹ năng)
var bac := 1
var an := 0            # Kiếm ấn gắn lên con trúng (class Kim Kiếm)
var hat := 0.0         # lực hất tung con trúng
var da_trung := {}
var di := 0.0
var bong := 0.0


func _ready() -> void:
	tran.mat_phang(anh, self, huong, _co())
	var den := OmniLight3D.new()
	den.light_color = Color(1.0, 0.85, 0.45) if anh == "kim_kiem_khi" else Color(0.4, 0.8, 1.0) if anh in ["kiem_khi", "thuy_khi"] else Color(1.0, 0.55, 0.25) if anh == "hoa_khi" else Color(1.0, 0.75, 0.35) if anh == "tho_khi" else Color(0.5, 1.0, 0.4)
	den.light_energy = 2.5
	den.omni_range = 4.0
	add_child(den)


func _co() -> Vector2:
	var c := Vector2.ONE * (2.9 if muc == 1 else 4.3)
	return c * Vector2(1.0, 0.42) if anh == "ten_khi" else c   # mũi tên tụ lực: dài, dẹt


func _physics_process(delta: float) -> void:
	position += huong * TOC * delta
	di += TOC * delta
	bong -= delta
	if bong <= 0.0:
		bong = 0.045
		_de_bong(0.22)
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		var v := q.position - position
		v.y = 0.0
		if da_trung.has(q) or v.length() > ban_kinh + 0.3:
			continue
		da_trung[q] = true
		if q.trung_don(sat * randf_range(0.9, 1.15), huong * (12.0 if muc == 2 else 7.0), muc == 2):
			nguoi.them_kiem_khi(nguoi.kiem_khi_chem)
			if not hu.is_empty():
				tran.gay_hieu_ung(q, hu, bac)
			if an > 0 and q.con_song():
				tran.gan_an(q, he_an, an)
			if hat > 0.0 and q.con_song():
				q.hat_tung(hat)
			tran.rung(0.2)
	if di >= tam_xa:
		_de_bong(0.3)
		queue_free()


## Để lại hình mờ tan dần phía sau.
func _de_bong(giay: float) -> void:
	var m: MeshInstance3D = tran.mat_phang(anh, tran, huong, _co())
	m.position = position
	var tw := m.create_tween()
	tw.tween_method(preload("res://chien_dau/dung_hinh.gd").chinh.bind(m.material_override, "tan"), 0.55, 1.0, giay)
	tw.tween_callback(m.queue_free)
