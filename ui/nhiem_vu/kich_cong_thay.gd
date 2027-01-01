extends "res://ui/nhiem_vu/kich_goc.gd"
## Cõng một người qua các chỗ (Kha Trì 7): cõng thì đi chậm, không đánh được; bấm J là đặt xuống để đánh, lại gần bấm E cõng tiếp. so.hinh: người được cõng; so.moc: [chỗ, ...]; so.dot: {số mốc: [[loài, lệch], ...]}; so.lua: [chỗ có lửa]

const LUA := preload("res://canh/lua_chay.gd")
const TOC := 0.62
var thay: Node3D
var cong := true
var vi := 0
var vong: Node3D
var chu: Label3D
var cho_noi := 0.0


func _ready() -> void:
	vi = clampi(int(NV._t().dem), 0, so.moc.size() - 1)
	thay = nguoi_dien(so.hinh, nv().global_position)
	for p: Vector3 in so.get("lua", []):
		var l := Node3D.new()
		l.set_script(LUA)
		l.co = 1.8
		add_child(l)
		l.global_position = dat(p) + Vector3(0, 0.2, 0)
	chu = tao_chu(44)
	_dat_vong()
	nv().he_toc *= TOC
	ChuyenCanh.bao(so.nhac, 7.0)


func _exit_tree() -> void:
	super()
	if is_instance_valid(may) and is_instance_valid(may.nguoi) and may.nguoi.has_meta("giu_e"):
		may.nguoi.remove_meta("giu_e")
	if cong and is_instance_valid(may) and is_instance_valid(may.nguoi):
		nv().he_toc /= TOC


func _dat_vong() -> void:
	if vong:
		vong.queue_free()
	vong = VONG.tao(so.moc[vi], 1.4)
	add_child(vong)


func dong() -> String:
	return "%s %d/%d" % ["Cõng thầy đi" if cong else "Đánh xong cõng tiếp", vi, so.moc.size()]


func cho_toi() -> Vector3:
	return so.moc[vi] if cong else thay.global_position


func vap() -> void:
	may._don_quai()


func _xuong() -> void:
	cong = false
	nv().he_toc /= TOC
	thay.hinh.rotation.z = 0.0
	thay.global_position = dat(nv().global_position + Vector3(0, 0, -0.5))
	noi(thay.global_position + Vector3(0, 0.6, 0), "Thầy ngồi đây đã.", KEM, 1.2)


func _process(delta: float) -> void:
	var n := nv()
	HL.buoc(thay, Vector3.ZERO, 0.0, delta, false)
	if cong:
		var phai: bool = n.hinh.flip_h
		thay.global_position = n.global_position + Vector3(-0.28 if phai else 0.28, 0.62, -0.12)
		thay.huong = "trai"
		thay.phai = phai
		thay.hinh.rotation.z = 0.22 if not phai else -0.22
	chu.visible = false
	if het or ban():
		return
	cho_noi -= delta
	n.set_meta("giu_e", true)          # E là để cõng, đừng bắt chuyện với người đứng gần đó
	var con: Array = may.quai.filter(func(q: Variant) -> bool: return is_instance_valid(q) and q.con_song())
	if cong:
		if n.cho_bam != "" and n.cho_bam != "luot" or n.trang_thai in [n.CHEM, n.CHIEU, n.KY_NANG, n.GONG]:
			_xuong()
			return
		if Vector2(so.moc[vi].x - n.global_position.x, so.moc[vi].z - n.global_position.z).length() < 1.7:
			if so.dot.has(vi):
				for q: Array in so.dot[vi]:
					var x: Node3D = n.tran._tha(q[0], so.moc[vi] + q[1], true)
					may.quai.append(x)
					x._doi(x.DUOI)
				ChuyenCanh.bao("Có kẻ chặn đường! Bấm J đặt thầy xuống mà đánh.", 3.0)
			if so.has("loi") and vi < so.loi.size():
				HL.keu(thay, so.loi[vi], 2.2)
			vi += 1
			if vi >= so.moc.size():
				vi = so.moc.size() - 1
				xong(1.6)
				return
			NV.ghi_kich(vi)
			_dat_vong()
		return
	var gan := Vector2(thay.global_position.x - n.global_position.x, thay.global_position.z - n.global_position.z).length() < 2.2
	if not con.is_empty():
		return
	chu.visible = true
	chu.text = "E  Cõng thầy" if gan else "Lại đây"
	chu.global_position = thay.global_position + Vector3(0, 3.0, 0.3)
	if bam(KEY_E) and gan and n.trang_thai == n.THUONG:
		cong = true
		n.he_toc *= TOC
