extends "res://ui/nhiem_vu/kich_goc.gd"
## Nghe rồi gõ lại đúng thứ tự (Phù Dao 1, 4; Cao Tịch 2). so.nut: [{cho: chỗ so với so.cho, ten: "Tang", luoi/bang/to: hình (vat_nv.gd), hinh}]
## so.bai: [[0, 2, 1], ...] từng khúc, số là thứ tự trong so.nut. Chum thì đứng cạnh rồi bấm J; so.phim: gảy đàn tại chỗ, bấm W A S D (hoặc mũi tên) thay cho đi tới.
## so.vo: khúc cuối gõ xong thì cái chum số ấy vỡ.

const VAT := preload("res://ui/nhiem_vu/vat_nv.gd")
const MAU := [Color(1.0, 0.55, 0.4), Color(1.0, 0.85, 0.4), Color(0.5, 0.95, 0.6), Color(0.5, 0.8, 1.0), Color(0.85, 0.6, 1.0)]
const PHIM := [[KEY_W, KEY_UP, "W"], [KEY_A, KEY_LEFT, "A"], [KEY_S, KEY_DOWN, "S"], [KEY_D, KEY_RIGHT, "D"]]
const NHIP := 0.62

var bai := 0
var vi := 0
var nghe := true
var gio := -1.4
var nut: Array[Dictionary] = []


func _ready() -> void:
	bai = clampi(int(NV._t().dem), 0, so.bai.size() - 1)
	for i in so.nut.size():
		var d: Dictionary = so.nut[i]
		var p := dat(so.cho + d.cho)
		var v: Node3D = null
		if d.has("hinh"):
			v = VAT.new()
			v.so = d
			add_child(v)
			v.global_position = p
		var l := tao_chu(48)
		l.text = str(d.ten)
		l.modulate = MAU[i % MAU.size()]
		l.global_position = p + Vector3(0, float(d.get("cao", 2.0)), 0.2)
		nut.append({"p": p, "vat": v, "chu": l})
	ChuyenCanh.bao(so.nhac, 6.0)


func dong() -> String:
	return "Nghe cho kỹ" if nghe else "%s %d/%d" % [so.get("dong", "Gõ lại"), vi, so.bai[bai].size()]


func _keu(i: int, to := 1.0) -> void:
	var x: Dictionary = nut[i]
	nv().tran.vong_phep(x.p, 2.2 * to, 0.5, MAU[i % MAU.size()])
	noi(x.p + Vector3(0, float(so.nut[i].get("cao", 2.0)) - 0.6, 0.2), str(so.nut[i].get("tieng", so.nut[i].ten)) + "!", MAU[i % MAU.size()], 1.5)
	if x.vat:
		var tw: Tween = x.vat.create_tween()
		tw.tween_property(x.vat, "scale", Vector3(1.1, 0.9, 1.1), 0.07)
		tw.tween_property(x.vat, "scale", Vector3.ONE, 0.12)


func _process(delta: float) -> void:
	if het or ban():
		return
	var n := nv()
	var xa := Vector2(n.global_position.x - so.cho.x, n.global_position.z - so.cho.z).length()
	if xa > float(so.get("tam", 7.0)) and not dang_khoa:
		gio = -0.6
		nghe = true
		vi = 0
		return
	if so.get("phim", false) and not dang_khoa and n.trang_thai == n.THUONG:
		if xa > 2.0:
			return
		n.global_position = dat(so.cho)
		khoa(true)
	var b: Array = so.bai[bai]
	if nghe:
		var truoc := gio
		gio += delta
		for i in b.size():
			if truoc < i * NHIP and gio >= i * NHIP:
				_keu(b[i])
		if gio > b.size() * NHIP + 0.2:
			nghe = false
			vi = 0
			noi(n.global_position + Vector3(0, 1.2, 0), "Tới lượt mình!", KEM, 1.1)
		return
	var go := -1
	if so.get("phim", false):
		for i in 4:
			var a := bam(PHIM[i][0])
			if bam(PHIM[i][1]) or a:
				go = i
	elif bam(KEY_J):
		var gan := 2.6
		for i in nut.size():
			var d := Vector2(n.global_position.x - nut[i].p.x, n.global_position.z - nut[i].p.z).length()
			if d < gan:
				gan = d
				go = i
	if go < 0:
		return
	_keu(go)
	if go != b[vi]:
		nv().tran.rung(0.15)
		ChuyenCanh.bao(so.get("sai", "Sai tiếng rồi. Nghe lại từ đầu khúc này."), 2.5)
		nghe = true
		gio = -1.6
		vi = 0
		return
	vi += 1
	if vi < b.size():
		return
	bai += 1
	noi(n.global_position + Vector3(0, 1.4, 0), "Đúng rồi!", VANG, 1.4)
	if bai >= so.bai.size():
		bai = so.bai.size() - 1
		if so.has("vo"):
			_vo(so.vo)
		if dang_khoa:
			khoa(false)
		xong(1.8)
		return
	NV.ghi_kich(bai)
	nghe = true
	gio = -1.4
	vi = 0


func _vo(i: int) -> void:
	await get_tree().create_timer(0.5, false).timeout
	if not is_inside_tree():
		return
	nv().tran.no(nut[i].p + Vector3(0, 0.8, 0.2), 1.6, Color(0.95, 0.75, 0.5))
	nv().tran.bui(nut[i].p)
	nv().tran.rung(0.35)
	nut[i].chu.text = "Choang!"
	if nut[i].vat:
		nut[i].vat.visible = false
