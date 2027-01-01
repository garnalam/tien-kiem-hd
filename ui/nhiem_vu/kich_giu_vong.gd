extends "res://ui/nhiem_vu/kich_goc.gd"
## Đứng giữ một chỗ qua nhiều đợt (Kha Trì 1, Nhật Sa 1). so.dot: [[[loài, chỗ so với cho], ...], ...]; so.r: bán kính; so.thu: thứ phải giữ (như vat của vat_nv.gd); so.ten_thu
## so.loi_dot: lời hiện ra trước mỗi đợt; so.sang_dot: [tên thứ thay cho so.thu] không bắt buộc. Ra khỏi vòng lâu thì quái bu vào thứ ấy; nó hỏng thì làm lại đợt đang dở.

const VAT := preload("res://ui/nhiem_vu/vat_nv.gd")
const CHO_VE := 1.0

var vong: Node3D
var thu: Node3D
var chu: Label3D
var dot := 0
var nghi := 2.0
var ngoai := 0.0
var suc := 100.0
var kieng: Array[Vector4] = []


func _ready() -> void:
	dot = clampi(int(NV._t().dem), 0, so.dot.size() - 1)
	vong = VONG.tao(so.cho, _r())
	add_child(vong)
	chu = tao_chu(40)
	chu.global_position = dat(so.cho) + Vector3(0, 2.6, 0.2)
	_dat_thu()
	if so.get("bo_kieng", false):          # chuyện nhớ lại: hồi ấy cướp chưa biết sợ chỗ này
		kieng = nv().tran.vung_kieng.duplicate()
		nv().tran.vung_kieng.clear()
	ChuyenCanh.bao(so.nhac, 6.0)


func _exit_tree() -> void:
	super()
	if not kieng.is_empty() and is_instance_valid(may) and is_instance_valid(may.nguoi) and is_instance_valid(nv().tran):
		nv().tran.vung_kieng = kieng


func _r() -> float:
	return so.get("r", 3.0)


func _dat_thu() -> void:
	if not so.has("thu"):
		return
	if thu:
		thu.queue_free()
	thu = VAT.new()
	thu.so = so.thu[mini(dot, so.thu.size() - 1)] if so.thu is Array else so.thu
	add_child(thu)
	thu.global_position = dat(so.cho)


func dong() -> String:
	return "Về lại trong vòng!" if ngoai > CHO_VE else "%s: đợt %d/%d" % [so.get("dong", "Giữ vòng"), dot + 1, so.dot.size()]


func vap() -> void:
	may._don_quai()
	nghi = 1.8
	suc = 100.0
	ngoai = 0.0


func _process(delta: float) -> void:
	chu.visible = suc < 99.0
	chu.text = "%s %d%%" % [so.get("ten_thu", ""), int(suc)]
	if het or ban():
		return
	var n := nv()
	var v := n.global_position - (so.cho as Vector3)
	v.y = 0.0
	var trong: bool = v.length() < _r() or n.trang_thai == n.KY_NANG
	ngoai = 0.0 if trong else ngoai + delta
	vong.dung(ngoai <= CHO_VE)
	if nghi > 0.0:
		var truoc := nghi
		nghi -= delta
		if truoc > 1.4 and nghi <= 1.4 and so.has("loi_dot"):
			ChuyenCanh.bao(so.loi_dot[dot], 3.0)
		if nghi <= 0.0:
			for t: Array in so.dot[dot]:
				var q: Node3D = n.tran._tha(t[0], so.cho + t[1], true)
				may.quai.append(q)
				q._doi(q.DUOI)
		return
	var con: Array = may.quai.filter(func(q: Variant) -> bool: return is_instance_valid(q) and q.con_song())
	if con.is_empty():
		dot += 1
		nghi = 2.2
		suc = minf(suc + 40.0, 100.0)
		n.mau = minf(n.mau + n.mau_toi_da * 0.35, n.mau_toi_da)
		n.noi_luc = n.noi_luc_toi_da
		n.hoi_kn[n.bo_hinh][0] = 0.0
		if dot >= so.dot.size():
			dot = so.dot.size() - 1
			noi(n.global_position + Vector3(0, 1.2, 0), str(so.get("ket", "Giữ được rồi!")), VANG, 1.5)
			xong(1.6)
			return
		NV.ghi_kich(dot)
		_dat_thu()
		return
	for q in con:
		if q.trang_thai == q.DAO:
			q._doi(q.DUOI)
		if ngoai > CHO_VE and so.has("thu"):
			q.bi_du(so.cho, 0.3)
			if Vector2(q.global_position.x - so.cho.x, q.global_position.z - so.cho.z).length() < 2.6:
				suc -= 14.0 * delta
	if ngoai <= CHO_VE:
		suc = minf(suc + 4.0 * delta, 100.0)
	elif not so.has("thu"):
		suc -= 22.0 * delta
	if suc <= 0.0:
		may._do_day(so)
