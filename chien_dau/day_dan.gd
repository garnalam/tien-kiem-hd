extends Node3D
## Phái Đàn, lối chơi NỐI DÂY (vùng Thổ báo tin bằng tiếng đàn: "Trạm này gảy, trạm kia nghe rồi gảy tiếp"): chiêu nào trúng cũng buộc một sợi dây đàn vào quái.
## Mấy con đang bị buộc nối với nhau thành một chuỗi; đòn J, K trúng một con thì tiếng đàn chạy theo dây, mấy con kia cũng đau một phần, người được thêm chút khiên.
## Sống theo người (nhan_vat.gd tạo khi bộ chiêu có "day_dan"); chieu_moi_dan_ban2.gd gọi noi(). Vẽ dây: tao(), dat() với day_dan.gdshader.

const DUNG_HINH := preload("res://chien_dau/dung_hinh.gd")
const SHADER := preload("res://chien_dau/day_dan.gdshader")
const MAY := Vector3(0, 0.545, 0.839)      # hướng nhìn về máy quay
const T_DAY := 7.0
const TOI_DA := 8
const XA_NHAT := 11.0        # hai con cách nhau quá xa thì dây giữa chúng không vẽ
const LAN := 0.35            # tiếng đàn chạy sang con khác: bấy nhiêu phần sát thương
const KHIEN := 0.008         # mỗi con đau lây: khiên bằng bấy nhiêu phần máu tối đa
const DAY_CAO := 1.0

var nguoi: CharacterBody3D
var ds: Array[Dictionary] = []      # {q, het}
var day: Array[MeshInstance3D] = []
var lan := LAN               # Khúc Giữ Thành nâng lên
var tin := -1.0              # giờ tiếng đàn chạy gần nhất
var t := 0.0


func _ready() -> void:
	top_level = true
	global_transform = Transform3D.IDENTITY
	physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF


# ---------------------------------------------------------------- vẽ một sợi dây

static func tao(cha: Node) -> MeshInstance3D:
	var m := MeshInstance3D.new()
	var tam := QuadMesh.new()
	tam.size = Vector2(1.0, DAY_CAO)
	m.mesh = tam
	var vl := ShaderMaterial.new()
	vl.shader = SHADER
	vl.set_shader_parameter("cao", DAY_CAO)
	m.material_override = vl
	m.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	m.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	cha.add_child(m)
	return m


## Căng dây từ a tới b. tin_: tiếng đàn đang ở đâu trên dây (0..1; âm = không có).
static func dat(m: MeshInstance3D, a: Vector3, b: Vector3, rung: float, tin_ := -1.0) -> void:
	var v := b - a
	var dai := maxf(v.length(), 0.05)
	var x := v / dai
	var z := MAY - x * MAY.dot(x)
	z = z.normalized() if z.length() > 0.05 else Vector3.BACK
	m.global_transform = Transform3D(Basis(x * dai, z.cross(x), z), (a + b) * 0.5)
	var vl: ShaderMaterial = m.material_override
	vl.set_shader_parameter("dai", dai)
	vl.set_shader_parameter("rung", rung)
	vl.set_shader_parameter("tin", tin_)


static func nguc(q: Node3D) -> Vector3:
	return q.position + Vector3(0, float(q.so.cao) * 0.36 + float(q.cao), 0.12)


# ---------------------------------------------------------------- buộc quái

func _con(q: Variant) -> bool:
	return is_instance_valid(q) and q.con_song()


func co(q: Node3D) -> bool:
	return ds.any(func(e: Dictionary) -> bool: return e.q == q)


func so_con() -> int:
	return ds.size()


func noi(q: Node3D, giay := T_DAY) -> void:
	if not _con(q):
		return
	for e in ds:
		if e.q == q:
			e.het = maxf(e.het, t + giay)
			return
	if ds.size() >= TOI_DA:
		ds.pop_front()
	ds.append({"q": q, "het": t + giay})
	tin = t


## J, K vừa trúng con q mất `luong` máu (quai.gd gọi): tiếng đàn chạy sang mấy con cùng chuỗi.
func dinh_j(q: Node3D, luong: float) -> void:
	if not co(q):
		return
	tin = t
	var n := 0
	for e: Dictionary in ds.duplicate():
		var k: Variant = e.q
		if _con(k) and k != q:
			k.hut_mau(luong * lan, Color(1.0, 0.82, 0.4))
			n += 1
	nguoi.them_khien(nguoi.mau_toi_da * KHIEN * (n + 1), 4.0, 0.25)


func tan_het() -> void:
	ds.clear()
	_ve()


func _physics_process(delta: float) -> void:
	t += delta
	ds = ds.filter(func(e: Dictionary) -> bool: return _con(e.q) and t < e.het and (e.q.position - nguoi.position).length() < 24.0)


func _process(_delta: float) -> void:
	_ve()


## Chuỗi dây: con này nối sang con gần nhất chưa nối.
func _ve() -> void:
	var con: Array = ds.filter(func(e: Dictionary) -> bool: return _con(e.q)).map(func(e: Dictionary) -> Vector3: return nguc(e.q))
	var doan: Array = []
	if con.size() > 1:
		var p: Vector3 = con.pop_front()
		while not con.is_empty():
			var gan := 0
			for i in con.size():
				if p.distance_to(con[i]) < p.distance_to(con[gan]):
					gan = i
			var b: Vector3 = con.pop_at(gan)
			if p.distance_to(b) < XA_NHAT and p.distance_to(b) > 0.3:
				doan.append([p, b])
			p = b
	while day.size() < doan.size():
		day.append(tao(self))
	var u := t - tin
	for i in day.size():
		day[i].visible = i < doan.size()
		if i < doan.size():
			var c := u * 5.0 - i * 0.7      # tiếng chạy lần lượt qua từng đoạn dây
			dat(day[i], doan[i][0], doan[i][1], 0.02 + 0.13 * exp(-u * 4.0), c if tin >= 0.0 and c > 0.0 and c < 1.0 else -1.0)
