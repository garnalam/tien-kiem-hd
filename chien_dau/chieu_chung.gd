extends Node3D
## Phần chung của mọi bộ chiêu phím 1-5: một nút = một lần ra chiêu.
## Nút này giữ đồng hồ của chiêu: nhân vật đọc khung, van (vận tốc), roi (được cắt sang đòn khác chưa), xong.
## Nhân vật rời chiêu rồi thì hiệu ứng vẫn chạy nốt. Trừ khi gục trước lúc đòn chạm: huỷ luôn.

const DUNG_HINH := preload("res://chien_dau/dung_hinh.gd")
const NX := 0.0366667       # một điểm ảnh theo chiều ngang, chiều đứng (m)
const NY := 0.04375
const SAU := 0.65           # 1 m chiều sâu trên màn hình = 0,65 m chiều đứng (máy quay nghiêng 33 độ)
const VANG := Color(1.0, 0.8, 0.38)

# bộ chiêu (chieu_<nhân vật>.gd) điền trong _init
var bang: Array             # khung người, do tools/ghep_chieu.py tạo
var tam_hu: Dictionary      # tấm hiệu ứng -> (cột, hàng)
var cham: Array             # khung đòn chạm từng chiêu, theo hướng
var nghi: Array             # sau khi chạm bao lâu thì được cắt sang đòn khác / đi tiếp
var dai_tong: Array         # sau khi chạm hiệu ứng còn chạy tối đa bao lâu

var gan_sat: Array = []     # từng chiêu: đòn rơi đẹp nhất cách người bao xa (m); quái đứng gần hơn thì tính trúng như đứng ở đó. Bỏ trống = tính đúng chỗ
var mau_sang := VANG       # màu ánh sáng và bóng lướt của bộ chiêu

var tran: Node3D
var nguoi: CharacterBody3D
var so := 0                 # 0..4
var mat := "trai"
var huong := Vector3.LEFT
var dich: Node3D
var sat := 120.0
var loai := ""             # loại sát thương: "vat_li", "phep", hoặc "chuan" (không bạo kích, không bị quái giảm)

var khung := 0
var van := Vector3.ZERO
var roi := false
var xong := false
var mien := false           # đang miễn thương
var cao := 0.0              # người đang ở trên không cao bao nhiêu (m)
var an := false             # người đã bay khỏi màn hình

var gio: Array
var moc: Array = []         # giờ bắt đầu từng khung
var tong := 0.0
var tc := 0.0               # giờ đòn chạm
var t := 0.0
var ben := 1.0              # +1 quay phải, -1 quay trái (chỉ hướng ngang)
var d := Vector2.RIGHT      # hướng đánh trên màn hình, tính theo điểm ảnh (x phải, y lên)
var lech := Vector2.ZERO
var goc := Vector3.ZERO     # chỗ đứng lúc ra chiêu
var goc2 := Vector3.ZERO    # chỗ đứng lúc chạm
var cho := Vector3.ZERO     # chiêu 5: chỗ kiếm cắm
var xa := 0.0               # quãng lướt chính
var hinh := {}              # tên lớp -> Sprite3D
var da := {}                # các việc / quái đã xử lý
var t_bong := 0.0


func _ready() -> void:
	var k: Dictionary = bang[so]
	gio = k.gio[mat]
	lech = k.lech[mat]
	for g: float in gio:
		moc.append(tong)
		tong += g
	tc = moc[cham[so][mat]]
	ben = signf(huong.x) if mat == "trai" and absf(huong.x) > 0.001 else 1.0
	d = Vector2(huong.x / NX, -huong.z * SAU / NY).normalized()
	goc = nguoi.position      # y: mặt sàn đang đứng (đất, đài, bậc)
	child_entered_tree.connect(_bao_san)
	goc2 = goc
	var cach := -1.0
	if is_instance_valid(dich) and dich.con_song():
		cach = maxf(0.05, Vector2(dich.position.x - goc.x, dich.position.z - goc.z).length())      # chồng lên người vẫn là có địch
	_vao(cach)


var san_da_bao := INF      # mặt sàn đã báo cho các hình


## Mặt sàn của chiêu: chỗ ra chiêu hoặc chỗ người đang đứng, lấy chỗ cao hơn. Phần hình chìm dưới đó vẫn vẽ đè lên sàn;
## chỗ khác cao hơn nữa (đánh từ dưới lên đài) thì shader tự dò từng điểm, xem san.gdshaderinc.
func _mat_san() -> float:
	return maxf(goc.y, nguoi.position.y)


func _bao_san(x: Node) -> void:
	DUNG_HINH.nen(x, _mat_san())


## Bộ chiêu tự tính quãng lướt, chỗ đánh; cach: cách địch đang nhắm bao xa (-1 = không có địch).
func _vao(_cach: float) -> void:
	pass


## Mỗi nhịp của chiêu.
func _chay(_delta: float) -> void:
	pass


## Có đòn đánh vào lúc đang miễn thương (chiêu 5 quạt nữ: cá nuốt lấy rồi trả lại).
func do_don(_ai: Node3D) -> void:
	pass


## Con quái đang nhắm còn sống không: còn thì vùng chính của chiêu phải rơi đúng vào nó.
func _co_dich() -> bool:
	return is_instance_valid(dich) and dich.con_song()


## Dời chiêu vào đúng con quái mà vùng đánh giữ nguyên dáng. x: chỗ này cách người bao xa trong thế đánh gốc; g: vùng chính gốc rơi ở đâu;
## m: con quái đứng cách bao xa; r: quanh vùng chính bấy nhiêu mét thì dời nguyên khối, gần người hơn nữa thì dời ít dần.
static func _dat_lai(x: float, g: float, m: float, r := 2.5) -> float:
	return x + (m - g) * clampf(x / maxf(g - r, 0.3), 0.0, 1.0)


## Tới lúc ra tay thì nhắm lại: con quái đã nhích đi thì xoay theo nó (vẫn trong phía đang quay). Trả về nó cách bao xa, -1: không còn địch.
func _nham_lai() -> float:
	if not _co_dich() or not is_instance_valid(nguoi):
		return -1.0
	var w := (dich.position - _cho_nguoi()) * Vector3(1, 0, 1)
	if w.length() > 0.4 and w.normalized().dot(huong) > 0.7 and (absf(w.x) >= absf(w.z) * 0.9 if mat == "trai" else absf(w.z) >= absf(w.x) * 0.9):
		huong = w.normalized()
		d = Vector2(huong.x / NX, -huong.z * SAU / NY).normalized()
	return maxf(0.05, w.length())


func _trong_chieu() -> bool:
	return is_instance_valid(nguoi) and nguoi.trang_thai == nguoi.KY_NANG and nguoi.chieu_nay == self


func _physics_process(delta: float) -> void:
	if not is_instance_valid(nguoi):
		queue_free()
		return
	var dang := _trong_chieu()
	if dang and nguoi.dung > 0.0:
		return        # dừng hình một nhịp khi chém trúng
	if not dang and t < tc:
		queue_free()
		return
	t += delta
	var y := _mat_san()
	if y != san_da_bao:      # bước lên đài, xuống đài giữa chiêu
		san_da_bao = y
		for x in get_children():
			DUNG_HINH.nen(x, y)
	while khung < gio.size() - 1 and t >= moc[khung + 1]:
		khung += 1
	xong = t >= tong
	roi = t >= tc + nghi[so]
	var cu := van
	_chay(delta)
	if not dang:
		van = cu
	if t > tc + dai_tong[so] and t >= tong - 0.4 and not dang:
		queue_free()
	elif t > maxf(tong, tc + dai_tong[so]) + 0.5:
		queue_free()


# ---------------------------------------------------------------- đồ nghề

## Bật lớp hình ten (tạo nếu chưa có) ở khung k, tâm hình đặt tại p. truc: hướng trục ngang của hình trên màn (điểm ảnh).
func _lop(ten: String, tam: String, k: int, p: Vector3, truc := Vector2.RIGHT, dai := 1.0, phat := 1.1, dich_x := 0.0) -> Sprite3D:
	var s: Sprite3D = hinh.get(ten)
	if s == null:
		s = DUNG_HINH.tao(tam, tam_hu[tam].x, tam_hu[tam].y, false)
		s.material_override.set_shader_parameter("phat", phat)
		if ten != "vet":       # vệt sét dính theo người thì nội suy cùng người cho khỏi rung
			s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
		s.top_level = true
		add_child(s)
		hinh[ten] = s
	s.visible = true
	s.frame = k
	s.offset.x = dich_x
	var doc := Vector2(-truc.y, truc.x) if truc.x > -0.0001 else Vector2(truc.y, -truc.x)      # quay trái thì soi gương, không lộn ngược
	s.global_transform = Transform3D(Basis(Vector3(truc.x * 0.88 * dai, truc.y * 1.05 * dai, 0), Vector3(doc.x * 0.88, doc.y * 1.05, 0), Vector3.BACK), p)
	if ten == "vet" and _mot_lan("hien_vet"):
		s.reset_physics_interpolation()
	return s


func _tat(ten: String) -> void:
	if hinh.has(ten):
		hinh[ten].visible = false


func _mo(s: Sprite3D, con: float) -> void:
	s.material_override.set_shader_parameter("tan", clampf(1.0 - con, 0.0, 1.0))


## Điểm ảnh (trước mặt / phải, xuống) tính từ chân người đứng ở g -> chỗ trong cảnh.
## theo: đánh chéo thì điểm cũng lệch theo hướng đánh thật (hoa, lưỡi khí, chỗ cắm).
func _diem(g: Vector3, p: Vector2, z: float, theo := false) -> Vector3:
	if theo and mat == "trai":
		p.y -= p.x * d.y / maxf(absf(d.x), 0.1)
	elif theo:
		p.x += absf(p.y) * d.x / maxf(absf(d.y), 0.1)
	return g + Vector3((p.x + lech.x) * ben * NX, -(p.y + lech.y) * NY, z)


## Chỉ hiện phần hình có toạ độ dọc theo hướng đánh >= tu (điểm ảnh, tính từ p); nguoc: <= tu.
func _cat(s: Sprite3D, p: Vector3, tu: float, nguoc := false) -> void:
	var n := Vector3(d.x / NX, d.y / NY, 0.0)
	var w := n.dot(p) + tu
	s.material_override.set_shader_parameter("cat", Vector4(-n.x, -n.y, 0, -w) if nguoc else Vector4(n.x, n.y, 0, w))


func _cho_nguoi() -> Vector3:
	return nguoi.position


func _mot_lan(viec: String) -> bool:
	if da.has(viec):
		return false
	da[viec] = true
	return true


func _di(quang_moi: float, quang_cu: float, delta: float) -> void:
	van = huong * (quang_moi - quang_cu) / delta


var bong_dam := false      # tàn ảnh rõ dáng người (phái Kiếm)
var bong_muc := false      # tàn ảnh đen viền cam (phái Đao)


func _bong_luot(delta: float, nhip := 0.045, giay := 0.3, sau := false) -> void:      # sau: bóng luôn nằm sau lưng người
	t_bong -= delta
	if t_bong <= 0.0 and _trong_chieu():
		t_bong = nhip
		nguoi._de_bong(giay, 0.1, mau_sang, 1.3 if sau or van.z < -3.0 else 1.0, bong_dam, bong_muc)


func _den(p: Vector3, sang: float, rong: float, giay: float) -> void:
	var l := OmniLight3D.new()
	l.light_color = mau_sang
	l.light_energy = sang
	l.omni_range = rong
	l.position = p
	tran.add_child(l)
	var tw := l.create_tween()
	tw.tween_property(l, "light_energy", 0.0, giay)
	tw.tween_callback(l.queue_free)


static var so_ghi = null      # máy thử (tools/_thu_tam_chieu.gd) ghi tâm từng đòn vào đây: [chiêu, giờ, tâm, bán kính, sức đòn]


func _ghi_tam(p: Vector3, rong: float, nhan: float) -> void:
	if so_ghi != null:
		so_ghi.append([so, t, p, rong, nhan])


## Gây sát thương một con. nang: đánh ngã, hat: hất tung.
func _trung(q: Node3D, nhan: float, luc: Vector3, nang := false, hat := 0.0) -> bool:
	if not q.trung_don(sat * nhan * randf_range(0.92, 1.08), luc, nang, loai):
		return false
	if hat > 0.0:
		q.hat_tung(hat)
	return true


## Chỗ tính trúng của con quái. Đòn rơi trước mặt vài mét mà quái áp sát người (ở phía trước, hay chồng lên người) thì đẩy chỗ tính ra tới tầm đòn.
func _ao(q: Node3D) -> Vector3:
	var tam_don: float = gan_sat[so] if so < gan_sat.size() else 0.0
	if tam_don <= 0.0 or not is_instance_valid(nguoi):
		return q.position
	var w := (q.position - goc) * Vector3(1, 0, 1)
	for g: Vector3 in [w, (q.position - nguoi.position) * Vector3(1, 0, 1)]:      # tính từ chỗ ra chiêu, hay từ chỗ người đang đứng
		if g.length() < 0.8 or (g.length() < tam_don and g.normalized().dot(huong) > 0.3):
			return q.position + huong * maxf(0.0, tam_don - w.dot(huong))
	return q.position


## Từ chỗ đòn rơi p tới con quái (trên mặt đất), lấy chỗ thật hay chỗ tính trúng, chỗ nào gần đòn hơn.
func _lech_don(q: Node3D, p: Vector3) -> Vector3:
	var a := (q.position - p) * Vector3(1, 0, 1)
	var b := (_ao(q) - p) * Vector3(1, 0, 1)
	return b if b.length() < a.length() else a


## Con quái có nằm trên đường thẳng trước mặt, từ tu_ tới den mét, rộng mỗi bên rong mét không.
func _tren_duong(q: Node3D, tu_: float, den: float, rong: float) -> bool:
	for p: Vector3 in [q.position, _ao(q)]:
		var w := (p - goc) * Vector3(1, 0, 1)
		var doc := w.dot(huong)
		if doc >= tu_ and doc <= den and (w - huong * doc).length() <= rong:
			return true
	return false


func _quai() -> Array:
	return get_tree().get_nodes_in_group("quai").filter(func(q: Node3D) -> bool: return q.con_song())


func _dung_hinh(giay: float) -> void:
	if _trong_chieu():
		nguoi.dung = giay
