extends "res://chien_dau/chieu_moi.gd"
## Bích Thủy Cung, trượng (Thủy), nam nữ chung: đánh xa cả bốn chiêu, vừa đánh vừa hồi máu.

const TAM := ["thuy_truong_jj_cau", "thuy_tia", "thuy_cot", "thuy_nho", "thuy_truong_jjj_no", "thuy_quat_nu_sen", "song"]

var suoi: Node3D                     # con đang bị hút
var giot: Array[Sprite3D] = []
var toi := 0.0
var mua: Dictionary = {}
var trong_mua := {}                  # quái đứng trong mưa -> chỗ đứng gần nhất
var roi_ra: Array[Dictionary] = []   # giọt hồi máu nằm trên đất


func _init() -> void:
	mau_vai = LAM
	dong_tac = [[[J, -99, 99, 1.25]], [[K, -99, 99, 1.0]], [[JJJ, -99, 99, 1.15]], [[K, -99, 99, 1.1]], [[HAT, -99, 99, 1.3]]]
	nghi = [0.25, 0.3, 0.3, 0.3, 0.2]
	dai_tong = [2.5, 3.6, 2.5, 9.0, 6.6]


func _lam(delta: float) -> void:
	match so:
		1: _hut(delta)
		3: _mua(delta)


# ---------------- 1. Giọt Ngân: giọt nước đuổi theo địch, trúng thì hồi máu

func _chieu_1() -> void:
	_ban({"tam": ["thuy_truong_jj_cau", 4, 2, 8, 14.0, 1.1, true], "toc": 17.0, "tam_xa": 12.0, "mau": LAM}, func(q: Node3D) -> void:
		tran.no_nuoc(q.position, 0.55)
		tran.no(q.position + Vector3(0, 0.8, 0.2), 0.9, LAM)
		_danh(q, 2.6, 4.0)
		nguoi.hoi_mau(nguoi.mau_toi_da * 0.05))


# ---------------- 2. Dải Suối: dòng nước nối mình với địch ba giây, hút máu đều đều

func _chieu_2() -> void:
	suoi = _con_don(10.0)
	toi = t + 0.15
	if suoi:
		_ghi_tam(suoi.position, 0.5, 5.0)
		for i in 14:
			var s := DUNG_HINH.tao("thuy_tia", 7, 1, false)
			s.material_override.set_shader_parameter("phat", 1.15)
			s.scale *= 1.5
			s.top_level = true
			s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
			add_child(s)
			giot.append(s)


func _hut(_delta: float) -> void:
	var con_: bool = is_instance_valid(suoi) and suoi.con_song() and t < tc + 3.2 and _phang(suoi.position - nguoi.position).length() < 12.0 and nguoi.mau > 0.0
	for s in giot:
		s.visible = con_
	if not con_:
		return
	var a: Vector3 = suoi.position + Vector3(0, 0.9 + suoi.cao, 0.15)
	var b := nguoi.position + Vector3(0, 1.05, 0.15)
	var ngang := _phang(b - a).normalized().rotated(Vector3.UP, PI * 0.5)
	for i in giot.size():
		var u := fposmod(float(i) / giot.size() + t * 1.1, 1.0)
		giot[i].global_position = a.lerp(b, u) + ngang * sin(u * 9.0 - t * 6.0) * 0.22 + Vector3(0, sin(u * PI) * 0.5, 0)
		giot[i].frame = [0, 1, 1, 2][i % 4]
	if t >= toi:
		toi += 0.3
		_ngam_mau(suoi, 0.6, LAM)
		nguoi.hoi_mau(minf(sat * 0.6 * 0.25, nguoi.mau_toi_da * 0.025))


# ---------------- 3. Cột Triều: cột nước phun dưới chân cả bầy, hất lên

func _chieu_3() -> void:
	var p := MatCao.san(_cho_danh(5.5))
	_vong_song(p, 2.5, LAM, 0.24)
	_hen(0.2, func() -> void:
		tran.hieu_ung_dat("thuy_cot", 30, 1, 30, 150, 187, Vector2(75, 161), p, 22.0, false, 0.7)
		_den(p + Vector3(0, 2.0, 0.8), 5.0, 6.0, 0.7)
		tran.rung(0.42)
		_vung(p, 2.6, 3.1, 1.5, true, 9.5))


# ---------------- 4. Mưa Lạnh: mưa làm chậm; con nào gục trong mưa để lại giọt hồi máu

func _chieu_4() -> void:
	var p := MatCao.san(_cho_danh(5.5))
	tran.vong_phep(p, 6.4, 4.2, LAM)
	_ghi_tam(p, 3.1, 0.45)
	mua = _dat_khu([p], 3.1, 4.2, 0.5, func(q: Node3D) -> void:
		q.lam_cham(0.9)
		_ngam_mau(q, 0.45, LAM))


func _mua(delta: float) -> void:
	if not mua.is_empty() and t < mua.het:
		toi -= delta
		if toi <= 0.0:
			toi = 0.035
			var g := randf() * TAU
			_roi_xuong("thuy_nho", mua.diem[0] + Vector3(cos(g), 0, sin(g)) * sqrt(randf()) * 3.0, LAM, 0.0, 0.62, 5.0, 0.28)
		for q in trong_mua.keys():
			if not is_instance_valid(q) or not q.con_song():
				_roi_giot(trong_mua[q])
				trong_mua.erase(q)
		for q: Node3D in _quai():
			if _trong_khu(mua, q):
				trong_mua[q] = q.position
			else:
				trong_mua.erase(q)
	# giọt nằm một lúc rồi tự bay về người
	for g in roi_ra.duplicate():
		if t < g.bay:
			g.hinh.position.y = g.y + 0.3 + 0.08 * sin(t * 5.0)
			continue
		var v: Vector3 = nguoi.position + Vector3(0, 1.0, 0) - g.hinh.position
		g.hinh.position += v.normalized() * minf(11.0 * delta, v.length())
		if v.length() < 0.5:
			roi_ra.erase(g)
			g.hinh.queue_free()
			nguoi.hoi_mau(nguoi.mau_toi_da * 0.06)


func _roi_giot(p: Vector3) -> void:
	var s := DUNG_HINH.tao("thuy_nho", 1, 1, false)
	s.material_override.set_shader_parameter("phat", 1.2)
	s.scale *= 0.95
	s.top_level = true
	s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	add_child(s)
	s.position = p + Vector3(0, 0.3, 0.1)
	roi_ra.append({"hinh": s, "y": p.y, "bay": t + 0.8})


# ---------------- 5. Cam Lộ: vùng nước sáu giây, đứng trong thì hồi máu

func _chieu_5() -> void:
	var p := MatCao.san(nguoi.position)
	tran.hien_so(p + Vector3(0, 0.7, 0), "Cam Lộ", LAM.lightened(0.3), 1.2)
	tran.vong_phep(p, 6.4, 6.0, LAM)
	var s: Sprite3D = tran.hieu_ung_dat("thuy_quat_nu_sen", 6, 4, 22, 192, 160, Vector2(95, 122), p - Vector3(0, 0, 0.3), 20.0, false, 1.0)
	s.scale *= 0.9
	for i in 9:
		_hen(0.1 + 0.7 * i, func() -> void:
			_vong_song(p, 3.0, LAM, 0.6)
			if _phang(nguoi.position - p).length() <= 3.2:
				nguoi.hoi_mau(nguoi.mau_toi_da * 0.035))
