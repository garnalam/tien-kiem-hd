extends SceneTree
## Quay video nhân vật chạy một vòng quanh map: tự dò chỗ đi được, chọn vài điểm trải đều (cổng, người đứng), tìm đường rồi chạy theo.
## Godot --path . --rendering-driver vulkan --disable-vsync --fixed-fps 30 --script tools/quay_map.gd -- <canh.tscn> <bo_hinh> "<vùng>" "<tên map>" <thư mục khung>
## Chụp từng khung 1920x1080 thành ảnh jpg (ghi ở luồng phụ); --write-movie của Godot chỉ ra được 1280x720 nên không dùng.
## Thư mục khung là "thu": chỉ in đường chạy; "chay": chạy hết đường mà không chụp, để dò chỗ kẹt (cả hai chạy được với --headless).
## Giấu HUD, để góc nhìn Xa. Quay hàng loạt: tools/quay_map.py.
const O := 0.5
const TOC := 9.0               # chạy nhanh hơn lúc chơi (6,5) để 30 giây đi hết map
const TOC_IT := 6.5
const DAI_NHAT := TOC * 31.0
const DAI_IT := TOC * 27.0

var bang: PackedStringArray
var khung := 0
var buoc := 0                 # 0 nạp, 1 chờ cảnh, 2 chạy, 3 dừng cuối
var nv: CharacterBody3D
var may: Camera3D
var goc: Vector2
var ngang := 0
var doc := 0
var dac := PackedByteArray()  # 1 = vướng
var xa_vat := PackedFloat32Array()
var toi := PackedByteArray()  # ô đi tới được từ chỗ xuất hiện
var sao := AStarGrid2D.new()
var duong := PackedVector2Array()
var nghi := {}                # chỉ số điểm trên đường -> giây dừng ngó
var o_dau := 0
var cho_nghi := 0.0
var luc := 0.0
var lan_ket := 0
var cu := Vector2.ZERO
var luc_cu := 0.0
var da_di := 0.0              # đi được bao xa từ lần xét kẹt trước
var man: ColorRect
var bien: Control
var so_anh := 0
var viec: Array[int] = []


func _initialize() -> void:
	bang = OS.get_cmdline_user_args()
	physics_frame.connect(_nhip)
	RenderingServer.frame_post_draw.connect(_chup)


func _chup() -> void:
	if buoc < 2 or bang[4] == "chay":
		return
	var anh := root.get_texture().get_image()
	var ten := "%s/%05d.jpg" % [bang[4], so_anh]
	so_anh += 1
	viec.append(WorkerThreadPool.add_task(func() -> void: anh.save_jpg(ten, 0.93)))
	while viec.size() > 10:                  # đừng để ảnh chờ ghi chiếm hết bộ nhớ
		WorkerThreadPool.wait_for_task_completion(viec.pop_front())


func _process(delta: float) -> bool:
	khung += 1
	if khung == 1:
		root.position = Vector2i(2600, 40)       # ngoài màn hình, khỏi che máy đang dùng
		root.size = Vector2i(1920, 1080)
		_phu()
	elif khung == 2:
		var nho := root.get_node_or_null("ChuyenCanh")
		if nho:
			nho.bo_hinh = bang[1]
			nho.goc_nhin = 2
			nho.visible = false
		change_scene_to_file(bang[0])
		buoc = 1
		khung = 2
	if buoc == 1 and khung == 14:
		if not _soan():
			print("LOI khong soan duoc duong")
			return true
		if bang[4] == "thu":
			return true
		buoc = 2
		luc = 0.0
	if buoc >= 2:
		luc += delta
		_giau()
		if buoc == 2:
			man.color.a = clampf(1.0 - (luc - 0.1) / 0.6, 0.0, 1.0)
			bien.modulate.a = clampf(minf((luc - 0.5) / 0.5, (4.6 - luc) / 0.6), 0.0, 1.0)
		else:
			man.color.a = clampf((luc - 0.9) / 0.6, 0.0, 1.0)
			if luc > 1.65:
				for v in viec:
					WorkerThreadPool.wait_for_task_completion(v)
				viec.clear()
				buoc = 1
				print("XONG ", current_scene.name, " giay ", snappedf(khung / 30.0, 0.1), " khung ", so_anh, " ket ", lan_ket)
				return true
	return false


## Màn đen lúc đầu, cuối và tên map góc dưới trái.
func _phu() -> void:
	var lop := CanvasLayer.new()
	lop.layer = 120
	lop.name = "LopQuay"
	root.add_child(lop)
	bien = Control.new()
	bien.set_anchors_preset(Control.PRESET_FULL_RECT)
	bien.modulate.a = 0.0
	lop.add_child(bien)
	for d: Array in [[bang[2], 26, Color(1.0, 0.86, 0.55), -132.0], [bang[3], 48, Color.WHITE, -98.0]]:
		var c := Label.new()
		c.text = d[0]
		c.add_theme_font_size_override("font_size", d[1])
		c.add_theme_color_override("font_color", d[2])
		c.add_theme_color_override("font_outline_color", Color(0.05, 0.03, 0.06, 0.9))
		c.add_theme_constant_override("outline_size", 10)
		c.set_anchors_preset(Control.PRESET_BOTTOM_LEFT)
		c.offset_left = 44.0
		c.offset_top = d[3]
		bien.add_child(c)
	man = ColorRect.new()
	man.color = Color.BLACK
	man.set_anchors_preset(Control.PRESET_FULL_RECT)
	lop.add_child(man)


func _giau() -> void:
	if String(nv.hinh.animation).begins_with("chay"):
		nv.hinh.speed_scale = nv.toc_do_chay / 6.9             # chân bước nhanh theo cho khỏi trượt
	if khung % 15 != 0 and luc > 0.2:
		return
	for n: CanvasLayer in root.find_children("*", "CanvasLayer", true, false):
		if n.name != &"LopQuay" and n.visible:
			n.visible = false
	if nv.get("mau") != null and nv.get("mau_toi_da") != null:
		nv.mau = nv.mau_toi_da


func _o(p: Vector2) -> Vector2i:
	return Vector2i(((p - goc) / O).round())


func _p(o: Vector2i) -> Vector2:
	return goc + Vector2(o) * O


func _trong(o: Vector2i) -> bool:
	return o.x >= 0 and o.y >= 0 and o.x < ngang and o.y < doc


## Dò ô đi được, chọn điểm, nối đường.
func _soan() -> bool:
	nv = current_scene.get_node("NhanVat")
	may = root.get_camera_3d()
	var g0: Vector2 = nv.get("gioi_han_min")
	var g1: Vector2 = nv.get("gioi_han_max")
	goc = g0
	ngang = int((g1.x - g0.x) / O) + 1
	doc = int((g1.y - g0.y) / O) + 1
	var hinh: CollisionShape3D = nv.find_children("*", "CollisionShape3D", true, false)[0]
	var q := PhysicsShapeQueryParameters3D.new()
	q.shape = hinh.shape
	q.collision_mask = 1
	q.exclude = [nv.get_rid()]
	var lech := hinh.global_position - nv.global_position
	lech.y = hinh.global_position.y - nv.global_position.y
	var kg := nv.get_world_3d().direct_space_state
	var cong: Array[Node3D] = []
	var nut_cong := current_scene.get_node_or_null("Cong")
	if nut_cong:
		for c in nut_cong.get_children():
			if c is Area3D:
				cong.append(c)
	dac.resize(ngang * doc)
	for y in doc:
		for x in ngang:
			var p := goc + Vector2(x, y) * O
			q.transform = Transform3D(hinh.global_transform.basis, Vector3(p.x, MatCao.cao_tai(p.x, p.y), p.y) + lech)
			var v := not kg.intersect_shape(q, 1).is_empty()
			for c in cong:
				if not v and Vector2(c.global_position.x, c.global_position.z).distance_to(p) < 5.2:
					v = _trong_cong(c, p)
			dac[y * ngang + x] = 1 if v else 0
	# cách vật gần nhất bao nhiêu ô (loang nhiều nguồn)
	xa_vat.resize(ngang * doc)
	xa_vat.fill(99.0)
	var hang: Array[Vector2i] = []
	for y in doc:
		for x in ngang:
			if dac[y * ngang + x] or x == 0 or y == 0 or x == ngang - 1 or y == doc - 1:
				xa_vat[y * ngang + x] = 0.0
				hang.append(Vector2i(x, y))
	var k := 0
	while k < hang.size():
		var o := hang[k]
		k += 1
		var d := xa_vat[o.y * ngang + o.x] + 1.0
		if d > 6.0:
			continue
		for b: Vector2i in [Vector2i.LEFT, Vector2i.RIGHT, Vector2i.UP, Vector2i.DOWN]:
			var m := o + b
			if _trong(m) and xa_vat[m.y * ngang + m.x] > d:
				xa_vat[m.y * ngang + m.x] = d
				hang.append(m)
	# loang từ chỗ xuất hiện
	toi.resize(ngang * doc)
	toi.fill(0)
	var s := _gan(Vector2(nv.global_position.x, nv.global_position.z), 8.0, false)
	if s.x < 0:
		return false
	hang = [s]
	toi[s.y * ngang + s.x] = 1
	k = 0
	while k < hang.size():
		var o := hang[k]
		k += 1
		for b: Vector2i in [Vector2i.LEFT, Vector2i.RIGHT, Vector2i.UP, Vector2i.DOWN]:
			var m := o + b
			if _trong(m) and not toi[m.y * ngang + m.x] and not dac[m.y * ngang + m.x]:
				toi[m.y * ngang + m.x] = 1
				hang.append(m)
	sao.region = Rect2i(0, 0, ngang, doc)
	sao.diagonal_mode = AStarGrid2D.DIAGONAL_MODE_ONLY_IF_NO_OBSTACLES
	sao.update()
	for y in doc:
		for x in ngang:
			var i := y * ngang + x
			if not toi[i]:
				sao.set_point_solid(Vector2i(x, y))
			else:
				sao.set_point_weight_scale(Vector2i(x, y), 1.0 + 1.6 * maxf(0.0, 4.0 - xa_vat[i]))
	# điểm đáng ghé: người đứng (đứng phía nam nhìn lên), cổng, và lưới thưa khắp map cho đủ góc
	var ung: Array = [[s, 0]]
	for n: Node3D in get_nodes_in_group("nguoi_cho"):
		if (n.get("duong") as PackedVector3Array).size() < 2:
			var o := _gan(Vector2(n.global_position.x, n.global_position.z + 2.0), 2.6, true)
			if o.x >= 0:
				ung.append([o, 1])
	for c in cong:
		var p := Vector2(c.global_position.x, c.global_position.z)
		var o := _gan(p + (Vector2.ZERO - p).limit_length(6.0), 5.0, true)
		if o.x >= 0:
			ung.append([o, 2])
	for y in range(6, doc, 16):
		for x in range(6, ngang, 16):
			var o := _gan(goc + Vector2(x, y) * O, 3.0, true)
			if o.x >= 0:
				ung.append([o, 3])
	# chọn điểm trải đều: mỗi lần lấy điểm xa các điểm đã chọn nhất (người và cổng được ưu tiên hơn lưới);
	# map nhỏ đi hết quá nhanh thì chọn dày hơn
	var chon: Array[Vector2i] = []
	var loai: Array[int] = []
	var dai: Array = []
	var tt: Array = []
	for thua: float in [9.0, 7.0, 5.5, 4.2]:
		chon = [s]
		loai = [0]
		while chon.size() < 22:
			var nhat := -1
			var diem := thua
			for i in ung.size():
				var g := INF
				for c in chon:
					g = minf(g, _p(c).distance_to(_p(ung[i][0])))
				g *= 0.62 if ung[i][1] == 3 else 1.0
				if g > diem:
					diem = g
					nhat = i
			if nhat < 0:
				break
			chon.append(ung[nhat][0])
			loai.append(ung[nhat][1])
		var n := chon.size()
		dai = []
		for i in n:
			dai.append([])
			for j in n:
				dai[i].append(0.0)
		for i in n:
			for j in range(i + 1, n):
				var d := _dai(sao.get_point_path(chon[i], chon[j]))
				dai[i][j] = d
				dai[j][i] = d
		tt = _xep(range(n), dai)
		if _tong(tt, dai) >= DAI_IT:
			break
	while _tong(tt, dai) > DAI_NHAT and tt.size() > 4:      # dài quá thì bỏ bớt điểm tốn đường nhất
		var tot := -1
		var bot := INF
		for i in range(1, tt.size()):
			var t2 := tt.duplicate()
			t2.remove_at(i)
			t2 = _xep(t2, dai)
			var gia := _tong(t2, dai) + (0.0 if loai[tt[i]] == 3 else 14.0)
			if gia < bot:
				bot = gia
				tot = i
		tt.remove_at(tot)
		tt = _xep(tt, dai)
	if _tong(tt, dai) < DAI_IT and _tong(tt, dai) + dai[tt[-1]][tt[0]] <= DAI_NHAT:      # ngắn quá thì vòng về chỗ đầu
		tt.append(tt[0])
	duong = PackedVector2Array([_p(chon[tt[0]])])
	var so_nghi := 0
	for i in range(1, tt.size()):
		var a := sao.get_id_path(chon[tt[i - 1]], chon[tt[i]])
		_noi(a)
		if loai[tt[i]] == 1 and so_nghi < 3 and i < tt.size() - 1:
			nghi[duong.size() - 1] = 0.5
			so_nghi += 1
	var tong := _dai(duong)
	var toc := clampf(tong / 29.5, TOC_IT, TOC)
	nv.toc_do_chay = toc
	print("DUONG %s: %d diem ghe, dai %.0f, chay %.0f giay, %d nguoi" % [current_scene.name, tt.size(), tong, tong / toc + so_nghi * 0.6 + 2.4, get_nodes_in_group("nguoi_cho").size()])
	print("  ", tt.map(func(i): return Vector2(_p(chon[i])).snapped(Vector2(0.5, 0.5))))
	nv.position = Vector3(duong[0].x, MatCao.cao_tai(duong[0].x, duong[0].y), duong[0].y)
	nv.reset_physics_interpolation()
	if may.get("lech") != null:
		may.ti_le = 1.4
		may.position = nv.position + may.lech * 1.4
	cu = duong[0]
	o_dau = 1
	return true


func _trong_cong(c: Node3D, p: Vector2) -> bool:
	for h: CollisionShape3D in c.find_children("*", "CollisionShape3D", true, false):
		var v := h.global_transform.affine_inverse() * Vector3(p.x, h.global_position.y, p.y)
		var r := Vector2(1.5, 1.5)
		if h.shape is BoxShape3D:
			r = Vector2(h.shape.size.x, h.shape.size.z) / 2.0
		if absf(v.x) < r.x + 1.0 and absf(v.z) < r.y + 1.0:
			return true
	return false


## Ô trống gần p nhất (cần rộng thì cách vật ít nhất 2 ô và phải tới được).
func _gan(p: Vector2, xa: float, rong: bool) -> Vector2i:
	var c := _o(p)
	var r := int(xa / O)
	var tot := Vector2i(-1, -1)
	var nho := INF
	for y in range(-r, r + 1):
		for x in range(-r, r + 1):
			var o := c + Vector2i(x, y)
			if not _trong(o):
				continue
			var i := o.y * ngang + o.x
			if dac[i] or (rong and (not toi[i] or xa_vat[i] < 2.0)):
				continue
			var d := Vector2(x, y).length()
			if d < nho:
				nho = d
				tot = o
	return tot


func _dai(ds: PackedVector2Array) -> float:
	var d := 0.0
	for i in range(1, ds.size()):
		d += ds[i].distance_to(ds[i - 1])
	return d * (O if ds != duong else 1.0)


func _tong(tt: Array, dai: Array) -> float:
	var d := 0.0
	for i in range(1, tt.size()):
		d += dai[tt[i - 1]][tt[i]]
	return d


## Thứ tự ghé ngắn nhất, điểm đầu giữ nguyên (gần nhất trước rồi đảo đoạn cho tới khi hết ngắn hơn).
func _xep(tt: Array, dai: Array) -> Array:
	var con := tt.slice(1)
	var ra := [tt[0]]
	while not con.is_empty():
		var nhat: int = con[0]
		for c: int in con:
			if dai[ra[-1]][c] < dai[ra[-1]][nhat]:
				nhat = c
		ra.append(nhat)
		con.erase(nhat)
	var doi := true
	while doi:
		doi = false
		for i in range(1, ra.size() - 1):
			for j in range(i + 1, ra.size()):
				var t2 := ra.slice(0, i)
				var giua := ra.slice(i, j + 1)
				giua.reverse()
				t2.append_array(giua)
				t2.append_array(ra.slice(j + 1))
				if _tong(t2, dai) < _tong(ra, dai) - 0.01:
					ra = t2
					doi = true
	return ra


## Nối thêm một đoạn đường, bỏ các điểm thừa trên đoạn thẳng thoáng.
func _noi(a: Array[Vector2i]) -> void:
	var i := 0
	while i < a.size() - 1:
		var j := mini(i + 40, a.size() - 1)
		while j > i + 1 and not _thoang(a[i], a[j]):
			j -= 1
		var p := _p(a[i])
		var q := _p(a[j])
		var n := maxi(1, int(p.distance_to(q) / 1.0))
		for k in range(1, n + 1):
			duong.append(p.lerp(q, float(k) / n))
		i = j


func _thoang(a: Vector2i, b: Vector2i) -> bool:
	var can := minf(3.0, minf(xa_vat[a.y * ngang + a.x], xa_vat[b.y * ngang + b.x]))
	var n := maxi(absi(b.x - a.x), absi(b.y - a.y)) * 2
	for k in range(1, n):
		var o := Vector2i(Vector2(a).lerp(Vector2(b), float(k) / n).round())
		if not toi[o.y * ngang + o.x] or xa_vat[o.y * ngang + o.x] < can:
			return false
	return true


## Từ p đi thẳng tới q có vướng gì không (theo ô đã dò).
func _thay(p: Vector2, q: Vector2) -> bool:
	var n := int(p.distance_to(q) / 0.2) + 1
	for k in n + 1:
		var o := _o(p.lerp(q, float(k) / n))
		if not _trong(o) or not toi[o.y * ngang + o.x] or xa_vat[o.y * ngang + o.x] < 2.0:      # sát vật thì bám đúng từng điểm
			return false
	return true


func _bam(d: Vector2) -> void:
	for t: Array in [["ui_left", -d.x], ["ui_right", d.x], ["ui_up", -d.y], ["ui_down", d.y]]:
		if t[1] > 0.02:
			Input.action_press(t[0], t[1])
		else:
			Input.action_release(t[0])


var da_shift := false
func _nhip() -> void:
	if buoc != 2 or nv == null or luc < 0.35:
		return
	if not da_shift:
		da_shift = true
		var e := InputEventKey.new()
		e.physical_keycode = KEY_SHIFT
		e.keycode = KEY_SHIFT
		e.pressed = true
		Input.parse_input_event(e)
	var dt := 1.0 / Engine.physics_ticks_per_second
	var p := Vector2(nv.position.x, nv.position.z)
	if cho_nghi > 0.0:
		cho_nghi -= dt
		_bam(Vector2.ZERO)
		cu = p
		da_di = 0.0
		luc_cu = 0.0
		return
	while o_dau < duong.size() and (p.distance_to(duong[o_dau]) < 0.7 or (p.distance_to(duong[o_dau]) < 1.6 and (nghi.has(o_dau) or (o_dau + 1 < duong.size() and _thay(p, duong[o_dau + 1]))))):
		o_dau += 1
		if nghi.has(o_dau - 1):
			cho_nghi = nghi[o_dau - 1]
			return
	if o_dau >= duong.size():
		_bam(Vector2.ZERO)
		buoc = 3
		luc = 0.0
		return
	_bam((duong[o_dau] - p).normalized())
	luc_cu += dt
	da_di += p.distance_to(cu)
	cu = p
	if luc_cu > 0.6:
		if da_di < 0.9:      # vướng người đi đường: bỏ qua vài điểm, lách sang bên
			lan_ket += 1
			var toi_o := mini(o_dau + 4, duong.size() - 1)
			while toi_o < duong.size() - 1 and nghi.has(toi_o - 1):
				toi_o += 1
			var noi := sao.get_point_path(_gan(p, 3.0, true), _o(duong[toi_o]))
			print("KET ", p.snapped(Vector2(0.1, 0.1)), " -> ", duong[o_dau], " vat ", nv.get_slide_collision(0).get_collider().name if nv.get_slide_collision_count() else "?")
			var them := PackedVector2Array()
			for q in noi:
				them.append(goc + q * O)
			duong = duong.slice(0, o_dau) + them + duong.slice(toi_o + 1)
			var moi := {}
			for i: int in nghi:                     # chỗ dừng ngó phía sau dời theo
				moi[i if i < o_dau else i + them.size() - (toi_o + 1 - o_dau)] = nghi[i]
			nghi = moi
		da_di = 0.0
		luc_cu = 0.0
