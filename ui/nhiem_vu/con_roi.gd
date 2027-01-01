extends Node3D
## Người diễn trong cảnh dựng sẵn (trận thứ một trăm): dùng tấm hình đánh nhau của tools/nv_doi_thu.gd, không phải quái, không đụng vào ai.

const DUNG_HINH := preload("res://chien_dau/dung_hinh.gd")
const COT := 22
const CO := 0.68
const CHAN := 0.0975 + 41 * 0.04375
var ten := ""
var co := 1.0                      # chữ kêu trên đầu treo theo cỡ này (hoang_loan.gd keu)
var viec := "dung"                 # dung, di, da, danh, dau, quy, nam
var gio := 0.0
var hinh: Sprite3D
var vl: ShaderMaterial


static func tao(ten_: String, cho: Vector3, nhin_phai: bool) -> Node3D:
	var x: Node3D = load("res://ui/nhiem_vu/con_roi.gd").new()
	x.ten = ten_
	x.position = Vector3(cho.x, MatCao.cao_tai(cho.x, cho.z), cho.z)
	x.hinh = DUNG_HINH.tao(ten_, COT, 1, true)
	x.hinh.scale *= CO
	x.hinh.position.y = CHAN
	x.vl = x.hinh.material_override
	x.add_child(x.hinh)
	x.quay(nhin_phai)
	return x


func _ready() -> void:
	var b: Node3D = get_tree().current_scene.get_node("NhanVat/BongChan").duplicate()
	add_child(b)


func quay(phai: bool) -> void:
	hinh.flip_h = not phai
	vl.set_shader_parameter("lat", -1.0 if hinh.flip_h else 1.0)


func lam(v: String) -> void:
	viec = v
	gio = 0.0
	hinh.rotation.z = 0.0
	hinh.position.y = CHAN


func chop(mau := Color.WHITE) -> void:
	vl.set_shader_parameter("nhuom", mau)
	create_tween().tween_method(func(t: float) -> void: vl.set_shader_parameter("nhuom", mau * t), 1.0, 0.0, 0.35)


func _process(delta: float) -> void:
	gio += delta
	match viec:
		"dung": hinh.frame = int(gio * 5.0) % 4
		"di": hinh.frame = 4 + int(gio * 12.0) % 8
		"da": hinh.frame = 12 + mini(int(gio / 0.12), 2)
		"danh": hinh.frame = 15 + mini(int(gio / 0.08), 4)
		"dau": hinh.frame = 20
		"quy": hinh.frame = 20 if gio < 0.2 else 21
		"nam":
			hinh.frame = 21 if gio < 0.35 else 20
			if gio >= 0.35:
				hinh.rotation.z = lerpf(0.0, 1.5, minf((gio - 0.35) / 0.25, 1.0)) * (1.0 if not hinh.flip_h else -1.0)
				hinh.position.y = lerpf(CHAN, 0.62, minf((gio - 0.35) / 0.25, 1.0))
