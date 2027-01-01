extends "res://ui/nhiem_vu/kich_goc.gd"
## Trận không thắng được. Gục thì bấm J liên tục để đứng dậy; đủ so.lan lần thì thôi, màn tối lại, tỉnh dậy ở so.lui.
## so.trum: loài; so.ten: tên trên bảng; so.noi: lời hắn nói mỗi lần mình gục; so.phu: [[hình nv_, chỗ, nhìn phải, dáng]] người nằm quỳ quanh đó
## Không bắt buộc: so.dung_day (mặc định true): false = gục một lần là hết · so.tu_xa: chỗ hắn đứng
##   so.do: hắn đỡ được mọi đòn ("Đỡ!") · so.doi_danh: hắn đứng yên tới khi mình ra tay trước · so.tu_dung: chém trúng bấy nhiêu nhát thì nhát sau tự dừng, có so.loi_dung
##   so.can_trung: phải trúng hắn bấy nhiêu đòn, so.loi_trung: hiện ra lúc đủ; hắn chỉ hạ mình lần cuối khi đã đủ · so.vo_san: hắn đập nát từng ô sàn (nửa cạnh vùng, m)

const ROI := preload("res://ui/nhiem_vu/con_roi.gd")
const MOI_NHAT := 0.12
const TUT := 0.16
const LAU_NHAT := 20.0

var han: Node3D
var chu: Label3D
var da := 0
var nam := false
var day := 0.0
var gio := 0.0
var trung := 0
var mau_cu := 0.0
var cho_trung := 0.0
var da_du := false
var o: Array[Dictionary] = []      # ô sàn: {p, m, vo}
var cho_dap := 2.2
var o_dap := -1
var gio_dap := 0.0
var cho_tot := Vector3.ZERO
var don := {}


func _ready() -> void:
	da = clampi(int(NV._t().dem), 0, _lan() - 1)
	for p: Array in so.get("phu", []):
		var x := ROI.tao(p[0], so.cho + p[1], p[2])
		add_child(x)
		x.lam(p[3])
	han = nv().tran._tha(so.trum, so.cho + so.get("tu_xa", Vector3(2.0, 0, 0)), true)
	may.quai.append(han)
	mau_cu = han.so.mau
	if not so.get("doi_danh", false):
		han._doi(han.DUOI)
	chu = tao_chu(48)
	chu.modulate = Color(1.0, 0.8, 0.4)
	chu.visible = false
	if so.has("vo_san"):
		_lat_san()
	ChuyenCanh.bao(so.get("nhac", "Cầm cự được bao lâu hay bấy lâu!"), 4.5)


func _lan() -> int:
	return int(so.get("lan", 3))


func dong() -> String:
	if nam:
		return "Bấm J để đứng dậy"
	if so.has("can_trung") and not da_du:
		return "%s %d/%d" % [so.hud, trung, so.can_trung]
	return str(so.hud)


func cho_toi() -> Vector3:
	return han.global_position if is_instance_valid(han) else so.cho


## viec_nv.gd gọi khi nhân vật hết máu.
func guc() -> void:
	if nam or het:
		return
	nam = true
	day = 0.0
	gio = 0.0
	var n := nv()
	n.mau = 1.0
	n.bat_tu = 99.0
	n.day = Vector3.ZERO
	n._doi(n.KEO)
	n.tran.rung(0.4)
	n.tran.bui(n.position)
	_dung_han(true)
	if so.has("can_trung") and not da_du and da >= _lan() - 1:
		da -= 1                                   # chưa làm xong việc thì chưa được nằm luôn
	da += 1
	NV.ghi_kich(mini(da, _lan() - 1))
	var ds: Array = so.noi
	n.tran.hien_so(han.position + Vector3(0, han.so.cao - 1.8, 0), ds[mini(da, ds.size()) - 1], KEM, 1.5)
	if da >= _lan():
		_ket()


func _dung_han(co: bool) -> void:
	if is_instance_valid(han):
		han.set_deferred("process_mode", Node.PROCESS_MODE_DISABLED if co else Node.PROCESS_MODE_INHERIT)
		if co:
			han.vl.set_shader_parameter("nhuom", Color.BLACK)


func _process(delta: float) -> void:
	if het or not is_instance_valid(han):
		return
	var n := nv()
	if nam:
		_nam_day(delta)
		return
	_dem_trung(delta)
	if ban() or het:
		return
	if so.get("doi_danh", false) and trung == 0:
		han.nghi = 1.0
		han.van = Vector3.ZERO
		if han.trang_thai == han.DUOI:
			han._doi(han.DAO)
		han.dich = han.position
	gio += delta
	if so.has("vo_san"):
		_vo_san(delta)
	if gio > LAU_NHAT * (1.6 if so.has("can_trung") and not da_du else 1.0) and n.trang_thai == n.THUONG and not (so.get("doi_danh", false) and trung == 0):
		n.tran.song_dat(n.position, 1.4)
		n.bat_tu = 0.0
		n.trung_don(99999.0, Vector3.ZERO)


func _dem_trung(delta: float) -> void:
	cho_trung -= delta
	if han.mau < mau_cu - 0.5 and cho_trung <= 0.0:
		cho_trung = 0.25
		trung += 1
		if so.get("do", false):
			nv().tran.hien_so(han.position + Vector3(0, han.so.cao - 1.4, 0), "Đỡ!", Color(0.8, 0.9, 1.0), 1.4)
			nv().tran.no_vang(han.position + Vector3(0, 1.3, 0.3), 0.7)
		if so.get("doi_danh", false) and trung == 1:
			han._doi(han.DUOI)
		if so.has("can_trung") and trung >= int(so.can_trung) and not da_du:
			da_du = true
			nv().tran.hien_so(han.position + Vector3(0, han.so.cao - 0.8, 0), so.loi_trung, VANG, 1.6)
			nv().tran.rung(0.3)
		if so.has("tu_dung") and trung >= int(so.tu_dung):
			_tu_dung()
	han.mau = han.so.mau
	mau_cu = han.mau
	han._ve_thanh()


func _nam_day(delta: float) -> void:
	var n := nv()
	if is_instance_valid(han):
		han.hinh.frame = int(Time.get_ticks_msec() / 200.0) % 4
	gio += delta
	if bam(KEY_J) and gio > 0.6:
		day += MOI_NHAT
		n.tran.bui(n.position)
	day = maxf(day - TUT * delta, 0.0)
	chu.visible = gio > 0.6
	chu.text = "Bấm J liên tục\n" + "|".repeat(int(day * 20.0)) + ".".repeat(20 - mini(int(day * 20.0), 20))
	chu.global_position = n.global_position + Vector3(0, 2.4, 0.3)
	if day >= 1.0:
		nam = false
		gio = 0.0
		chu.visible = false
		n._doi(n.THUONG)
		n.cho_bam = ""
		n.mau = n.mau_toi_da * 0.6
		n.noi_luc = n.noi_luc_toi_da
		n.bat_tu = 1.5
		n.tran.vong_phep(n.position, 3.0, 0.6, Color(1.0, 0.5, 0.2))
		_dung_han(false)
		ChuyenCanh.bao("Đứng dậy được rồi! (%d/%d)" % [da, _lan() - 1], 2.0)


## Nghiêm Thạch: nhát rìu tự dừng giữa chừng.
func _tu_dung() -> void:
	het = true
	var n := nv()
	khoa(true)
	_dung_han(true)
	n._doi(n.THUONG)
	n.bat_tu = 99.0
	for c: String in so.loi_dung:
		n.tran.hien_so((han if c.begins_with("*") else n).position + Vector3(0, 1.2, 0), c.trim_prefix("*"), KEM, 1.5)
		await get_tree().create_timer(1.7, false).timeout
	n.tran.song_dat(n.position, 1.6)
	n.tran.rung(0.5)
	n._doi(n.KEO)
	_ket()


func _ket() -> void:
	het = true
	chu.visible = false
	var n := nv()
	may.dang_do = true
	n.set_meta("dang_noi", true)
	await get_tree().create_timer(1.8).timeout
	await ChuyenCanh._man_toi(1.0)
	han.queue_free()
	may.quai.clear()
	may.dat_nguoi_choi(so.lui)
	n._doi(n.THUONG)
	nam = false
	await get_tree().create_timer(0.7).timeout
	may.hoi_day()
	n.remove_meta("dang_noi")
	dang_khoa = false
	n.bat_tu = 1.0
	may.dang_do = false
	NV.xong_kich()
	await ChuyenCanh._man_toi(0.0)


# ---------------- Kiều Mãn: sàn vỡ từng ô ----------------

func _lat_san() -> void:
	var r: float = so.vo_san
	var c := r * 2.0 / 4.0
	cho_tot = nv().global_position
	for i in 16:
		var p: Vector3 = so.cho + Vector3(-r + c * (i % 4 + 0.5), 0, -r + c * (int(i / 4.0) + 0.5))
		var m := MeshInstance3D.new()
		var t := PlaneMesh.new()
		t.size = Vector2(c - 0.12, c - 0.12)
		m.mesh = t
		var v := StandardMaterial3D.new()
		v.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
		v.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
		v.albedo_color = Color(1, 0.3, 0.15, 0.0)
		m.material_override = v
		m.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		add_child(m)
		m.global_position = dat(p) + Vector3(0, 0.05, 0)
		o.append({"p": dat(p), "m": m, "vo": false, "c": c})


func _o_cua(p: Vector3) -> int:
	for i in o.size():
		if absf(p.x - o[i].p.x) < o[i].c * 0.5 and absf(p.z - o[i].p.z) < o[i].c * 0.5:
			return i
	return -1


func _vo_san(delta: float) -> void:
	var n := nv()
	var i := _o_cua(n.global_position)
	if i >= 0 and not o[i].vo:
		cho_tot = n.global_position
	if o_dap < 0:
		cho_dap -= delta
		if cho_dap <= 0.0:
			o_dap = i
			if i < 0 or o[i].vo:
				o_dap = range(o.size()).filter(func(k: int) -> bool: return not o[k].vo).pick_random()
			gio_dap = 1.0
	else:
		gio_dap -= delta
		o[o_dap].m.material_override.albedo_color = Color(1, 0.3, 0.15, 0.35 + 0.25 * sin(gio_dap * 20.0))
		if gio_dap <= 0.0:
			var x := o[o_dap]
			x.vo = true
			x.m.material_override.albedo_color = Color(0.07, 0.05, 0.05, 0.94)
			n.tran.song_dat(x.p, 1.3)
			n.tran.bui(x.p + Vector3(0.4, 0, 0))
			n.tran.bui(x.p + Vector3(-0.4, 0, 0.3))
			n.tran.rung(0.4)
			if _o_cua(n.global_position) == o_dap:
				n.trung_don(n.mau_toi_da * 0.3, Vector3.ZERO)
			o_dap = -1
			cho_dap = 0.7
	if i >= 0 and o[i].vo and n.trang_thai != n.LUOT and not nam:      # hụt chân xuống ô vỡ
		n.trung_don(n.mau_toi_da * 0.08, (cho_tot - n.global_position).normalized() * 6.0)
	if o.filter(func(x: Dictionary) -> bool: return not x.vo).size() <= 1 and not nam:
		n.bat_tu = 0.0
		da = _lan() - 1
		n.trung_don(99999.0, Vector3.ZERO)
