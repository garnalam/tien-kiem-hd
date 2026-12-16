extends Node3D
## Sóng âm J / JJ / JJJ của phái đàn tranh (Thổ): chui dần ra từ dây đàn (nam) hay lòng bàn tay (nữ), bay thẳng rồi tan.
## Nam: nho, lon (lưỡi sóng), loc (lốc dây đàn). Nữ: hoa, hoa_lon (hoa âm), buom (bướm vàng).
## Hình: chien_dau/song_dan_<loại>[_xuong|_len].png (tools/vfx_dan_nam.py: 8 cột, khung 0-15 bay lặp, rồi tan; hoa và bướm thêm 3 khung cuối = búp nở).
## J và JJ trúng con đầu tiên là tan; loại xuyên (JJJ) đi qua cả hàng quái, đánh ngã.

const DUNG_HINH := preload("res://chien_dau/dung_hinh.gd")
const MAU := Color(1.0, 0.78, 0.36)
const TOC := 17.0
const NX := 0.0366667        # một điểm ảnh theo chiều ngang, chiều đứng (m)
const NY := 0.04375
const SAU := 0.65           # máy quay nghiêng 33 độ: lùi 1 m về phía máy quay thấp đi trên màn hình bằng 0,65 m chiều đứng
# so: số khung · hang · mui: từ giữa hình tới mũi sóng (điểm ảnh) · xa: bay bao xa (m) · rong: nửa bề ngang trúng quái (m)
# xuyen: đi qua cả hàng quái · lui: cắt đuôi ở sau mũi sóng bao nhiêu điểm ảnh · no: chỗ búp hoa nở (tâm hình) · ha: hạ thấp dần khi bay (điểm ảnh) · toi: xem TOI
# dau: chỗ mũi sóng rời đàn, tính từ giữa người (đã cộng LECH trong tools/don_ghep.py) (điểm ảnh: ngang dương = phía trước / bên phải, cao)
const LOAI := {
	"nho": {"so": 32, "hang": 4, "mui": 30.0, "rong": 0.85, "day": 6.0, "xa": {"trai": 7.0, "xuong": 8.2, "len": 7.0},
		"dau": {"trai": Vector2(40, 30), "xuong": Vector2(12, 0), "len": Vector2(14, 62)}},
	"lon": {"so": 32, "hang": 4, "mui": 51.0, "rong": 1.05, "day": 8.0, "xa": {"trai": 7.2, "xuong": 8.4, "len": 7.2},
		"dau": {"trai": Vector2(40, 34), "xuong": Vector2(2, -10), "len": Vector2(12, 58)}},
	"loc": {"so": 28, "hang": 4, "mui": 62.0, "rong": 1.15, "day": 11.0, "xuyen": true, "xa": {"trai": 7.6, "xuong": 8.6, "len": 7.6},
		"dau": {"trai": Vector2(66, 30), "xuong": Vector2(8, 3), "len": Vector2(8, 46)}},
	"hoa": {"so": 27, "hang": 4, "mui": 32.0, "lui": 36.0, "rong": 0.9, "day": 6.0, "xa": {"trai": 7.2, "xuong": 8.0, "len": 7.0},
		"dau": {"trai": Vector2(50, 46), "xuong": Vector2(27, -12), "len": Vector2(36, 84)}, "toi": {"trai": 1.6, "xuong": 1.0, "len": 2.0},
		"no": {"trai": Vector2(20, 55), "xuong": Vector2(25, 46), "len": Vector2(31, 52)}},
	"hoa_lon": {"so": 26, "hang": 4, "mui": 48.0, "lui": 50.0, "rong": 1.1, "day": 8.0, "xa": {"trai": 6.8, "xuong": 7.2, "len": 6.8},
		"dau": {"trai": Vector2(85, 28), "xuong": Vector2(7, -45), "len": Vector2(6, 101)}, "toi": {"trai": 2.6, "xuong": 2.3, "len": 2.6},
		"no": {"trai": Vector2(54, 28), "xuong": Vector2(7, -14), "len": Vector2(6, 70)}},
	"buom": {"so": 26, "hang": 4, "mui": 25.0, "lui": 52.0, "rong": 1.25, "day": 11.0, "xuyen": true, "xa": {"trai": 6.8, "xuong": 7.6, "len": 7.2},
		"dau": {"trai": Vector2(116, 70), "xuong": Vector2(7, -44), "len": Vector2(6, 138)}, "toi": {"trai": 3.6, "xuong": 2.3, "len": 3.0},
		"ha": {"trai": 28.0, "xuong": 0.0, "len": 46.0}, "no": {"trai": Vector2(84, 71), "xuong": Vector2(7, -12), "len": Vector2(6, 114)}},
}
const NHIP_NO := 0.03        # một khung búp nở (s)
# mũi sóng lúc mới ra đã ở trước người bao xa trên mặt đất (m), để tính trúng quái cho khớp mắt nhìn
const TOI := {"trai": 0.0, "xuong": 0.5, "len": 1.4}

var tran: Node3D
var nguoi: CharacterBody3D
var loai := "nho"
var goc := Vector3.ZERO
var huong := Vector3.LEFT
var mat := "trai"
var sat := 12.0
var hat := false             # trúng thì hất tung
var la_phan := false
var co := 1.0
var cho_no := false          # hoa / bướm: mới là búp nở ở tay, đợi nhân vật gọi phong()

var L: Dictionary
var hinh: Sprite3D
var den: OmniLight3D
var dau := Vector3.ZERO
var t := 0.0
var di := 0.0
var tan := -1.0              # đồng hồ lúc tan (âm = đang bay)
var da := {}
var dung := INF              # trúng rồi thì bay tới đây mới tan (sát quái vẫn kịp thấy sóng ra khỏi đàn)


func _ready() -> void:
	L = LOAI[loai]
	hinh = DUNG_HINH.tao("song_dan_" + loai + {"trai": "", "xuong": "_xuong", "len": "_len"}[mat], 8, L.hang, false)
	hinh.scale *= co
	hinh.material_override.set_shader_parameter("phat", 1.15)
	add_child(hinh)
	den = OmniLight3D.new()
	den.light_color = MAU
	den.light_energy = 0.0
	den.omni_range = 3.5 if loai in ["nho", "hoa"] else 4.5
	den.position = Vector3(0, 0, 0.5)
	add_child(den)
	_dat_goc()
	position = dau
	if cho_no:
		_no()


## Tính chỗ xuất phát và mặt cắt theo goc, huong.
func _dat_goc() -> void:
	var d: Vector2 = L.dau[mat] * co
	var lui: float = L.get("lui", 0.0) * co
	var mui: float = L.mui * co
	# tâm hình lúc mũi sóng còn ở mép đàn; chỗ nào chưa qua mép đàn thì chưa hiện
	var cat := Vector4.ZERO
	if mat == "trai":
		var ben := signf(huong.x)
		dau = goc + Vector3((d.x - mui) * NX * ben, d.y * NY, 0.08)
		cat = Vector4(ben, 0, 0, ben * goc.x + (d.x - lui) * NX)
	elif mat == "xuong":
		dau = goc + Vector3(d.x * NX, (d.y + mui) * NY, 0.1)
		cat = Vector4(0, -1.0, SAU, -(d.y + lui) * NY + SAU * goc.z)
	else:
		dau = goc + Vector3(d.x * NX, (d.y - mui) * NY, -0.1)
		cat = Vector4(0, 1.0, -SAU, (d.y - lui) * NY - SAU * goc.z)
	hinh.flip_h = mat == "trai" and huong.x < 0.0
	hinh.material_override.set_shader_parameter("cat", cat)


## Búp nở ở tay: đi theo người, dời dần tới chỗ sẽ bay ra. Đòn bị ngắt thì búp mất.
func _no() -> void:
	if nguoi.trang_thai != nguoi.CHEM:
		queue_free()
		return
	goc = Vector3(nguoi.position.x, 0, nguoi.position.z)
	_dat_goc()
	var k := mini(int(t / NHIP_NO), 2)
	hinh.frame = L.so + k
	var p: Vector2 = L.no[mat] * co
	# tâm hoa lệch khỏi giữa ảnh (phần đuôi dây dài): mũi sóng tới giữa hoa = lui / 2
	var le: float = L.mui - L.lui * 0.5
	var tay := goc
	if mat == "trai":
		tay += Vector3((p.x - le * co) * NX * signf(huong.x), p.y * NY, 0.08)
	elif mat == "xuong":
		tay += Vector3(p.x * NX, (p.y + le * co) * NY, 0.1)
	else:
		tay += Vector3(p.x * NX, (p.y - le * co) * NY, -0.1)
	position = tay.lerp(dau, 0.5 if k == 2 else 0.0)
	# giấu dây đuôi phía sau búp hoa, khỏi vắt qua người
	var sau: float = (le - L.lui * 0.5 - 6.0) * co
	var cat := Vector4(0, 1.0, 0, position.y + sau * NY)
	if mat == "trai":
		cat = Vector4(signf(huong.x), 0, 0, signf(huong.x) * position.x + sau * NX)
	elif mat == "xuong":
		cat = Vector4(0, -1.0, 0, -position.y + sau * NY)
	hinh.material_override.set_shader_parameter("cat", cat)
	den.light_energy = 1.2 * minf(t / 0.09, 1.0)


## Nhân vật vừa vung tay: búp hoa thành sóng bay đi.
func phong(h: Vector3, s: float, hat_tung: bool, phan: bool) -> void:
	cho_no = false
	goc = Vector3(nguoi.position.x, 0, nguoi.position.z)
	huong = Vector3(h.x, 0, h.z).normalized()
	sat = s
	hat = hat_tung
	la_phan = phan
	t = 0.0
	_dat_goc()
	position = dau


func _physics_process(delta: float) -> void:
	t += delta
	if cho_no:
		_no()
		return
	if tan >= 0.0:
		tan += delta
		var k := 16 + int(tan * 26.0)
		if k >= L.so:
			queue_free()
			return
		hinh.frame = k
		den.light_energy = 1.8 * maxf(0.0, 1.0 - tan / 0.35)
		return
	di += TOC * delta
	var xa: float = L.xa[mat]
	position = dau + huong * minf(di, minf(xa, dung))
	if L.has("ha"):
		position.y -= float(L.ha[mat]) * NY * co * minf(di, xa) / xa
	if loai in ["nho", "lon"] and t < 0.06:
		hinh.frame = 18 if t < 0.03 else 16      # vừa rời dây: luồng sóng còn mờ
	else:
		hinh.frame = int(t * 24.0) % 16
	den.light_energy = 1.8 * minf(t / 0.1, 1.0)
	if dung == INF and _trung():
		dung = maxf(di, 1.6)
	if di >= minf(xa, dung):
		_tan()


func _tan() -> void:
	tan = 0.0
	hinh.frame = 16


## Trả về true khi sóng phải dừng lại (J, JJ chạm con đầu tiên).
func _trung() -> bool:
	var toi: float = di + (L.toi[mat] if L.has("toi") else L.dau.trai.x * NX * co if mat == "trai" else TOI[mat])
	var xuyen: bool = L.get("xuyen", false)
	var ds := []
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		var v := q.position - goc
		v.y = 0.0
		var doc := v.dot(huong)
		if da.has(q) or not q.con_song() or doc < -0.3 or doc > toi or (v - huong * doc).length() > L.rong:
			continue
		ds.append([doc, q])
	ds.sort_custom(func(a, b): return a[0] < b[0])
	for m in ds:
		var q: Node3D = m[1]
		da[q] = true
		if q.trung_don(sat * randf_range(0.9, 1.15), huong * (15.0 if la_phan else float(L.day)), xuyen):
			if da.size() <= 3:
				nguoi.them_kiem_khi(nguoi.kiem_khi_chem * (2.0 if xuyen else 1.0))
			if hat:
				q.hat_tung(8.5)
			tran.rung(0.2 if xuyen else 0.08)
		tran.no(q.position + Vector3(0, 0.8, 0.1), 0.7 if xuyen else 0.5, MAU)
		if not xuyen:
			return true
	return false
