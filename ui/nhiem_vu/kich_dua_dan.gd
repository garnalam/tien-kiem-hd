extends Node3D
## Đưa người về một chỗ (Thẩm Dạ 7, Yến Sương 7, Hàn Liệt 6). Chữ hiện ra đổi được: bao, hud_don, hud_dan, vao; nhanh: tốc độ nhanh nhất của người theo sau.
## Năm người dân kẹt ngoài thành. Lại gần thì họ bám theo sau lưng, dẫn về tới cổng thì họ tự chạy vào.
## Yêu thú chỉ đánh nhân vật, không bắt phải giết hết. Gục thì ai đang theo sẽ đứng lại chờ, đón lại là được.

const NV := preload("res://ui/nhiem_vu/nhiem_vu.gd")
const VIEC := preload("res://ui/nhiem_vu/viec_nv.gd")
const HL := preload("res://ui/nhiem_vu/hoang_loan.gd")
const DON := 3.4                   # lại gần chừng này thì người ấy theo
const TOI_CONG := 9.0              # cách cổng chừng này thì tự chạy vào
const KHOANG := 1.15               # người sau cách người trước
enum { CHO, THEO, VAO }

var may: Node3D
var so: Dictionary
var dan: Array[Dictionary] = []    # người chưa vào thành: {n, tt}
var vet: Array[Vector3] = []       # vết chân nhân vật, mới nhất ở cuối: người theo sau đi đúng lối ấy nên không xuyên qua đồ vật
var da_vao := 0
var dot := 0
var cho_keu := 1.0


func _ready() -> void:
	da_vao = clampi(int(NV._t().dem), 0, so.dan.size() - 1)
	for i in range(da_vao, so.dan.size()):
		var x: Node3D = VIEC.tao_nguoi(so.dan[i][0])
		x.tu_lai = true
		x.co = 0.8 if so.dan[i][0] == "tre_con" else 1.0
		x.name = "Dan%d" % i
		may.add_child(x)
		x.remove_from_group("nguoi_cho")
		x.global_position = so.dan[i][1]
		x.reset_physics_interpolation()
		dan.append({"n": x, "tt": CHO})
	ChuyenCanh.bao(so.get("bao", "Lại gần người dân thì họ sẽ theo bạn. Dẫn họ về cổng thành."), 5.0)


func _exit_tree() -> void:
	for d in dan:
		if is_instance_valid(d.n):
			d.n.queue_free()


func _la(tt: int) -> Array:
	return dan.filter(func(d: Dictionary) -> bool: return d.tt == tt)


func _da_don() -> int:
	return so.dan.size() - _la(CHO).size()


func dong() -> String:
	return "%s %d/%d" % ([so.get("hud_don", "Đón người dân"), _da_don(), so.dan.size()] if not _la(CHO).is_empty() else [so.get("hud_dan", "Dẫn họ về cổng"), da_vao, so.dan.size()])


## Bảng nhiệm vụ chỉ hướng: người gần nhất còn kẹt, đón đủ rồi thì về cổng.
func cho_toi() -> Vector3:
	var gan: Vector3 = so.cong
	var xa := INF
	for d in _la(CHO):
		var l: float = d.n.global_position.distance_to(may.nguoi.global_position)
		if l < xa:
			xa = l
			gan = d.n.global_position
	return gan


## Nhân vật gục, được kéo về cổng: người đang theo dừng lại tại chỗ mà chờ.
func vap() -> void:
	vet.clear()
	for d in _la(THEO):
		d.tt = CHO


func _tha_dot() -> void:
	var p: Vector3 = may.nguoi.global_position
	for t: Array in so.dot[dot][1]:
		var q: Node3D = may.nguoi.tran._tha(t[0], p + t[1], true)
		may.quai.append(q)
		q._doi(q.DUOI)
		may.nguoi.tran.song_dat(q.position, 0.9)
	may.nguoi.tran.rung(0.4)
	dot += 1


func _process(delta: float) -> void:
	if may.dang_noi():
		return
	var p: Vector3 = may.nguoi.global_position
	if vet.is_empty() or vet[-1].distance_to(p) > 5.0:
		vet = [p]
	elif vet[-1].distance_to(p) > 0.3:
		vet.append(p)
		if vet.size() > 80:
			vet.pop_front()
	if dot < so.dot.size() and _da_don() >= so.dot[dot][0]:
		_tha_dot()
	_keu(delta, p)
	var hang := 0
	for d: Dictionary in dan.duplicate():
		var n: Node3D = d.n
		match d.tt:
			CHO:
				if n.global_position.distance_to(p) < DON and not may.dang_do:
					d.tt = THEO
					HL.keu(n, so.theo.pick_random())
					NV._nhay()
				HL.buoc(n, Vector3.ZERO, 0.0, delta)
			THEO:
				hang += 1
				if n.global_position.distance_to(so.cong) < TOI_CONG:
					d.tt = VAO
					continue
				var h := _cho_theo(hang, p) - n.global_position
				h.y = 0.0
				if h.length() < 0.25:
					HL.buoc(n, Vector3.ZERO, 0.0, delta, false)
				else:
					HL.buoc(n, h, clampf(h.length() * 3.5, 2.5, so.get("nhanh", 9.0)), delta)
			VAO:
				var h: Vector3 = so.cong - n.global_position
				h.y = 0.0
				if h.length() > 0.8:
					HL.buoc(n, h, 5.5, delta)
					continue
				n.queue_free()
				dan.erase(d)
				da_vao += 1
				may.nguoi.tran.hien_so(so.cong + Vector3(0, 1.0, 0), so.get("vao", "Vào rồi!"), Color(1.0, 0.93, 0.75), 1.1)
				if da_vao >= so.dan.size():
					NV.xong_kich()
					return
				NV.ghi_kich(da_vao)


## Chỗ của người thứ `hang` trong hàng: lùi lại theo vết chân nhân vật.
func _cho_theo(hang: int, p: Vector3) -> Vector3:
	var con := 0.4 + hang * KHOANG
	var tu := p
	for i in range(vet.size() - 1, -1, -1):
		var l := tu.distance_to(vet[i])
		if l >= con:
			return tu.lerp(vet[i], con / l)
		con -= l
		tu = vet[i]
	return tu


func _keu(delta: float, p: Vector3) -> void:
	cho_keu -= delta
	if cho_keu > 0.0:
		return
	cho_keu = randf_range(1.4, 2.4)
	var gan := _la(CHO).filter(func(d: Dictionary) -> bool: return d.n.global_position.distance_to(p) < 15.0)
	if not gan.is_empty():
		HL.keu(gan.pick_random().n, so.keu.pick_random())
