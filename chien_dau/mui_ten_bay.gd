extends Node3D
## Mũi tên lục mộc (hay phi tiêu lửa) bay thẳng. Tên thường trúng con đầu tiên là dừng; tên xuyên đi qua cả hàng quái.

const VD := preload("res://chien_dau/ve_cung_doc.gd")
const CAO_TEN := 1.3          # tên cung thủ bay cao hơn mặt đất bấy nhiêu mét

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
var ban_kinh := 0.75
var tran: Node3D
var nguoi: CharacterBody3D
var da_trung := {}
var di := 0.0
var bong := 0.0
var ve: Node3D            # cung thủ: bút vẽ (ve_cung_doc.gd), mũi tên đang cầm và vệt nhựa do nó vẽ
var to := false
var so := 0


func _ready() -> void:
	if ve:
		ve.so_moi += 1
		so = ve.so_moi
		position.y += CAO_TEN - 1.0
		_ve_ten()
		return
	tran.mat_phang(anh, self, huong, co, 0.55)
	var den := OmniLight3D.new()
	den.light_color = mau
	den.light_energy = 2.0 if xuyen else 1.2
	den.omni_range = 3.0
	add_child(den)


func _physics_process(delta: float) -> void:
	position += huong * toc * delta
	position.y = lerpf(position.y, MatCao.cao_tai(position.x, position.z) + (CAO_TEN if ve else 1.0), 1.0 - exp(-14.0 * delta))      # bay men theo đất dốc
	di += toc * delta
	bong -= delta
	if ve:
		_ve_ten()
	elif bong <= 0.0:
		bong = 0.03
		_de_bong(0.14 if not xuyen else 0.22)
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		var v := q.position - position
		v.y = 0.0
		if da_trung.has(q) or not q.con_song() or v.length() > ban_kinh + 0.35:
			continue
		da_trung[q] = true
		tran.no_an = ve != null      # có vết toé nhựa riêng rồi, tắt chớp chung
		var dinh: bool = q.trung_don(sat * randf_range(0.9, 1.15), huong * day, nga or hat)
		tran.no_an = false
		if dinh:
			nguoi.hoi_noi_luc(nguoi.noi_luc_chem)
			if hat:
				q.hat_tung(8.5)
			tran.rung(0.22 if xuyen else 0.08)
		if ve:
			_ve_trung(q)
		else:
			tran.no(position + Vector3(0, -0.3, 0), 0.7 if xuyen else 0.45, mau.lightened(0.1))
		if not xuyen:
			queue_free()
			return
	if di >= tam_xa:
		if ve == null:
			_de_bong(0.25)
		queue_free()


func _ve_ten() -> void:
	if is_instance_valid(ve):
		ve.bay(so, position, huong, VD.LON if to else VD.VUA, 0.0, 0.0, 1)


func _ve_trung(q: Node3D) -> void:
	if not is_instance_valid(ve):
		return
	ve.toe_nhua(q, huong, 1.3 if to else 0.7)
	if to:
		ve.sao(q.position + Vector3(0, 0.95 + q.cao, 0.3) + ve.MAY * 0.4, 0.6, 8, 0.1)


## Vệt mờ tan dần phía sau mũi tên.
func _de_bong(giay: float) -> void:
	var m: MeshInstance3D = tran.mat_phang(anh, tran, huong, co, 0.55)
	m.position = position
	var tw := m.create_tween()
	tw.tween_method(preload("res://chien_dau/dung_hinh.gd").chinh.bind(m.material_override, "tan"), 0.5, 1.0, giay)
	tw.tween_callback(m.queue_free)
