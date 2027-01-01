extends "res://ui/nhiem_vu/kich_goc.gd"
## Xoáy nước (Lam Tuyền 1): bơi ngược thì đuối sức; thả phím cho nước cuốn ra rìa, trôi tới LỐI RA thì bấm L, kéo theo một người. so.cho: tâm xoáy; so.r; so.khe: góc lối ra (độ); so.keo: hình ba người
## Dòng chữ trên màn hình luôn nói đúng việc cần làm lúc này; máy quay đứng yên nhìn vào giữa xoáy.

const TRUOC := 0.7         # tới trước lối ra bấy nhiêu rad đã bấm được
const SAU_ := 0.5
const SOM := 0.6           # bấm sớm hơn nữa một chút: nhớ lại, trôi tới nơi thì tự lướt
const XANH := Color(0.55, 1.0, 0.62)

var goc := 0.0
var r := 0.0
var suc := 100.0
var lan := 0
var chu: Label3D
var bien: Label3D
var khe: Node3D
var xoay: ShaderMaterial
var theo: Array[Node3D] = []
var ra := 0.0
var bam_som := false
var loi_rieng := ""
var gio_loi := 0.0
var gio_cuu := 1.5


func _ready() -> void:
	lan = clampi(int(NV._t().dem), 0, so.keo.size() - 1)
	for i in range(lan, so.keo.size()):
		theo.append(nguoi_dien(so.keo[i], so.cho))
	chu = tao_chu(56)
	bien = tao_chu(56)
	bien.modulate = XANH
	bien.text = "LỐI RA"
	bien.global_position = _diem(deg_to_rad(so.khe), float(so.r) + 3.2) + Vector3(0, 0.9, 0)
	var m := MeshInstance3D.new()
	var tam := PlaneMesh.new()
	tam.size = Vector2.ONE * (float(so.r) + 1.0) * 2.0
	xoay = ShaderMaterial.new()
	xoay.shader = preload("res://canh/khong_khi/xoay_nuoc.gdshader")
	m.mesh = tam
	m.material_override = xoay
	m.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	add_child(m)
	m.global_position = dat(so.cho) + Vector3(0, 0.14, 0)      # mặt cát vẽ nhô hơn 0 một chút
	khe = VONG.tao(_diem(deg_to_rad(so.khe), float(so.r) + 0.7), 1.1)
	add_child(khe)
	r = float(so.r) * 0.6
	goc = deg_to_rad(so.khe) + 1.2


func _exit_tree() -> void:
	super()
	_nhin(false)


## Máy quay nhìn vào giữa xoáy, không quay theo người.
func _nhin(co: bool) -> void:
	var cam := get_viewport().get_camera_3d() if is_inside_tree() else null
	if cam and "ngo_chieu" in cam:
		cam.ngo_chieu = (so.cho - nv().global_position) * Vector3(1, 0, 1) if co else Vector3.ZERO
		if co:
			cam.ngo_chieu_nay = cam.ngo_chieu


func _diem(g: float, xa: float) -> Vector3:
	return dat(so.cho + Vector3(cos(g), 0, sin(g)) * xa)


func dong() -> String:
	return "Kéo người ra %d/%d" % [lan, so.keo.size()]


func _bao(s: String, lau := 0.0) -> void:
	if lau > 0.0:
		loi_rieng = s
		gio_loi = lau
	ChuyenCanh.bao(loi_rieng if gio_loi > 0.0 else s, 0.6)


func _process(delta: float) -> void:
	var n := nv()
	if het or ban():
		return
	if not dang_khoa:
		if n.trang_thai != n.THUONG:
			return
		khoa(true)
	_nhin(true)
	gio_loi -= delta
	xoay.set_shader_parameter("goc", goc if ra <= 0.0 else goc + (1.8 - ra) * 1.3)
	_troi(delta)
	if ra > 0.0:
		ra -= delta
		_bao("Ra được một người rồi!")
		if ra <= 0.0:
			r = float(so.r) * 0.6
			goc += PI
		return
	goc += delta * (1.1 + 0.7 * (1.0 - r / float(so.r)))
	var boi: bool = [KEY_W, KEY_A, KEY_S, KEY_D, KEY_UP, KEY_DOWN, KEY_LEFT, KEY_RIGHT].any(func(k: Key) -> bool: return Input.is_physical_key_pressed(k))      # đang giữ người đứng yên nên _doc_phim() luôn bằng 0
	suc = clampf(suc + (-26.0 if boi else 20.0) * delta, 0.0, 100.0)
	r = move_toward(r, 1.6 if suc <= 0.0 else float(so.r) * (0.6 if boi else 0.95), delta * (1.4 if boi else 1.1))
	n.global_position = _diem(goc, r)
	n._dien("dung", 1.0)
	var lech := wrapf(goc - deg_to_rad(so.khe), -PI, PI)
	var ngoai := r > float(so.r) * 0.8
	var dung_khe := ngoai and lech > -TRUOC and lech < SAU_
	var nhay := 0.65 + 0.35 * sin(Time.get_ticks_msec() * 0.012)
	khe.material_override.albedo_color = Color(XANH, 1.0 if dung_khe else nhay)
	bien.modulate.a = 1.0 if dung_khe else nhay
	chu.global_position = n.global_position + Vector3(0, 3.3, 0.3)
	chu.modulate = XANH if dung_khe else Color(1.0, 0.55, 0.45)
	chu.text = "Đuối quá!" if boi and suc < 60.0 else "Bấm L!" if dung_khe else ""
	if boi:
		_bao("Đừng bơi, càng bơi càng đuối! Thả hết phím đi ra.")
	elif dung_khe:
		_bao("BẤM L để thoát ra!")
	elif ngoai:
		_bao("Cứ thả tay. Trôi tới chỗ LỐI RA thì bấm L.")
	else:
		_bao("Thả tay, đừng bấm phím đi. Nước tự đẩy mình ra rìa.")
	if n.cho_bam == "luot":
		n.cho_bam = ""
	if bam(KEY_L):
		if dung_khe or (ngoai and lech > -TRUOC - SOM and lech < 0.0):
			bam_som = true
		else:
			n.tran.no_nuoc(n.global_position, 0.7)
			_bao("Chưa tới LỐI RA. Đợi trôi tới đó rồi hẵng bấm L." if ngoai else "Còn ở giữa xoáy. Thả tay cho nước đẩy ra rìa đã.", 1.8)
	if bam_som and dung_khe:
		_thoat()


## Người đầu tiên bám sau lưng mình; những người còn lại quay ở giữa xoáy, chờ tới lượt.
func _troi(delta: float) -> void:
	for i in theo.size():
		var x := theo[i]
		var g := goc - 0.5 if i == 0 else goc * 1.0 + PI * 0.75 + 2.2 * i
		var p := _diem(g, r * 0.97 if i == 0 else float(so.r) * 0.4)
		x.global_position = x.global_position.lerp(p, 1.0 - exp(-5.0 * delta)) if ra > 0.0 else p
		HL.buoc(x, Vector3.ZERO, 0.0, delta)
		x.hinh.rotation.z = 0.28 * sin(goc * 2.0 + i * 2.0)
	gio_cuu -= delta
	if gio_cuu <= 0.0 and theo.size() > 1:
		gio_cuu = 2.6
		HL.keu(theo[1 + randi() % (theo.size() - 1)], ["Cứu với!", "Chìm mất!", "Tôi ở đây!"].pick_random(), 1.3)


func _thoat() -> void:
	var n := nv()
	bam_som = false
	gio_loi = 0.0
	chu.text = ""
	n.tran.no_nuoc(n.global_position, 1.3)
	noi(n.global_position + Vector3(0, 1.0, 0), "Ra rồi!", VANG, 1.5)
	n.global_position = _diem(deg_to_rad(so.khe), float(so.r) + 1.6)
	n.reset_physics_interpolation()
	goc = deg_to_rad(so.khe)
	if not theo.is_empty():
		var x: Node3D = theo.pop_front()
		HL.im([x])
		x.hinh.rotation.z = 0.0
		x.global_position = _diem(deg_to_rad(so.khe) - 0.3 - lan * 0.22, float(so.r) + 2.4)
		x.reset_physics_interpolation()
		HL.buoc(x, Vector3.ZERO, 0.0, 0.0, false)
		HL.keu(x, ["Khụ khụ... sống rồi!", "Cảm ơn cô!", "Tôi tưởng chết rồi..."][lan % 3], 2.4)
	lan += 1
	if lan >= so.keo.size():
		khoa(false)
		_nhin(false)
		ChuyenCanh.bao("Cứu đủ ba người rồi!", 2.4)
		xong(2.4)
		return
	NV.ghi_kich(lan)
	ra = 1.8
