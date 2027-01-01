extends "res://ui/nhiem_vu/kich_goc.gd"
## Chạy qua các chỗ lần lượt. so.moc: [chỗ, ...]; không bắt buộc: so.loi: lời hiện ra ở từng chỗ; so.dung: phải đứng lại bấy nhiêu giây;
## so.duoi: [[hình người, giây xuất phát sau], ...] kẻ đuổi theo đúng vết chân, chạm phải thì về lại chỗ vừa qua; so.toc: chúng chạy nhanh bao nhiêu; so.keu: lời chúng kêu;
## so.gio: hết bấy nhiêu giây mà chưa xong thì làm lại; so.do_vat: hình bày ở mỗi chỗ (vat_nv.gd), tới nơi thì so.vat_xong: "do" đổ xuống, "an" biến mất, "" để nguyên
## so.tu_do: tới chỗ nào trước cũng được; so.dong: "%d/%d"

const VAT := preload("res://ui/nhiem_vu/vat_nv.gd")
const GAN := 1.7

var da: Array[int] = []
var vong: Array[Node3D] = []
var vat: Array[Node3D] = []
var ke: Array[Dictionary] = []
var vet: Array[Vector3] = []
var o_day := 0.0
var con := 0.0
var cho_keu := 1.0
var chu: Label3D
var thoat := 0.0


func _ready() -> void:
	for i in int(NV._t().dem):
		da.append(i)
	con = so.get("gio", 0.0)
	for i in so.moc.size():
		var v := VONG.tao(so.moc[i], GAN - 0.3)
		add_child(v)
		vong.append(v)
		if so.has("do_vat"):
			var x := VAT.new()
			x.so = so.do_vat[i] if so.do_vat is Array else so.do_vat
			add_child(x)
			x.global_position = dat(so.moc[i] + so.get("lech_vat", Vector3.ZERO))
			vat.append(x)
			if i in da:
				_xong_vat(i, true)
	chu = tao_chu(48)
	chu.visible = false
	for d: Array in so.get("duoi", []):
		ke.append({"n": null, "anh": d[0], "cho": float(d[1])})
	ChuyenCanh.bao(so.nhac, 6.0)


func dong() -> String:
	var s: String = str(so.get("dong", so.hud + " %d/%d")) % [da.size(), so.moc.size()]
	return s + (" (%ds)" % ceili(con) if so.has("gio") else "")


func _ke_tiep() -> int:
	if not so.get("tu_do", false):
		return mini(da.size(), so.moc.size() - 1)
	var gan := -1
	for i in so.moc.size():
		if not i in da and (gan < 0 or _xa(so.moc[i]) < _xa(so.moc[gan])):
			gan = i
	return maxi(gan, 0)


func _xa(p: Vector3) -> float:
	return Vector2(p.x - nv().global_position.x, p.z - nv().global_position.z).length()


func cho_toi() -> Vector3:
	return so.moc[_ke_tiep()]


func vap() -> void:
	_lui_lai()


func _lui_lai() -> void:
	vet.clear()
	thoat = 2.0
	for k in ke:
		if is_instance_valid(k.n):
			k.n.queue_free()
		k.n = null
		k.cho = 1.6 + ke.find(k) * 0.8
	may.dat_nguoi_choi(so.moc[da[-1]] if not da.is_empty() else so.get("lui", so.cho))


func _process(delta: float) -> void:
	var n := nv()
	var k := _ke_tiep()
	for i in vong.size():
		vong[i].visible = not i in da and (i == k or so.get("tu_do", false))
	if het or ban():
		return
	thoat -= delta
	if so.has("gio") and (not da.is_empty() or _xa(so.moc[k]) < 12.0):
		con -= delta
		if con <= 0.0:
			con = so.gio
			for i in da:
				_xong_vat(i, true, false)
			da.clear()
			NV.ghi_kich(0)
			ChuyenCanh.bao(so.get("het_gio", "Không kịp rồi. Làm lại từ đầu."), 3.0)
			_lui_lai()
			return
	if _xa(so.moc[k]) < GAN and thoat <= 0.0 or _xa(so.moc[k]) < GAN and o_day > 0.0:
		o_day += delta
		var can: float = so.get("dung", 0.0)
		chu.visible = can > 0.0
		chu.text = "|".repeat(int(minf(o_day / maxf(can, 0.01), 1.0) * 12.0)) + ".".repeat(12 - int(minf(o_day / maxf(can, 0.01), 1.0) * 12.0))
		chu.global_position = n.global_position + Vector3(0, 3.4, 0.3)
		if o_day >= can:
			_toi(k)
	else:
		o_day = 0.0
		chu.visible = false
	_duoi(delta)


func _toi(k: int) -> void:
	o_day = 0.0
	chu.visible = false
	da.append(k)
	nv().tran.vong_phep(dat(so.moc[k]), 2.8, 0.6, VANG)
	if so.has("loi"):
		noi(nv().global_position + Vector3(0, 1.4, 0), str(so.loi[k]), KEM, 1.4)
	_xong_vat(k, false)
	if da.size() >= so.moc.size():
		for x in ke:
			if is_instance_valid(x.n):
				HL.keu(x.n, str(so.get("chiu", "Thôi, chịu!")), 1.8)
		xong(1.8)
		return
	if not so.get("tu_do", false):
		NV.ghi_kich(da.size())


func _xong_vat(i: int, ngay: bool, xong_ := true) -> void:
	if i >= vat.size():
		return
	var x := vat[i]
	match str(so.get("vat_xong", "")):
		"do":
			var g := 86.0 if xong_ else 0.0
			if ngay:
				x.rotation_degrees.z = g
			else:
				nv().tran.bui(x.global_position)
				x.create_tween().tween_property(x, "rotation_degrees:z", g, 0.6).set_ease(Tween.EASE_IN).set_trans(Tween.TRANS_QUAD)
		"an":
			x.visible = not xong_


## Kẻ đuổi chạy đúng vết chân nên không xuyên qua đồ vật.
func _duoi(delta: float) -> void:
	if ke.is_empty():
		return
	var p := nv().global_position
	if vet.is_empty() or vet[-1].distance_to(p) > 0.3:
		vet.append(p)
	cho_keu -= delta
	for k in ke:
		if k.n == null:
			if vet.size() < 8:
				continue
			k.cho -= delta
			if k.cho <= 0.0:
				k.n = nguoi_dien(k.anh, vet[0])
				k.vi = 0
			continue
		var x: Node3D = k.n
		if k.vi < vet.size() and Vector2(vet[k.vi].x - x.global_position.x, vet[k.vi].z - x.global_position.z).length() < 0.35:
			k.vi += 1
		var toi: Vector3 = vet[k.vi] if k.vi < vet.size() else p
		if Vector2(p.x - x.global_position.x, p.z - x.global_position.z).length() < 2.2:
			toi = p
		var h := toi - x.global_position
		h.y = 0.0
		HL.buoc(x, h, float(so.get("toc", 5.2)), delta)
		if cho_keu <= 0.0 and so.has("keu"):
			cho_keu = 2.4
			HL.keu(x, so.keu.pick_random(), 1.4)
		if Vector2(p.x - x.global_position.x, p.z - x.global_position.z).length() < 0.95 and thoat <= 0.0:
			nv().tran.rung(0.2)
			ChuyenCanh.bao(so.get("bat", "Bị bắt rồi! Chạy lại từ chỗ vừa qua."), 2.5)
			_lui_lai()
			return
