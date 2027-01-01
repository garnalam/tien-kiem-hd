extends Node3D
## Cây gậy sống của phái Gậy (Kha Trì, Đỗ Linh Chi, chung một lối): đánh trúng thì nhựa dâng, gậy lớn dần:
##   bậc 0 gậy trơn, bậc 1 đâm chồi ra cành lá, bậc 2 thành cả thân cây. Bậc 3 (cổ thụ) chỉ hiện trong chiêu.
## Gậy càng lớn thì đòn J, K và chiêu càng rộng, càng nặng. Ngừng đánh trúng vài giây thì gậy nhỏ lại dần.
## Con của nhân vật (nhan_vat.gd: biến gay). Hình cây mọc đúng chỗ cây gậy trong từng khung người, đo sẵn ở gay_cho_<bộ>.gd (tools/do_gay.gd).

const DUNG_HINH := preload("res://chien_dau/dung_hinh.gd")
const PG := preload("res://chien_dau/phep_gio.gd")
const CHO := {"moc_gay": preload("res://chien_dau/gay_cho_moc_gay.gd").CHO, "moc_gay_nam": preload("res://chien_dau/gay_cho_moc_gay_nam.gd").CHO}
const SAU := {"moc_gay": preload("res://chien_dau/gay_cho_moc_gay.gd").SAU, "moc_gay_nam": preload("res://chien_dau/gay_cho_moc_gay_nam.gd").SAU}
const LUC := Color(0.5, 1.0, 0.4)
const MOC := [0.0, 35.0, 75.0]       # nhựa tới bấy nhiêu thì lên bậc
const NHUA_DON := [10.0, 10.0, 16.0, 12.0]      # mỗi đòn trúng J, JJ, JJJ, hất tung
const GIU := 5.0                     # ngừng đánh trúng bấy nhiêu giây thì gậy bắt đầu nhỏ lại
const TUT := 13.0                    # mỗi giây tụt bấy nhiêu
const TAM := [1.0, 1.32, 1.72]       # tầm đòn thường: 2,8 m, 3,7 m, 4,8 m (dài đúng bằng cây gậy)
const SUC := [1.0, 1.1, 1.25]        # sức đòn thường và chiêu
const DUNG_CACH := [1.5, 2.4, 3.4]   # gậy dài thì đứng từ xa mà quất, không phải lao sát tới
const PX := 0.0416667
const MAY := Vector3(0, 0.545, 0.838)      # hướng về máy quay
## Hình từng bậc (tools/ve_gay_lon.gd vẽ, cùng cỡ điểm ảnh với người). goc = điểm ảnh đặt trùng vào đuôi cây gậy trong tay; tay = tay nắm cách goc bao nhiêu điểm ảnh.
const HINH := {
	"moc_gay_nam": [{}, {"ten": "gs_nam1", "goc": Vector2(3, 32)}, {"ten": "gs_nam2", "goc": Vector2(11, 49)}, {"ten": "gs_nam3", "goc": Vector2(16, 66)}, {"ten": "gs_nam_dau", "goc": Vector2(4, 32)}],
	"moc_gay": [{}, {"ten": "gs_nu1", "goc": Vector2(3, 28)}, {"ten": "gs_nu2", "goc": Vector2(9, 41)}, {"ten": "gs_nu3", "goc": Vector2(14, 53)}, {"ten": "gs_nu_dau", "goc": Vector2(4, 28)}],
}
const DAI := {"moc_gay_nam": [70.0, 100.0, 150.0, 196.0], "moc_gay": [76.0, 101.0, 158.0, 206.0]}      # từ goc tới đầu gậy (điểm ảnh); số đầu: gậy vẽ sẵn trong tay
const VG := preload("res://chien_dau/vet_gay.gd")
var nguoi: CharacterBody3D
var bo := ""
var nhua := 0.0
var bac_cu := 0
var lau := 0.0               # đã bao lâu chưa đánh trúng
var ep := 0.0                # chiêu Ra Lá: gậy lớn hết cỡ thêm bấy nhiêu giây
var t := 0.0
var hien := 0                # đang hiện hình bậc mấy
var moc := 0.0               # hình vừa đổi bậc, đang mọc: 0 -> 1
var cay: Sprite3D            # cây gậy lớn, che trọn cây gậy vẽ trong tay
var tay: Sprite3D            # vẽ lại riêng bàn tay cho nằm ngoài cây gậy
var vet: MeshInstance3D      # vệt vung theo đầu gậy (vet_gay.gd)
var cuoi := Transform3D.IDENTITY
var an_het := -1.0           # Vươn Cành: cây gậy đã hóa thành cành đang vươn, tới lúc này mới hiện lại trong tay
var vet_nghi := -1.0         # chiêu có nét mực riêng: tới lúc này mới vẽ lại vệt theo gậy
var giau_het := -1.0         # cả cây lớn đang quét quanh người (chiêu 5): tới lúc này tay mới lại thấy gậy
var ve: Node3D               # nét mực, cành sống, dây leo của chiêu (ve_gay.gd)
var ep_bac := 0              # chiêu bắt hiện bậc này...
var ep_het := -1.0           # ...tới lúc này
var khung_i := -1            # khung hình người đang hiện
var bang_ := ""
var mat_dau := 0.0           # gậy khuất sau lưng bao lâu rồi
var lat := false


static func cua(n: Node) -> Node3D:
	return n.gay if n and is_instance_valid(n.gay) else null


func _ready() -> void:
	bo = nguoi.bo_hinh
	top_level = true
	global_transform = Transform3D.IDENTITY
	physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	ve = load("res://chien_dau/ve_gay.gd").new()
	ve.nguoi = nguoi
	ve.bo = bo
	add_child(ve)


# ---------------------------------------------------------------- lớn lên, nhỏ lại

func bac() -> int:
	return 2 if ep > 0.0 or nhua >= MOC[2] else 1 if nhua >= MOC[1] else 0


func tam() -> float:
	return TAM[bac()]


## Đứng cách con quái bấy nhiêu là vung được, khỏi lao tới nữa.
func dung_cach() -> float:
	return DUNG_CACH[bac()]


## Chiêu cho gậy phình tới bậc này trong bấy nhiêu giây (3: cổ thụ).
func phinh(b: int, giay: float) -> void:
	ep_bac = b
	ep_het = t + giay


## Chiêu tự vẽ nét mực thì tạm thôi vẽ vệt theo gậy, khỏi chồng hai vệt.
func nghi_vet(giay: float) -> void:
	vet_nghi = maxf(vet_nghi, t + giay)


## Cây gậy lớn rời khỏi tay (đang vươn, đang quét). ca: cây gậy vẽ sẵn trong hình người cũng giấu luôn.
func an(giay: float, ca := false) -> void:
	an_het = t + giay
	if ca:
		giau_het = an_het


func suc() -> float:
	return SUC[bac()]


func them(luong: float) -> void:
	lau = 0.0
	nhua = minf(nhua + luong, 100.0)


## Chiêu Ra Lá: lớn hết cỡ ngay.
func no_het(giay: float) -> void:
	ep = giay
	nhua = 100.0
	lau = 0.0
	bac_cu = 2      # chữ "Ra Lá" đã báo rồi, đừng báo chồng thêm "Gậy thành cây"


func _physics_process(delta: float) -> void:
	lau += delta
	ep = maxf(ep - delta, 0.0)
	if lau > GIU and ep <= 0.0:
		nhua = maxf(nhua - TUT * delta, 0.0)
	var b := bac()
	if b > bac_cu and nguoi.tran:
		nguoi.tran.hien_so(nguoi.position + Vector3(0, 0.9, 0), "Gậy đâm chồi" if b == 1 else "Gậy thành cây", LUC.lightened(0.3), 1.0)
		for i in 10:
			PG.la(nguoi.tran, _dau_gay(), Vector3(randf_range(-1, 1), randf_range(0.0, 1.0), randf_range(-0.5, 0.5)) * 1.8, randf_range(0.5, 0.8), 1.1)
	bac_cu = b


# ---------------------------------------------------------------- đòn thường (nhan_vat.gd gọi)

## Vừa vung tới khung chạm, trúng hay không cũng gọi.
func vung(n: Vector3, don: int) -> void:
	var b := bac()
	if b == 0:
		return
	if is_instance_valid(nguoi.buff_j) and nguoi.buff_j.has_method("quat_canh"):      # đang Ra Lá: cành quất có nét mực và lá riêng
		nguoi.buff_j.quat_canh(n, don)
		nguoi.tran.no_an = true      # cành quất đã có nét cứa mực: nhát J này khỏi chớp xanh chung
		nguoi.tran.set_deferred("no_an", false)
		return
	var p: Vector3 = nguoi.position
	for i in 2 + b * 2:
		PG.la(nguoi.tran, p + n * (1.8 + 0.8 * b) + Vector3(randf_range(-0.5, 0.5), randf_range(0.4, 1.2), 0.1), n * randf_range(0.6, 1.8) + Vector3(0, randf_range(0.2, 0.8), 0), 0.5)
	if b == 2 and don == 2:
		nguoi.tran._re_cay(p + n * 3.2, n.x > 0.0)


## Đòn J, K trúng con này.
func trung_don(q: Node3D, don: int) -> void:
	if lau > 0.05:      # một nhát trúng nhiều con cũng chỉ tính một lần
		them(NHUA_DON[don])
	if not q.con_song():
		return
	match bac():
		1: q.lam_cham(1.0, LUC)
		2:
			if don == 2 and q.has_method("troi_chan"):      # nhát thứ ba bằng cả thân cây: rễ quấn chân
				q.troi_chan(0.9)
				ve.troi(q, 0.9)
			else:
				q.lam_cham(1.2, LUC)


# ---------------------------------------------------------------- hình cây trong tay

static func _dat_hinh(s: Sprite3D, h: Dictionary) -> void:
	s.texture = load("res://chien_dau/%s.png" % h.ten)
	s.material_override.set_shader_parameter("anh", s.texture)
	s.offset = Vector2(s.texture.get_width() * 0.5 - h.goc.x, h.goc.y - s.texture.get_height() * 0.5)


static func hinh_cay(h: Dictionary) -> Sprite3D:
	var s := DUNG_HINH.tao(h.ten, 1, 1, false)
	s.material_override.set_shader_parameter("phat", 0.6)
	s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	_dat_hinh(s, h)
	return s


func _ten_tam() -> String:
	var ten: String = nguoi.ten_dang
	if ten.ends_with("_cheo"):
		return "cheo"
	if ten.contains("_kn"):
		return ten.right(3)
	return "combo"


## Cây gậy của khung người đang hiện: [đuôi, đầu] tính từ chân người (mét, trên mặt phẳng hình). Rỗng: không thấy gậy.
func _cho_gay() -> Array:
	var sp: Node3D = nguoi.hinh_danh if nguoi.hinh_danh.visible else nguoi.hinh
	if not sp.visible:
		return []
	var i := -1
	var bang: Array
	if sp == nguoi.hinh_danh:
		bang = CHO[bo][_ten_tam()]
		i = nguoi.hinh_danh.frame
	else:
		bang = CHO[bo]["di"]
		var kh: Texture2D = nguoi.hinh.sprite_frames.get_frame_texture(nguoi.hinh.animation, nguoi.hinh.frame)
		if not kh is AtlasTexture or not nguoi.co_cheo:
			return []
		var r: Rect2 = kh.region
		i = int(r.position.y / r.size.y) * int(kh.atlas.get_width() / r.size.x) + int(r.position.x / r.size.x)
	if i * 4 + 3 >= bang.size():
		return []
	khung_i = i
	bang_ = "di" if sp != nguoi.hinh_danh else _ten_tam()
	var dau := Vector2(bang[i * 4], bang[i * 4 + 1])
	var duoi := Vector2(bang[i * 4 + 2], bang[i * 4 + 3])
	if dau == duoi:
		return []
	if sp.flip_h:
		dau.x = -dau.x
		duoi.x = -duoi.x
	var ty := Vector2(sp.scale.x, -sp.scale.y) * PX
	var dat := Vector2(sp.position.x, sp.position.y)
	return [duoi * ty + dat, dau * ty + dat]


func _dau_gay() -> Vector3:
	var g := _cho_gay()
	return nguoi.position + (Vector3(g[1].x, g[1].y, 0.15) if not g.is_empty() else Vector3(0, 1.2, 0.15))


func _tao_cay() -> void:
	cay = hinh_cay(HINH[bo][1])
	cay.visible = false
	add_child(cay)
	vet = VG.new()
	add_child(vet)
	tay = DUNG_HINH.tao(HINH[bo][1].ten, 1, 1, false)
	tay.visible = false
	nguoi.add_child(tay)


func _exit_tree() -> void:
	if is_instance_valid(nguoi) and is_instance_valid(nguoi.hinh_danh):
		_giau_gay_cu(false)
	if is_instance_valid(tay):
		tay.queue_free()


func _doi_hinh(b: int) -> void:
	if b == hien:
		return
	if b > hien:
		moc = 0.0
	hien = b
	if b > 0:
		_dat_hinh(cay, HINH[bo][b])


func _process(delta: float) -> void:
	t += delta
	if nguoi == null or not nguoi.is_inside_tree():
		return
	if cay == null:
		_tao_cay()
	var danh: bool = nguoi.hinh_danh.visible
	var b := bac()
	if t < ep_het and danh:
		b = maxi(b, ep_bac)
	elif not danh:
		b = mini(b, 1)      # đeo lưng đi lại thì thu bớt, vung lên mới vươn dài
	if nguoi.mau <= 0.0 or t < an_het:
		b = 0
	var cho := [] if b == 0 else _cho_gay()
	mat_dau = mat_dau + delta if cho.is_empty() else 0.0
	if b == 0 or cho.is_empty() and (mat_dau > 0.09 or not cay.visible):
		cay.visible = false
		var giau: bool = t < giau_het and danh and nguoi.mau > 0.0 and not _cho_gay().is_empty()
		_giau_gay_cu(giau)
		_ve_tay(giau)
		if b == 0:
			hien = 0
		return
	_doi_hinh(b)
	moc = minf(moc + delta * 5.0, 1.0)
	if not cho.is_empty():
		cuoi = _phang(cho, b, danh)
	cay.transform = cuoi
	cay.visible = true
	DUNG_HINH.nen(cay, nguoi.position.y)
	_giau_gay_cu(danh and not cho.is_empty())
	_ve_tay(danh and not cho.is_empty() and SAU[bo][bang_][khung_i] == 0)
	if danh and t > vet_nghi:
		var goc_: Vector3 = cuoi.origin
		vet.them(goc_ + cuoi.basis.x * 26.0 * PX, goc_ + cuoi.basis.x * DAI[bo][b] * PX)
		DUNG_HINH.nen(vet, nguoi.position.y)


## Đoạn gậy vẽ sẵn trong khung đang hiện: đuôi x, y, đầu x, y (điểm ảnh của cả tấm).
func _doan_gay() -> Vector4:
	var d: Sprite3D = nguoi.hinh_danh
	var o := Vector2(d.texture.get_width() / float(d.hframes), d.texture.get_height() / float(d.vframes))
	var g := (Vector2(d.frame % d.hframes, d.frame / d.hframes) + Vector2(0.5, 0.5)) * o
	var c: Array = CHO[bo][bang_]
	var k := khung_i * 4
	return Vector4(g.x + c[k + 2], g.y + c[k + 3], g.x + c[k], g.y + c[k + 1])


## Gậy lớn hiện ra thì cây gậy vẽ sẵn trong hình người phải mất đi, khỏi thấy hai cây.
func _giau_gay_cu(co: bool) -> void:
	nguoi.hinh_danh.material_override.set_shader_parameter("bo_gay", _doan_gay() if co else Vector4.ZERO)


## Bàn tay vẽ lại nằm ngoài cây gậy, cho ra đúng là đang nắm.
func _ve_tay(co: bool) -> void:
	tay.visible = co
	if not co:
		return
	var d: Sprite3D = nguoi.hinh_danh
	tay.texture = d.texture
	tay.hframes = d.hframes
	tay.vframes = d.vframes
	tay.frame = d.frame
	tay.flip_h = d.flip_h
	tay.offset = d.offset
	tay.scale = d.scale
	tay.position = d.position + Vector3(0, 0, 0.1)
	var goc_vl: ShaderMaterial = d.material_override
	for ten in ["anh", "khoi", "lat", "trang", "nhuom"]:
		var x: Variant = goc_vl.get_shader_parameter(ten)
		if x != null:
			tay.material_override.set_shader_parameter(ten, x)
	tay.material_override.set_shader_parameter("chi_tay", _doan_gay())
	DUNG_HINH.nen(tay, nguoi.position.y)


## Cây nằm trên mặt phẳng hình của người, trùng lên cây gậy trong khung: đuôi trùng đuôi, gậy trong khung ngắn lại (chĩa về máy quay) thì cây cũng ngắn theo.
func _phang(cho: Array, b: int, danh: bool) -> Transform3D:
	var g: Vector3 = nguoi.get_global_transform_interpolated().origin
	var v: Vector2 = cho[1] - cho[0]
	var u := v.normalized()
	if absf(u.x) > 0.12:
		lat = u.x < 0.0
	var n := Vector2(-u.y, u.x) * (-1.0 if lat else 1.0)
	var ty := clampf((v / Vector2(0.88, 1.05)).length() / (DAI[bo][0] * PX), 0.42, 1.12)
	var goc_: Vector2 = cho[0]
	var sau: bool = SAU[bo][bang_][khung_i] == 1 or nguoi.huong == "len" and danh and ty < 0.85 and absf(u.x) > 0.5
	if sau and ty < 0.95:      # thân người che mất khúc đuôi nên đo ra ngắn: lùi đuôi lại cho đủ dài, khỏi thò đuôi gậy cũ
		goc_ -= u * Vector2(0.88, 1.05) * (0.95 - ty) * DAI[bo][0] * PX
		ty = 0.95
	var no_ra := lerpf(0.68, 1.0, 1.0 - pow(1.0 - moc, 3.0)) + 0.06 * sin(moc * PI)
	return Transform3D(Basis(Vector3(u.x * 0.88, u.y * 1.05, 0) * ty * no_ra, Vector3(n.x * 0.88, n.y * 1.05, 0) * lerpf(0.8, 1.0, moc), Vector3.BACK),
			g + Vector3(goc_.x, goc_.y, -0.05 if sau else 0.06))


## Cây nằm thật trong không gian, gốc ở goc_, chỉ theo hướng truc: mặt hình xoay về máy quay.
static func khong_gian(truc: Vector3, goc_: Vector3, co: float) -> Transform3D:
	var x := truc.normalized()
	var z := MAY - x * MAY.dot(x)
	z = z.normalized() if z.length() > 0.05 else Vector3.BACK
	var y := z.cross(x)
	if y.y < 0.0:
		y = -y
	return Transform3D(Basis(x * co * 0.95, y * co * 0.95, z), goc_)
