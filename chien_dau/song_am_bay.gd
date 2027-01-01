extends Node3D
## Sóng âm của phái đàn tranh (Thổ) bay thẳng: hình động PixelLab (tools/vfx_dan_tranh.py) vẽ hướng bay sang phải,
## bay ngang thì lật trái/phải, bay lên/xuống màn hình thì dùng bản xoay sẵn (<anh>_len / <anh>_xuong).
## Sóng thường trúng con đầu tiên là tan; sóng xuyên đi qua cả hàng quái. no_cuoi: hết tầm thì nổ vòng chấn động.

const DUNG_HINH := preload("res://chien_dau/dung_hinh.gd")
const PX := 0.04375          # một pixel hình theo chiều đứng (m)

var anh := "tho_dan_song_nu"
var cot := 4
var hang := 3
var so := 12                 # số khung hình động (lặp)
var mau := Color(1.0, 0.8, 0.4)   # ánh đèn và chớp nổ khi trúng
var toc := 17.0
var huong := Vector3.LEFT
var sat := 12.0
var day := 6.0               # đẩy lùi quái
var xuyen := false
var hat := false             # trúng thì hất tung
var nga := false             # trúng thì quái ngã
var tam_xa := 9.0
var ban_kinh := 0.8
var cao := 1.0               # độ cao tâm hình lúc bay
var no_cuoi := false
var co := 1.0               # phóng to hình bay
var no_anh := ""            # "vang": chớp nổ vàng kim (chiêu K Kim giáo) thay cho chớp thường
var tran: Node3D
var nguoi: CharacterBody3D
var da_trung := {}
var di := 0.0
var t := 0.0
var hinh: Sprite3D


func _ready() -> void:
	# Bay chéo: lấy hình bay ngang nghiêng theo đúng đường bay trên màn hình (máy quay cúi 33 độ nên chiều sâu thu còn 0,545)
	var xien: bool = preload("res://chien_dau/cong_tac.gd").DANH_8_HUONG and minf(absf(huong.x), absf(huong.z)) > maxf(absf(huong.x), absf(huong.z)) * 0.4
	var doc := not xien and absf(huong.z) > absf(huong.x) * 1.2
	var ten := anh
	if doc:
		ten += "_xuong" if huong.z > 0.0 else "_len"
	hinh = DUNG_HINH.tao(ten, cot, hang, false)
	hinh.material_override.set_shader_parameter("phat", 1.15)
	if not doc:
		hinh.flip_h = huong.x < 0.0
	hinh.scale *= co
	if xien:
		hinh.basis = Basis.from_scale(hinh.scale) * Basis(Vector3.BACK, -signf(huong.x) * atan2(huong.z * 0.545, absf(huong.x)))
	hinh.position.y = cao
	hinh.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	add_child(hinh)
	var den := OmniLight3D.new()
	den.light_color = mau
	den.light_energy = 2.2 if xuyen else 1.3
	den.omni_range = 3.5 if xuyen else 2.6
	den.position.y = cao
	add_child(den)


func _physics_process(delta: float) -> void:
	t += delta
	hinh.frame = int(t * 20.0) % so
	position += huong * toc * delta
	di += toc * delta
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		var v := q.position - position
		v.y = 0.0
		if di <= toc * delta * 1.5 and is_instance_valid(nguoi):      # vừa rời tay: con đứng lọt giữa người và chỗ bắn cũng trúng
			var toi := (position - nguoi.position) * Vector3(1, 0, 1)
			var w: Vector3 = (q.position - nguoi.position) * Vector3(1, 0, 1)
			v = w - toi * clampf(w.dot(toi) / maxf(toi.length_squared(), 0.01), 0.0, 1.0)
		if da_trung.has(q) or not q.con_song() or v.length() > ban_kinh + 0.35:
			continue
		da_trung[q] = true
		if q.trung_don(sat * randf_range(0.9, 1.15), huong * day, nga or hat):
			nguoi.hoi_noi_luc(nguoi.noi_luc_chem)
			if hat:
				q.hat_tung(8.5)
			tran.rung(0.22 if xuyen else 0.08)
		if no_anh == "vang":
			tran.no_vang(q.position + Vector3(0, 0.8, -0.2), 0.8)
		else:
			tran.no(q.position + Vector3(0, 0.7, -0.2), 0.8 if xuyen else 0.5, mau)
		if not xuyen:
			queue_free()
			return
	if di >= tam_xa:
		if no_cuoi:
			tran.vong_chan_tho(position)
		if no_anh == "vang":
			tran.no_vang(position + Vector3(0, cao, 0), 1.2)
		queue_free()
