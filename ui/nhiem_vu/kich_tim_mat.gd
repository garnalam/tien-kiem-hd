extends "res://ui/nhiem_vu/kich_goc.gd"
## Tìm đúng mặt trong đám đông theo tờ truy nã (Tạ Lãng 3): lại gần một người, bấm J. Đúng thì hắn rút dao, nhầm thì xin lỗi.
## so.dan: [[hình, chỗ, hướng], ...]; so.truy: [{o: số thứ tự trong dan, giay: [dòng...], keu: lời lúc bị lộ, quai: [[loài, lệch], ...]}]

var dan: Array[Node3D] = []
var vi := 0
var bang: Control
var danh := false
var chu: Label3D
var cho_noi := 0.0


func _ready() -> void:
	vi = clampi(int(NV._t().dem), 0, so.truy.size() - 1)
	for i in so.dan.size():
		dan.append(nguoi_dien(so.dan[i][0], so.dan[i][1], so.dan[i][2]))
		dan[i].visible = not range(vi).any(func(k: int) -> bool: return so.truy[k].o == i)
	bang = preload("res://ui/nhiem_vu/bang_hoi.gd").new()
	bang.so_thu = false
	bang.y0 = 170.0
	bang.x0 = 24.0
	may.hud.add_child(bang)
	chu = tao_chu(44)
	chu.text = "J  Lật mặt"
	ChuyenCanh.bao(so.nhac, 6.0)


func _exit_tree() -> void:
	super()
	if is_instance_valid(bang):
		bang.queue_free()


func dong() -> String:
	return "Hạ hắn đi!" if danh else "Tìm người trong giấy %d/%d" % [vi, so.truy.size()]


func vap() -> void:
	may._don_quai()
	danh = false
	dan[so.truy[vi].o].visible = true


func _process(delta: float) -> void:
	var n := nv()
	cho_noi -= delta
	for i in dan.size():
		HL.buoc(dan[i], Vector3.ZERO, 0.0, delta, false)
	chu.visible = false
	bang.visible = not ban() and not danh and not het and n.global_position.distance_to(so.cho) < 26.0
	bang.dat(["Giấy truy nã %d/%d" % [vi + 1, so.truy.size()]] + so.truy[vi].giay, 0.0)
	if het or ban():
		return
	if danh:
		if not may.quai.any(func(q: Variant) -> bool: return is_instance_valid(q) and q.con_song()):
			danh = false
			may.quai.clear()
			vi += 1
			if vi >= so.truy.size():
				vi = so.truy.size() - 1
				xong(1.2)
				return
			NV.ghi_kich(vi)
			ChuyenCanh.bao("Xong một tên. Còn tờ tiếp theo.", 2.5)
		return
	var gan := -1
	var xa := 1.9
	for i in dan.size():
		var d := Vector2(dan[i].global_position.x - n.global_position.x, dan[i].global_position.z - n.global_position.z).length()
		if dan[i].visible and d < xa:
			xa = d
			gan = i
	if gan < 0:
		bam(KEY_J)
		return
	chu.visible = true
	chu.global_position = dan[gan].global_position + Vector3(0, 3.0, 0.3)
	n.cho_bam = "" if n.cho_bam == "chem" else n.cho_bam
	if not bam(KEY_J) or cho_noi > 0.0:
		return
	if gan != so.truy[vi].o:
		cho_noi = 1.2
		HL.keu(dan[gan], ["Anh nhầm người rồi!", "Hả? Tôi có làm gì đâu!", "Nhìn kỹ lại đi anh ơi!"].pick_random(), 1.8)
		return
	danh = true
	dan[gan].visible = false
	ChuyenCanh.bao(so.truy[vi].keu, 3.0)
	for q: Array in so.truy[vi].quai:
		var x: Node3D = n.tran._tha(q[0], dan[gan].global_position + q[1], true)
		may.quai.append(x)
		x._doi(x.DUOI)
