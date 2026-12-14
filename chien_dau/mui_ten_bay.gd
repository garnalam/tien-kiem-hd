extends Node3D
## Mũi tên lục mộc (hay phi tiêu lửa) bay thẳng. Tên thường trúng con đầu tiên là dừng; tên xuyên đi qua cả hàng quái.

var anh := "ten_bay"
var mau := Color(0.55, 1.0, 0.45)   # ánh đèn và vụn nổ khi trúng
var co := Vector2(2.0, 0.67)
var toc := 26.0
var huong := Vector3.RIGHT
var sat := 12.0
var day := 6.0            # đẩy lùi quái
var xuyen := false
var hat := false          # trúng thì hất tung
var nga := false          # trúng thì quái ngã
var tam_xa := 10.0
var hieu_ung := {}        # kỹ năng: hiệu ứng xấu gây khi trúng (ky_nang/du_lieu.gd)
var bac := 1
var ban_kinh := 0.75
var khung := 0            # > 0: phi tiêu chạy khung, ảnh <anh>_0.png .. <anh>_<khung-1>.png (12 khung/giây)
var vfx_no := {}          # hình nổ khi trúng (du_lieu.gd vfx_trung), chạy ở chỗ trúng
var co_no := 1.0
var m_bay: MeshInstance3D
var anh_khung := []
var t_khung := 0.0
var tran: Node3D
var nguoi: CharacterBody3D
var da_trung := {}
var di := 0.0
var bong := 0.0


func _ready() -> void:
	m_bay = tran.mat_phang(anh, self, huong, co, 0.55)
	for i in khung:
		anh_khung.append(load("res://chien_dau/%s_%d.png" % [anh, i]))
	var den := OmniLight3D.new()
	den.light_color = mau
	den.light_energy = 2.0 if xuyen else 1.2
	den.omni_range = 3.0
	add_child(den)


func _physics_process(delta: float) -> void:
	position += huong * toc * delta
	if khung > 0:
		t_khung += delta
		m_bay.material_override.set_shader_parameter("anh", anh_khung[int(t_khung * 12.0) % khung])
	di += toc * delta
	bong -= delta
	if bong <= 0.0:
		bong = 0.03
		_de_bong(0.14 if not xuyen else 0.22)
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		var v := q.position - position
		v.y = 0.0
		if da_trung.has(q) or not q.con_song() or v.length() > ban_kinh + 0.35:
			continue
		da_trung[q] = true
		if q.trung_don(sat * randf_range(0.9, 1.15), huong * day, nga or hat):
			nguoi.them_kiem_khi(nguoi.kiem_khi_chem)
			if hat:
				q.hat_tung(8.5)
			if not hieu_ung.is_empty():
				tran.gay_hieu_ung(q, hieu_ung, bac)
			tran.rung(0.22 if xuyen else 0.08)
		tran.no(position + Vector3(0, -0.3, 0), 0.7 if xuyen else 0.45, mau.lightened(0.1))
		if not vfx_no.is_empty():
			tran.kn_vfx(vfx_no, Vector3(q.position.x, 0.9, q.position.z + 0.2), co_no, huong.x < 0.0)
		if not xuyen:
			queue_free()
			return
	if di >= tam_xa:
		_de_bong(0.25)
		queue_free()


## Vệt mờ tan dần phía sau mũi tên.
func _de_bong(giay: float) -> void:
	var m: MeshInstance3D = tran.mat_phang(anh, tran, huong, co, 0.55)
	m.position = position
	var tw := m.create_tween()
	tw.tween_method(preload("res://chien_dau/dung_hinh.gd").chinh.bind(m.material_override, "tan"), 0.5, 1.0, giay)
	tw.tween_callback(m.queue_free)
