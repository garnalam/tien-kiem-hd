extends SceneTree
## Quay 5 chiêu thật trong game (người + mọi hiệu ứng) làm hình cho khung xem chiêu của cây kỹ năng.
## Godot --path . --rendering-driver vulkan --fixed-fps 60 -s tools/quay_xem_chieu.gd -- <bo_hinh> [so ...]
## Ra ui/cay_ky_nang/xem/<bo_hinh>_<so>.png (dải khung, 30 hình/giây) + <bo_hinh>.json (cỡ khung, tỉ lệ, chỗ chân lúc đầu);
## chạy xong tools/dua_xem_chieu.py để gộp số đo vào ui/cay_ky_nang/du_lieu_xem.gd.
## Chỉ quay chiêu phím 1-5 (đánh thường J và chiêu K không đưa vào). Nhân vật chưa có chiêu 1-5 (chưa có trong
## chien_dau/ky_nang.gd) thì bỏ qua: khung xem của nó để trống, có chiêu rồi chạy công cụ này cho nó là xong.
## Máy quay riêng nhìn chéo 33 độ như máy quay game nhưng chiếu thẳng, chỉ thấy người và hiệu ứng, nền trong suốt.
## Mỗi chiêu quay hai lượt (khung chạy cố định 60 hình/giây nên hai lượt y hệt nhau): lượt đầu 1 điểm ảnh hình = 1 điểm ảnh
## để đo cả chiêu chiếm bao nhiêu chỗ, lượt sau lùi máy quay cho cả chiêu vừa khung xem rồi mới lưu, hình vẽ thẳng ở cỡ đó nên nét.

const RA := "res://ui/cay_ky_nang/xem/"
const KHUNG := Vector2(264, 124)      # khung xem 272x132 trừ lề
const W := 1024                       # chia hết cho 16 (xem _nho)
const H := 640
const LOP := 1 << 17                  # lớp riêng của máy quay (1 << 19 là mũi tên cổng map, không để lọt vào hình)
const DIEM := 0.0416667 * 0.88       # một điểm ảnh hình nhân vật dài bao nhiêu trong cảnh
const CANH := "res://canh/trung_chau/quang_truong/quang_truong.tscn"
const CHO_TRUOC := 40                 # số khung chờ người đứng yên (mỗi lượt nạp lại cảnh nên không dính hiệu ứng, áo, lá chắn của lượt trước)
const TOI_DA := 330                   # quay nhiều nhất 5,5 giây
# Vùng được tính (điểm ảnh lượt đầu, so với chân lúc đầu): tên, đạn bay xa quá thì ra khỏi khung, khỏi thu nhỏ cả chiêu.
const TRAI := 300
const PHAI := 460
const TREN := 215
const DUOI := 105

var bo := ""
var ds_so: Array[int] = [0, 1, 2, 3, 4]
var nv: CharacterBody3D
var tran: Node3D
var sv: SubViewport
var cam: Camera3D
var p0 := Vector3.ZERO
var chan := Vector2.ZERO
var t := 0
var buoc := "nap"
var i_so := 0
var luot := 0
var goi_canh: PackedScene
var hinh: Array[Image] = []
var luong: Array[float] = []          # mỗi khung có bao nhiêu hình (để cắt đoạn đứng không ở cuối)
var xong_don := 0                     # khung cuối cùng còn đang ra chiêu
var vung := Rect2i()
var ti := 1.0
var yen := 0
var goc_tran := {}
var meta := {}


func _initialize() -> void:
	var a := OS.get_cmdline_user_args()
	bo = a[0]
	if not preload("res://chien_dau/ky_nang.gd").BO.has(bo):
		print("%s chua co chieu 1-5, bo qua" % bo)
		quit()
		return
	if a.size() > 1:
		ds_so.clear()
		for x in a.slice(1):
			ds_so.append(int(x))
	root.get_node("ChuyenCanh").bo_hinh = bo
	DisplayServer.window_set_vsync_mode(DisplayServer.VSYNC_DISABLED)   # --fixed-fps giữ nhịp cảnh, máy chạy nhanh được bao nhiêu quay bấy nhiêu
	goi_canh = load(CANH)
	change_scene_to_packed(goi_canh)


func _process(_d: float) -> bool:
	t += 1
	match buoc:
		"nap":
			var c := current_scene
			if c == null or c.get_node_or_null("NhanVat") == null or c.get_node("NhanVat").tran == null or t < 20:
				return false
			nv = c.get_node("NhanVat")
			tran = nv.tran
			p0 = nv.position
			nv.gioi_han_min = Vector2(-500, -500)
			nv.gioi_han_max = Vector2(500, 500)
			nv.collision_mask = 0
			if c.has_node("Cong"):
				c.get_node("Cong").queue_free()      # chiêu lướt xa không vô ý đi qua cổng
			_dung_may(c)
			chan = cam.unproject_position(p0)
			buoc = "cho"
			t = 0
			_dat_lai()
		"cho":
			_dat_lai()
			sv.render_target_update_mode = SubViewport.UPDATE_ALWAYS if t >= CHO_TRUOC - 10 else SubViewport.UPDATE_DISABLED
			if t >= CHO_TRUOC:
				cam.size = H * DIEM / (1.0 if luot == 0 else ti)
				goc_tran = {}
				for n in tran.get_children():
					goc_tran[n] = true
				_ra_don(ds_so[i_so])
				hinh.clear()
				luong.clear()
				xong_don = 0
				if luot == 0:
					vung = Rect2i()
				yen = 0
				buoc = "quay"
				t = 0
		"quay":
			_gan_lop()
			if t % 2 == 0:
				var im := sv.get_texture().get_image()
				im.convert(Image.FORMAT_RGBA8)
				if luot == 0:
					_do(im)
				else:
					hinh.append(im)
					luong.append(_nho(im).tong)
					if nv.trang_thai != nv.THUONG:
						xong_don = hinh.size()
			yen = yen + 1 if nv.trang_thai == nv.THUONG else 0
			var con_hieu_ung := false
			for n in tran.get_children():
				if not goc_tran.has(n) and n is Node3D and (n as Node3D).visible:
					con_hieu_ung = true
			if t > 40 and ((yen >= 24 and not con_hieu_ung) or yen >= 90) or t >= TOI_DA:
				if luot == 0:
					ti = minf(1.0, minf(KHUNG.x / vung.size.x, KHUNG.y / vung.size.y))
					luot = 1
					_nap_lai()
					return false
				_luu(ds_so[i_so])
				luot = 0
				i_so += 1
				if i_so >= ds_so.size():
					_ghi_so_do()
					return true
				_nap_lai()
				return false
	_gan_lop()
	return false


## Máy quay phụ: cùng góc chúi 33 độ của máy quay game, chiếu thẳng, chỉ thấy lớp LOP, nền trong suốt.
func _dung_may(c: Node) -> void:
	if sv == null:
		_tao_may()
	for n in c.get_children():
		if n is WorldEnvironment:
			var e: Environment = (n as WorldEnvironment).environment.duplicate()
			e.background_mode = Environment.BG_CLEAR_COLOR
			e.fog_enabled = false
			e.volumetric_fog_enabled = false
			cam.environment = e
	# Máy quay chỉ nhận đèn cùng lớp với nó: cho mặt trời và đèn cảnh vào lớp này để người sáng y như trong game.
	for l in c.find_children("*", "Light3D", true, false):
		(l as Light3D).layers |= LOP


## Nạp lại cảnh cho lượt quay sau: áo, hào quang, lá chắn, thú gọi ra ở lượt trước mất hết.
func _nap_lai() -> void:
	nv = null
	tran = null
	buoc = "nap"
	t = 0
	sv.render_target_update_mode = SubViewport.UPDATE_DISABLED
	change_scene_to_packed(goi_canh)


func _tao_may() -> void:
	sv = SubViewport.new()
	sv.size = Vector2i(W, H)
	sv.transparent_bg = true
	sv.render_target_update_mode = SubViewport.UPDATE_ALWAYS
	sv.msaa_3d = Viewport.MSAA_DISABLED
	root.add_child(sv)
	root.disable_3d = true               # cửa sổ chính khỏi vẽ cả bản đồ, chỉ máy quay phụ vẽ: quay nhanh hơn nhiều
	cam = Camera3D.new()
	cam.projection = Camera3D.PROJECTION_ORTHOGONAL
	cam.size = H * DIEM
	cam.cull_mask = LOP
	cam.near = 0.05
	cam.far = 300.0
	cam.rotation_degrees = Vector3(-33, 0, 0)
	var td := p0 + Vector3(4.0, 1.8, 0)       # người quay phải: chừa nhiều chỗ phía trước và phía trên
	cam.position = td + cam.basis.z * 60.0
	cam.attributes = CameraAttributesPractical.new()     # không lấy độ nhoè xa của cảnh (máy quay này đứng xa)
	sv.add_child(cam)
	cam.current = true


func _gan_lop() -> void:
	if nv == null or not is_instance_valid(nv):
		return
	for goc: Node in [nv, tran]:
		for n in goc.find_children("*", "VisualInstance3D", true, false):
			(n as VisualInstance3D).layers |= LOP


func _dat_lai() -> void:
	for q in get_nodes_in_group("quai"):
		q.queue_free()
	nv.position = p0
	nv.van = Vector3.ZERO
	nv.day = Vector3.ZERO
	nv.huong = "trai"
	nv.hinh.flip_h = true
	nv.mau = nv.mau_toi_da
	nv.noi_luc = 100.0
	nv.noi_luc = 100.0
	nv.hoi_chieu = 0.0
	nv.hoi_luot = 0.0
	nv.cho_bam = ""
	for k in nv.hoi_kn:
		nv.hoi_kn[k] = [0.0, 0.0, 0.0, 0.0, 0.0]


## Bấm chiêu phím so + 1.
func _ra_don(so: int) -> void:
	_dat_lai()
	nv.trang_thai = nv.THUONG
	nv.la_tha = 0
	nv.la_phan = false
	nv.don = 0
	nv.gio_noi = 0.0
	nv.cho_bam = "kn%d" % so
	nv.gio_bam = 0.35


## Thu hình còn 1/16 rồi xem ô nào có hình đáng kể: hạt tia lửa lẻ bay xa không được tính, khỏi thu nhỏ cả chiêu vì nó.
func _nho(im: Image) -> Dictionary:
	var a := im.duplicate() as Image
	for i in 4:
		a.shrink_x2()
	var tong := 0.0
	var r := Rect2i()
	for y in a.get_height():
		for x in a.get_width():
			var v := a.get_pixel(x, y).a
			tong += v
			if v > 0.06:
				var o := Rect2i(x * 16, y * 16, 16, 16)
				r = o if r.size == Vector2i.ZERO else r.merge(o)
	return {"tong": tong, "vung": r}


## Lượt đầu: gộp vùng có hình của từng khung (chỉ trong vùng được tính quanh chỗ đứng).
func _do(im: Image) -> void:
	var gioi := Rect2i(int(chan.x) - TRAI, int(chan.y) - TREN, TRAI + PHAI, TREN + DUOI)
	var r: Rect2i = _nho(im).vung
	r = r.intersection(gioi)
	if r.size == Vector2i.ZERO:
		return
	vung = r if vung.size == Vector2i.ZERO else vung.merge(r)


## Cắt đoạn đứng không ở cuối: giữ tới khi hiệu ứng tan, thêm nửa giây (chiêu để lại hào quang quanh người thì thêm một giây).
func _cat_duoi() -> void:
	hinh.remove_at(0)            # khung đầu người còn lệch cao một nhịp lúc đổi sang hình ra chiêu
	luong.remove_at(0)
	var cuoi: float = luong[-1]
	var het := xong_don - 1
	for i in luong.size():
		if luong[i] > cuoi * 1.25:
			het = maxi(het, i + 1)
	het += 30 if cuoi > luong[0] * 1.5 else 14
	if het < hinh.size():
		hinh.resize(het)


func _luu(so: int) -> void:
	_cat_duoi()
	var tam_m := Vector2(W, H) / 2.0
	var a := tam_m + (Vector2(vung.position) - tam_m) * ti
	var b := tam_m + (Vector2(vung.end) - tam_m) * ti
	var u := Rect2i(Vector2i(floori(a.x) - 2, floori(a.y) - 2), Vector2i.ZERO)
	u.end = Vector2i(ceili(b.x) + 2, ceili(b.y) + 2)
	u = u.intersection(Rect2i(0, 0, W, H))
	var c2 := tam_m + (chan - tam_m) * ti
	var n := hinh.size()
	var cot := mini(n, maxi(1, 4096 / u.size.x))
	var hang := ceili(float(n) / cot)
	var tam := Image.create_empty(cot * u.size.x, hang * u.size.y, false, Image.FORMAT_RGBA8)
	for i in n:
		tam.blit_rect(hinh[i], u, Vector2i((i % cot) * u.size.x, (i / cot) * u.size.y))
	DirAccess.make_dir_recursive_absolute(ProjectSettings.globalize_path(RA))
	tam.save_png(RA + "%s_%d.png" % [bo, so])
	meta[str(so)] = {"n": n, "cot": cot, "w": u.size.x, "h": u.size.y, "ti": snappedf(ti, 0.001),
		"x": roundi(c2.x) - u.position.x, "y": roundi(c2.y) - u.position.y}
	print("%s chieu %d: %d khung, %dx%d, ti %.2f, vung goc %s" % [bo, so, n, u.size.x, u.size.y, ti, str(vung)])


func _ghi_so_do() -> void:
	var f := FileAccess.open(RA + bo + ".json", FileAccess.READ)
	var cu: Dictionary = JSON.parse_string(f.get_as_text()) if f else {}
	f = null
	cu.merge(meta, true)
	f = FileAccess.open(RA + bo + ".json", FileAccess.WRITE)
	f.store_string(JSON.stringify(cu, "\t"))
