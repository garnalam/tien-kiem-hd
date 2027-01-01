extends "res://ui/nhiem_vu/kich_goc.gd"
## Tìm người kẹt dưới gạch (Phù Dao 7): bấm J gõ một cái, tiếng gõ đáp lại to dần khi gần đúng chỗ; sát bên thì đào lên. so.kep: [[hình, chỗ, lời], ...]

const VAT := preload("res://ui/nhiem_vu/vat_nv.gd")
var con: Array[int] = []
var cho_go := 0.0
var dao := 0.0
var dang := -1


func _ready() -> void:
	for i in range(int(NV._t().dem), so.kep.size()):
		con.append(i)
	ChuyenCanh.bao(so.nhac, 7.0)


func dong() -> String:
	return "Gõ (J) rồi lắng nghe %d/%d" % [so.kep.size() - con.size(), so.kep.size()]


func _process(delta: float) -> void:
	if het or ban():
		return
	var n := nv()
	cho_go -= delta
	if n.cho_bam == "chem":
		n.cho_bam = ""
	if dang >= 0:
		dao -= delta
		if int(dao / 0.3) != int((dao + delta) / 0.3):
			n.tran.bui(dat(so.kep[dang][1]) + Vector3(randf_range(-0.6, 0.6), 0.2, 0.2))
		if dao <= 0.0:
			_ra()
		return
	if not bam(KEY_J) or cho_go > 0.0:
		return
	cho_go = 0.55
	n.tran.vong_phep(n.global_position, 3.0, 0.7, Color(0.9, 0.8, 1.0))
	noi(n.global_position + Vector3(0, 0.6, 0), "Cốc.", KEM, 1.0)
	var gan := con[0]
	for i in con:
		if _xa(i) < _xa(gan):
			gan = i
	var d := _xa(gan)
	if d < 1.9:
		dang = gan
		dao = 1.6
		khoa(true)
		noi(dat(so.kep[gan][1]) + Vector3(0, 1.0, 0), "Đây rồi!", VANG, 1.6)
		return
	await get_tree().create_timer(0.45, false).timeout
	if not is_inside_tree():
		return
	var h: Vector3 = (dat(so.kep[gan][1]) - n.global_position).normalized() * minf(d, 2.4)
	if d < 5.0:
		noi(n.global_position + h + Vector3(0, 0.6, 0), "CỐC CỐC!", VANG, 1.7)
	elif d < 9.0:
		noi(n.global_position + h + Vector3(0, 0.6, 0), "Cốc cốc", KEM, 1.2)
	elif d < 16.0:
		noi(n.global_position + h + Vector3(0, 0.6, 0), "...cốc...", Color(0.8, 0.8, 0.85), 0.8)
	else:
		noi(n.global_position + Vector3(0, 1.0, 0), "(không nghe gì)", Color(0.75, 0.75, 0.8), 0.9)


func _xa(i: int) -> float:
	return Vector2(so.kep[i][1].x - nv().global_position.x, so.kep[i][1].z - nv().global_position.z).length()


func _ra() -> void:
	var k: Array = so.kep[dang]
	var x := nguoi_dien(k[0], k[1])
	nv().tran.no(dat(k[1]) + Vector3(0, 0.8, 0.2), 1.0, Color(0.85, 0.75, 0.6))
	HL.keu(x, k[2], 2.4)
	con.erase(dang)
	dang = -1
	khoa(false)
	if con.is_empty():
		xong(2.4)
	else:
		NV.ghi_kich(so.kep.size() - con.size())


## Mũi tên chỉ giúp thì hết chuyện: chỉ dẫn tới chỗ đống gạch thôi.
func cho_toi() -> Vector3:
	return so.cho
