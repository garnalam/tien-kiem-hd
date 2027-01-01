extends "res://ui/nhiem_vu/kich_goc.gd"
## Người ta hỏi, phải trả lời ngay (Đan Hà 7): mỗi câu có giờ, bấm 1 2 3; không kịp thì họ hỏi lại, gắt hơn. so.cau: [{ai, hinh, hoi, giuc, dap: [[câu chọn, lời đáp], ...]}]; so.giay

var vi := 0
var gio := 0.0
var dap := -1
var bang: Control
var nguoi_hoi: Array[Node3D] = []


func _ready() -> void:
	vi = clampi(int(NV._t().dem), 0, so.cau.size() - 1)
	for i in so.cau.size():
		nguoi_hoi.append(nguoi_dien(so.cau[i].hinh, so.cho + Vector3((i - (so.cau.size() - 1) * 0.5) * 2.2, 0, -1.6), "xuong"))
	bang = preload("res://ui/nhiem_vu/bang_hoi.gd").new()
	may.hud.add_child(bang)
	gio = -1.0
	ChuyenCanh.bao(so.nhac, 4.0)


func _exit_tree() -> void:
	super()
	if is_instance_valid(bang):
		bang.queue_free()


func dong() -> String:
	return "Trả lời %d/%d" % [vi, so.cau.size()]


func _process(delta: float) -> void:
	for x in nguoi_hoi:
		HL.buoc(x, Vector3.ZERO, 0.0, delta, false)
	var n := nv()
	if het or ban():
		return
	if not dang_khoa:
		if Vector2(n.global_position.x - so.cho.x, n.global_position.z - so.cho.z).length() > 2.4 or n.trang_thai != n.THUONG:
			return
		n.global_position = dat(so.cho)
		khoa(true)
		n._quay(Vector2(0, -1))
	gio += delta
	var c: Dictionary = so.cau[vi]
	if dap >= 0:
		if gio < 2.2:
			return
		dap = -1
		vi += 1
		if vi >= so.cau.size():
			vi = so.cau.size() - 1
			bang.dat([], 0.0)
			khoa(false)
			xong(0.6)
			return
		NV.ghi_kich(vi)
		gio = -0.3
		return
	if gio < 0.0:
		bang.dat([], 0.0)
		return
	var giay: float = so.get("giay", 6.0)
	bang.dat([c.ai + ": " + c.hoi] + c.dap.map(func(d: Array) -> String: return d[0]), 1.0 - gio / giay)
	for i in c.dap.size():
		if bam([KEY_1, KEY_2, KEY_3][i]):
			dap = i
			gio = 0.0
			bang.dat([], 0.0)
			HL.keu(nguoi_hoi[vi], c.dap[i][1], 2.0)
			return
	if gio > giay:
		gio = -0.8
		HL.keu(nguoi_hoi[vi], c.giuc, 1.6)
		n.tran.rung(0.12)
