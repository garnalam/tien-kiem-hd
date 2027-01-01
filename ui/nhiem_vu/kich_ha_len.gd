extends "res://ui/nhiem_vu/kich_goc.gd"
## Hạ từng tên trà trộn mà không ai quay đầu lại (Dạ Ảnh 5): tới sau lưng, đợi khán đài reo rồi bấm J. Bấm lúc im thì cả dãy ghế ngoái nhìn, phải tránh đi rồi làm lại.
## so.dau: [hình, hình, chỗ]: hai người đang đấu trên sân cho khán đài nhìn. so.ten: [[hình, chỗ], ...]; so.reo: chỗ khán đài reo

const REO := 2.2
const IM := 2.8

var ds: Array[Dictionary] = []
var gio := 0.0
var lo := 0.0
var chu: Label3D
var ho := 0
var doi: Array[Node3D] = []
var cho_nhat := 0.5
var luot := 0


func _ready() -> void:
	for i in so.ten.size():
		var x := nguoi_dien(so.ten[i][0], so.ten[i][1], so.ten[i][2] if so.ten[i].size() > 2 else "len")
		var xong_roi: bool = i < int(NV._t().dem)
		x.visible = not xong_roi
		ds.append({"n": x, "xong": xong_roi})
	if so.has("dau"):
		for i in 2:
			doi.append(preload("res://ui/nhiem_vu/con_roi.gd").tao(so.dau[i], so.dau[2] + Vector3(-1.0 if i == 0 else 1.0, 0, 0), i == 0))
			add_child(doi[i])
	chu = tao_chu(48)
	chu.visible = false
	ChuyenCanh.bao(so.nhac, 7.0)


func _danh_san(delta: float) -> void:
	if doi.is_empty():
		return
	cho_nhat -= delta
	if cho_nhat > 0.0:
		return
	cho_nhat = 0.9
	var a := doi[luot % 2]
	var b := doi[(luot + 1) % 2]
	a.lam("danh")
	b.lam("dau" if luot % 3 == 0 else "da")
	nv().tran.no((a.position + b.position) * 0.5 + Vector3(0, 1.4, 0.3), 0.7, Color(1.0, 0.85, 0.5))
	luot += 1


func _da() -> int:
	return ds.filter(func(d: Dictionary) -> bool: return d.xong).size()


func _reo() -> bool:
	return fmod(gio, REO + IM) > IM


func dong() -> String:
	return "%s %d/%d" % ["Bị để ý! Lảng ra" if lo > 0.0 else "Hạ kẻ trà trộn", _da(), ds.size()]


func _gan() -> Dictionary:
	var g := {}
	for d in ds:
		if not d.xong and (g.is_empty() or _xa(d) < _xa(g)):
			g = d
	return g


func _xa(d: Dictionary) -> float:
	return Vector2(d.n.global_position.x - nv().global_position.x, d.n.global_position.z - nv().global_position.z).length()


func cho_toi() -> Vector3:
	var g := _gan()
	return g.n.global_position if not g.is_empty() else so.cho


func _process(delta: float) -> void:
	var n := nv()
	var truoc := _reo()
	gio += delta
	for d in ds:
		if not d.xong:                                    # tay cứ thò vào áo: khác hẳn người xem chung quanh
			HL.buoc(d.n, Vector3.ZERO, 0.0, delta, fmod(gio, 1.6) < 0.5)
	_danh_san(delta)
	if het or ban():
		return
	if _reo() and not truoc:
		n.tran.rung(0.08)
		for i in 3:
			var p := dat(so.reo[i % so.reo.size()])
			n.tran.hien_so(p + Vector3(randf_range(-1, 1), 1.2, 0), ["Hay!", "Đánh đi!", "Nữa! Nữa!", "Trời ơi!"][(ho + i) % 4], Color(1.0, 0.88, 0.7), 1.4)
		ho += 1
	lo -= delta
	var g := _gan()
	var toi: bool = not g.is_empty() and _xa(g) < 1.9 and lo <= 0.0
	chu.visible = toi
	if toi:
		chu.text = "J" if _reo() else "(đợi họ reo)"
		chu.global_position = g.n.global_position + Vector3(0, 3.2, 0.3)
	if n.cho_bam == "chem" and not toi:
		n.cho_bam = ""
	if not toi:
		bam(KEY_J)
		return
	n.cho_bam = ""
	if not bam(KEY_J):
		return
	if _reo():
		g.xong = true
		n.tran.no(g.n.global_position + Vector3(0, 1.2, 0.2), 0.7, Color(1.0, 0.6, 0.3))
		n.tran.hien_so(g.n.global_position + Vector3(0, 0.8, 0), "(gục, không một tiếng)", KEM, 1.3)
		g.n.hinh.rotation.z = PI * 0.48
		g.n.hinh.position.y = 0.5
		var x: Node3D = g.n
		get_tree().create_timer(1.6, false).timeout.connect(func() -> void:
			if is_instance_valid(x):
				x.visible = false)
		NV.ghi_kich(mini(_da(), ds.size() - 1))
		if _da() >= ds.size():
			xong(1.8)
	else:
		lo = 3.0
		n.tran.rung(0.2)
		ChuyenCanh.bao("Im quá! Cả dãy ghế quay đầu lại. Lảng ra, đợi họ reo.", 3.0)
